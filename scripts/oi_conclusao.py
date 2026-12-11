import json, sys
p = sys.argv[1]
D = json.load(open(p, encoding='utf-8'))
D['plansHist']['oi'] = {
 'Controle': [
  'Em 2020 e 2021 a Oi cobrava bem menos por GB que os concorrentes no Controle: nos trimestres com dado, o R$/GB de vitrine dela ficou de 68% a 88% abaixo da mediana de Vivo, TIM e Claro. No 4T21, por exemplo, foi R$ 1,00/GB contra R$ 8,50 dos pares. Isso confirma preço agressivo por GB.',
  'Depois da saída da Oi (2T22), o R$/GB de vitrine dos três grandes não subiu: Vivo −23%, TIM −1% e Claro −4%, comparando os quatro trimestres antes (2T21–1T22) com os quatro depois (3T22–2T23). O preço médio dos planos subiu pouco: Vivo R$ 64,88 → R$ 65,11 (+0,4%), TIM R$ 61,38 → R$ 64,25 (+5%) e Claro R$ 78,47 → R$ 80,52 (+3%). Ou seja: o cliente passou a pagar um tíquete um pouco maior na TIM e na Claro, mas levando mais GB, e o preço por GB não subiu em nenhuma das três.',
  'Ressalvas: os preços são de vitrine em São Paulo, sem descontos individuais nem reajuste de quem já é cliente (que esta base não capta). Os dados da Oi vêm de notícias, porque o site dela não ficou legível no Wayback. Há trimestres sem dado (ver "o que falta"), e promoções pontuais podem distorcer alguns pontos.'
 ],
 'Pós': [
  'No Pós, as linhas da Oi são quase todas ofertas especiais: Black Friday com 100GB por R$ 99,90 no 4T20 e GB dobrado no 4T21, além de planos ilimitados. Por isso a comparação do R$/GB com os pares não é limpa.',
  'Mesmo assim, o R$/GB de vitrine dos pares no Pós caiu entre antes e depois da saída da Oi (Vivo −31%, TIM −27%, Claro −11%). Não há sinal de alta de preço por GB após a consolidação.',
  'Ressalvas: preços de vitrine em São Paulo, dados da Oi vindos de notícias e trimestres sem dado.'
 ],
 'Pré': [
  'No Pré, os dados são esparsos para todas as operadoras, e muitas ofertas são semanais e foram normalizadas para 30 dias (cálculo nosso). Não há base suficiente para concluir sobre o efeito da saída da Oi neste segmento.'
 ],
}
json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('ok')
