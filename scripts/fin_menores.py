"""Estende a série anual de resultados (data.json fin) para 2019-2020 e inclui Brisanet, Unifique e Desktop.
Uso: python fin_menores.py data.json   (idempotente: só roda se 2019 ainda não estiver na série)"""
import json,sys
p=sys.argv[1];D=json.load(open(p,encoding='utf-8'));F=D['fin'];S=D['sources']
S.update({
 'vivo20':{'n':'Release 4T20 Telefônica Brasil (SEC 6-K)','u':'https://www.sec.gov/Archives/edgar/data/1066119/000129281421000557/vivpr4q20_6k.htm','d':'2020 e 2019 (2019 derivado das variações)'},
 'tim20':{'n':'TIM 2020 via Teletime','u':'https://teletime.com.br/09/02/2021/tim-consegue-manter-estabilidade-da-receita-em-2020/','d':'2020 e 2019 (2019 derivado)'},
 'claro20':{'n':'Claro 2020 via Teletime','u':'https://teletime.com.br/09/02/2021/receita-movel-da-claro-sobe-99-e-impulsiona-2020-da-operadora/','d':'2020 e 2019 (2019 derivado)'},
 'saBris':{'n':'StockAnalysis (dados S&P Global), Brisanet BRST3','u':'https://stockanalysis.com/quote/bvmf/BRST3/financials/','d':'2021 a 2025'},
 'saFiqe':{'n':'StockAnalysis (dados S&P Global), Unifique FIQE3','u':'https://stockanalysis.com/quote/bvmf/FIQE3/financials/','d':'2021 a 2025'},
 'saDesk':{'n':'StockAnalysis (dados S&P Global), Desktop DESK3','u':'https://stockanalysis.com/quote/bvmf/DESK3/financials/','d':'2021 a 2025'},
 'bris25':{'n':'Brisanet 2025 via Teletime','u':'https://teletime.com.br/18/03/2026/brisanet-cresce-com-fibra-e-5g-mas-acordo-tributario-reduz-lucro-em-2025/','d':'2025'},
 'bris23':{'n':'Brisanet 2023 via Teletime','u':'https://teletime.com.br/20/03/2024/brisanet-tem-receita-de-r-122-bilhao-em-2023-lucro-cresce-170/','d':'2023'},
 'bris22':{'n':'Brisanet 2022 via Teletime','u':'https://teletime.com.br/20/03/2023/brisanet-soma-receita-de-r-985-milhoes-em-2022-alta-de-35/','d':'2022'},
 'unif25':{'n':'Unifique 2025 via Teletime','u':'https://teletime.com.br/18/03/2026/unifique-lucra-r-209-milhoes-em-2025-alta-de-quase-20/','d':'2025'},
 'desk24':{'n':'Desktop 2024 via Teletime','u':'https://teletime.com.br/18/03/2025/desktop-quer-decolar-b2b-e-telefonia-movel-apos-lucro-recorde-em-2024/','d':'2024'},
 'desk23':{'n':'Desktop 2023 via Teletime','u':'https://teletime.com.br/20/03/2024/desktop-tem-aumento-de-39-na-receita-em-2023-para-quase-r-1-bi/','d':'2023'},
})
if F['years'][0]!='2019':
    pre={'Vivo':{'rec':[44275,43126],'msr':[None,None],'ebitda':[17951,17733],'ebitdaal':[None,None],'ll':[5002,4771],'capex':[8842,7789],'fcl':[8234,9140]},
         'TIM':{'rec':[17372,17268],'msr':[15641,15610],'ebitda':[8112,8372],'ebitdaal':[None,None],'ll':[3623,1844],'capex':[3853,3891],'fcl':[None,None]},
         'Claro':{'rec':[38798,39458],'msr':[14586,16030],'ebitda':[14821,16066],'ebitdaal':[None,None],'ll':[None,None],'capex':[None,None],'fcl':[None,None]}}
    F['years']=['2019','2020']+F['years']
    for c,m in pre.items():
        for k,v in m.items():F['a'][c][k]=v+F['a'][c][k]
    N=[None,None]
    F['a']['Brisanet']={'rec':N+[624,960,1228,1428,1677],'msr':[None]*7,'ebitda':N+[237,436,580,605,744],'ebitdaal':[None]*7,'ll':N+[-34,68,172,61,41],'capex':N+[816,825,398,931,685],'fcl':N+[-530,-578,133,-416,-171]}
    F['a']['Unifique']={'rec':N+[458,678,883,1025,1186],'msr':[None]*7,'ebitda':N+[None,None,None,500,598],'ebitdaal':[None]*7,'ll':N+[81,130,145,175,209],'capex':N+[168,223,173,304,288],'fcl':N+[3,116,260,235,266]}
    F['a']['Desktop']={'rec':N+[349,711,986,1129,1219],'msr':[None]*7,'ebitda':N+[None,325,494,579,654],'ebitdaal':[None]*7,'ll':N+[26,48,102,90,71],'capex':N+[1177,400,299,356,374],'fcl':N+[-424,-312,-93,-67,19]}
    F['q']['Brisanet']={'rec':[None,None,492.6],'msr':[None]*3,'ebitda':[None,None,214.0],'ebitdaal':[None]*3,'ll':[None,None,43.4],'capex':[None]*3,'fcl':[None]*3}
    F['q']['Unifique']={'rec':[None,None,360.0],'msr':[None]*3,'ebitda':[None,None,178.3],'ebitdaal':[None]*3,'ll':[None,None,67.4],'capex':[None,None,110.5],'fcl':[None,None,73.2]}
    F['q']['Desktop']={k:[None]*3 for k in ['rec','msr','ebitda','ebitdaal','ll','capex','fcl']}
    F['notes']+=['2019 e 2020: Vivo (EBITDA recorrente, FCL após arrendamentos), TIM (EBITDA normalizado, lucro reportado: 2019 inclui créditos fiscais) e Claro derivados das variações anuais publicadas no 4T20 (aproximados).',
      'Brisanet, Unifique e Desktop: receita, lucro, capex e FCL da StockAnalysis (S&P Global), mesma base para as três. EBITDA ajustado dos releases (Brisanet 2021 e 2024, Desktop 2022 e Unifique 2024 derivados das variações). FCL = caixa operacional − capex. Desktop 2021 inclui aquisições no capex; a Desktop passou ao controle da Claro em out/2026 e não divulga 2026. Brisanet e Unifique: só o 3T26 entre os trimestres de 2026.']
    F['srcs']=['vivo20','tim20','claro20']+F['srcs']+['saBris','bris22','bris23','bris25','bris','saFiqe','unif25','unif','saDesk','desk23','desk24']
# M&A: status da Desktop
for d in D.get('f3',{}).get('deals',[]):
    if d[2]=='Desktop':d[8]='Fechado em 01/10/2026 (OPA)'
json.dump(D,open(p,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('ok',F['years'])
