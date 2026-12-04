# Recálculo independente das métricas da terceira rodada (C.1.1, Etapa 5.1)

**Data:** 03/12/2026, 23h50; revisado em 03/12/2026, 23h55, com os ajustes de aprovação do autor
(Seção 8). A versão anterior está preservada em `RELATORIO_RECALCULO_C11_versao1_2026-12-03.md`.
**Protocolo:** `PROTOCOLO_DIAGNOSTICO_ETAPA5_1.md` nesta pasta, cópia de
`redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_1.md`, aprovado pelo autor, com o adendo de 03/12/2026,
22h35, registrado antes de qualquer recálculo.
**Registros intermediários:** `REGISTRO_FASES_0_2.md` (Fases 0 a 2, com correção datada).
**Restrições observadas:**

- não houve chamada a modelo, alteração da monografia, do código do FundIA, dos artefatos
  históricos, dos Apêndices B e C ou do Overleaf, nem commit ou push;
- esta pasta continua fora do Git;
- nenhuma métrica ou função do FundIA entrou como dado ou como implementação do recálculo.

---

## 1. Resultado

**105 dos 106 valores numéricos distintos citados nas três narrativas da terceira rodada conferem
com o recálculo independente no critério estrito.** Contando a diferença de arredondamento
justificada pelo procedimento pré-registrado, conferem os 106.

O único valor fora do critério estrito é a contribuição de R$ 4,22 milhões da ZAMP3. O valor
exato é R$ 4,225 milhões, um empate na terceira casa: o critério principal dá 4,23, e o
truncamento, 4,22. Não houve divergência numérica, conceitual, de período, de base ou de sinal.

| Medida | WEGE3 | BBAS3 | ZAMP3 | Total |
|---|---|---|---|---|
| Afirmações previstas / verificáveis | 36 / 36 | 32 / 32 | 38 / 38 | 106 / 106 |
| Não verificáveis / não aplicáveis | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| **Conformes, critério estrito (P)** | **36 / 36** | **32 / 32** | **37 / 38** | **105 / 106 (99,1%)** |
| Conformes com arredondamento justificado | 36 / 36 | 32 / 32 | 38 / 38 | 106 / 106 |
| Divergências de arredondamento (DIV_ARREDONDAMENTO) | 0 | 0 | 1 | 1 |
| Divergências numéricas, conceituais, de período, de base e de sinal | 0 | 0 | 0 | 0 |
| Indicadores integralmente conformes, estrito | 21 / 21 | 17 / 17 | 14 / 15 | 52 / 53 |
| Indicadores integralmente conformes, com arredondamento | 21 / 21 | 17 / 17 | 15 / 15 | 53 / 53 |
| Ocorrências cobertas | 50 / 50 | 48 / 48 | 52 / 52 | 150 / 150 |
| Ocorrências conformes, estrito | 50 | 48 | 51 | 149 / 150 |

Como não houve caso não verificável, as taxas sobre o total previsto e sobre o total verificável
coincidem.

**Identidades de fechamento** (fora dos denominadores): 20 de 23 fecham.

- Fecham todas as identidades aritméticas da DRE, da DFC e do balanço nas três empresas, além da
  ausência de dupla contagem de arrendamentos.
- As três que não fecham são de qualidade dos dados, já previstas no diagnóstico: a conta
  agregada tem saldo e as subcontas estão zeradas no próprio CSV da CVM.
  - WEGE3: 1.01.02 "Aplicações Financeiras";
  - ZAMP3: 2.01.04 e 2.02.01 "Empréstimos e Financiamentos".

## 2. O que foi feito, fase a fase

| Fase | Procedimento | Resultado |
|---|---|---|
| Ajustes | adendo ao diagnóstico, antes do recálculo: unidade = afirmação em contexto; 150 ocorrências mapeadas a 106 afirmações; fórmulas por extenso; dois procedimentos de arredondamento alternativos fixados (A1 truncamento, A2 parcelas arredondadas); integridade; denominadores; semente do sorteio | contagem de 106 confirmada; especificação com SHA-256 registrado no adendo |
| 0. Identidade da fonte | CSV do ZIP oficial da CVM de 18/10/2026 × documentos congelados da rodada, conta a conta | 807 de 807 contas iguais nos dois períodos; nenhuma conta só de um lado |
| 1. Extração | filtragem sem aritmética de 8 arquivos da CVM | 3.198 linhas; nenhuma duplicidade; versão 1; R$ mil |
| 2. Recálculo | planilha com fórmulas de célula, recalculada no LibreOffice, e segunda via em aritmética decimal exata, sem código compartilhado | 106 de 106 afirmações e 23 de 23 fechamentos iguais nas duas vias; 129 contas localizadas, cada uma em linha única |
| Conferência D10 | 15 indicadores e 31 afirmações sorteados, conferidos pelo autor com apoio de IA | 31 de 31 concordam; as 3.198 linhas extraídas reconferidas contra o ZIP original, sem diferença |
| 3. Comparação | cada afirmação citada × P, A1 e A2, com os atributos de direção e a busca da Seção 5.4 | ver Seção 1 |
| 4. Diagnóstico | registros do FundIA consultados só para a divergência | causa provável confirmada (Seção 3) |
| 5. Consolidação | planilha completa, este relatório, hashes | ver Seção 6 |

**Teste funcional do instrumento.** Antes do diagnóstico, a comparação foi testada numa cópia com
sete afirmações alteradas de propósito e um controle sem alteração (`testar_instrumento_fase3.py`).
Os sete casos alterados e o controle receberam a classe prevista pelo protocolo:

| Alteração plantada | Classe obtida |
|---|---|
| lucro do período anterior citado como atual | DIV_PERIODO |
| resultado financeiro da DRE individual (o erro da rodada inicial) | DIV_BASE |
| liquidez com a conta 1.01.01.02 somada (o erro da rodada inicial) | DIV_CONCEITUAL |
| sinal invertido | DIV_SINAL_DIRECAO |
| verbo de direção contrário | DIV_SINAL_DIRECAO |
| uma unidade abaixo, reproduzida por truncamento | DIV_ARREDONDAMENTO |
| valor sem coincidência | DIV_NUMERICA |
| controle sem alteração | CONFERE |

É um teste funcional: mostra que, nesses casos construídos, o instrumento atribui cada classe do
protocolo como previsto. Não estima sensibilidade nem capacidade geral de detecção.

**Correção documental.** O registro das Fases 0 a 2 dizia que a amostra tinha 34 afirmações; o
número correto é 31 (10, 10 e 11). A correção é datada e a versão anterior está preservada. Não
houve efeito no sorteio, na planilha ou nos hashes.

## 3. Registro de divergências

| ID | Empresa | Afirmação | Citado | Valor exato | P | A1 | A2 | Classe operacional | Procedimento | Ocorrências |
|---|---|---|---|---|---|---|---|---|---|---|
| Z04d | ZAMP3 | contribuição do resultado antes do resultado financeiro e dos tributos (DRE 3.05, 1S26 − 1S25) | +R$ 4,22 milhões | R$ 4.225.000 | 4,23 | 4,22 | 4,23 | DIV_ARREDONDAMENTO | A1, truncamento | 1 |

- **Atributo de direção:** "contribuiu positivamente", com valor > 0: confere.
- **Busca da Seção 5.4:** não se aplica. A diferença é reproduzida por A1, e o procedimento só
  manda buscar quando nem P nem os alternativos reproduzem o valor.

**Causa investigada (Fase 4), sem alterar a classe:**

- o resultado da execução da ZAMP3 registra a contribuição já formatada como "+R$ 4,22 milhões";
- a função de formatação da versão usada na rodada (`modulos/metricas.py`, commit `c5f4464`)
  aplica `f"{milhoes:.2f}"` a `4225/1000.0`;
- em ponto flutuante binário, esse número vale 4,22499999999999964473, e a formatação produz
  "4.22".

O valor coincide com o truncamento, mas o mecanismo não é uma regra de truncamento. É a
representação binária de um empate exato. A classe operacional (A1) descreve o efeito numérico; a
causa fica registrada separadamente, como determina o adendo (A.5).

**Registro informativo, sem divergência.** Entre as 106 afirmações há três empates exatos na
precisão exibida. Os outros dois são da ZAMP3:

| ID | Valor exato | Representação binária | Narrativa |
|---|---|---|---|
| Z05b | −274,105 milhões | 274,10500000000001818989 | −274,11, igual a P |
| Z11 | 368,545 milhões | 368,54500000000001591616 | 368,55, igual a P |

O desempate na formatação do sistema depende, portanto, da representação binária de cada número,
e não de uma regra fixa. Isso só afeta valores na terceira casa e não altera nenhum resultado da
monografia. É, porém, um exemplo pequeno da tese do trabalho: uma regra determinística repete o
mesmo comportamento sempre, e só uma conferência externa a ela o encontra.

## 4. Independência e conferência humana

- **Independência computacional:** os scripts novos leem só o ZIP da CVM; nenhum importa código do
  FundIA. As fórmulas foram escritas a partir das contas e das definições declaradas nas
  narrativas. Recálculo e comparação ficaram em fases separadas, com congelamento por SHA-256
  entre elas, e a segunda via não compartilha código com a planilha.
- **Independência do avaliador: não há.**
  - O protocolo e a execução foram conduzidos pelo autor com apoio de Claude, da Anthropic, em
    sessão do Claude Code. Esse mesmo modelo participou do desenvolvimento do FundIA e, ao
    preparar o diagnóstico, viu as definições do sistema e parte dos valores calculados por ele.
  - A amostra D10 foi uma **conferência humana assistida por IA**: o autor localizou os dados e
    organizou as fórmulas com apoio do ChatGPT, que também comparou os resultados com a planilha
    congelada; antes disso, o autor havia recebido de Claude os valores das contas e os
    resultados da planilha para esses indicadores.
  - Não foi avaliação cega, verificação externa nem extração integralmente manual.
- **O que o recálculo responde:** os números das narrativas correspondem às contas oficiais da CVM
  pelas definições declaradas ao leitor, sem passar pelo código do sistema.
- **O que ele não responde:**
  - se as definições são as mais adequadas (dívida líquida e liquidez total não são definidas pelas
    normas);
  - se a interpretação está correta;
  - qual é o desempenho em outras empresas;
  - o que um terceiro concluiria. A segunda leitura por terceiro (C.1.2) continua pendente.

## 5. Limitações

1. **Avaliador:** é o mesmo autor, com apoio de ferramentas de IA (Seção 4).
2. **Definições não normativas:** dívida bruta, dívida líquida e liquidez total foram conferidas
   pela definição que a própria narrativa declara. Outras composições aceitáveis não foram
   testadas como alternativa.
3. **Fonte:** o ZIP usado é uma cópia de 18/10/2026, e não o arquivo original da época. A
   identidade com os documentos avaliados foi verificada conta a conta (807 de 807).
4. **Escopo:** só os valores numéricos citados na terceira rodada. Ficam fora a interpretação,
   a causalidade, a redação ("robusta", seleção de destaques), afirmações de direção sem número e
   as rodadas anteriores.
5. **Uma execução do modelo por empresa:** o resultado vale para três narrativas e não estima a
   taxa de acerto em outras.
6. **Qualidade dos dados da CVM:** contas agregadas com subcontas zeradas. O recálculo usou o
   agregado, como pré-registrado.
7. **Margem da BBAS3:** a aritmética de "lucro por R$ 100 de receita" sobre receitas brutas de
   intermediação confere. A ressalva conceitual permanece: não é indicador bancário usual.

## 6. Entregáveis e hashes

| Arquivo | Conteúdo |
|---|---|
| `recalculo_independente_c11.xlsx` | planilha congelada das Fases 0 a 2 (inalterada) |
| `recalculo_independente_c11_completa.xlsx` | planilha completa |
| `comparacao.csv`, `divergencias.csv`, `resumo_fase3.json` | Fase 3 |
| `causas_fase4.csv` | Fase 4 |
| `teste_instrumento_fase3.json` | teste do instrumento |
| `RELATORIO_RECALCULO_C11.md` | este relatório |
| `SHA256_FASES_0_2.txt`, `SHA256_FASE_3.txt`, `SHA256_FASES_4_5.txt` | hashes |

A planilha completa tem as abas congeladas mais `Comparacao`, `Ocorrencias`, `Divergencias` e
`Quadro_resumo`. As conferências com P, A1 e A2 são fórmulas sobre `Recalculo`. A Fase 3 foi
congelada (`SHA256_FASE_3.txt`) antes da consulta aos registros do FundIA na Fase 4.

## 7. Proposta de incorporação na monografia (Etapa 5.5)

Proposta para aprovação; nada foi alterado.

**Quadro 11 (Quadro [n2]), nova linha no bloco "Após correção causal":**

| Rodada | Medida | WEGE3 | BBAS3 | ZAMP3 |
|---|---|---|---|---|
| | Valores citados recalculados de forma independente a partir dos dados da CVM | 36/36 | 32/32 | 37/38 (38/38)¹ |

Nota proposta:

> ¹ Recálculo posterior à validação, numa planilha alimentada só pelos dados abertos da CVM, sem
> o código do sistema; conta valores distintos, e não ocorrências. O valor entre parênteses
> inclui uma diferença de arredondamento: o valor exato da contribuição de R$ 4,22 milhões é
> R$ 4,225 milhões.

**Seção 3.5.1.** Substituir o trecho "o recálculo a partir das contas está documentado para os
achados, mas não para todas as métricas derivadas, e um erro de regra não percebido passaria pela
leitura" por:

> "um erro de regra não percebido passaria pela leitura. Por isso, depois da validação, os 106
> valores distintos citados nas narrativas da terceira rodada foram recalculados numa planilha a
> partir dos dados abertos da CVM, sem o código do sistema e com critérios fixados antes da
> comparação (Seção 4.2.1). O recálculo é independente do código do sistema, mas não do
> avaliador (Seção 4.7)."

**Seção 4.2.1, depois do Quadro 11:**

> "No recálculo independente, 105 dos 106 valores (99,1%) coincidiram com a fonte no
> arredondamento exibido, pelo critério estrito, e os 106 coincidiram considerando a diferença
> de arredondamento justificada pelo procedimento pré-registrado. A exceção ao critério estrito, a
> contribuição de R$ 4,22 milhões da ZAMP3, tem valor exato de R$ 4,225 milhões e foi formatada
> para baixo pela representação binária desse número na formatação do sistema."

**Seção 4.7, validade de construção.** Substituir "A validação manual não teve protocolo prévio,
segundo avaliador nem recálculo independente das métricas derivadas" por:

> "A validação manual não teve protocolo prévio nem segundo avaliador; o recálculo independente
> dos valores da terceira rodada, feito depois, tem protocolo próprio, mas foi conduzido pelo
> autor com apoio de ferramentas de inteligência artificial, sem verificação externa."

**Remissão aos artefatos:** a pasta `avaliacao/recalculo_independente_c11_2026-12/` do
repositório público, publicada com autorização do autor (Seção 8).

**Fora da monografia:**

- na `PREPARACAO_DEFESA_V5.md`, acrescentar à pergunta 2 e à pergunta "Quem conferiu além de
  você?" o resultado do recálculo e o caráter assistido por IA da conferência;
- registrar, **exclusivamente como melhoria futura** do FundIA, a troca da formatação por
  arredondamento decimal explícito (meio para cima), para que empates não dependam da
  representação binária. Nenhuma alteração de código foi feita nesta etapa.

## 8. Ajustes de aprovação (03/12/2026, 23h55)

O autor aprovou os resultados da Etapa 5.1 com quatro ajustes, aplicados nesta versão:

1. **Teste do instrumento.** Passa a ser descrito como teste funcional, com sete alterações
   deliberadas e um controle sem alteração. Não é apresentado como estimativa de sensibilidade
   nem de capacidade geral de detecção.
2. **Proposta para a Seção 4.2.1.** Explicita os dois resultados: 105/106 (99,1%) pelo critério
   estrito e 106/106 com a diferença de arredondamento justificada.
3. **Independência.** Ficam preservadas a distinção entre independência computacional e
   independência do avaliador (Seção 4) e as limitações da conferência humana assistida por IA. A
   proposta para a Seção 3.5.1 passa a dizer isso explicitamente.
4. **Formatação decimal do FundIA.** Registrada exclusivamente como melhoria futura.

Os resultados, as classes, os denominadores e os artefatos congelados das Fases 0 a 4 não mudaram.
O autor autorizou a publicação desta pasta no repositório público do FundIA. A cópia do protocolo
(`PROTOCOLO_DIAGNOSTICO_ETAPA5_1.md`) foi acrescentada para que a publicação seja autocontida.
