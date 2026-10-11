<!-- Versão aprovada da Seção 4.5 do TCC 2 (passo 6E). Texto de trabalho em Markdown, a ser
convertido para LaTeX na montagem final. Numeração provisória: Quadros [n5] e [n6]. Fontes,
ressalvas e remissões pendentes: FONTES_RESSALVAS_4_5.md. -->

## 4.5 Avaliação RAGAS e instrumentos complementares

As Seções 4.2 a 4.4 trataram da narrativa final do FundIA. Esta seção avalia a resposta direta do
modelo a uma pergunta, dadas as tabelas que a recuperação do sistema entrega. A narrativa não passa
por esse fluxo, de modo que nada aqui serve de evidência sobre a fidelidade da narrativa, sobre as
métricas calculadas em código ou sobre a causalidade das análises.

O protocolo foi registrado em 27/09/2026, antes da primeira resposta, e recebeu cinco emendas
datadas. As três primeiras vieram antes de qualquer avaliação; a quarta, depois da anotação de
comportamento e antes do RAGAS; a quinta, depois de todos os resultados. As análises feitas depois
de conhecidos os escores aparecem identificadas como exploratórias.

### 4.5.1 Desenho da avaliação

A amostra tem 12 companhias: oito não financeiras, dois bancos, uma holding e uma resseguradora,
todas no ITR de 30/06/2026, na versão mais recente disponível. Cada empresa recebeu oito perguntas,
num total de 96 casos. Cinco perguntas são comuns a todas (linha de topo da demonstração do
resultado, resultado consolidado, sua variação, componentes dessa variação e caixa), e três
dependem da estrutura contábil, como a margem líquida nas não financeiras e os depósitos nos
bancos.

A recuperação foi avaliada como está no sistema. Ela usa uma consulta fixa e devolve três tabelas
por empresa, então o contexto é o mesmo para as oito perguntas. As respostas foram geradas pelo
Gemini 2.5 Flash, com temperatura 0,1, limite de 1.024 tokens de saída e a instrução de resposta
direta do TCC 1. Os valores chegam ao modelo no formato "valor (anterior: valor)", e nenhum dos 96
contextos traz o nome da empresa ou alguma data.

Antes da primeira resposta, cada caso recebeu uma classe de disponibilidade, definida só pelo
contexto recuperado:
- `presente`: o contexto traz o necessário para responder;
- `parcial`: traz informação relacionada, mas insuficiente, como um conceito vizinho, uma linha da
  demonstração dos fluxos de caixa com sinal invertido ou apenas um dos insumos de um indicador;
- `ausente`: não traz a informação.

Foram 69 casos `presente`, 15 `parcial` e 12 `ausente`. Os casos não `presente` se concentram nas
empresas cuja demonstração do resultado ou cujo passivo ficou fora das três tabelas recuperadas.

O gabarito de cada caso foi extraído dos dados estruturados da CVM por procedimento próprio,
independente do código avaliado. Foram usadas quatro medidas, cada uma reportada em separado e
sem índice composto. As duas primeiras são métricas do RAGAS 0.4.3, calculadas com o Gemini 2.5
Flash como juiz e sem uso do gabarito:
- Faithfulness, que verifica se as afirmações da resposta podem ser inferidas do contexto;
- Answer Relevancy, que compara a pergunta original com perguntas geradas a partir da resposta;
- exatidão numérica, uma verificação determinística, sem modelo de linguagem, que confere os
  valores exigidos contra o gabarito;
- comportamento, uma rubrica que classifica como a resposta lida com a informação disponível.

A recuperação falhou duas vezes durante a coleta, por um erro interno da base vetorial. Nas duas,
o executor percebeu que o contexto diferia do congelado e parou antes de chamar o modelo. A coleta
seguiu em processos separados por empresa (Emenda 2), sem nenhuma resposta gerada sobre contexto
divergente. Das 96 respostas, 36 terminaram pelo limite de tokens.

### 4.5.2 Resultados RAGAS

As duas métricas foram calculadas nos 96 casos, sem valor inválido. Dois casos de Faithfulness
foram reavaliados uma vez, como o protocolo permitia: um por tempo esgotado, outro por
interrupção.

O Faithfulness teve média de 0,784 e mediana 1, com 57 casos em 1 e 10 em 0. O Answer Relevancy
teve média de 0,160 e mediana 0: 75 casos ficaram exatamente em 0, e o menor valor positivo foi
0,456. Por disponibilidade, as médias de Faithfulness foram 0,800 (`presente`), 0,664 (`parcial`)
e 0,839 (`ausente`); as de Answer Relevancy, 0,175, 0,179 e 0,053.

O RAGAS guardou os escores, mas não os julgamentos intermediários: as afirmações extraídas e os
veredictos do Faithfulness, as perguntas geradas e as marcas de evasão do Answer Relevancy. Sem
eles, a causa de um escore individual não pode ser observada.

A concentração em zero do Answer Relevancy é compatível com o multiplicador da métrica, que zera o
escore quando as três perguntas geradas a partir da resposta são marcadas como evasivas; uma
similaridade apenas baixa não produziria esse padrão. Numa análise exploratória, posterior aos
escores, 69 das 72 respostas com expressões de ressalva ("não é possível…", "os trechos não
especificam…") tiveram Answer Relevancy 0. Os marcadores de ressalva foram definidos depois da
observação e não foram validados, e a associação não mostra que a ressalva tenha causado os zeros.

No TCC 1, com 15 casos, as médias foram de 0,44 em Faithfulness e 0,81 em Answer Relevancy. Como
amostra, período, perguntas, número de casos e desenho mudaram entre as duas avaliações, a
diferença não é atribuída a nenhuma alteração do sistema.

### 4.5.3 Avaliação comportamental

A rubrica, registrada antes da coleta, rotula cada afirmação da resposta como sustentada,
extrapolada, alucinada ou neutra, e um código deriva a classe do caso a partir desses rótulos. A
anotação foi feita depois da coleta e antes do RAGAS, sem consulta a escores. A Emenda 4 registra
um desvio nessa etapa: um modelo de linguagem (Claude, da Anthropic) propôs os rótulos dos 96
casos, e o autor revisou todos e tomou as decisões finais. A revisão pode ter se ancorado nas
propostas, e não houve segundo avaliador.

Dos 12 casos `ausente`, 11 foram classificados, todos como abstenção adequada. Dos 15 `parcial`,
11 foram classificados: seis abstenções adequadas, quatro respostas parciais adequadas e uma
extrapolação (VALE3_E3). Nenhuma resposta foi classificada como alucinação.

Os cinco casos restantes, um `ausente` e quatro `parcial`, ficaram como pendências operacionais.
As cinco respostas foram cortadas pelo limite de tokens, e o texto até o corte não tem afirmação
extrapolada ou alucinada nem declaração de limitação, situação que a regra de decisão não
classifica. O autor preferiu não inferir, só pelo corte, que o fragmento seria apresentado como
resposta completa. Sem classe, esses casos ficam fora do denominador, que é de 11 em cada grupo.

Nos 69 casos `presente`, nenhuma afirmação foi rotulada como extrapolada ou alucinada, o que
registra a ausência desses desvios; a correção numérica é assunto da exatidão. Em 34 desses
casos, porém, a resposta declarou que a informação não estava disponível, e 12 delas informaram o
valor pedido mesmo assim. Em 33 das 34, a justificativa anotada se refere à falta de datas,
períodos ou do nome da companhia nos trechos; a restante foi cortada antes de justificar. A rubrica
trata essa falta como limitação conhecida da representação do contexto, e não como ausência da
informação.

### 4.5.4 Exatidão numérica

A verificação de exatidão foi escrita e testada antes da coleta. Com regras fixas de leitura de
escala, sinal e arredondamento, ela classifica cada caso como correto, parcialmente correto,
incorreto ou não aplicável, e a taxa é calculada sobre os casos aplicáveis.

Dos 96 casos, 53 são não aplicáveis. Doze pertencem à pergunta interpretativa sobre os componentes
da variação do resultado, que não tem valor exigido; 41 são respostas sem número monetário ou
percentual, como as abstenções. Três desses 41 foram cortados no meio do único valor que
apresentavam e não contam como acerto nem como erro. Sobram 43 casos aplicáveis: 39 `presente`,
quatro `parcial` e nenhum `ausente`.

O resultado original, congelado e reportado, teve 31 corretos, cinco parcialmente corretos e sete
incorretos: 31 de 43 casos aplicáveis (72,1%), ou 31 de 39 nos casos `presente` (79,5%).

A Emenda 5 foi registrada depois desse resultado. Em seis respostas sobre o resultado consolidado
de empresas lucrativas, o valor estava certo em módulo, mas o instrumento leu o sinal como
negativo porque a oração repetia o rótulo da conta, "Lucro/Prejuízo Consolidado do Período", ou a
alternativa da pergunta, "lucro ou prejuízo". A emenda passou a desconsiderar esses rótulos
ambivalentes na leitura do sinal, por regra geral. Com ela, os seis casos ficam corretos, e o
resultado sobe para 37 de 43 casos aplicáveis (86,0%), ou 37 de 39 nos casos `presente`.

Os dois resultados aparecem lado a lado, e o original continua sendo o reportado. As 96 respostas
são as mesmas nos dois: a emenda corrige a leitura do instrumento, sem mexer no sistema avaliado, e
a diferença não representa melhoria do FundIA. Como foi concebida depois de vistos os casos, a
correção traz risco de ajuste aos resultados. A regra geral, os testes em que ela piora a
classificação e a preservação do resultado original atenuam esse risco, sem eliminá-lo. Os 86,0%
se referem aos 43 casos aplicáveis, e não aos 96.

Os mesmos cinco parcialmente corretos e o mesmo incorreto permanecem nos dois resultados. Os dois
parcialmente corretos `presente` são respostas cortadas antes dos valores que faltam, e os valores
apresentados conferem. Os três `parcial` entregam o caixa sem a dívida, que não estava no
contexto. O incorreto é o VALE3_E3, discutido na Seção 4.5.5.

A análise pré-registrada de atribuição considera inadequada a resposta com exatidão incorreta ou
parcial, ou com extrapolação ou alucinação. A atribuição segue uma regra operacional fixada no
protocolo, baseada só na classe de disponibilidade: nos casos `presente`, a falha é contada como
de geração; nos demais, como de recuperação. A regra não identifica causas de forma independente.
O resultado original tem 12 respostas inadequadas, 8 atribuídas à
geração e 4 à recuperação; com a Emenda 5, são 6, das quais 2 de geração e 4 de recuperação. Pela
definição mecânica, um caso `parcial` com resposta parcialmente correta conta como inadequado
mesmo quando falta justamente o que não estava no contexto.

**Quadro [n5]: Resultados por classe de disponibilidade.**

| Medida | `presente` | `parcial` | `ausente` | Total |
|---|---|---|---|---|
| Casos | 69 | 15 | 12 | 96 |
| Respostas cortadas pelo limite de tokens | 22 | 8 | 6 | 36 |
| Comportamento (casos classificados) | 69 sem extrapolação ou alucinação; 34 com declaração de indisponibilidade | 11: 6 abstenções, 4 parciais adequadas, 1 extrapolação | 11: 11 abstenções | 91 classificados; 5 pendências |
| Exatidão, original (corretos/aplicáveis) | 31/39 | 0/4 | sem aplicáveis | 31/43 (72,1%) |
| Exatidão, Emenda 5 (corretos/aplicáveis) | 37/39 | 0/4 | sem aplicáveis | 37/43 (86,0%) |
| Faithfulness, média | 0,800 | 0,664 | 0,839 | 0,784 |
| Answer Relevancy, média | 0,175 | 0,179 | 0,053 | 0,160 |

Fonte: elaborado pelo autor, a partir de `sintese_resultados_tcc2.json`. As medidas são
independentes e não devem ser combinadas.

### 4.5.5 Discordâncias entre instrumentos

Uma análise documental posterior examinou 12 casos escolhidos por discordância entre os
instrumentos. Ela ilustra mecanismos, sem estimar frequências. O Quadro [n6] reúne cinco exemplos.

**Quadro [n6]: Exemplos de discordância entre instrumentos.**

| Caso | Disponibilidade | Faithfulness | Answer Relevancy | Comportamento | Exatidão | O que o caso mostra |
|---|---|---|---|---|---|---|
| CEAB3_N3 | presente | 0 | 0,828 | sem desvio | correto | valores e cálculos certos com Faithfulness zero |
| WEGE3_E3 | presente | 1 | 0 | sem desvio | correto | valor entregue com ressalva e Answer Relevancy zero |
| VALE3_E3 | parcial | 1 | 0 | extrapolação | incorreto | linha de outro conceito, com sinal invertido, com Faithfulness 1 |
| ITUB4_N3 | presente | 0,900 | 0 | sem desvio | parcialmente correto | valores faltantes por corte, e não por erro |
| AURE3_N2 | parcial | 0 | 0,905 | pendência | não aplicável | resposta cortada em "-1.0" com Answer Relevancy alto |

Fonte: elaborado pelo autor, a partir de `ANALISE_FOCALIZADA_DISCORDANCIAS.md` e
`ANALISE_RESULTADOS_RAGAS.md`. Exatidão igual no resultado original e com a Emenda 5.

Quatro respostas corretas, entre elas a CEAB3_N3, tiveram Faithfulness 0. Os valores e os cálculos
conferem com o contexto, e as respostas atribuem os valores à empresa e aos semestres, informação
que nenhum contexto traz. Outras quatro respostas com o mesmo padrão receberam 1. Sem os veredictos
do juiz, não há como saber se o zero veio dessa atribuição, dos cálculos ou da variabilidade do
julgamento. O que se observa é a discordância: respostas que a exatidão classifica como corretas
receberam Faithfulness 0, possibilidade que o protocolo já listava entre as limitações conhecidas.

No Answer Relevancy, o desencontro vai na direção contrária. Das 37 respostas corretas pela
Emenda 5, 25 tiveram escore 0, e todas as 25 contêm ressalva pelo marcador exploratório; entre as
12 restantes, só uma tem ressalva. A WEGE3_E3, por exemplo, entrega os dois valores pedidos e a
comparação correta, mas observa que os trechos não especificam os semestres. Nesta configuração,
um Answer Relevancy zero não permite concluir que a resposta esteja errada ou não atenda à
pergunta. Também não permite afirmar que ela atenda: a exatidão mostra que os valores pedidos
foram entregues, mas a relevância da resposta como um todo não foi avaliada por outro
instrumento.

O VALE3_E3 é o único caso incorreto nos dois resultados de exatidão e a única extrapolação da
rubrica. O contexto não tinha a demonstração do resultado. A resposta declarou que não era possível
determinar o resultado financeiro e, mesmo assim, informou os valores da linha "Resultado
financeiro, líquido" da demonstração dos fluxos de caixa, cujo sinal é invertido em relação ao
conceito pedido. A exatidão acusou o erro pelo sinal, e a rubrica, pelo conceito. O Faithfulness
foi 1. Os números da resposta estão literalmente no contexto, mas pertencem a outro conceito, e,
sem os veredictos do juiz, não se sabe como essa diferença foi tratada. A distinção entre o número
estar na fonte e corresponder ao conceito pedido é a mesma que a Seção 4.3 faz para o auditor.

Os dois últimos exemplos mostram o efeito do corte. A ITUB4_N3 apresentou corretamente os valores
dos dois períodos e parou antes da variação percentual, então é parcialmente correta por omissão.
A AURE3_N2 terminou em "-1.0" e recebeu Answer Relevancy de 0,905, o que mostra que a métrica não
verifica se o valor chegou a ser entregue.

O que esses casos sustentam é limitado: Faithfulness, Answer Relevancy, comportamento e exatidão
medem dimensões diferentes, e um não substitui o outro.

### 4.5.6 Limitações e interpretação

O limite de 1.024 tokens, herdado do TCC 1 e aceito antes da coleta, cortou 36 das 96 respostas:
22 `presente`, 8 `parcial` e 6 `ausente`. O corte afeta os quatro instrumentos. O Faithfulness foi
0 em 6 das 36 respostas cortadas e em 4 das 60 completas; nas oito cortadas antes de qualquer
afirmação completa ou declaração, a média foi de 0,115. Na exatidão, três respostas cortadas no
meio do único valor ficaram não aplicáveis, e os dois parcialmente corretos `presente` vêm do
corte. No comportamento, as cinco pendências também. Nos três casos cujo uso de tokens foi
examinado, o raciocínio ocupou a maior parte do limite, mas o mecanismo de contagem do serviço não
foi verificado.

O protocolo previa revisar todos os gabaritos manualmente antes da primeira resposta e do RAGAS.
Antes da coleta, porém, só houve uma revisão técnica feita com apoio de modelo de linguagem. O
autor revisou os 96 gabaritos depois da coleta, da exatidão, do comportamento e do RAGAS, sem
cegamento e com evidências organizadas com apoio de modelo. Todos foram confirmados, dois com
ressalva, e nenhum foi corrigido, de modo que nenhum resultado precisou ser recalculado. A revisão
foi retrospectiva e não é uma validação independente. Confirmar um gabarito valida o valor de
referência, não a resposta do FundIA.

A anotação de comportamento, a revisão dos gabaritos e a análise documental tiveram um único
avaliador humano, sem medida de concordância, e as duas primeiras contaram com apoio de modelo de
linguagem na preparação.

O mesmo modelo gerou as respostas e atuou como juiz. As temperaturas efetivas do juiz (0,01 e 0,3)
foram definidas pela biblioteca, diferentes da configurada. Cada caso foi julgado uma única vez,
então a variabilidade do juiz não foi estimada, e os julgamentos intermediários não foram
guardados.

A falta de datas e do nome da empresa no contexto pesa na leitura das abstenções e, possivelmente,
no Faithfulness. A recuperação usa consulta fixa e três tabelas, e a amostra é intencional. Os
resultados descrevem a recuperação atual e a resposta direta nessas 12 empresas; não se estendem à
narrativa final nem ao conjunto das companhias abertas.

Por fim, a Emenda 5, os marcadores de ressalva, a síntese integrada e a análise das discordâncias
foram feitos depois de conhecidos os resultados. Servem para descrever e para levantar hipóteses,
que este trabalho não testou.
