"""Atualização incremental dos dados da Anatel (Fase 5).

Baixa só os arquivos do ano mais recente das bases abertas de acessos (móvel e
banda larga fixa), recalcula os meses desse ano com a mesma lógica de agg.py e
build2.py e atualiza, sem apagar os outros campos:
  anatel.json -> mov, bl, uf, lastm, lastb, updated
  mun.json    -> acessos móveis e de banda larga do último mês por município (mantém a cobertura 5G)
Se nada mudou, não escreve nada. Imprime um resumo para o relatório do PR.

Uso: python scripts/update_anatel.py [pasta_de_trabalho]
Precisa de pandas.
"""
import sys, os, re, io, json, zipfile, datetime, urllib.request
import pandas as pd

ROOT = os.environ.get('SITE_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'scripts', 'out', 'anatel')
BASE = 'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/'
UA = {'User-Agent': 'telecom-brasil-data-bot/1.0'}


class Remote(io.RawIOBase):
    """Arquivo remoto lido por HTTP Range: abre o zip sem baixar tudo."""
    def __init__(s, u):
        s.u, s.p = u, 0
        s.n = int(urllib.request.urlopen(urllib.request.Request(u, method='HEAD', headers=UA), timeout=60).headers['Content-Length'])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0):
        s.p = o if w == 0 else s.p + o if w == 1 else s.n + o
        return s.p
    def readinto(s, b):
        if s.p >= s.n: return 0
        e = min(s.n, s.p + len(b)) - 1
        d = urllib.request.urlopen(urllib.request.Request(s.u, headers={**UA, 'Range': f'bytes={s.p}-{e}'}), timeout=120).read()
        b[:len(d)] = d; s.p += len(d); return len(d)


def latest_members(zipname):
    z = zipfile.ZipFile(io.BufferedReader(Remote(BASE + zipname), buffer_size=1 << 20))
    cols = [i.filename for i in z.infolist() if i.filename.endswith('_Colunas.csv') and re.search(r'_(20\d\d)', i.filename)]
    year = max(re.search(r'_(20\d\d)', f).group(1) for f in cols)
    return z, sorted(f for f in cols if f'_{year}' in f)


def extract(z, member):
    os.makedirs(WORK, exist_ok=True)
    out = os.path.join(WORK, member)
    with z.open(member) as f, open(out, 'wb') as o:
        while True:
            c = f.read(1 << 22)
            if not c: break
            o.write(c)
    return out


def gm(g, e):  # mesma regra de agg.py
    g = str(g).upper().replace('Ô', 'O'); e = str(e).upper()
    if g == 'TELEFONICA': return 'Vivo'
    if g == 'TELECOM AMERICAS': return 'Claro'
    if g == 'TELECOM ITALIA': return 'TIM'
    if g == 'OI': return 'Oi/Nio'
    if 'NIO' in e or g == 'NIO' or e == 'OI' or e.startswith('OI '): return 'Oi/Nio'
    if g == 'BRISANET': return 'Brisanet'
    if g == 'UNIFIQUE': return 'Unifique'
    if 'DESKTOP' in e or 'DESKTOP' in g: return 'Desktop'
    if 'STARLINK' in e or 'STARLINK' in g: return 'Starlink'
    if 'ALGAR' in g: return 'Algar'
    return 'Outros'


def load(path):
    d = pd.read_csv(path, sep=';', encoding='utf-8-sig', dtype=str)
    ms = [c for c in d.columns if re.match(r'\d{4}-\d{2}$', c)]
    for c in ms:
        d[c] = pd.to_numeric(d[c], errors='coerce').fillna(0)
    d['op'] = [gm(g, e) for g, e in zip(d['Grupo Econômico'], d['Empresa'])]
    return d, ms


def arr(dct, keys):
    out = [0] * len(keys)
    for op, v in dct.items():
        out[keys.index(op if op in keys else 'Outros')] += int(v)
    return out


def main():
    A = json.load(open(os.path.join(ROOT, 'anatel.json'), encoding='utf-8'))
    M = json.load(open(os.path.join(ROOT, 'mun.json'), encoding='utf-8'))
    before = json.dumps([A['mov'], A['bl'], A['uf'], M['mun']], sort_keys=True)
    log = []

    # ---------- móvel ----------
    z, mem = latest_members('acessos_telefonia_movel.zip')
    frames = [load(extract(z, m)) for m in mem]
    MO, mov = A['mov']['ops'], A['mov']
    lastm, dm = None, None
    for d, ms in frames:
        d['m2m'] = d['Tipo de Produto'].isin(['M2M', 'PONTO_DE_SERVICO'])
        d['k'] = d['Modalidade de Cobrança'].map({'Pós-pago': 'pos', 'Pré-pago': 'pre'})
        p = d[~d.m2m]
        for c in ms:
            if p[c].sum() == 0: continue
            acc = {o: {'ph': 0, 'pos': 0, 'g5': 0, 'm2m': 0} for o in MO}
            mo = lambda op: op if op in MO else 'Outros'
            for (op, k), v in p.groupby(['op', 'k'])[c].sum().items():
                acc[mo(op)]['ph'] += v
                if k == 'pos': acc[mo(op)]['pos'] += v
            for op, v in p[p['Tecnologia Geração'] == '5G'].groupby('op')[c].sum().items(): acc[mo(op)]['g5'] += v
            for op, v in d[d.m2m].groupby('op')[c].sum().items(): acc[mo(op)]['m2m'] += v
            if c not in mov['months']:
                mov['months'].append(c)
                for k in ('ph', 'pos', 'g5', 'm2m'):
                    for o in MO: mov[k][o].append(0)
                log.append(f'Móvel: novo mês {c}')
            i = mov['months'].index(c)
            for k in ('ph', 'pos', 'g5', 'm2m'):
                for o in MO: mov[k][o][i] = int(acc[o][k])
            if lastm is None or c > lastm: lastm, dm = c, (p, c)

    # ---------- banda larga ----------
    z, mem = latest_members('acessos_banda_larga_fixa.zip')
    BO, bl = A['bl']['ops'], A['bl']
    lastb, db = None, None
    for m in mem:
        d, ms = load(extract(z, m))
        fib = d['Meio de Acesso'] == 'Fibra'
        for c in ms:
            if d[c].sum() == 0: continue
            t = d.groupby('op')[c].sum()
            if c not in bl['months']:
                bl['months'].append(c)
                for o in BO: bl['t'][o].append(0)
                bl['f'].append(0)
                log.append(f'Banda larga: novo mês {c}')
            i = bl['months'].index(c)
            for o in BO: bl['t'][o][i] = int(t.get(o, 0))  # gm() só devolve nomes de BO
            bl['f'][i] = int(d[fib][c].sum())
            if lastb is None or c > lastb: lastb, db = c, d

    # ---------- último mês: UF e município ----------
    MM, BB = A['MM'], A['BB']
    p, c = dm
    mm = p.groupby(['Código IBGE Município', 'op'])[c].sum()
    bb = db.groupby(['Código IBGE Município', 'op'])[lastb].sum()
    um = p.groupby(['UF', 'op'])[c].sum(); ub = db.groupby(['UF', 'op'])[lastb].sum()
    for u in A['uf']:
        A['uf'][u] = [arr(um.get(u, pd.Series(dtype=float)).to_dict(), MM), arr(ub.get(u, pd.Series(dtype=float)).to_dict(), BB)]
    for cod, r in M['mun'].items():
        r[2] = arr(mm.get(cod, pd.Series(dtype=float)).to_dict(), MM)
        r[3] = arr(bb.get(cod, pd.Series(dtype=float)).to_dict(), BB)

    changed = (lastm != A['lastm']) or (lastb != A['lastb']) or bool(log) or \
        json.dumps([A['mov'], A['bl'], A['uf'], M['mun']], sort_keys=True) != before
    if changed and not log:
        log.append('Anatel revisou números de meses já publicados (sem mês novo).')
    A['lastm'], A['lastb'] = lastm, lastb
    if changed:
        A['updated'] = datetime.date.today().isoformat()
        json.dump(A, open(os.path.join(ROOT, 'anatel.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        json.dump(M, open(os.path.join(ROOT, 'mun.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(log) if log else f'Anatel: sem mudança (móvel {lastm}, banda larga {lastb}).')


if __name__ == '__main__':
    main()
