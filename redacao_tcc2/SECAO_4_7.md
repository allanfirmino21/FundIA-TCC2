<!-- Versão aprovada da Seção 4.7 do TCC 2 (passo 6G). Texto de trabalho em Markdown, a ser
convertido para LaTeX na montagem final. Fontes, ressalvas, pendências e limitações a retomar:
FONTES_RESSALVAS_4_7.md. -->

## 4.7 Ameaças à validade

Esta seção reúne, em quatro tipos, as ameaças à validade dos resultados das Seções 4.1 a 4.6. Elas
delimitam o alcance dos resultados. Os resultados desfavoráveis continuam valendo como foram
relatados, e nenhuma ameaça é usada para reinterpretá-los.

### 4.7.1 Validade de construção

A qualidade que se pretende avaliar numa análise financeira inclui números certos, atribuídos aos
conceitos, períodos e bases corretos, e uma interpretação que proceda. Nenhum instrumento usado mede
isso diretamente; cada um alcança uma parte.

O auditor procura, para cada número citado na narrativa, uma correspondência numérica entre os fatos
do documento e das métricas, dentro da tolerância do tipo de valor. Encontrar essa correspondência
não garante que o número tenha a procedência contábil correta. A versão 1.0 verifica existência,
sinal e direção, e a 2.0 acrescenta o conceito de valores monetários com rótulo reconhecido pelo
léxico. Ficam de fora o período, a base contábil, o conceito de percentuais e razões e a
interpretação. Os 30,8% de falso positivo do TCC 1 descrevem coincidência acidental num experimento
sintético com a versão 1.0, e não uma taxa de erro em narrativas reais. A taxa da versão 2.0 não foi
medida.

O Faithfulness mede, segundo um juiz automático, se as afirmações da resposta podem ser inferidas do
texto do contexto; o Answer Relevancy, a proximidade entre a pergunta e perguntas geradas a partir
da resposta. Nenhuma das duas métricas compara a resposta com uma fonte externa, e ambas discordaram
da exatidão nos dois sentidos. Como os julgamentos intermediários não foram guardados, não é
possível reconstruir o que cada escore mediu em cada caso.

A exatidão numérica confere só os valores exigidos pelo gabarito, com regras fixas de leitura. Ela
não avalia explicações nem julga números não exigidos, e lê o sinal no nível da oração, o que
produziu o problema corrigido pela Emenda 5. A rubrica de comportamento mede a sustentação de cada
afirmação no contexto. Não haver resposta classificada como alucinação significa que a anotação não
rotulou afirmações desse tipo; não significa que as respostas estejam livres de erro, já que a
rubrica não compara com o gabarito e a exatidão encontrou valores incorretos.

A validação manual é o instrumento mais próximo da qualidade pretendida, mas não teve protocolo
registrado antes da leitura nem segundo avaliador. Os tipos de achado (numérico, conceitual, causal,
completude e redação) foram definidos nos próprios relatórios da validação.

### 4.7.2 Validade interna

As correções do FundIA foram motivadas por achados na WEGE3, na BBAS3 e na ZAMP3 e reavaliadas
nessas mesmas empresas. As regras são gerais, mas, nas demais companhias do ITR, só se verificaram
propriedades delas, como quantas tinham a estrutura afetada por uma correção ou em quantas a
decomposição do resultado fechava. O efeito das correções sobre as narrativas foi observado apenas
nas três empresas da validação manual, as mesmas em que os erros apareceram. Do mesmo modo, o léxico
do auditor 2.0 foi criado depois do quinto achado, e seus testes foram escritos conhecendo os casos
da validação.

A leitura manual, a anotação de comportamento, a revisão dos gabaritos e as análises documentais
tiveram um único avaliador humano. Na anotação de comportamento, um modelo de linguagem propôs os
rótulos e o autor os revisou (Emenda 4); na revisão dos gabaritos, as evidências foram organizadas
com apoio de modelo. Nos dois casos há risco de ancoragem nas propostas. A revisão dos gabaritos,
além disso, foi feita sem cegamento, depois de conhecidos os resultados de exatidão e do RAGAS.

Essa revisão estava prevista no protocolo para antes da primeira resposta e do RAGAS, e ocorreu
depois de todas as avaliações. A confirmação dos 96 gabaritos, sem correções, não equivale à revisão
prévia. Ela não cumpriu a função preventiva prevista e pode refletir a falta de independência entre
a construção dos gabaritos e a organização das evidências da revisão. O desvio está registrado em
adendo metodológico, mas ainda não como emenda formal ao protocolo.

Algumas decisões foram tomadas depois de conhecidos os resultados. A principal é a Emenda 5,
concebida depois de observado o resultado da exatidão; por isso o resultado primário continua sendo
o original, 31 de 43 casos aplicáveis (72,1%), e os 86,0% da Emenda 5 são análise complementar.
Também vieram depois dos resultados os marcadores de ressalva do Answer Relevancy, a síntese
integrada, a análise focalizada das discordâncias e a recontagem das justificativas de abstenção. No
Flash × Pro, a base da diferença relativa de cobertura e a seleção das linhas duplicadas foram
decididas depois da coleta. A análise das 256 seleções mostra que o veredito não depende dessa
escolha, mas o desvio de procedimento não recebeu emenda ao pré-registro.

O limite de 1.024 tokens cortou 36 das 96 respostas do RAGAS e afetou as quatro medidas, com escores
de respostas incompletas, valores não apresentados, casos não aplicáveis e cinco pendências sem
classe de comportamento. Não se sabe o que essas respostas diriam sem o corte.

A geração também não é determinística. Na validação manual, a troca entre EBIT e EBITDA e a menção a
indicadores ausentes variaram entre execuções com o mesmo contexto; no Flash × Pro, na seleção
versionada das execuções duplicadas, a variação do Flash na BBAS3 superou a diferença entre os
modelos, relação que aparece em 7 das 16 combinações possíveis. As avaliações usaram uma ou duas
execuções por caso, e o juiz do RAGAS julgou cada caso uma vez.

Há ainda uma execução adicional, de 18/10/2026, posterior às três rodadas da validação manual e
fora de qualquer protocolo (Seção 4.2.5). Com o mesmo documento-fonte e as mesmas métricas da
terceira rodada, ela trouxe problemas de interpretação que não tinham aparecido naquela rodada: a
redução do imposto de renda e da contribuição social apresentada como favorável na BBAS3 e o EBIT
chamado de "EBITDA aproximado" na ZAMP3. É uma observação exploratória, com uma narrativa por
empresa, que não entra em nenhum denominador e não mede frequência. Seu efeito sobre as conclusões
é restritivo: a estabilidade das interpretações entre gerações não foi medida, e o desaparecimento
de um erro numa rodada não basta para afirmar que a correção o eliminou.

Por fim, no RAGAS o Gemini 2.5 Flash gerou as respostas e as julgou, com temperaturas efetivas
definidas pela biblioteca. O risco de autofavorecimento não foi medido.

### 4.7.3 Validade externa

As amostras são intencionais e pequenas: três empresas na validação manual, 12 na avaliação RAGAS e
cinco no Flash × Pro, escolhidas por exercitarem caminhos diferentes do sistema. Os resultados não
estimam o desempenho do FundIA no conjunto das companhias abertas.

Os documentos avaliados também são poucos. A validação manual e o RAGAS usaram o ITR de 30/06/2026,
e o Flash × Pro, o de 31/03/2026; não houve DFP, série histórica nem outros tipos de documento. A
demonstração da Seção 4.1 é da versão do TCC 1, e o Flash × Pro descreve o sistema anterior às
correções. O conteúdo qualitativo dos documentos, como as notas explicativas, não foi incorporado
nem avaliado.

As configurações avaliadas também são restritas. No RAGAS, as respostas diretas foram geradas por um
único modelo, o Gemini 2.5 Flash, com recuperação por consulta fixa e três tabelas e um único limite
de tokens. Na geração de narrativas, a validação manual usou o mesmo modelo, e o Flash × Pro
comparou dois modelos proprietários da mesma família, no sistema anterior às correções. Não houve
teste com modelo de pesos abertos nem com outra estratégia de recuperação.

Não houve, ainda, avaliação com investidores nem teste de uso. Nenhum resultado deste capítulo
indica se a análise é compreensível, útil ou confiável para o leitor a que se destina.

### 4.7.4 Validade de conclusão

As medidas usam denominadores diferentes e não se somam: números citados nas narrativas (141 e 150),
casos aplicáveis da exatidão (43), casos válidos do RAGAS (96) e casos com anotação de comportamento
válida (91: 69 `presente`, registrados sem desvio, e 22 com uma das quatro classes, 11 `parcial` e
11 `ausente`; as cinco pendências ficam fora). A taxa de um instrumento não se compara diretamente
com a de outro.

Os resultados são descritivos. Não houve teste de significância, e as repetições são poucas para
estimar a variabilidade do sistema ou dos juízes. Sem segundo avaliador, também não há medida de
concordância.

No Flash × Pro, o veredito pelos critérios pré-registrados é de não equivalência, e o experimento
não autoriza conclusão além dessa. Ele não mostra que um modelo seja superior. Na seleção
versionada, a diferença de cobertura na BBAS3 ficou dentro da variação observada no próprio Flash,
relação que não se mantém em todas as combinações possíveis das execuções duplicadas.

A comparação entre o TCC 1 e o TCC 2 não permite atribuir causa. Amostra, período, perguntas,
desenho e versão do sistema mudaram entre as duas avaliações, e nenhuma diferença de escore ou de
taxa é atribuída às correções do sistema.

Nada disso anula os resultados desfavoráveis. A conformidade de 100% com erros na rodada inicial, os
erros de causalidade com números corretos, a não equivalência entre Flash e Pro, o resultado
original de 31 de 43 na exatidão, as 34 abstenções em casos com a informação presente e os 36
truncamentos continuam sendo resultados deste trabalho.
