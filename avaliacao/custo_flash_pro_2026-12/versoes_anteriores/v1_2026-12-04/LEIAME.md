# Custo estimado de redação no experimento Flash × Pro (A.4)

Estimativa, feita em 04/12/2026, do custo de redação de cada narrativa do experimento pré-registrado
Gemini 2.5 Flash × Gemini 2.5 Pro (coleta de 30/08/2026). Atende ao item A.4 do parecer do
orientador de 30/11/2026. O cálculo usa só os tokens já registrados na coleta, as tarifas públicas
da página oficial de preços arquivada em 30/08/2026 e a PTAX do Banco Central. Não houve chamada a
modelo nem novo experimento.

**O valor é estimado pelas tarifas do nível pago, modalidade Standard, sem desconto por cache.** O
nível de cobrança da chave e os acertos de cache não foram registrados na coleta; o valor
efetivamente pago não é conhecido. Resultados e limitações em `RELATORIO_CUSTO_FLASH_PRO.md`.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `RELATORIO_CUSTO_FLASH_PRO.md` | metodologia, resultados, limitações e proposta de incorporação à monografia |
| `tarifas.csv` | tarifas usadas (US$ por milhão de tokens) e o trecho exato de cada uma na fonte |
| `calcular_custos.py` | primeira via, em `Decimal`; confere hashes e tarifas nas fontes antes de calcular |
| `custos_individuais.csv` | custo de cada uma das 28 gerações registradas (20 versionadas e 8 descartadas) |
| `custos_consolidados.json` | estatísticas por braço, gerações descartadas e registradas, cache, câmbio e resultados originais conferidos |
| `construir_planilha.py` | gera a segunda via, em planilha com fórmulas |
| `custo_flash_pro.xlsx` | planilha recalculada no LibreOffice (abas Tarifas, Cambio, Geracoes, Resumo) |
| `conferir_vias.py` e `concordancia_vias.json` | conferência entre as duas vias |
| `fontes/` | cópias das páginas oficiais arquivadas, respostas da PTAX e `FONTES.md` com endereços, datas e hashes |
| `SHA256_MANIFESTO.txt` | SHA-256 de todos os arquivos da pasta, exceto o próprio manifesto |

## Entradas lidas, sem alteração

- `../experimento_flash_pro.csv` (20 narrativas versionadas) e
  `../experimento_flash_pro_descartadas.csv` (8 gerações do incidente de coleta), conferidos pelo
  SHA-256 com CRLF normalizado para LF registrado em `../flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md`.
- `../flash_pro/resumo_experimento_flash_pro.json`, para conferir que fidelidade e cobertura do
  experimento continuam as mesmas.

## Como reproduzir

Requisitos: Python 3.12 com `openpyxl` (usado: 3.1.5) e LibreOffice (usado: 26.2). Nenhum script
usa rede ou chave de API. Os scripts gravam nesta pasta; para preservar os arquivos entregues, rode
numa cópia da pasta mantida dentro de `avaliacao/`.

```
python -I calcular_custos.py
python -I construir_planilha.py
soffice --headless --calc --convert-to xlsx --outdir _lo custo_flash_pro_formulas.xlsx
#   mover _lo/custo_flash_pro_formulas.xlsx para custo_flash_pro.xlsx
python -I conferir_vias.py
sha256sum -c SHA256_MANIFESTO.txt
```

O que se espera:

- `calcular_custos.py` interrompe com "FALHA" se algum hash ou tarifa não conferir; caso contrário,
  `custos_individuais.csv` e `custos_consolidados.json` saem idênticos aos entregues;
- `conferir_vias.py` grava `CONCORDANCIA_TOTAL`; só o carimbo `executado_em_utc` muda;
- a planilha recalculada tem outro SHA-256, porque o LibreOffice grava a data de criação; a
  conferência é feita pelos valores.

## Uso de inteligência artificial

Diagnóstico, scripts e relatório foram preparados pelo autor com apoio de Claude, da Anthropic, em
sessão do Claude Code. A pesquisa das cópias arquivadas e da PTAX foi feita na mesma sessão, com
acesso público ao Internet Archive e ao Banco Central.
