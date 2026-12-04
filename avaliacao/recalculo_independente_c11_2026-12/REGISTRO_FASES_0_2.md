# Registro das Fases 0 a 2 do recálculo independente (C.1.1, Etapa 5.1)

**Data:** 03/12/2026, 22h45.
**Situação:** Fases 0, 1 e 2 concluídas e congeladas. A Fase 3 (comparação com as narrativas) não
foi iniciada e aguarda a conferência e a autorização do autor.
**Protocolo:** `redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_1.md`, com o adendo de 03/12/2026, 22h35.

Nenhum código, métrica ou resultado do FundIA foi usado como entrada. Não houve chamada a modelo,
alteração da monografia, dos artefatos congelados, dos Apêndices B e C ou do Overleaf, nem commit.
Esta pasta está fora do Git até autorização (`?? avaliacao/recalculo_independente_c11_2026-12/`).

## 1. Fase 0: identidade da fonte

| Item | Resultado |
|---|---|
| ZIP | `auditoria_execucao_2026-10-18/itr_cia_aberta_2026.zip`, SHA-256 `56a82941d1c381b421a8075a584b498e4f183986ad526546e14682422773e6a1` |
| Documentos congelados | os três com o SHA-256 registrado (`500d0c0d…`, `96c32123…`, `044d8ad1…`) |
| Contas comparadas | 807: 306 na WEGE3, 206 na BBAS3 e 295 na ZAMP3. Demonstrações: DRE consolidada e individual, BP ativo e passivo e DFC consolidados |
| Valores iguais (atual e anterior) | 807 de 807 |
| Diferenças de descrição | 0 |
| Contas só no CSV ou só no documento | 0 |
| Duplicidades, versão, escala | nenhuma duplicidade; versão 1; MIL |
| **Resultado** | **IDENTIDADE_CONFIRMADA** (`identidade_fonte.json`) |

**Ocorrência registrada.** A primeira execução apontou seis contas da BBAS3 "só no CSV". A causa
estava no próprio script de verificação: as descrições longas dessas contas ficam separadas do
valor por um só espaço no documento, e o leitor exigia dois. Os valores eram idênticos. O leitor
foi corrigido para aceitar um espaço, e a segunda execução fechou em 807 de 807. O registro da
primeira execução está preservado em `identidade_fonte_execucao1_parser_2espacos.json`. A correção
não toca o recálculo: nenhuma das seis contas entra nas fórmulas.

## 2. Fase 1: extração

- **Linhas:** 3.198 de oito arquivos (BPA, BPP, DRE e DFC pelo método indireto, consolidados e
  individuais), das três empresas, com `DT_REFER` = 30/06/2026 e versão 1. Os individuais servem
  à busca de divergência de base da Fase 3.
- **Sem aritmética:** nenhuma operação na extração. Os valores ficam como texto em
  `fonte_extraida.csv`, com arquivo e linha de origem.
- **Integridade:** nenhuma duplicidade pela chave contábil completa; versão única 1; moeda REAL;
  escala MIL; um CNPJ por empresa. Nenhuma linha de outra versão foi descartada, porque não há
  outra versão (`integridade_fonte.json`).

## 3. Cobertura efetiva

| Medida | Previsto | Verificável | Não verificável | Não aplicável |
|---|---|---|---|---|
| Afirmações numéricas distintas | 106 (36 / 32 / 38) | 106 | 0 | 0 |
| Ocorrências nas narrativas | 150 (50 / 48 / 52) | 150 | 0 | 0 |
| Indicadores | 53 (45 de núcleo e 8 complementares) | 53 | 0 | 0 |
| Referências a contas (chave única) | 129 | 129 OK | 0 ausentes | 0 duplicadas |

As três ocorrências de "R$ 100" (recurso didático) ficam fora do inventário. Os indicadores que não
se aplicam à BBAS3 (dívida bruta e líquida, liquidez total, EBITDA) não são citados na narrativa e
ficam fora da contagem. A mesma narrativa declara que não se aplicam a banco.

## 4. Fase 2: planilha e segunda via

**Planilha:** `recalculo_independente_c11.xlsx`, gerada por `construir_planilha.py` e recalculada
pelo LibreOffice, que grava os valores junto das fórmulas.

| Aba | Conteúdo |
|---|---|
| `LEIAME` | fonte, regras, períodos |
| `Fonte` | as 3.198 linhas extraídas, com `CHAVE` por fórmula |
| `Contas` | 129 referências, com contagem exata de linhas, situação, linha de origem, descrição, valor em R$ mil e em reais |
| `Recalculo` | 106 afirmações, com fórmula em texto e em célula, valor integral, valor na unidade, P, A1 e A2 |
| `Fechamentos` | 23 conferências |

A planilha **não contém os valores citados nas narrativas**.

**Decisões de implementação, tomadas antes de calcular:**

- **Localização exata das contas.** A planilha usa `SUMPRODUCT` com comparação exata, e não
  `CONT.SE`/`CORRESP`. No LibreOffice, essas funções podem tratar "." e "|" como curinga ou
  expressão regular, e as chaves contêm os dois caracteres.
- **Proteção de ponto flutuante.** O valor na unidade é arredondado a 9 casas antes de P, A1 e A2,
  para que a representação binária não desloque o resultado de 1 ou 2 casas.

**Segunda via:** `segunda_via.py`, em aritmética decimal exata (`decimal`, 60 dígitos). Lê só
`fonte_extraida.csv`, não a planilha, e não compartilha código com o gerador da planilha.

**Concordância** (`conferir_vias.py`, `concordancia_vias.json`):

| Comparação | Resultado |
|---|---|
| Afirmações (valor integral, P, A1, A2, situação das contas) | 106 de 106 concordam |
| Fechamentos (lado esquerdo, lado direito, situação) | 23 de 23 concordam |
| Contas | 129 OK; 0 ausentes; 0 duplicadas |
| **Resultado** | **CONCORDANCIA_TOTAL** |

**Fechamentos** (fora dos denominadores):

- **20 de 23 fecham.** Fecham todas as identidades aritméticas:
  - na DRE, 3.05 = 3.03 + 3.04 e Δ3.11 = Δ3.05 + Δ3.06 + Δ3.08 + Δ3.10, nas três empresas;
  - na DFC, 6.05 = 6.01 + 6.02 + 6.03 + 6.04;
  - no balanço, ativo total = passivo total;
  - a composição do caixa da WEGE3;
  - a ausência de "Financiamento por Arrendamento" dentro da dívida bruta da WEGE3 e da ZAMP3, sem
    dupla contagem.
- **3 não fecham:** são as conferências de qualidade dos dados já previstas no diagnóstico (Seção
  3.3). A conta agregada tem saldo e as subcontas estão zeradas no CSV oficial:
  - F_W05: WEGE3, 1.01.02 "Aplicações Financeiras";
  - F_Z04: ZAMP3, 2.01.04 "Empréstimos e Financiamentos";
  - F_Z05: ZAMP3, 2.02.01 "Empréstimos e Financiamentos".

  Pelo protocolo, o recálculo usa a conta agregada. O fato fica registrado como característica da
  fonte, não como erro do recálculo.

**Bloqueios:** nenhum.

## 5. Congelamento (SHA-256)

| Arquivo | SHA-256 |
|---|---|
| `afirmacoes.csv` | `08a9d7a143d4bd09efaad807f45c7a2eb64e006f52162c3eedbf0211218a6f6f` |
| `ocorrencias.csv` | `64db0243fe54378a9802f7a4f2e05be8c25a47abbe35c0ee188f0ea0699c0162` |
| `fechamentos.csv` | `96a695f95b2b20e4ad4043041eb8faaeefab78dbf4d40725382c565f540ca632` |
| `mapear_ocorrencias.py` | `0d339b6d427d126affb12a87fc4da43aa0108c00ad96d483ef144aabc4f0fcec` |
| `verificar_identidade_fonte.py` | `78c406f32996568f9f35e046f5fd0abcacf0709a7bf068cf1deaed948026a2c6` |
| `identidade_fonte_execucao1_parser_2espacos.json` | `ba4ac3b81ece15529e70a4ffa05b2aab8d90c12fc6551ff69fd392dad89d78ae` |
| `identidade_fonte.json` | `f180cc589cf888081de57268c6901a75e9d8768d08a96c74eabdf3c20e7a7fb7` |
| `extrair_fonte.py` | `8585513b8c9b4a47ed58dab754f8d466afa803d3b9a5b19d3b9608b178bfdc8e` |
| `fonte_extraida.csv` | `6d0b0018f9bf636d45b3bcd70f0abd9dabe4187d4bfcbe2749b2019327ebe970` |
| `integridade_fonte.json` | `7276ebb58a6af1afbcb722c6b833acd43eac32487295d7f280f62fb6c6e8387e` |
| `construir_planilha.py` | `3ed07532a995d5661e052abee5617415275ce6e110f63fcc1118718164ce0a9d` |
| `recalculo_independente_c11.xlsx` | `92291647d14dcb81450b9e52fd25dae22556db83b057ab5619f2900ef5f764ba` |
| `segunda_via.py` | `02b987215113810bd982552945a67a73b50b154658a2839e29d93f46cf3e694b` |
| `segunda_via.csv` | `29c7c1271fd831de1aec05a8c4ddca91bc579f33f7795cbfbf2cdfc8838a1ae4` |
| `segunda_via_fechamentos.csv` | `bb7d989ba80a83045602f3edc6bd31e2954d6bf756bf28f22848607cbad6e1a8` |
| `conferir_vias.py` | `c5e3f5c55b4459cce64c722eb207463585d22b5a55f733a0712095a6c8b26fb5` |
| `concordancia_vias.json` | `7e86a2a7d5a267a9a46212fd1d6f3670550a42af34ae3560dddf0b6dd117ffb2` |
| `sortear_amostra.py` | `db5610c3c90ae97268a98628f1e242e269609f9f7dc09cc18933380d218c2772` |
| `amostra_autor.json` | `7b118d91e3b32293495641bbe9cd45c7ed227279f518f1ab7e4d721569910c56` |

Lista conferível em `SHA256_FASES_0_2.txt` (`sha256sum -c SHA256_FASES_0_2.txt`). Os quatro
primeiros arquivos têm os mesmos SHA-256 registrados no adendo do diagnóstico, antes do recálculo.

## 6. Amostra para a conferência pessoal do autor (D10)

O sorteio seguiu a regra pré-registrada (`random.Random(20261204).sample`, cinco por empresa,
espaço amostral de 21, 17 e 15 indicadores, empresas na ordem WEGE3, BBAS3 e ZAMP3), em
`sortear_amostra.py` e `amostra_autor.json`. São 15 indicadores e 31 afirmações (10 na WEGE3, 10
na BBAS3 e 11 na ZAMP3; corrigido em 03/12/2026, 23h40, ver Seção 7).

**Como conferir:**

1. Abra o ZIP `auditoria_execucao_2026-10-18/itr_cia_aberta_2026.zip` e extraia o arquivo indicado
   (por exemplo, `itr_cia_aberta_DRE_con_2026.csv`) para uma pasta à parte.
2. Abra o CSV no LibreOffice Calc com conjunto de caracteres "Europa Ocidental (ISO-8859-1)",
   separador ";" e idioma "Inglês (EUA)", para que o ponto de `VL_CONTA` seja lido como separador
   decimal. Os códigos podem ficar como texto.
3. Aplique o filtro automático e selecione:
   - `CD_CVM`, que no CSV oficial tem zeros à esquerda: `005410` na WEGE3, `001023` na BBAS3 e
     `024317` na ZAMP3. Em `amostra_autor.json` ele aparece sem os zeros;
   - `DT_REFER` = 2026-06-30 e `VERSAO` = 1;
   - `ORDEM_EXERC` e as datas da tabela abaixo, já que a DRE tem também o trimestre (de 01/04 a
     30/06), que **não** deve ser usado;
   - `CD_CONTA`.
4. Leia `VL_CONTA`, que está em R$ mil, e multiplique por 1.000.
5. Aplique a fórmula da tabela. `PCT(a,b)` = 100 × (a − b) / |b|; `PCTM(a,b)` = 100 × (|a| − |b|) /
   |b|. Os sinais vêm do CSV.
6. Compare com a planilha `recalculo_independente_c11.xlsx`:
   - aba `Recalculo`, coluna G: valor integral, em reais nas afirmações monetárias e em pontos
     percentuais nas variações;
   - aba `Recalculo`, coluna L: P, na unidade e com as casas das colunas H e J;
   - aba `Contas`, coluna O: valor em reais de cada conta.
7. Anote qualquer diferença. Uma divergência na amostra interrompe a Fase 3 até ser explicada.

**WEGE3** (no CSV, `CD_CVM` = `005410`), sorteados: WC1, W01, W12, W03, W07

| Indicador | Afirmação | Fórmula | Contas a localizar (arquivo; CD_CONTA; ORDEM_EXERC e período) | Comparar com |
|---|---|---|---|---|
| WC1 | WC1a | `DFC(6.01,S26)` | `DFC_MI_con`; `6.01` Caixa Líquido Atividades Operacionais; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 29 (colunas G e L); Contas, linha(s) 27 |
| WC1 | WC1b | `PCT(DFC(6.01,S26),DFC(6.01,S25))` | `DFC_MI_con`; `6.01` Caixa Líquido Atividades Operacionais; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DFC_MI_con`; `6.01` Caixa Líquido Atividades Operacionais; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 30 (colunas G e L); Contas, linha(s) 27, 28 |
| W01 | W01a | `DRE(3.11,S26)` | `DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 2 (colunas G e L); Contas, linha(s) 2 |
| W01 | W01b | `DRE(3.11,S25)` | `DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 3 (colunas G e L); Contas, linha(s) 3 |
| W01 | W01c | `PCT(DRE(3.11,S26),DRE(3.11,S25))` | `DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 4 (colunas G e L); Contas, linha(s) 2, 3 |
| W12 | W12a | `BPP(2.01.04,J26)+BPP(2.02.01,J26)` | `BPP_con`; `2.01.04` Empréstimos e Financiamentos; ÚLTIMO, 2026-06-30<br>`BPP_con`; `2.02.01` Empréstimos e Financiamentos; ÚLTIMO, 2026-06-30 | Recalculo, linha 21 (colunas G e L); Contas, linha(s) 21, 22 |
| W12 | W12b | `BPP(2.01.04,D25)+BPP(2.02.01,D25)` | `BPP_con`; `2.01.04` Empréstimos e Financiamentos; PENÚLTIMO, 2025-12-31<br>`BPP_con`; `2.02.01` Empréstimos e Financiamentos; PENÚLTIMO, 2025-12-31 | Recalculo, linha 22 (colunas G e L); Contas, linha(s) 23, 24 |
| W12 | W12c | `PCT(BPP(2.01.04,J26)+BPP(2.02.01,J26),BPP(2.01.04,D25)+BPP(2.02.01,D25))` | `BPP_con`; `2.01.04` Empréstimos e Financiamentos; ÚLTIMO, 2026-06-30<br>`BPP_con`; `2.02.01` Empréstimos e Financiamentos; ÚLTIMO, 2026-06-30<br>`BPP_con`; `2.01.04` Empréstimos e Financiamentos; PENÚLTIMO, 2025-12-31<br>`BPP_con`; `2.02.01` Empréstimos e Financiamentos; PENÚLTIMO, 2025-12-31 | Recalculo, linha 23 (colunas G e L); Contas, linha(s) 21, 22, 23, 24 |
| W03 | W03 | `100*DRE(3.11,S26)/DRE(3.01,S26)` | `DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.01` Receita de Venda de Bens e/ou Serviços; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 8 (colunas G e L); Contas, linha(s) 2, 4 |
| W07 | W07 | `DRE(3.06,S26)-DRE(3.06,S25)` | `DRE_con`; `3.06` Resultado Financeiro; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.06` Resultado Financeiro; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 13 (colunas G e L); Contas, linha(s) 12, 13 |

**BBAS3** (no CSV, `CD_CVM` = `001023`), sorteados: B06, B04, B09, B14, B15

| Indicador | Afirmação | Fórmula | Contas a localizar (arquivo; CD_CONTA; ORDEM_EXERC e período) | Comparar com |
|---|---|---|---|---|
| B06 | B06a | `DRE(3.01,S26)` | `DRE_con`; `3.01` Receitas de Intermediação Financeira; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 46 (colunas G e L); Contas, linha(s) 46 |
| B06 | B06b | `PCT(DRE(3.01,S26),DRE(3.01,S25))` | `DRE_con`; `3.01` Receitas de Intermediação Financeira; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.01` Receitas de Intermediação Financeira; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 47 (colunas G e L); Contas, linha(s) 46, 47 |
| B04 | B04a | `DRE(3.03,S26)-DRE(3.03,S25)` | `DRE_con`; `3.03` Resultado Bruto de Intermediação Financeira; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.03` Resultado Bruto de Intermediação Financeira; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 43 (colunas G e L); Contas, linha(s) 40, 41 |
| B04 | B04b | `DRE(3.04,S26)-DRE(3.04,S25)` | `DRE_con`; `3.04` Outras Despesas e Receitas Operacionais; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.04` Outras Despesas e Receitas Operacionais; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 44 (colunas G e L); Contas, linha(s) 42, 43 |
| B09 | B09a | `DRE(3.02,S26)` | `DRE_con`; `3.02` Despesas de Intermediação Financeira; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 51 (colunas G e L); Contas, linha(s) 48 |
| B09 | B09b | `PCTM(DRE(3.02,S26),DRE(3.02,S25))` | `DRE_con`; `3.02` Despesas de Intermediação Financeira; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.02` Despesas de Intermediação Financeira; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 52 (colunas G e L); Contas, linha(s) 48, 49 |
| B14 | B14a | `DFC(6.05,S26)` | `DFC_MI_con`; `6.05` Aumento (Redução) de Caixa e Equivalentes; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 62 (colunas G e L); Contas, linha(s) 58 |
| B14 | B14b | `DFC(6.05,S25)` | `DFC_MI_con`; `6.05` Aumento (Redução) de Caixa e Equivalentes; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 63 (colunas G e L); Contas, linha(s) 59 |
| B15 | B15a | `BPP(2.07,J26)` | `BPP_con`; `2.07` Patrimônio Líquido Consolidado; ÚLTIMO, 2026-06-30 | Recalculo, linha 64 (colunas G e L); Contas, linha(s) 60 |
| B15 | B15b | `PCT(BPP(2.07,J26),BPP(2.07,D25))` | `BPP_con`; `2.07` Patrimônio Líquido Consolidado; ÚLTIMO, 2026-06-30<br>`BPP_con`; `2.07` Patrimônio Líquido Consolidado; PENÚLTIMO, 2025-12-31 | Recalculo, linha 65 (colunas G e L); Contas, linha(s) 60, 61 |

**ZAMP3** (no CSV, `CD_CVM` = `024317`), sorteados: Z04, Z06, Z03, Z09, Z11

| Indicador | Afirmação | Fórmula | Contas a localizar (arquivo; CD_CONTA; ORDEM_EXERC e período) | Comparar com |
|---|---|---|---|---|
| Z04 | Z04a | `DRE(3.05,S25)` | `DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 78 (colunas G e L); Contas, linha(s) 70 |
| Z04 | Z04b | `DRE(3.05,S26)` | `DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 79 (colunas G e L); Contas, linha(s) 71 |
| Z04 | Z04c | `PCT(DRE(3.05,S26),DRE(3.05,S25))` | `DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 80 (colunas G e L); Contas, linha(s) 70, 71 |
| Z04 | Z04d | `DRE(3.05,S26)-DRE(3.05,S25)` | `DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.05` Resultado Antes do Resultado Financeiro e dos Tributos; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 81 (colunas G e L); Contas, linha(s) 70, 71 |
| Z06 | Z06a | `DRE(3.06,S26)-DRE(3.06,S25)` | `DRE_con`; `3.06` Resultado Financeiro; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.06` Resultado Financeiro; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 84 (colunas G e L); Contas, linha(s) 76, 77 |
| Z06 | Z06b | `DRE(3.06,S26)` | `DRE_con`; `3.06` Resultado Financeiro; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 85 (colunas G e L); Contas, linha(s) 76 |
| Z06 | Z06c | `PCTM(DRE(3.06,S26),DRE(3.06,S25))` | `DRE_con`; `3.06` Resultado Financeiro; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.06` Resultado Financeiro; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 86 (colunas G e L); Contas, linha(s) 76, 77 |
| Z03 | Z03 | `100*DRE(3.11,S26)/DRE(3.01,S26)` | `DRE_con`; `3.11` Lucro/Prejuízo Consolidado do Período; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.01` Receita de Venda de Bens e/ou Serviços; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 77 (colunas G e L); Contas, linha(s) 66, 68 |
| Z09 | Z09a | `DRE(3.06.01,S26)` | `DRE_con`; `3.06.01` Receitas Financeiras; ÚLTIMO, 2026-01-01 a 2026-06-30 | Recalculo, linha 92 (colunas G e L); Contas, linha(s) 82 |
| Z09 | Z09b | `PCT(DRE(3.06.01,S26),DRE(3.06.01,S25))` | `DRE_con`; `3.06.01` Receitas Financeiras; ÚLTIMO, 2026-01-01 a 2026-06-30<br>`DRE_con`; `3.06.01` Receitas Financeiras; PENÚLTIMO, 2025-01-01 a 2025-06-30 | Recalculo, linha 93 (colunas G e L); Contas, linha(s) 82, 83 |
| Z11 | Z11 | `BPA(1.01.01,J26)+BPA(1.01.02,J26)` | `BPA_con`; `1.01.01` Caixa e Equivalentes de Caixa; ÚLTIMO, 2026-06-30<br>`BPA_con`; `1.01.02` Aplicações Financeiras; ÚLTIMO, 2026-06-30 | Recalculo, linha 96 (colunas G e L); Contas, linha(s) 84, 85 |

## 7. Correção e conferência da amostra (03/12/2026, 23h40)

**Correção documental.** A Seção 6 informava "15 indicadores e 34 afirmações". A contagem correta,
conferida em `amostra_autor.json` e nas tabelas acima, é de **31 afirmações**: 10 na WEGE3, 10 na
BBAS3 e 11 na ZAMP3. O número 34 foi erro de redação deste registro, sem efeito no sorteio, na
planilha ou nos hashes. A versão anterior está preservada em
`REGISTRO_FASES_0_2_versao1_2026-12-03.md` (SHA-256 `528b32d0…`).

**Conferência da amostra (D10): humana, assistida por IA.** O autor conferiu os 15 indicadores e
as 31 afirmações. A localização dos dados e a organização das fórmulas tiveram apoio do ChatGPT,
que também comparou os resultados do autor com a planilha congelada. Antes, o autor havia
recebido de Claude os valores das contas e os resultados da planilha para esses indicadores. Por
isso a conferência **não é avaliação cega, não é verificação externa e não é extração integralmente
manual** pelo autor: é uma conferência humana assistida por ferramentas de IA, que reduz, sem
eliminar, a dependência do apoio de modelo.

**Resultado.** Os 31 valores informados pelo autor coincidem com o valor arredondado P da segunda
via e da planilha congelada. Em seguida, as 3.198 linhas de `fonte_extraida.csv` foram conferidas,
campo a campo, contra as linhas de origem do ZIP oficial: nenhuma diferença. Não houve
divergência na amostra, e a Fase 3 foi autorizada pelo autor.

**Z04d.** O valor exato é R$ 4.225 mil, um empate na terceira casa. P = 4,23 (meio para cima);
A1 = 4,22 (truncamento); A2 = 4,23 (parcelas arredondadas). O resultado P = 4,23 fica preservado.
A comparação com a narrativa segue só o protocolo aprovado (Fase 3).
