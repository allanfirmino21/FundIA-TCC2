<!-- Versão aprovada da Seção 4.4 do TCC 2 (passo 6D). Texto de trabalho em Markdown, a ser
convertido para LaTeX na montagem final. Numeração provisória: Quadro [n4]. Fontes, ressalvas
e remissões pendentes: FONTES_RESSALVAS_4_4.md. -->

## 4.4 Comparação entre Gemini 2.5 Flash e Gemini 2.5 Pro

O TCC 1 comparou os dois modelos numa fase anterior ao cálculo determinístico, quando o próprio
modelo extraía e calculava os valores. As taxas de conformidade ficaram próximas, e o texto
anunciou que a comparação seria repetida sobre o fluxo determinístico. Esta seção relata essa
repetição. Os dados das duas fases não são comparáveis, porque na primeira o modelo também
participava da extração.

A pergunta foi se, com os números calculados em código, os dois modelos de redação produzem
análises equivalentes dentro das margens fixadas no pré-registro, na fidelidade numérica e na
quantidade de números verificáveis citados. Equivalência, aqui, significa diferença dentro
dessas margens, e não ausência de qualquer efeito do modelo. Se ela se confirmasse, a escolha
entre Flash e Pro poderia ser decidida por custo e latência.

### 4.4.1 Desenho pré-registrado

Hipótese, desenho, métricas e critérios de decisão foram registrados antes da primeira chamada à
API (`6a9fee9`, 30/08/2026). A hipótese é de equivalência. O desenho cruzou cinco empresas
(WEGE3, VALE3, ITSA4, BBAS3 e ZAMP3), dois modelos (`gemini-2.5-flash` e `gemini-2.5-pro`) e
duas execuções, num total de 20 análises sobre o ITR de 31/03/2026. As empresas foram escolhidas
por passarem por caminhos diferentes do sistema, e o pré-registro declara que a amostra não
permite inferência para outras companhias.

Só o modelo de redação variou. Documento, métricas, contexto recuperado, instrução, temperatura
(0,3) e limite de tokens de saída foram os mesmos nos dois braços, e a igualdade de documento,
contexto e instrução foi conferida por SHA-256. Em cada empresa, as execuções seguiram a ordem
Flash, Pro, Flash, Pro, para que variações do serviço durante a coleta não se alinhassem com o
modelo.

O auditor usado foi a versão 1.0 (Seção 4.3.1), no estado do código da coleta (`75dbfc4`). O
experimento é anterior às correções da Seção 4.2 e à verificação de conceito, e descreve o
sistema daquele momento.

O pré-registro definiu duas medidas. A fidelidade de um braço é a razão entre números conformes
e números verificáveis, somados nas dez execuções. A cobertura é a mediana da quantidade de
números verificáveis citados por análise; ela serve para flagrar um modelo que alcance fidelidade
alta citando menos números. A equivalência exigia as duas condições:
- fidelidade: diferença agregada de até 2 pontos percentuais e nenhuma empresa com diferença
  acima de 5 pontos;
- cobertura: diferença de até 10% na mediana.

Pelo próprio pré-registro, esses limites são limiares de decisão, não testes de significância, e
nenhum teste estatístico foi aplicado.

Quatro decisões foram tomadas depois da coleta e aparecem identificadas no texto: a base da
diferença relativa de cobertura, a escolha das linhas no incidente de coleta, a reconstrução de
duas entradas do arquivo de verificações e a análise das 256 seleções possíveis.

### 4.4.2 Resultados

O arquivo de verificações tem 564 entradas. Vinte e uma são recursos didáticos classificados como
ignorados, que por definição ficam fora do denominador. Sobram 543 números verificáveis: 541
conformes, um divergente e um não encontrado. O Flash teve 323 conformes em 325 (99,38%), e o
Pro, 218 em 218 (100%). As duas verificações não conformes são do Flash: um valor não encontrado
na ITSA4 e, na ZAMP3, um percentual cujo verbo indicava direção oposta ao sinal da variação.

A diferença agregada de fidelidade foi de 0,62 ponto percentual. A maior diferença por empresa,
na ZAMP3, foi de 1,56 ponto. O critério de fidelidade foi atendido.

O de cobertura não foi. A mediana de números verificáveis por análise foi de 32,5 no Flash e de
20 no Pro. O pré-registro fixou o limite de 10% para a diferença entre as medianas, mas não disse
sobre qual delas calcular a diferença relativa. A coleta usou como base a mediana maior, que dá a
menor diferença: (32,5 − 20) / 32,5 = 38,5%. Sobre a mediana menor, a diferença seria de 62,5%.
Nas duas leituras, o limite é ultrapassado.

**Quadro [n4]: Resultado do experimento pelos critérios pré-registrados.**

| Medida | Flash | Pro | Diferença | Limite | Atendido |
|---|---|---|---|---|---|
| Fidelidade agregada | 323/325 (99,38%) | 218/218 (100%) | 0,62 p.p. | ≤ 2 p.p. | sim |
| Maior diferença por empresa (ZAMP3) | 63/64 (98,44%) | 53/53 (100%) | 1,56 p.p. | ≤ 5 p.p. | sim |
| Mediana de números verificáveis por análise | 32,5 | 20 | 38,5% (base maior); 62,5% (base menor) | ≤ 10% | não |

Fonte: elaborado pelo autor, a partir de `resumo_experimento_flash_pro.json`. Dez análises por
modelo; auditor 1.0; ITR de 31/03/2026.

Pelos critérios pré-registrados, portanto, os modelos não são equivalentes. A fidelidade ficou
muito próxima, como o TCC 1 esperava, mas a quantidade de números citados diferiu além do limite,
e esse critério não existia na comparação do TCC 1.

O resultado não indica que um modelo seja melhor, e citar mais números não é, por si, sinal de
análise melhor. Uma contagem
posterior, fora do critério, considerou os valores distintos. Cada número citado foi
identificado pelo tipo e pelo fato da fonte com que o auditor o conferiu, de modo que grafias
diferentes do mesmo valor, repetições em seções diferentes e repetições entre as duas execuções
contam uma vez; os recursos didáticos ignorados ficam de fora. A contagem é feita por empresa e
modelo, unindo as duas execuções, e depois somada nas cinco empresas. Os dois modelos repetiram
fatos, e a diferença se manteve: 117 valores distintos no Flash e 76 no Pro. Que
quantidade de números serve melhor ao leitor é uma pergunta que este trabalho não investigou.

Entre as medidas secundárias, descritivas e sem critério, a latência mediana de redação foi de
25,9 s no Flash e de 31,9 s no Pro. O custo monetário não foi medido.

### 4.4.3 Variabilidade entre execuções

Duas execuções por modelo e empresa só permitem uma estimativa grosseira da variabilidade de cada
modelo. O pré-registro previu que, se a variação entre execuções do mesmo modelo se aproximasse
da diferença entre os modelos, isso seria relatado como achado, e o critério perderia
interpretação.

Na seleção versionada das execuções, em quatro empresas a diferença entre as médias dos modelos
superou a variação dentro de cada modelo. Na BBAS3, as duas execuções do Flash citaram 30 e 23
números. A variação de 7 é maior que a diferença de 6,5 entre as médias dos modelos. Na ZAMP3, os
valores ficaram próximos: 4 de variação dentro do Flash e 5,5 de diferença entre os modelos.

Essas comparações dependem da seleção das linhas duplicadas no incidente de coleta (Seção 4.4.4).
Nas empresas com células duplicadas (BBAS3, ITSA4 e ZAMP3), outras seleções dariam outros valores.
Na BBAS3, cujas quatro células foram duplicadas, a variação dentro do Flash supera a diferença
entre as médias em 7 das 16 combinações possíveis; numa, as duas são iguais, e nas outras oito a
variação é menor. A análise das 256 seleções da Seção 4.4.4 testou o veredito, não estas
comparações.

Essas comparações são descritivas. Com duas execuções por modelo, elas não sustentam inferência
estatística sobre a variabilidade de nenhum dos modelos. Como o pré-registro não definiu o que
seria "se aproximar", nem se a comparação seria por empresa ou no agregado, o caso da BBAS3
entra como limitação do veredito. Transformá-lo agora
num critério seria fixar uma regra depois de ver os dados.

### 4.4.4 Incidente de coleta e robustez do veredito

Durante a coleta, um processo de retentativa voltou a rodar em paralelo com a execução principal.
Os dois gravaram no mesmo arquivo, que ficou com 28 linhas para as 20 células do desenho. Oito
células saíram duplicadas: as quatro da BBAS3, a segunda execução da ITSA4 e a primeira da ZAMP3,
estas duas nos dois modelos. As linhas duplicadas são gerações distintas, com contagens
diferentes. O arquivo de verificações, regravado no mesmo processo, perdeu duas entradas. Elas
foram reconstruídas depois por nova auditoria determinística das narrativas arquivadas, sem
chamada ao modelo.

Para cada célula duplicada, a versão analisada ficou com a linha que corresponde ao arquivo de
verificações e à narrativa arquivada. As linhas descartadas foram preservadas, e as versionadas
somadas às descartadas reproduzem as 28 linhas originais. Nenhuma condição de aborto do
pré-registro ocorreu: todas as gerações terminaram normalmente, e os hashes de documento,
contexto e instrução coincidem.

Mesmo assim, houve desvio de procedimento. Foram geradas mais análises que as 20 previstas, a
regra de seleção foi definida depois da coleta, e o pré-registro não recebeu emenda; o episódio
ficou registrado só na mensagem do commit da coleta.

Para saber se o veredito dependia dessa escolha, os critérios foram recalculados para cada uma
das 2⁸ = 256 maneiras de escolher uma linha por célula duplicada. Essa análise foi feita depois,
na consolidação dos resultados, e conferida por um segundo cálculo independente, com frações
exatas. Nas 256 seleções, a fidelidade atende ao critério e a cobertura não, nas duas bases, de
modo que nenhuma resulta em equivalência. Como as seleções recombinam as mesmas gerações, elas
não equivalem a 256 experimentos; mostram apenas que o veredito não depende da linha mantida.

### 4.4.5 Alcance do resultado

O resultado vale para as cinco empresas, para o ITR de 31/03/2026 e para a configuração do
sistema daquele momento. Nessas condições, a fidelidade medida pelo auditor 1.0 foi muito próxima
nos dois modelos, o Flash citou mais números verificáveis, e foi a cobertura que impediu a
declaração de equivalência.

O experimento não indica qual modelo é superior e não se estende a outras empresas, períodos,
documentos ou configurações. O auditor 1.0 não verifica conceito nem interpretação (Seção 4.3), e
a validação manual encontrou erros de causalidade em narrativas com 100% de números conformes
(Seção 4.2.4). O sistema mudou depois da coleta. Por fim, como a equivalência não foi
demonstrada, o experimento não autoriza, nos termos do pré-registro, decidir entre os modelos
apenas por custo e latência.
