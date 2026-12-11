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
