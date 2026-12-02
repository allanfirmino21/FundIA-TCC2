# FundIA

O FundIA analisa as demonstrações financeiras estruturadas que as companhias abertas
brasileiras entregam à Comissão de Valores Mobiliários (CVM). Ele calcula os indicadores em
código Python, usa um modelo de linguagem apenas para redigir uma narrativa em linguagem
acessível e confere os números identificados nessa narrativa com um auditor baseado em regras.
Cada número verificado recebe um veredito e a indicação da fonte contra a qual foi conferido.

Este repositório acompanha o Trabalho de Conclusão de Curso (TCC 2) do Bacharelado em Ciência de
Dados para Negócios da Universidade Federal da Paraíba (UFPB). Ele reúne o código, os testes e os
artefatos das avaliações descritas no trabalho. O texto do TCC não está incluído.

O sistema foi construído no TCC 1, cujo código está em
[allanfirmino21/TCC-1](https://github.com/allanfirmino21/TCC-1), e corrigido e avaliado no TCC 2.

**Distribuição pública e histórico de desenvolvimento.** O ramo `main` é uma distribuição
consolidada, com histórico Git próprio; o seu primeiro commit reproduz, byte a byte, o último
estado do histórico de desenvolvimento. Esse histórico está publicado, com os identificadores
originais, nos ramos
[`historico-desenvolvimento`](https://github.com/allanfirmino21/FundIA-TCC2/tree/historico-desenvolvimento)
e
[`historico-emenda-2-coleta-por-empresa`](https://github.com/allanfirmino21/FundIA-TCC2/tree/historico-emenda-2-coleta-por-empresa)
e na tag `historico-original`; a release
[`v1.0.1`](https://github.com/allanfirmino21/FundIA-TCC2/releases/tag/v1.0.1) traz o mesmo
histórico em `git bundle`, com SHA-256. Os identificadores de commit citados no TCC e nos
artefatos (como `f41137d`) podem ser resolvidos nesses ramos. As mensagens de commit trazem as
linhas de coautoria acrescentadas pela ferramenta de inteligência artificial usada no
desenvolvimento, mantidas sem alteração. A correspondência, os meios de conferência e os
registros desse apoio estão em [PROVENIENCIA.md](PROVENIENCIA.md).

**Versões.** A [`v1.0.0`](https://github.com/allanfirmino21/FundIA-TCC2/releases/tag/v1.0.0)
identifica o código e os resultados experimentais do TCC 2; a
[`v1.0.1`](https://github.com/allanfirmino21/FundIA-TCC2/releases/tag/v1.0.1) acrescenta o histórico
de desenvolvimento e as análises retrospectivas, sem alteração funcional; a [`v1.1.0`](https://github.com/allanfirmino21/FundIA-TCC2/releases/tag/v1.1.0)
acrescenta o auditor 2.1, a concordância na formatação monetária e o painel de auditoria por
classe, feitos depois das avaliações e avaliados de forma exploratória em
[`avaliacao/reauditoria_auditor_21_2026-12-02/`](avaliacao/reauditoria_auditor_21_2026-12-02/REGISTRO.md).
Os resultados experimentais do TCC 2 continuam sendo os das versões 1.0 e 2.0 do auditor.

> O FundIA é um protótipo acadêmico. A análise gerada não constitui recomendação de investimento
> e não substitui a leitura do documento entregue à CVM.

## O que o sistema faz

- Resolve o código de negociação da B3 (por exemplo, `WEGE3`) para o código da companhia na CVM.
- Seleciona o formulário (ITR ou DFP) por data de referência e versão; sem indicação explícita,
  usa a referência mais recente e, nela, a maior versão.
- Baixa os dados abertos da CVM e extrai a demonstração do resultado, o balanço patrimonial e a
  demonstração dos fluxos de caixa.
- Calcula em código os indicadores: receita, lucro, variações, margem, EBITDA aproximado, dívida
  bruta e líquida, liquidez, indicadores bancários e a decomposição da variação do resultado.
- Redige uma narrativa em sete seções com o Gemini 2.5 Flash, a partir dos valores já calculados.
- Audita os valores monetários, percentuais e razões citados na narrativa e produz a trilha de
  auditoria.
- Apresenta o resultado numa aplicação web (FastAPI e React), com a trilha exportável em CSV.

## Arquitetura

O fluxo tem oito etapas, executadas por `modulos/orquestrador.py`:

| Etapa | Módulo | Função |
|---|---|---|
| 1. Identificação da companhia | `ticker.py` | Código de negociação para código CVM: mapa embutido, `dados/ticker_map.csv` e cadastro FCA da CVM |
| 2. Seleção do documento | `cvm.py` | Formulário por empresa, tipo, data de referência e versão |
| 3. Obtenção dos dados estruturados | `cvm.py` | Arquivo anual da CVM, recorte da empresa e verificação de consistência |
| 4. Extração das demonstrações | `extracao.py` | Resultado, balanço e fluxos de caixa, base consolidada e resultado individual |
| 5. Segmentação e indexação vetorial | `chunking.py` | Segmentos por demonstração, indexados no ChromaDB |
| 6. Recuperação em dois canais | `recuperacao.py` | Canal narrativo (só o cabeçalho, no caso dos documentos estruturados) e canal numérico (até três tabelas) |
| 7a. Cálculo determinístico | `metricas.py` | Indicadores e decomposição do resultado, sem modelo de linguagem |
| 7b. Redação da narrativa | `prompt2.py` | Gemini 2.5 Flash, temperatura 0,3, sete seções |
| 8. Auditoria dos números citados | `auditoria.py` | Veredito (`CONFERE`, `DIVERGENTE`, `NAO_ENCONTRADO` ou `IGNORADO`), classe de severidade (versão 2.1) e proveniência de cada valor |

Três pontos de projeto merecem destaque:
- **Separação entre cálculo e redação.** A redação recebe as métricas calculadas e o cabeçalho do
  documento. O canal numérico da recuperação não é enviado à redação; ele serve às respostas
  diretas avaliadas pelo protocolo RAGAS.
- **Três versões do auditor.** A versão 1.0 confere existência na fonte, sinal e direção. A
  versão 2.0, usada nas avaliações do TCC 2, verifica também se o valor monetário com rótulo
  reconhecido foi associado ao conceito certo. A versão 2.1, padrão desde a `v1.1.0` e avaliada
  só de forma exploratória, corrige quatro padrões de falso alarme da 2.0 e separa as
  divergências objetivas dos itens "a verificar" (associações conceituais duvidosas, que não
  contam como conformes). As versões anteriores são reproduzíveis por
  `auditar_narrativa(..., versao="1.0" | "2.0")`. Nenhuma verifica interpretações, relações
  causais ou afirmações sem número.
- **Caminho legado.** Quando o cálculo em código não encontra uma demonstração do resultado
  utilizável, o sistema recorre à extração pelo modelo (`prompt1.py`). As narrativas avaliadas no
  TCC 2 não usaram esse caminho.

**Interfaces**

| Interface | Arquivos | Trilha de auditoria |
|---|---|---|
| Aplicação web | `api.py` (FastAPI, progresso por SSE) e `frontend/` (React e Vite) | Sim, com exportação em CSV |
| Interface inicial | `app.py` (Streamlit) | Não |
| Relatório em PDF | `modulos/relatorio_pdf.py` | Não; contém as sete seções da narrativa |

## Requisitos

- Python 3.12.
- Node.js 20.19 ou superior (o Vite 8 exige `^20.19.0` ou `>=22.12.0`), para a aplicação web.
- Uma chave da API do Google Gemini.
- Acesso à internet. Na primeira execução, o sistema baixa o modelo de embeddings
  `paraphrase-multilingual-mpnet-base-v2` (cerca de 1 GB) e os arquivos da CVM.

## Instalação

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
npm install --prefix frontend
```

`requirements.txt` fixa as versões das dependências diretas. As dependências da avaliação RAGAS
ficam num ambiente separado, com resolução completa em `avaliacao/ragas/requirements_avaliacao.lock`
(ver [REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md)).

## Configuração

O código lê a chave da variável de ambiente `GEMINI_API_KEY`:

```bash
export GEMINI_API_KEY="<sua-chave>"          # Linux/macOS
$env:GEMINI_API_KEY = "<sua-chave>"          # Windows PowerShell
```

Também é possível gravar a chave, sozinha, num arquivo `api_key.txt` na raiz do projeto; `api.py`
a lê na inicialização. O arquivo [`.env.example`](.env.example) mostra a variável esperada, mas não
é carregado automaticamente. `api_key.txt`, `.env` e `.claude/` estão no `.gitignore` e não devem
ser versionados.

## Execução

**Aplicação web**, em dois terminais:

```bash
uvicorn api:app --port 8000
```

```bash
npm run dev --prefix frontend
```

A interface fica em `http://localhost:5173`. Ela analisa o documento mais recente da companhia; a
interface não oferece escolha de período.

**Interface inicial (Streamlit):**

```bash
streamlit run app.py
```

**Chamada direta, com período e versão definidos** (forma usada nas avaliações do TCC 2):

```python
from modulos.orquestrador import analisar

resultado = analisar("WEGE3", "ITR", periodo="2026-06-30", versao="1")
narrativa = resultado["analise"]["secoes"]
auditoria = resultado["analise"]["auditoria"]
```

## Testes

```bash
python -m unittest discover -s tests
```

A suíte tem 432 testes (na `v1.1.0`: 424 aprovados, 6 pulados e 2 com falha esperada, que
registram duas limitações aceitas do auditor 2.1), cobrindo métricas, auditoria, recuperação,
seleção de período e versão, regras da instrução de redação e os instrumentos da avaliação RAGAS. Ela usa dados sintéticos e
fixtures em `tests/fixtures/` e não chama a API do Gemini. Alguns testes carregam o modelo de
embeddings, que precisa estar disponível localmente ou ser baixado na primeira execução.

Para conferir os artefatos das avaliações, sem rede e sem chave:

```bash
python verificar_distribuicao.py
```

O script confere os SHA-256 registrados e os estados de código de `estados_avaliados/`, e recalcula
os resumos e as análises com os scripts originais. Os resultados estão em
[REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md).

Duas análises retrospectivas citadas no TCC (a reauditoria contrafactual do auditor e a contagem
das justificativas das recusas) estão em
[`analises_retrospectivas/`](analises_retrospectivas/PUBLICACAO.md), com os originais, versões
portáveis e instruções de reprodução, também sem rede e sem chave. Na `v1.1.0`, a reauditoria
contrafactual se reproduz com o invólucro de formatação histórica descrito em
`analises_retrospectivas/PUBLICACAO.md`, ou no checkout da `v1.0.1`.

A avaliação exploratória do auditor 2.1 está em
[`avaliacao/reauditoria_auditor_21_2026-12-02/`](avaliacao/reauditoria_auditor_21_2026-12-02/REGISTRO.md),
com scripts, resultados, respostas gravadas, capturas da interface e instruções de reprodução.

## Estrutura

```
api.py, app.py, config.py   aplicação web (FastAPI), interface Streamlit e constantes
modulos/                    as oito etapas do fluxo, a auditoria e o PDF
frontend/                   interface React (Vite)
tests/                      testes unitários e fixtures
dados/ticker_map.csv        mapa ticker -> código CVM (os demais arquivos de dados/ são baixados)
avaliacao/                  scripts, protocolos e artefatos das avaliações
estados_avaliados/          modulos/ nos estados de código usados nas avaliações (777b256/ desde a v1.1.0)
verificacao/                manifesto SHA-256 usado pelo verificador
analises_retrospectivas/    reauditoria contrafactual e contagem das justificativas (TCC 2)
verificar_distribuicao.py   conferência dos artefatos, sem rede e sem chave
NOTAS_DESENVOLVIMENTO.md    decisões de critério e histórico técnico
REPRODUTIBILIDADE.md        guia que liga cada avaliação ao seu estado de código e artefatos
PROVENIENCIA.md             relação entre esta distribuição e o histórico de desenvolvimento
```

Arquivos gerados e não versionados: `dados/cache/`, `dados/meta_*.csv`, `dados/fca_*.csv`,
`chroma_db/` e `avaliacao/ragas/runtime/`.

## Avaliações do TCC 2

As avaliações não usaram uma única versão do sistema. O código mudou ao longo do TCC 2, e cada
avaliação está associada ao estado do código em que foi executada. O guia
[REPRODUTIBILIDADE.md](REPRODUTIBILIDADE.md) traz, para cada uma, o commit do histórico de
desenvolvimento, a pasta de `estados_avaliados/` com o código correspondente, os scripts, os
artefatos e o grau de reprodutibilidade:
- demonstração do fluxo, com a versão do TCC 1;
- comparação pré-registrada entre o Gemini 2.5 Flash e o Gemini 2.5 Pro;
- validação manual em três rodadas (WEGE3, BBAS3 e ZAMP3);
- avaliação das respostas diretas pelo protocolo RAGAS, com verificação de exatidão e anotação de
  comportamento;
- execução exploratória;
- demonstração funcional da aplicação web;
- avaliação exploratória posterior do auditor 2.1 (`v1.1.0`), sobre narrativas congeladas.

O commit `f41137d` do histórico de desenvolvimento é a versão documentada no TCC 2. Nele, o
código do sistema é idêntico ao do commit `777b256`, a última alteração de código das
avaliações (27/09/2026), e ao desta distribuição até a `v1.0.1`; desde a `v1.1.0`, esse código está
em `estados_avaliados/777b256/modulos/`. Ele não é o commit de execução das avaliações.
Protocolos que chamam o auditor pela versão padrão (por exemplo, `avaliacao/experimento_flash_pro.py`)
devem ser reproduzidos no estado correspondente, ou com a versão do auditor fixada, e não com a
versão padrão mais recente.

Em resumo, nas condições examinadas, depois das correções, a leitura manual não encontrou número
divergente da fonte nem atribuído à conta errada nas narrativas da segunda e da terceira rodadas
(141 de 141 e 150 de 150 números). Ainda assim, houve erros de interpretação com valores corretos,
o que mostra que a conformidade reportada pelo auditor mede a procedência dos números, e não a
correção da análise.

## Limitações

- Cobre apenas documentos ITR e DFP disponíveis no Portal de Dados Abertos da CVM; as avaliações
  do TCC 2 usaram apenas ITR.
- O código presume valores em milhares de reais e não lê o campo `ESCALA_MOEDA`.
- O EBITDA é uma aproximação declarada e pode divergir do valor divulgado pela companhia.
- O auditor não verifica o conceito de percentuais e razões, o período, a base contábil, a
  interpretação nem afirmações sem número.
- A avaliação do auditor 2.1 é retrospectiva, sobre os casos que motivaram as correções, e não
  estima o desempenho em narrativas inéditas; duas regras de classificação foram delimitadas
  depois de observado o corpus.
- A narrativa depende de um modelo proprietário e não determinístico; os modelos `gemini-2.5-*`
  podem deixar de estar disponíveis.
- Nenhuma avaliação mediu se a análise é compreensível ou útil para o investidor.

## Licença e citação

O código e a documentação de autoria do projeto estão sob a licença MIT (ver [LICENSE](LICENSE)).
Os metadados de citação estão em [CITATION.cff](CITATION.cff).

A licença MIT não se aplica a materiais de terceiros incluídos no repositório:
- os dados e documentos da CVM copiados em `avaliacao/` e `tests/fixtures/`, que são dados
  públicos do [Portal de Dados Abertos da CVM](https://dados.cvm.gov.br), sujeitos às condições da
  fonte e preservados como evidência;
- os textos gerados pelos modelos Gemini, preservados como evidência das avaliações;
- as dependências instaladas por `requirements.txt` e `frontend/package.json`, cada uma com a sua
  licença;
- o arquivo `frontend/src/assets/vite.svg`, proveniente do modelo de projeto do Vite.

## Contexto acadêmico

- Autor: Allan Vitor Sousa Firmino
- Orientador: Prof. Dr. Hilton Martins de Brito Ramalho
- Curso: Bacharelado em Ciência de Dados para Negócios, Centro de Ciências Sociais Aplicadas, UFPB
- Ano: 2026
