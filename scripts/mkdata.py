import json
uf=json.load(open('/tmp/work/uf.json'))
S={
 'vivo3t':{'n':'Release 3T26 Vivo via Visno/Teletime','u':'https://teletime.com.br/10/11/2026/vivo-terceiro-trimestre-16-bilhoes/','d':'3T26 (divulg. 10/11/2026)'},
 'vivo25':{'n':'Release 4T25 Telefônica Brasil','u':'https://www.newsfilecorp.com/release/284879/4Q25-Results-Telefonica-Brasil-S.A.','d':'2025 (divulg. 23/02/2026)'},
 'vivo9m':{'n':'Resultado 9M26 Vivo via Visno','u':'https://visnoinvest.com.br/news/16380/lucro-de-r-5-3-bi-telefonica-brasil-vivt3-divulga-resultado-do-9m26','d':'9M26 (divulg. 10/11/2026)'},
 'tim3t':{'n':'Release 3T26 TIM via Teletime','u':'https://teletime.com.br/09/11/2026/tim-terceiro-trimestre-7-bilhoes/','d':'3T26 (divulg. 09/11/2026)'},
 'tim25':{'n':'Resultado 2025 TIM via Teletime e BPMoney','u':'https://teletime.com.br/10/02/2026/tim-tem-lucro-de-r-43-bilhoes-em-2025-alta-de-374/','d':'2025 (divulg. 10/02/2026)'},
 'timrem':{'n':'Guidance TIM via InfoMoney','u':'https://www.infomoney.com.br/?p=3225979','d':'25/02/2026'},
 'claro3t':{'n':'América Móvil 3T26 via Brazil Stock Guide','u':'https://brazilstockguide.com/insights/claro-q3-2026-earnings-ebitda-mobile-growth/','d':'3T26 (divulg. out/2026)'},
 'claro25':{'n':'América Móvil 4T25 via Teletime','u':'https://teletime.com.br/10/02/2026/claro-soma-receita-de-r-518-bilhoes-em-2025-alta-de-59/','d':'2025 (divulg. 10/02/2026)'},
 'bris':{'n':'Release 3T26 Brisanet via Visno','u':'https://visnoinvest.com.br/news/16396/brisanet-brst3-registra-lucro-de-r-434-mi-no-3t26','d':'3T26'},
 'unif':{'n':'Release 3T26 Unifique via Visno','u':'https://visnoinvest.com.br/news/16415/unifique-fiqe3-registra-lucro-liquido-de-r-674-mi-no-3t26','d':'3T26'},
 'desk':{'n':'Resultado 2025 Desktop via Teletime','u':'https://teletime.com.br/17/03/2026/desktop-prioriza-rentabilidade-mas-lucro-cai-23-em-2025/','d':'2025 (divulg. 17/03/2026)'},
 'oi':{'n':'Oi 2025 via Teletime','u':'https://www.teletime.com.br/08/10/2026/oi-2025-prejuizo-r-364-bilhoes/','d':'2025 (divulg. 07/10/2026)'},
 'nucel':{'n':'NuCel 1 milhão via Teletime','u':'https://teletime.com.br/19/06/2026/nucel-1-milhao/','d':'jun/2026'},
 'anaShare':{'n':'Anatel, Relatório de Acompanhamento da Competição 2T26, via Teletime','u':'https://teletime.com.br/15/07/2026/anatel-mudanca-oligopolio-movel/','d':'2T26 (publ. 15/07/2026)'},
 'anaMov':{'n':'Anatel, acessos móveis jun/26, via Teletime','u':'https://teletime.com.br/03/08/2026/mercado-movel-chips-junho-2026/','d':'jun/2026'},
 'anaBL':{'n':'Anatel, banda larga fixa out/26, via Teletime','u':'https://teletime.com.br/02/12/2026/banda-larga-outubro-claro-starlink/','d':'out/2026'},
 'anaUF':{'n':'Anatel/Teleco por UF, via Minha Operadora','u':'https://www.minhaoperadora.com.br/2026/10/qual-e-a-operadora-preferida-em-cada-estado-um-panorama-das-27-ufs.html','d':'2026 (publ. 16/10/2026; mês não informado)'},
 'px':{'n':'Cotações de fechamento via Teletime','u':'https://teletime.com.br/18/11/2026/mercado-vivo-tim-dividendos-reajustes/','d':'18/11/2026'},
}
# DRE padronizada, R$ milhões. None = não divulgado. flags: lista de notas por célula
dre={
 'rows':[['rec','Receita líquida'],['msr','Receita de serviço móvel (MSR)'],['fixa','Receita fixa'],['b2b','B2B dados/TI/digital'],['ebitda','EBITDA'],['mg','Margem EBITDA'],['ebitdaal','EBITDA pós-arrendamento (sem IFRS 16)'],['mgal','Margem pós-arrendamento'],['ll','Lucro líquido'],['capex','Capex'],['capexr','Capex / receita'],['fcl','Fluxo de caixa livre']],
 'periods':{
  '2025':{
   'Vivo':{'src':'vivo25','rec':59595,'msr':38383,'fixa':17266,'b2b':5542,'ebitda':24822,'ebitdaal':19395,'ll':6168,'capex':9270,'fcl':9153,
     'notes':{'fixa':'Soma FTTH 7.828 + B2B 5.542 + outros fixos 3.896 (cálculo nosso).'}},
   'TIM':{'src':'tim25','rec':26620,'msr':24510,'fixa':1330,'b2b':None,'ebitda':13570,'ebitdaal':10570,'ll':4340,'capex':4540,'fcl':6030,
     'notes':{'ebitda':'Normalizado.','ll':'Normalizado.','ebitdaal':'Aproximado: OpFCF 6.030 + capex 4.540.','fcl':'Conceito diferente: OpFCF = EBITDA-AL − capex (antes de juros e impostos).'}},
   'Claro':{'src':'claro25','rec':51812,'msr':28215,'fixa':20727,'b2b':None,'ebitda':23387,'ebitdaal':None,'ll':None,'capex':None,'fcl':None,
     'notes':{'msr':'Receita móvel total da Claro Brasil, não exatamente MSR.','fixa':'Fixa e outros.'}},
  },
  '3T26':{
   'Vivo':{'src':'vivo3t','rec':16023,'msr':10437,'fixa':4473,'b2b':1453,'ebitda':7136,'ebitdaal':None,'ll':2456,'capex':2561,'fcl':2426,
     'notes':{'ebitda':'Inclui R$ 352 mi de venda de ativos de cobre (não recorrente).','ll':'Inclui ganho com venda de cobre.'}},
   'TIM':{'src':'tim3t','rec':7069,'msr':6451,'fixa':430,'b2b':None,'ebitda':3701,'ebitdaal':None,'ll':1113,'capex':978,'fcl':None,
     'notes':{'ebitda':'Normalizado.','ll':'Normalizado.'}},
   'Claro':{'src':'claro3t','rec':13820,'msr':7640,'fixa':5360,'b2b':None,'ebitda':6320,'ebitdaal':None,'ll':None,'capex':None,'fcl':None,
     'notes':{'fixa':'Fixa e outros.'}},
  }
 }
}
small=[
 {'id':'brisanet','nome':'Brisanet','tk':'BRST3','tag':'Listada · fibra e 5G regional no Nordeste','src':'bris','per':'3T26',
  'kv':[['Receita líquida','R$ 492,6 mi (+14% a/a)'],['EBITDA','R$ 214,0 mi · margem 43%'],['Lucro líquido','R$ 43,4 mi'],['Capex','R$ 520,6 mi em 9M26 (guia R$ 700 mi no ano)'],['Dívida líquida','R$ 1.687,6 mi · 2,20x EBITDA'],['Banda larga','1,589 mi clientes'],['Móvel','1,179 mi clientes (+109 mil no tri)'],['ARPU B2C','R$ 93,13 (+6,8% a/a)']]},
 {'id':'unifique','nome':'Unifique','tk':'FIQE3','tag':'Listada · fibra em SC e MVNO/5G regional','src':'unif','per':'3T26',
  'kv':[['Receita líquida','R$ 360,0 mi (+17,6% a/a)'],['EBITDA','R$ 178,3 mi · margem 49,5%'],['Lucro líquido','R$ 67,4 mi (+4,0%)'],['Capex','R$ 110,5 mi (+46,2%)'],['FCL','R$ 73,2 mi'],['Dívida líquida','R$ 422,1 mi · 0,62x EBITDA'],['Banda larga','927,6 mil (+12,6%) · churn 1,48%/mês'],['Móvel','381,5 mil (+80,6%)']]},
 {'id':'desktop','nome':'Desktop','tk':'DESK3','tag':'Só histórico · controle comprado pela Claro','src':'desk','per':'2025',
  'kv':[['Receita líquida','R$ 1,22 bi (+8%)'],['EBITDA ajustado','R$ 654 mi · margem 54%'],['Lucro ajustado','R$ 154 mi (−23%)'],['Dívida líquida','R$ 1,6 bi c/ arrend. · 2,20x'],['Clientes','1,208 mi (+7%)'],['Casas passadas','4,8 mi (+8%)'],['Transação','Claro NXT comprou 72,83% por R$ 1,75 bi (R$ 20,63/ação); fechou em 01/10/2026; OPA para saída do Novo Mercado']]},
 {'id':'oi','nome':'Oi','tk':'OIBR3','tag':'Só histórico · falência confirmada em 25/08/2026','src':'oi','per':'2025',
  'kv':[['Receita líquida','R$ 3,4 bi (−59,2%), com operações descontinuadas'],['Oi Soluções (B2B)','R$ 1,6 bi (−9,8%)'],['Prejuízo','R$ 36,4 bi'],['Auditoria','Opinião adversa (PwC)'],['Destino da fibra','ClienteCo vendida, hoje Nio (V.tal): 3,33 mi acessos em out/26']]},
 {'id':'nucel','nome':'NuCel (Nubank)','tk':'MVNO · fechado','tag':'MVNO na rede da Claro, lançada em jan/2025','src':'nucel','per':'jun/2026',
  'kv':[['Clientes','Mais de 1 milhão (jun/2026)'],['Rede','Claro, com 5G'],['Distribuição','100% pelo app do Nubank (base de 115 mi+ clientes)'],['Por que importa','Distribuição de banco digital pressiona preço no pré/controle']]},
]
kpi={
 'cols':['Vivo','TIM','Claro'],
 'rows':[
  ['mov','Acessos móveis (mi)',[106.4,61.584,92.8],'num1'],
  ['pos','Pós-pago (mi)',[74.7,34.0,61.9],'num1'],
  ['pre','Pré-pago (mi)',[31.7,27.5,30.9],'num1'],
  ['pospct','% pós-pago',[None,None,None],'pct'],
  ['arpupos','ARPU pós ex-M2M (R$)',[53.8,55.4,None],'brl'],
  ['churn','Churn pós (%/mês)',[None,None,None],'pct'],
  ['hp','Casas passadas FTTH (mi)',[32.4,None,None],'num1'],
  ['ftth','Clientes fibra (mi)',[8.4,0.931,None],'num1'],
  ['take','Take-up FTTH',[None,None,None],'pct'],
  ['conv','% da base FTTH convergente',[66.7,None,None],'pct'],
  ['capexr','Capex / receita (3T26)',[16.0,13.8,None],'pct'],
 ],
 'notes':{'pre':'Vivo e Claro: pré = total − pós (cálculo nosso).','pos':'TIM: aproximado ("cerca de 34 mi").','conv':'Vivo: 5,6 mi convergentes / 8,4 mi FTTH (cálculo nosso).','capexr':'TIM: 978/7.069 (cálculo nosso).','churn':'Não veio nas matérias usadas; entra quando lermos os releases completos.','ftth':'TIM: TIM UltraFibra. Claro não abre a base de fibra no tri.'},
 'srcs':['vivo3t','vivo9m','tim3t','claro3t'],'per':'3T26'
}
radar={
 'share':[['Vivo',37.9],['Claro',33.2],['TIM',22.4],['Outros',6.5]],
 'mov':[['Vivo',85.36,19.76,26.75],['Claro',74.82,17.44,24.35],['TIM',54.33,7.53,15.59],['Algar',1.14,4.16,None],['Brisanet',1.06,None,0.1866],['Surf (MVNO)',2.07,1.44,None],['Vero (MVNO)',0.3672,None,None],['Unifique (MVNO)',0.3374,None,0.3377]],
 'movTot':{'total':277.8,'fones':219.83,'m2m':57.97,'g5':67.22},
 'bl':[['Claro',12.131,1.228],['Vivo',8.675,0.068],['Nio (ex-Oi)',3.332,0.021],['Brisanet',1.589,0],['Brasil TecPar',1.389,0.002],['Vero',1.288,-0.002],['Giga+',1.266,-0.010],['Starlink',1.037,0.043],['TIM',0.949,0.011],['Unifique',0.896,0.003],['Alares',0.857,0.065],['Algar',0.841,-0.001]],
 'blTot':57.12,
 'conc':[['90–100%',5452],['80–90%',114],['70–80%',4]],
}
ufs={'AC':[39.5,48.6,8.4,None,''],'AL':[31.4,33.5,32.8,None,''],'AP':[40.1,30.1,24.9,None,''],'AM':[45.7,42.1,11.3,None,''],'BA':[39.9,34.2,27.6,None,''],'CE':[33.4,29.5,28.8,6.5,'Brisanet 6,5%'],'DF':[33.2,39.8,23.4,None,''],'ES':[74.3,19.3,4.4,None,''],'GO':[32.3,44.6,20.8,None,''],'MA':[33.6,43.9,19.2,None,''],'MT':[49.7,35.4,12.9,None,''],'MS':[46.2,37.5,13.6,None,''],'MG':[52.0,21.0,19.9,3.5,'Algar 3,5%. Vivo: "mais de 50%" (aprox.)'],'PA':[43.4,33.1,21.0,None,''],'PB':[32.5,29.3,33.2,2.7,'Brisanet 2,7%'],'PR':[23.0,23.0,46.5,None,'Valores aproximados na fonte ("próximo a 23%", "pouco mais de 46%")'],'PE':[30.0,37.6,27.9,0.5,'Brisanet 0,5%'],'PI':[29.9,43.1,23.8,1.1,'Brisanet 1,1%'],'RJ':[33.6,36.9,24.5,None,''],'RN':[27.3,28.9,34.5,7.1,'Brisanet 7,1%'],'RS':[47.5,35.5,11.9,None,''],'RO':[21.1,63.9,12.1,None,''],'RR':[53.8,25.9,14.9,None,''],'SC':[31.2,23.1,37.7,2.7,'Unifique 2,7%'],'SP':[35.5,34.9,18.8,10.8,'MVNOs 5,8% + Algar 5,0%'],'SE':[72.7,17.5,8.4,None,''],'TO':[14.4,67.2,16.4,None,'']}
names={'AC':'Acre','AL':'Alagoas','AP':'Amapá','AM':'Amazonas','BA':'Bahia','CE':'Ceará','DF':'Distrito Federal','ES':'Espírito Santo','GO':'Goiás','MA':'Maranhão','MT':'Mato Grosso','MS':'Mato Grosso do Sul','MG':'Minas Gerais','PA':'Pará','PB':'Paraíba','PR':'Paraná','PE':'Pernambuco','PI':'Piauí','RJ':'Rio de Janeiro','RN':'Rio Grande do Norte','RS':'Rio Grande do Sul','RO':'Rondônia','RR':'Roraima','SC':'Santa Catarina','SP':'São Paulo','SE':'Sergipe','TO':'Tocantins'}
reg={'N':['AC','AP','AM','PA','RO','RR','TO'],'NE':['AL','BA','CE','MA','PB','PE','PI','RN','SE'],'CO':['DF','GO','MT','MS'],'SE':['ES','MG','RJ','SP'],'S':['PR','RS','SC']}
rem={
 'Vivo':{'tk':'VIVT3','px':35.56,'shares':3229,'sharesNote':'Ações ≈ LL 2025 / LPA 2025 (6.168/1,91), cálculo nosso.',
   'years':[['2024',None,None,None,5845,'Total aproximado: 2025 cresceu 9,1% a/a.'],['2025',2630,2000,1746.5,6376.5,'Payout 103,4% do LL.'],['2026',3315,4000,0,7315,'JCP pago em abr (2.990) e a pagar em 15/12 (325); redução de capital em jul.']],
   'extra':['JCP adicional de R$ 3.195 mi declarado para pagar até 30/04/2027.','Recompra autorizada de até R$ 1,0 bi até fev/2027.','Compromisso: distribuir ≥ 100% do lucro de 2024 a 2026; vence após 2026.'],'srcs':['vivo25','vivo9m','px']},
 'TIM':{'tk':'TIMS3','px':22.20,'shares':2420,'sharesNote':'Ações ≈ 2,42 bi (aproximado, sem conferir cancelamentos recentes).',
   'years':[['2025',None,None,None,4700,'Inclui JCP, dividendos e recompra; sem abertura.'],['2026e',None,None,None,5400,'Guidance R$ 5,3–5,5 bi (ponto médio).']],
   'extra':['Guidance 2026: EBITDA +6% a 8%, capex R$ 4,4–4,6 bi.','JCP de R$ 515 mi aprovado em set/2026.'],'srcs':['tim25','timrem','px']},
}
data={'asof':'2026-12-10','sources':S,'dre':dre,'small':small,'kpi':kpi,'radar':radar,'ufs':ufs,'names':names,'reg':reg,'rem':rem,'geo':uf}
json.dump(data,open('/mnt/project-files/site-setor/data.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok')
