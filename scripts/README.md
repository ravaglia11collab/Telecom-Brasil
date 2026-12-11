# Scripts de dados do site do setor

Todos em Python 3, só biblioteca padrão. Rodam em /tmp/work e escrevem os JSON do site.

- rzip.py: lê um membro de um zip remoto da Anatel por range HTTP, sem baixar o zip inteiro.
- head.py: lista os membros de um zip remoto.
- agg.py: agrega acessos móveis e de banda larga por grupo econômico, mês e UF. Normaliza TELEFÔNICA/TELEFONICA e trata Oi.
- build2.py, mkdata.py, mkdata2.py: montam anatel.json, mun.json e data.json (fase 1).
- simp.py, simpm.py: simplificam a malha de estados e de municípios (base tbrugz/geodata-br).
- mkp2.py, cob.py, mvno.py, recl.py: dados da fase 2 (múltiplos/portabilidade/planos, cobertura 5G, MVNOs, reclamações via reclamacoes_contexto.csv).
- newtabs.js: código das abas da fase 2, já incorporado ao index.html.
- shot*.js: testes visuais com Playwright, servindo o site em localhost:8766.

Os caminhos /tmp/ana e /tmp/work são locais e precisam ser ajustados ao rodar em outra máquina.

Scripts das fases seguintes (rodam de qualquer pasta, sem caminhos fixos):

- planos_hist.py: histórico de planos pelo Wayback Machine. `fetch [Operadora]` baixa um snapshot por trimestre (dá para rodar uma operadora por processo, em paralelo); `text` gera o texto limpo para a curadoria. Saída em scripts/out/, que fica fora do git.
- merge_planos.py: junta os CSVs curados (um por operadora) em data.json → plansHist.
- merge_kpiq.py: junta os KPIs trimestrais (ARPU, churn, bases) em data.json → kpiQ.
- ma_bl.py: calcula alvos de M&A em banda larga (overlap e convergência com Vivo e TIM) e gera alvos.json.
- merge_mav.py: junta transações e capacidade dos compradores em data.json → mav.
- update_anatel.py: atualização incremental da Anatel, usada pelo GitHub Actions. Testada: reproduz exatamente os dados atuais.
- watch.py: avisa sobre releases novos na CVM e mudanças nas páginas de planos, e escreve o relatório do PR. O estado fica em scripts/state/.
