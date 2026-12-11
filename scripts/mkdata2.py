import json
p='/mnt/project-files/site-setor/data.json';D=json.load(open(p))
D.pop('geo',None);D.pop('ufs',None);D.pop('names',None);D.pop('reg',None)
D['asof']='2026-12-11'
S=D['sources']
S.update({
 'anaDA':{'n':'Anatel, Dados Abertos: acessos de telefonia móvel e banda larga fixa','u':'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/acessos/','d':'jan/2021 a out/2026 (baixado em 11/12/2026)'},
 'vivo22':{'n':'Release 4T22 Telefônica Brasil (PR Newswire)','u':'https://www.prnewswire.com/news-releases/4q22-results-telefonica-brasil-sa-301748216.html','d':'2021 e 2022'},
 'vivo23':{'n':'Release 4T23 Telefônica Brasil (Yahoo Finance)','u':'https://ca.finance.yahoo.com/news/4q23-2023-results-telef-nica-224100640.html','d':'2022 e 2023'},
 'vivo21':{'n':'Vivo 4T21 via Suno','u':'https://www.suno.com.br/noticias/?p=234256','d':'2021'},
 'vivo2t':{'n':'Vivo 2T26 via Teletime','u':'https://teletime.com.br/27/07/2026/vivo-segundo-trimestre/','d':'2T26 e 1S26'},
 'tim22':{'n':'TIM 2022 via Teletime','u':'https://teletime.com.br/09/02/2023/tim-avanca-na-receita-mas-lucro-cai-quase-pela-metade-em-2022/','d':'2022 (e 2021 derivado)'},
 'tim24':{'n':'TIM 2024 via Teletime','u':'https://teletime.com.br/10/02/2025/tim-tem-lucro-de-r-31-bilhoes-em-2024-alta-de-171/','d':'2024 (e 2023 derivado)'},
 'tim2t':{'n':'TIM 2T26 via Teletime','u':'https://teletime.com.br/27/07/2026/tim-lucro-1-bilhao-segundo-trimestre/','d':'2T26'},
 'timrem24':{'n':'TIM remuneração 2024 via Teletime','u':'https://teletime.com.br/04/11/2024/tim-tera-r-35-bilhoes-em-remuneracao-a-acionistas-em-2024/','d':'2024'},
 'claro22':{'n':'Claro 2022 via Teletime','u':'https://teletime.com.br/14/02/2023/claro-soma-receita-de-r-426-bilhoes-em-2022-e-movel-ultrapassa-fixo/','d':'2022 (e 2021 derivado)'},
 'claro23':{'n':'Claro 2023 via Teletime','u':'https://teletime.com.br/14/02/2024/claro-tem-receita-de-r-457-bilhoes-no-brasil-em-2023/','d':'2023'},
 'claro24':{'n':'Claro 2024 via Teletime','u':'https://teletime.com.br/11/02/2025/claro-tem-receita-de-r-49-bilhoes-no-brasil-em-2024-alta-de-69/','d':'2024'},
 'claro2t':{'n':'Claro 2T26 via Teletime','u':'https://teletime.com.br/21/07/2026/claro-segundo-trimestre/','d':'2T26 e 1S26'},
})
N=None
D['fin']={
 'years':['2021','2022','2023','2024','2025'],'quarters':['1T26','2T26','3T26'],
 'metrics':[['rec','Receita líquida','R$ bi'],['msr','Receita móvel','R$ bi'],['ebitda','EBITDA','R$ bi'],['mg','Margem EBITDA','%'],['ebitdaal','EBITDA pós-arrendamento','R$ bi'],['ll','Lucro líquido','R$ bi'],['capex','Capex','R$ bi'],['capexr','Capex / receita','%'],['fcl','Fluxo de caixa livre','R$ bi']],
 'a':{
  'Vivo':{'rec':[44033,48041,52100,55845,59595],'msr':[N,N,N,36022,38383],'ebitda':[18027,19282,21318,22880,24822],'ebitdaal':[N,14940,16572,17796,19395],'ll':[6229,4058,5029,5548,6168],'capex':[8685,9530,8960,9166,9270],'fcl':[7438,7289,8148,8219,9153]},
  'TIM':{'rec':[18060,21580,23870,25450,26620],'msr':[16470,19644,21760,23250,24510],'ebitda':[9460,10049,11670,12620,13570],'ebitdaal':[N,N,N,9760,10570],'ll':[2960,1671,2700,3160,4340],'capex':[4380,4730,4460,4550,4540],'fcl':[N,N,N,5210,6030]},
  'Claro':{'rec':[39730,42673,45759,48900,51812],'msr':[17340,20700,23800,26000,28215],'ebitda':[16530,17989,19666,21700,23387],'ebitdaal':[N]*5,'ll':[N]*5,'capex':[N]*5,'fcl':[N]*5},
 },
 'q':{
  'Vivo':{'rec':[15457,15757,16023],'msr':[N,10183,10437],'ebitda':[N,6581,7136],'ebitdaal':[N,N,N],'ll':[1261,1573,2456],'capex':[2047,2589,2561],'fcl':[N,N,2426]},
  'TIM':{'rec':[6812,6960,7069],'msr':[N,6360,6451],'ebitda':[N,3500,3701],'ebitdaal':[N,N,N],'ll':[828,1030,1113],'capex':[N,935,978],'fcl':[N,N,N]},
  'Claro':{'rec':[13326,13479,13820],'msr':[N,7449,7640],'ebitda':[5964,6054,6320],'ebitdaal':[N,N,N],'ll':[1476,1010,N],'capex':[N,N,N],'fcl':[N,N,N]},
 },
 'notes':[
  'Vivo 2021: EBITDA recorrente. Vivo 3T26: EBITDA e lucro incluem R$ 352 mi de venda de cobre.',
  'Vivo e TIM: receita móvel = receita de serviço móvel (MSR). Claro: receita móvel total, que pode incluir itens além do serviço. Vivo só divulga MSR comparável a partir de 2024 nas fontes usadas.',
  'TIM: EBITDA e lucro normalizados de 2023 em diante; 2021–2022 reportados. TIM 2021, 2023 e 2024 e Claro 2021 foram derivados das variações anuais publicadas (aproximados).',
  'Fluxo de caixa livre: Vivo = FCL após arrendamentos; TIM = OpFCF (EBITDA-AL − capex), conceito diferente. EBITDA-AL da TIM 2024–2025 = OpFCF + capex (cálculo nosso).',
  '1T26 = 1S26 − 2T26 e 9M26 − 1S26 (cálculo nosso). Claro não divulga capex, FCL nem lucro do Brasil de forma regular.'],
 'srcs':['vivo22','vivo23','vivo25','vivo2t','vivo3t','vivo9m','tim22','tim24','tim25','tim2t','tim3t','claro22','claro23','claro24','claro25','claro2t','claro3t']
}
D['fibra']={'x':['2022','2023','2024','2025','3T26'],'hp':[23.3,26.2,29.1,31.0,32.4],'conn':[5.5,6.2,6.96,7.8,8.4],'note':'Vivo. Casas passadas 2024 e clientes 2022 e 2024 derivados das variações anuais publicadas (aproximados).','srcs':['vivo22','vivo23','vivo25','vivo3t']}
rv=D['rem']['Vivo']
rv['years']=[['2021',6200,0,496,6696,'Aproximado: JCP e dividendos ≈ 101% do lucro + recompra de R$ 496 mi.'],['2022',5104,0,607,5711,'Dividendos e JCP declarados + recompra.'],['2023',4298,0,489,4787,'JCP 2.471 + dividendos 1.827 + recompra 489.'],['2024',5845,0,0,5845,'Aproximado: 2025 cresceu 9,1% a/a; sem abertura.'],['2025',2630,2000,1746.5,6376.5,'Payout 103,4% do lucro.'],['2026',3315,4000,0,7315,'JCP pago em abr (2.990) e a pagar em 15/12 (325); redução de capital em jul.']]
rv['srcs']=['vivo21','vivo22','vivo23','vivo25','vivo9m','px']
rt=D['rem']['TIM'];rt['years']=[['2024',N,N,N,3500,'Aproximado ("cerca de R$ 3,5 bi").'],['2025',N,N,N,4700,'Inclui JCP, dividendos e recompra.'],['2026e',N,N,N,5400,'Guidance R$ 5,3–5,5 bi (ponto médio).']];rt['srcs']=['timrem24','tim25','timrem','px']
json.dump(D,open(p,'w'),ensure_ascii=False,separators=(',',':'))
print(len(json.dumps(D)))
