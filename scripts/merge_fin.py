"""Junta os CSVs curados de resultados financeiros (um por operadora) ao data.json -> fin.
Uso: python scripts/merge_fin.py [scripts/data/financeiro] [data.json]
CSV: op,period,metric,value,src_name,src_url,src_date,note  (period = 2021..2025 ou 1T24..3T26; value em R$ mi)
- Trimestres passam a ser 1T24 a 3T26. Valor do CSV substitui o que havia; o que o CSV não traz fica como estava.
- Cada valor guarda a chave da fonte em fin.cell[op][metric][period] (tooltip na tabela do site).
"""
import csv, glob, json, os, sys

folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join('scripts', 'data', 'financeiro')
out = sys.argv[2] if len(sys.argv) > 2 else 'data.json'
D = json.load(open(out, encoding='utf-8'))
F = D['fin']
QS = [f'{k}T{y}' for y in (24, 25, 26) for k in (1, 2, 3, 4)][:11]  # 1T24..3T26
MET = [m[0] for m in F['metrics'] if m[0] not in ('mg', 'capexr')]

# reindexa os trimestres antigos (1T26..3T26) para a nova grade
oldq = F['quarters']
for op, o in F['q'].items():
    for m in MET:
        old = o.get(m, [None] * len(oldq))
        o[m] = [old[oldq.index(q)] if q in oldq else None for q in QS]
F['quarters'] = QS

cell, srcs, keys = F.get('cell', {}), list(F.get('srcs', [])), {}
for f in sorted(glob.glob(os.path.join(folder, '*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        op, per, m = r['op'].strip(), r['period'].strip(), r['metric'].strip()
        if m not in MET:
            continue
        try:
            v = float(r['value'])
        except ValueError:
            continue
        k = (r['src_name'].strip(), r['src_url'].strip())
        if k not in keys:
            keys[k] = f'fin{op}{sum(1 for x in keys if x and keys[x].startswith("fin" + op)) + 1}'
            D['sources'][keys[k]] = {'n': k[0], 'u': k[1], 'd': r['src_date'].strip()}
            srcs.append(keys[k])
        if per in F['years']:
            F['a'][op][m][F['years'].index(per)] = v
        elif per in QS:
            F['q'][op][m][QS.index(per)] = v
        else:
            continue
        cell.setdefault(op, {}).setdefault(m, {})[per] = [keys[k], (r.get('note') or '').strip()[:240]]
F['cell'] = cell
F['srcs'] = list(dict.fromkeys(srcs))
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for op in F['q']:
    miss = [(m, p) for m in MET for p, v in list(zip(F['years'], F['a'][op][m])) + list(zip(QS, F['q'][op][m])) if v is None]
    print(op, 'faltando:', len(miss), miss[:40])
