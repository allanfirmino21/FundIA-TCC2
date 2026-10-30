<!-- Versão aprovada da Seção 4.6 do TCC 2 (passo 6F). Texto de trabalho em Markdown, a ser
convertido para LaTeX na montagem final. Numeração provisória: Quadro [n7]. Fontes, ressalvas
e lacunas: FONTES_RESSALVAS_4_6.md. -->

## 4.6 Discussão integrada

As seções anteriores avaliaram dois objetos. As Seções 4.1 a 4.4 trataram da narrativa final, o
texto que o FundIA entrega ao leitor; a Seção 4.5, da resposta direta do modelo a perguntas sobre
o contexto recuperado. Esta seção lê os resultados em conjunto, sem novas medições, e mantém a
distinção entre os dois objetos: o que vale para um não se transfere automaticamente ao outro.

### 4.6.1 Cálculo determinístico e interpretação

A decisão central do FundIA é retirar do modelo de linguagem a produção dos números. Nas narrativas
examinadas depois das correções, a leitura manual não encontrou número divergente da fonte nem
valor atribuído à conta errada (141 de 141 e 150 de 150, Seção 4.2). O resultado é compatível com
a separação entre cálculo e redação, mas vem de três empresas e de uma execução por rodada.

Um cálculo determinístico pode, ainda assim, estar errado. Na rodada inicial, a liquidez total da
WEGE3 contou uma conta duas vezes, e a captação da BBAS3 não foi obtida porque o nome da conta era
procurado no singular. Com os mesmos dados e o mesmo código, uma regra determinística errada
reproduz o mesmo número errado em cada execução; no caso da WEGE3, o auditor o confirmou, porque
comparou o texto com a própria métrica. O ganho do cálculo em código está na
reprodutibilidade e na rastreabilidade: encontrado o erro, ele pode ser corrigido por regra geral e
verificado de novo, como aconteceu.

Números corretos também não garantem a interpretação. Narrativas com todos os números certos
atribuíram a queda do lucro a causas que a demonstração contradizia e chamaram de "melhora" uma
entrada de recursos de financiamento (Seção 4.2.4). Depois que a decomposição do resultado passou a
ser calculada em código, o erro central dessa classe não se repetiu na terceira rodada, embora
tenham restado desvios qualitativos. Isso sugere que levar ao código parte da explicação, além dos
números, reduz o espaço de erro do modelo. Com uma execução por empresa, a sugestão fica como
hipótese.

Uma execução adicional, posterior às rodadas e fora do protocolo, enfraquece essa hipótese (Seção
4.2.5). Com o mesmo documento-fonte e as mesmas métricas da terceira rodada, a narrativa da BBAS3
voltou a apresentar como favorável a redução do imposto de renda e da contribuição social, e a da
ZAMP3 chamou o EBIT de "EBITDA aproximado". Nos dois casos, os valores citados correspondiam às
métricas. A observação não indica com que frequência esses erros ocorrem nem qual é sua causa.
Reforça, porém, que um valor calculado corretamente e uma explicação financeira conceitualmente
adequada são propriedades distintas, que precisam ser verificadas separadamente.

### 4.6.2 O que a existência do valor na fonte não garante

O auditor e o Faithfulness funcionam de modos diferentes. O auditor procura, por regras
determinísticas, o valor citado entre os fatos do documento e das métricas; o Faithfulness pede a
um juiz automático que decida se cada afirmação pode ser inferida do texto do contexto. Os
resultados mostram uma limitação observada nos dois: um número presente na fonte foi aceito mesmo
quando o texto o atribuía a outro conceito. No auditor, isso ocorreu nos casos da Seção 4.2; no
Faithfulness, no VALE3_E3. O auditor também aceita, pelas regras implementadas, valores de outro
período ou de outra base contábil; esses casos não foram examinados no Faithfulness.

Na narrativa, a rodada inicial teve 100% de conformidade reportada e quatro problemas, e a ZAMP3 da
segunda rodada teve conformidade e cobertura conceitual de 100% com uma atribuição causal errada. A
versão 2.0 do auditor passou a acusar uma classe precisa de erro, o valor monetário atribuído a
outro conceito com fatos na fonte, e acusou a troca entre EBIT e EBITDA. Ela continua aceitando
valores do período anterior apresentados como atuais e valores individuais apresentados como
consolidados, e seus falsos alarmes variaram com a redação (Seção 4.3).

Na resposta direta, o VALE3_E3 mostra o mesmo limite em outro instrumento. A resposta usou como
resultado financeiro uma linha da demonstração dos fluxos de caixa com sinal invertido e recebeu
Faithfulness 1. O erro foi acusado pela exatidão, que compara com um gabarito externo, e pela
rubrica, que examina o conceito (Seção 4.5.5).

Por isso, o trabalho precisa descrever com cuidado o que verifica. Na narrativa, a verificação
automática alcança a procedência numérica; a associação conceitual, só em parte, para valores
monetários com rótulo identificável; a interpretação, em nenhum instrumento automático.

### 4.6.3 Dependência da recuperação

Nos dois objetos, o que o modelo recebeu limitou o que ele podia responder corretamente. Na
narrativa, parte dos problemas de interpretação da rodada inicial veio do contexto montado pela
recuperação: tabelas escolhidas por semelhança, sem filtro de base, levaram ao modelo a
demonstração individual numa análise consolidada e uma linha de ajuste da demonstração dos fluxos
de caixa, que ele leu como resultado financeiro. A correção retirou essas tabelas do canal
narrativo, que passou a receber um resumo das demonstrações calculado em código.

Na resposta direta, a consulta fixa e o limite de três tabelas deixaram 27 dos 96 casos sem a
informação completa no contexto: a demonstração do resultado faltou em quatro empresas, e o
passivo, em seis. As respostas reagiram de forma conservadora. Entre os casos classificados, a
maioria das respostas `parcial` e todas as `ausente` se abstiveram ou entregaram só a parte
sustentada; houve uma extrapolação e nenhuma alucinação.

Essa cautela pesou nos casos em que a informação estava presente. Em 34 dos 69, a resposta
declarou que não podia responder, e as justificativas anotadas apontam, quase sempre, a falta de
datas ou do nome da empresa nos trechos, que de fato não aparecem em nenhum contexto. A ligação
entre a representação do contexto e essas abstenções é uma interpretação dos registros, não um
efeito medido. Do mesmo modo, a atribuição de falhas à recuperação, na análise pré-registrada,
segue uma regra baseada na classe de disponibilidade e não identifica causas de forma
independente.

### 4.6.4 Flash e Pro

A comparação pré-registrada encontrou fidelidade muito próxima entre os modelos (99,38% e 100%,
pelo auditor 1.0), o que é compatível com números produzidos em código. O experimento, porém, não
demonstra essa relação: não incluiu um fluxo em que o modelo produzisse os números, e os dados do
TCC 1, de uma fase anterior, não são comparáveis.

A cobertura diferiu além do limite fixado, e os modelos não foram declarados equivalentes, sem que
isso indique qual é melhor: citar mais números não é, por si, qualidade, e este trabalho não
investigou quanto número serve ao leitor.

Na seleção versionada das execuções, as duas execuções do Flash na BBAS3 citaram 30 e 23 números,
uma variação de 7, maior que a diferença de 6,5 entre as médias dos modelos. As quatro células da
BBAS3 foram duplicadas no incidente de coleta, e essa relação aparece em 7 das 16 combinações
possíveis (Seção 4.4.3). Ela não autoriza, portanto, afirmar que a diferença de cobertura nessa
empresa fique em geral dentro da variação do próprio Flash. O veredito de não equivalência não
depende dessa seleção (Seção 4.4.4), mas a observação entra como limitação da sua leitura, como o
pré-registro previa relatar.

Para o FundIA, a consequência prática é modesta. A escolha do Flash não pode se apoiar em uma
equivalência demonstrada. A latência mediana foi menor no Flash, mas o custo não foi medido, e o
experimento descreve o sistema anterior às correções do TCC 2.

### 4.6.5 Complementaridade dos instrumentos

Nenhum dos instrumentos mede, sozinho, se uma análise está correta. O Quadro [n7] resume, com base
nas seções anteriores, o que cada um verifica e o que lhe escapa.

**Quadro [n7]: O que cada instrumento verifica.**

| Instrumento | Objeto | Verifica | Não verifica ou limita |
|---|---|---|---|
| Auditor 1.0 | narrativa | existência do valor na fonte ou nas métricas, sinal e direção | conceito, período, base, interpretação |
| Auditor 2.0 | narrativa | o anterior e o conceito de valores monetários com rótulo no léxico | conceito de percentuais e razões, período, base, interpretação |
| Leitura manual | narrativa | números, associação conceitual, causalidade, redação | um único avaliador, sem medida de concordância, em três empresas |
| Faithfulness | resposta direta | se as afirmações podem ser inferidas do texto do contexto, segundo um juiz automático | correspondência com o conceito pedido; correção contra fonte externa |
| Answer Relevancy | resposta direta | proximidade entre a pergunta e perguntas geradas da resposta | correção dos valores; entrega efetiva da informação |
| Exatidão numérica | resposta direta | valores exigidos contra o gabarito da CVM, com sinal | explicação e interpretação; números não exigidos |
| Rubrica de comportamento | resposta direta | sustentação de cada afirmação no contexto, com o conceito e o período | correção contra fonte externa; um único avaliador |

Fonte: elaborado pelo autor, a partir das Seções 4.2 a 4.5.

Os resultados só se leem bem com os instrumentos lado a lado. Na resposta direta, quatro respostas
corretas pela exatidão receberam Faithfulness 0, e 25 das 37 corretas pela Emenda 5 receberam
Answer Relevancy 0; os escores do RAGAS não servem como prova de exatidão financeira, em nenhuma das
duas direções. Na narrativa, só a leitura manual alcançou os erros de causalidade.

O quadro também obriga a revisar uma tese do TCC 1, que leu um Faithfulness de 0,44 em 15 casos
como inadequação da métrica a dados tabulares. No TCC 2, 57 dos 96 casos tiveram Faithfulness 1,
e a leitura geral de que a métrica não reconhece números em tabelas não se sustenta. Os resultados
permitem uma forma mais estreita: Faithfulness e Answer Relevancy medem propriedades diferentes da
exatidão, discordam dela nos dois sentidos e não a substituem. As duas avaliações diferem em
amostra, perguntas e desenho, e a diferença entre elas não é atribuída a mudanças no sistema.

### 4.6.6 Implicações práticas

Os resultados indicam em que condições o FundIA pode apoiar a leitura inicial de uma demonstração
financeira: documentos estruturados da CVM, números calculados em código a partir dos dados
oficiais e uma trilha de auditoria que permite ao leitor localizar a origem de cada valor. Os valores
apresentados podem ser rastreados aos dados utilizados no cálculo, e o auditor procura
correspondências entre os números citados e suas referências. Essa rastreabilidade não assegura
que o número foi associado ao conceito correto nem que a interpretação procede; ela oferece ao
leitor um ponto de partida para consultar o documento original.

A conferência humana continua necessária para o que mais pesa numa análise. A associação entre
número e conceito é verificada só em parte; período, base contábil e interpretação não são
verificados de forma automática; o comportamento do modelo varia entre execuções; e as informações
fora das tabelas estruturadas, como notas explicativas e comentário da administração, não foram
incorporadas. Como mostraram os erros de causalidade da Seção 4.2, uma explicação plausível com
números corretos pode estar errada.

Este trabalho também não traz evidência de que a análise seja útil ou compreensível para o
investidor não especializado. Não houve avaliação com investidores nem teste de uso, e a
acessibilidade continua sendo um pressuposto de projeto, como o TCC 1 já declarava.
