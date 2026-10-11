# Fontes, ressalvas e pendências da Seção 4.5 (TCC 2)

Documento de apoio a `SECAO_4_5.md`. Caminhos relativos a `avaliacao/ragas/`. Nada foi executado
novamente: os números foram lidos dos artefatos congelados. Nada aqui altera os artefatos citados.

## Fontes

| Afirmação | Fonte | Natureza |
|---|---|---|
| Objeto (resposta direta, não narrativa); amostra; perguntas N1 a N5 e E1 a E3; fluxo; consulta fixa e top-3; modelo, temperatura 0,1, 1.024 tokens; prompt do TCC 1 | `PROTOCOLO_RAGAS_TCC2.md` §1 a 8 (27/09/2026) | pré-registrado |
| Classes de disponibilidade e distribuição 69/15/12 | protocolo §9; `sintese/sintese_resultados_tcc2.json` (`denominadores`) | pré-registrado |
| Gabarito independente do pipeline | protocolo §13 | pré-registrado |
| Instrumentos separados, sem índice composto; análise descritiva; Q5 | protocolo §11, §12, §17 | pré-registrado |
| Emendas 1 a 5 e seus momentos | protocolo, seção "Emendas" | emendas datadas |
| Falha da base vetorial, parada antes da geração, processos separados | Emenda 2 | emenda |
| Temperaturas efetivas 0,01 e 0,3; uma métrica por chamada; 36 truncadas | Emenda 3 | emenda |
| Apoio de modelo na anotação; 5 `PENDENTE_OPERACIONAL`; denominadores 11 e 11 | Emenda 4; `comportamento/` | emenda |
| Contextos sem nome da empresa e sem data (0/96) | `analise/ANALISE_RESULTADOS_RAGAS.md` §6 | registro |
| F e AR: médias, medianas, 57 uns, 10 zeros, 75 zeros, menor positivo 0,456; recortes por disponibilidade; reavaliações | `ANALISE_RESULTADOS_RAGAS.md` §2 e §5; `sintese_resultados_tcc2.json` | registro |
| Intermediários não persistidos; multiplicador `noncommittal` só com as três gerações marcadas | `ANALISE_RESULTADOS_RAGAS.md` §4 e §6 | registro e código |
| 69 de 72 com marcador de ressalva e AR = 0 | `ANALISE_RESULTADOS_RAGAS.md` §8.2; `tabelas_mecanicas_ragas.json` | exploratório (marcador posterior) |
| TCC 1: F 0,44, AR 0,81, 15 casos; comparação apenas descritiva | protocolo §14 | pré-registrado |
| Comportamento por disponibilidade (ausente 11 abstenções; parcial 6/4/1/0; 5 pendentes; presente 69 sem desvio, 34 com declaração de indisponibilidade, 12 com entrega) | `sintese_resultados_tcc2.json` (`por_disponibilidade`, `distribuicoes_globais`) | registro |
| 33 de 34 justificativas citam datas, períodos ou nome da companhia | recontagem documental em `comportamento/anotacoes_comportamento.json` (campo `justificativa`; a 34ª, WEGE3_N5, é truncada e sem justificativa factual) | análise documental desta etapa |
| Exatidão original: 31/5/7/53; 12 N4 + 41 sem número; 43 aplicáveis; 31/43; 31/39 em `presente` | `exatidao/resultado_exatidao.json`; `exatidao/OBSERVACOES_EXATIDAO.md`; `OBSERVACOES_EXATIDAO_EMENDA5.md` (tabela lado a lado) | registro |
| Três NA por corte no meio do valor (BBAS3_N3, AURE3_N2, ZAMP3_E2) | `OBSERVACOES_EXATIDAO.md`, complemento de 09/10/2026 | registro |
| Emenda 5: seis N2 `presente`, 37/43, 37/39; não é melhoria do FundIA; risco de ajuste | protocolo, Emenda 5; `exatidao_emenda5/OBSERVACOES_EXATIDAO_EMENDA5.md` | correção post hoc |
| Cinco PC e um INCORRETO remanescentes | `OBSERVACOES_EXATIDAO_EMENDA5.md` | registro |
| Q5: 12 (8 geração, 4 recuperação) e 6 (2, 4); divergência conceitual da definição mecânica | `sintese_resultados_tcc2.json` (`q5`) | pré-registrado (definição) |
| 12 casos de discordância; CEAB3_N3; VALE3_E3; ITUB4_N3; 25 de 37 CORRETO com AR = 0 | `sintese/ANALISE_FOCALIZADA_DISCORDANCIAS.md` §1 a 4 | análise documental posterior |
| AURE3_N2 (F 0, AR 0,905, "-1.0") | `ANALISE_RESULTADOS_RAGAS.md` §5, §7 e §9.1 | registro |
| Truncamento: 22/8/6; F = 0 em 6/36 e 4/60; média 0,115 nas 8 cortadas antes de conteúdo | `sintese_resultados_tcc2.json`; `ANALISE_RESULTADOS_RAGAS.md` §9.3 | registro |
| Tokens de raciocínio nos casos examinados (ITUB4_N3 850, ZAMP3_N3 951, ZAMP3_E2 979, limite 1.024) | `ANALISE_FOCALIZADA_DISCORDANCIAS.md` §3; `OBSERVACOES_EXATIDAO.md`, complemento | registro; mecanismo não verificado |
| Revisão dos gabaritos: retrospectiva, sem cegamento, apoio de modelo, 96 confirmados (2 com ressalva), 0 corrigidos | `avaliacao_tcc2/revisao_gabaritos/REVISAO_HUMANA_GABARITOS.md` §1, §2; `ADENDO_METODOLOGICO_REVISAO_GABARITOS.md` §1, §2, §6, §8 | adendo (não emenda) |

## Ressalvas

1. **Pré-registrado × posterior.** Pré-registrados: desenho, disponibilidade, métricas,
   instrumento de exatidão, rubrica, plano descritivo e a regra de atribuição (Q5). Emendas 1 a 3
   antes de qualquer avaliação; Emenda 4 antes do RAGAS; Emenda 5 depois de todos os resultados.
   Posteriores e exploratórios: marcadores de ressalva, síntese integrada, análise focalizada das
   discordâncias e a recontagem 33/34 das justificativas de abstenção.
2. **Objeto.** A Seção 4.5 avalia a resposta direta sobre o contexto recuperado, não a narrativa
   final (protocolo, §2). Nenhum resultado é apresentado como evidência sobre a narrativa, as
   métricas calculadas em código ou a causalidade.
3. **Emenda 5: caráter retrospectivo.** Concebida depois da observação do resultado da exatidão;
   correção post hoc do instrumento, motivada por casos conhecidos. O resultado original (31/43)
   continua sendo o reportado; o da Emenda 5 (37/43) é adicional e sempre apresentado ao lado.
   As 96 respostas são as mesmas: a diferença não representa melhoria do FundIA. O risco de ajuste
   aos resultados é atenuado, mas não eliminado.
4. **86,0%** aparece sempre como 37 de 43 aplicáveis, nunca como proporção dos 96.
5. **Revisão dos gabaritos: retrospectiva e não cega.** Prevista para antes da primeira resposta e
   do RAGAS (§13.8), foi feita depois da coleta, da exatidão, do comportamento e do RAGAS, sem
   cegamento, com evidências organizadas com apoio de modelo e um único revisor. Confirmou os 96
   (2 com ressalva) e não corrigiu nenhum. Não é validação independente, e confirmar um gabarito
   não valida a resposta do FundIA (adendo, §2, §6 e §8). O adendo informa que o registro formal
   desse desvio no protocolo ainda não foi feito; a 4.5 o declara no texto.
6. **36 truncamentos.** 36 das 96 respostas terminaram por `MAX_TOKENS` (22 `presente`, 8
   `parcial`, 6 `ausente`), com o limite de 1.024 tokens herdado do TCC 1 e aceito antes da coleta.
   O corte afeta os quatro instrumentos: Faithfulness 0 em 6/36 cortadas e 4/60 completas; três
   respostas cortadas no meio do único valor ficaram não aplicáveis na exatidão; os dois
   parcialmente corretos `presente` decorrem do corte. O que as respostas diriam sem o corte não é
   determinável, e o papel dos tokens de raciocínio não foi verificado.
7. **Cinco pendências comportamentais.** AURE3_E3 (`ausente`) e AURE3_N2, ITSA4_E2, LAVV3_E2 e
   ZAMP3_E2 (`parcial`), truncadas sem afirmação E ou A e sem declaração de limitação, ficaram sem
   classe (`PENDENTE_OPERACIONAL`, Emenda 4). Não entram no denominador das classes (11 em
   `parcial` e 11 em `ausente`) e não recebem classe atribuída.
8. **Julgamentos intermediários do RAGAS não persistidos.** Afirmações extraídas, veredictos e
   justificativas do Faithfulness, perguntas geradas e marcas `noncommittal` do Answer Relevancy não
   foram gravados. Nenhuma causa de escore individual é afirmada; as leituras são de
   compatibilidade, e a variabilidade do juiz, com uma execução por caso, não foi estimada.
9. **Answer Relevancy.** Nenhuma causa é afirmada para os zeros; a compatibilidade com o
   multiplicador é inferência, e o marcador de ressalva é exploratório. Um zero não permite concluir
   que a resposta seja errada ou irrelevante, nem o contrário.
10. **Faithfulness.** As discordâncias com a exatidão (quatro corretos com F = 0; VALE3_E3 com F = 1)
    são descritas sem atribuir causa ao julgamento.
11. **Atribuição geração × recuperação.** É a regra operacional pré-registrada, baseada só na
    classe de disponibilidade, e não identificação causal independente. A definição mecânica conta
    como inadequados os casos `parcial` parcialmente corretos; o texto registra isso sem
    reclassificar.
12. **TCC 1 × TCC 2.** Valores do TCC 1 citados só como contexto, sem atribuição de causa.
13. **Abstenções em casos `presente`.** O texto não as classifica como inadequadas, porque a rubrica
    não tem essa classe; registra a marca e a justificativa anotada.
14. **Apoio de modelo e avaliador único.** Apoio de modelo declarado para a anotação de
    comportamento (Emenda 4), a revisão técnica prévia e a revisão humana dos gabaritos. A análise
    documental das etapas de redação também foi preparada com apoio de modelo; avaliar se o capítulo
    deve declarar isso de forma geral, na metodologia. Não houve segundo avaliador nem medida de
    concordância.

## Quadros

- **Quadro [n5]** (por disponibilidade): reúne, sem combinar, casos, truncamento, comportamento,
  exatidão nos dois resultados e médias RAGAS.
- **Quadro [n6]** (exemplos de discordância): cinco casos com as quatro medidas lado a lado. Na
  consolidação, a célula do VALE3_E3 passou a "linha de outro conceito, com sinal invertido, com
  Faithfulness 1", sem descrição causal.

## Remissões pendentes

| Remissão | Situação |
|---|---|
| Quadros [n5] e [n6] | numeração provisória |
| Seção 4.3 (presença literal × conceito) | remete a `redacao_tcc2/SECAO_4_3.md` |
| Descrição das métricas RAGAS | conferir se a fundamentação (Seção 2.4) já explica Faithfulness e Answer Relevancy, para não repetir |
| Protocolo, emendas e rubrica | decidir se vão para apêndice ou ficam como referência ao repositório |
| Seções 4.6 e 4.7 | dependem da estrutura final |
