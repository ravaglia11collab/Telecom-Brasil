"""Monta a chave 'cadeia' do data.json: fluxos de pagamento, regras da Anatel,
linha do tempo de preços e a cadeia de valor (elos, ligações e geografia).

Uso: python3 -I scripts/cadeia.py data.json   (rodar depois de precos.py)
Conteúdo descritivo: só fatos com fonte; sem opinião.
"""
import json, sys

SRC = {
 'lgt': ('Lei Geral de Telecomunicações (Lei 9.472/1997), art. 129: preço livre', 'https://www.planalto.gov.br/ccivil_03/leis/l9472.htm', 'lei de 16/07/1997'),
 'rgc765': ('Anatel, Resolução 765/2023 (Regulamento Geral de Direitos do Consumidor)', 'https://www.normasbrasil.com.br/norma/resolucao-765-2023_451747.html', 'em vigor desde 02/09/2024'),
 'conexis24': ('Conexis: carga tributária do setor (Reforma Tributária)', 'https://www.reformatributaria.com/infraestrutura/telecom-brasil-tem-3a-maior-tributacao-do-mundo-reforma-pode-colocar-no-topo/', '02/11/2024'),
 'cbs26': ('Conexis sobre a CBS e o PIS/Cofins do setor (Teletime)', 'https://teletime.com.br/08/12/2026/telecom-carga-tributaria-conexis/', '08/12/2026'),
 'vum26': ('Claro, Oferta de Interconexão de Redes Móveis 2026 (VU-M do Ato Anatel 3.246/2023)', 'https://www.claro.com.br/files/104379/x/b50e4bf066/oferta-de-interconexao-redes-moveis_-2026.pdf', 'vigência 25/02/2026 a 24/02/2027'),
 'pgmc23': ('Novo PGMC: espectro e MVNO como mercados relevantes (Teletime)', 'https://teletime.com.br/26/10/2023/novo-pgmc-entra-em-consulta-com-exploracao-de-espectro-e-mvno-como-mercados-relevantes/', '26/10/2023'),
 'adVivo': ('Vivo conclui adaptação da concessão de telefonia fixa (Teletime)', 'https://teletime.com.br/11/04/2025/vivo-conclui-adaptacao-da-concessao-de-telefonia-fixa/', '11/04/2025'),
 'adOi': ('Oi finaliza adaptação da concessão de telefonia fixa (Teletime)', 'https://teletime.com.br/25/11/2024/oi-finaliza-processo-de-adaptacao-da-concessao-de-telefonia-fixa/', '25/11/2024'),
 'adClaro': ('Claro finaliza migração da concessão de telefonia fixa (Teletime)', 'https://teletime.com.br/05/01/2026/claro-finaliza-migracao-da-concessao-de-telefonia-fixa/', '05/01/2026'),
 'adAlgar': ('Algar, Anatel e TCU chegam a acordo pelo fim da concessão (Teletime)', 'https://teletime.com.br/07/05/2025/algar-anatel-e-tcu-chegam-a-acordo-pelo-fim-da-concessao/', '07/05/2025'),
 'reaj26': ('Vivo confirma reajustes de 2026 no móvel e na banda larga (Minha Operadora)', 'https://www.minhaoperadora.com.br/2026/02/vivo-confirma-reajuste-de-precos-para-movel-e-banda-larga.html', '23/02/2026'),
 'r20': ('Fim dos planos de celular de R$ 20 (Seu Dinheiro)', 'https://www.seudinheiro.com/2026/empresas/e-o-fim-dos-planos-de-celulares-de-r-20-por-que-as-operadoras-estao-deixando-ofertas-ultrabaratas-para-tras-giov/', '09/09/2026'),
 'bofa26': ('BofA: concorrência em telecom dá sinais de pressão (Eu Quero Investir)', 'https://euqueroinvestir.com/mercados/concorrencia-em-telecomunicacao-da-sinais-de-pressao-no-brasil-aponta-bofa', 'mai/2026'),
 'jll26': ('JLL, Data Center Brasil 2026', 'https://www.jll.com/en-us/insights/jll-report-points-record-number-new-data-centers-brazil-2026-pt-br', '14/08/2026'),
 'cabos26': ('Fortaleza terá 18º cabo submarino (O Povo)', 'https://www.opovo.com.br/noticias/economia/2026/01/21/fortaleza-tera-18-cabo-submarino-com-foco-em-ia.html', '21/01/2026'),
 'equip24': ('Anatel: Ericsson e Huawei dominam a infraestrutura 5G (Teletime)', 'https://teletime.com.br/21/05/2024/ericsson-e-huawei-dominam-mercado-de-infraestrutura-5g-no-brasil/', '21/05/2024'),
 'mvno26': ('Anatel: acessos de MVNOs autorizadas no 2T26 (Teletime)', 'https://teletime.com.br/17/07/2026/mvno-explode-2021-e-nicho-iot/', '2T26 (publ. 17/07/2026)'),
 'base10': ('Base móvel de outubro/2026 (Teletime, dados Anatel)', 'https://teletime.com.br/02/12/2026/base-movel-outubro/', 'out/2026 (publ. 02/12/2026)'),
}

# Quem paga o quê a quem. [de, para, o quê, como o preço se forma, regra, fontes]
FLOWS = [
 ['Cliente','Operadora','Mensalidade do plano (pré, controle, pós, fibra)','Preço de tabela definido por cada operadora; reajuste anual pelo índice do contrato','Livre (LGT art. 129); a Anatel regula a forma: oferta aberta a todos, reajuste no mínimo a cada 12 meses com 30 dias de aviso, fidelidade de até 12 meses',['lgt','rgc765']],
 ['Cliente','Governo','Impostos e fundos embutidos na conta (ICMS, PIS/Cofins, Fust, Funttel, Fistel, Condecine)','Alíquotas por lei; ICMS limitado a 17–18% desde 2022, com estados subindo a alíquota modal','Carga do setor de 29,4% (média mundial 11%), segundo a Conexis; na reforma, CBS de referência de 11,3% contra PIS/Cofins de 7,8% hoje',['conexis24','cbs26']],
 ['Operadora','Torreira','Aluguel de espaço em torre para as antenas','Contrato de longo prazo, por torre e por equipamento, reajustado por inflação','Negociado entre empresas. Ex.: TIM e American Tower unificaram 9 mil torres com contrato até 2034',['torTIM','torSP']],
 ['Operadora','Rede neutra','Uso da fibra de terceiros (por casa passada ou cliente conectado)','Contrato por acesso; a rede neutra ganha mais quanto mais operadoras usam a mesma fibra','Negociado; atacado de fibra fica sob o PGMC da Anatel quando há poder de mercado',['vtal26','isys26','pgmc23']],
 ['Operadora','Operadora','Interconexão: chamada que termina na rede da outra (VU-M) e roaming nacional','Valor por minuto de referência definido pela Anatel para quem tem poder de mercado','Regulado: VU-M 2026 de R$ 0,0150 a R$ 0,0178 por minuto, conforme a região (Ato Anatel 3.246/2023)',['vum26']],
 ['MVNO','Operadora','Atacado de rede (linhas e GB) para a operadora virtual','Contrato de atacado com a operadora hospedeira','Negociado; a Anatel passou a tratar MVNO como mercado relevante no PGMC. Ex.: NuCel na Claro, Surf na TIM, Inter Cel na Vivo',['pgmc23','mvno26','nucel']],
 ['Operadora','Governo','Espectro (frequências) e taxas por estação','Leilão da Anatel; no 5G, a maior parte foi paga em obrigações de investimento','Regulado: leilão do 5G movimentou R$ 47,2 bi em 2021',['l5gAB','l5ged']],
 ['Operadora','Conteúdo (OTTs)','Streaming e apps incluídos no plano (Netflix, Amazon Prime, Globoplay, Gemini)','Acordo comercial de revenda; o valor pago a cada OTT não é público','Livre. Os planos coletados mostram o que vem incluso em cada um',['pVivoPos','pVivoCtl']],
 ['Operadora','Fornecedores','Equipamentos de rede (antenas, rádio, núcleo) e aparelhos','Compra pelo capex; preços em dólar','Livre. No 5G: Ericsson 53,9%, Huawei 44,6%, Nokia 1,5% (Anatel, 2024)',['equip24']],
 ['Operadora','Data centers e cabos','Hospedagem (colocation), trânsito IP internacional e capacidade em cabo submarino','Aluguel por espaço e energia (MW) e por capacidade, em contratos longos','Livre',['jll26','cabos26']],
]

REG = [
 ['Celular (pré, controle, pós)','Autorização (regime privado)','Livre','Forma regulada: oferta pública, reajuste e fidelidade (RGC)',['lgt','rgc765']],
 ['Banda larga fixa','Autorização (regime privado)','Livre','Forma regulada (RGC); provedores pequenos têm regras mais leves',['lgt','rgc765']],
 ['Telefonia fixa (STFC) da antiga concessão','Concessão migrada para autorização: Oi (nov/2024), Vivo (abr/2025), Algar (acordo em mai/2025), Claro (jan/2026)','Tinha tarifa com teto; deixa de ter com a migração','Contrapartida em investimentos (Vivo: cerca de R$ 4,5 bi)',['adOi','adVivo','adAlgar','adClaro']],
 ['Atacado entre operadoras (interconexão, roaming, EILD, MVNO)','Regulado para quem tem poder de mercado (PGMC)','Valores de referência da Anatel (ex.: VU-M)','Garante acesso de MVNOs e provedores pequenos às redes',['vum26','pgmc23']],
 ['Espectro','Outorga por leilão','Preço do leilão, em dinheiro ou em obrigações','Ex.: 5G em 2021; renovação do 850 MHz em discussão',['l5gAB','l850']],
]

HIST = [
 ['14/12/2020','Oi Móvel é vendida para TIM, Vivo e Claro; o mercado móvel passa de 4 para 3 grandes (operação concluída em abr/2022)',['oimov']],
 ['2021','Leilão do 5G: R$ 47,2 bi, a maior parte em obrigações de investimento',['l5gAB']],
 ['02/09/2024','Entra em vigor o novo regulamento do consumidor (RGC, Res. 765/2023): fidelidade de até 12 meses, reajuste no mínimo a cada 12 meses e aviso de 30 dias',['rgc765']],
 ['nov/2024 a jan/2026','Concessões de telefonia fixa migram para autorização (Oi, Vivo, Algar, Claro); fim da tarifa regulada',['adOi','adVivo','adAlgar','adClaro']],
 ['jan a ago/2026','Vivo reajusta a fibra (jan e jun) e o móvel (abr e ago); Vivo Total reajustado pela inflação',['reaj26']],
 ['mai/2026','BofA aponta sinais de pressão competitiva: entrada de digitais e cortes pontuais em banda larga',['bofa26']],
 ['jun/2026','NuCel (Nubank, rede Claro) passa de 1 milhão de clientes',['nucel']],
 ['set/2026','TIM encerra o plano de R$ 20 (mínimo passa a R$ 30); Vivo e TIM deixam de dar WhatsApp sem descontar da franquia',['r20']],
 ['dez/2026','Reforma tributária: CBS de referência de 11,3% para o setor, contra PIS/Cofins de 7,8% hoje',['cbs26']],
]

# Cadeia de valor: elos
ELOS = [
 {'id':'ott','n':'Conteúdo e apps','s':'OTTs e big techs','faz':'Produzem o conteúdo e os serviços que geram a maior parte do tráfego (vídeo, redes sociais, nuvem, IA).',
  'quem':['Google','Meta','Netflix','Amazon','Microsoft'],'cobra':'Assinatura e publicidade direto do usuário; vendem pacotes para as operadoras incluírem nos planos.',
  'paga':'Data centers, cabos e trânsito IP; não pagam às operadoras pelo tráfego entregue ao cliente.',
  'num':[['Streaming incluso em planos coletados','Netflix, Amazon Prime, Globoplay, Disney+, Spotify, Gemini',['pVivoPos','pVivoCtl']]],
  'geo':'Globais; cópias do conteúdo ficam em data centers no Brasil, sobretudo em São Paulo.'},
 {'id':'cabo','n':'Cabos submarinos','s':'Ligação internacional','faz':'Ligam o Brasil aos EUA, Europa e África por fibra no fundo do mar.',
  'quem':['V.tal (Synapse)','EllaLink','GlobeNet','Telxius','consórcios de big techs'],'cobra':'Capacidade (Gbps) vendida ou alugada por longos prazos a operadoras e big techs.',
  'paga':'Construção e manutenção do cabo; estações de chegada.',
  'num':[['Pontos de chegada em Fortaleza (Praia do Futuro)','17 (um inativo); o 18º, Synapse da V.tal, liga EUA–Praia Grande–Fortaleza em 2029–30',['cabos26']]],
  'geo':'Fortaleza é o maior ponto de chegada de cabos das Américas; também Praia Grande (SP) e Rio.'},
 {'id':'dc','n':'Data centers','s':'Onde a informação mora','faz':'Prédios com servidores, energia e refrigeração que guardam e processam os dados (nuvem, bancos, IA).',
  'quem':['Ascenty','Scala','Odata','Equinix','Elea','AWS, Microsoft, Google'],'cobra':'Aluguel de espaço e energia (por MW), contratos de 10 a 15 anos.',
  'paga':'Energia, terreno e equipamentos; conexão às redes de várias operadoras.',
  'num':[['Vacância nacional','4%',['jll26']],['Capacidade pré-locada do que está em obra','56%',['jll26']],['Previsão','dobrar até 2030, cerca de US$ 17,4 bi de investimento',['jll26']]],
  'geo':'São Paulo (capital/Barueri) e Campinas somam 38% dos MW; Fortaleza tem 227 MW em construção.'},
 {'id':'fibra','n':'Fibra e redes neutras','s':'Backbone, backhaul e atacado','faz':'Levam o tráfego entre cidades e até as torres e bairros. Redes neutras alugam a mesma fibra para várias operadoras.',
  'quem':['V.tal (BTG)','I-Systems (TIM)','FiBrasil (Vivo)','Algar','redes das próprias operadoras'],'cobra':'Atacado por casa passada, cliente conectado ou capacidade.',
  'paga':'Obras de fibra e aluguel de postes às distribuidoras de energia.',
  'num':[['Valor estimado da V.tal (XP)','R$ 15 bi a R$ 30 bi',['vtal26']],['FiBrasil','100% Vivo desde mai/2026',['fib26']],['I-Systems','controle retomado pela TIM em fev/2026',['isys26']]],
  'geo':'Nacional; a V.tal herdou a rede da Oi (RJ, MG, Norte e Nordeste).'},
 {'id':'torre','n':'Torres','s':'Infraestrutura passiva do móvel','faz':'Donas das torres onde as operadoras instalam antenas; uma torre pode ter antenas de várias operadoras.',
  'quem':['American Tower','Highline','SBA','Vertis (ex-IHS, Macquarie)'],'cobra':'Aluguel por torre e equipamento, contratos longos reajustados por inflação.',
  'paga':'Terreno, energia e manutenção.',
  'num':[['Torres com empresas independentes','81,6 mil (out/2023)',['torSP']],['TIM com a American Tower','9 mil torres, contratos até 2034',['torTIM']]],
  'geo':'Todo o país, com mais densidade no Sudeste.','data':'towers'},
 {'id':'acesso','n':'Última milha e rede de rádio','s':'Até a casa ou o celular','faz':'Fibra até a casa (FTTH) e antenas 4G/5G até o celular.',
  'quem':['Vivo','Claro','TIM','Nio (V.tal)','regionais','Starlink (satélite)'],'cobra':'Faz parte do serviço vendido ao cliente.',
  'paga':'Equipamentos (Ericsson, Huawei, Nokia), instalação, espectro.',
  'num':[['Fornecedores do 5G (Anatel)','Ericsson 53,9%, Huawei 44,6%, Nokia 1,5%',['equip24']],['Leilão do 5G','R$ 47,2 bi, sobretudo em obrigações',['l5gAB']]],
  'geo':'Regionais fortes onde as grandes chegaram tarde: Nordeste (Brisanet), SC (Unifique), interior de SP (Desktop), Triângulo Mineiro (Algar).'},
 {'id':'oper','n':'Operadoras','s':'Têm o cliente e o espectro','faz':'Vendem celular, banda larga e TV; operam ou alugam a rede.',
  'quem':['Vivo','Claro','TIM','Brisanet','Unifique','Algar','Desktop (Claro)'],'cobra':'Mensalidade do cliente (ver Preços e planos).',
  'paga':'Torreiras, redes neutras, interconexão, espectro, impostos, OTTs, fornecedores.',
  'num':[['Linhas móveis (out/2026)','282,2 milhões, sendo 61 milhões de IoT',['base10']]],
  'geo':'Vivo nasceu no fixo de SP (Telesp); Claro herdou o cabo da Net nas capitais; TIM é sobretudo móvel.','data':'margens'},
 {'id':'mvno','n':'MVNOs e marcas digitais','s':'Operadoras virtuais','faz':'Vendem linhas com marca própria usando a rede de outra operadora.',
  'quem':['Surf (rede TIM)','NuCel (rede Claro)','Inter Cel (rede Vivo)','Datora','Telecall','Correios Celular (Surf)'],'cobra':'Plano mensal do cliente.',
  'paga':'Atacado à operadora hospedeira.',
  'num':[['Acessos de MVNOs autorizadas (2T26)','11,3 milhões; Datora 34,1%, Surf 30,3%, Telecall 13,9%',['mvno26']],['NuCel','mais de 1 milhão de clientes (jun/2026)',['nucel']]],
  'geo':'Nacional, sobre a cobertura da hospedeira.','data':'mvno'},
 {'id':'cli','n':'Cliente','s':'Pessoas, casas e empresas','faz':'Paga a conta, que inclui impostos e fundos.',
  'quem':['Pessoa física','Empresas','Máquinas (IoT/M2M)'],'cobra':'—','paga':'Mensalidade à operadora; impostos embutidos.',
  'num':[['Carga de impostos no setor','29,4% (Conexis); média mundial 11%',['conexis24']]],
  'geo':'Todo o país.'},
]
# elo -> elo (sentido do serviço) para o desenho
EDGES = [['ott','cabo'],['cabo','dc'],['ott','dc'],['dc','fibra'],['fibra','torre'],['fibra','acesso'],['torre','acesso'],['acesso','oper'],['oper','mvno'],['oper','cli'],['mvno','cli']]

# ligações societárias e de rede: [empresa, controlador/relação, elos onde atua, fonte]
LINKS = [
 ['Vivo','Telefónica (Espanha)',['oper','acesso','fibra'],'FiBrasil 100% Vivo desde mai/2026; hospeda a Inter Cel',['fib26']],
 ['TIM','Telecom Italia (Itália)',['oper','acesso','fibra'],'Retomou o controle da I-Systems (fev/2026); aluga torres da American Tower; hospeda a Surf',['isys26','torTIM']],
 ['Claro','América Móvil (México)',['oper','acesso'],'Comprou a Desktop (2026); hospeda a NuCel',['desk','nucel']],
 ['V.tal','BTG Pactual',['fibra','cabo','acesso'],'Rede neutra que herdou a fibra da Oi; dona da Nio; constrói o cabo Synapse',['vtal26','cabos26']],
 ['Vertis','Macquarie',['torre'],'Ex-IHS Brasil, comprada em ago/2026',['torMQ']],
 ['NuCel','Nubank',['mvno'],'Marca digital na rede da Claro',['nucel']],
 ['Surf','Independente',['mvno'],'Maior MVNO de pessoas; rede da TIM; base de marcas como Correios Celular',['mvno26']],
]

def main(path):
    d = json.load(open(path))
    for k, (n, u, dd) in SRC.items():
        d['sources'][k] = {'n': n, 'u': u, 'd': dd}
    d['cadeia'] = {'flows': FLOWS, 'reg': REG, 'hist': HIST, 'elos': ELOS, 'edges': EDGES, 'links': LINKS}
    json.dump(d, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    main(sys.argv[1])
