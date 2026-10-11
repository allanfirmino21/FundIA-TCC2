<!-- Versão aprovada da Seção 4.3 do TCC 2 (passo 6C). Texto de trabalho em Markdown, a ser
convertido para LaTeX na montagem final. Numeração provisória: Quadro [n3]. O Quadro [n3] compara
as versões do auditor; na montagem, evitar duplicação com o quadro de fronteira de escopo da
Seção 3.4 (Quadro 7 do TCC 1). Fontes e ressalvas: FONTES_RESSALVAS_4_3.md. -->

## 4.3 Avaliação do auditor automático

A Seção 4.2 mostrou, em narrativas concretas, o que o auditor deixou passar e o que acusou sem
motivo. Esta seção examina o instrumento: o que cada versão verifica pelas regras implementadas,
o que os experimentos e testes preservados permitem observar e onde ficam os limites.

A leitura se apoia em três níveis de correção de uma narrativa:
- procedência numérica: o valor citado existe na fonte ou nas métricas, dentro da tolerância do
  seu tipo, com sinal e direção coerentes;
- associação conceitual: o valor pertence ao conceito, ao período e à base contábil a que o texto
  o atribui;
- interpretação financeira ou causal: as relações e os juízos construídos com valores corretos
  procedem.

A versão 1.0 do auditor cobre o primeiro nível. A versão 2.0 cobre parte do segundo. Nenhuma
cobre o terceiro (Quadro [n3]).

**Quadro [n3]: Escopo das duas versões do auditor.**

| Verificação | Versão 1.0 | Versão 2.0 |
|---|---|---|
| Existência do valor na fonte ou nas métricas, com tolerância por tipo | sim | sim |
| Sinal e direção do verbo | sim | sim |
| Conceito de valores monetários com rótulo identificável no léxico | não | sim |
| Conceito de percentuais e razões | não | não |
| Período (valor anterior citado como atual) | não | não |
| Base contábil (individual citado como consolidado) | não | não |
| Causalidade, completude e juízos de valor | não | não |

Fonte: elaborado pelo autor, a partir de `modulos/auditoria.py` e
`tests/test_auditoria_conceito.py`.

### 4.3.1 Versão 1.0: procedência numérica

Para cada número citado, a versão 1.0 procura correspondência num conjunto de fatos formado pelo
documento da CVM e pelas métricas calculadas, com a tolerância do tipo de valor (Seção 3.4).
Também confere o sinal e a direção do verbo, distinguindo lucro de prejuízo e crescimento de
queda. A trilha registra a origem do fato encontrado, por exemplo o campo do EBITDA nas métricas,
mas o auditor não compara essa origem com o rótulo que o texto atribui ao número.

No TCC 1, a fronteira dessa verificação foi medida por um experimento de falso positivo. Valores
sorteados e comprovadamente ausentes de uma base de fatos sintética, com 282 linhas e 576 fatos
monetários, foram submetidos ao auditor em frases sem rótulo de conceito. Foram 20 sementes, com
20 valores por semente e por tipo. Nenhum dos 400 percentuais recebeu o veredito de conforme. Entre
os 400 valores monetários, 123 receberam (30,8%), com variação de 2 a 12 por semente. Um controle
com nove valores legítimos confirmou que todos continuavam aceitos.

O número precisa ser lido no seu desenho. Ele mede a coincidência acidental entre um valor
monetário aleatório e algum dos 576 fatos, dentro da tolerância monetária de 0,5%. É uma situação de pior
caso, construída para expor o limite da verificação de existência. O resultado vale para esse
experimento sintético e não é uma taxa de erro em narrativas reais. Também não mede diretamente a associação entre número e conceito, porque as
frases do teste não atribuem conceito algum. A relação com esse problema é indireta: um valor
aceito por coincidência seria aceito qualquer que fosse o conceito que o texto lhe desse.

O TCC 1 argumentou que valores conferidos contra uma métrica calculada, e não contra o documento
inteiro, estariam menos expostos a essa coincidência. A validação manual acrescentou a
contrapartida: quando a própria métrica está errada, o auditor confirma o erro por construção,
como na liquidez total da WEGE3 (Seção 4.2.2). A rodada inicial daquela validação, com 100% de
conformidade e quatro problemas, é a expressão prática do escopo da versão 1.0.

### 4.3.2 Versão 2.0: verificação do par conceito e valor

A versão 2.0 (`27dfdd5`) foi motivada pelo quinto achado da validação manual. Numa execução
intermediária da ZAMP3, a narrativa atribuiu R$ 289,21 milhões, valor do EBITDA, ao "Resultado
Antes do Resultado Financeiro e dos Tributos", cujo valor era R$ 26,76 milhões. A versão 1.0
marcou o número como conforme, porque ele existia nas métricas. A frase ainda mencionava "EBITDA"
num parêntese explicativo, de modo que uma checagem simples de nome compatível perto do número
também o aceitaria.

A regra implementada usa um léxico fechado e ordenado de conceitos, aplicado da mesma forma à
narrativa e à fonte (nome da conta no documento ou campo das métricas). O conceito reivindicado
pelo texto é o rótulo logo depois do valor ou, na falta dele, o rótulo mais próximo antes do
valor na mesma frase, desconsiderados os parênteses fechados. Quando a fonte tem fatos desse
conceito e nenhum corresponde ao valor, o veredito de conforme passa a divergente, e o motivo
registra os dois conceitos. Quando o conceito não é identificado, ou não tem fato na fonte, o
veredito é o da versão 1.0. A verificação vale só para valores monetários, e cada auditoria
informa a cobertura, isto é, a fração das moedas cujo conceito foi verificado.

Os testes versionados (`tests/test_auditoria_conceito.py`) aplicam frases construídas aos
artefatos reais de duas narrativas intermediárias. Nelas, valores corretos foram trocados entre
conceitos próximos: EBIT e EBITDA na ZAMP3; na WEGE3, dívida bruta com e sem arrendamentos, caixa
e liquidez total, e dívida líquida com e sem arrendamentos. Em cada troca, nos dois sentidos, a
versão 2.0 acusa divergência e a versão 1.0 aceita o mesmo número. A frase real da ZAMP3 também
passa a divergente. Outros dois testes fixam casos que a versão 2.0 continua aceitando: valor do
período anterior apresentado como atual e valor individual apresentado como consolidado.

Esses testes mostram que a regra funciona como foi implementada nos casos construídos. Como foram
escritos conhecendo os casos, não estimam a taxa de detecção em narrativas reais.

Há também uma observação sobre narrativas reais, ainda que pequena. Com a verificação de conceito
desligada, o auditor reproduz exatamente as auditorias congeladas de seis narrativas: a da rodada
inicial e a de uma execução intermediária de cada empresa. Com a verificação ligada, um único
veredito muda nessas seis: o R$ 289,21 milhões da ZAMP3.

O efeito da versão 2.0 sobre os 30,8% do TCC 1 não foi medido. Pela implementação, as frases do
experimento, que não atribuem conceito ao valor, não acionariam a nova regra: sem conceito
identificado, vale o veredito da versão 1.0. Trata-se de uma expectativa técnica derivada do
código, e não de um resultado experimental. O experimento não foi repetido com a versão 2.0, e
não há experimento preservado que a meça com valores aleatórios atribuídos a conceitos.

### 4.3.3 Comportamento nas revalidações

Nas duas revalidações, a versão 2.0 foi aplicada às narrativas produzidas depois das correções
(Quadro [n2]). Na segunda rodada, 65 das 71 moedas tiveram o conceito verificado (91,5%). Todas as
associações verificadas estavam corretas na leitura manual, e as duas divergências acusadas eram
falsos alarmes: um rótulo escrito entre parênteses ("(liquidez total)"), descartado pela regra, e
a palavra "Lucro" no fim do nome da conta de imposto de renda e contribuição social. As seis moedas
não verificadas tinham conceito fora do léxico, valor ou conceito dentro de parêntese, sujeito
distante do número ou um ponto de abreviatura lido como fim de frase.

Na terceira rodada, a cobertura foi de 100 das 106 moedas (34/37, 29/31 e 37/38). As 15
divergências acusadas eram todas falsos alarmes. Uma análise documental adicional dos motivos
registrados nas auditorias congeladas, feita por leitura e sem nova execução, mostra que 11
vieram da verificação de conceito e 4 da verificação de sinal, quando o sinal inferido do texto
não coincidiu com o do fato. Os relatórios agrupam os 15 casos em quatro padrões:
"Lucro" no fim do nome da conta de imposto; sinal inferido de expressões como "variação do lucro
em R$ X"; o parêntese de "Aumento (Redução) de Caixa"; e rótulos entre crases depois do valor.
Nenhum padrão foi corrigido.

Nas narrativas dessas duas rodadas, a leitura manual não identificou nenhuma associação incorreta
entre valor e conceito. A verificação de conceito não tinha, portanto, erro real a detectar, e
produziu 13 falsos alarmes (2 na segunda rodada e 11 na terceira). A ausência de detecções reais
não permite estimar a sensibilidade do auditor: sem erros presentes, não há como saber quantos
ele acusaria. A contagem de falsos alarmes também não se generaliza. O aumento de 2 para 15 falsos alarmes, sem erro novo, acompanhou
uma mudança de redação: as narrativas passaram a citar as parcelas do resultado pelo nome completo
das contas. A frequência depende, assim, da forma do texto, além de vir de três empresas e de uma
execução por empresa.

A consequência prática é que a conformidade reportada não mede a correção em nenhuma das duas
direções. Um veredito conforme não assegura o conceito quando este não foi identificado, nem o
período, nem a base. Um veredito divergente da versão 2.0 não assegura erro e precisa de
inspeção.

### 4.3.4 Alcance e limitações

A versão 2.0 detecta uma classe específica de erro: o valor monetário, com conceito identificável,
atribuído a outro conceito que tem fatos na fonte. Ela não elimina os erros de associação. Ficam
fora dela:
- o conceito de percentuais e razões, que seguem só a verificação de existência;
- o período, já que um valor do período anterior apresentado como atual é aceito;
- a base contábil, já que um valor individual apresentado como consolidado é aceito (o teste
  correspondente usa o resultado financeiro individual da WEGE3, o mesmo da rodada inicial);
- os valores cujo conceito não é identificado pelo léxico, que mantêm a regra da versão 1.0.

Os desvios de período e de base estão fixados em testes como comportamento conhecido. O
léxico é fechado e sensível à redação, o que explica tanto as moedas não cobertas quanto os
falsos alarmes da verificação de conceito.

O terceiro nível fica inteiramente fora do auditor. Ele não verifica causalidade, completude da
explicação, juízos de valor, afirmações sem número nem números escritos por extenso. Os erros de
causalidade da Seção 4.2.4 passaram por ele, e a ZAMP3 da segunda rodada teve conformidade e
cobertura conceitual de 100% com uma atribuição causal errada no resumo.

Por fim, a garantia oferecida pelas duas versões é de correspondência com o que a companhia
declarou à CVM, e não de correção do que foi declarado. O auditor é útil para recusar números sem
procedência e, na versão 2.0, para acusar uma troca de conceito entre valores monetários. Não
substitui a leitura de quem conhece as demonstrações, como mostram os achados da Seção 4.2.
