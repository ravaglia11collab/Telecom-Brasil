# Telecom Brasil: regras do projeto

Site estático que acompanha o setor de telecom no Brasil (Vivo, TIM, Claro e outras). Publicado pelo GitHub Pages.

## Arquitetura
- Um único `index.html` (CSS, layout e JS) e dados em JSON (`data.json`, `anatel.json`, `mun.json`, `munGeo.json`). Sem framework e sem build.
- Gráficos usam os helpers que já existem em `index.html`: `lineChart`, `barChart`, `mount`, `legend`, `ref`, `srcBlock`. Reutilize antes de criar outro.
- Scripts de coleta de dados ficam em `scripts/` (Python).
- Abrir localmente: `python -m http.server 8000` e depois http://localhost:8000. Só dar dois cliques no `index.html` não funciona, porque o `fetch` dos JSON é bloqueado.

## Design
- Moderno, limpo, estilo dashboard financeiro (referência: sites de research e asset management).
- **Fonte:** pilha `Tenorite, "Source Sans 3", "Segoe UI", sans-serif` (variável `--font`). A Tenorite é da Microsoft e não tem licença web gratuita: ela só aparece se estiver instalada no computador. Fora isso, vale a Source Sans 3, do Google Fonts. Use números tabulares em tabelas, KPIs e eixos.
- **Paleta Encore Asset Management** (tirada do site encore.am):
  - Dourado `#e8c547`: confirmado, é o logo.
  - Marinho `#170e34`, roxo profundo `#110036` e cinza `#707070`: **a confirmar com o manual de marca**, porque vieram de ícones do site.
  - Variáveis: `--brand` (marinho), `--gold` (dourado), `--acc` (destaque de interface).
- **Exceção:** cada operadora mantém a cor da marca nos gráficos (`--Vivo` roxo, `--TIM` azul, `--Claro` vermelho etc.). Não troque essas cores pela paleta Encore.
- Manter o modo claro e o modo escuro (`light-dark()`).

## Dados
- Todo número precisa ter fonte e data de referência visíveis. Use `ref()` e `srcBlock()`, e o campo `asof`/`d`.
- **Nunca invente dado.** Se não encontrar, marque como "a preencher" e liste para o usuário o que faltou.
- Só fontes gratuitas (Anatel Dados Abertos, RIs das empresas, imprensa que os reproduz).

## Forma de trabalhar
- O site evolui em fases. Antes de cada fase, faça um plano e espere aprovação.
