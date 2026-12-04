# Custo estimado de redação no experimento Flash × Pro (A.4)

Estimativa, feita em 04/12/2026, do custo de redação de cada narrativa do experimento pré-registrado
Gemini 2.5 Flash × Gemini 2.5 Pro (coleta de 30/08/2026). Atende ao item A.4 do parecer do
orientador de 30/11/2026. O cálculo usa só os tokens já registrados na coleta, as tarifas públicas
da página oficial de preços arquivada em 30/08/2026 e a PTAX do Banco Central. Não houve chamada a
modelo nem novo experimento.

**O valor é estimado pelas tarifas do nível pago, modalidade Standard, sem desconto por cache.** O
nível de cobrança da chave e os acertos de cache não foram registrados na coleta; o valor
efetivamente pago não é conhecido. Resultados e limitações em `RELATORIO_CUSTO_FLASH_PRO.md`.

## Leitura recomendada

1. `PROTOCOLO_DIAGNOSTICO_ETAPA5_2.md`: diagnóstico e critérios, com o adendo de 04/12/2026, 12h25,
   registrado antes do cálculo. É cópia do arquivo de trabalho
   `redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_2.md`; `redacao_tcc2/` é a pasta privada de redação
   da monografia e não faz parte deste repositório.
2. `RELATORIO_CUSTO_FLASH_PRO.md`: metodologia, resultados, limitações, proposta de incorporação à
   monografia e ajustes finais (Seção 7).
3. `fontes/FONTES.md`: endereços, datas, hashes e condições de redistribuição das fontes.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `PROTOCOLO_DIAGNOSTICO_ETAPA5_2.md` | protocolo aprovado, com o adendo anterior à execução |
| `RELATORIO_CUSTO_FLASH_PRO.md` | metodologia, resultados, limitações e proposta de incorporação à monografia |
| `tarifas.csv` | tarifas usadas (US$ por milhão de tokens) e o trecho exato de cada uma na fonte |
| `calcular_custos.py` | primeira via, em `Decimal`; confere hashes e tarifas nas fontes antes de calcular; com as cópias integrais da Google, também regenera e confere os trechos |
| `custos_individuais.csv` | custo de cada uma das 28 gerações registradas (20 versionadas e 8 descartadas) |
| `custos_consolidados.json` | estatísticas por braço, gerações descartadas e registradas, cache, câmbio e resultados originais conferidos |
| `construir_planilha.py` | gera a segunda via, em planilha com fórmulas |
| `custo_flash_pro.xlsx` | planilha recalculada no LibreOffice (abas Tarifas, Cambio, Geracoes, Resumo) |
| `conferir_vias.py` e `concordancia_vias.json` | conferência entre as duas vias |
| `fontes/trechos_fontes_google.txt` | trechos de texto das páginas da Google usados no cálculo (CC BY 4.0, com atribuição) |
| `fontes/ptax_bcb_*.json` | respostas do serviço PTAX do Banco Central (ODbL) |
| `fontes/FONTES.md` | endereços, datas de captura e de acesso, hashes, redistribuição e como obter as cópias integrais |
| `versoes_anteriores/v1_2026-12-04/` | arquivos na versão revisada pelo autor, antes dos ajustes finais, com o manifesto da época |
| `SHA256_MANIFESTO.txt` | SHA-256 de todos os arquivos publicados da pasta, exceto o próprio manifesto |

**Cópias integrais das páginas da Google:** não estão neste repositório (ver
`fontes/FONTES.md`, "Redistribuição"). O cálculo usa os trechos publicados e dá o mesmo resultado
que com as cópias integrais.

## Entradas lidas, sem alteração

- `../experimento_flash_pro.csv` (20 narrativas versionadas) e
  `../experimento_flash_pro_descartadas.csv` (8 gerações do incidente de coleta), conferidos pelo
  SHA-256 com CRLF normalizado para LF registrado em `../flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md`.
- `../flash_pro/resumo_experimento_flash_pro.json`, para conferir que fidelidade e cobertura do
  experimento continuam as mesmas.

## Como reproduzir

Requisitos: Python 3.12 com `openpyxl` (usado: 3.1.5) e LibreOffice (usado: 26.2). Nenhum script
usa rede ou chave de API. Os scripts gravam nesta pasta; para preservar os arquivos entregues, rode
numa cópia da pasta mantida dentro de `avaliacao/`, ao lado de `experimento_flash_pro.csv`,
`experimento_flash_pro_descartadas.csv` e `flash_pro/`.

```
python -I calcular_custos.py
python -I construir_planilha.py
soffice --headless --calc --convert-to xlsx --outdir _lo custo_flash_pro_formulas.xlsx
#   mover _lo/custo_flash_pro_formulas.xlsx para custo_flash_pro.xlsx
python -I conferir_vias.py
sha256sum -c SHA256_MANIFESTO.txt
```

O que se espera:

- `calcular_custos.py` informa o modo das fontes da Google ("trechos", no repositório; "integral",
  se as quatro cópias da seção "Como obter as cópias integrais" de `fontes/FONTES.md` estiverem em
  `fontes/`) e interrompe com "FALHA" se algum hash, tarifa ou trecho não conferir. Nos dois
  modos, `custos_individuais.csv` e `custos_consolidados.json` saem idênticos aos entregues;
- `conferir_vias.py` grava `CONCORDANCIA_TOTAL`; só o carimbo `executado_em_utc` muda;
- a planilha recalculada tem outro SHA-256, porque o LibreOffice grava a data de criação; a
  conferência é feita pelos valores;
- `sha256sum -c` acusa, por isso, só `custo_flash_pro.xlsx` e `concordancia_vias.json` depois de
  uma nova execução.

## Versão anterior

`versoes_anteriores/v1_2026-12-04/` guarda os seis arquivos alterados nos ajustes finais e o
manifesto da versão revisada. Os demais arquivos têm o mesmo SHA-256 nos dois manifestos, exceto
as cópias integrais da Google, listadas no manifesto antigo e não publicadas.

## Uso de inteligência artificial

Diagnóstico, scripts e relatório foram preparados pelo autor com apoio de Claude, da Anthropic, em
sessão do Claude Code. A pesquisa das cópias arquivadas e da PTAX foi feita na mesma sessão, com
acesso público ao Internet Archive e ao Banco Central.
