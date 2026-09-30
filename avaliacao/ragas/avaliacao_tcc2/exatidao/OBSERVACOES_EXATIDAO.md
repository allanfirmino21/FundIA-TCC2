# Observações da etapa de exatidão — RAGAS do TCC 2

Registradas em 2026-09-30, no congelamento da etapa. Nenhuma classificação foi alterada.

## Resultado congelado

- Arquivo: `resultado_exatidao.json`.
- SHA-256: `3c3e28c080a9884f53f1197bd0c4106fd414105b2aa4de3ff2928f401a05a6db`. O selo
  (`sha256_registro`) está íntegro.
- Gerado em 2026-09-30T00:28:38Z por `avaliar_respostas_tcc2.py exatidao --executar`:
  - commit `259952381d8076bd106c1dea8476fb54e0d49e63`;
  - `exatidao.py` com SHA-256 `2b4b1170…`, congelado antes da coleta.
- Classes nos 96 casos: CORRETO 31, PARCIALMENTE_CORRETO 5, INCORRETO 7, NAO_APLICAVEL 53.
  - Os 53 NAO_APLICAVEL são 12 por categoria N4 e 41 por resposta sem número monetário ou
    percentual.
  - Aplicáveis: 43.
- Não houve pendência de sinal nem decisão manual de sinal (`decisoes_sinal.json` não existe).

## Observação metodológica: números incompletos por `MAX_TOKENS`

Duas respostas truncadas na geração (`finish_reason = MAX_TOKENS`) terminam exatamente no meio
de um número:

| Caso | Disponibilidade | Último token da resposta |
|---|---|---|
| BBAS3_N3 | presente | `6.362.96` |
| AURE3_N2 | parcial | `**-1.0` |

- O leitor congelado (Seção 11.1, regra 1; Emenda 1, regra A) não lê esses tokens como número
  monetário: um número colado a ponto seguido de dígito é tratado como código.
- Por isso os dois casos permanecem `NAO_APLICAVEL` ("resposta sem número monetário ou
  percentual"), pela regra congelada.
- A classificação não foi alterada nem reinterpretada.
- Na análise, os dois casos devem ser lidos à luz da marca `truncada_na_geracao`.

## Marca `sinal_revisao_manual` sem pendência

- WEGE3_E3, ITSA4_E3 e CEAB3_N4 têm números de sinal ambíguo e por isso receberam a marca.
- Esses números não entraram na conciliação com os valores exigidos.
- Por isso a classe não depende deles e o instrumento não exigiu decisão manual.
