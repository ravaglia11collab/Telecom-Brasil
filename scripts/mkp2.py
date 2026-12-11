import json,re
p='/mnt/project-files/site-setor/data.json';D=json.load(open(p))
S=D['sources']
S.update({
 'pxDM':{'n':'Dados de Mercado, cotações de fechamento','u':'https://www.dadosdemercado.com.br/acoes','d':'fechamento de 10/12/2026'},
 'vivo1t':{'n':'Vivo 1T26 via Teletime','u':'https://teletime.com.br/11/05/2026/vivo-amplia-lucro-em-19-no-primeiro-trimestre-com-pos-pago-e-banda-larga/','d':'1T26'},
 'vivo4t':{'n':'Vivo 4T25 via Mobile Time','u':'https://www.mobiletime.com.br/noticias/23/02/2026/vivo-4t25/','d':'4T25'},
 'tim1t':{'n':'TIM 1T26 via Teletime','u':'https://teletime.com.br/05/05/2026/tim-tem-lucro-de-r-821-milhoes-no-primeiro-tri-puxado-pelo-pos-pago/','d':'1T26'},
 'tim4t':{'n':'TIM 4T25 via BPMoney','u':'https://bpmoney.com.br/?p=392748','d':'4T25'},
 'timdiv':{'n':'TIM 3T26: dívida e caixa via Economic News Brasil','u':'https://economicnewsbrasil.com.br/2026/11/09/divida-da-tim-queda-caixa-livre/','d':'set/2026'},
 'port9':{'n':'Portabilidade set/26 (Anatel/ABR) via O Especialista Safra','u':'https://oespecialista.safra.com.br/analise/portabilidade-movel-claro-lidera-setembro-2026/','d':'set/2026'},
 'port7':{'n':'Portabilidade jan–jul/26 via Teletime','u':'https://teletime.com.br/14/08/2026/claro-vivo-tim-portabilidade/','d':'jan–jul/2026'},
 'planPos':{'n':'MelhorPlano, planos pós-pagos (São Paulo)','u':'https://melhorplano.net/planos-de-celular/plano-pos-pago','d':'preços de 09/12/2026'},
 'planCtl':{'n':'MelhorPlano, planos controle (São Paulo)','u':'https://melhorplano.net/planos-de-celular/plano-controle','d':'preços de 09/12/2026'},
 'anaCob':{'n':'Anatel, Dados Abertos: Meu Município, cobertura móvel','u':'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/meu_municipio/meu_municipio.zip','d':'nov/2021 a set/2025 (baixado em 11/12/2026)'},
 'anaRec':{'n':'Anatel, Dados Abertos: reclamações de consumidores','u':'https://www.anatel.gov.br/dadosabertos/paineis_de_dados/consumidor/consumidor_reclamacoes.zip','d':'baixado em 11/12/2026'},
})
D['mult']={
 'asof':'10/12/2026','srcs':['pxDM','vivo4t','vivo1t','vivo2t','vivo3t','vivo9m','vivo25','tim4t','tim1t','tim2t','tim3t','tim25','timdiv','timrem'],
 'cos':{
  'Vivo':{'tk':'VIVT3','px':34.70,'sh':3226.5,'ebitda':26617,'ebitdaal':21000,'ll':7167,'fcf':9572,'nd':13800,'ndx':-2420,'div':7315,
    'n':['Ações: 3.226,5 mi (Status Invest).','EBITDA LTM = 4T25 6.700 + 1T26 6.200 + 2T26 6.581 + 3T26 7.136; inclui R$ 352 mi de venda de cobre.','EBITDA pós-arrendamento LTM aproximado: EBITDA LTM menos ~R$ 5,6 bi de arrendamentos (proporção de 2025).','Lucro LTM = 4T25 1.877 + 1T26 1.261 + 2T26 1.573 + 3T26 2.456.','FCL LTM = 2025 9.153 − 9M25 ~6.868 + 9M26 7.287 (FCL depois de arrendamentos, juros e impostos).','Dívida líquida com arrendamentos R$ 13,8 bi; sem arrendamentos é caixa líquido de R$ 2,42 bi (set/26).','Proventos = pagos e a pagar em 2026.']},
  'TIM':{'tk':'TIMS3','px':21.63,'sh':2420,'ebitda':14151,'ebitdaal':11020,'ll':4304,'fcf':6030,'nd':11130,'ndx':-3390,'div':5400,
    'n':['Ações ≈ 2,42 bi (aproximado).','EBITDA LTM normalizado = 4T25 3.670 + 1T26 3.280 + 2T26 3.500 + 3T26 3.701.','EBITDA-AL LTM aproximado: proporção EBITDA-AL/EBITDA de 2025 (77,9%).','Lucro LTM normalizado = 4T25 1.340 + 1T26 821 + 2T26 1.030 + 3T26 1.113.','"FCL" da TIM aqui é o OpFCF de 2025 (EBITDA-AL − capex), antes de juros e impostos: não compare direto com a Vivo.','Dívida líquida R$ 11,13 bi em set/26 (consistente com 0,78x EBITDA, logo com arrendamentos). Sem arrendamentos: caixa líquido de R$ 3,39 bi em dez/25 (último dado aberto).','Proventos 2026 = ponto médio do guidance R$ 5,3–5,5 bi.']},
 },
 'fwd':'P/L projetado depende de consenso de analistas, que é pago. Referência pública: Itaú BBA via InfoMoney citou TIM a ~15x lucro 2026 em fev/2026, com preço mais baixo que o atual.'
}
D['port']={
 'months':['jan–jul','ago','set'],
 'net':{'Claro':[588,73,77],'Vivo':[84,None,5],'TIM':[-964,-137,-132]},
 'ytd':{'Claro':738,'TIM':-1233,'Regionais (Brisanet, Unifique, Surf)':338},
 'sep':{'Brisanet':21,'Unifique':10,'Surf':10},
 'mkt':'534 mil linhas portadas em set/26; 4,6 mi no ano (+17% a/a).',
 'notes':['Saldo = linhas recebidas − linhas perdidas, em mil.','Claro ago/26 = acumulado até set (738) − jan–jul (588) − set (77), cálculo nosso. Vivo ago/26 não publicado.','A ABR Telecom publica o total de portabilidades; o saldo por operadora sai da Anatel e da imprensa.'],
 'srcs':['port7','port9']
}
D['plans']={'asof':'09/12/2026','city':'São Paulo','rows':[
 ['TIM','Controle','Controle 40GB (fidelidade, cartão)',30.00,40],
 ['Vivo','Controle','Controle 40GB',45.00,40],
 ['Vivo','Controle','Controle 45GB',59.00,45],
 ['Claro','Controle','Controle 50GB (boleto)',59.90,50],
 ['Vivo','Controle','Controle 55GB + redes sociais',64.00,55],
 ['Claro','Controle','Controle 55GB (boleto)',69.90,55],
 ['TIM','Pós','Black 70GB',105.99,70],
 ['TIM','Pós','Black A Express 67GB',119.99,67],
 ['Claro','Pós','Pós 50GB',124.90,50],
 ['Vivo','Pós','Pós com Amazon Prime 60GB',150.00,60],
 ['Vivo','Pós','Pós com Globoplay 60GB',165.00,60],
 ['Vivo','Pós','Pós com Travel 70GB',215.00,70]],
 'notes':['GB incluem bônus de portabilidade e de redes sociais, que costumam ser temporários.','Preços de vitrine em São Paulo; promoções e fidelidade mudam o valor efetivo.','Planos família ficaram de fora para comparar uma linha só.'],
 'srcs':['planPos','planCtl']}
D['news']=[
 ['2026-12-10','Anatel nega pedido da Vivo contra proteções no mercado de IoT','https://teletime.com.br/10/12/2026/vivo-anatel-iot/','Regulação','Vivo'],
 ['2026-12-09','Anatel mantém regras de roaming em rodovias e de espectro após recursos da Vivo','https://teletime.com.br/09/12/2026/anatel-roaming-vivo-rue/','Regulação','Vivo'],
 ['2026-12-03','Claro encerra a TV por satélite (DTH)','https://teletime.com.br/03/12/2026/veja-no-boletim-teletime-o-fim-do-dth-da-claro/','Estratégia','Claro'],
 ['2026-12-02','Banda larga em outubro: Claro soma 1,2 mi com a Desktop; Starlink passa de 1 mi','https://teletime.com.br/02/12/2026/banda-larga-outubro-claro-starlink/','Mercado','Claro'],
 ['2026-11-30','Teles rejeitam proposta da Anatel de mudar limites de espectro','https://teletime.com.br/30/11/2026/teles-limites-de-espectro/','Regulação','Outros'],
 ['2026-11-18','Vivo e TIM: dividendos e reajustes animam analistas','https://teletime.com.br/18/11/2026/mercado-vivo-tim-dividendos-reajustes/','Mercado de capitais','Vivo'],
 ['2026-11-11','Unifique cresce receita no 3T26 com móvel','https://www.mobiletime.com.br/noticias/11/11/2026/unifique-cresce-receita/','Resultados','Unifique'],
 ['2026-11-10','Vivo fatura R$ 16 bi no 3T26 e lucro sobe 30%','https://teletime.com.br/10/11/2026/vivo-terceiro-trimestre-16-bilhoes/','Resultados','Vivo'],
 ['2026-11-09','TIM fatura R$ 7 bi no 3T26, mas lucro cai 7,8%','https://teletime.com.br/09/11/2026/tim-terceiro-trimestre-7-bilhoes/','Resultados','TIM'],
 ['2026-10-16','Qual a operadora líder em cada estado','https://www.minhaoperadora.com.br/2026/10/qual-e-a-operadora-preferida-em-cada-estado-um-panorama-das-27-ufs.html','Mercado','Outros'],
 ['2026-10-08','Oi tem prejuízo de R$ 36,4 bi em 2025; falência confirmada em agosto','https://www.teletime.com.br/08/10/2026/oi-2025-prejuizo-r-364-bilhoes/','Resultados','Oi'],
 ['2026-09-17','TIM aprova R$ 515 mi em JCP','https://teletime.com.br/17/09/2026/tim-515-milhoes-jcp-acoes-tesouraria/','Mercado de capitais','TIM'],
 ['2026-07-15','Anatel vê mudanças no topo do oligopólio móvel','https://teletime.com.br/15/07/2026/anatel-mudanca-oligopolio-movel/','Regulação','Outros'],
 ['2026-06-19','NuCel, do Nubank, passa de 1 milhão de clientes','https://teletime.com.br/19/06/2026/nucel-1-milhao/','MVNO','NuCel'],
]
D['asof']='2026-12-11'
json.dump(D,open(p,'w'),ensure_ascii=False,separators=(',',':'))
# MVNO / regional series
r=json.load(open('/tmp/work/mvno.json'));A=json.load(open('/mnt/project-files/site-setor/anatel.json'))
months=A['mov']['months']
groups={'Surf':['SURF TELECOM','SURF TELECOM SA'],'Algar':['ALGAR (CTBC TELECOM)'],'Brisanet':['BRISANET'],'Vero':['VERO'],'Unifique':['UNIFIQUE'],'Telecall':['Telecall'],'America Net':['America Net S.a.','AMERICA NET','America Net'],'Ligga':['LIGGA TELECOM'],'Datora':['DATORA'],'Next Level':['Next Level Telecom Ltda.'],'1NCE':['1NCE'],'Transatel':['TRANSATEL BRASIL LTDA']}
mv={'months':months,'ph':{},'m2m':{}}
for g,es in groups.items():
    for k in ['ph','m2m']:
        mv[k][g]=[sum(r.get(e,{}).get(k,{}).get(m,0) for e in es) for m in months]
A['mvno']=mv
c=json.load(open('/tmp/work/cob.json'));A['cob']={'nat':c['nat'],'last':c['last']}
json.dump(A,open('/mnt/project-files/site-setor/anatel.json','w'),ensure_ascii=False,separators=(',',':'))
# add 5G coverage to mun.json
M=json.load(open('/mnt/project-files/site-setor/mun.json'))
for code,row in M['mun'].items():
    cm=c['mun'].get(code,{})
    row[4:]=[[cm.get('VIVO5G',0),cm.get('CLARO5G',0),cm.get('TIM5G',0),cm.get('Todas5G',0),cm.get('Todas4G',0)]]
M['COB']=['Vivo','Claro','TIM','Todas','Todas4G'];M['cobLast']=c['last']
json.dump(M,open('/mnt/project-files/site-setor/mun.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok',{g:mv['ph'][g][-1] for g in groups})
