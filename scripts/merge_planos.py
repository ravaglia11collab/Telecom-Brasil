"""Junta os CSVs curados de planos (um por operadora) ao data.json -> plansHist.
Uso: python scripts/merge_planos.py pasta_com_csvs [data.json]
CSV: op,seg,q,nome,preco,gbBase,gbBonus,periodo,url,obs  (+ <Op>_gaps.txt com o que faltou)
Pré-pago com período diferente de 30 dias é normalizado para 30 dias (preço e GB × 30/período),
e o nome do plano diz isso (cálculo nosso).
"""
import csv, glob, json, os, sys
folder, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'data.json')
D = json.load(open(out, encoding='utf-8'))
rows, gaps = [], []


def num(x):
    x = (x or '').strip().replace(',', '.')
    try:
        return float(x)
    except ValueError:
        return None


for f in sorted(glob.glob(os.path.join(folder, '*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        p, gb, bon, per = num(r['preco']), num(r['gbBase']), num(r['gbBonus']), num(r.get('periodo')) or 30
        if p is None:
            continue
        nome = r['nome'].strip()
        obs = (r.get('obs') or '').lower()
        import re
        m = re.search(r'boleto r\$ ?(\d+,\d{2})', obs)
        if m and num(m.group(1)) and num(m.group(1)) > p:
            # regra comum a todas: preço de lista (o maior); o do cartão fica no nome
            nome += f' (preço no boleto; no cartão R$ {str(p).replace(".", ",")})'
            p = num(m.group(1))
        if bon is None and 'total' in obs and ('sem separar' in obs or 'só total' in obs):
            # a página só mostra franquia + bônus somados: fica na tabela, mas fora do R$/GB
            nome += f' (página mostra só o total de {gb:g} GB com bônus; fora do R$/GB)'
            gb = 0
        if per and per != 30:
            nome += f' (R$ {str(round(p, 2)).replace(".", ",")} a cada {int(per)} dias; normalizado para 30 dias, cálculo nosso)'
            p = round(p * 30 / per, 2)
            gb = round(gb * 30 / per, 1) if gb else gb
            bon = round(bon * 30 / per, 1) if bon else bon
        if r.get('obs'):
            nome += ' · ' + r['obs'].strip()
        rows.append([r['op'].strip(), r['seg'].strip(), r['q'].strip(), nome[:220], p, gb or 0, bon or 0, r['url'].strip(), None])
for f in sorted(glob.glob(os.path.join(folder, '*_gaps.txt'))):
    gaps += [l.strip() for l in open(f, encoding='utf-8-sig') if l.strip()]

D['sources']['wayback'] = {'n': 'Internet Archive, Wayback Machine: páginas de planos de Vivo, TIM, Claro, Oi e NuCel (São Paulo)',
                          'u': 'https://web.archive.org/', 'd': 'snapshots trimestrais de 2020 a 2026; link de cada página na tabela de planos'}
old = D.get('plansHist', {})
D['plansHist'] = {'city': 'São Paulo', 'rows': rows, 'gaps': gaps, 'srcs': old.get('srcs', []),
                  'notes': ['Preço de vitrine da página arquivada mais próxima do meio de cada trimestre. Promoções de fidelidade, cartão e débito automático mudam o valor efetivo; detalhes no nome do plano.',
                            'GB base = franquia do plano; bônus (portabilidade, app, promoções) em coluna separada e fora do R$/GB.',
                            'Planos família, dependentes, pacotes adicionais e ofertas com aparelho ficaram de fora.',
                            'Pré-pago: ofertas semanais ou quinzenais foram convertidas para 30 dias (cálculo nosso).',
                            'TIM pré-pago 2020: a página arquivada mostra variantes regionais da oferta Pré Top sem dizer qual vale para São Paulo; todas entraram.',
                            'Oi e NuCel: os sites eram montados por JavaScript e o arquivo não guardou os preços; os planos vêm de notícias e comunicados datados (link em cada linha). A Oi parou de vender planos móveis por volta de fev/2022.',
                            'TIM de 2024 em diante: as páginas arquivadas sem UF mostram a região do Rio; só entraram as ofertas marcadas para SP no código da página (dito em cada linha).',
                            'Trimestre sem dado repete o último dado visto nos gráficos (tracejado, não é estimativa); a lista do que falta está abaixo.'],
                  'oi': old.get('oi', {})}
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(rows), 'linhas;', len(gaps), 'lacunas'); print(Counter((r[0], r[1]) for r in rows))
