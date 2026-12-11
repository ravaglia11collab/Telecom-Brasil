"""Monitor diário (Fase 5): detecta novidades e escreve um relatório para o PR.

1. Releases de resultado: base aberta da CVM (documentos IPE). Lista os
   "Press-release" novos de Vivo, TIM, Brisanet e Unifique com o link do PDF.
   Os números dos PDFs continuam sendo lançados à mão (ver README).
2. Páginas de planos (São Paulo) de Vivo, TIM, Claro e NuCel: baixa a página
   atual, extrai pares "GB / R$" e compara com a última execução. Mudou -> avisa.
   Páginas montadas por JavaScript ou que bloqueiam robôs aparecem como "não lida".
3. O resultado do update_anatel.py (se rodou antes) entra no relatório.

Estado salvo em scripts/state/watch_state.json (versionado, para comparar entre
execuções). Relatório em scripts/state/relatorio.md (vira o corpo do PR).
Uso: python scripts/watch.py [arquivo_com_saida_do_update_anatel]
"""
import csv, io, json, os, re, sys, html, zipfile, datetime, hashlib, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, 'scripts', 'state')
UA = {'User-Agent': 'Mozilla/5.0 (compatible; telecom-brasil-data-bot/1.0)'}
CIAS = {'02.558.157/0001-62': 'Vivo', '02.421.421/0001-11': 'TIM',
        '04.601.397/0001-28': 'Brisanet', '02.255.187/0001-08': 'Unifique'}
PLAN_PAGES = {
    'Vivo Controle': 'https://www.vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/planos-controle',
    'Vivo Pós': 'https://www.vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/planos-pos-pago',
    'TIM Controle': 'https://www.tim.com.br/sp/para-voce/planos/controle',
    'TIM Pós': 'https://www.tim.com.br/sp/para-voce/planos/pos-pago/tim-black',
    'Claro Controle': 'https://www.claro.com.br/celular/controle',
    'Claro Pós': 'https://www.claro.com.br/celular/pos',
    'NuCel': 'https://nubank.com.br/nu/nucel',
}


def get(u, timeout=90):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=timeout).read()


def releases(state, out):
    year = datetime.date.today().year
    seen = set(state.get('cvm', []))
    new = []
    for y in (year - 1, year):
        try:
            z = zipfile.ZipFile(io.BytesIO(get(f'https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/DADOS/ipe_cia_aberta_{y}.zip', 180)))
        except Exception as e:
            out.append(f'- CVM {y}: não consegui baixar ({e}).')
            continue
        for name in z.namelist():
            rows = csv.DictReader(io.TextIOWrapper(z.open(name), encoding='latin-1'), delimiter=';')
            for r in rows:
                if r['CNPJ_Companhia'] in CIAS and r['Tipo'] == 'Press-release':
                    k = r['Protocolo_Entrega']
                    if k not in seen:
                        new.append((r['Data_Entrega'], CIAS[r['CNPJ_Companhia']], r['Assunto'], r['Link_Download']))
                        seen.add(k)
    first_run = 'cvm' not in state
    state['cvm'] = sorted(seen)
    if first_run:
        out.append(f'- CVM: primeira execução, {len(seen)} releases registrados como já conhecidos.')
        return False
    for d, c, a, u in sorted(new):
        out.append(f'- **{c}** publicou "{a}" em {d}: [PDF]({u}). Lançar ARPU, churn, receita e base em `data.json` (kpiQ/fin).')
    if not new:
        out.append('- Nenhum release de resultado novo na CVM.')
    return bool(new)


def plans(state, out):
    old = state.get('plans', {})
    cur, changed = {}, False
    for k, u in PLAN_PAGES.items():
        try:
            raw = t = get(u).decode('utf-8', 'replace')
        except Exception as e:
            out.append(f'- {k}: não lida ({type(e).__name__}).')
            if k in old: cur[k] = old[k]
            continue
        t = re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>', ' ', t)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
        t = re.sub(r'\s+', ' ', t)
        t = re.sub(r'R\$\s*(\d+)\s*,\s*(\d{2})', r'R$ \1,\2', t)
        pairs = sorted(set(re.findall(r'(\d{1,3})\s?GB[^R]{0,120}?R\$ (\d+,\d{2})', t, re.I)))
        if not pairs:  # plano B: preços dentro do JSON embutido na página (sites em React/Next)
            pr = sorted(set(re.findall(r'"(?:price|preco|valor|amount)[A-Za-z]*"\s*:\s*"?(\d{1,4}[.,]\d{2})', raw, re.I)))
            pairs = [['?', p] for p in pr]
        if not pairs:
            out.append(f'- {k}: página lida, mas sem preços em texto (provavelmente montada por JavaScript).')
            if k in old: cur[k] = old[k]
            continue
        cur[k] = {'h': hashlib.sha1(json.dumps(pairs).encode()).hexdigest(), 'pairs': pairs}
        if k in old and old[k]['h'] != cur[k]['h']:
            changed = True
            a, b = set(map(tuple, old[k]['pairs'])), set(map(tuple, pairs))
            out.append(f'- **{k} mudou** ({u}). Saíram: {sorted(a - b) or "nada"}. Entraram: {sorted(b - a) or "nada"}. Conferir e atualizar `data.json` (plans/plansHist).')
        elif k not in old:
            out.append(f'- {k}: primeira leitura ({len(pairs)} pares GB/preço).')
    state['plans'] = cur
    if not changed:
        out.append('- Nenhuma mudança de preço detectada nas páginas lidas.')
    return changed


def main():
    os.makedirs(STATE, exist_ok=True)
    sp = os.path.join(STATE, 'watch_state.json')
    state = json.load(open(sp, encoding='utf-8')) if os.path.exists(sp) else {}
    today = datetime.date.today().isoformat()
    out = [f'# Atualização automática de dados ({today})', '',
           'PR aberto pelo GitHub Actions. Nada foi publicado: revise e aceite (merge) para o site mudar.', '']
    anat = sys.argv[1] if len(sys.argv) > 1 else None
    out.append('## Anatel (acessos móvel e banda larga)')
    out.append('- ' + (open(anat, encoding='utf-8').read().strip().replace('\n', '\n- ') if anat and os.path.exists(anat) else 'Não rodou nesta execução.'))
    out += ['', '## Releases de resultado (CVM)']
    r = releases(state, out)
    out += ['', '## Páginas de planos (São Paulo)']
    p = plans(state, out)
    out += ['', '## O que é automático e o que é manual',
            '- Automático: séries mensais da Anatel (acessos, share, mapa) e o registro da data.',
            '- Só alerta: release novo na CVM e mudança de preço nas páginas de planos. Os números são conferidos e lançados à mão.']
    json.dump(state, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(STATE, 'relatorio.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))
    print('ALERTAS:', 'sim' if (r or p) else 'não')


if __name__ == '__main__':
    main()
