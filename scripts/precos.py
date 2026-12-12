"""Monta a chave 'precos' do data.json: planos de vitrine coletados nos sites.

Uso: python3 -I scripts/precos.py data.json
Linha: [operadora, tipo, plano, preco R$/mes, GB (fibra: Mega), o que inclui, fonte]
Tipos: Pós, Família, Controle, Pré, Digital, Fibra. Pré = recarga de 30 dias.
Para atualizar: editar ROWS (e ASOF) com a nova coleta e rodar de novo.
"""
import json, sys

ASOF = '12/12/2026'
V5 = '5G e Vivo Satélite (Starlink)'
ROWS = [
 # Vivo Pós (site oficial, SP)
 ['Vivo','Pós','Vivo Pós com Amazon',150,60,'Amazon Prime, roaming Américas, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Globoplay',165,60,'Globoplay, roaming Américas, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Spotify',165,60,'Spotify Premium, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Premiere',180,60,'Premiere, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Netflix',180,60,'Netflix Padrão, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Disney+',180,60,'Disney+ Padrão, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Pós','Vivo Pós com Travel',215,70,'Roaming Américas, Gemini 6 meses; '+V5,'pVivoPos'],
 ['Vivo','Família','Vivo Família 2 (2 linhas)',270,120,'Roaming Américas e Europa, Gemini 12 meses; '+V5,'pVivoPos'],
 ['Vivo','Família','Vivo Família 3 (3 linhas)',340,180,'Roaming Américas e Europa, Gemini 12 meses','pVivoPos'],
 ['Vivo','Família','Vivo Família 4 (4 linhas)',430,240,'Roaming Américas e Europa, Gemini 12 meses','pVivoPos'],
 ['Vivo','Família','Vivo Família 5 (5 linhas)',530,300,'Roaming Américas e Europa, Gemini 12 meses','pVivoPos'],
 # Vivo Controle
 ['Vivo','Controle','Vivo Controle 45 GB',59,45,'15 GB + 30 GB de bônus; Waze e Moovit sem descontar; '+V5,'pVivoCtl'],
 ['Vivo','Controle','Vivo Controle YouTube Premium',65,50,'YouTube Premium Lite; 20 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Amazon',70,48,'Amazon Prime; 18 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Saúde',85,50,'Vale Saúde Sempre (descontos em clínicas e exames); 20 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Educação',85,50,'Vivae (cursos online); 20 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Música',85,55,'Apple Music Individual; 25 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Netflix',90,55,'Netflix Padrão com anúncios; 25 GB + 30 GB de bônus','pVivoCtl'],
 ['Vivo','Controle','Vivo Controle Entretenimento',105,50,'Vivo TV Inicial; 20 GB + 30 GB de bônus','pVivoCtl'],
 # Vivo Pré
 ['Vivo','Pré','Vivo Pré R$ 35 (30 dias)',35,25,'Google One Lite, Vivo Satélite, descontos em farmácia','pVivoPre'],
 ['Vivo','Pré','Vivo Pré R$ 30 (30 dias)',30,20,'Vivo Satélite, descontos em farmácia','pVivoPre'],
 # Vivo Fibra
 ['Vivo','Fibra','Vivo Fibra 600 Mega',100,600,'Gemini 6 meses, Wi-Fi 6; fidelidade 12 meses','pVivoFib'],
 ['Vivo','Fibra','Vivo Fibra 700 Mega',150,700,'Gemini 6 meses, Wi-Fi 6','pVivoFib'],
 ['Vivo','Fibra','Vivo Fibra 1 Giga',200,1000,'Gemini 6 meses, Wi-Fi 6','pVivoFib'],
 ['Vivo','Fibra','Vivo Fibra 2 Giga',400,2000,'Wi-Fi 7, Gemini 6 meses','pVivoFib'],
 # TIM (site oficial; região padrão do site = RJ)
 ['TIM','Pós','TIM Black 70 GB',129.99,70,'1 streaming à escolha (troca mensal); roaming Américas; apps sociais ilimitados','pTimPos'],
 ['TIM','Pós','TIM Black Plus 80 GB',149.99,80,'1 streaming à escolha; roaming Américas','pTimPos'],
 ['TIM','Pós','TIM Black Premium 110 GB',169.99,110,'1 streaming à escolha; roaming Américas','pTimPos'],
 ['TIM','Família','TIM Black Família (2 linhas)',219.99,None,'Titular + 1 dependente','pTimPos'],
 ['TIM','Família','TIM Black Família Plus (3 linhas)',284.99,None,'Titular + 2 dependentes','pTimPos'],
 ['TIM','Família','TIM Black Família Premium (4 linhas)',314.99,None,'Titular + 3 dependentes','pTimPos'],
 ['TIM','Família','TIM Black Família VIP (6 linhas)',399.99,None,'Titular + 5 dependentes','pTimPos'],
 ['TIM','Controle','TIM Controle Fit Mensal 1.0',35,20,'15 GB + bônus; Aya Books, EXA Segurança','pTimCtl'],
 ['TIM','Controle','TIM Controle Fit Mensal 2.0',45,30,'20 GB + 10 GB promocionais; Aya, EXA Segurança','pTimCtl'],
 ['TIM','Controle','TIM Controle Smart 45 GB',64.99,45,'Preço do banner (texto da página diz R$ 58,99)','pTimCtl'],
 ['TIM','Pré','TIM Pré XIP Plus R$ 30 (30 dias)',30,16,'12 GB + 4 GB redes sociais; Prime Video (versão móvel)','pTimPre'],
 ['TIM','Fibra','TIM Ultrafibra 1 Giga',99.99,1000,'Apps Aya, TIM Games Club; débito automático','pTimFib'],
 ['TIM','Fibra','TIM Ultrafibra 700 Mega + Paramount+',109.99,700,'Paramount+','pTimFib'],
 ['TIM','Fibra','TIM Ultrafibra 800 Mega',129.99,800,'YouTube Premium','pTimFib'],
 ['TIM','Fibra','TIM Ultrafibra 1 Giga + HBO Max',159.99,1000,'HBO Max com anúncios','pTimFib'],
 # Claro
 ['Claro','Pós','Claro Pós 50 GB',124.90,50,'Passaporte (roaming), Google One ou iCloud+, Skeelo','pClaroPos'],
 ['Claro','Pós','Claro Pós 50 GB GeForce',164.90,50,'GeForce NOW','pClaroPos'],
 ['Claro','Pós','Claro Pós 100 GB',179.90,100,'Passaporte, nuvem, Skeelo','pClaroPos'],
 ['Claro','Pós','Claro Pós 150 GB',239.90,150,'Passaporte, nuvem, Skeelo','pClaroPos'],
 ['Claro','Pós','Claro Pós 200 GB',339.90,200,'Passaporte, nuvem, Skeelo','pClaroPos'],
 ['Claro','Controle','Claro Controle 50 GB',59.90,50,'15 GB + 35 GB de bônus; Amazon Prime 3 meses','pClaroCtl'],
 ['Claro','Controle','Claro Controle 55 GB',69.90,55,'20 GB + 35 GB de bônus; Amazon Prime 3 meses','pClaroCtl'],
 ['Claro','Controle','Claro Controle 55 GB GeForce',99.90,55,'GeForce NOW','pClaroCtl'],
 ['Claro','Pré','Claro Prezão R$ 30 (30 dias)',30,17,'3 GB de YouTube, WhatsApp e ligações ilimitadas','pClaroPre'],
 ['Claro','Fibra','Claro Fibra 750 Mega',99.90,750,'Globoplay, Claro Video, Skeelo; fidelidade 12 meses','pClaroFib'],
 # Digitais / MVNOs
 ['NuCel','Digital','NuCel 35 GB (rede Claro)',45,35,'5G, ligações e WhatsApp ilimitados, reserva de GB','pNuCel'],
 ['NuCel','Digital','NuCel 40 GB (rede Claro)',60,40,'Mesmos benefícios','pNuCel'],
 ['NuCel','Digital','NuCel 45 GB (rede Claro)',70,45,'Mesmos benefícios','pNuCel'],
 ['Inter Cel','Digital','Inter Cel 15 GB (rede Vivo)',30,15,'5G, WhatsApp, Waze e Moovit sem descontar','pInter'],
 ['Inter Cel','Digital','Inter Cel 20 GB (rede Vivo)',45,20,'Mesmos benefícios','pInter'],
 ['Inter Cel','Digital','Inter Cel 25 GB (rede Vivo)',55,25,'Mesmos benefícios','pInter'],
 # Fibra, outras em SP
 ['Outros','Fibra','Giga+ 600 Mega',99.99,600,'Globoplay com anúncios','pClaroFib'],
 ['Algar','Fibra','Algar 400 Mega',69.90,400,'Wi-Fi 6, instalação grátis','pClaroFib'],
]

SRC = {
 'pVivoPos': ('Vivo, planos Pós e Família (São Paulo)', 'https://vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/planos-pos-pago', 'Site oficial, coletado em '+ASOF),
 'pVivoCtl': ('Vivo, planos Controle (São Paulo)', 'https://vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/planos-controle', 'Site oficial, coletado em '+ASOF),
 'pVivoPre': ('Vivo, Vivo Pré', 'https://www.vivo.com.br/para-voce/produtos-e-servicos/para-o-celular/pre-pago/vivo-pre', 'Site oficial, coletado em '+ASOF),
 'pVivoFib': ('Vivo, planos Vivo Fibra (São Paulo)', 'https://www.vivo.com.br/para-voce/produtos-e-servicos/para-casa/internet/planos-de-internet-vivo-fibra', 'Site oficial, coletado em '+ASOF),
 'pTimPos': ('TIM, planos Pós (TIM Black)', 'https://www.tim.com.br/para-voce/planos/pos-pago', 'Site oficial (região padrão RJ), coletado em '+ASOF),
 'pTimCtl': ('TIM, planos Controle', 'https://www.tim.com.br/para-voce/planos/controle', 'Site oficial (região padrão RJ), coletado em '+ASOF),
 'pTimPre': ('TIM, TIM Pré', 'https://www.tim.com.br/para-voce/planos/pre-pago', 'Site oficial, coletado em '+ASOF),
 'pTimFib': ('MelhorPlano, TIM Ultrafibra em São Paulo', 'https://melhorplano.net/tim/tim-ultrafibra', 'Comparador; preços de 10/12/2026 (site da TIM não abriu)'),
 'pClaroPos': ('MelhorPlano, Claro Pós', 'https://melhorplano.net/claro/planos-claro/claro-pos', 'Comparador; preços de 11/12/2026; "a partir de R$ 124,90" confere com claro.com.br/celular'),
 'pClaroCtl': ('MelhorPlano, Claro Controle em São Paulo', 'https://melhorplano.net/planos-de-celular/plano-pos-pago', 'Comparador; preços de 11/12/2026; R$ 59,90 confere com claro.com.br/celular'),
 'pClaroPre': ('Claro, Prezão', 'https://www.claro.com.br/celular/planos-pre/prezao', 'Site oficial, coletado em '+ASOF),
 'pClaroFib': ('MelhorPlano, internet banda larga em São Paulo', 'https://melhorplano.net/internet-banda-larga/sp/sao-paulo', 'Comparador; preços de 01/12/2026'),
 'pNuCel': ('Nubank, NuCel: planos e benefícios', 'https://blog.nubank.com.br/nucel-vale-a-pena/', 'Blog oficial do Nubank, atualizado em 06/10/2026'),
 'pInter': ('Tecnoblog, Inter Cel reformula planos', 'https://tecnoblog.net/noticias/inter-cel-reformula-planos-e-amplia-opcoes-de-assinatura/', 'Notícia de 13/10/2025; último preço público encontrado'),
}

NOTES = [
 'Preço de vitrine para quem contrata hoje, sem aparelho; promoções, fidelidade e forma de pagamento mudam o valor efetivo.',
 'GB incluem bônus (portabilidade, promocional, redes sociais), que costumam ser temporários.',
 'Vivo e Claro: cidade de São Paulo. TIM: o site abre com a região do Rio de Janeiro e não mostra diferença por estado.',
 'Claro Pós e Controle e TIM Ultrafibra vêm de comparador (MelhorPlano), porque as páginas das operadoras não mostram a tabela sem login ou endereço.',
 'Família: preço total do grupo; GB é a soma das linhas. Pré: recarga que vale 30 dias.',
 'Inter Cel: último preço público encontrado é de out/2025.',
]

def main(path):
    d = json.load(open(path))
    for k, (n, u, dd) in SRC.items():
        d['sources'][k] = {'n': n, 'u': u, 'd': dd}
    d['precos'] = {'asof': ASOF, 'city': 'São Paulo (SP)', 'rows': ROWS, 'notes': NOTES}
    d.pop('plans', None)
    for k in ('planPos', 'planCtl'):
        d['sources'].pop(k, None)
    # seções removidas em 11/12/2026: retorno ao acionista e contingências
    d.pop('rem', None)
    for k in ('cont', 'contProv', 'contNote'):
        d.get('f3', {}).pop(k, None)
    # tira das Fontes o que nenhuma seção usa mais
    html = open(path.rsplit('/', 1)[0] + '/index.html' if '/' in path else 'index.html').read()
    body = json.dumps({k: v for k, v in d.items() if k != 'sources'}, ensure_ascii=False)
    used = lambda k: ('"%s"' % k) in body or ("'%s'" % k) in html
    d['sources'] = {k: v for k, v in d['sources'].items() if used(k)}
    json.dump(d, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    main(sys.argv[1])
