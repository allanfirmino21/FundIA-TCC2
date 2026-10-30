# Fontes, ressalvas e pendências da Seção 4.4 (TCC 2)

Documento de apoio a `SECAO_4_4.md`. Registra de onde vem cada afirmação e o que o texto
deliberadamente não afirma. Nada aqui altera os artefatos citados.

## Fontes

| Afirmação | Fonte |
|---|---|
| Hipótese, desenho, amostra, métricas, critérios (2 p.p., 5 p.p., 10%), aborto, ordem, limitações, cláusula de variabilidade | `avaliacao/PRE_REGISTRO_flash_vs_pro.md` (`6a9fee9`, 30/08/2026 17:16 −03), §1 a §8; seção "Emendas" vazia |
| Pré-registro anterior à primeira chamada | `6a9fee9` às 17:16 −03; primeiro `timestamp` do CSV 20:25 UTC (17:25 −03) |
| ITR 31/03/2026, hashes de documento e contexto | `avaliacao/experimento_flash_pro_manifesto.json` |
| 564 / 21 / 543 / 541 / 1 / 1; Flash 323/325; Pro 218/218; por empresa | `resumo_experimento_flash_pro.json`; `RESUMO_EXPERIMENTO_FLASH_PRO.md` §2 e §4; `experimento_flash_pro_verificacoes.json` |
| As duas não conformes (ITSA4 "R$ 220"; ZAMP3 "150,2%") | `RESUMO_EXPERIMENTO_FLASH_PRO.md` §4 |
| Medianas 32,5 e 20; 38,5% e 62,5%; base não definida | `RESUMO_EXPERIMENTO_FLASH_PRO.md` §4; pré-registro §5; mensagem de `75dbfc4` |
| Valores distintos 117 × 76; repetição nos dois braços | `avaliacao/analise_cobertura.md` (`75dbfc4`, posterior à coleta e fora do critério) |
| Latência 25,9 s × 31,9 s; custo não medido | `RESUMO_EXPERIMENTO_FLASH_PRO.md` §7 |
| Variabilidade (BBAS3 7 × 6,5; ZAMP3 4 × 5,5), na seleção versionada | `RESUMO_EXPERIMENTO_FLASH_PRO.md` §6; `experimento_flash_pro.csv` (SHA-256 `5265fec3…`) |
| BBAS3 nas 16 combinações: variação dentro do Flash maior que a diferença entre médias em 7, igual em 1, menor em 8 | `experimento_flash_pro_bruto_28linhas.csv` (SHA-256 `82064014…`); recontagem da auditoria de prontidão (29/10/2026), conferida em 30/10/2026 |
| Incidente: 28 linhas, 8 células, seleção, descartadas preservadas, duas entradas do JSON reconstruídas | mensagem de `75dbfc4`; `RESUMO_EXPERIMENTO_FLASH_PRO.md` §8; `experimento_flash_pro_bruto_28linhas.csv`, `_descartadas.csv` |
| 256 seleções: 0 equivalentes; fidelidade 256/256; cobertura 0/256 nas duas bases; conferência independente | `resumo_experimento_flash_pro.json` (`incidente_de_coleta`); `RESUMO_EXPERIMENTO_FLASH_PRO.md` §8 (`3a588f1`) |
| Auditor 1.0 e estado anterior às correções (`183e69f` a `777b256`) | `RESUMO_EXPERIMENTO_FLASH_PRO.md` §1 e §9 |
| Comparação do TCC 1 (fase pré-determinística; repetição anunciada; expectativa de aproximação) | TCC 1, `main.tex` §4.5 e Quadro 10; pré-registro §2 (não comparabilidade) |

## Ressalvas

1. **Decisões posteriores à coleta**, identificadas no texto: base da diferença relativa de
   cobertura; seleção das linhas duplicadas; reconstrução de duas entradas do JSON; análise das
   256 seleções (passo 6A); análise de valores distintos (`analise_cobertura.md`).
2. **Reconstrução das duas entradas do JSON.** Consta só na mensagem de `75dbfc4`; o resumo
   reprodutível confere que CSV, resumo do JSON e recontagem das verificações coincidem, mas não
   refaz a reconstrução. O texto a menciona como parte do incidente.
3. **Mensagem de `75dbfc4`** fala em "três seleções possíveis"; a análise posterior considerou as
   256 combinações. O texto usa a análise posterior e a identifica como tal.
4. **Cláusula de variabilidade do pré-registro (§8).** Não define "se aproximar" nem o nível
   (empresa ou agregado). O texto descreve a BBAS3 de forma observacional (variação de 7 dentro
   do Flash, diferença de 6,5 entre médias), sem inferência estatística, e não cria critério
   novo. A dependência dessa observação em relação à seleção está no item 9.
5. **Valores distintos (117 × 76).** Contagem posterior e fora do critério; usada só para mostrar
   que a diferença não se explica apenas por repetição, sem julgar qualidade. Procedimento
   confirmado em `avaliacao/analisar_cobertura.py` (`chave_valor`, `coletar`, agregado): chave
   (tipo, `fato_mais_proximo`); IGNORADO excluído; NAO_ENCONTRADO identificado pelo trecho
   literal; união das duas execuções por empresa e modelo; soma das cinco empresas
   (18+30+26+20+23 = 117; 11+12+17+16+20 = 76). Recontagem em memória a partir de
   `experimento_flash_pro_verificacoes.json` reproduz os valores, sem gravar arquivo. Nenhuma
   chave reúne fatos de origens diferentes nesses dados.

   Os 117 e 76 valores distintos são definidos pela chave de identificação do auditor 1.0 (o
   valor do fato da fonte com que ele casou cada citação), e não por uma classificação
   independente de conceitos contábeis. Dois números iguais de contas diferentes teriam a mesma
   chave, e um número casado por coincidência com um fato herda a identidade desse fato. A
   contagem mede valores distintos segundo o auditor, não informações contábeis distintas.
6. **Versão do ITR de 31/03/2026.** O manifesto registra caminho e hash do documento, mas não o
   campo de versão da CVM.
7. **Sem testes de significância**, como manda o pré-registro (§8).
8. **Latência** apresentada como descritiva; tokens de saída e de raciocínio omitidos por
   concisão (constam no resumo, §7).
9. **Variabilidade condicionada à seleção (incluída em 30/10/2026, pendência P1-02).**
   - *Problema:* as quatro células da BBAS3 tiveram gerações duplicadas no incidente. A
     comparação "30 e 23, variação de 7 contra 6,5" vale para a seleção versionada, mas a análise
     das 256 seleções testou só o veredito.
   - *Procedimento da recontagem:* para a BBAS3, todas as 2 × 2 × 2 × 2 = 16 escolhas de uma linha
     por célula (Flash: 24 ou 30 na execução 1, 31 ou 23 na execução 2; Pro: 22 ou 20 e 23 ou
     20), comparando |Flash 1 − Flash 2| com |média do Flash − média do Pro|. Resultado: maior
     em 7, igual em 1 (24, 23, 22, 23) e menor em 8. Contagem em memória, sem gravar arquivo e
     sem nova chamada ao modelo.
   - *Não recontado:* ITSA4 e ZAMP3, que também têm células duplicadas; o texto diz apenas que
     outras seleções dariam outros valores.
   - *Redação:* a 4.4.3 identifica a seleção versionada e a dependência; o veredito de não
     equivalência e a análise das 256 seleções não mudam.

## Tabela sugerida

O Quadro [n4] resume os dois critérios e o veredito. Se a banca preferir, uma tabela opcional de
variabilidade (cinco linhas: execuções de cada braço, variação dentro do modelo e diferença
entre médias) pode substituir o parágrafo da Seção 4.4.3; os dados estão no resumo, §6.

## Remissões pendentes

| Remissão | Situação |
|---|---|
| Quadro [n4] | numeração provisória |
| Seções 4.2, 4.2.4, 4.3, 4.3.1 | remetem a `redacao_tcc2/` |
| Comparação do TCC 1 | citar como TCC 1, Seção 4.5 / Quadro 10, conforme norma adotada |
