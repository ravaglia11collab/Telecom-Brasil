"""Junta o CSV curado de planos convergentes (fibra/banda larga + móvel) ao data.json -> convHist.
Uso: python scripts/merge_conv.py [scripts/data/convergencia] [data.json]
CSV: op,q,nome,preco,mbps,gbMovel,linhas,precoSeparado,url,obs  (+ gaps.txt com o que faltou)
"""
import csv, json, os, sys

folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join('scripts', 'data', 'convergencia')
out = sys.argv[2] if len(sys.argv) > 2 else 'data.json'
D = json.load(open(out, encoding='utf-8'))


def num(x):
    x = (x or '').strip().replace(',', '.')
    try:
        return float(x)
    except ValueError:
        return None


rows = []
for r in csv.DictReader(open(os.path.join(folder, 'conv.csv'), encoding='utf-8-sig')):
    p = num(r['preco'])
    if p is None:
        continue
    lin = num(r['linhas'])
    rows.append([r['op'].strip(), r['q'].strip(), r['nome'].strip(), p, num(r['mbps']), num(r['gbMovel']),
                 int(lin) if lin else None, num(r['precoSeparado']), r['url'].strip(), (r.get('obs') or '').strip()[:300]])
gp = os.path.join(folder, 'gaps.txt')
gaps = [l.strip() for l in open(gp, encoding='utf-8-sig') if l.strip()] if os.path.exists(gp) else []

D['convHist'] = {
    'city': 'São Paulo', 'rows': rows, 'gaps': gaps,
    'notes': ['Combo = banda larga fixa + linha móvel vendidos juntos por um preço único. Combos com aparelho ficaram de fora.',
              'Comparação principal só com combos de 1 linha móvel; planos família aparecem à parte.',
              'Claro 2020T1–2021T1: a única oferta com linha móvel incluía TV por assinatura e telefone fixo (marcado "inclui TV"). Vivo Total até 2023 inclui telefone fixo ilimitado.',
              'Preço "De R$ X por R$ Y" sem prazo: vale o Y (preço cobrado). Promoção dos primeiros meses: vale o preço normal. Detalhes na coluna de observações.',
              'TIM: até jun/2026 não havia combo com preço único (só GB ou desconto para quem tinha os dois serviços); o TIM Ultracombo saiu em jul/2026. NuCel não vende banda larga. A Oi não teve combo com móvel em São Paulo no período.']}
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
print(len(rows), 'linhas;', len(gaps), 'lacunas;', Counter(r[0] for r in rows))
