"""Junta as transações de ISPs e a capacidade dos compradores (deals.json, pesquisa com fontes)
ao data.json -> mav, usado pela aba "Alvos de M&A (banda larga)".
Uso: python scripts/merge_mav.py caminho/deals.json [data.json]

Regra para entrar na média de EV/acesso e EV/EBITDA: transação de provedor (ISP), fechada ou
anunciada, com EV e acessos. Ficam de fora (motivo aparece no site): rumores, redes neutras,
IPO (valor de equity, não EV), Copel Telecom (preço inclui backbone e rede B2B) e a venda da
base da Oi em recuperação judicial (venda forçada).
"""
import json, sys, re
dp_, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else 'data.json')
J = json.load(open(dp_, encoding='utf-8'))
D = json.load(open(out, encoding='utf-8'))
S = D['sources']


def add_src(s, key):
    S[key] = {'n': s['n'], 'u': s['u'], 'd': s.get('d', '')}
    return key


EXCL = [
    (lambda d: d['status'].lower().startswith('rumor'), 'rumor, sem acordo assinado'),
    (lambda d: 'IPO' in d['buyer'], 'IPO: valor de equity, não EV'),
    (lambda d: d['type'] != 'ISP', 'rede neutra (atacado), não é provedor'),
    (lambda d: 'Copel' in d['target'], 'preço inclui backbone e rede corporativa (B2B)'),
    (lambda d: 'Oi ClientCo' in d['target'], 'venda da base da Oi em recuperação judicial'),
    (lambda d: d.get('ev') is None or d.get('acc') is None, 'sem EV ou sem número de acessos'),
    (lambda d: '%' in d['target'] and '30%' in d['target'], 'compra de fatia minoritária sem acessos'),
]
deals, srcs = [], []
for i, d in enumerate(J['deals']):
    key = add_src(d['src'], f'mav{i}')
    srcs.append(key)
    use, why = True, ''
    for f, w in EXCL:
        if f(d):
            use, why = False, w or ''
            break
    typ = 'ISP' if d['type'] == 'ISP' else d['type']
    note = '; '.join(x for x in [d.get('note', ''), ('cálculo nosso: ' + d['calc']) if d.get('calc') else ''] if x)
    deals.append({'date': d['date'], 'buyer': d['buyer'], 'target': d['target'], 'ev': d.get('ev'), 'acc': d.get('acc'),
                  'evAcc': d.get('evAcc'), 'evEbitda': d.get('evEbitda'), 'type': typ,
                  'status': re.sub(r'^closed', 'Fechada', re.sub(r'^announced', 'Anunciada', re.sub(r'^rumor', 'Rumor', d['status']))),
                  'use': use, 'why': why, 'src': key, 'note': note[:400]})
deals.sort(key=lambda d: d['date'], reverse=True)
buyers = {}
for b, v in J['buyers'].items():
    buyers[b] = {'cash': v.get('cash'), 'nd': v.get('nd'), 'asof': 'caixa em ' + v.get('asof', ''), 'src': add_src(v['src'], f'mavB{b}')}
    srcs.append(buyers[b]['src'])
isps = {}
for k, v in J['isps'].items():
    isps[k] = {'ebitda': v.get('ebitda'), 'period': v.get('period', ''), 'nd': v.get('nd'), 'src': add_src(v['src'], f'mavI{k}')}
    srcs.append(isps[k]['src'])
D['mav'] = {'deals': deals, 'buyers': buyers, 'isps': isps, 'srcs': srcs, 'notes': [
    'EV/acesso e EV/EBITDA dos alvos = média simples das transações marcadas "Sim" (cálculo nosso). Em várias delas o valor divulgado é o preço, e a dívida não foi informada.',
    'EV pelo EBITDA só para provedores com balanço público (Brisanet, Unifique, Algar). No caso da Algar, o EBITDA é da empresa toda (inclui B2B e móvel) e está arredondado na fonte.',
    'O EV estimado é uma referência de ordem de grandeza, não um preço justo: não considera prêmio de controle, sinergias nem a dívida de cada alvo.',
]}
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
u = [d for d in deals if d['use']]
print('na média:', len(u), 'EV/acesso', round(sum(d['evAcc'] for d in u) / len(u)),
      'EV/EBITDA', [d['evEbitda'] for d in u if d['evEbitda']])
for d in deals: print(d['use'], d['target'], d['why'])
