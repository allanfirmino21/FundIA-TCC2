# Fontes, ressalvas e pendências da Seção 4.7 (TCC 2)

Documento de apoio a `SECAO_4_7.md`. A Seção 4.7 não traz resultado novo nem número novo. Todas as
ameaças vêm das Seções 4.1 a 4.6 consolidadas em `redacao_tcc2/` (commits `c667d87`, `16dac39`,
`2a0609b`, `c053c46` e `3a78709`) e das fontes primárias citadas nelas.

## Fontes por ameaça

| Ameaça | Seção | Fonte primária |
|---|---|---|
| O auditor procura correspondência numérica dentro da tolerância do tipo de valor; correspondência não garante procedência contábil correta | 4.3; 4.6.2; 4.6.6 | `modulos/auditoria.py`; `tests/test_auditoria_conceito.py` |
| Escopo do auditor 1.0 e 2.0; 30,8% em experimento sintético com a 1.0; taxa da 2.0 não medida | 4.3 | `modulos/auditoria.py`; `avaliacao/resultado_falso_positivo_2026-07-19.txt` |
| Faithfulness e Answer Relevancy: mecanismo; sem fonte externa; discordância nos dois sentidos; intermediários não persistidos | 4.5.2, 4.5.5 | `avaliacao/ragas/avaliacao_tcc2/analise/ANALISE_RESULTADOS_RAGAS.md` §4 e §6; `ANALISE_FOCALIZADA_DISCORDANCIAS.md` |
| Exatidão: só valores exigidos; sinal lido por oração | 4.5.4 | protocolo §11.1; `exatidao_emenda5/OBSERVACOES_EXATIDAO_EMENDA5.md` |
| Rubrica: nenhuma alucinação anotada não é ausência de erro | 4.5.3; 4.5.5 | `RUBRICA_COMPORTAMENTO_TCC2.md`; VALE3_E3 incorreto na exatidão |
| Validação manual sem protocolo prévio nem segundo avaliador; tipos de achado definidos nos relatórios | 4.2 | `RELATORIO_validacao_manual_final.md` §4; ausência de pré-registro conferida (`git ls-files`: só `PRE_REGISTRO_flash_vs_pro.md` e `PROTOCOLO_RAGAS_TCC2.md`) |
| Correções motivadas e reavaliadas nas mesmas três empresas; nas demais companhias, só propriedades das regras (59 de 412 com a estrutura afetada; decomposição fechando em 626 de 629) | 4.2.3; 4.2.4 | `RELATORIO_validacao_manual_final.md` §6; `RELATORIO_correcao_causalidade.md` |
| Léxico do auditor 2.0 criado depois do quinto achado; testes escritos conhecendo os casos | 4.3.2 | `NOTAS_DESENVOLVIMENTO.md`; `tests/test_auditoria_conceito.py` |
| Avaliador único; apoio de modelo na anotação (Emenda 4) e na revisão dos gabaritos | 4.5.3, 4.5.6 | protocolo, Emenda 4; `REVISAO_HUMANA_GABARITOS.md` §2 |
| Revisão dos gabaritos retrospectiva, sem cegamento; prevista no §13.8 para antes do RAGAS; desvio registrado em adendo, não em emenda | 4.5.6 | protocolo §13, item 8; `ADENDO_METODOLOGICO_REVISAO_GABARITOS.md` §2, §3 e §8; `REVISAO_HUMANA_GABARITOS.md` §2.2 |
| Emenda 5 posterior aos resultados; 31/43 (72,1%) primário; 37/43 (86,0%) complementar | 4.5.4 | protocolo, Emenda 5 (2026-10-09, depois da exatidão, do comportamento e do RAGAS) |
| Análises exploratórias posteriores (marcadores do Answer Relevancy, síntese, análise focalizada, recontagem 33 de 34) | 4.5 | `ANALISE_RESULTADOS_RAGAS.md`; `sintese/`; `FONTES_RESSALVAS_4_5.md` |
| Flash × Pro: base da cobertura e seleção de duplicatas decididas depois da coleta; 256 seleções; sem emenda ao pré-registro | 4.4.4 | `avaliacao/flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md` §4 e §8 |
| 36 truncamentos (limite de 1.024 tokens) e efeitos; cinco pendências de comportamento | 4.5.1; 4.5.3; 4.5.6 | `sintese_resultados_tcc2.json`; Emenda 3 |
| Variação entre execuções (validação manual; BBAS3 no Flash × Pro, 7 contra 6,5 na seleção versionada, relação presente em 7 de 16 combinações) | 4.2.5; 4.4.3 | `RELATORIO_validacao_manual_final.md` §7; `RESUMO_EXPERIMENTO_FLASH_PRO.md` §6; `FONTES_RESSALVAS_4_4.md`, ressalva 9 |
| Execução exploratória de 18/10/2026, posterior às rodadas e fora de protocolo | 4.2.5 | `avaliacao/execucao_exploratoria_2026-10-18/MANIFESTO.md`; `FONTES_RESSALVAS_4_1_4_2.md`, ressalva 11 |
| Mesmo modelo gerador e juiz no RAGAS; temperaturas efetivas definidas pela biblioteca | 4.5.6 | protocolo §16, item 10; Emenda 3 |
| Amostras (3, 12, 5); ITR de 30/06/2026 e de 31/03/2026; sem DFP | 4.2, 4.4, 4.5 | relatórios e protocolos citados |
| Configurações: RAGAS com Gemini 2.5 Flash, consulta fixa, três tabelas e 1.024 tokens; validação manual com o mesmo modelo; Flash × Pro com dois modelos da mesma família, anterior às correções | 4.2.1; 4.4.1; 4.4.5; 4.5.1 | `RELATORIO_validacao_manual_final.md`; `RESUMO_EXPERIMENTO_FLASH_PRO.md` §9; protocolo RAGAS |
| 4.1 na versão do TCC 1 | 4.1 | `FONTES_RESSALVAS_4_1_4_2.md` |
| Sem avaliação com investidores nem teste de uso | 4.6.6 | plano de redação, §10; TCC 1, §5 |
| Denominadores distintos: 141 e 150; 43; 96; 91 = 69 `presente` + 11 `parcial` + 11 `ausente` | 4.2; 4.5.3; 4.5.4 | seções consolidadas; `sintese_resultados_tcc2.json` (os 69 `presente` com registro sem desvio, sem classe) |
| TCC 1 × TCC 2 sem atribuição causal | 4.5.2; 4.6.5 | protocolo §14 |

## Ressalvas

1. **Sem descarte de resultados desfavoráveis.** O último parágrafo lista os resultados
   desfavoráveis que permanecem válidos apesar das ameaças.
2. **Correspondência numérica não é procedência contábil.** A 4.7.1 descreve o auditor pela busca
   de correspondência numérica, sem afirmar que o número encontrado tenha a procedência contábil
   correta, em linha com a 4.6.6.
3. **Alcance das verificações em outras empresas.** Nas demais companhias do ITR foram verificadas
   só propriedades das regras; o efeito das correções sobre narrativas foi observado apenas nas três
   empresas da validação manual.
4. **Dois objetos e configurações distintas.** A 4.7.3 separa a configuração das respostas diretas
   (RAGAS) da geração de narrativas (validação manual e Flash × Pro).
5. **Denominador do comportamento.** Os 91 casos com anotação válida incluem 69 `presente`, que
   recebem o registro sem desvio, e não uma das quatro classes da rubrica; só os 22 casos `parcial`
   e `ausente` têm classe. As cinco pendências operacionais ficam fora dos 91.
6. **Decisões retrospectivas não descritas como pré-registradas.** A revisão dos gabaritos é
   apresentada como retrospectiva e sem cegamento; a Emenda 5, como posterior aos resultados, com o
   resultado original de 31 de 43 (72,1%) como primário e os 86,0% como análise complementar; os
   marcadores do Answer Relevancy, a síntese, a análise focalizada e a recontagem, como análises
   posteriores; a base da cobertura e a seleção das duplicatas do Flash × Pro, como decisões
   posteriores à coleta. A validação manual é descrita como sem protocolo prévio.
7. **Desvios não formalizados no protocolo ou no pré-registro, declarados no texto:**
   - o momento da revisão dos gabaritos (registrado só no adendo, sem emenda ao protocolo);
   - o incidente de coleta do Flash × Pro e a seleção posterior das duplicatas (registrados só na
     mensagem do commit `75dbfc4` e no resumo reprodutível, sem emenda ao pré-registro);
   - a ausência de protocolo prévio para a validação manual (não é desvio de um protocolo
     existente, mas fica declarada).
8. **Alucinação.** A ausência de casos classificados como alucinação é apresentada como resultado da
   anotação, não como inexistência de erros.
9. **Investidores.** Declarado que não houve avaliação com investidores nem teste de uso.
10. **Flash × Pro.** Só não equivalência; nenhuma superioridade.
11. **Quadros.** Nenhum quadro das seções anteriores é repetido; a 4.7 não tem quadro.
12. **Nova ameaça explicitada.** A coincidência entre as empresas que motivaram as correções e as
    que as reavaliaram (WEGE3, BBAS3, ZAMP3) não estava nomeada como ameaça nas seções anteriores,
    embora os fatos estejam lá (Seção 4.2.3). As três também estão na amostra do RAGAS e do
    Flash × Pro.
13. **Execução exploratória de 18/10/2026 (incluída em 30/10/2026, pendência P1-01).** Registrada
    na 4.7.2 como observação posterior às três rodadas e fora de protocolo, sem denominador e sem
    estimativa de frequência. Não é apresentada como experimento planejado nem entra na lista de
    resultados do último parágrafo da 4.7, que continua restrita aos resultados das avaliações
    formais.
14. **BBAS3 no Flash × Pro (incluída em 30/10/2026, pendência P1-02).** Na 4.7.2 e na 4.7.4, a
    observação passou a ser identificada como da seleção versionada, presente em 7 das 16
    combinações possíveis. O veredito de não equivalência continua sem depender da seleção (256 de
    256).

## Pendências para a metodologia (Capítulo 3)

Nenhuma delas foi executada neste passo; ficam para decisão do autor.

- **Emenda ou adendo para os desvios não formalizados.** Decidir se o desvio de momento da revisão
  dos gabaritos deve virar emenda ao protocolo, como o próprio adendo sugere, e se o incidente do
  Flash × Pro merece adendo datado ao pré-registro. O texto da 4.7 declara que nenhum dos dois foi
  feito.
- **Uso de modelos de linguagem no projeto.** A metodologia pode precisar de uma declaração geral
  sobre o apoio de modelos na anotação, na revisão dos gabaritos, nas análises documentais e na
  redação, além da Emenda 4 e do adendo.
- **Validação manual.** Descrever na metodologia que a validação não teve protocolo prévio nem
  segundo avaliador e que os tipos de achado foram definidos nos relatórios.
- **Apêndice C (decisão D2).** Decidir a troca do Apêndice C por narrativa validada do TCC 2.
- **Remissões.** A 4.7 cita as Seções 4.1 a 4.6; conferir a numeração final na montagem.

## Limitações a retomar nas considerações finais

| Limitação | Por que retomar |
|---|---|
| Verificação de correspondência numérica, não de procedência contábil nem de "fidelidade assegurada" | o objetivo geral do TCC 1 usa "assegurada"; o alcance real precisa ser descrito na retomada dos objetivos |
| Interpretação e causalidade verificadas só pela leitura manual | é o principal limite prático do sistema |
| Avaliação com investidores não realizada | era trabalho futuro do TCC 1 e continua pendente; a acessibilidade segue como pressuposto |
| Amostras intencionais e pequenas; um período por avaliação; sem DFP | delimita a generalização |
| Configurações restritas (um modelo nas respostas diretas; dois modelos da mesma família nas narrativas; uma estratégia de recuperação) | delimita a generalização a outros modelos e recuperações |
| Correções avaliadas nas mesmas empresas que as motivaram | delimita a confiança no efeito das correções |
| Erros de interpretação reaparecidos na execução exploratória de 18/10/2026 | a estabilidade das interpretações não foi medida; não se pode afirmar que as classes de erro foram eliminadas |
| Revisão retrospectiva dos gabaritos e Emenda 5 posterior aos resultados | condicionam a leitura da exatidão; 31/43 continua primário |
| Avaliador único, apoio de modelo, sem concordância | condicionam toda a avaliação humana |
| 36 truncamentos e limite de tokens herdado; cinco pendências de comportamento | trabalho futuro óbvio: repetir com limite adequado |
| Flash × Pro não equivalente e anterior às correções | a escolha do modelo não está fundamentada por equivalência |
| Itens não realizados (conteúdo qualitativo, custo, modelo aberto, testes cruzados, taxa de falso positivo da 2.0, medida direta da recuperação) | compõem os trabalhos futuros |

## Ajustes da revisão pontual (passo 6G)

- 4.7.1: o auditor descrito pela busca de correspondência numérica, sem garantia de procedência
  contábil correta.
- 4.7.2: separadas as propriedades das regras verificadas nas demais companhias e o efeito sobre
  narrativas, observado só nas três empresas da validação manual.
- 4.7.3: "uma única configuração" substituída pela distinção entre a configuração do RAGAS e a
  geração de narrativas (validação manual e Flash × Pro).
- 4.7.4: denominador completo do comportamento, 91 anotações válidas (69 `presente`, 11 `parcial`,
  11 `ausente`), com os 22 casos com classe distinguidos e as cinco pendências fora.
