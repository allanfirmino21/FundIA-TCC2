# Fontes, ressalvas e pendências das Seções 4.1 e 4.2 (TCC 2)

Documento de apoio a `SECOES_4_1_4_2.md`. Registra de onde vem cada bloco de números, o que o
texto deliberadamente não afirma e o que depende da montagem final. Nada aqui altera os
artefatos citados.

## 1. Fontes principais

| Bloco do texto | Fonte |
|---|---|
| 4.1: trilha da VALE3 (47 registros; 46 conformes e 1 ignorado; 31 monetários, 14 percentuais e 1 em reais; 31 contra métrica e 15 contra documento) | `avaliacao/auditoria_VALE3_2026-06-30.csv` (commit `1a08d00`); TCC 1, §4.1 e Quadro 8 |
| 4.1: valores da VALE3; Apêndice C (42 conformes, 8 etapas, 6 seções e 6 segmentos); versão do ITR não registrada | `avaliacao/demonstracao_VALE3_ITR_2026-06-30.json` |
| 4.2: compromisso de ampliação (três setores, cronometragem) | TCC 1, `main.tex`, §4.2 (protocolo de ampliação) |
| 4.2.2: rodada inicial (35/35, 30/30, 40/40) e quatro achados | `avaliacao/validacao_manual/RELATORIO_validacao_manual.md`, §1, §2 e §4 |
| 4.2.3: correções, commits e contagem de alcance (59 de 412) | `avaliacao/validacao_manual/RELATORIO_validacao_manual_final.md`, §6; docstrings de `modulos/recuperacao.py` |
| 4.2.3: segunda rodada (49/50, 43/44, 47/47; 141/141; cobertura 22/24, 17/21, 26/26) e quinto achado | `RELATORIO_validacao_manual_final.md`, §2 e §5; `NOTAS_DESENVOLVIMENTO.md` |
| 4.2.4: erros de causalidade (B1, B2, Z1, W1) | `RELATORIO_validacao_manual_final.md`, §4 |
| 4.2.3 e 4.2.4: terceira rodada (43/50, 43/48, 49/52; 15 falsos alarmes em 4 padrões; 150/150), ponte 626/629 e desvios remanescentes | `avaliacao/validacao_manual/RELATORIO_correcao_causalidade.md`, §4 a §8 |
| 4.2.4: decomposição da BBAS3 (−R$ 2,48 bi no IR/CS; +R$ 1,08 bi antes dos tributos) | `RELATORIO_validacao_manual_final.md`, B2; `RELATORIO_correcao_causalidade.md`, §5 |
| 4.2.5: variação entre execuções | `RELATORIO_validacao_manual_final.md`, §7 |
| 4.2.5: execução adicional de 18/10/2026 (mesma fonte e mesmas métricas da terceira rodada; código `8bf3994`, que difere de `269f3f1` só em `777b256`; trechos da BBAS3 e da ZAMP3; veredito do auditor 2.0 para R$ 26,76 milhões) | `avaliacao/execucao_exploratoria_2026-10-18/` (cópias e `MANIFESTO.md` com SHA-256); origem não versionada em `auditoria_execucao_2026-10-18/` |

## 2. Ressalvas

1. **Seleção das empresas.** O protocolo do TCC 1 previa perfis (indústria, varejo e serviços
   financeiros), não empresas. A escolha de WEGE3, BBAS3 e ZAMP3 não foi pré-registrada, e o
   enquadramento da ZAMP3 como varejo não se apoia em classificação setorial citada.
2. **VALE3 (4.1).** É a execução do TCC 1, com o auditor da primeira versão, sem nova execução.
   A versão do ITR não está registrada no artefato. O dado "seis seções e seis segmentos" vem da
   execução do Apêndice C, não da trilha do Apêndice B.
3. **Dados da CVM.** A ausência de erro de extração vale para as contas e os valores conferidos,
   não para o documento inteiro.
4. **141/141 e 150/150.** Indicam números corretos e associados à conta certa na leitura do
   autor, não narrativa correta: há erros de causalidade com 100% de números corretos.
5. **Subestimação pelo auditor.** Restrita às três narrativas da terceira rodada (15 de 15
   divergências eram falso alarme).
6. **Universos de 412 e 629.** Os 629 têm o critério registrado (ITR de 30/06/2026, última
   versão de cada companhia). Os 412 aparecem só em docstrings de `modulos/recuperacao.py`, sem
   procedimento de contagem preservado; o texto não afirma que sejam subconjunto dos 629.
7. **Efeito das correções.** Verificado em uma execução por empresa nas três empresas. As
   contagens sobre 412 e 629 companhias medem alcance das regras, não efeito nas narrativas.
8. **BBAS3, imposto positivo.** O texto descreve a linha de IR/CS pelo sinal e pela decomposição
   aritmética, sem qualificar sua natureza contábil ("crédito tributário").
9. **Auditor 2.0.** A medição 27,8% → 0% não é usada: no passo 6A foi classificada no nível C
   (registro primário só em transcrição local, script removido) e excluída das afirmações
   quantitativas do capítulo.
10. **Avaliador único e sem cronometragem.** Declarado no texto como não cumprimento do
    compromisso do TCC 1.
11. **Execução adicional de 18/10/2026 (incluída em 30/10/2026).**
    - *Origem:* execução feita durante uma auditoria do sistema, depois das três rodadas e fora
      do procedimento de validação. A inclusão como evidência exploratória foi aprovada pelo
      autor depois da auditoria de prontidão (pendência P1-01).
    - *Condição:* observação exploratória, com uma narrativa por empresa e sem leitura manual
      integral. Não é quarta rodada, não entra nos denominadores das três rodadas (105, 141 e 150
      números) e não altera os resultados relatados.
    - *Conferências feitas antes da edição:* SHA-256 do documento-fonte igual ao da terceira
      rodada nas três empresas; `dados_extraidos` idênticos aos de `_pos_decomposicao_v2`; código
      dos módulos igual ao do commit `8bf3994` (diferença de hash só por fim de linha); os dois
      trechos citados lidos em `BBAS3/narrativa.md` (linhas 12 e 24) e `ZAMP3/narrativa.md`
      (linhas 25 e 29); veredito CONFERE com conceito `ebit` para R$ 26,76 milhões em
      `ZAMP3/resultado.json`.
    - *Não usado:* a conformidade reportada nessa execução (33/37, 31/32, 45/48) e a
      classificação de oito alertas como falso positivo feita na própria auditoria, que não teve
      revisão manual do autor.
    - *Redação:* o texto não afirma frequência nem causa técnica para os dois problemas e diz
      apenas que a execução impede afirmar que essas classes de erro foram eliminadas.
    - *Ajustes associados:* na 4.2.3, remissão à 4.2.5 depois de "não ocorreu na revalidação";
      na 4.2.5, "Na única execução examinada" passou a "Na terceira rodada, a única execução da
      validação".

## 3. Remissões e numeração pendentes

| Remissão | Situação |
|---|---|
| Quadro [n1], Quadro [n2] | numeração provisória; definir na montagem |
| Figura 2, Quadro 8, Apêndice B | numeração do TCC 1; conferir na montagem |
| Apêndice C | pela decisão D2 pode ser substituído por narrativa validada do TCC 2; nesse caso, rever a remissão na 4.1 |
| Seções 4.5, 4.7 e 5 | dependem da estrutura final do capítulo |
| Nomes de relatórios nas fontes dos quadros | decidir se ficam como nomes de arquivo ou viram referência a apêndice/repositório |
