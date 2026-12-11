"""Fase 3: junta os dados da Fase 3 no data.json (chave f3).
Uso: python fase3.py caminho/data.json caminho/reg.json
reg.json sai do reg2.py (ranking de provedores regionais, base Anatel)."""
import json,sys
p,rp=sys.argv[1],sys.argv[2]
D=json.load(open(p,encoding='utf-8'));R=json.load(open(rp,encoding='utf-8'))
S=D['sources']
S.update({
 'desk':{'n':'Claro compra a Desktop (InvestNews)','u':'https://investnews.com.br/negocios/claro-paga-r-4-bilhoes-pela-desktop-e-acelera-consolidacao-da-fibra-optica-no-interior/','d':'anúncio 22/03/2026'},
 'vero':{'n':'BTG: R$ 6,3 bi pela Vero faria sentido para a Vivo (Teletime)','u':'https://teletime.com.br/17/11/2026/btg-pactual-r-63-bi-pela-vero-faria-sentido-para-vivo-apesar-de-premio/','d':'17/11/2026'},
 'oimov':{'n':'Partilha da Oi Móvel entre TIM, Vivo e Claro (Teletime)','u':'https://teletime.com.br/14/12/2020/na-partilha-com-claro-e-vivo-tim-ficara-com-quase-metade-da-oi-movel/','d':'14/12/2020'},
 'vtal21':{'n':'BTG arremata 57,9% da InfraCo/V.tal por R$ 12,9 bi (Tecnoblog)','u':'https://tecnoblog.net/noticias/oi-vende-controle-da-companhia-de-fibra-infraco-por-r-129-bilhoes/','d':'07/07/2021'},
 'fib21':{'n':'Vivo vende metade da rede neutra (FiBrasil) por R$ 1,8 bi (Teletime)','u':'https://teletime.com.br/02/03/2021/vivo-vende-metade-da-rede-neutra-por-r-18-bi/','d':'02/03/2021'},
 'isys21':{'n':'FiberCo vira I-Systems após venda de 51% para a IHS (Teletime)','u':'https://teletime.com.br/16/11/2021/fiberco-vira-i-systems-apos-tim-concluir-venda-de-controle-para-ihs/','d':'16/11/2021'},
 'fib25':{'n':'Vivo conclui retomada do controle da FiBrasil (Teletime)','u':'https://teletime.com.br/12/11/2025/vivo-conclui-retomada-de-controle-da-fibrasil-por-r-858-milhoes/','d':'12/11/2025'},
 'fib26':{'n':'Vivo compra fatia remanescente da FiBrasil (Teletime)','u':'https://teletime.com.br/18/05/2026/vivo-compra-fatia-remanescente-e-passa-a-deter-100-da-fibrasil/','d':'18/05/2026'},
 'isys26':{'n':'TIM retoma controle da I-Systems (Teletime)','u':'https://teletime.com.br/11/02/2026/controle-da-i-systems-abre-possibilidades-na-banda-larga-diz-ceo-da-tim/','d':'11/02/2026'},
 'vtal26':{'n':'XP: quanto vale a V.tal e quem compraria (Teletime)','u':'https://teletime.com.br/10/09/2026/compra-v-tal-mercado-banda-larga/','d':'10/09/2026'},
 'mna':{'n':'M&A de banda larga desacelera; dados A&M 2020–2025 (Teletime)','u':'https://teletime.com.br/06/03/2026/ma-desacelera-mas-2026-pode-ser-ponto-de-virada-na-banda-larga/','d':'06/03/2026'},
 'torSP':{'n':'Brasil tem 81 mil torres com operadoras independentes (S&P/Kagan via Teletime)','u':'https://teletime.com.br/10/01/2024/brasil-tem-81-mil-torres-com-operadoras-independentes-estima-relatorio/','d':'out/2023'},
 'torMQ':{'n':'Macquarie conclui compra da IHS Brasil, agora Vertis Torres (Teletime)','u':'https://teletime.com.br/07/08/2026/macquarie-compra-ihs-vertis-torres/','d':'07/08/2026'},
 'torTIM':{'n':'TIM unifica contratos de 9 mil torres com a American Tower (Teletime)','u':'https://teletime.com.br/22/01/2026/tim-anuncia-acordo-para-novas-condicoes-e-unificacao-de-contratos-com-a-american-tower/','d':'22/01/2026'},
 'l5g':{'n':'Outorgas do leilão do 5G por operadora (Teletime)','u':'https://teletime.com.br/05/11/2021/outorgas-no-leilao-do-5g-somam-r-744-bilhoes-veja-valor-por-operadora/','d':'05/11/2021'},
 'l5gAB':{'n':'Leilão do 5G movimenta R$ 47,2 bi (Agência Brasil)','u':'https://agenciabrasil.ebc.com.br/economia/noticia/2021-11/primeiro-leilao-do-5g-movimenta-r-4679-bilhoes','d':'nov/2021'},
 'l700':{'n':'Leilão de 700 MHz garante R$ 2 bi em investimentos (Agência Gov)','u':'https://agenciagov.ebc.com.br/noticias/202605/leilao-da-anatel-garante-r-2-bilhoes-em-investimentos-para-levar-sinal-de-celular-e-internet-a-rodovias-e-cidades-do-interior','d':'04/05/2026'},
 'lcron':{'n':'Anatel revê cronograma de leilões: 450 MHz, 6 GHz, 850 MHz (Mobile Time)','u':'https://www.mobiletime.com.br/noticias/11/12/2025/anatel-leilao-450-mhz-26/','d':'11/12/2025'},
 'l850':{'n':'TCU nega acordo na renovação do 850 MHz (Teletime)','u':'https://teletime.com.br/25/11/2026/tcu-nega-pactuacao-por-consenso-na-renovacao-das-faixas-de-850-mhz/','d':'25/11/2026'},
 'l5gcob':{'n':'Cobertura 5G chega a 2 mil cidades, acima do previsto (Agência Gov)','u':'https://agenciagov.ebc.com.br/noticias/202512/cobertura-5g-chega-a-mais-de-2-mil-cidades-e-avanca-em-ritmo-acima-do-previsto','d':'02/12/2025'},
 'l5ged':{'n':'Leilão do 5G: o que Claro, Vivo e TIM terão de cumprir (Tecnoblog)','u':'https://tecnoblog.net/especiais/leilao-do-5g-no-brasil-a-saga-ate-agora-e-o-que-falta-acontecer/','d':'edital de 2021'},
 'fr26':{'n':'Telefônica Brasil, Formulário de Referência 2026 (itens 4.4 a 4.7)','u':'https://ri.telefonica.com.br/','d':'posição de 31/12/2025'},
 'focus':{'n':'Boletim Focus de 07/12/2026 (IstoÉ Dinheiro)','u':'https://istoedinheiro.com.br/boletim-focus-07-dezembro-2026-selic-inflacao-pib','d':'07/12/2026'},
 'copom':{'n':'Copom mantém Selic em 13,75% na última reunião de 2026 (Forbes)','u':'https://forbes.com.br/forbes-money/2026/12/copom-mantem-selic-em-1375-ao-ano-na-ultima-reuniao-de-2026/','d':'dez/2026'},
 'pib25':{'n':'IBGE: PIB cresce 2,3% em 2025','u':'https://agenciadenoticias.ibge.gov.br/agencia-noticias/45969-pib-cresce-2-3-em-2025.html','d':'03/03/2026'},
 'ipca25':{'n':'IBGE: IPCA acumula 4,26% em 2025','u':'https://agenciadenoticias.ibge.gov.br/agencia-noticias/45613-ipca-em-dezembro-vai-a-0-33-e-acumula-4-26-em-2025.html','d':'09/01/2026'},
 'bcbSel':{'n':'Banco Central, histórico das taxas de juros (Copom)','u':'https://www.bcb.gov.br/controleinflacao/historicotaxasjuros','d':'2021 a 2026'},
 'siblis':{'n':'Siblis Research, múltiplos de telecom por região','u':'https://siblisresearch.com/valuation-multiples-by-industry/telecom-services/','d':'30/09/2026'},
})
F={}
# M&A: [data, comprador, alvo, tipo, EV R$ mi (100%), EV/EBITDA, clientes/HP (mil), EV por cliente R$, status, fonte, nota]
F['deals']=[
 ['2020-12','TIM, Vivo e Claro','Oi Móvel','Móvel',16500,None,36500,None,'Fechado (abr/2022)','oimov','Preço-base R$ 15,7 bi + R$ 0,8 bi de capacidade. TIM ~44%, Vivo ~33%, Claro ~22%. Base de 36,5 mi de acessos em out/2020; R$ 452 por acesso (cálculo nosso).'],
 ['2021-03','CDPQ','FiBrasil (50%)','Rede neutra',None,None,None,None,'Fechado','fib21','R$ 1,8 bi pela metade da rede neutra da Vivo.'],
 ['2021-07','BTG Pactual','V.tal/InfraCo (57,9%)','Rede neutra',None,None,None,None,'Fechado','vtal21','R$ 12,9 bi por 57,9% (parte em aporte primário).'],
 ['2021-11','IHS','I-Systems (51%)','Rede neutra',None,None,6400,None,'Fechado','isys21','R$ 1,68 bi; 6,4 mi de casas passadas (FTTH + FTTC).'],
 ['2025-07','Vivo','FiBrasil (50%)','Rede neutra',None,None,4600,None,'Fechado (nov/2025)','fib25','R$ 858 mi pela fatia do CDPQ: a Vivo volta a 75%.'],
 ['2026-02','TIM','I-Systems (51%)','Rede neutra',None,None,None,None,'Anunciado','isys26','R$ 950 mi pela fatia da IHS; TIM quer reintegrar até o fim de 2026.'],
 ['2026-02','Macquarie','IHS Brasil (Vertis Torres)','Torres',5000,None,None,None,'Fechado (ago/2026)','torMQ','US$ 952 mi (~R$ 5 bi) incluindo Colômbia; 8,7 mil torres no Brasil, ~R$ 575 mil por torre (cálculo nosso, aproximado).'],
 ['2026-03','Claro','Desktop','Fibra regional',4000,6.1,1200,3333,'Aguardando Cade/Anatel','desk','EV R$ 4 bi (R$ 2,4 bi de equity + R$ 1,6 bi de dívida); prêmio de 45%. Múltiplo 6,1x segundo o BTG.'],
 ['2026-05','Vivo','FiBrasil (24,99%)','Rede neutra',None,None,4600,None,'Fechado','fib26','R$ 458,7 mi: Vivo chega a 100%. Implica ~R$ 1,8 bi pelo equity total (cálculo nosso).'],
 ['2026-11','Vivo (em negociação)','Vero','Fibra regional',6300,6.9,1300,4846,'Rumor, não vinculante','vero','€ 1 bi segundo o jornal Expansión; 6,9x EBITDA 12m segundo o BTG; dívida líquida da Vero R$ 3 bi.'],
]
F['dealsN']=[['2020',15],['2021',35],['2022',34],['2023',20],['2024',17],['2025',14]]
F['dealsNote']='Transações de provedores e redes de fibra no Brasil, contagem da Alvarez & Marsal (135 de 2020 a 2025: 74 provedores inteiros, 48 redes de fibra, 13 outros ativos).'
F['comps']=[['Vero (Vivo, rumor)',6.9],['Desktop (Claro)',6.1],['Vivo em bolsa',None],['TIM em bolsa',None]]
F['vtal']='A XP estima a V.tal, última grande rede neutra independente, entre R$ 15 bi e R$ 30 bi; Claro, TIM ou Vivo seriam os compradores naturais, mas não há negociação anunciada. A Vivo disse em fev/2026 que não tem interesse.'
F['towers']={'rows':[['American Tower',22800,'out/2023','torSP'],['Highline',13500,'out/2023','torSP'],['SBA',11828,'out/2023','torSP'],['Vertis (ex-IHS, Macquarie)',8700,'ago/2026','torMQ']],
 'tot':81567,'note':'81,6 mil torres estavam com empresas independentes em out/2023 (S&P/Kagan). As operadoras alugam a maior parte do que usam: só os contratos de torres da TIM com a American Tower somam cerca de 9 mil torres, 30% do total da TIM, renovados até 2034 em jan/2026.'}
# leilões
F['auc5g']=[['Claro',1737],['Brisanet',1466],['Patria (Winity)',1427],['Vivo',1125],['TIM',1049],['Cloud2U',405],['Sercomtel',82],['Unifique',74],['Algar',65],['Surf',8]]
F['auc']=[
 ['2021-11','5G (700 MHz, 2,3 GHz, 3,5 GHz, 26 GHz)','Feito','R$ 47,2 bi no total: R$ 7,4 bi de outorga e o resto em compromissos de cobertura, Amazônia, escolas e limpeza da faixa de 3,5 GHz.','l5gAB'],
 ['2026-05','700 MHz (sobra devolvida pela Winity)','Feito','4 vencedoras regionais (Amazônia Serviços Digitais, Brisanet, Unifique, IEZ!). Só R$ 23 mi de outorga, mas R$ 2 bi de compromissos até 2030: 864 localidades e 6,5 mil km de rodovias.','l700'],
 ['2026','450 MHz (rural e IoT)','Depende do ecossistema','Previsto para 2026, condicionado à oferta de equipamentos.','lcron'],
 ['até 2028','850 MHz','Risco para as três','A faixa de 850 MHz de Vivo, Claro e TIM terá de ser licitada: o TCU negou em 25/11/2026 a renovação por acordo. Perder a faixa obrigaria a desmontar rede de 2G, 3G, voz e M2M. Leilão previsto para 2028.','l850'],
 ['até 2028','2,3 GHz, 2,5 GHz, 3,5 GHz (sobras) e 6 GHz','Planejado','Sobras do leilão do 5G e a faixa de 6 GHz (adiada de 2026 por falta de equipamentos).','lcron'],
 ['até 2032','26 GHz (sobras)','Planejado','Sobras da faixa milimétrica, sem demanda relevante até aqui.','lcron'],
]
F['cron5g']=[['jul/2022','Capitais e DF'],['jul/2025','Cidades com mais de 500 mil hab.'],['jul/2026','Mais de 200 mil'],['jul/2027','Mais de 100 mil'],['jul/2028','Metade das cidades com mais de 30 mil'],['jul/2029','Todas com mais de 30 mil']]
F['cron5gNote']='Cronograma resumido da obrigação de 3,5 GHz do edital do 5G, para Claro, Vivo e TIM (densidade de antenas cresce em cada etapa). Em dez/2025 a Anatel informou 2.019 municípios e 64,9% da população com 5G, acima da meta de 57,7% para 2027.'
# regionais
F['reg']=R
# contingências Vivo (FR 2026, posição 31/12/2025) [grupo, descrição, R$ mi, chance]
F['cont']=[
 ['Tributário','Ágio da compra da GVT e VPART (IRPJ/CSLL), 2011 a 2021: 7 autos somados',37032,'Possível'],
 ['Tributário','Ágios antigos (13 teleoperadoras, Navytree, TDBP), 2006 a 2012',1890,'Possível'],
 ['Tributário','ICMS e multas por obrigações acessórias e recarga pré-paga (2020)',4475,'Possível'],
 ['Tributário','PIS/COFINS: créditos extemporâneos de 2022',1157,'Possível'],
 ['Tributário','FUST: exclusão de interconexão e EILD da base',657,'Provável (provisionado)'],
 ['Regulatório','Ônus de renovação de autorizações e da concessão (Anatel), 7 ações',2269,'Misto'],
 ['Regulatório','Multa da Anatel com exigibilidade suspensa',663,'Remoto'],
 ['Cível','Marca "bina" (Lune) e patente do identificador de chamadas',None,'Possível, valor não estimado'],
]
F['contProv']=[['Regulatório (itens 4.4)',748.6],['Tributário (itens 4.4)',657.4],['Consumidor (cíveis em massa)',250.0],['Planos de expansão (PEX/PCT)',133.3]]
F['contNote']='Valores envolvidos informados pela própria Vivo no Formulário de Referência 2026, posição de 31/12/2025. "Possível" não é provisionado no balanço. O maior valor é a disputa sobre a amortização fiscal do ágio da GVT: somando os autos, R$ 37 bi, cerca de um terço do valor de mercado. Um dos autos aparece no FR como "R$ 2,237 milhões"; tratamos como R$ 2.237 milhões, coerente com os demais. TIM e Claro ficam para a próxima versão.'
# macro
F['macro']={'years':['2021','2022','2023','2024','2025','2026e','2027e','2028e'],
 'selic':[9.25,13.75,11.75,12.25,15.0,13.75,13.0,11.0],
 'ipca':[10.06,5.79,4.62,4.83,4.26,5.18,5.32,4.02],
 'pib':[4.8,3.0,3.2,3.4,2.3,1.7,0.71,None],
 'note':'Selic no fim de cada ano; 2026 já é a decisão de 09/12/2026. 2026e a 2028e = mediana do Focus de 07/12/2026 (IPCA e PIB de 2026 ainda são projeção). PIB de 2021 a 2024 com as revisões do IBGE.',
 'why':['Selic alta encarece a dívida e eleva a taxa de desconto: pesa mais em quem tem dívida (TIM, Brisanet, Unifique) e no múltiplo de todas.','IPCA alto ajuda o reajuste de planos (as operadoras reajustam perto da inflação), mas também corrige aluguel de torres, energia e salários.','PIB fraco em 2027 pressiona o pré-pago e a inadimplência; o pós-pago e a fibra costumam ser mais resilientes.'],
 'srcs':['bcbSel','copom','focus','pib25','ipca25']}
F['peers']={'rows':[['Ásia emergente',10.9,19.6],['Japão',9.5,21.3],['Mundo (mediana)',7.7,17.4],['Europa',6.8,17.7],['EUA',6.3,12.0]],'asof':'30/09/2026',
 'note':'Medianas de operadoras listadas com valor de mercado acima de US$ 100 mi (Siblis Research). Vivo e TIM vêm do painel Múltiplos, com preço de 10/12/2026 e EBITDA dos últimos 12 meses com arrendamentos; podem diferir um pouco da metodologia da Siblis.'}
# sensibilidade (Vivo) base
F['sens']={'ll':7167,'fcl':9572,'rec':59595,'capex':9270,'arpu':53.8,'churn':1.0,'tax':34,'px':34.7,'sh':3226.5,
 'note':'Modelo simplificado, em regime de 12 meses, sobre a Vivo. Base: FCL dos últimos 12 meses (R$ 9,6 bi), receita de 2025, capex de 2025 (15,6% da receita) e base pós-paga de telefones da Anatel. Churn base de 1,0% ao mês é hipótese nossa (a Vivo informou 0,97% em 2023). Receita extra vira EBITDA pela margem incremental e paga 34% de IR/CSLL.'}
D['f3']=F
json.dump(D,open(p,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('ok',len(json.dumps(F)))
