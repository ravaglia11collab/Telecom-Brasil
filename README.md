# Setor de telecom no Brasil

Site interativo com dados do setor de telecomunicações brasileiro: participação de mercado (Anatel), resultados das operadoras (RIs), múltiplos de valuation, portabilidade, planos, qualidade e cobertura, mapa por município (incluindo 5G) e notícias.

Usa só fontes gratuitas (Anatel Dados Abertos e relações com investidores das empresas). Cada número no site traz o link da fonte.

## O que tem em cada arquivo

| Arquivo | O que é |
|---|---|
| `index.html` | O site inteiro: textos, layout, cores e o código que desenha os gráficos e o mapa. |
| `data.json` | Dados das empresas: DRE, KPIs, fontes, proventos, múltiplos, portabilidade, planos, notícias. |
| `anatel.json` | Séries mensais da Anatel: acessos móvel e banda larga, por UF, MVNOs, cobertura, reclamações e o contorno dos estados. |
| `mun.json` | Acessos e 5G por município. |
| `munGeo.json` | Malha (contorno) dos municípios para o mapa. |
| `data.json` → chave `f3` | Dados da Fase 3 (M&A, torres, leilões, provedores regionais, contingências, macro, pares globais, sensibilidade), montados por `scripts/fase3.py`. |
| `alvos.json` | Provedores regionais de fibra avaliados como alvo de M&A para Vivo e TIM: acessos, overlap, convergência e acessos por município. Feito por `scripts/ma_bl.py`. |
| `data.json` → `plansHist` | Histórico trimestral de planos móveis desde 2020 (Wayback Machine), com link de cada página. Montado por `scripts/merge_planos.py`. Alimenta a aba **Pricing tracker** (`#precos`). Link direto para um segmento e trimestre: `?seg=Pós&q=2021T4#precos`. |
| `data.json` → `precos` | Foto atual dos planos (pós, família, controle, digitais, pré e fibra), coletada por `scripts/precos.py`. Aba **Preços e planos hoje** (`#planos`). |
| `data.json` → `cadeia` | Cadeia de valor, quem paga o quê a quem, regulação de preço e linha do tempo (`scripts/cadeia.py`). Abas **Cadeia de valor** (`#cadeia`) e **Preços e planos hoje**. |
| `data.json` → `kpiQ` | ARPU, churn, bases e receita trimestrais de 1T24 a 3T26, com fonte por número. Montado por `scripts/merge_kpiq.py`. |
| `data.json` → `mav` | Transações de provedores usadas no valuation dos alvos, caixa dos compradores e EBITDA dos provedores listados. Montado por `scripts/merge_mav.py`. |
| `calls/` | Página **Calls de resultado**: tom e temas das perguntas dos analistas nas teleconferências da Vivo e da TIM desde 2016 (`calls/index.html` lê `calls/data.json`). Classificação feita pelo Claude a partir das transcrições e áudios do RI das empresas. |
| `scripts/` | Scripts Python que baixam e montam os dados da Anatel e dos RIs (veja `scripts/README.md`). Não são necessários para ver o site. |
| `.github/workflows/update.yml` | Atualização automática diária (veja "Atualização automática" abaixo). |
| `.nojekyll` | Arquivo vazio que avisa o GitHub Pages para publicar os arquivos como estão. Não apague. |

## Como abrir no seu computador

O site lê os arquivos `.json` com `fetch`, e o navegador bloqueia isso quando você só dá dois cliques no `index.html`. Por isso é preciso um "servidor local", que é simples:

1. Baixe o repositório: no GitHub, botão verde **Code** → **Download ZIP**, e descompacte.
2. Abra um terminal dentro da pasta (no Windows: clique com o botão direito na pasta → "Abrir no Terminal").
3. Rode `python -m http.server 8000` (precisa ter Python instalado).
4. Abra no navegador: http://localhost:8000

Alternativa sem terminal: no VS Code, instale a extensão **Live Server** e clique em "Go Live".

Se o GitHub Pages estiver ligado (abaixo), nada disso é necessário para só ver o site.

## Onde mexer

**Cores.** Ficam no começo do `index.html`, no bloco `:root{ ... }`. Cada empresa tem uma variável com duas cores, a do modo claro e a do modo escuro, por exemplo:

```css
--Vivo:light-dark(#660099,#b46cf0);
```

Troque o código hexadecimal (`#660099`) pela cor desejada. Essas cores de operadora valem só para os gráficos.

As cores da interface seguem a paleta da Encore e ficam no mesmo bloco:

- `--brand`: marinho `#170e34`, usado no índice lateral e no tooltip.
- `--gold`: dourado `#e8c547`, usado nos destaques.
- `--bg`: fundo da página.
- `--card`: fundo dos cartões.
- `--ink`: texto.
- `--mut`: texto secundário.
- `--line`: linhas.

Os hex vieram do site da Encore, e só o dourado está confirmado (detalhes no `CLAUDE.md`).

**Fonte.** A pilha está na variável `--font`. O site usa a Tenorite se ela estiver instalada no computador; se não estiver, usa a Source Sans 3, que vem do Google Fonts pelo `<link>` do topo do `index.html`. A Tenorite é da Microsoft e não tem licença gratuita para uso na web.

**Dados.** Para atualizar um número, edite o `.json` correspondente (tabela acima). Cuidados:

- Mantenha a estrutura: aspas duplas nos nomes, vírgula entre itens, nenhuma vírgula depois do último item de uma lista.
- Números usam ponto como separador decimal (`12.5`, não `12,5`).
- Ao mudar um dado, atualize também o campo de data (`asof`) e a fonte (`src`/`u`) para o site continuar mostrando de onde veio.
- Se o site ficar em branco depois de uma edição, quase sempre é um erro de vírgula ou aspas no JSON. Cole o arquivo em um validador (por exemplo, jsonlint.com) para achar a linha.

**Textos e seções.** Ficam no `index.html`. Cada seção tem um `id` (`empresas`, `valuation`, `sensib`, `ma`, `macro`, `radar`, `mapa`, `regionais`, `espectro`, `riscos` etc.), que é também o link do índice lateral. O índice fica no bloco `<nav class="side">`; para mudar a ordem ou os grupos, edite ali e a lista `TABS` no fim do arquivo.

**Cor de destaque.** A variável `--acc` controla os botões ativos: marinho no modo claro, dourado no escuro. A borda do item selecionado no índice e a faixa dos KPIs usam `--gold`.

## Como colocar o site no ar (GitHub Pages)

O GitHub Pages publica o site de graça a partir deste repositório. É só fazer uma vez:

1. Neste repositório, clique em **Settings** (aba de cima, com ícone de engrenagem).
2. No menu da esquerda, clique em **Pages**.
3. Em **Build and deployment** → **Source**, escolha **Deploy from a branch**.
4. Em **Branch**, escolha **main** e a pasta **/ (root)**. Clique em **Save**.
5. Espere 1 a 2 minutos e recarregue a página. Aparece no topo: "Your site is live at https://ravaglia11collab.github.io/Telecom-Brasil/".

Depois disso, toda alteração salva na `main` (por exemplo, editando um arquivo direto no GitHub, com o ícone de lápis, e clicando em **Commit changes**) atualiza o site sozinha em 1 ou 2 minutos.

Atenção: o repositório é público, então o site e os dados ficam visíveis para qualquer pessoa com o link.

## Trabalhando em dupla

- Para dar acesso de edição a um colega: **Settings** → **Collaborators** → **Add people**, e digite o usuário GitHub dele.
- Para mudanças pequenas, editem direto no GitHub (ícone de lápis no arquivo).
- Para mudanças maiores, ou se quiserem revisar antes de publicar, criem um branch e abram um *Pull Request*; o site só muda quando o PR for aceito na `main`.

## Atualização automática

Todo dia, às 7h de Brasília, o GitHub Actions roda `.github/workflows/update.yml`. Ele nunca publica direto: quando encontra novidade, abre (ou atualiza) um Pull Request chamado "Atualização automática de dados", com um relatório do que mudou. O site só muda quando alguém aceita o PR (botão **Merge**).

| O quê | Como | Automático? |
|---|---|---|
| Acessos móvel e banda larga (Anatel): share, mapa, séries | `scripts/update_anatel.py` baixa o arquivo do ano e recalcula os meses | **Sim.** Mês novo ou revisão entra no PR. |
| Resultados trimestrais (Vivo, TIM, Brisanet, Unifique) | `scripts/watch.py` lê a base aberta da CVM e avisa quando sai um press-release novo, com o link do PDF | **Só o aviso.** Os números do PDF (ARPU, churn, receita) são lançados à mão, porque as tabelas dos PDFs mudam de formato. |
| Claro (América Móvil) | Não está na CVM | **Manual**, pelo relatório trimestral da América Móvil. |
| Preços de planos | `scripts/watch.py` lê as páginas atuais e compara pares GB/preço com a última execução | **Só o aviso**, e nem sempre: páginas montadas por JavaScript ou que bloqueiam robôs aparecem como "não lida" no relatório. |
| Planos antigos (histórico) e transações de M&A | Pesquisa com fonte por número | **Manual.** |

Para funcionar, faça uma vez no GitHub: **Settings → Actions → General → Workflow permissions**, marque **Read and write permissions** e **Allow GitHub Actions to create and approve pull requests**. Para rodar na hora: aba **Actions → Atualização de dados → Run workflow**.

## Limites conhecidos dos dados

- Claro não divulga capex, lucro líquido nem fluxo de caixa livre no Brasil.
- Churn não está disponível de forma comparável.
- O FCL da TIM é *operating free cash flow*, não comparável ao das outras.
- A NuCel aparece dentro da Claro nas bases da Anatel.
- Planos de preço: São Paulo, uma leitura por trimestre desde 2020, de páginas arquivadas no Wayback Machine e de notícias; trimestres sem página legível estão listados como "a preencher" no site.
- Pricing tracker: trimestre sem leitura (ou com leitura parcial, menos de 1/3 dos planos normais da operadora) repete o último dado visto, em linha tracejada e com aviso no tooltip; não é estimativa. As manchetes comparam o mesmo plano (mesma franquia ou mesmo preço) entre as duas últimas leituras; mudança do plano de entrada só entra se as leituras forem de trimestres seguidos e o plano de entrada tiver a mesma franquia nas duas (senão o ticker mostra "nova entrada").
- Curadoria: os CSVs de planos, convergência e resultados ficam em `scripts/data/` e são juntados ao `data.json` por `merge_planos.py`, `merge_conv.py` e `merge_fin.py`. A conclusão do caso Oi está em `scripts/oi_conclusao.py` e deve ser revista quando o histórico mudar.
- Claro (América Móvil) não divulga ARPU pós, pré, de fibra nem churn pós do Brasil, e arredonda o ARPU móvel para reais inteiros.
- Alvos de M&A: overlap, convergência e EV estimado são cálculo nosso (definições na própria aba). O EV é uma ordem de grandeza: média de transações passadas, sem prêmio, sinergias ou dívida do alvo.
- A Anatel publica dados mensais com defasagem; resultados das empresas são trimestrais.
