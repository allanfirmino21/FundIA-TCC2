# Proveniência da distribuição pública do FundIA (TCC 2)

Este documento explica a relação entre a distribuição pública (ramo `main`) e o histórico Git em
que o FundIA foi desenvolvido, e indica como conferir essa relação.

## 1. Distribuição pública e histórico de desenvolvimento

O ramo `main` é uma **distribuição consolidada**, com histórico Git próprio. Ele começa em
`d69e583`, de 22/11/2026, e não contém os commits do desenvolvimento.

O FundIA foi desenvolvido em outro repositório Git, com 48 commits na linha principal, de
30/08/2026 a 22/11/2026, e um ramo auxiliar com 1 commit. Desde 01/12/2026, **esse histórico
está publicado neste repositório**, com os identificadores originais, em dois ramos e uma tag:

| Referência | Aponta para | Conteúdo |
|---|---|---|
| ramo [`historico-desenvolvimento`](https://github.com/allanfirmino21/FundIA-TCC2/tree/historico-desenvolvimento) | `29aa6b1` | linha principal do desenvolvimento (48 commits) |
| ramo [`historico-emenda-2-coleta-por-empresa`](https://github.com/allanfirmino21/FundIA-TCC2/tree/historico-emenda-2-coleta-por-empresa) | `a83a78c` | ramo auxiliar de 28/09/2026 (1 commit fora da linha principal) |
| tag anotada `historico-original` | `29aa6b1` | ponto fixo de citação do histórico |

Os commits podem ser consultados diretamente, por exemplo em
https://github.com/allanfirmino21/FundIA-TCC2/commit/269f3f1. Para conferência offline, a
release [`v1.0.1`](https://github.com/allanfirmino21/FundIA-TCC2/releases/tag/v1.0.1) traz um
`git bundle` só com os dois ramos e o seu SHA-256:

```
sha256sum -c FundIA-TCC2_historico_desenvolvimento_2026-12-01.bundle.sha256
git bundle verify FundIA-TCC2_historico_desenvolvimento_2026-12-01.bundle
git clone FundIA-TCC2_historico_desenvolvimento_2026-12-01.bundle historico
```

O histórico foi publicado sem reescrita: mensagens, datas, autoria e hashes são os originais.
Até 01/12/2026 ele ficou fora do repositório porque 48 das 49 mensagens de commit trazem linhas
de coautoria (`Co-Authored-By`) acrescentadas automaticamente pela ferramenta de inteligência
artificial usada no desenvolvimento (Claude, da Anthropic, no Claude Code). Essas linhas foram
mantidas como estavam. O apoio dessa ferramenta também está registrado nos documentos em que
ocorreu, sem alteração; por exemplo, em `avaliacao/ragas/PROTOCOLO_RAGAS_TCC2.md`,
`avaliacao/ragas/avaliacao_tcc2/comportamento/CONVENCOES_ANOTACAO_COMPORTAMENTO.md` e
`avaliacao/ragas/avaliacao_tcc2/revisao_gabaritos/REVISAO_HUMANA_GABARITOS.md`.

**Os commits citados no TCC, neste repositório e nos artefatos** (identificadores como `f41137d`
ou `777b256`) pertencem a esse histórico e podem ser resolvidos nos ramos acima. Os artefatos
congelados continuam citando esses identificadores. A seção 4 dá a correspondência de cada um.

## 2. O que pode ser conferido

| Relação | Como conferir |
|---|---|
| A árvore do primeiro commit público (`d69e583`) é idêntica, byte a byte, à do último commit do histórico de desenvolvimento (`29aa6b1`) | `git rev-parse d69e583^{tree} origin/historico-desenvolvimento^{tree}` deve imprimir duas vezes `21306229abad686b2fe526fc0de1939b0e8e4657` |
| Os commits citados existem no histórico, com mensagem, data e autoria | `git fetch origin historico-desenvolvimento historico-emenda-2-coleta-por-empresa` e `git show <commit>` |
| Cada pasta de `estados_avaliados/` é o diretório `modulos/` do commit indicado | O hash de árvore do Git da pasta deve coincidir com a coluna "Árvore de `modulos/`" da seção 4 |
| O código de `777b256` a `29aa6b1` é o `modulos/` da raiz até a `v1.0.1` e está em `estados_avaliados/777b256/modulos/` desde a `v1.1.0` | Hash de árvore `ed0f5af5b126287861a11d17cc9e56f79545f37c` |
| O `modulos/` da raiz, desde a `v1.1.0`, traz o auditor 2.1 e a concordância em `formatar_moeda`, posteriores às avaliações | Hash de árvore `3563b870e3e4b6031ecdce561e833658ee692b9d` |
| Os artefatos das avaliações não foram alterados | SHA-256 registrados nos manifestos e em `verificacao/ragas_congelados_d78d5a5.sha256` |
| Os resumos e as análises decorrem dos artefatos | Recálculo pelos scripts originais, sem alterá-los |

`python verificar_distribuicao.py` faz as conferências de conteúdo sem rede e sem chave de API.
Só a árvore de `d69e583` é conferida com o Git. As conferências que envolvem os ramos de
histórico (primeira linha, para `historico-desenvolvimento`, e segunda linha) exigem buscá-los
ou usar o bundle da release `v1.0.1`.

O hash de árvore do Git depende apenas dos nomes e do conteúdo dos arquivos, não das mensagens de
commit. Por isso a correspondência de conteúdo pode ser conferida mesmo sem o histórico. Com os
ramos de histórico, também os identificadores de commit, as datas e os títulos da seção 4 podem
ser conferidos.

## 3. Correspondência entre as avaliações e o código

O código do sistema fora de `modulos/` (`api.py`, `app.py`, `config.py` e `frontend/`) não mudou
ao longo do histórico, por isso cada estado é representado apenas pelo seu `modulos/`. O script
`avaliacao/experimento_flash_pro.py` é o da coleta (`75dbfc4`) e não mudou depois dela; a versão
anterior, usada no piloto (`58e88f5`), não está no `main`, mas está no ramo
`historico-desenvolvimento`.

| Avaliação (Quadro D.1 do TCC) | Commits do histórico de desenvolvimento | Código no `main` |
|---|---|---|
| Demonstração do fluxo (4.1) | `1a08d00`, versão do TCC 1 | `estados_avaliados/1a08d00/modulos/` |
| Comparação Flash × Pro (4.4) | pré-registro `6a9fee9`; piloto `58e88f5`; coleta `75dbfc4` | `estados_avaliados/1a08d00/modulos/` (pré-registro) e `estados_avaliados/75dbfc4/modulos/` (piloto e coleta) |
| Validação manual, rodada inicial (4.2) | WEGE3: `75dbfc4` com alterações não versionadas; BBAS3: `183e69f`; ZAMP3: `504ce6d` | WEGE3: só o estado de base, `estados_avaliados/75dbfc4/modulos/`; BBAS3 e ZAMP3: `estados_avaliados/183e69f/modulos/` |
| Validação manual, segunda rodada (4.2) | `e4d96e1` | `estados_avaliados/e4d96e1/modulos/` |
| Validação manual, terceira rodada (4.2) | `c5f4464` com alterações depois registradas em `269f3f1` | `estados_avaliados/269f3f1/modulos/` |
| Respostas diretas, protocolo RAGAS (4.5) | sistema em `777b256`; instrumentos e artefatos de `b17ea73` a `9da5536` | `estados_avaliados/777b256/modulos/` (até a `v1.0.1`, `modulos/`) |
| Execução exploratória (4.2.2) | `8bf3994` | `estados_avaliados/777b256/modulos/` (até a `v1.0.1`, `modulos/`) |
| Demonstração funcional da aplicação web | `f41137d`, versão documentada no TCC | `estados_avaliados/777b256/modulos/` (até a `v1.0.1`, `modulos/`) |
| Avaliação exploratória do auditor 2.1 (4.3), posterior | não pertence ao histórico de desenvolvimento publicado; código na `v1.1.0` | `modulos/` |

**Terceira rodada.** A equivalência com `269f3f1` pode ser conferida com o histórico publicado:
o SHA-256 das alterações registrado em `execucao.json` (`83eac381…`) coincide com o de
`git diff c5f4464 269f3f1` nos quatro arquivos alterados, e os dois testes novos ainda não
versionados naquela execução coincidem com os de `269f3f1`.

**Estados de código que não podem ser recuperados integralmente.** A publicação do histórico
não os torna reproduzíveis, porque as alterações nunca foram versionadas:
1. **Rodada inicial da WEGE3:** `75dbfc4` com alterações não versionadas em `modulos/cvm.py`,
   `modulos/metricas.py` e `modulos/orquestrador.py`, sem diff nem hash das alterações.
2. **Execuções intermediárias** `*_v1_pos_cd_conta` (WEGE3, `657a225`) e `*_v1_pos_prompt2`
   (`870542e`): commits com alterações não versionadas, sem hash. As alterações de
   `_pos_prompt2` foram versionadas depois em `cea3018` e `0b05768`, sem hash que confirme a
   identidade.
3. **Primeira tentativa da decomposição** (`*_v1_pos_decomposicao`): `c5f4464` com alterações
   cujo SHA-256 (`d46a891d…`) está registrado, mas cujo texto nunca foi versionado.

**Limitação de outra natureza: a instrução da demonstração do TCC 1.** Ela foi transcrita no
TCC 1 sem acentos, o que impede comparar o seu hash com o da versão 1 da instrução, embora o
conteúdo coincida. Não se trata de estado de código perdido.

**Outros limites:**
- **Seis estados intermediários de `modulos/` não têm pasta em `estados_avaliados/`.** São
  etapas de correção que nenhuma avaliação usou como estado de execução (seção 4, "não
  incluído"); o código delas está nos commits do ramo `historico-desenvolvimento`.
- **Ramo auxiliar `a83a78c`** (28/09/2026, "Registrar emenda operacional da coleta RAGAS"): está
  fora da linha principal, publicado como `historico-emenda-2-coleta-por-empresa`, e é citado
  no relatório de fechamento da coleta e em dois testes.

O primeiro commit do histórico de desenvolvimento (`1a08d00`) tem a árvore
`e42f2c1c51776fa535bd232e8672b30aa493fb4f`, a mesma do commit `7f19e7f` do repositório público
[allanfirmino21/TCC-1](https://github.com/allanfirmino21/TCC-1), que pode ser conferido lá.

## 4. Commits do histórico de desenvolvimento

Títulos das mensagens como registrados; o corpo completo das mensagens, com as linhas de
coautoria, está nos commits do ramo `historico-desenvolvimento`. Árvores abreviadas em 12
caracteres.

| # | Commit | Data | Título da mensagem | Árvore raiz | Árvore de `modulos/` | Código na distribuição |
|---|---|---|---|---|---|---|
| 1 | `1a08d00` | 2026-08-30 | Baseline do TCC 2: pipeline deterministico com auditoria de fidelidade | `e42f2c1c5177` | `f4cd20febe91` | `estados_avaliados/1a08d00/modulos/` |
| 2 | `6a9fee9` | 2026-08-30 | Pre-registro do experimento Flash vs Pro (antes da coleta) | `d291a2d55452` | `f4cd20febe91` | `estados_avaliados/1a08d00/modulos/` |
| 3 | `58e88f5` | 2026-08-30 | Instrumentacao de telemetria e piloto WEGE3 do experimento Flash vs Pro | `a86eb5832d28` | `3bf40180a562` | `estados_avaliados/75dbfc4/modulos/` |
| 4 | `75dbfc4` | 2026-08-30 | Coleta completa do experimento Flash vs Pro (20 execucoes) e analise de cobertura | `2a74eae94b70` | `3bf40180a562` | `estados_avaliados/75dbfc4/modulos/` |
| 5 | `183e69f` | 2026-09-22 | Preparar pipeline para validação manual TCC2 | `02b3199f4a4b` | `6b23d723d033` | `estados_avaliados/183e69f/modulos/` |
| 6 | `504ce6d` | 2026-09-23 | Artefatos da validação manual: WEGE3 e BBAS3 (ITR 2026-06-30 v1) | `d8037824148f` | `6b23d723d033` | `estados_avaliados/183e69f/modulos/` |
| 7 | `657a225` | 2026-09-23 | Artefatos da validação manual: ZAMP3 (ITR 2026-06-30 v1) | `687e88438bf9` | `6b23d723d033` | `estados_avaliados/183e69f/modulos/` |
| 8 | `873e013` | 2026-09-25 | Garantir consistencia da base contabil na recuperacao | `4e7a2a27453d` | `f18043bf686b` | não incluído |
| 9 | `53ce987` | 2026-09-25 | Corrigir selecao hierarquica de aplicacoes financeiras | `bffde8992c4a` | `74879f39eb27` | não incluído |
| 10 | `870542e` | 2026-09-25 | Relatorio da validacao manual e evidencia pos-correcao da WEGE3 | `999c0cec74ac` | `74879f39eb27` | não incluído |
| 11 | `cea3018` | 2026-09-26 | Resumir resultado e caixa nas metricas e tirar tabelas do contexto narrativo | `7f2dbd37d577` | `de23563dfbc2` | não incluído |
| 12 | `0b05768` | 2026-09-26 | Ajustar regras do Prompt 2 e registrar narrativas regeneradas | `100034e500f0` | `7c1f2e542e3f` | não incluído |
| 13 | `6096ce4` | 2026-09-26 | Encontrar captacao no mercado aberto nas tres grafias da CVM | `a65ef7dee8be` | `8505d6eb0bfc` | não incluído |
| 14 | `cb73bf6` | 2026-09-26 | Identificar banco so pela receita de intermediacao financeira | `8cdd8ee115ac` | `57ae0e5c6f1c` | não incluído |
| 15 | `27dfdd5` | 2026-09-26 | Conferir o par conceito + valor na auditoria (versao 2.0) | `ec28edcc0e9d` | `f1dc75c68a6a` | `estados_avaliados/e4d96e1/modulos/` |
| 16 | `e4d96e1` | 2026-09-26 | Guardar fixtures e artefatos da validacao sem conversao de fim de linha | `d2cbaf3ac510` | `f1dc75c68a6a` | `estados_avaliados/e4d96e1/modulos/` |
| 17 | `c5f4464` | 2026-09-26 | Consolidar validacao manual final de WEGE3 BBAS3 e ZAMP3 | `d3488fa2aa4e` | `f1dc75c68a6a` | `estados_avaliados/e4d96e1/modulos/` |
| 18 | `269f3f1` | 2026-09-26 | Corrigir causalidade da narrativa com decomposicao do resultado | `c2e50d5cd0e0` | `2aa495241569` | `estados_avaliados/269f3f1/modulos/` |
| 19 | `777b256` | 2026-09-27 | Deduplicar arrendamentos pela hierarquia do CD_CONTA | `61fe2a238d4d` | `ed0f5af5b126` | `modulos/` |
| 20 | `b17ea73` | 2026-09-27 | Pre-registrar protocolo de avaliacao RAGAS do TCC2 | `ba95ea88f0bb` | `ed0f5af5b126` | `modulos/` |
| 21 | `a3f424f` | 2026-09-27 | Congelar dataset e instrumentos da avaliacao RAGAS | `4281e245c660` | `ed0f5af5b126` | `modulos/` |
| 22 | `fb13ba8` | 2026-09-27 | Preparar executor reprodutivel da coleta RAGAS | `f77c8d6f39d2` | `ed0f5af5b126` | `modulos/` |
| 23 | `10eee31` | 2026-09-29 | Congelar coleta experimental RAGAS do TCC2 | `60a49352ff8b` | `ed0f5af5b126` | `modulos/` |
| 24 | `203cbd8` | 2026-09-29 | Registrar emenda operacional da coleta RAGAS | `ad5b6bcffc7b` | `ed0f5af5b126` | `modulos/` |
| 25 | `2599523` | 2026-09-29 | Preparar executor reprodutivel da avaliacao RAGAS | `f56130888d7f` | `ed0f5af5b126` | `modulos/` |
| 26 | `d49835d` | 2026-09-29 | Congelar resultado da exatidao da avaliacao RAGAS | `454579f41994` | `ed0f5af5b126` | `modulos/` |
| 27 | `cd29dee` | 2026-10-03 | Congelar anotacao de comportamento TCC2 | `09a00e85b61c` | `ed0f5af5b126` | `modulos/` |
| 28 | `69b2b49` | 2026-10-03 | Registrar Emenda 4 e liberar pendencias operacionais | `76a3e3d4c623` | `ed0f5af5b126` | `modulos/` |
| 29 | `d78d5a5` | 2026-10-04 | Congelar resultados RAGAS TCC2 | `989859bafe69` | `ed0f5af5b126` | `modulos/` |
| 30 | `8844743` | 2026-10-06 | Congelar analise dos resultados RAGAS TCC2 | `f4bc67be0226` | `ed0f5af5b126` | `modulos/` |
| 31 | `9dc164a` | 2026-10-08 | Preservar revisao humana dos 96 gabaritos TCC2 | `48bc1e0c28cf` | `ed0f5af5b126` | `modulos/` |
| 32 | `81dd443` | 2026-10-08 | Registrar adendo metodologico da revisao dos gabaritos TCC2 | `cd19ccff0ed3` | `ed0f5af5b126` | `modulos/` |
| 33 | `f90e3bd` | 2026-10-09 | Implementar Emenda 5 da exatidao (regra_sinal) TCC2 | `413b5cbae83c` | `ed0f5af5b126` | `modulos/` |
| 34 | `9da5536` | 2026-10-09 | Congelar resultado da exatidao com a Emenda 5 TCC2 | `959d22994398` | `ed0f5af5b126` | `modulos/` |
| 35 | `e25a3e8` | 2026-10-09 | Complementar observacoes da exatidao sobre numeros truncados TCC2 | `00324a6dec57` | `ed0f5af5b126` | `modulos/` |
| 36 | `ea31628` | 2026-10-09 | Preservar cruzamentos da sintese integrada TCC2 | `22073de91888` | `ed0f5af5b126` | `modulos/` |
| 37 | `fb234bd` | 2026-10-09 | Documentar discordancias entre instrumentos TCC2 | `844c9febcfb3` | `ed0f5af5b126` | `modulos/` |
| 38 | `3a588f1` | 2026-10-10 | Documentar resultados reproduziveis Flash Pro TCC2 | `3abe65848170` | `ed0f5af5b126` | `modulos/` |
| 39 | `c667d87` | 2026-10-11 | Consolidar redacao das secoes 4.1 e 4.2 TCC2 | `e13ba7524a68` | `ed0f5af5b126` | `modulos/` |
| 40 | `16dac39` | 2026-10-11 | Consolidar avaliacao do auditor no TCC2 | `3f18e3f72997` | `ed0f5af5b126` | `modulos/` |
| 41 | `2a0609b` | 2026-10-11 | Consolidar comparacao Flash Pro no TCC2 | `ff14300b4cd2` | `ed0f5af5b126` | `modulos/` |
| 42 | `c053c46` | 2026-10-11 | Consolidar avaliacao RAGAS no TCC2 | `ac7b962068ed` | `ed0f5af5b126` | `modulos/` |
| 43 | `3a78709` | 2026-10-11 | Consolidar discussao integrada TCC2 | `6b0109b6f9dd` | `ed0f5af5b126` | `modulos/` |
| 44 | `8bf3994` | 2026-10-11 | Consolidar ameacas a validade TCC2 | `91cc18bf2ea7` | `ed0f5af5b126` | `modulos/` |
| 45 | `f41137d` | 2026-10-30 | Fechar pendencias P1-01 e P1-02 do capitulo 4 TCC2 | `a5b5b03a7e98` | `ed0f5af5b126` | `modulos/` |
| 46 | `d25ecbb` | 2026-11-20 | Preparar documentacao e configuracao do repositorio publico FundIA-TCC2 | `5bee511e0800` | `ed0f5af5b126` | `modulos/` |
| 47 | `1039049` | 2026-11-20 | Versionar evidencia da demonstracao web do FundIA (11/11/2026) | `e8552df241f0` | `ed0f5af5b126` | `modulos/` |
| 48 | `29aa6b1` | 2026-11-22 | Registrar no guia de reprodutibilidade as verificacoes do clone limpo | `21306229abad` | `ed0f5af5b126` | `modulos/` |

Na coluna "Código na distribuição", `modulos/` indica o diretório da raiz deste repositório até
a `v1.0.1`; desde a `v1.1.0`, esse código está em `estados_avaliados/777b256/modulos/`, e o
`modulos/` da raiz traz o auditor 2.1. As alterações da `v1.1.0` foram feitas depois da
publicação do histórico e não constam dos ramos `historico-*`, que não foram alterados.
