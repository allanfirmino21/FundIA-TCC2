# Recálculo independente das métricas da terceira rodada (C.1.1)

Recálculo, a partir dos dados abertos da CVM e sem o código do FundIA, dos 106 valores numéricos
distintos citados nas narrativas da terceira rodada da validação manual (WEGE3, BBAS3 e ZAMP3; ITR
de 30/06/2026, versão 1). A atividade atende ao item C.1.1 do parecer do orientador de 30/11/2026 e
foi executada em 03/12/2026, depois da validação e das avaliações do trabalho.

**Resultado:** 105 de 106 valores conferem pelo critério estrito (arredondamento meio para cima na
precisão exibida); 106 de 106 com a única diferença de arredondamento justificada pelo procedimento
pré-registrado. Detalhes, limitações e registro de divergências em `RELATORIO_RECALCULO_C11.md`.

## Leitura recomendada

1. `PROTOCOLO_DIAGNOSTICO_ETAPA5_1.md`: protocolo, com o adendo de 03/12/2026, 22h35, registrado
   antes de qualquer recálculo. É uma cópia do arquivo de trabalho
   `redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_1.md`; `redacao_tcc2/` é a pasta privada de
   redação da monografia e não faz parte deste repositório.
2. `REGISTRO_FASES_0_2.md`: identidade da fonte, extração, planilha, segunda via, amostra
   conferida pelo autor e correção datada.
3. `RELATORIO_RECALCULO_C11.md`: resultados, divergência, independência, limitações e proposta de
   incorporação na monografia.

## Fonte CVM

| Item | Valor |
|---|---|
| Arquivo | `itr_cia_aberta_2026.zip`, dados abertos de ITR de 2026 da CVM |
| Endereço | `https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/ITR/DADOS/itr_cia_aberta_2026.zip` |
| Cópia usada | baixada em 18/10/2026; 19.690.261 bytes |
| SHA-256 da cópia | `56a82941d1c381b421a8075a584b498e4f183986ad526546e14682422773e6a1` |
| Empresas | WEGE3 (CD_CVM 5410), BBAS3 (1023), ZAMP3 (24317); `DT_REFER` = 2026-06-30; `VERSAO` = 1 |

- **O ZIP não está neste repositório.** A CVM republica o arquivo anual, e um download atual terá
  outro SHA-256.
- **Identidade com os dados avaliados:** a Fase 0 compara, conta a conta, o CSV com os documentos
  congelados da rodada (`avaliacao/validacao_manual/*_v1_pos_decomposicao_v2/*_ITR_2026-06-30.txt`,
  com SHA-256 próprios). Com a cópia de 18/10, o resultado foi 807 de 807 contas iguais.
- **Sem o ZIP:** as linhas usadas estão em `fonte_extraida.csv`, com arquivo e linha de origem, e
  bastam para reproduzir as Fases 2 a 5.

## Estrutura

| Fase | Arquivos |
|---|---|
| Especificação (antes do recálculo) | `afirmacoes.csv` (106 afirmações, fórmulas por extenso), `ocorrencias.csv` (150 ocorrências mapeadas), `fechamentos.csv` (23 identidades e conferências), `mapear_ocorrencias.py` |
| 0. Identidade da fonte | `verificar_identidade_fonte.py`, `identidade_fonte.json`, `identidade_fonte_execucao1_parser_2espacos.json` (primeira execução, preservada) |
| 1. Extração | `extrair_fonte.py`, `fonte_extraida.csv`, `integridade_fonte.json` |
| 2. Recálculo | `construir_planilha.py`, `recalculo_independente_c11.xlsx` (congelada), `segunda_via.py`, `segunda_via.csv`, `segunda_via_fechamentos.csv`, `conferir_vias.py`, `concordancia_vias.json`, `sortear_amostra.py`, `amostra_autor.json` |
| 3. Comparação | `comparar_narrativas.py`, `comparacao.csv`, `divergencias.csv`, `resumo_fase3.json`, `testar_instrumento_fase3.py`, `teste_instrumento_fase3.json` |
| 4. Diagnóstico | `causas_fase4.csv` |
| 5. Consolidação | `construir_planilha_completa.py`, `recalculo_independente_c11_completa.xlsx`, `RELATORIO_RECALCULO_C11.md` |
| Registros e hashes | `REGISTRO_FASES_0_2.md` e sua versão anterior; `RELATORIO_RECALCULO_C11_versao1_2026-12-03.md`; `SHA256_FASES_0_2.txt`, `SHA256_FASE_3.txt`, `SHA256_FASES_4_5.txt`, `SHA256_PUBLICACAO.txt` |

## Como reproduzir

Requisitos: Python 3.12 com `openpyxl` (usado: 3.1.5); LibreOffice, para recalcular as planilhas
(usado: 26.2). Nenhum script usa rede, chave de API ou código do FundIA. Os scripts gravam as saídas
nesta pasta: para preservar os arquivos congelados, rode-os numa cópia da pasta, mantida na mesma
posição relativa (`avaliacao/recalculo_independente_c11_2026-12/`), porque a Fase 0 lê
`avaliacao/validacao_manual/`.

```
python -I mapear_ocorrencias.py
python -I verificar_identidade_fonte.py CAMINHO/itr_cia_aberta_2026.zip
python -I extrair_fonte.py CAMINHO/itr_cia_aberta_2026.zip
python -I construir_planilha.py
soffice --headless --calc --convert-to xlsx --outdir _lo recalculo_independente_c11_formulas.xlsx
#   mover _lo/recalculo_independente_c11_formulas.xlsx para recalculo_independente_c11.xlsx
python -I segunda_via.py
python -I conferir_vias.py
python -I sortear_amostra.py
python -I comparar_narrativas.py
python -I testar_instrumento_fase3.py
python -I construir_planilha_completa.py
soffice --headless --calc --convert-to xlsx --outdir _lo \
    recalculo_independente_c11_completa_formulas.xlsx
#   mover para recalculo_independente_c11_completa.xlsx
```

**O que se espera de cada passo:**

- conteúdo idêntico nos CSVs e nos JSONs, exceto os carimbos de data e hora (`executado_em_utc`) e,
  em `identidade_fonte.json`, o caminho do ZIP informado. Isso foi conferido numa cópia em
  03/12/2026;
- as planilhas recalculadas terão outro SHA-256, porque o LibreOffice grava metadados de criação.
  A conferência das planilhas é feita pelos valores, com `conferir_vias.py`.

## Conferência dos hashes

Na pasta:

```
sha256sum -c SHA256_PUBLICACAO.txt
sha256sum -c SHA256_FASES_0_2.txt
sha256sum -c SHA256_FASE_3.txt
```

`SHA256_PUBLICACAO.txt` cobre todos os arquivos da pasta no estado publicado. Os manifestos de
fase foram preservados como gravados.

**Ressalva sobre `SHA256_FASES_4_5.txt`.** Esse manifesto registra o relatório antes dos ajustes de
aprovação. Para ele, `sha256sum -c` acusa diferença em `RELATORIO_RECALCULO_C11.md`. A versão a que
o hash se refere (`03ef532a…`) está preservada em `RELATORIO_RECALCULO_C11_versao1_2026-12-03.md`. O
mesmo vale para `REGISTRO_FASES_0_2.md`: a versão anterior à correção da contagem da amostra está
em `REGISTRO_FASES_0_2_versao1_2026-12-03.md`.

## Uso de inteligência artificial e independência

- **Condução:** protocolo, scripts e relatórios foram preparados pelo autor com apoio de Claude, da
  Anthropic, em sessão do Claude Code.
- **Conferência da amostra:** 15 indicadores e 31 afirmações, conferidos pelo autor com apoio do
  ChatGPT. Foi uma conferência humana assistida por IA, não avaliação cega, verificação externa ou
  extração integralmente manual.
- **Independência:** o recálculo é independente do código e das métricas do FundIA, mas não do
  avaliador. Ver `RELATORIO_RECALCULO_C11.md`, Seções 4 e 5.
