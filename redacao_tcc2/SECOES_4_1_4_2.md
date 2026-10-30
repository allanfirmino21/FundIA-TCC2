<!-- Versão aprovada das Seções 4.1 e 4.2 do TCC 2 (passo 6B). Texto de trabalho em Markdown,
a ser convertido para LaTeX na montagem final. Numeração de quadros provisória: [n1], [n2].
Nas legendas, o travessão do padrão ABNT será inserido pelo \caption do LaTeX. Fontes,
ressalvas e remissões pendentes: FONTES_RESSALVAS_4_1_4_2.md. -->

# 4 RESULTADOS E DISCUSSÃO

## 4.1 Demonstração do fluxo de análise do FundIA

Esta subseção retoma, de forma condensada, a demonstração apresentada no TCC 1. A execução
corresponde à versão do sistema usada naquela etapa e não foi repetida com a versão atual. Ela é
anterior às correções descritas na Seção 4.2. Também usa a primeira versão do auditor, que
verifica a existência do valor na fonte, o sinal e a direção, mas não a associação entre valor e
conceito. Os números abaixo descrevem, portanto, o FundIA do TCC 1, e não a versão atualizada.

O caso é o da Vale S.A. (VALE3), uma das quinze empresas processadas no TCC 1. A análise usou o
ITR referente a 30 de junho de 2026, com valores acumulados do primeiro semestre do exercício. O
artefato preservado não registra a versão do documento entregue à CVM. Na execução preservada com
a análise completa (Apêndice C), o fluxo passou pelas oito etapas sem erro, com seis seções
extraídas e seis segmentos indexados. A análise apresentou estes valores:
- receita de R$ 101,69 bilhões, 4,6% acima do mesmo período do exercício anterior;
- lucro líquido de R$ 17,24 bilhões, com queda de 15,3%;
- EBITDA aproximado de R$ 33,05 bilhões;
- dívida líquida de R$ 68,19 bilhões.

A trilha de auditoria, reproduzida na Figura 2 e no Apêndice B, registrou 47 números. Quarenta e
seis receberam o veredito de conforme. O restante, o recurso didático "a cada R$ 100", foi
classificado como ignorado, por não constituir afirmação sobre a fonte. Os 46 valores conformes
se distribuem assim (Quadro 8):
- por tipo: 31 monetários, 14 percentuais e um valor em reais sem unidade de escala;
- por proveniência: 31 conferidos contra uma métrica calculada e 15 contra uma rubrica do
  documento oficial.

A análise do Apêndice C vem de outra execução sobre o mesmo documento e cita 42 valores
verificáveis, todos conformes.

A demonstração sustenta a viabilidade do percurso em um caso: do código de negociação à narrativa
acompanhada de trilha de auditoria. Os 46 vereditos conformes significam que cada número citado
foi encontrado na fonte ou nas métricas calculadas, dentro da tolerância do seu tipo. Não
significam que cada número tenha sido atribuído ao conceito correto. O auditor dessa versão não
verificava conceitos, e a análise da VALE3 não passou por revisão manual. A distinção pesa no que
vem a seguir: na validação manual do TCC 2 (Seção 4.2), narrativas com conformidade reportada de
100% continham erros de associação e de cálculo que o auditor não detectou.

## 4.2 Validação manual ampliada

No TCC 1, a validação manual cobriu uma única empresa (WEGE3, 17 de 17 valores conferidos). O
texto daquela etapa registrou o compromisso de estendê-la a pelo menos três empresas de setores
distintos, e esta subseção relata essa extensão. O objeto é a narrativa final produzida pela
função de análise do sistema, isto é, o texto que chega ao investidor. Não é a resposta direta do
modelo, avaliada pelo protocolo RAGAS na Seção 4.5.

### 4.2.1 Seleção das empresas e procedimento

Foram validadas a WEG (WEGE3), o Banco do Brasil (BBAS3) e a Zamp (ZAMP3). A escolha procurou
contemplar os perfis previstos no protocolo do TCC 1, que anunciava ao menos três empresas de
setores distintos, escolhidas entre indústria, varejo e serviços financeiros. O protocolo não
nomeava as empresas, e a escolha específica dessas três não foi registrada formalmente antes da
validação. A correspondência com os perfis (WEGE3 na indústria, BBAS3 nos serviços financeiros e
ZAMP3 no varejo) não se apoia em uma classificação setorial citada. As três empresas reúnem
demonstrações que passam por caminhos diferentes do sistema:
- a WEGE3 tem contas homônimas em níveis distintos do balanço e posição de caixa líquido;
- a BBAS3 é instituição financeira, caso em que EBITDA e dívida líquida não se aplicam;
- a ZAMP3 registra prejuízo nos dois semestres comparados e tem passivos de arrendamento, que
  aparecem num dos achados.

Como a seleção é intencional, ela não permite estimar o comportamento do sistema em outras
companhias.

As três análises usaram o ITR de 30 de junho de 2026 (versão 1) e o Gemini 2.5 Flash na redação.
Cada execução preservou o documento-fonte, identificado por SHA-256, as métricas calculadas, a
narrativa e a trilha de auditoria. A conferência foi uma leitura integral de cada narrativa. Cada
número foi confrontado com o resultado da análise, com as demonstrações resumidas e com a trilha
de auditoria. Os códigos de conta citados foram conferidos no arquivo oficial da CVM, filtrado
pela data de referência e pela versão.

O autor fez a conferência sozinho, sem segundo avaliador. Também não houve a cronometragem do
tempo despendido, que o TCC 1 havia previsto. Cada achado passou pelo mesmo ciclo:
1. identificação do erro;
2. diagnóstico da causa no código;
3. correção;
4. testes de regressão;
5. nova execução;
6. nova leitura manual.

Os resultados estão organizados em três rodadas:
- a validação inicial;
- a revalidação após as correções estruturais;
- a revalidação após a correção da explicação causal.

Houve também execuções intermediárias, preservadas no repositório. Uma delas originou o quinto
achado, descrito na Seção 4.2.3.

### 4.2.2 Validação inicial: conformidade integral e quatro erros

Na rodada inicial, o auditor reportou 100% de conformidade nas três empresas: 35 de 35 números na
WEGE3, 30 de 30 na BBAS3 e 40 de 40 na ZAMP3. Mesmo assim, a leitura manual encontrou quatro
problemas (Quadro [n1]). Em três deles, os números envolvidos tinham sido marcados como
conformes. No quarto, da BBAS3, a narrativa declarou um dado indisponível sem citar valor, de
modo que não havia número a auditar. Nenhum dos problemas veio de erro de extração: nas contas e
nos valores conferidos durante a validação, o documento obtido da CVM não apresentou erro nem
omissão, e os valores citados existiam na fonte ou nas métricas. A conferência não abrangeu o
documento inteiro.

Dois achados surgiram na etapa determinística de métricas, mas são de tipos diferentes.
- **WEGE3: erro de cálculo.** A conta "Aplicações Financeiras" (1.01.01.02), que já fazia parte
  do caixa e equivalentes, foi selecionada pelo nome e somada a ele no cálculo da liquidez total.
  O resultado foi R$ 13,23 bilhões, quando a regra do sistema daria R$ 8,80 bilhões. O erro
  passou para a dívida líquida: −R$ 8,16 bilhões em vez de −R$ 3,73 bilhões.
- **BBAS3: falha de identificação da conta.** A conta 2.02.02 estava na fonte, mas a comparação
  de nomes era exata, e o sistema procurava o nome no singular, enquanto a CVM o registra no
  plural. A captação no mercado aberto ficou indisponível. Nenhum valor errado foi calculado; a
  métrica simplesmente não foi obtida.

Os outros dois são problemas de interpretação financeira na redação, provocados pelo contexto
que chegava ao modelo.
- **WEGE3.** O "resultado com juros" citado (R$ 3,92 milhões e R$ 10,55 milhões) era o resultado
  financeiro da demonstração individual, inserido numa análise consolidada.
- **ZAMP3.** Uma linha de ajuste da demonstração dos fluxos de caixa, referente a juros e
  variações sobre passivos de arrendamento, apareceu como "receitas e despesas com juros". A
  narrativa a usou para explicar a piora do resultado.

Nos dois casos, o canal narrativo da recuperação completava o contexto com tabelas escolhidas
sem filtro de base contábil. A demonstração do resultado consolidada não chegou ao modelo em
nenhuma das três empresas.

**Quadro [n1]: Achados da validação manual inicial e correções adotadas.**

| Empresa | Achado (número citado) | Natureza | Causa identificada | Correção (commit) |
|---|---|---|---|---|
| WEGE3 | Liquidez total de R$ 13,23 bi; dívida líquida de −R$ 8,16 bi | Erro de cálculo na etapa determinística (dupla contagem) | Conta homônima selecionada pelo nome (1.01.01.02, componente do caixa) | Seleção pela hierarquia do código da conta (`53ce987`) |
| WEGE3 | "Resultado com juros" de R$ 3,92 mi → R$ 10,55 mi | Associação conceitual inadequada (base individual numa análise consolidada) | Canal narrativo sem filtro de base | Base contábil única na recuperação (`873e013`); canal narrativo restrito ao cabeçalho (`cea3018`) |
| BBAS3 | Captação no mercado aberto "não disponível" | Falha de identificação da conta na etapa determinística (métrica não obtida) | Nome buscado no singular; a CVM usa três grafias | Busca por nome normalizado (`6096ce4`) |
| ZAMP3 | Ajuste da DFC apresentado como "receitas e despesas com juros" | Associação conceitual inadequada e conclusão causal sem suporte na conta citada | DFC como única tabela do contexto narrativo; rótulo imposto pela instrução | Canal narrativo restrito ao cabeçalho e resumo das demonstrações (`cea3018`); regras da instrução (`0b05768`) |

Fonte: elaborado pelo autor, a partir de `RELATORIO_validacao_manual.md` e
`RELATORIO_validacao_manual_final.md`.

A conformidade integral da rodada inicial expõe o limite do auditor. Os quatro problemas
passaram por razões que decorrem do escopo do instrumento:
- a liquidez da WEGE3 foi conferida contra a própria métrica calculada, de modo que um erro de
  cálculo é confirmado por construção;
- nos dois casos de associação conceitual, o valor existia em alguma seção do documento, e o
  auditor não distinguia base, demonstração nem conta;
- a métrica não obtida da BBAS3 não gerou número na narrativa, e o auditor examina apenas os
  números citados.

A taxa de conformidade mediu a procedência numérica dos valores citados. Não mediu a correção
deles em relação ao que a frase afirmava.

### 4.2.3 Correções e revalidação

Cada achado foi tratado por uma regra geral, sem exceção por empresa (Quadro [n1]):
- as contas passaram a ser selecionadas pela posição no plano de contas da CVM;
- a recuperação passou a usar uma única base contábil;
- o canal narrativo deixou de receber tabelas, substituídas por um resumo de primeiro nível das
  demonstrações;
- a instrução de redação ganhou regras sobre resultado financeiro e sobre campos indisponíveis.

Duas correções tiveram outra origem.
- A identificação de instituições financeiras passou a depender só da receita de intermediação
  (`cb73bf6`). O motivo foi a constatação de que duas companhias (CSU Digital e Rodobens) eram
  classificadas como banco.
- O auditor ganhou a verificação do par conceito e valor em valores monetários (`27dfdd5`),
  motivada por um quinto achado, descrito adiante.

O efeito das correções foi verificado nas três empresas, não numa amostra maior. Para algumas
regras, o repositório registra quantas companhias do ITR de 30/06/2026 tinham a estrutura
afetada. Por exemplo, 59 de 412 companhias consolidadas recebiam a demonstração do resultado
individual no canal narrativo. Essas contagens medem o alcance das regras. Não medem o efeito das
correções sobre as narrativas dessas companhias, que não foram examinadas.

A revalidação rodou as três empresas com o código corrigido, sobre o mesmo documento-fonte (com
SHA-256 idêntico), e repetiu a leitura manual integral. Os quatro achados originais não se
repetiram, e os valores corretos apareceram nas narrativas:
- liquidez total de R$ 8,80 bilhões e dívida líquida de −R$ 3,73 bilhões na WEGE3;
- resultado financeiro consolidado na WEGE3 e na ZAMP3;
- captação no mercado aberto de R$ 845,41 bilhões, com variação de 16,3%, na BBAS3.

A seção de limitações da BBAS3 também deixou de citar indicadores bancários ausentes da fonte.
Como o texto que originava essa citação continua no contexto, não há garantia estrutural de que
ela não volte.

O quinto achado veio de uma execução intermediária da ZAMP3. A narrativa atribuiu R$ 289,21
milhões, valor do EBITDA, ao "resultado antes do resultado financeiro e dos tributos", que era de
R$ 26,76 milhões. O auditor da primeira versão marcou o número como conforme. Com a verificação
de conceito, o caso passa a ser classificado como divergente. A verificação não impede que o
modelo repita a troca, que não ocorreu na revalidação (sobre uma execução posterior, ver a Seção
4.2.5). O número existia na fonte, mas não
correspondia ao conceito a que o texto o atribuía. Houve coincidência numérica, e não correção
conceitual.

O Quadro [n2] reúne os números das três rodadas. A conformidade reportada é a medida do auditor;
as demais linhas vêm da leitura manual.

**Quadro [n2]: Auditoria automática e revisão manual nas três rodadas de validação.**

| Rodada | Medida | WEGE3 | BBAS3 | ZAMP3 |
|---|---|---|---|---|
| Inicial (`183e69f`) | Conformidade reportada pelo auditor (versão 1) | 35/35 (100%) | 30/30 (100%) | 40/40 (100%) |
| | Achados na revisão manual | 2 | 1 | 1 |
| Após correções estruturais (`e4d96e1`) | Conformidade reportada pelo auditor (versão 2) | 49/50 (98,0%) | 43/44 (97,7%) | 47/47 (100%) |
| | Divergências reportadas que eram falso alarme | 1 de 1 | 1 de 1 | nenhuma divergência reportada |
| | Números corretos na revisão manual | 50/50 | 44/44 | 47/47 |
| | Moedas com conceito verificado pelo auditor | 22/24 | 17/21 | 26/26 |
| Após correção causal (`269f3f1`) | Conformidade reportada pelo auditor (versão 2) | 43/50 (86,0%) | 43/48 (89,6%) | 49/52 (94,2%) |
| | Divergências reportadas que eram falso alarme | 7 de 7 | 5 de 5 | 3 de 3 |
| | Números corretos na revisão manual | 50/50 | 48/48 | 52/52 |

Fonte: elaborado pelo autor, a partir de `RELATORIO_validacao_manual.md`,
`RELATORIO_validacao_manual_final.md` e `RELATORIO_correcao_causalidade.md`. Uma execução do
modelo por empresa em cada rodada.

O quadro mostra dois movimentos que não devem ser confundidos.
- **Revisão manual.** Nas rodadas posteriores às correções, a leitura manual não encontrou número
  divergente da fonte nem valor atribuído à conta errada: 141 de 141 números na segunda rodada e
  150 de 150 na terceira.
- **Conformidade reportada.** A medida do auditor caiu na terceira rodada, sem que a leitura
  manual encontrasse erro novo. As narrativas passaram a citar as parcelas do resultado pelo nome completo das contas,
  formato em que o auditor gera falsos alarmes.

Os quinze falsos alarmes da terceira rodada seguem quatro padrões documentados. Num deles, a
palavra "Lucro" no fim do nome da conta de imposto de renda e contribuição social é lida como
lucro líquido. Pelos motivos registrados nas auditorias congeladas, 11 dos 15 vêm da verificação
de conceito e 4 da verificação de sinal (Seção 4.3.3). Nas três narrativas dessa rodada, portanto, a conformidade reportada ficou abaixo
da observada na leitura manual. Esse resultado vale para as execuções examinadas e não basta para
afirmar que o auditor subestime a conformidade em outras narrativas; nelas, os vereditos
divergentes continuam exigindo inspeção manual.

### 4.2.4 Erros de interpretação e de causalidade

A revalidação após as correções estruturais encontrou números corretos acompanhados de
explicações erradas.
- **BBAS3.** A queda do lucro foi atribuída ao aumento das despesas de intermediação e à redução
  do caixa operacional, embora o resultado antes dos tributos tivesse crescido. A mesma narrativa
  tratou a redução do imposto de renda e da contribuição social como favorável ("mesmo com a
  diminuição dos impostos"). Essa linha, porém, foi positiva nos dois períodos e, por isso, se
  soma ao resultado antes dos tributos. Na decomposição da variação do lucro, a redução dessa
  parcela (−R$ 2,48 bilhões) superou o aumento do resultado antes dos tributos (+R$ 1,08
  bilhão), e é essa composição que explica aritmeticamente a queda do lucro.
- **ZAMP3.** A piora do prejuízo foi atribuída também às despesas operacionais, embora o
  resultado operacional tivesse melhorado.
- **WEGE3.** A passagem do fluxo de financiamento para positivo foi chamada de "melhora", quando
  indica entrada líquida de recursos nas atividades de financiamento, o que por si só não
  constitui melhora.

Esses erros não são numéricos nem de associação entre valor e conta, e o auditor não os detecta
por construção. A ZAMP3 da segunda rodada teve 100% de conformidade e 100% de cobertura
conceitual. Ainda assim, o resumo trazia uma atribuição causal errada.

Para tratar essa classe de erro, a explicação da variação do resultado passou a se apoiar numa
decomposição calculada em código: a ponte entre os subtotais da demonstração do resultado
(`269f3f1`). A decomposição fecha aritmeticamente em 626 das 629 companhias do ITR de 30/06/2026,
e o próprio cálculo declara as três exceções. Esse fechamento atesta a consistência da
decomposição, não a qualidade das narrativas que a usam. As 412 companhias consolidadas da
Seção 4.2.3 vêm do mesmo ITR, mas os registros não documentam como foram contadas, e por isso não
se pode afirmar que formem um subconjunto destas 629.

Na terceira rodada, a variação do resultado foi explicada pelas parcelas da decomposição, com o
efeito de cada uma respeitado. Isso valeu para as três empresas, inclusive no resumo. Restaram
desvios qualitativos:
- **BBAS3.** A narrativa ainda destacou a queda do caixa operacional entre os pontos de atenção e
  no resumo pela direção da variação, contra a regra da instrução. Também não explicou que a linha
  de imposto de renda e contribuição social, por ser positiva, se soma ao resultado, embora tenha
  apresentado corretamente o efeito aritmético de sua redução.
- **ZAMP3.** Permaneceram a dupla negação ("prejuízo de −R$ 154,68 milhões") e a menção a
  compromissos "de longo prazo" sem sustentação nos dados.
- **WEGE3.** O EBITDA não foi citado.

### 4.2.5 Alcance e limitações

Para as três empresas e as execuções examinadas, a validação sustenta o seguinte:
- depois das correções, os números citados nas narrativas conferem com a fonte e com as
  métricas, e a leitura manual não identificou associação a conta errada;
- uma conformidade reportada de 100% não assegura a correção conceitual nem causal da narrativa,
  como mostraram a rodada inicial e a ZAMP3 da segunda rodada;
- os erros de interpretação financeira e de causalidade formam uma classe à parte, fora do
  alcance da auditoria automática.

Na terceira rodada, a única execução da validação depois da decomposição do resultado, o erro
central dessa classe não se repetiu nas três empresas, mas restaram desvios qualitativos. A
eficácia da correção em outras companhias e em execuções repetidas não foi medida.

Depois das três rodadas, uma execução adicional, feita em 18/10/2026 durante uma auditoria do
sistema e fora do procedimento de validação, gerou novas narrativas para as três empresas. Ela
usou o mesmo documento-fonte, com SHA-256 idêntico, e produziu métricas idênticas às da terceira
rodada. O código diferia do daquela rodada só na deduplicação de arrendamentos (`777b256`); os
módulos de redação e de auditoria eram os mesmos. As narrativas dessa execução não passaram pela
leitura manual integral das rodadas, mas a conferência de trechos identificou dois problemas de
interpretação financeira, ambos com valores que correspondem às métricas calculadas:
- **BBAS3.** A seção de pontos positivos afirmou que a redução de 40,5% do imposto de renda e da
  contribuição social "contribuiu para o resultado final", embora a própria narrativa registrasse
  que essa linha reduziu o resultado em R$ 2,48 bilhões. É a leitura favorável já vista na segunda
  rodada (Seção 4.2.4).
- **ZAMP3.** O resultado antes do resultado financeiro e dos tributos, de R$ 26,76 milhões, foi
  descrito entre parênteses como "EBITDA aproximado". O auditor 2.0 marcou o valor como conforme,
  porque a regra implementada desconsidera os rótulos entre parênteses (Seção 4.3.2).

Essa execução é uma observação exploratória, com uma narrativa por empresa, e não entra nos
denominadores das três rodadas, cujos resultados ficam como relatados. Ela impede, porém, afirmar
que essas classes de erro foram eliminadas.

A validação não comprova a confiabilidade geral do FundIA. Suas limitações:
- **Amostra.** Três empresas, escolhidas intencionalmente, e um único período.
- **Execuções.** Cada rodada teve uma execução do modelo por empresa. Comportamentos como a troca
  entre EBIT e EBITDA, a menção a indicadores ausentes e o juízo de "melhora" sobre fluxos de
  caixa variaram entre execuções com o mesmo contexto. A ausência de um erro numa execução não
  demonstra que ele esteja ausente de forma sistemática.
- **Avaliador.** A conferência teve um único avaliador, o próprio autor, sem medida de
  concordância e sem a cronometragem prevista.
- **Auditor.** Continua sem verificação de conceito para percentuais e razões, para período e
  para base contábil, e mantém padrões conhecidos de falso alarme.

Essas limitações voltam nas Seções 4.7 e 5.
