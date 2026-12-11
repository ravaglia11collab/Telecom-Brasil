"""Fase 3: alvos de M&A em banda larga fixa para Vivo e TIM.

Lê o CSV "Acessos_Banda_Larga_Fixa_<ano>_Colunas.csv" da Anatel (baixe com
  python scripts/rzip.py https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/acessos_banda_larga_fixa.zip Acessos_Banda_Larga_Fixa_2026_Colunas.csv bl.csv)
e o mun.json do site (linhas móveis por município). Escreve ma.json com:
  - targets: ranking dos maiores provedores regionais (exclui Vivo, Claro, TIM, Oi/Nio e satélite)
  - por alvo: acessos, % fibra, share nacional, municípios, UFs, overlap e convergência com Vivo e TIM
  - mun: acessos do alvo por município (para o mapa de overlap)

Definições (cálculo nosso, todas sobre o último mês da base):
  overlap(comprador)     = % dos acessos do alvo em municípios onde o comprador tem >= 5% da banda larga fixa
  convergência(comprador)= % dos acessos de FIBRA do alvo em municípios onde o comprador tem >= 20% das linhas móveis (telefones)
Uso: python scripts/ma_bl.py caminho/bl.csv caminho/mun.json caminho/ma.json
"""
import sys, json
import pandas as pd

src, munp, outp = sys.argv[1:4]
head = pd.read_csv(src, sep=';', nrows=0, encoding='utf-8-sig').columns
months = sorted(c for c in head if c[:2] == '20' and c[4] == '-')
last, first = months[-1], months[0]
a = pd.read_csv(src, sep=';', encoding='utf-8-sig', dtype=str,
                usecols=['Empresa', 'Grupo Econômico', 'Código IBGE Município', 'UF', 'Meio de Acesso', 'Tecnologia', first, last])
for c in (first, last):
    a[c] = pd.to_numeric(a[c], errors='coerce').fillna(0)
a['g'] = a['Grupo Econômico'].fillna('').str.upper().str.replace('Ô', 'O').str.strip()
a.loc[a.g.isin(['OUTROS', 'NAN', '']), 'g'] = a['Empresa'].fillna('').str.upper().str.strip()
BIG = {'TELEFONICA': 'Vivo', 'TELECOM AMERICAS': 'Claro', 'TELECOM ITALIA': 'TIM', 'OI': 'Oi/Nio'}
SAT = a[a['Meio de Acesso'].fillna('').str.contains('Sat', case=False)].groupby('g')[last].sum()
a['mun'] = a['Código IBGE Município'].astype(str).str.slice(0, 7)
tot = a[last].sum()

# participação dos compradores na banda larga de cada município
mt = a.groupby('mun')[last].sum()
fix = {}
for code, name in (('TELEFONICA', 'Vivo'), ('TELECOM ITALIA', 'TIM')):
    fix[name] = (a[a.g == code].groupby('mun')[last].sum() / mt).fillna(0)

# participação móvel (telefones) por município, do mun.json do site
M = json.load(open(munp, encoding='utf-8'))
mi = {k: i for i, k in enumerate(M['MM'])}
mob = {}
for name in ('Vivo', 'TIM'):
    mob[name] = {c: (r[2][mi[name]] / sum(r[2]) if sum(r[2]) else 0) for c, r in M['mun'].items()}

g = a.groupby('g')[[first, last]].sum().sort_values(last, ascending=False)
targets, munout = [], {}
for k, r in g.iterrows():
    if k in BIG:
        continue
    sat = SAT.get(k, 0)
    if sat > 0.5 * r[last]:  # provedores satelitais (ex.: Starlink) não entram como alvo
        continue
    s = a[a.g == k]
    pm = s.groupby('mun')[last].sum()
    pm = pm[pm > 0]
    fib = s[s['Meio de Acesso'] == 'Fibra'].groupby('mun')[last].sum()
    acc = float(r[last])
    if acc <= 0 or fib.sum() < 0.5 * acc:  # alvo de M&A de fibra: pelo menos metade dos acessos em fibra
        continue
    t = {'id': k, 'nome': k.title(), 'acc': int(acc), 'acc0': int(r[first]), 'fib': round(fib.sum() / acc * 100, 1),
         'share': round(acc / tot * 100, 2), 'nmun': int(len(pm)),
         'ufs': list(s.groupby('UF')[last].sum().sort_values(ascending=False).index[:3])}
    for b in ('Vivo', 'TIM'):
        ov = pm[[fix[b].get(c, 0) >= .05 for c in pm.index]].sum() / acc
        fv = fib.sum()
        cv = fib[[mob[b].get(c, 0) >= .20 for c in fib.index]].sum() / fv if fv else None
        lines = sum(M['mun'][c][2][mi[b]] for c in pm.index if c in M['mun'])
        t['ov' + b] = round(ov * 100, 1)
        t['cv' + b] = None if cv is None else round(cv * 100, 1)
        t['mob' + b] = int(lines)  # linhas móveis do comprador nos municípios do alvo
    targets.append(t)
    munout[k] = [[c, int(v), int(fib.get(c, 0))] for c, v in pm.items()]
    if len(targets) == 25:
        break
json.dump({'m': last, 'm0': first, 'tot': int(tot), 'targets': targets, 'mun': munout,
           'def': {'ov': 'overlap = % dos acessos do alvo em municípios onde o comprador tem 5% ou mais da banda larga fixa',
                   'cv': 'convergência = % dos acessos de fibra do alvo em municípios onde o comprador tem 20% ou mais das linhas móveis'}},
          open(outp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for t in targets:
    print(t['nome'][:28].ljust(28), t['acc'], t['fib'], t['share'], t['nmun'], t['ovVivo'], t['cvVivo'], t['ovTIM'], t['cvTIM'])
