# Relatório: custo estimado de redação no experimento Flash × Pro (A.4)

**Data:** 04/12/2026.
**Item do parecer:** A.4 do parecer do orientador de 30/11/2026 ("Custo por análise").
**Protocolo:** `PROTOCOLO_DIAGNOSTICO_ETAPA5_2.md`, nesta pasta, com o adendo de 04/12/2026,
12h25, registrado antes do cálculo. É cópia do arquivo de trabalho
`redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_2.md`, da pasta privada de redação.
**Situação:** aprovado pelo autor em 04/12/2026, com os ajustes finais da Seção 7. A monografia
não foi alterada; a incorporação fica para a Etapa 5.5.

---

## 1. Resultado

Pelas tarifas públicas do nível pago vigentes na data da coleta, sem desconto por cache, o **custo
estimado de redação** por narrativa foi, em média, de **US$ 0,0145 (R$ 0,075) no Gemini 2.5 Flash**
e de **US$ 0,0496 (R$ 0,258) no Gemini 2.5 Pro**, razão de **3,43**. Nos dois modelos, cerca de
71% do valor corresponde aos tokens de raciocínio. As 28 gerações registradas somam um custo
estimado de US$ 0,8952 (R$ 4,66).

Essas medidas são descritivas. Não alteram os critérios nem o veredito pré-registrados do
experimento (fidelidade atendida, cobertura não atendida, equivalência não demonstrada).

## 2. Metodologia

### 2.1 Dados

- **Tokens:** `tokens_prompt` (entrada), `tokens_saida` (saída visível) e `tokens_raciocinio`
  (raciocínio interno) dos registros da coleta, lidos de `usage_metadata` da API no estado do código
  da coleta (commit `75dbfc4`). Nas 28 linhas, o total informado pela API é exatamente a soma dos
  três campos; o raciocínio não está contido na saída visível.
- **Unidade e denominador:** a narrativa; 10 narrativas versionadas por braço, as mesmas da
  fidelidade, da cobertura e da latência do Quadro 13 da monografia. As 8 gerações descartadas no
  incidente de coleta são calculadas e apresentadas à parte.

### 2.2 Tarifas

Fonte principal: cópia da página oficial de preços da Gemini API capturada pelo Internet Archive em
30/08/2026, às 23h13 UTC, durante a coleta ("Last updated 2026-08-28"). As cópias de 02/08/2026 e
de 02/11/2026 trazem as mesmas tarifas. Endereços, datas e hashes em `fontes/FONTES.md`. As
cópias integrais não são redistribuídas neste repositório; os trechos usados estão em
`fontes/trechos_fontes_google.txt` (Seção 6).

| Modelo | Entrada (US$ por milhão de tokens) | Saída, raciocínio incluído (US$ por milhão de tokens) | Cache de contexto (US$ por milhão), só para a análise de cache |
|---|---:|---:|---:|
| Gemini 2.5 Flash | 0,30 | 2,50 | 0,03 |
| Gemini 2.5 Pro, prompts até 200 mil tokens | 1,25 | 10,00 | 0,125 |

Enquadramento: modalidade Standard (chamada síncrona, sem lote, sem nível de serviço declarado, sem
cache explícito); entrada só de texto; maior prompt de 4.467 tokens, na faixa inferior do Pro; o
raciocínio é cobrado como saída ("Output price (including thinking tokens)"). O script confere,
antes de calcular, que cada tarifa aparece no bloco Standard do modelo nas três cópias.

### 2.3 Câmbio

PTAX de venda do Banco Central de 28/08/2026, R$ 5,2005 por dólar, último boletim antes da coleta
(30/08/2026 foi domingo). Sem IOF, spread ou impostos. Sensibilidade com 31/08/2026 (5,1816) e
03/12/2026 (5,6065).

### 2.4 Fórmulas

Para a narrativa *i* do modelo *m*, com entrada *E*, saída visível *S* e raciocínio *R*:

- custo estimado de redação, US$: *C* = (*E* × *p*<sup>entrada</sup> + (*S* + *R*) ×
  *p*<sup>saída</sup>) / 1.000.000;
- em R$: *C* × PTAX de venda, por narrativa, antes das estatísticas;
- redução máxima teórica por cache: *E* × (*p*<sup>entrada</sup> − *p*<sup>cache</sup>) /
  1.000.000, isto é, toda a entrada servida do cache;
- participação de um componente: soma do custo do componente / soma do custo total, por braço;
- razão Pro/Flash: estatística do Pro dividida pela mesma estatística do Flash.

Arredondamento só na apresentação: US$ com 4 casas e R$ com 3 casas, meio para cima.

### 2.5 Duas vias e conferência

- **Primeira via:** `calcular_custos.py`, aritmética `Decimal` com 60 dígitos; tarifas e câmbio
  lidos como texto, sem ponto flutuante.
- **Segunda via:** `custo_flash_pro.xlsx`, com as entradas copiadas dos registros e todos os custos
  e estatísticas em fórmulas, recalculada no LibreOffice. Não lê as saídas da primeira via.
- **Conferência:** `conferir_vias.py` comparou 364 valores por geração (13 por linha, nas 28
  gerações) e 90 valores consolidados. Resultado: `CONCORDANCIA_TOTAL`, maior diferença absoluta de
  2,2 × 10⁻¹⁵, abaixo da tolerância de 10⁻¹². Num teste funcional numa cópia da pasta, a alteração
  deliberada de um custo individual e de uma média foi acusada nas duas posições.
- **Resultados originais:** o script confere que as somas de conformes e de números verificáveis
  (323/325 e 218/218) e as medianas de cobertura (32,5 e 20) do CSV são as do resumo reprodutível
  do experimento. Nada foi recalculado nessas medidas.

## 3. Resultados

### 3.1 Narrativas versionadas (10 por braço)

| Medida | Flash | Pro |
|---|---:|---:|
| Tokens de entrada, média | 4.280,6 | 4.280,6 |
| Tokens de saída visível, média | 1.135,2 | 917,5 |
| Tokens de raciocínio, média | 4.135,9 | 3.506,7 |
| Custo estimado de redação, média (US$) | 0,0145 | 0,0496 |
| Custo estimado de redação, média (R$) | 0,075 | 0,258 |
| Mediana (US$; R$) | 0,0142; 0,074 | 0,0494; 0,257 |
| Mínimo (US$; R$) | 0,0094; 0,049 | 0,0464; 0,241 |
| Máximo (US$; R$) | 0,0214; 0,111 | 0,0532; 0,277 |
| Soma das 10 narrativas (US$; R$) | 0,1446; 0,752 | 0,4959; 2,579 |
| Razão Pro/Flash, média; mediana | não se aplica | 3,43; 3,48 |
| Participação no custo: raciocínio | 71,5% | 70,7% |
| Participação no custo: saída visível | 19,6% | 18,5% |
| Participação no custo: entrada | 8,9% | 10,8% |
| Latência mediana (s), já publicada | 25,9 | 31,9 |
| Fidelidade agregada, já publicada | 323/325 (99,38%) | 218/218 (100%) |
| Cobertura: mediana de números verificáveis, já publicada | 32,5 | 20 |

Leituras descritivas:

- As tarifas do Pro são cerca de quatro vezes as do Flash (4,17 na entrada e 4,00 na saída). A
  razão de custo fica abaixo disso, em 3,43, porque o Pro usou, em média, menos tokens de saída
  visível e de raciocínio (4.424,2 contra 5.271,1).
- O custo do Flash varia mais entre narrativas (de US$ 0,0094 a 0,0214) do que o do Pro (de 0,0464
  a 0,0532), acompanhando a variação do raciocínio do Flash (de 2.137 a 6.605 tokens).
- A entrada é idêntica nos dois braços em cada empresa; a diferença de custo vem das tarifas e dos
  tokens gerados.

### 3.2 Custo por narrativa

| Grupo | Empresa | Modelo | Exec. | Entrada | Saída visível | Raciocínio | US$ | R$ (PTAX 28/08) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| versionada | WEGE3 | Flash | 1 | 4.467 | 1.116 | 4.395 | 0,0151 | 0,079 |
| versionada | WEGE3 | Pro | 1 | 4.467 | 871 | 3.525 | 0,0495 | 0,258 |
| versionada | WEGE3 | Flash | 2 | 4.467 | 1.068 | 4.341 | 0,0149 | 0,077 |
| versionada | WEGE3 | Pro | 2 | 4.467 | 924 | 3.155 | 0,0464 | 0,241 |
| versionada | VALE3 | Flash | 1 | 4.278 | 1.099 | 2.137 | 0,0094 | 0,049 |
| versionada | VALE3 | Pro | 1 | 4.278 | 950 | 3.679 | 0,0516 | 0,269 |
| versionada | VALE3 | Flash | 2 | 4.278 | 1.088 | 2.158 | 0,0094 | 0,049 |
| versionada | VALE3 | Pro | 2 | 4.278 | 872 | 3.762 | 0,0517 | 0,269 |
| versionada | ITSA4 | Flash | 1 | 4.397 | 1.425 | 6.371 | 0,0208 | 0,108 |
| versionada | ITSA4 | Pro | 1 | 4.397 | 952 | 3.598 | 0,0510 | 0,265 |
| versionada | ITSA4 | Flash | 2 | 4.397 | 1.437 | 6.605 | 0,0214 | 0,111 |
| versionada | ITSA4 | Pro | 2 | 4.397 | 865 | 3.517 | 0,0493 | 0,256 |
| versionada | BBAS3 | Flash | 1 | 4.278 | 1.037 | 2.866 | 0,0110 | 0,057 |
| versionada | BBAS3 | Pro | 1 | 4.278 | 891 | 3.332 | 0,0476 | 0,247 |
| versionada | BBAS3 | Flash | 2 | 4.278 | 888 | 4.012 | 0,0135 | 0,070 |
| versionada | BBAS3 | Pro | 2 | 4.278 | 834 | 3.272 | 0,0464 | 0,241 |
| versionada | ZAMP3 | Flash | 1 | 3.983 | 1.146 | 4.830 | 0,0161 | 0,084 |
| versionada | ZAMP3 | Pro | 1 | 3.983 | 1.027 | 3.796 | 0,0532 | 0,277 |
| versionada | ZAMP3 | Flash | 2 | 3.983 | 1.048 | 3.644 | 0,0129 | 0,067 |
| versionada | ZAMP3 | Pro | 2 | 3.983 | 989 | 3.431 | 0,0492 | 0,256 |
| descartada | ITSA4 | Flash | 2 | 4.397 | 1.307 | 4.204 | 0,0151 | 0,079 |
| descartada | ITSA4 | Pro | 2 | 4.397 | 919 | 3.792 | 0,0526 | 0,274 |
| descartada | BBAS3 | Flash | 1 | 4.278 | 943 | 3.274 | 0,0118 | 0,062 |
| descartada | BBAS3 | Pro | 1 | 4.278 | 878 | 3.713 | 0,0513 | 0,267 |
| descartada | BBAS3 | Flash | 2 | 4.278 | 1.207 | 3.661 | 0,0135 | 0,070 |
| descartada | BBAS3 | Pro | 2 | 4.278 | 924 | 3.592 | 0,0505 | 0,263 |
| descartada | ZAMP3 | Flash | 1 | 3.983 | 937 | 2.976 | 0,0110 | 0,057 |
| descartada | ZAMP3 | Pro | 1 | 3.983 | 909 | 3.489 | 0,0490 | 0,255 |

Valores com todas as casas em `custos_individuais.csv`.

### 3.3 Gerações descartadas e gerações registradas

| Conjunto | Flash | Pro | Total |
|---|---|---|---|
| Descartadas no incidente: n | 4 | 4 | 8 |
| Descartadas: soma (US$; R$) | 0,0514; 0,267 | 0,2033; 1,057 | 0,2547; 1,324 |
| Descartadas: média (US$) | 0,0128 | 0,0508 | não se aplica |
| **Custo estimado das gerações registradas**: n | 14 | 14 | 28 |
| Custo estimado das gerações registradas (US$; R$) | 0,1960; 1,019 | 0,6993; 3,636 | 0,8952; 4,656 |

O custo estimado das gerações registradas não é o custo total do experimento: tentativas com erro
do laço de retentativa e eventuais testes anteriores ao piloto não deixaram registro e não foram
contabilizados.

### 3.4 Cache implícito: redução máxima teórica

A documentação arquivada de 01/09/2026 diz que o cache implícito vinha ativo por padrão nos modelos
2.5, com mínimo de 2.048 tokens; os prompts do experimento (3.983 a 4.467) passam desse mínimo, e
os acertos não foram registrados. A estimativa principal não aplica desconto. No limite teórico em
que toda a entrada viesse do cache:

| Medida (10 narrativas versionadas) | Flash | Pro |
|---|---:|---:|
| Redução máxima por narrativa, média (US$) | 0,0012 | 0,0048 |
| Redução máxima, mínima e máxima (US$) | 0,0011 a 0,0012 | 0,0045 a 0,0050 |
| Redução máxima relativa ao custo estimado | 8,0% | 9,7% |
| Custo com cache máximo, média (US$) | 0,0133 | 0,0448 |
| Razão Pro/Flash com cache máximo | não se aplica | 3,37 |

O efeito possível é pequeno, porque a saída e o raciocínio, que não têm desconto por cache,
respondem por cerca de 90% do valor.

### 3.5 Sensibilidade ao câmbio (médias das 10 narrativas versionadas)

| PTAX de venda | Flash, média (R$) | Pro, média (R$) | Gerações registradas (R$) |
|---|---:|---:|---:|
| 28/08/2026, 5,2005 (principal) | 0,075 | 0,258 | 4,66 |
| 31/08/2026, 5,1816 | 0,075 | 0,257 | 4,64 |
| 03/12/2026, 5,6065 | 0,081 | 0,278 | 5,02 |

A diferença entre o boletim anterior e o posterior à coleta é pequena: cerca de 0,36% nas
cotações e, portanto, nos valores em reais. A cotação de dezembro eleva os valores em reais em
cerca de 7,8%.

## 4. Limitações

1. **Estimativa, não despesa:** o nível de cobrança da chave em 30/08/2026 não foi registrado. No
   nível gratuito, os dois modelos não eram cobrados. O valor é o custo estimado pelas tarifas do
   nível pago.
2. **Cache:** sem desconto por cache; a redução máxima teórica está na Seção 3.4.
3. **Modelo devolvido:** a telemetria guardou o identificador pedido. A atribuição aos modelos 2.5
   se apoia na data da coleta, três meses antes da descontinuação de 01/12/2026.
4. **Fonte de preço:** página oficial, em cópia do Internet Archive. A captura na data da coleta e a
   concordância das cópias de agosto e novembro reduzem o risco, sem eliminá-lo.
5. **Câmbio:** PTAX, sem IOF, spread ou impostos.
6. **Escopo:** só a chamada de redação. Ficam fora a leitura dos dados da CVM, o cálculo das
   métricas, os embeddings locais, a auditoria, as perguntas diretas, a infraestrutura e o
   desenvolvimento. Não é o custo operacional do FundIA.
7. **Validade:** o mesmo n do experimento (5 empresas, 10 narrativas por braço, ITR de 31/03/2026)
   e o sistema anterior às correções do TCC 2. O custo depende do tamanho do prompt e do
   raciocínio, que mudam com o documento e a versão. Não há projeção para escala.
8. **Modelos descontinuados:** operar hoje usaria os modelos substitutos, com outras tarifas; esse
   custo atual não foi calculado e não deve ser confundido com o histórico.

## 5. Proposta exata de incorporação à monografia (Etapa 5.5)

Princípio: completar a Seção 4.4 e o Quadro 13, sem seção nova e sem repetir no texto os valores
do quadro. Os rótulos de quadro seguem o Markdown da monografia (`[n4]` é o Quadro 13 do PDF;
`[m10]`, o quadro da natureza dos procedimentos).

### 5.1 Seção 4.4, última frase do primeiro parágrafo depois do Quadro [n4]

Texto atual (a frase que começa em "Contando uma vez"):

> Contando uma vez cada valor distinto, a diferença se manteve (117 valores no Flash e 76 no Pro),
> e a latência mediana de redação foi de 25,9 s no Flash e de 31,9 s no Pro; o custo não foi medido.

Texto proposto:

> Contando uma vez cada valor distinto, a diferença se manteve (117 valores no Flash e 76 no Pro).
> Nas medidas descritivas, sem critério, o Pro foi mais lento (latência mediana de 31,9 s, contra
> 25,9 s) e teve custo estimado de redação cerca de 3,4 vezes maior por narrativa (Quadro [n4]):
> suas tarifas são cerca de quatro vezes maiores, e ele usou menos tokens de saída e de raciocínio,
> que respondem por cerca de 90% do valor nos dois modelos. Calculado depois da coleta, com as
> tarifas públicas do nível pago vigentes em 30/08/2026 (Google, 2026[p]), o custo cobre só a
> chamada de redação, sem desconto por cache; o valor efetivamente pago não foi registrado.

### 5.2 Quadro [n4]

Título atual: "Resultado do experimento pelos critérios pré-registrados."
Título proposto: "Resultado do experimento pelos critérios pré-registrados e medidas descritivas."

Linhas acrescentadas ao fim do quadro (as três linhas atuais ficam como estão):

| Medida | Flash | Pro | Diferença | Limite | Atendido |
|---|---|---|---|---|---|
| *Medidas descritivas, sem critério pré-registrado* | | | | | |
| Latência mediana de redação | 25,9 s | 31,9 s | 6,0 s | não se aplica | não se aplica |
| Custo estimado de redação por narrativa (média) | US$ 0,0145 (R$ 0,075) | US$ 0,0496 (R$ 0,258) | 3,4 vezes | não se aplica | não se aplica |

Nota de fonte atual: "Fonte: elaborado pelo autor, a partir do resumo reprodutível do experimento.
Dez análises por modelo; auditor 1.0; ITR de 31/03/2026."

Nota proposta:

> Fonte: elaborado pelo autor, a partir do resumo reprodutível do experimento e da estimativa de
> custo (`avaliacao/custo_flash_pro_2026-12/`). Dez análises por modelo; auditor 1.0; ITR de
> 31/03/2026. Custo estimado pelas tarifas do nível pago vigentes em 30/08/2026 (Google, 2026[p]),
> sem desconto por cache, convertido pela PTAX de venda de 28/08/2026, R$ 5,2005 (Banco Central do
> Brasil, 2026); cobre só a chamada de redação.

### 5.3 Seção 3.5.3, terceiro parágrafo

Depois de "Esses valores eram limiares de decisão; não houve teste de significância.", acrescentar:

> A latência e os tokens de entrada, de saída e de raciocínio foram registrados como medidas
> secundárias, sem critério; o custo estimado de redação foi calculado depois, a partir desses
> tokens e das tarifas públicas vigentes na data da coleta.

### 5.4 Quadro [m10], linha "Retrospectivos"

Trecho atual: "a análise das 256 seleções e a recontagem da variabilidade da BBAS3".
Trecho proposto: "a análise das 256 seleções, a recontagem da variabilidade da BBAS3 e a
estimativa do custo de redação".

### 5.5 Referências (APA)

Entradas novas, no padrão das existentes:

> Banco Central do Brasil. (2026). *Cotações do dólar por período (PTAX)* [Conjunto de dados].
> Recuperado em 4 de dezembro de 2026, de
> https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/

> Google. (2026[p]). *Gemini Developer API pricing* [Documentação da Gemini API; versão de 28 de
> agosto de 2026, arquivada pelo Internet Archive em 30 de agosto de 2026]. Recuperado em 4 de
> dezembro de 2026, de
> http://web.archive.org/web/20260830231358/https://ai.google.dev/gemini-api/docs/pricing

**Letras da Google.** Já existe "Google. (2026). *Gemini thinking*", citada em 4.5.2, e a Etapa 5.5
acrescentará a página de descontinuações. Com três entradas da Google em 2026, a APA pede letras
pela ordem alfabética dos títulos. O marcador `[p]` será trocado pela letra definitiva na própria
Etapa 5.5, depois de conferido o título exato da página de descontinuações; a citação "(Google,
2026)" de 4.5.2 recebe a letra de *Gemini thinking*.

### 5.6 Matriz do parecer e partes sem mudança

- Matriz: A.4 atendido, com o rótulo de custo estimado de redação.
- Sem mudança: resumo, abstract, Capítulo 5, Seção 4.7 e Apêndices B, C e D. O custo é uma medida
  descritiva da Seção 4.4 e não altera conclusões.

## 6. Arquivos e verificações

- Arquivos da pasta e hashes em `SHA256_MANIFESTO.txt`; guia em `LEIAME.md`.
- Hashes das entradas e das fontes conferidos pelo script antes do cálculo.
- Tarifas encontradas no bloco Standard dos dois modelos nas três cópias arquivadas.
- **Fontes da Google:** as páginas são da Google, e o rodapé licencia o conteúdo sob CC BY 4.0
  ("Except as otherwise noted"). O arquivo integral arquivado inclui, além desse conteúdo, o modelo
  do site, scripts e marcas, que não estão claramente cobertos pela licença. Por isso, as cópias
  integrais ficam guardadas só na cópia local do autor, e o repositório publica os trechos de texto
  usados, com atribuição, os endereços do Archive, as datas de captura e os SHA-256, com instruções
  para baixar e conferir as cópias integrais (`LEIAME.md`). O script produz as mesmas saídas com as
  cópias integrais ou só com os trechos.
- **PTAX:** as respostas do Banco Central são publicadas; o conjunto de dados é distribuído sob a
  Open Data Commons Open Database License (ODbL), com atribuição ao Banco Central do Brasil.
- Concordância total entre as duas vias, e teste funcional de que a conferência acusa alterações.
- Resultados originais do experimento conferidos contra o resumo reprodutível, sem recálculo.
- Nenhuma chamada a modelo, nenhum experimento novo, nenhuma alteração no código do FundIA, nos
  artefatos históricos, na monografia ou no Overleaf; nenhum commit ou push.

## 7. Ajustes finais de 04/12/2026, depois da revisão do autor

A versão revisada pelo autor está preservada em `versoes_anteriores/v1_2026-12-04/`, com o
manifesto da época. Os resultados numéricos não mudaram (`custos_individuais.csv` tem o mesmo
SHA-256 nas duas versões).

1. **Descrição da fórmula de participação do raciocínio** em `custos_consolidados.json` e em
   `calcular_custos.py`: passou a incluir o fator por milhão de tokens,
   "soma(R * p_saida / 1.000.000) / soma(usd_total)". Os valores já eram calculados assim.
2. **Seção 3.5:** a frase de que o câmbio de 31/08 não mudaria os valores na precisão apresentada
   foi trocada pela diferença de cerca de 0,36%.
3. **Proposta da Seção 4.4 (5.1):** "não corresponde a valor efetivamente pago, que não foi
   registrado" passou a "o valor efetivamente pago não foi registrado".
4. **Protocolo:** cópia do diagnóstico aprovado, com o adendo anterior à execução, em
   `PROTOCOLO_DIAGNOSTICO_ETAPA5_2.md`.
5. **Publicação:** cópias integrais das páginas da Google fora do repositório, com trechos e modo
   de cálculo correspondente no script (Seção 6); guia e manifesto atualizados.
6. **Conferência das tarifas reforçada:** num teste de alteração feito nesta revisão, um valor
   trocado em `tarifas.csv` não era acusado, porque o script conferia só o trecho de texto na
   fonte. Agora ele também exige que o número usado seja o do próprio trecho; a mesma alteração
   passou a interromper o cálculo. As saídas não mudaram.
