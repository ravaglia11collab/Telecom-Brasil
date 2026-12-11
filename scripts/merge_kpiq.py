"""Junta os KPIs trimestrais (kpiQ.json, coletado dos releases) ao data.json do site.
Uso: python scripts/merge_kpiq.py caminho/kpiQ.json [data.json]
- Copia as fontes para data.json -> sources (prefixo kq_ para não colidir).
- Claro baseFib vira null: a América Móvil só abre banda larga total (cabo + fibra), não fibra.
- Preenche no kpi do 3T26 o churn pós e o take-up que estavam vazios, quando houver dado.
"""
import json, sys
kp, dp = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'data.json')
K = json.load(open(kp, encoding='utf-8'))
D = json.load(open(dp, encoding='utf-8'))
for k, v in K['sources'].items():
    D['sources']['kq_' + k] = v
src = {m: {c: [('kq_' + s if s else None) for s in a] for c, a in v.items()} for m, v in K['src'].items()}
m = K['m']
if 'baseFib' in m and 'Claro' in m['baseFib']:
    m['baseFib']['Claro'] = [None] * len(K['quarters'])
    src['baseFib']['Claro'] = [None] * len(K['quarters'])
missing = [x for x in K.get('missing', [])]
missing.append('Claro baseFib: a América Móvil divulga só a banda larga total do Brasil (cabo + fibra), sem separar fibra.')
D['kpiQ'] = {'quarters': K['quarters'], 'm': m, 'src': src, 'defs': K.get('defs', {}), 'missing': missing}
# tabela do 3T26: churn pós que faltava
cols = D['kpi']['cols']
for r in D['kpi']['rows']:
    if r[0] == 'churn':
        r[2] = [m['churnPos'].get(c, [None])[-1] for c in cols]
        r[1] = 'Churn pós (%/mês)'
D['kpi']['notes']['churn'] = 'Do release de cada empresa (série completa em KPIs trimestrais). Claro: a América Móvil não divulga churn pós do Brasil.'
json.dump(D, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ok', len(K['sources']), 'fontes')
