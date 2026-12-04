# Diagnóstico e protocolo da Etapa 5.1: recálculo independente das métricas (C.1.1)

**Data:** 03/12/2026
**Escopo:** apenas diagnóstico e protocolo. Nenhum recálculo definitivo foi feito. A monografia, o
código do FundIA, os artefatos congelados, os Apêndices B e C, o repositório público e o Overleaf
não foram alterados, e não houve chamada a modelo nem commit.
**Objeto:** as narrativas da terceira rodada da validação manual (WEGE3, BBAS3 e ZAMP3; ITR de
30/06/2026, versão 1), nas pastas
`avaliacao/validacao_manual/<TICKER>_ITR_2026-06-30_v1_pos_decomposicao_v2/`.

---

## 1. Reconstrução da solicitação do orientador

O parecer de 30/11/2026, item C.1 ("A leitura manual confere o sistema contra ele mesmo"), observa
que o resultado de 141/141 e 150/150 vem de uma leitura em que cada número foi confrontado com
saídas do próprio sistema (métricas, resumo das demonstrações e trilha). Lembra também que o erro de
liquidez da WEGE3 na rodada inicial era justamente um erro de regra desse tipo. Propõe duas ações:

1. **C.1.1 (esta etapa):** recalcular de forma independente as métricas distintas citadas nas três
   narrativas da terceira rodada, "cerca de 15 por empresa", numa planilha, direto do CSV oficial da
   CVM e sem usar o código do FundIA. O resultado seria reportado como uma linha no Quadro 11:
   "métricas recalculadas de forma independente: X/X". O esforço estimado é de meio dia.
2. **C.1.2 (fora desta etapa):** segunda leitura da narrativa do Apêndice B por pessoa com formação
   em Contabilidade ou Finanças. Depende de terceiro e não é substituída pelo C.1.1.

Na versão atual, a monografia reconhece a lacuna em dois lugares:

- **Seção 3.5.1:** "o recálculo a partir das contas está documentado para os achados, mas não para
  todas as métricas derivadas, e um erro de regra não percebido passaria pela leitura";
- **Seção 4.7, validade de construção:** "A validação manual não teve [...] recálculo independente
  das métricas derivadas".

O Quadro 11 é o Quadro [n2] do Capítulo 4, que reúne as três rodadas.

---

## 2. Diagnóstico da validação anterior

### 2.1 Integridade do objeto

Os 12 artefatos da terceira rodada (narrativa, auditoria, execução e resultado de cada empresa)
conferem com os SHA-256 de `RELATORIO_correcao_causalidade.md`, Seção 9. Os três documentos-fonte
têm os mesmos SHA-256 registrados no protocolo do RAGAS e nas execuções anteriores:

| Empresa | Documento | SHA-256 |
|---|---|---|
| WEGE3 | `WEGE3_ITR_2026-06-30.txt` | `500d0c0d…` |
| BBAS3 | `BBAS3_ITR_2026-06-30.txt` | `96c32123…` |
| ZAMP3 | `ZAMP3_ITR_2026-06-30.txt` | `044d8ad1…` |

A terceira rodada foi gerada a partir do commit `c5f4464` (26/09/2026) com o diff `83eac381…`. A
deduplicação de arrendamentos (`777b256`, 27/09/2026) é posterior. A mensagem desse commit registra
que WEGE3 e ZAMP3 não mudam, mas isso também será conferido de forma independente (W13 e Z15).

### 2.2 Como os números foram conferidos

| Etapa | Procedimento | Fonte de comparação | Independência |
|---|---|---|---|
| Auditor 2.0 | casa cada número citado com um "fato" | 147 dos 150 números casados com **métrica calculada** pelo próprio sistema; só 3 com o documento CVM | nenhuma para métricas derivadas |
| Leitura manual | "Leitura manual integral de cada narrativa contra `resultado_analisar.json`" (relatório, Seção 5) | saídas do sistema: métricas, resumo, decomposição, trilha | nenhuma para métricas derivadas |
| Códigos de conta | confrontados com o arquivo oficial da CVM (Seção 3.5.1) | documento CVM | parcial: identidade da conta, não o cálculo |
| Fechamento da decomposição (626 de 629) | varredura feita pelo próprio código | saída do sistema | nenhuma |
| Recálculo a partir das contas | documentado só para os achados das rodadas (Quadro 10) | contas da CVM | sim, mas fora da terceira rodada |

Contagem dos auditores da terceira rodada:

| Empresa | Números (ocorrências) | Casados com métrica calculada | Casados com documento CVM | Recurso didático (ignorado) |
|---|---|---|---|---|
| WEGE3 | 51 | 49 | 1 | 1 |
| BBAS3 | 49 | 48 | 0 | 1 |
| ZAMP3 | 53 | 50 | 2 | 1 |

Os 150 "números corretos na revisão manual" do Quadro 11 são essas ocorrências, sem os três
recursos didáticos ("R$ 100").

### 2.3 Inventário dos valores citados

A extração por expressão regular do texto das narrativas e a lista do auditor coincidem
exatamente: 51, 49 e 53 ocorrências e 37, 33 e 39 valores distintos. Sem o "R$ 100" didático,
ficam **106 valores distintos**: 36 na WEGE3, 32 na BBAS3 e 38 na ZAMP3.

O que já foi conferido e o que falta:

| Situação | Valores |
|---|---|
| Conferidos contra o documento CVM pelo auditor | 3 (WEGE3 "R$ 627,84 milhões"; ZAMP3 "-R$ 169,28 milhões" e "R$ 6,06 milhões") |
| Conferidos só contra saídas do sistema | os demais 103 |
| Já recalculados de forma independente na terceira rodada | nenhum documentado |
| Recalculados a partir das contas em rodadas anteriores, por causa dos achados | liquidez total e dívida líquida da WEGE3; captação no mercado aberto da BBAS3; decomposição da BBAS3 (Figura 5) |

Mesmo os casos recalculados antes precisam de recálculo nesta rodada. Os valores mudaram depois das
correções, e o recálculo anterior foi feito no ciclo de correção, não como conferência
independente da rodada final.

---

## 3. Disponibilidade e integridade das fontes oficiais

### 3.1 Fonte primária proposta

O ZIP de dados abertos do ITR 2026 da CVM, baixado em 18/10/2026, está preservado em
`auditoria_execucao_2026-10-18/itr_cia_aberta_2026.zip` (SHA-256 `56a82941…`, 19.690.261 bytes). Ele
tem 19 arquivos, entre eles `itr_cia_aberta_2026.csv` (índice) e os CSVs consolidados e individuais
de BPA, BPP, DRE, DFC (MI e MD), DVA e DMPL.

| Empresa | CD_CVM | Versão no índice | DT_RECEB | ID_DOC |
|---|---|---|---|---|
| WEGE3 | 5410 | 1 | 22/07/2026 | 159608 |
| BBAS3 | 1023 | 1 | 12/08/2026 | 160511 |
| ZAMP3 | 24317 | 1 | 07/08/2026 | 160323 |

Nas três empresas e em todas as demonstrações consolidadas, `VERSAO` = 1, `MOEDA` = REAL e
`ESCALA_MOEDA` = MIL.

| Demonstração | Períodos nos CSVs |
|---|---|
| BPA e BPP | ÚLTIMO = 30/06/2026; PENÚLTIMO = 31/12/2025 |
| DRE | ÚLTIMO: 01/01 a 30/06/2026 **e** 01/04 a 30/06/2026; PENÚLTIMO: os mesmos intervalos de 2025 |
| DFC | só o método indireto (`DFC_MI`) nas três; 01/01 a 30/06 de 2026 e de 2025 |

A DRE traz o semestre e o trimestre. O recálculo usa o semestre, que é o período declarado nas
narrativas ("1º semestre (6 meses acumulados)"). O trimestre entra só na busca de divergência de
período (Seção 5.4).

### 3.2 Limitações da fonte e verificação proposta

- O ZIP usado na coleta do RAGAS e na construção do dataset (`4f89a998…`) não foi localizado nesta
  máquina. O ZIP de 18/10 é outra cópia, posterior.
- Os documentos `.txt` congelados foram gerados pelo próprio FundIA a partir do CSV. Servem para
  conferir a **identidade dos dados**, não como fonte do recálculo.
- **Verificação de identidade (passo 0 do protocolo):** para cada empresa, comparar cada par
  (`CD_CONTA`, período, `VL_CONTA`) de BPA, BPP, DRE semestral e DFC_MI do CSV de 18/10 com o valor
  correspondente do documento congelado. Esse passo só compara dados, sem calcular métricas.
  Qualquer diferença interrompe o recálculo e é registrada antes de qualquer outro passo.
- **Opcional, com autorização** (é um download): baixar o ZIP vigente da CVM para confirmar que a
  versão 1 continua sendo a mais recente. A regra é manter a versão 1, a avaliada, e só registrar
  uma eventual versão nova.

### 3.3 Particularidades do plano de contas que o protocolo precisa tratar

Encontradas ao listar códigos e descrições das contas, sem consultar valores:

1. **Contas agregadas com subcontas zeradas.**
   - WEGE3: "Aplicações Financeiras" (1.01.02) tem saldo, e as subcontas 1.01.02.01 a .03 estão
     zeradas.
   - ZAMP3: "Empréstimos e Financiamentos" (2.01.04 e 2.02.01) tem saldo, e as subcontas estão
     zeradas.
   - Regra: usar sempre a conta agregada como entregue e registrar a soma das subcontas apenas como
     observação de qualidade dos dados.
2. **Conta homônima dentro do caixa (WEGE3).** "Aplicações Financeiras" aparece em 1.01.01.02, como
   componente de "Caixa e Equivalentes de Caixa", e em 1.01.02, como aplicação de curto prazo. Somar
   a primeira ao caixa foi o erro da rodada inicial; o protocolo fixa a conta pelo código.
3. **Arrendamentos fora de "Empréstimos e Financiamentos".** Na WEGE3 e na ZAMP3, "Financiamento
   por Arrendamento" (2.01.04.03 e 2.02.01.03) está zerado. Os passivos de arrendamento ficam em
   contas próprias da companhia (`ST_CONTA_FIXA` = N), dentro de "Outros":
   - WEGE3: 2.01.05.02.07 e 2.02.02.02.05, "Arrendamentos";
   - ZAMP3: 2.01.05.02.08 "Passivos de arrendamento" e 2.02.02.02.06 "Passivos de arrendamentos".
4. **Plano de instituição financeira (BBAS3).** Sem ativo e passivo circulantes. "Caixa e
   Equivalentes de Caixa" é a conta 1.01. Depósitos (2.02.01) e Captações no Mercado Aberto
   (2.02.02) ficam em "Passivos Financeiros ao Custo Amortizado". O patrimônio líquido é o 2.07. A
   linha de IR/CS (3.06) e o lucro (3.11) têm códigos diferentes dos das não financeiras.
5. **Lucro consolidado e lucro atribuído ao controlador.** A 3.11 é o resultado consolidado; a
   3.11.01, o atribuído aos sócios da controladora. A WEGE3 tem não controladores com saldo
   (3.11.02 e 2.03.09); na ZAMP3 essas contas estão zeradas.

---

## 4. Lista proposta de métricas por empresa

### 4.1 Critérios de seleção

Seguindo a recomendação do orientador, cada empresa tem **15 indicadores de núcleo**, escolhidos por
quatro critérios:

- (a) citados na narrativa;
- (b) exigem cálculo (soma, diferença, razão ou variação), e não só transcrição;
- (c) envolvem particularidade contábil da empresa;
- (d) ligam-se a erros de rodadas anteriores ou a componentes da decomposição.

Os valores citados que ficam fora do núcleo formam um **bloco complementar**: são, em sua maioria,
transcrições de linhas da DFC e do balanço. O recálculo do bloco custa pouco e permite reportar
também "todos os valores citados" (Seção 10, D1). Nenhum indicador foi imposto a uma empresa em que
não se aplica: na BBAS3, dívida bruta e líquida, liquidez total e resultado bruto industrial ficam
como **não aplicáveis**, o que coincide com o que a própria narrativa declara.

Notação: Δ*X* = *X*(1S26) − *X*(1S25) com o sinal do CSV; *X*@30/06/26 e *X*@31/12/25 indicam saldos
de balanço; códigos são `CD_CONTA` da demonstração consolidada.

### 4.2 WEGE3 (não financeira; 36 valores citados)

| ID | Indicador | Valores citados | Contas | Fórmula independente | Critério |
|---|---|---|---|---|---|
| W01 | Lucro consolidado e variação | R$ 3,23 bi; R$ 3,33 bi; −3,1% ("caiu") | DRE 3.11 Lucro/Prejuízo Consolidado do Período | 3.11 em 1S26 e 1S25; (a − p)/p | a, b |
| W02 | Receita e variação | R$ 19,61 bi; R$ 20,29 bi; −3,3% | DRE 3.01 Receita de Venda de Bens e/ou Serviços | idem | a, b |
| W03 | Margem líquida ("a cada R$ 100") | R$ 16,45 | 3.11 e 3.01, 1S26 | 100 × 3.11 / 3.01 | b |
| W04 | Variação absoluta do lucro | R$ 103,60 mi (de 3,33 para 3,23) | 3.11 | Δ3.11 | b, d |
| W05 | Contribuição do resultado antes do resultado financeiro e dos tributos | R$ 159,93 mi ("reduziu") | 3.05 | Δ3.05 | b, d |
| W06 | Abertura do subtotal | R$ 383,21 mi (Resultado Bruto, "reduziu"); R$ 223,28 mi (Despesas/Receitas Operacionais, "aumentou") | 3.03; 3.04 | Δ3.03; Δ3.04; fechamento Δ3.05 = Δ3.03 + Δ3.04 | b, d |
| W07 | Contribuição do resultado financeiro | R$ 18,22 mi ("aumentou") | 3.06 consolidada | Δ3.06; busca na DRE individual se não conferir | b, d (erro de base da rodada inicial) |
| W08 | Resultado antes dos tributos | R$ 3,87 bi; R$ 141,71 mi ("diminuição") | 3.07 | 3.07 em 1S26; Δ3.07 | b, d |
| W09 | Contribuição do IR/CS | R$ 38,11 mi ("aumentou") | 3.08 | Δ3.08; fechamento Δ3.11 = Δ3.05 + Δ3.06 + Δ3.08 + Δ3.10 | b, d |
| W10 | Liquidez total e componentes | R$ 8,80 bi; R$ 7,75 bi; R$ 1,05 bi | BPA 1.01.01 Caixa e Equivalentes de Caixa; 1.01.02 Aplicações Financeiras | 1.01.01 + 1.01.02 @30/06/26; **nunca** 1.01.01.02 | b, c, d (erro da rodada inicial) |
| W11 | Variação do caixa e equivalentes | +23,1% | 1.01.01 | (1.01.01@30/06/26 − @31/12/25) / @31/12/25 | b |
| W12 | Dívida bruta e variação | R$ 5,07 bi; R$ 4,59 bi; +10,4% | BPP 2.01.04 e 2.02.01 Empréstimos e Financiamentos | 2.01.04 + 2.02.01 nas duas datas; (a − p)/p | b, c |
| W13 | Arrendamentos e dívida bruta com arrendamentos | R$ 768,39 mi; R$ 5,83 bi | 2.01.05.02.07 e 2.02.02.02.05 Arrendamentos; W12 | soma dos dois; W12 + W13; conferir que 2.01.04.03 e 2.02.01.03 estão zeradas (sem dupla contagem) | b, c |
| W14 | Dívida líquida | −R$ 3,73 bi ("negativa em R$ 3,73 bilhões") | W12, W10 | W12 − W10 @30/06/26 | b, c, d (erro da rodada inicial) |
| W15 | Resultado bruto e variação | R$ 6,37 bi; −5,7% | 3.03 | 3.03 em 1S26; (a − p)/p | a, b |

Bloco complementar: R$ 2,45 bi e +24,6% (6.01 Caixa Líquido Atividades Operacionais); −R$ 1,42 bi
(6.02); R$ 627,84 mi, "de negativo para positivo" (6.03); R$ 1,45 bi, "de negativo para positivo"
(6.05 Aumento (Redução) de Caixa e Equivalentes); R$ 20,19 bi e +8,8% (2.03 Patrimônio Líquido
Consolidado); R$ 46,67 bi e +9,4% (1 Ativo Total). Também a direção "IR/CS menos negativo" (3.08).
São 9 valores; o núcleo cobre os outros 27.

### 4.3 BBAS3 (instituição financeira; 32 valores citados)

| ID | Indicador | Valores citados | Contas | Fórmula independente | Critério |
|---|---|---|---|---|---|
| B01 | Lucro consolidado e variação | R$ 6,36 bi; R$ 7,76 bi; −18,0% | DRE 3.11 Lucro ou Prejuízo Líquido Consolidado do Período | 3.11 em 1S26 e 1S25; (a − p)/p | a, b, c |
| B02 | Variação absoluta do lucro | R$ 1,40 bi ("diminuiu") | 3.11 | Δ3.11 | b, d |
| B03 | Contribuição do resultado antes dos tributos | R$ 1,08 bi ("aumentou") | 3.05 Resultado antes dos Tributos sobre o Lucro | Δ3.05 | b, d (erro causal da segunda rodada) |
| B04 | Abertura do subtotal | R$ 1,50 bi (Resultado Bruto de Intermediação, "aumentou"); R$ 417,26 mi (Outras Despesas e Receitas Operacionais, "reduziram") | 3.03; 3.04 | Δ3.03; Δ3.04; fechamento Δ3.05 = Δ3.03 + Δ3.04 | b, d |
| B05 | Contribuição do IR/CS | R$ 2,48 bi ("reduziu") | 3.06 Imposto de Renda e Contribuição Social sobre o Lucro | Δ3.06 com o sinal do CSV (linha positiva nos dois períodos); fechamento Δ3.11 = Δ3.05 + Δ3.06 + Δ3.08 + Δ3.10 | b, c, d (Figura 5) |
| B06 | Receitas de intermediação e variação | R$ 160,75 bi; +7,7% | 3.01 Receitas de Intermediação Financeira | 3.01 em 1S26; (a − p)/p | a, b, c |
| B07 | Lucro por R$ 100 de receita | R$ 3,96 | 3.11 e 3.01 | 100 × 3.11 / 3.01, com a "receita" definida na narrativa | b, c |
| B08 | Resultado bruto de intermediação e variação | R$ 49,46 bi; +3,1% | 3.03 | idem | a, b, c |
| B09 | Despesas de intermediação e variação | −R$ 111,28 bi; +9,9% ("mais negativas") | 3.02 Despesas de Intermediação Financeira | 3.02 em 1S26; (\|a\| − \|p\|)/\|p\| | b, c |
| B10 | Caixa e equivalentes e variação | R$ 65,02 bi; +9,0% | BPA 1.01 Caixa e Equivalentes de Caixa | 1.01 nas duas datas | b, c |
| B11 | Depósitos e variação | R$ 954,02 bi; +6,2% | BPP 2.02.01 Depósitos | 2.02.01 nas duas datas | b, c |
| B12 | Captação no mercado aberto e variação | R$ 845,41 bi; +16,3% | BPP 2.02.02 Captações no Mercado Aberto | 2.02.02 nas duas datas | b, c, d (métrica ausente na rodada inicial) |
| B13 | Caixa operacional e variação | R$ 34,04 bi; R$ 72,35 bi; −53,0% | DFC 6.01 Caixa Líquido das Atividades Operacionais | 6.01 em 1S26 e 1S25; (a − p)/p | b |
| B14 | Aumento (redução) de caixa | R$ 5,38 bi (1S26); redução de R$ 18,23 bi (1S25) | 6.05 Aumento (Redução) de Caixa e Equivalentes | 6.05 nos dois semestres, com sinal | b |
| B15 | Patrimônio líquido e variação | R$ 190,77 bi; −1,4% | BPP 2.07 Patrimônio Líquido Consolidado | 2.07 nas duas datas; busca em 2.07.01 se não conferir | b, c |

Bloco complementar: −R$ 81,64 bi e −R$ 18,70 bi (6.02); −R$ 1,29 bi e −R$ 6,98 bi (6.03). São 4
valores; o núcleo cobre os outros 28.

Não aplicáveis, registrados como tais: dívida bruta, dívida líquida e liquidez total (a narrativa
declara que não se aplicam a banco), EBITDA e margem bruta. Observação conceitual a registrar sem
contar como divergência: "lucro por R$ 100 de receita" sobre receitas brutas de intermediação não é
indicador bancário usual. A narrativa define a base explicitamente, e o recálculo confere a
aritmética dessa definição.

### 4.4 ZAMP3 (não financeira, prejuízo nos dois períodos, arrendamentos; 38 valores citados)

| ID | Indicador | Valores citados | Contas | Fórmula independente | Critério |
|---|---|---|---|---|---|
| Z01 | Prejuízo consolidado e variação | −R$ 154,68 mi; −R$ 116,01 mi; "1,3 vezes maior"; "aumentou 33,3%" | DRE 3.11 Lucro/Prejuízo Consolidado do Período | 3.11 nos dois semestres; \|a\|/\|p\|; (\|a\| − \|p\|)/\|p\| | a, b, c |
| Z02 | Receita e variação | R$ 2,72 bi; R$ 2,44 bi; +11,2% | 3.01 | idem W02 | a, b |
| Z03 | Perda por R$ 100 de receita | R$ 5,69 | 3.11 e 3.01 | 100 × \|3.11\| / 3.01 | b, c |
| Z04 | Resultado antes do resultado financeiro e dos tributos | R$ 22,53 mi; R$ 26,76 mi; +18,8%; contribuição +R$ 4,22 mi | 3.05 | 3.05 nos dois semestres; (a − p)/p; Δ3.05 | b, c, d (EBITDA × EBIT em execução intermediária) |
| Z05 | Abertura do subtotal | +R$ 278,33 mi (Resultado Bruto); −R$ 274,11 mi (Despesas/Receitas Operacionais) | 3.03; 3.04 | Δ3.03; Δ3.04; fechamento | b, d |
| Z06 | Resultado financeiro | −R$ 169,28 mi; "+17,1%" ("mais negativo"); contribuição −R$ 24,68 mi | 3.06 | 3.06 em 1S26; (\|a\| − \|p\|)/\|p\|; Δ3.06 | b, c, d (erro de associação da rodada inicial) |
| Z07 | Resultado antes dos tributos | −R$ 142,52 mi; −R$ 122,07 mi | 3.07 | 3.07 nos dois semestres | b |
| Z08 | IR/CS e contribuição | +R$ 6,06 mi (1S25); −R$ 12,16 mi (1S26); contribuição −R$ 18,22 mi | 3.08 | 3.08 nos dois semestres; Δ3.08; fechamento Δ3.11 = Δ3.05 + Δ3.06 + Δ3.08 + Δ3.10 | b, c, d |
| Z09 | Receitas financeiras e variação | R$ 40,32 mi; +21,4% | 3.06.01 Receitas Financeiras | idem | b |
| Z10 | Resultado bruto e variação | R$ 1,85 bi; +17,7% | 3.03 | idem | a, b |
| Z11 | Liquidez total | R$ 368,55 mi | BPA 1.01.01; 1.01.02 Aplicações Financeiras | 1.01.01 + 1.01.02 @30/06/26 | b, c |
| Z12 | Caixa e equivalentes e variação | R$ 208,26 mi; R$ 135,65 mi; −34,9% | 1.01.01 | saldos nas duas datas; (a − p)/p | b |
| Z13 | Dívida bruta e variação | R$ 1,26 bi; R$ 1,55 bi; +22,9% | BPP 2.01.04 e 2.02.01 (contas agregadas; subcontas zeradas) | 2.01.04 + 2.02.01 nas duas datas | b, c |
| Z14 | Dívida líquida | R$ 679,53 mi (31/12/25); R$ 1,18 bi (30/06/26) | Z13, Z11 e liquidez @31/12/25 | dívida bruta − (1.01.01 + 1.01.02), nas duas datas | b, c |
| Z15 | Arrendamentos e visões ampliadas | R$ 884,29 mi; R$ 2,43 bi; R$ 2,06 bi | 2.01.05.02.08 Passivos de arrendamento; 2.02.02.02.06 Passivos de arrendamentos | soma dos dois; Z13 + Z15; Z14 + Z15; conferir 2.01.04.03 e 2.02.01.03 zeradas | b, c |

Os 15 indicadores cobrem os 38 valores; não há bloco complementar.

### 4.5 Resumo da seleção

| Empresa | Indicadores de núcleo | Valores no núcleo | Valores no bloco complementar | Total de valores citados |
|---|---|---|---|---|
| WEGE3 | 15 | 27 | 9 | 36 |
| BBAS3 | 15 | 28 | 4 | 32 |
| ZAMP3 | 15 | 38 | 0 | 38 |
| **Total** | **45** | **93** | **13** | **106** |

Além disso, as identidades de fechamento da decomposição (W06, W09, B04, B05, Z05 e Z08) são
verificadas na própria fonte. Elas não são valores citados e não entram nos denominadores.

---

## 5. Fórmulas e critérios de conferência

### 5.1 Fontes das definições

- **Contas e períodos:** plano de contas e campos dos dados abertos da CVM (`CD_CONTA`, `DS_CONTA`,
  `ORDEM_EXERC`, `DT_INI_EXERC`, `DT_FIM_EXERC`, `ESCALA_MOEDA`).
- **Estrutura das demonstrações e base consolidada:** CPC 26 (R1), CPC 21 (R1) para a demonstração
  intermediária, CPC 03 (R2) para a DFC e ICPC 09 (R3) para a consolidação. Todos já estão nas
  referências da monografia.
- **Dívida bruta, dívida líquida e liquidez total:** não são definidas pelas normas. O recálculo usa
  a definição que a **própria narrativa declara ao leitor**:
  - "dívida bruta (empréstimos e financiamentos)";
  - "liquidez total (caixa e equivalentes mais aplicações financeiras de curto prazo)";
  - "dívida líquida (dívida bruta menos o dinheiro disponível)";
  - arrendamentos à parte, somados só nas visões "com arrendamentos".

  A composição variável dessas medidas é reconhecida em Damodaran (s.d.), já citado na Seção 2.1.2.
- **Variação percentual:** (atual − anterior) / anterior para bases positivas. Para linhas negativas
  descritas por magnitude ("mais negativo", "prejuízo aumentou"), (|atual| − |anterior|) /
  |anterior|. Para "X vezes maior", |atual| / |anterior|. Com mudança de sinal, nenhum percentual;
  só a direção.
- **Contribuição na decomposição:** diferença do valor da linha entre os semestres, com o sinal do
  CSV. Uma linha de imposto positiva que diminui contribui negativamente. Essa é a definição
  aritmética da ponte contábil, e não depende do código do sistema.

### 5.2 Unidades, arredondamento e tolerância (fixados agora)

1. Valores dos CSVs em R$ mil (`ESCALA_MOEDA` = MIL), convertidos para reais com aritmética decimal
   exata.
2. Cada valor citado é lido na unidade e na precisão em que aparece: "bilhões" ou "milhões", com
   duas casas; percentuais com uma casa; "R$ X por R$ 100" com duas; "vezes" com uma.
3. **Confere:** o valor recalculado, em precisão integral e arredondado meio para cima na unidade e
   na precisão exibidas, é igual ao citado.
4. **Divergência de arredondamento:** o citado difere em exatamente uma unidade da última casa e é
   igual ao valor truncado ou ao valor obtido a partir de parcelas já arredondadas. Não é erro;
   conta como valor correto no total e aparece em linha própria.
5. **Nenhuma outra tolerância.** Fica proibido ajustar fórmulas, contas ou tolerâncias depois de ver
   a comparação. Qualquer revisão vira emenda datada, e o resultado original continua reportado.
6. **Sinal e direção:** valores com sinal explícito ("−R$") são comparados com sinal. Contribuições
   descritas por verbo ("reduziu", "aumentou o resultado") são comparadas em módulo, e o sinal do
   Δ precisa concordar com o verbo.

### 5.3 Classes de resultado

| Classe | Regra | Conta como correto? |
|---|---|---|
| CONFERE | item 3 acima | sim |
| DIV_ARREDONDAMENTO | item 4 acima | sim, em linha própria |
| DIV_NUMERICA | conceito, período e base corretos, mas o valor difere além do arredondamento | não |
| DIV_CONCEITUAL | o valor confere com outra conta ou outro conceito (por exemplo, 3.11.01 no lugar de 3.11, ou 1.01.01.02 somada ao caixa) | não |
| DIV_PERIODO | o valor confere com outro período (trimestre no lugar de semestre, anterior no lugar de atual) | não |
| DIV_BASE | o valor confere com a demonstração individual | não |
| DIV_SINAL_DIRECAO | o módulo confere, mas o sinal ou o verbo de direção está errado | não |
| NAO_APLICAVEL | indicador não se aplica e não foi citado | fora do denominador |
| NAO_VERIFICAVEL | a fonte não permite recalcular (conta ausente, por exemplo) | fora do denominador, listado à parte |

### 5.4 Procedimento de classificação de uma divergência (fixado agora)

Quando um valor não confere, busca-se, nesta ordem e só nestas fontes:

1. o outro período da mesma conta (semestre ou trimestre; atual ou anterior);
2. a mesma conta na demonstração individual (`_ind`);
3. as contas listadas como alternativas no próprio protocolo (3.11.01 para o lucro; 2.07.01 ou
   2.03.01 a 2.03.08 para o PL; 1.01.01.02 para a liquidez da WEGE3);
4. o valor com sinal invertido.

A primeira coincidência define a classe. Sem coincidência, a classe é DIV_NUMERICA. Qualquer outra
hipótese de causa fica registrada como observação, sem mudar a classe.

---

## 6. Protocolo de recálculo independente

### 6.1 Regras de independência

- Nenhuma importação de `modulos/`, de `avaliacao/` ou de qualquer código do FundIA. Os scripts
  novos só leem o ZIP da CVM e escrevem a planilha.
- Nenhuma fórmula copiada do código. As fórmulas da Seção 4 foram escritas a partir das contas e
  das definições da Seção 5.1.
- Nenhuma métrica do sistema (`resultado_analisar.json`, `auditoria.json`, trilha) entra como dado.
- Os valores citados são transcritos do texto de `narrativa.md`, não do resultado do sistema.
- Recálculo e comparação ficam em fases separadas (Seção 6.2).

**Independência computacional não é independência do avaliador.** Quem desenha e executa este
protocolo (o autor, com apoio de Claude, da Anthropic, em sessão do Claude Code) participou do
desenvolvimento do FundIA. Para preparar este diagnóstico, leu as definições do sistema (Quadro
[m6]) e viu parte dos valores calculados por ele. O recálculo reduz a circularidade
**computacional** (fórmula, conta e dado), mas não a do julgamento. A verificação por terceiro
continua sendo o C.1.2.

### 6.2 Fases

| Fase | O que faz | Congelamento |
|---|---|---|
| 0. Identidade da fonte | CSV de 18/10 × documentos congelados, conta a conta (Seção 3.2) | registro com SHA-256; diferença interrompe |
| 1. Extração | filtra do ZIP as linhas das três empresas (versão 1, DT_REFER 30/06/2026, demonstrações consolidadas e individuais usadas), **sem nenhuma operação aritmética** | CSV extraído com SHA-256 |
| 2. Recálculo | planilha com fórmulas explícitas sobre a aba de fonte; segunda via de conferência em script aritmético simples, escrito à parte | planilha e resultados com SHA-256, **antes** de abrir a comparação |
| 3. Comparação com as narrativas | valores transcritos do texto; classificação pela Seção 5 | aba de comparação e registro de divergências |
| 4. Diagnóstico (opcional) | só para divergências: comparar com as métricas do sistema para localizar a causa | anotação; não muda a classe |
| 5. Relatório | quadro por empresa, registro individual, relatório metodológico, proposta para a Etapa 5.5 | SHA-256 de todos os artefatos |

A segunda via da Fase 2 é um script de poucas linhas que lê o mesmo CSV extraído e refaz cada
fórmula em aritmética decimal. As duas vias precisam concordar em todos os valores; uma
discordância é erro de implementação da planilha, corrigido e registrado antes da Fase 3.

### 6.3 Execução e verificação humana

- A planilha é recalculada pelo LibreOffice (instalado), para que os valores fiquem gravados junto
  das fórmulas.
- O autor confere pessoalmente, no CSV oficial, uma amostra de 5 indicadores por empresa, sorteados
  com semente registrada, antes da Fase 3. Isso reduz, sem eliminar, a dependência do apoio de
  modelo na execução.
- Nenhuma chamada a modelo de linguagem em nenhuma fase.

---

## 7. Estrutura da planilha e dos entregáveis

Local proposto: `avaliacao/recalculo_independente_c11_2026-12/`, sem commit até autorização (Seção
10, D6).

**`recalculo_independente_c11.xlsx`:**

| Aba | Conteúdo |
|---|---|
| `LEIAME` | objetivo, fonte, SHA-256 do ZIP e do CSV extraído, regras da Seção 5, data, versão do protocolo |
| `Fonte` | linhas do CSV extraído, sem alteração: CD_CVM, demonstração, base, ORDEM_EXERC, DT_INI e DT_FIM, CD_CONTA, DS_CONTA, VL_CONTA, ESCALA_MOEDA, ST_CONTA_FIXA |
| `Contas` | uma linha por conta usada, com `SOMASES` sobre a aba `Fonte` (empresa, demonstração, período, código); valor em R$ mil |
| `Recalculo` | uma linha por valor citado: ID do indicador, fórmula explícita sobre `Contas`, valor em reais em precisão integral, unidade e precisão exibidas, valor arredondado |
| `Fechamentos` | identidades da decomposição e conferências de subcontas zeradas e de não dupla contagem de arrendamentos |
| `Comparacao` | Fase 3: texto citado, valor lido, valor recalculado arredondado, classe, observação |
| `Divergencias` | uma linha por divergência: classe, fonte coincidente pela Seção 5.4, trecho da narrativa, consequência |
| `Quadro_resumo` | contagens por empresa: indicadores e valores que conferem, por classe |

**Outros arquivos:**

- `extrair_fonte.py`: Fase 1, só filtragem;
- `conferir_segunda_via.py`: Fase 2, aritmética decimal;
- `identidade_fonte.json`: Fase 0;
- `fonte_extraida.csv`;
- `RELATORIO_RECALCULO_C11.md`: relatório metodológico, quadro consolidado, divergências e
  limitações;
- `SHA256.txt`.

**Proposta para a Etapa 5.5** (detalhada no relatório final, a partir dos resultados):

- uma linha no Quadro 11 com o formato sugerido pelo orientador ("métricas recalculadas de forma
  independente: X/X"), por empresa, com indicadores e valores;
- ajuste das frases da Seção 3.5.1 e da Seção 4.7 que hoje registram a ausência de recálculo
  independente, com o alcance e o limite de independência do avaliador;
- remissão à planilha no repositório, ou um apêndice curto (Seção 10, D9).

---

## 8. Limitações metodológicas

1. **Independência do avaliador:** não há. O recálculo é independente do código e dos dados do
   sistema, mas feito por quem desenvolveu o sistema, com apoio de modelo de linguagem e
   conhecendo as definições e parte dos valores.
2. **Definições não normativas:** dívida bruta, dívida líquida e liquidez total não têm definição
   nas normas. O recálculo confere a definição declarada na narrativa. Outras composições
   aceitáveis (por exemplo, incluir aplicações de longo prazo) entram como sensibilidade, não como
   erro.
3. **Fonte:** o ZIP de 18/10 não é o arquivo usado na época. A identidade com os dados avaliados é
   garantida pela Fase 0, conta a conta, e não por hash do arquivo original.
4. **Escopo:** só os valores numéricos citados na terceira rodada. Ficam fora a interpretação
   ("robusta", seleção de destaques), a causalidade, a qualidade de redação e as rodadas
   anteriores.
5. **Conferência de sinal por verbo:** depende da leitura da frase. As regras estão fixadas, mas a
   aplicação é humana.
6. **Indicadores bancários:** a margem sobre receitas brutas de intermediação é conferida como
   definida na narrativa, sem julgamento de adequação como indicador bancário.
7. **Uma execução por empresa:** o recálculo confere três narrativas, não a taxa de acerto do
   sistema em outras empresas.

---

## 9. Estimativa de tempo

| Atividade | Tempo estimado |
|---|---|
| Fase 0 (identidade) e Fase 1 (extração) | 1 h |
| Fase 2: planilha (45 indicadores, 106 valores, fechamentos) e segunda via | 3 a 4 h |
| Recálculo no LibreOffice e concordância das duas vias | 0,5 h |
| Amostra conferida pelo autor (15 indicadores) | 0,5 a 1 h do autor |
| Fase 3: comparação e classificação | 1,5 h |
| Fases 4 e 5: divergências, relatório, proposta para a Etapa 5.5 | 1,5 a 2 h |
| **Total** | **8 a 10 h** (cerca de 1 a 1,5 dia) |

O orientador estimou meio dia. A diferença vem da segunda via, do bloco complementar, da Fase 0 e
do registro de independência. Só com o núcleo, sem segunda via, o tempo cai para cerca de 5 a 6 h,
com perda de auditabilidade.

Calendário compatível com 07/12: execução em 04/12, comparação e relatório até 05/12. Isso deixa
05 e 06/12 para A.3 e A.4, e a consolidação única na monografia (Etapa 5.5) para 06 e 07/12.

---

## 10. Decisões que dependem do autor

| # | Decisão | Opções | Recomendação |
|---|---|---|---|
| D1 | Escopo | (a) só os 45 indicadores de núcleo; (b) núcleo mais bloco complementar, cobrindo os 106 valores citados | (b): custo marginal de cerca de 1 h, e a linha do Quadro 11 passa a cobrir todos os valores |
| D2 | Fonte | (a) ZIP local de 18/10 com a Fase 0; (b) também baixar o ZIP vigente da CVM | (a); (b) só se o autor quiser confirmar a versão vigente |
| D3 | Definições primárias | lucro = 3.11 consolidado e PL = total consolidado (2.03 ou 2.07); ou atribuídos ao controlador | consolidado total, coerente com a base declarada nas narrativas |
| D4 | Arredondamento | (a) meio para cima, com truncamento como divergência de arredondamento contada à parte; (b) aceitar truncamento como confere | (a) |
| D5 | Margem da BBAS3 | conferir a aritmética da definição declarada e registrar observação conceitual; ou tratar como divergência conceitual | conferir e registrar observação |
| D6 | Local dos artefatos | `avaliacao/recalculo_independente_c11_2026-12/` sem commit; ou `redacao_tcc2/relatorios/` | pasta em `avaliacao/`, sem commit até autorização |
| D7 | Ferramenta | planilha com fórmulas, recalculada no LibreOffice, e segunda via em script | planilha e segunda via |
| D8 | Comparação com as métricas do sistema | só na Fase 4, para localizar causa de divergência; ou não fazer | só na Fase 4 |
| D9 | Incorporação na monografia | (a) linha no Quadro 11 e ajustes em 3.5.1 e 4.7, com planilha no repositório; (b) também um apêndice curto com a tabela | (a), para não acrescentar páginas; (b) se a banca precisar ver a tabela no texto |
| D10 | Conferência humana | amostra de 5 indicadores por empresa conferida pelo autor no CSV; ou nenhuma | amostra de 5 por empresa |

---

## Adendo de 03/12/2026, 22h35: ajustes metodológicos aprovados antes do recálculo

O texto acima não foi alterado. A versão anterior a este adendo está preservada em
`versoes_anteriores/relatorios_pre_adendo_etapa5_1_2026-12-03/` (SHA-256 `be8fed8b…`). Este adendo
foi registrado antes de qualquer recálculo; nenhuma métrica foi calculada a partir do CSV até aqui.

**Decisões aprovadas pelo autor:**

| # | Decisão |
|---|---|
| D1 | núcleo e bloco complementar |
| D2 | ZIP de 18/10, condicionado à Fase 0 |
| D3 | lucro e PL consolidados totais |
| D4 | meio para cima, com as condições de A.2 |
| D5 | aritmética da margem da BBAS3, com ressalva conceitual |
| D6 | pasta `avaliacao/recalculo_independente_c11_2026-12/`, sem commit |
| D7 | planilha e segunda via |
| D8 | métricas do FundIA só na Fase 4 |
| D9 | linha no Quadro 11, ajustes e remissão, sem apêndice novo |
| D10 | cinco indicadores por empresa conferidos pelo autor |

### A.1 Unidade de análise e cobertura

- **Unidade de conferência: a afirmação numérica em contexto.** Cada afirmação é definida por:
  - empresa, conceito, período e base;
  - valor como citado;
  - modo de sinal (S: comparação com sinal; M: módulo, com o sinal verificado pelo verbo ou pela
    palavra);
  - atributos de direção ligados ao valor ("ficou mais negativo", "passou de negativo para
    positivo").
- **Mapeamento das ocorrências:**
  - as 150 ocorrências (50 na WEGE3, 48 na BBAS3 e 52 na ZAMP3) foram mapeadas por
    `mapear_ocorrencias.py`, que lê só o texto das narrativas;
  - a revisão manual de cada ocorrência no contexto confirmou que nenhum literal se repete, numa
    mesma empresa, com outro conceito, período, base ou sinal;
  - **a contagem de 106 afirmações se mantém** (36, 32 e 38), e todas têm ao menos uma
    ocorrência;
  - as três ocorrências de "R$ 100", recurso didático, ficam fora do inventário.
- **Correção ao diagnóstico:** a afirmação "IR/CS ficou menos negativo" da WEGE3, listada no bloco
  complementar da Seção 4.2, não tem número e não entra no inventário numérico, que continua com
  106 itens.
- **Indicadores do bloco complementar**, agora nomeados: WC1 a WC6 (WEGE3) e BC1 e BC2 (BBAS3).
  São 53 indicadores no total, 45 de núcleo e 8 complementares.
- **Regras de conformidade:**
  - uma afirmação conforma só se o valor e todos os atributos de direção ligados a ele conformam;
  - um indicador é **integralmente conforme** só se todas as suas afirmações conformam;
  - uma ocorrência é coberta quando sua afirmação foi verificada.
- **Resultados reportados separadamente:**
  - indicadores integralmente conformes;
  - afirmações conformes;
  - ocorrências cobertas;
  - não verificáveis;
  - não aplicáveis.

**Arquivos pré-registrados** (em `avaliacao/recalculo_independente_c11_2026-12/`):

| Arquivo | Conteúdo | SHA-256 |
|---|---|---|
| `afirmacoes.csv` | 106 afirmações, com fórmula completa, unidade, casas, modo e atributos | `08a9d7a1…` |
| `ocorrencias.csv` | 153 ocorrências, 150 mapeadas | `64db0243…` |
| `fechamentos.csv` | 23 identidades e conferências de qualidade dos dados | `96a695f9…` |
| `mapear_ocorrencias.py` | script do mapeamento | `0d339b6d…` |

### A.2 Arredondamento

- **Critério principal (P):** arredondamento meio para cima sobre o módulo (empates para longe do
  zero), na unidade e na precisão exibidas.
- **Dois procedimentos alternativos, e só eles.** Ambos são calculados na Fase 2 para todas as
  afirmações, antes de qualquer comparação:
  - **A1, truncamento:** o valor em precisão integral, truncado em direção a zero na precisão
    exibida;
  - **A2, parcelas arredondadas:** só para afirmações cuja fórmula tem duas ou mais referências a
    contas. Cada referência é arredondada meio para cima antes da operação, e o resultado segue
    P. A precisão das referências depende do tipo de afirmação:
    - nas monetárias, a unidade da própria afirmação, com duas casas;
    - nas percentuais, nas "por R$ 100" e nas "vezes", bilhões com duas casas se o módulo for de
      pelo menos R$ 1 bilhão, e milhões com duas casas caso contrário (a convenção de exibição das
      narrativas).
- **Regra da divergência de arredondamento:** DIV_ARREDONDAMENTO só quando o valor citado difere de
  P e é igual a A1 ou a A2, com registro de qual deles. Diferença de uma unidade sem reprodução por
  A1 ou A2 é DIV_NUMERICA.
- **Duas taxas reportadas:** concordância estrita (só P) e concordância incluindo as diferenças de
  arredondamento justificadas.

### A.3 Fórmulas revisadas e completamente especificadas

Todas as fórmulas estão escritas por extenso, em termos de contas, em `afirmacoes.csv`. Nenhuma
fórmula diz "idem" nem se refere a outro indicador.

**Notação:**

- `DRE(c,P)` e `DFC(c,P)`: conta `c` da DRE consolidada e da DFC pelo método indireto consolidada.
  - `S26`: `ORDEM_EXERC` = ÚLTIMO, de 01/01 a 30/06/2026;
  - `S25`: PENÚLTIMO, de 01/01 a 30/06/2025;
  - as linhas trimestrais da DRE não entram no recálculo.
- `BPA(c,D)` e `BPP(c,D)`: saldos consolidados.
  - `J26`: ÚLTIMO, em 30/06/2026;
  - `D25`: PENÚLTIMO, em 31/12/2025.
- Valores dos CSVs em R$ mil, multiplicados por 1.000.

**Funções:**

- `PCT(a,b)` = 100 × (a − b) / |b|;
- `PCTM(a,b)` = 100 × (|a| − |b|) / |b|, para linhas negativas descritas pela magnitude;
- `VEZES(a,b)` = |a| / |b|;
- lucro ou perda por R$ 100 = 100 × 3.11 / 3.01, com os percentuais expressos em pontos
  percentuais (o fator 100 está explícito).

**Contribuições na decomposição:** valor(S26) − valor(S25), com o sinal do CSV. No modo S, a
comparação é feita com sinal; no modo M, em módulo, e o sinal é conferido pelo atributo (por
exemplo, "reduziu o resultado: valor<0").

**Componentes explícitos:**

| Empresa | Dívida bruta | Liquidez total | Arrendamentos |
|---|---|---|---|
| WEGE3 | `BPP(2.01.04)` + `BPP(2.02.01)` | `BPA(1.01.01)` + `BPA(1.01.02)`, nunca 1.01.01.02 | `BPP(2.01.05.02.07)` + `BPP(2.02.02.02.05)` |
| ZAMP3 | `BPP(2.01.04)` + `BPP(2.02.01)`, contas agregadas | `BPA(1.01.01)` + `BPA(1.01.02)` | `BPP(2.01.05.02.08)` + `BPP(2.02.02.02.06)` |

Dívida líquida = dívida bruta − liquidez. As visões "com arrendamentos" somam os arrendamentos à
dívida bruta. W13 e Z15 não citam outros indicadores; repetem as contas por extenso.

**Mudanças em relação às tabelas da Seção 4:**

- W14 passa ao modo M, com o atributo "negativa";
- Z03 passa ao modo M, com o atributo "perda";
- os indicadores complementares ganham identificadores;
- nenhuma conta foi trocada.

### A.4 Integridade das contas

- **Chave contábil completa:** (arquivo, CD_CVM, VERSAO, GRUPO_DFP, ORDEM_EXERC, DT_INI_EXERC,
  DT_FIM_EXERC, CD_CONTA). Se houver mais de uma linha por chave, o cálculo afetado é interrompido.
- **Conferências de identificação:** empresa, `VERSAO` = 1, `DT_REFER` = 30/06/2026, `MOEDA` =
  REAL e `ESCALA_MOEDA` = MIL, com códigos de conta guardados como texto.
- **Ausente e zero são diferentes:** cada referência conta as linhas da chave.
  - 0 linhas = AUSENTE, e a afirmação vira NAO_VERIFICAVEL;
  - 1 linha = OK, inclusive com saldo zero;
  - mais de 1 = DUPLICADA, e o cálculo para.
- **Desvio em relação à Seção 7:** no lugar de `SOMASES`, a planilha usa `ÍNDICE`/`CORRESP` guardado
  por `CONT.SE`. `SOMASES` somaria duplicidades e transformaria ausência em zero, contra o item 2.4
  da autorização.
- **Fase 0:** registra também as contas presentes no CSV e ausentes do documento congelado, e o
  contrário, separando diferença de extração de diferença efetiva de valor.

### A.5 Classificação das divergências

A coincidência com outra conta, período ou base é **classificação operacional**, não causa
confirmada.

- A ordem de busca da Seção 5.4 se mantém, e todas as coincidências encontradas são registradas,
  não só a primeira.
- A planilha separa `classe_operacional` (Fase 3) de `causa_investigada` (Fase 4).
- A investigação da Fase 4 usa os registros do FundIA e nunca sobrescreve a classe inicial.
  Divergências de interpretação entre as duas ficam registradas lado a lado.

### A.6 Denominadores

Para afirmações, indicadores e ocorrências, o relatório traz três números:

- o total previsto: 106 afirmações, 53 indicadores e 150 ocorrências;
- o total efetivamente verificável;
- os resultados.

As taxas sobre o total previsto contam os não verificáveis como não confirmados. As identidades
de `fechamentos.csv` ficam em quadro próprio, fora dos denominadores dos valores citados.

### A.7 Amostra do autor (D10)

O sorteio é feito depois da Fase 2, mas com regra fixada agora:

- espaço amostral: todos os indicadores de cada empresa (21 na WEGE3, 17 na BBAS3 e 15 na ZAMP3),
  em ordem alfabética dos identificadores;
- sorteio de cinco por empresa com `random.Random(20261204).sample`, nas empresas em ordem WEGE3,
  BBAS3, ZAMP3, com o mesmo gerador.

### A.8 Separação e alcance da segunda via

- A aba de recálculo não contém os valores citados. O literal citado está em `afirmacoes.csv` só
  porque define a unidade e a precisão do objeto pré-registrado. A comparação começa na Fase 3,
  depois do congelamento.
- As duas vias implementam o mesmo texto de fórmula por caminhos diferentes:
  - a planilha usa fórmulas de célula geradas a partir do texto e calculadas pelo LibreOffice, em
    ponto flutuante;
  - a segunda via, em Python, usa aritmética decimal exata direto sobre o CSV extraído, sem ler a
    planilha.
- A concordância entre as duas detecta erros de implementação e de tradução das fórmulas, não erros
  de especificação. Esses ficam para a amostra do autor e para a Fase 3.
