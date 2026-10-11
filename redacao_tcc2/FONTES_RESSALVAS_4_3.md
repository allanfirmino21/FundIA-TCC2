# Fontes, ressalvas e pendências da Seção 4.3 (TCC 2)

Documento de apoio a `SECAO_4_3.md`. Registra de onde vem cada afirmação, o nível da evidência
e o que o texto deliberadamente não afirma. Nada aqui altera os artefatos citados.

Níveis: **registro** (resultado preservado em arquivo versionado), **código** (comportamento
definido pela implementação ou fixado em teste), **análise documental** (leitura adicional de
arquivos congelados, sem nova execução).

## 1. Fontes

| Afirmação | Fonte | Nível |
|---|---|---|
| Funcionamento da versão 1.0 (tolerâncias, sinal, direção, quatro estados; origem do fato registrada, mas não comparada com o rótulo) | TCC 1, `main.tex` §3.4 e Quadros 6 e 7; `AUDITOR_METODOLOGIA` em `modulos/auditoria.py`; `NOTAS_DESENVOLVIMENTO.md` | código e registro |
| 123/400 (30,8%) em moedas; 0/400 em percentuais; base de 282 linhas e 576 fatos monetários; 20 sementes × 20 valores; 2 a 12 por semente; controle 9/9 | `avaliacao/resultado_falso_positivo_2026-07-19.txt` (versionado em `1a08d00`); TCC 1 §4.3 e Quadro 9 | registro (soma por semente conferida: 123) |
| Frases do experimento sem conceito ("O montante registrado foi de…") | `avaliacao/testar_falso_positivo_auditor.py`, função `rodar_semente` | código |
| Regra da versão 2.0 (léxico fechado, conceito reivindicado, rebaixamento para divergente, veredito 1.0 sem conceito identificado ou sem fato, só moedas, cobertura no resumo) | `modulos/auditoria.py` (`_LEXICO_CONCEITOS`, `_conceito_reivindicado`, `_conferir_conceito`, resumo); commit `27dfdd5` | código |
| Quinto achado (R$ 289,21 mi × R$ 26,76 mi) e o parêntese com "EBITDA" | `tests/test_auditoria_conceito.py` (`test_frase_real_da_narrativa`); `NOTAS_DESENVOLVIMENTO.md`; `avaliacao/validacao_manual/RELATORIO_validacao_manual_final.md` | registro |
| Trocas plantadas (EBIT × EBITDA na ZAMP3; três pares na WEGE3; nos dois sentidos; a 1.0 aceita) e limitações fixadas (período, base) | `TestErroPlantadoZAMP3`, `TestTrocasWEGE3`, `TestLimitacoesDocumentadas` | código (funcionamento esperado) |
| A 1.0 reproduz as seis auditorias congeladas; a 2.0 muda só o R$ 289,21 mi | `TestComparabilidade`; `RELATORIO_validacao_manual_final.md` §5 | registro |
| Segunda rodada: 65/71 moedas com conceito verificado; dois falsos alarmes e seus motivos; seis moedas não cobertas | `RELATORIO_validacao_manual_final.md` §5; `*_final/auditoria.json` | registro |
| Terceira rodada: cobertura 34/37, 29/31 e 37/38; 15 falsos alarmes; quatro padrões | `avaliacao/validacao_manual/RELATORIO_correcao_causalidade.md` §6; `*_pos_decomposicao_v2/auditoria.json` | registro |
| Divisão dos 15 falsos alarmes: 11 de conceito, 4 de sinal | campo `motivo` em `*_pos_decomposicao_v2/auditoria.json` ("o texto atribui o valor a…" × "sinal incompatível com o fato") | análise documental |
| O que a versão 2.0 não verifica | `resumo.verificacao_conceitual.nao_verifica` em `modulos/auditoria.py`; `RELATORIO_validacao_manual_final.md` §5 | código e registro |

## 2. Ressalvas

1. **30,8%.** Fonte e denominador confirmados (123/400). Resultado de 19/07/2026, com o auditor
   1.0, sobre base sintética, sem nova execução. O texto o restringe a esse experimento: pior caso
   de coincidência acidental, não taxa de erro em narrativas reais nem medida direta de
   associação conceitual.
2. **27,8% → 0%.** Não usado (nível C no passo 6A). O texto diz apenas que não há experimento
   preservado com valores aleatórios atribuídos a conceitos.
3. **Versão 2.0 e os 30,8%.** Apresentado como expectativa técnica derivada da implementação
   (frase sem conceito não aciona a nova regra), não como resultado experimental.
4. **Testes com erros plantados.** Apresentados como verificação de funcionamento. Foram escritos
   conhecendo os casos e não estimam desempenho em narrativas reais.
5. **Divisão 11/4.** Não consta nos relatórios. É análise documental adicional dos arquivos
   congelados, coerente com o padrão 2 do relatório (sinal inferido do texto). A Seção 4.2.3 foi
   corrigida para refletir essa divisão.
6. **Sensibilidade.** Nas narrativas das duas revalidações, a leitura manual não encontrou
   associação incorreta. Os 13 falsos alarmes de conceito e a ausência de detecções reais não
   permitem estimar a sensibilidade do auditor. A única detecção real (R$ 289,21 mi) veio da
   reauditoria de uma execução intermediária.
7. **Generalização.** Contagens de falsos alarmes e de cobertura vêm de três empresas, uma
   execução por empresa e por rodada, e dependem da redação das narrativas.

## 3. Remissões e numeração pendentes

| Remissão | Situação |
|---|---|
| Quadro [n3] | numeração provisória. Compara as versões 1.0 e 2.0; na montagem, evitar duplicação com o quadro de fronteira de escopo da Seção 3.4 (Quadro 7 do TCC 1), por exemplo mantendo só um dos dois ou reduzindo o da metodologia |
| Quadro [n2], Seções 4.2.2, 4.2.4 | remetem a `SECOES_4_1_4_2.md` |
| Seção 3.4 | depende da numeração final da metodologia |
