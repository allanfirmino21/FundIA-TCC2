# Diagnóstico da Etapa 5.2: custo por narrativa no experimento Flash × Pro (A.4)

**Data:** 04/12/2026.
**Item do parecer:** A.4 do parecer do orientador de 30/11/2026 ("Custo por análise").
**Natureza:** diagnóstico e proposta de critérios. Nenhum cálculo definitivo foi feito. Não houve
chamada a modelo, novo experimento, alteração de código, de artefato histórico, da monografia ou do
Overleaf, nem commit ou push.
**Situação da monografia:** v6, Etapa 4.2 (85 páginas), sem alteração.

---

## 0. Síntese

1. **Os registros bastam para o custo individual de cada narrativa.** As 20 narrativas versionadas
   (e as 8 gerações descartadas no incidente de coleta) têm tokens de entrada, de saída visível e de
   raciocínio, lidos de `usage_metadata` da API. Nas 28 linhas, o total registrado é exatamente a
   soma dos três campos, de modo que o raciocínio não está contido na saída visível e não há dupla
   contagem.
2. **Há preço histórico oficial e datado.** O Internet Archive guarda uma cópia da página oficial de
   preços da Gemini API feita em 30/08/2026, às 23h13 UTC, dentro da janela da coleta (20h25 a 23h56
   UTC do mesmo dia). A página indica "Last updated 2026-08-28". Cópias de 02/08/2026 e 02/11/2026
   trazem os mesmos preços para os dois modelos.

   | Modelo, modalidade Standard, nível pago | Entrada (por milhão de tokens) | Saída, raciocínio incluído (por milhão) |
   |---|---|---|
   | Gemini 2.5 Flash | US$ 0,30 (texto) | US$ 2,50 |
   | Gemini 2.5 Pro, prompts até 200 mil tokens | US$ 1,25 | US$ 10,00 |

3. **O custo efetivamente pago não pode ser afirmado.** A mesma página informa que os dois
   modelos eram gratuitos no nível gratuito ("Free of charge"), e nenhum registro do projeto diz se
   a chave estava no nível gratuito ou no pago em 30/08/2026. O cache implícito, ativo por padrão
   nos modelos 2.5, também não foi registrado. O resultado deve ser apresentado como **estimativa
   retrospectiva pelas tarifas públicas do nível pago**, e não como despesa incorrida.
4. **Câmbio proposto:** PTAX de venda do Banco Central de 28/08/2026, R$ 5,2005 por dólar, último
   dia útil antes da coleta (30/08/2026 foi domingo).
5. **Incorporação proposta:** substituir, na Seção 4.4, a frase "o custo não foi medido" por uma
   frase com o custo por narrativa, e acrescentar ao Quadro 13 duas linhas descritivas, separadas
   dos critérios pré-registrados. Sem seção nova.
6. **Execução estimada:** de 2 a 3 horas, depois da aprovação dos critérios da Seção 9.

---

## 1. Fontes consultadas

| Fonte | O que foi usado |
|---|---|
| `2026-11-30-parecer-tcc2-v5.md` (área de trabalho do autor), item A.4 e quadro de perguntas da banca | pedido: multiplicar os tokens pelos preços públicos, com data de acesso, e obter R$ por narrativa em cada modelo; resposta ao comentário "eu escolheria o Pro" |
| `PLANEJAMENTO_ETAPA5.md`, Seção 4 | A.4 mantido, com preço histórico de fonte verificável e datada |
| `DIAGNOSTICO_D1.md` e adendos | descontinuação em 01/12/2026; a página atual de preços não traz mais os modelos 2.5; o preço dos substitutos não é histórico |
| `DIAGNOSTICO_V6_ETAPA4.md`, Seções 2.1 e 11 | matriz do parecer (A.4 pendente) e riscos já listados: raciocínio cobrado como saída, custo por narrativa diferente de custo por análise completa |
| Monografia v6 Etapa 4.2: Seções 3.5.3, 3.6 (quadro da natureza dos procedimentos), 4.4 (Quadro 13), 4.7 e 5.1 | resultados publicados e frase "o custo não foi medido" |
| `avaliacao/PRE_REGISTRO_flash_vs_pro.md` (commit `6a9fee9`) | desenho, denominadores e medidas secundárias (latência e tokens, sem critério) |
| `avaliacao/experimento_flash_pro.csv`, `_descartadas.csv`, `_bruto_28linhas.csv`, `_manifesto.json`, `narrativas/*.md` | registros da coleta |
| `avaliacao/flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md` e `resumo_experimento_flash_pro.json` | consolidação reprodutível já usada na monografia |
| `modulos/prompt2.py` no commit `75dbfc4` (coleta) | origem e significado dos campos de telemetria |
| Mensagens dos commits `58e88f5` (piloto) e `75dbfc4` (coleta) | incidente de coleta e horários |

---

## 2. Inventário dos registros

### 2.1 Execuções por modelo e empresa

Desenho pré-registrado: 5 empresas × 2 modelos × 2 execuções = 20 narrativas, todas sobre o ITR de
31/03/2026. As duas primeiras (WEGE3, execução 1, Flash e Pro) foram o piloto do commit `58e88f5` e
integram as 20, como diz a Seção 3.5.3 da monografia.

| Empresa | Flash versionadas | Pro versionadas | Flash descartadas | Pro descartadas | Gerações registradas |
|---|---:|---:|---:|---:|---:|
| WEGE3 | 2 | 2 | 0 | 0 | 4 |
| VALE3 | 2 | 2 | 0 | 0 | 4 |
| ITSA4 | 2 | 2 | 1 (exec. 2) | 1 (exec. 2) | 6 |
| BBAS3 | 2 | 2 | 2 (exec. 1 e 2) | 2 (exec. 1 e 2) | 8 |
| ZAMP3 | 2 | 2 | 1 (exec. 1) | 1 (exec. 1) | 6 |
| **Total** | **10** | **10** | **4** | **4** | **28** |

As 28 linhas brutas (`experimento_flash_pro_bruto_28linhas.csv`) são a união das 20 versionadas com
as 8 descartadas, conferida no resumo reprodutível (Seção 8 do `RESUMO_EXPERIMENTO_FLASH_PRO.md`).

### 2.2 Datas efetivas

- Todas as gerações são de **30/08/2026**: de 20h25 a 23h56 UTC, ou de 17h25 a 20h56 em Brasília.
- Três blocos: piloto às 20h25 UTC; WEGE3 exec. 2, VALE3 e ITSA4 Flash exec. 1 entre 21h31 e 21h35;
  o restante entre 23h51 e 23h56, quando os dois processos do incidente rodaram em paralelo.
- O campo `timestamp` é gravado depois da resposta. Por isso a ZAMP3 Flash exec. 2 (23h56m16s)
  aparece antes da exec. 1 (23h56m17s), que demorou 54 s.
- A coleta é anterior à descontinuação de 01/12/2026. O campo `modelo_efetivo` guarda o
  identificador **pedido** (`gemini-2.5-flash` ou `gemini-2.5-pro`), e não o modelo devolvido pela
  API; a linha "Modelos efetivamente retornados" do resumo de 10/10/2026 lê esse mesmo campo. A
  atribuição aos modelos 2.5 se apoia na data, como já registrado no adendo do `DIAGNOSTICO_D1.md`.

### 2.3 Campos de telemetria e seu significado

Origem: `_montar_telemetria` em `modulos/prompt2.py`, no estado do commit da coleta (`75dbfc4`).

| Coluna do CSV | Campo da API (`usage_metadata`) | Significado | Tarifa aplicável |
|---|---|---|---|
| `tokens_prompt` | `prompt_token_count` | tokens de entrada (prompt inteiro, contexto incluído) | entrada |
| `tokens_saida` | `candidates_token_count` | tokens da resposta visível | saída |
| `tokens_raciocinio` | `thoughts_token_count` | tokens de raciocínio interno | saída ("including thinking tokens") |
| `tokens_total` | `total_token_count` | total informado pela API | não usado na fórmula |
| `latencia_s` | medido com `perf_counter` | só a chamada de rede, sem montagem do prompt nem parsing | não se aplica |
| `finish_reason` | candidato da resposta | `STOP` nas 28 gerações | não se aplica |

**Verificação feita neste diagnóstico:** nas 28 linhas, `tokens_total` = `tokens_prompt` +
`tokens_saida` + `tokens_raciocinio`, sem exceção. Logo, o raciocínio não está incluído em
`tokens_saida`, e o custo precisa somar os dois campos de saída. O comentário do código da coleta
diz o mesmo ("esse consumo NÃO aparece em candidates_token_count").

**Campo ausente:** a telemetria não guardou a contagem de tokens servidos do cache
(`cached_content_token_count`). Ver Seção 3.5.

### 2.4 Tokens e latência das 20 narrativas versionadas

| Empresa | Modelo | Exec. | Entrada | Saída visível | Raciocínio | Latência (s) | Números verificáveis | Conferem |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WEGE3 | Flash | 1 | 4.467 | 1.116 | 4.395 | 30,428 | 31 | 31 |
| WEGE3 | Pro | 1 | 4.467 | 871 | 3.525 | 30,932 | 20 | 20 |
| WEGE3 | Flash | 2 | 4.467 | 1.068 | 4.341 | 25,040 | 27 | 27 |
| WEGE3 | Pro | 2 | 4.467 | 924 | 3.155 | 30,201 | 20 | 20 |
| VALE3 | Flash | 1 | 4.278 | 1.099 | 2.137 | 16,563 | 37 | 37 |
| VALE3 | Pro | 1 | 4.278 | 950 | 3.679 | 33,471 | 25 | 25 |
| VALE3 | Flash | 2 | 4.278 | 1.088 | 2.158 | 15,279 | 41 | 41 |
| VALE3 | Pro | 2 | 4.278 | 872 | 3.762 | 34,547 | 23 | 23 |
| ITSA4 | Flash | 1 | 4.397 | 1.425 | 6.371 | 38,009 | 35 | 35 |
| ITSA4 | Pro | 1 | 4.397 | 952 | 3.598 | 31,956 | 18 | 18 |
| ITSA4 | Flash | 2 | 4.397 | 1.437 | 6.605 | 40,469 | 37 | 36 |
| ITSA4 | Pro | 2 | 4.397 | 865 | 3.517 | 31,909 | 19 | 19 |
| BBAS3 | Flash | 1 | 4.278 | 1.037 | 2.866 | 16,974 | 30 | 30 |
| BBAS3 | Pro | 1 | 4.278 | 891 | 3.332 | 30,410 | 20 | 20 |
| BBAS3 | Flash | 2 | 4.278 | 888 | 4.012 | 23,663 | 23 | 23 |
| BBAS3 | Pro | 2 | 4.278 | 834 | 3.272 | 31,240 | 20 | 20 |
| ZAMP3 | Flash | 1 | 3.983 | 1.146 | 4.830 | 54,015 | 34 | 33 |
| ZAMP3 | Pro | 1 | 3.983 | 1.027 | 3.796 | 34,843 | 28 | 28 |
| ZAMP3 | Flash | 2 | 3.983 | 1.048 | 3.644 | 26,773 | 30 | 30 |
| ZAMP3 | Pro | 2 | 3.983 | 989 | 3.431 | 32,897 | 25 | 25 |

Fonte: `avaliacao/experimento_flash_pro.csv`. A entrada é idêntica entre os braços em cada empresa,
como exige o desenho (mesmo `hash_prompt`). VALE3 e BBAS3 têm a mesma contagem de entrada (4.278)
com prompts diferentes (hashes distintos no manifesto); é coincidência de contagem.

**Descritivas já publicadas, conferidas de novo neste diagnóstico** (mediana, mínimo e máximo, 10
narrativas por braço):

| Medida | Flash | Pro |
|---|---|---|
| Latência (s) | 25,9 (15,3 a 54,0) | 31,9 (30,2 a 34,8) |
| Saída visível | 1.093,5 (888 a 1.437) | 907,5 (834 a 1.027) |
| Raciocínio | 4.176,5 (2.137 a 6.605) | 3.521 (3.155 a 3.796) |
| Total | 9.527 (7.514 a 12.439) | 8.792,5 (8.384 a 8.947) |

Os valores coincidem com a Seção 7 do resumo reprodutível e com a Seção 4.4 da monografia.

### 2.5 Gerações descartadas no incidente

| Empresa | Modelo | Exec. | Entrada | Saída visível | Raciocínio | Latência (s) |
|---|---|---:|---:|---:|---:|---:|
| ITSA4 | Flash | 2 | 4.397 | 1.307 | 4.204 | 26,996 |
| ITSA4 | Pro | 2 | 4.397 | 919 | 3.792 | 34,210 |
| BBAS3 | Flash | 1 | 4.278 | 943 | 3.274 | 18,626 |
| BBAS3 | Pro | 1 | 4.278 | 878 | 3.713 | 34,019 |
| BBAS3 | Flash | 2 | 4.278 | 1.207 | 3.661 | 27,216 |
| BBAS3 | Pro | 2 | 4.278 | 924 | 3.592 | 33,142 |
| ZAMP3 | Flash | 1 | 3.983 | 937 | 2.976 | 17,462 |
| ZAMP3 | Pro | 1 | 3.983 | 909 | 3.489 | 32,426 |

Fonte: `avaliacao/experimento_flash_pro_descartadas.csv`. Também terminaram em `STOP` e têm tokens
completos.

### 2.6 Ausências, repetições e falhas

| Situação | O que os registros mostram | Efeito sobre o custo |
|---|---|---|
| Gerações além do desenho | 8 gerações extras, preservadas | entram no custo total do experimento, não no custo por narrativa do Quadro 13 |
| Tentativas com erro | o laço de retentativa "dado como travado" não deixou registro de tentativas com erro; o CSV só recebe gerações concluídas | desconhecido; chamadas com erro normalmente não produzem tokens de saída, mas isso não foi verificado nos registros |
| Chamadas anteriores ao piloto | nenhum registro de teste de fumaça antes do commit `58e88f5` | desconhecido; fora do experimento |
| Truncamento | nenhum `MAX_TOKENS` nas 28 gerações | nenhum |
| Campos de token ausentes | nenhum valor nulo nas 28 linhas | nenhum |
| Tokens em cache | campo não gravado | a estimativa pelo preço cheio de entrada é um teto (Seção 3.5) |
| Modelo devolvido | não gravado | atribuição aos modelos 2.5 pela data |
| Latência da ZAMP3 Flash exec. 1 (54,0 s) | gerada enquanto o outro processo do incidente fazia chamadas | a mediana é pouco sensível a esse valor; a média e o máximo do Flash são afetados |

### 2.7 Resultados já apresentados na monografia (Seção 4.4 e Quadro 13)

| Medida | Flash | Pro | Situação |
|---|---|---|---|
| Fidelidade agregada | 323/325 (99,38%) | 218/218 (100%) | critério pré-registrado, atendido |
| Maior diferença por empresa (ZAMP3) | 63/64 (98,44%) | 53/53 (100%) | critério pré-registrado, atendido |
| Mediana de números verificáveis por análise | 32,5 | 20 | critério pré-registrado, não atendido (38,5% ou 62,5%) |
| Valores distintos (análise posterior) | 117 | 76 | descritiva |
| Latência mediana de redação | 25,9 s | 31,9 s | descritiva |
| Custo | não medido | não medido | objeto desta etapa |

### 2.8 Conclusão do inventário

Os registros permitem calcular o custo estimado de cada uma das 20 narrativas, e também das 8
gerações descartadas, com uma única regra de tarifação e sem suposições sobre os tokens. As três
lacunas (nível de cobrança da chave, cache implícito e eventuais tentativas com erro) não impedem a
estimativa pelas tarifas públicas, mas impedem afirmar o valor pago. Elas definem o rótulo do
resultado, não o seu cálculo.

---

## 3. Preços históricos e conversão monetária

### 3.1 Fonte dos preços

A página atual (`ai.google.dev/gemini-api/docs/pricing`, que hoje redireciona para
`aistudio.google.com`) não traz mais os modelos 2.5. Foram localizadas cópias arquivadas da página
oficial no Internet Archive. As três foram baixadas para a pasta temporária desta sessão, fora do
projeto, para leitura:

| Cópia | Endereço | "Last updated" da página | SHA-256 do arquivo baixado |
|---|---|---|---|
| 30/08/2026, 23h13m58s UTC | `http://web.archive.org/web/20260830231358/https://ai.google.dev/gemini-api/docs/pricing` | 2026-08-28 | `8ea66d44da88a2c11a2ffb2956d4d01d5508559e32535a45e377d9afe8e688ec` |
| 02/08/2026, 00h39m57s UTC | `http://web.archive.org/web/20260802003957/https://ai.google.dev/gemini-api/docs/pricing` | 2026-07-30 | `3194be213dfb9df21596d4e2fefef2d4bb515672e7547a47a88f3e17a40eff92` (gzip) |
| 02/11/2026, 11h21m27s UTC | `http://web.archive.org/web/20261102112127/https://ai.google.dev/gemini-api/docs/pricing` | 2026-10-30 | `796b9debf77c61fc3647b6fb7dcac77466a4cba50279a6fac4533d7edaf954ec` (gzip) |

Os hashes são dos bytes servidos pela forma `id_` do Archive (página original, sem a barra do
Archive) e servem para identificar a cópia usada. A cópia de 30/08 foi capturada durante a coleta
(entre o segundo e o terceiro bloco de chamadas). As de 02/08 e 02/11 trazem os mesmos preços para
o 2.5 Flash e o 2.5 Pro, o que indica estabilidade de agosto a novembro.

Uma consulta à web feita neste diagnóstico encontrou os mesmos valores em agregadores de terceiros.
Eles não são propostos como fonte, porque a página oficial arquivada é mais forte.

### 3.2 Tarifas da cópia de 30/08/2026 (por milhão de tokens, em US$)

| Modelo | Modalidade | Nível gratuito | Entrada, nível pago | Saída com raciocínio, nível pago | Cache de contexto, nível pago |
|---|---|---|---|---|---|
| Gemini 2.5 Flash | Standard | gratuito | 0,30 (texto, imagem, vídeo); 1,00 (áudio) | 2,50 | 0,03 (texto); armazenamento US$ 1,00 por milhão por hora |
| Gemini 2.5 Flash | Batch ou Flex | não disponível | 0,15 | 1,25 | 0,03 |
| Gemini 2.5 Flash | Priority | gratuito | 0,54 | 4,50 | 0,054 |
| Gemini 2.5 Pro | Standard | gratuito | 1,25 (até 200 mil tokens de prompt); 2,50 (acima) | 10,00 (até 200 mil); 15,00 (acima) | 0,125 (até 200 mil); armazenamento US$ 4,50 por milhão por hora |
| Gemini 2.5 Pro | Batch ou Flex | não disponível | 0,625 (até 200 mil) | 5,00 (até 200 mil) | 0,125 |
| Gemini 2.5 Pro | Priority | gratuito | 2,25 (até 200 mil) | 18,00 (até 200 mil) | 0,225 |

### 3.3 Enquadramento das chamadas do experimento

- **Raciocínio:** a página diz "Output price (including thinking tokens)". O raciocínio é cobrado
  pela tarifa de saída, e o campo `tokens_raciocinio` entra somado a `tokens_saida`.
- **Faixa de contexto:** a maior entrada foi de 4.467 tokens, muito abaixo de 200 mil. Vale a faixa
  inferior do Pro. O Flash não tem faixa por tamanho.
- **Modalidade:** a coleta usou `generate_content` síncrono, sem lote, sem parâmetro de nível de
  serviço e sem cache explícito. Corresponde à modalidade **Standard**. Indício concordante, de
  outra data: as duas chamadas de verificação de 03/12/2026, com a mesma chave, devolveram o
  cabeçalho `x-gemini-service-tier: standard`.
- **Tipo de entrada:** só texto, pela tarifa de texto.
- **Busca com Google e mapas:** não usados.

### 3.4 Nível gratuito × nível pago

Na cópia de 30/08/2026, os dois modelos aparecem como gratuitos no nível gratuito da modalidade
Standard, com limites de uso. Nenhum arquivo do projeto registra se a chave usada em 30/08/2026
estava no nível gratuito ou no pago. Dois indícios não decidem a questão: o script de coleta das
respostas diretas trata "quota diária esgotada", e o cabeçalho de 03/12/2026 indica `standard`,
que é modalidade e não nível de cobrança.

Consequência: o valor calculado é o **custo estimado pelas tarifas públicas do nível pago vigentes
na data da coleta**. Se a chave estava no nível gratuito, o custo efetivamente pago foi zero, e o
valor deve ser lido como o custo equivalente de uso pago. Só o autor pode confirmar o nível, no
painel de uso e faturamento da conta (Seção 9, decisão D2).

### 3.5 Cache implícito

A documentação de cache arquivada em 01/09/2026 (`http://web.archive.org/web/20260901185550/`
`https://ai.google.dev/gemini-api/docs/caching`, "Last updated 2026-08-13", SHA-256 do arquivo
baixado `9a6c64f9d2420679f00ef370e51718b9f94ab6ef999d2df28e6ecb1613ee2b2e`) diz que o cache
implícito vem ativo por padrão em todos os modelos 2.5, com mínimo de 2.048 tokens de entrada para
o 2.5 Flash e para o 2.5 Pro, e que a economia é repassada automaticamente quando há acerto.

As entradas do experimento (3.983 a 4.467 tokens) passam desse mínimo, e a mesma entrada foi
reenviada várias vezes no mesmo dia, em alguns casos com segundos de intervalo (incidente). Acertos
de cache são plausíveis, mas não foram registrados. Por isso, a estimativa pela tarifa cheia de
entrada é um **teto** em relação ao cache. O efeito máximo é pequeno e calculável: se toda a maior
entrada (4.467 tokens) tivesse vindo do cache, a redução seria de US$ 0,0012 por narrativa no Flash
(4.467 × (0,30 − 0,03) / 10⁶) e de US$ 0,0050 no Pro (4.467 × (1,25 − 0,125) / 10⁶). A saída e o
raciocínio, que dominam o custo, não são afetados.

### 3.6 Câmbio USD/BRL

Fonte: série PTAX do Banco Central do Brasil, consultada em 04/12/2026 pelo serviço de dados
abertos (`olinda.bcb.gov.br`, recurso `CotacaoDolarPeriodo`). Respostas guardadas na pasta
temporária desta sessão.

| Data | Compra | Venda | Papel na proposta |
|---|---|---|---|
| 28/08/2026 (sexta-feira) | 5,1999 | **5,2005** | **proposta:** último boletim antes da coleta |
| 31/08/2026 (segunda-feira) | 5,1810 | 5,1816 | alternativa: primeiro boletim depois da coleta |
| 03/12/2026 | 5,6059 | 5,6065 | alternativa: reais de hoje, se o autor preferir valor atualizado |

**Critério proposto:** PTAX de venda do último dia útil anterior à coleta, porque 30/08/2026 foi
domingo e não houve boletim. A cotação de venda é a de quem compra dólar para pagar um serviço. A
conversão não inclui IOF, spread de cartão nem impostos, que dependem do meio de pagamento e não
foram observados. A diferença entre 28/08 e 31/08 é de 0,36%, irrelevante na precisão proposta.

### 3.7 Alternativas, se a fonte arquivada não for aceita

| Alternativa | Defensável? | Observação |
|---|---|---|
| A. Cópia arquivada da página oficial de 30/08/2026 (proposta) | sim | fonte oficial, datada e capturada na data da coleta, corroborada por cópias anterior e posterior |
| B. Custo só em tokens, sem conversão monetária | sim, mas não atende ao pedido do parecer (R$ por narrativa) | fallback já previsto no `PLANEJAMENTO_ETAPA5.md` |
| C. Tarifas atuais dos modelos substitutos | não como custo histórico | só como custo atual de operação, em separado e rotulado; o substituto do Pro (3.8 Flash) muda de tarifa em 01/01/2027 |
| D. Agregadores de terceiros | não como fonte principal | servem só como corroboração informal |

---

## 4. Fórmulas propostas

Notação, para a narrativa *i* do modelo *m*:

- *E<sub>i</sub>* = `tokens_prompt`; *S<sub>i</sub>* = `tokens_saida`; *R<sub>i</sub>* =
  `tokens_raciocinio`.
- *p<sup>E</sup><sub>m</sub>* e *p<sup>S</sup><sub>m</sub>*: tarifas de entrada e de saída, em US$
  por milhão de tokens (Seção 3.2; Flash 0,30 e 2,50; Pro 1,25 e 10,00).
- *c*: PTAX de venda, em R$ por US$ (proposta: 5,2005).

Fórmulas:

1. **Custo por narrativa, US$:**
   *C<sub>i</sub>* = (*E<sub>i</sub>* × *p<sup>E</sup><sub>m</sub>* + (*S<sub>i</sub>* +
   *R<sub>i</sub>*) × *p<sup>S</sup><sub>m</sub>*) / 1.000.000
2. **Custo por narrativa, R$:** *C<sub>i</sub><sup>R$</sup>* = *C<sub>i</sub>* × *c*. A conversão
   é aplicada a cada narrativa antes das estatísticas, e o arredondamento só no final.
3. **Estatísticas por braço** (10 narrativas versionadas): média aritmética, mediana, mínimo e
   máximo de *C<sub>i</sub>* e de *C<sub>i</sub><sup>R$</sup>*.
4. **Razão Pro/Flash:** média de *C* no Pro dividida pela média de *C* no Flash.
5. **Participação do raciocínio no custo:** Σ *R<sub>i</sub>* × *p<sup>S</sup><sub>m</sub>* / Σ
   (*C<sub>i</sub>* × 10⁶), por braço. Descritiva, para mostrar de onde vem o custo.
6. **Custo total do experimento:** Σ *C<sub>i</sub>* sobre as 28 gerações registradas (20
   versionadas e 8 descartadas), por braço e no total.
7. **Teto da redução por cache:** *E<sub>i</sub>* × (*p<sup>E</sup><sub>m</sub>* −
   *p<sup>cache</sup><sub>m</sub>*) / 10⁶, por narrativa, com *p<sup>cache</sup>* de 0,03 (Flash)
   e 0,125 (Pro).

**Exemplo de conferência da fórmula** (uma narrativa por braço, só para validar a regra; não é
resultado):

- WEGE3, Flash, exec. 1: (4.467 × 0,30 + (1.116 + 4.395) × 2,50) / 10⁶ = US$ 0,0151176, ou
  R$ 0,0786 a 5,2005.
- WEGE3, Pro, exec. 1: (4.467 × 1,25 + (871 + 3.525) × 10,00) / 10⁶ = US$ 0,0495438, ou R$ 0,2577.

Nas duas, mais de 88% do custo vem dos tokens de saída e de raciocínio.

**Implementação proposta:** um script em Python com `Decimal` (tarifas e câmbio como texto, sem
ponto flutuante) e uma segunda via em planilha com fórmulas, conferidas célula a célula, como na
Etapa 5.1. Entradas: os dois CSVs, sem alteração. Saídas novas numa pasta própria (Seção 9, D10).

---

## 5. Estrutura da tabela final

### 5.1 Tabela principal (relatório da etapa e base do texto)

| Medida | Flash | Pro | Origem |
|---|---|---|---|
| Narrativas | 10 | 10 | versionadas, mesmas do Quadro 13 |
| Tokens de entrada, média | ... | ... | `tokens_prompt` (idênticos entre braços por empresa) |
| Tokens de saída visível, média | ... | ... | `tokens_saida` |
| Tokens de raciocínio, média | ... | ... | `tokens_raciocinio` |
| Custo por narrativa, média (US$) | ... | ... | fórmula 1 |
| Custo por narrativa, média (R$) | ... | ... | fórmula 2 |
| Custo mínimo e máximo (US$; R$) | ... | ... | fórmula 1 e 2 |
| Custo mediano (US$; R$) | ... | ... | fórmula 3 |
| Razão Pro/Flash do custo médio | não se aplica | ... | fórmula 4 |
| Participação do raciocínio no custo | ... | ... | fórmula 5 |
| Latência mediana (s) | 25,9 | 31,9 | já publicada |
| Fidelidade agregada | 323/325 (99,38%) | 218/218 (100%) | Quadro 13, sem mudança |
| Cobertura: mediana de números verificáveis | 32,5 | 20 | Quadro 13, sem mudança |

Tabelas complementares, só no relatório da etapa:

- custo por narrativa nas 20 linhas, com tokens, US$ e R$;
- custo total das 28 gerações (fórmula 6), com as descartadas identificadas;
- teto da redução por cache (fórmula 7);
- sensibilidade ao câmbio: 28/08, 31/08 e 03/12/2026.

### 5.2 Unidades de análise e denominadores

- **Unidade:** a narrativa (uma chamada de redação), a mesma unidade da cobertura no Quadro 13.
- **Denominador:** as 10 narrativas versionadas por braço, as mesmas das medidas de fidelidade,
  cobertura e latência. As 8 gerações descartadas ficam fora das médias por narrativa, como ficaram
  fora do veredito; entram só no custo total do experimento.
- **Entrada comparável:** a entrada é idêntica entre os braços em cada empresa, de modo que a
  diferença de custo vem das tarifas e dos tokens de saída e de raciocínio.
- **Fidelidade e cobertura** continuam com os denominadores do Quadro 13 (325 e 218 números
  verificáveis; mediana por análise). Não são recalculadas.
- **Média de custo:** média simples das 10 narrativas. É uma média de valores da mesma unidade, não
  uma média de razões, e não conflita com a regra do pré-registro de agregar a fidelidade por soma.

### 5.3 Custo de geração da narrativa × custo operacional do FundIA

A estimativa cobre **só a chamada de redação ao modelo**, com o prompt montado. Ficam fora, sem
medida:

- download e leitura dos dados da CVM, cálculo das métricas e decomposição (código local, sem
  tarifa de API);
- embeddings da recuperação (`paraphrase-multilingual-mpnet-base-v2`, executado localmente) e o
  ChromaDB;
- auditoria (código local);
- perguntas diretas do usuário, que fazem outras chamadas ao modelo (objeto da Seção 4.5);
- infraestrutura, hospedagem, tempo de desenvolvimento e retentativas.

Além disso, o experimento descreve o sistema anterior às correções do TCC 2: o prompt atual tem
outro tamanho, e o custo por narrativa da versão atual não foi medido. Proposta: não projetar custo
para escala (por exemplo, as 629 companhias) na monografia (Seção 9, D9).

---

## 6. Incorporação à monografia (para a Etapa 5.5)

Princípio: completar o que existe, sem seção nova e sem repetir números.

| Local | Proposta | Tamanho |
|---|---|---|
| **4.4, parágrafo depois do Quadro 13** | substituir "o custo não foi medido" por uma frase com o custo médio por narrativa nos dois modelos (US$ e R$), a razão Pro/Flash e o rótulo "estimado pelas tarifas do nível pago vigentes na coleta"; uma oração sobre o que não está incluído | 2 a 3 linhas |
| **Quadro 13** | acrescentar, abaixo dos critérios e separadas por uma linha "Medidas descritivas, sem critério pré-registrado", duas linhas: latência mediana e custo médio por narrativa (US$ e R$), com "não se aplica" nas colunas Limite e Atendido; ajustar o título e a nota de fonte | 2 linhas, título e nota |
| **3.5.3** | uma oração: as medidas secundárias de tokens e latência foram registradas na coleta, e o custo foi estimado depois, com as tarifas públicas arquivadas da data da coleta | 1 linha |
| **3.6, quadro da natureza dos procedimentos, linha "Retrospectivos"** | acrescentar "a estimativa de custo da comparação Flash × Pro" | poucas palavras |
| **4.7** | nenhuma frase nova, se a ressalva ficar em 4.4; a limitação de reprodutibilidade temporal já entra na 4.7 pela descontinuação | nenhum |
| **Referências** | duas entradas em APA: a página de preços da Gemini API (cópia arquivada de 30/08/2026) e a PTAX do Banco Central. Já existe "Google. (2026). *Gemini thinking*"; com a página de descontinuações prevista para a 5.5, as entradas da Google em 2026 passam a exigir letras (2026a, 2026b, 2026c), com ajuste das citações no texto | 2 entradas e ajuste de letras |
| **Matriz do parecer** | A.4 atendido, com o rótulo de estimativa | 1 linha |

Redação ilustrativa para a 4.4, com marcadores no lugar dos números ainda não calculados:

> Pelas tarifas públicas do nível pago vigentes na data da coleta (Google, 2026x), a redação custou
> em média US$ [x] por narrativa no Flash e US$ [y] no Pro (R$ [x'] e R$ [y'], pela PTAX de
> 28/08/2026), cerca de [k] vezes mais, sobretudo pelos tokens de saída e de raciocínio. A
> estimativa cobre só a chamada de redação, e o valor efetivamente pago não foi registrado.

O resumo, o abstract e o Capítulo 5 não precisam de mudança: o resultado do Flash × Pro já aparece
neles sem latência nem custo, e o parecer não pede isso.

---

## 7. Contribuição para a discussão Flash × Pro na defesa

A pergunta 11 de `PREPARACAO_DEFESA_V5.md` ("Flash ou Pro, afinal?") hoje termina com "O custo
ainda não foi medido". Proposta de complemento, depois do cálculo:

- **Resposta ao comentário "eu escolheria o Pro":** com fidelidade dentro da margem pré-registrada,
  o Pro custou [k] vezes mais por narrativa e foi [6] segundos mais lento na mediana, citando menos
  números. Isso não demonstra que o Flash seja melhor; mostra que a escolha do Pro teria custo
  operacional sem ganho de fidelidade medido.
- **Ordem de grandeza:** os dois custos são de centavos de real por narrativa. A diferença relativa
  importa para uso em escala; a absoluta é pequena para um protótipo acadêmico.
- **Origem do custo:** o raciocínio interno responde pela maior parte, nos dois modelos. Liga-se à
  lição já presente na monografia sobre fixar e registrar o orçamento de raciocínio.
- **Limites a declarar, se perguntado:** estimativa retrospectiva; nível de cobrança não registrado;
  cache implícito não registrado; sistema anterior às correções; modelos hoje descontinuados, de
  modo que o custo de operar hoje seria outro (substitutos, com outras tarifas).
- **Quadro de números da preparação:** acrescentar a linha do custo, com a fonte.

---

## 8. Lacunas e limitações

1. **Custo pago desconhecido:** o nível de cobrança da chave em 30/08/2026 não foi registrado; o
   valor é estimativa pelas tarifas do nível pago.
2. **Cache implícito não registrado:** a estimativa é teto quanto à entrada; o efeito máximo foi
   delimitado (Seção 3.5).
3. **Modelo devolvido não registrado:** atribuição aos modelos 2.5 pela data da coleta, três meses
   antes da descontinuação.
4. **Tentativas com erro e testes anteriores ao piloto:** sem registro.
5. **Fonte de preço por cópia de terceiro:** a página é oficial, mas a cópia é do Internet Archive.
   A data da captura, o "Last updated" e a concordância das cópias de agosto e novembro reduzem o
   risco, sem eliminá-lo.
6. **Câmbio:** conversão pela PTAX, sem IOF, spread ou impostos.
7. **Validade externa:** o mesmo n do experimento (5 empresas, 10 narrativas por braço, um ITR e o
   sistema anterior às correções). O custo depende do tamanho do prompt e do raciocínio, que mudam
   com o documento e com a versão do sistema.
8. **Escopo:** custo da redação, não da análise completa nem da operação do FundIA.

---

## 9. Decisões que dependem do autor

| Nº | Decisão | Opções | Recomendação |
|---|---|---|---|
| D1 | Fonte de preço | (a) cópia arquivada de 30/08/2026 da página oficial, com as de 02/08 e 02/11 como corroboração; (b) só tokens; (c) tarifas atuais dos substitutos, rotuladas | **(a)** |
| D2 | Nível de cobrança | (a) declarar "estimado pelas tarifas do nível pago; valor pago não registrado"; (b) o autor confere no painel de faturamento se a chave era gratuita ou paga em 30/08/2026 e o texto diz isso | **(a)**, e (b) se o autor puder conferir sem custo de tempo relevante |
| D3 | Cache implícito | (a) estimativa pela tarifa cheia, com o teto da redução no relatório; (b) apresentar faixa no texto | **(a)** |
| D4 | Unidade e denominador | (a) 10 narrativas versionadas por braço no texto, e custo das 28 gerações só no relatório; (b) incluir as 28 também no texto | **(a)** |
| D5 | Câmbio | (a) PTAX de venda de 28/08/2026 (5,2005); (b) 31/08/2026 (5,1816); (c) 03/12/2026 (5,6065), como reais de hoje | **(a)**, com (b) e (c) na sensibilidade do relatório |
| D6 | Estatísticas e precisão | média, mediana, mínimo e máximo; US$ com 4 casas e R$ com 3 casas na tabela; no texto, US$ com 4 casas e R$ com 2 ou 3 | **como proposto** |
| D7 | Forma na monografia | (a) frase em 4.4 e duas linhas descritivas no Quadro 13; (b) só a frase em 4.4 | **(a)** |
| D8 | Custo por número verificável | (a) não apresentar; (b) apresentar com ressalva | **(a)**, porque sugere que citar mais números é melhor, o que a 4.4 nega |
| D9 | Projeção para escala | (a) nenhuma na monografia; na defesa, só se perguntado, como conta ilustrativa; (b) projeção no texto | **(a)** |
| D10 | Preservação dos insumos | (a) criar `avaliacao/custo_flash_pro_2026-12/` com script, planilha, saídas, cópias das páginas arquivadas, respostas da PTAX e manifesto SHA-256; (b) só o relatório | **(a)**; publicação no repositório público só com autorização específica |
| D11 | Referências | APA com a página original, a data da captura e o endereço do Archive; letras 2026a, b, c para a Google | **como proposto**, redação exata na Etapa 5.5 |

---

## 10. Estimativa de tempo

| Passo | Tempo |
|---|---|
| Preservar insumos (cópias arquivadas, PTAX) com SHA-256 | 15 min |
| Script com `Decimal` e saídas por narrativa e por braço | 30 min |
| Segunda via em planilha e conferência entre as vias | 30 min |
| Tabelas complementares (28 gerações, cache, câmbio) | 15 min |
| Relatório da etapa e atualização de `PLANEJAMENTO_ETAPA5.md` e `PREPARACAO_DEFESA_V5.md` | 45 min |
| **Total da execução** | **de 2 a 3 horas** |
| Texto na monografia, na Etapa 5.5 (4.4, Quadro 13, 3.5.3, 3.6, referências) | cerca de 30 min, na compilação única |

---

## 11. Restrições cumpridas

- Nenhuma chamada a modelo e nenhum experimento novo.
- Nenhuma alteração no código do FundIA, nos artefatos históricos, na monografia ou no Overleaf.
- Nenhum commit ou push.
- Arquivos criados fora do projeto: cópias das páginas arquivadas, respostas da PTAX e um script de
  extração de texto, todos na pasta temporária desta sessão. No projeto, só este relatório.
- Acessos externos: Internet Archive (páginas públicas da Google), serviço PTAX do Banco Central e
  uma consulta de busca na web. Nenhum dado do projeto ou do autor foi enviado.
- A.3 e as demais atividades não foram iniciadas. Os cálculos definitivos aguardam a aprovação dos
  critérios da Seção 9.

---

## Adendo de 04/12/2026, 12h25: decisões e ajustes aprovados antes da execução

O texto acima foi preservado sem alteração; a versão anterior a este adendo está em
`versoes_anteriores/relatorios_pre_adendo_etapa5_2_2026-12-04/` (SHA-256 `45454dff…`).

**Decisões.** O autor aprovou as 11 decisões da Seção 9 nas opções recomendadas. Em D2, vale
exclusivamente a opção (a): o texto declara que o valor é estimado pelas tarifas do nível pago e que
o valor pago não foi registrado. O painel de faturamento não será consultado.

**Ajustes, registrados antes de qualquer cálculo definitivo:**

1. **Terminologia.** O resultado se chama "custo estimado de redação". Ficam excluídas expressões
   que sugiram despesa efetivamente paga ("custou", "gasto", "despesa" ou "valor pago" como
   resultado).
2. **Caracterização.** O resultado é uma estimativa pelas tarifas públicas do nível pago, modalidade
   Standard, **sem desconto por cache**. A redução máxima teórica pelo cache implícito (fórmula 7) é
   calculada e apresentada à parte, sem alterar a estimativa principal.
3. **Soma das 28 gerações.** Passa a se chamar "custo estimado das gerações registradas", porque
   eventuais tentativas com erro não deixaram registro e não foram contabilizadas. Não é o custo
   total do experimento.
4. **Preparação da defesa.** Não afirmar que o Pro não teve ganho de fidelidade. Reconhecer a
   fidelidade observada de 100% no Pro e de 99,38% no Flash, diferença dentro da margem
   pré-registrada, sem concluir superioridade geral de nenhum modelo. A redação sugerida na Seção 7
   ("sem ganho de fidelidade medido") fica substituída por essa formulação.
5. **Evidências.** As cópias das páginas oficiais arquivadas e as respostas da PTAX ficam
   preservadas na pasta da etapa, com endereços, datas de captura e de acesso e SHA-256.

**Execução autorizada:** custos individuais das 20 narrativas versionadas e das 8 gerações
descartadas, em `Decimal` e em planilha com fórmulas, com conferência entre as vias; estatísticas
da Seção 5; análises de cache e de câmbio; pasta `avaliacao/custo_flash_pro_2026-12/`. As medidas
de custo são descritivas e não viram critério de equivalência; os denominadores e resultados do
experimento ficam como estão.
