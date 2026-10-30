# Fontes, ressalvas e lacunas da Seção 4.6 (TCC 2)

Documento de apoio a `SECAO_4_6.md`. A Seção 4.6 não traz número novo: os números vêm das Seções
4.2 a 4.5 consolidadas em `redacao_tcc2/` (commits `c667d87`, `16dac39`, `2a0609b`, `c053c46`) e
dos documentos citados nelas. A exceção são três contagens de disponibilidade, tiradas diretamente
de fontes congeladas (ver abaixo).

## Fontes

| Afirmação | Onde está | Fonte primária |
|---|---|---|
| 141/141 e 150/150; uma execução por rodada | 4.2.3, Quadro [n2]; 4.2.5 | `avaliacao/validacao_manual/RELATORIO_validacao_manual_final.md`, `RELATORIO_correcao_causalidade.md` |
| Liquidez da WEGE3 (dupla contagem) e captação da BBAS3 (nome no singular); auditor confirma métrica errada | 4.2.2; 4.3.1 | `RELATORIO_validacao_manual.md` |
| Erros de causalidade com números corretos; decomposição em código; desvios remanescentes | 4.2.4; 4.2.5 | `RELATORIO_validacao_manual_final.md` §4; `RELATORIO_correcao_causalidade.md` §5 e §7 |
| Conformidade 100% com quatro problemas; ZAMP3 da segunda rodada com 100% e erro causal | 4.2.2; 4.2.4 | idem |
| Auditor 2.0: classe detectada, EBIT × EBITDA, período e base aceitos, falsos alarmes dependentes da redação | 4.3.2 a 4.3.4 | `modulos/auditoria.py`; `tests/test_auditoria_conceito.py` |
| VALE3_E3: F = 1, exatidão incorreta, extrapolação | 4.5.5 | `avaliacao/ragas/avaliacao_tcc2/sintese/ANALISE_FOCALIZADA_DISCORDANCIAS.md` §2 |
| Canal narrativo: DRE individual e linha da DFC; correção que retirou as tabelas | 4.2.2; 4.2.3 | `RELATORIO_validacao_manual.md`; `RELATORIO_validacao_manual_final.md` §6 |
| 27 de 96 sem informação completa (15 `parcial` + 12 `ausente`); DRE ausente em 4 empresas (AURE3, LWSA3, POMO4, VALE3), passivo em 6 (CEAB3, IRBR3, ITSA4, LAVV3, WEGE3, ZAMP3) | 4.5.1 (15 e 12; as empresas afetadas sem contagem) | protocolo §6 e §9; conferido nos 96 registros congelados de `avaliacao/ragas/coleta_tcc2/respostas/` (títulos das tabelas em `contexto.ctx_num`, um contexto por empresa; o registro de erro `AURE3_N3.erro_01.json` fica fora) |
| Comportamento: `parcial` 6/4/1 e `ausente` 11 abstenções; nenhuma alucinação | 4.5.3 | `sintese_resultados_tcc2.json` |
| 34 de 69 com declaração de indisponibilidade; 33 de 34 justificativas sobre datas ou nome; 0/96 contextos com data ou nome | 4.5.1; 4.5.3 | `ANALISE_RESULTADOS_RAGAS.md` §6; `comportamento/anotacoes_comportamento.json` (recontagem documental do passo 6E) |
| Regra operacional de atribuição a geração ou recuperação | 4.5.4 | protocolo §12, item 5 |
| Flash × Pro: 99,38% e 100%; cobertura; não equivalência; BBAS3 7 × 6,5 na seleção versionada (7 de 16 combinações); latência; custo não medido; sistema anterior às correções | 4.4 | `avaliacao/flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md`; `FONTES_RESSALVAS_4_4.md`, ressalva 9 |
| Execução adicional de 18/10/2026: BBAS3 (IR/CS como favorável) e ZAMP3 (EBIT como "EBITDA aproximado"), com as mesmas fonte e métricas da terceira rodada | 4.2.5 | `avaliacao/execucao_exploratoria_2026-10-18/MANIFESTO.md`; `FONTES_RESSALVAS_4_1_4_2.md`, ressalva 11 |
| Quatro corretos com F = 0; 25 de 37 corretos (Emenda 5) com AR = 0 | 4.5.5 | `ANALISE_FOCALIZADA_DISCORDANCIAS.md` §1 e §4 |
| 57 de 96 com F = 1 | 4.5.2 | `ANALISE_RESULTADOS_RAGAS.md` §5 |
| Tese do TCC 1 (F 0,44 como inadequação da métrica a dados tabulares) | TCC 1, §4.4 | `main.tex` do TCC 1 |
| Acessibilidade como pressuposto; avaliação com investidores prevista | TCC 1, §5; plano de redação, §10 | `main.tex` do TCC 1 |

## Ressalvas

1. **Contagens fora das Seções 4.2 a 4.5.** Os 27 de 96 casos e as empresas sem DRE (4) e sem
   passivo (6) não aparecem com esses números no texto da 4.5; vêm do protocolo e foram conferidos
   nos contextos congelados da coleta, por leitura, sem nova execução. A 4.5 não foi reaberta.
2. **Sem nova análise quantitativa.** O Quadro [n7] é conceitual: resume o que as Seções 4.2 a 4.5
   já estabelecem sobre cada instrumento, sem novo número.
3. **Dois objetos.** Narrativa final (4.1 a 4.4) e resposta direta (4.5) são mantidas separadas; o
   texto não transfere conclusões de um para o outro.
4. **Inferências declaradas como tais:** a sugestão de que levar a explicação ao código reduz o
   espaço de erro (4.6.1, hipótese); a ligação entre a representação do contexto e as abstenções
   (4.6.3); a compatibilidade da fidelidade próxima no Flash × Pro com números produzidos em código
   (4.6.4).
5. **TCC 1 × TCC 2.** A revisão da tese do TCC 1 é feita sobre o que cada métrica mede, não sobre a
   diferença de médias, que não é atribuída ao sistema.
6. **Emenda 5.** Citada só para a contagem de 25 de 37 corretos com AR = 0, como na Seção 4.5.5; não
   é apresentada como melhoria.
7. **Não declarado como resultado:** utilidade, compreensibilidade ou confiança percebida pelo
   investidor; não houve avaliação com investidores nem teste de uso.
8. **Fronteira com a 4.7.** A 4.6 menciona limites só quando necessários à interpretação (uma
   execução, três empresas, sistema anterior às correções no Flash × Pro). A lista de ameaças à
   validade fica para a 4.7.
9. **Vocabulário.** A 4.6.2 descreve o alcance como verificação da procedência numérica, e a 4.6.6
   como rastreabilidade aos dados usados no cálculo, e não como "fidelidade assegurada". Isso afeta a redação do objetivo geral e das considerações finais (ver lacunas).

## Lacunas entre os resultados e os objetivos do TCC 1

| Objetivo (TCC 1) | O que os resultados sustentam | Lacuna |
|---|---|---|
| **Geral:** análise acessível ao investidor, "com fidelidade numérica assegurada por verificação automática contra o documento-fonte oficial" | Procedência numérica verificada automaticamente; associação conceitual verificada só em parte; interpretação verificada só pela leitura manual | "Assegurada" é mais forte que a evidência. A acessibilidade não foi avaliada. Sugestão: nas considerações finais, descrever o alcance como verificação de procedência, com os limites da 4.3 |
| **a)** pipeline que separe cálculo determinístico e redação, sem que o modelo produza números | Alcançado; os números da narrativa vêm do código | O cálculo determinístico teve erros de regra, corrigidos durante o TCC 2; determinismo não garante correção |
| **b)** auditor que confronte cada valor com a fonte e quantifique o falso positivo | Auditor 1.0 com falso positivo medido (30,8% em moedas, experimento sintético); 2.0 com verificação de conceito em moedas | Taxa de falso positivo da 2.0 não medida em experimento preservado; testes cruzados entre indicadores não feitos; conceito de percentuais, período e base fora do escopo |
| **c)** aplicação que operacionalize a metodologia do início ao fim | Demonstração da 4.1 é da versão do TCC 1 | Nenhuma demonstração nova da aplicação no TCC 2; sem teste de uso. Avaliar se a 4.1 ou um apêndice deve trazer uma execução do sistema atual (decisão D2 já prevê trocar o Apêndice C por narrativa validada do TCC 2) |
| **d)** avaliar fidelidade (validação manual e auditor) e "a qualidade da camada de recuperação" pelo RAGAS | Validação manual em três empresas; RAGAS em 12 empresas e 96 casos | O RAGAS mediu a resposta dada o contexto, não a qualidade da recuperação em si (protocolo, §14, corrige o enquadramento do TCC 1). Não houve medida direta da recuperação (context precision/recall, ablação). A narrativa final não foi avaliada pelo RAGAS |
| Trabalhos futuros do TCC 1 | Validação ampliada, RAGAS ampliado, conceito no auditor e Flash × Pro determinístico foram feitos | Não feitos: conteúdo qualitativo, avaliação com investidores, custo sistemático, modelo de pesos abertos, testes cruzados (plano de redação, §10). Entram como limitação ou trabalho futuro, não como resultado |

## Remissões pendentes

| Remissão | Situação |
|---|---|
| Quadro [n7] | numeração provisória; opcional (pode ser substituído por texto se a banca preferir menos quadros) |
| Seções 4.1 a 4.5 | remetem a `redacao_tcc2/` |
| Seção 4.7 | ainda não redigida; deve concentrar as ameaças à validade |
| TCC 1, §4.4 e §5 | citar como TCC 1, conforme a norma adotada |

## Ajustes da consolidação

- 4.6.2: auditor e Faithfulness descritos como mecanismos diferentes, com uma limitação observada em
  comum (número presente na fonte aceito com outro conceito); período e base não examinados no
  Faithfulness; o fecho restringe à narrativa a afirmação de que nenhum instrumento automático
  verifica a interpretação.
- 4.6.1: regra determinística errada descrita condicionalmente (mesmos dados e mesmo código).
- 4.6.4: BBAS3 descrita pela variação observada (30 e 23; 7 contra 6,5), sem generalização.
- 4.6.6: rastreabilidade em formulação não universal, sem afirmar correção conceitual ou
  interpretativa.

## Fechamento pontual (30/10/2026, pendências P1-01 e P1-02)

- 4.6.1: "na execução examinada" passou a "na terceira rodada", e um parágrafo novo registra
  que a execução exploratória de 18/10/2026 enfraquece a hipótese. O parágrafo não afirma
  frequência nem causa técnica; conclui só que valor calculado corretamente e explicação
  conceitualmente adequada são propriedades distintas, verificadas separadamente.
- 4.6.4: a observação da BBAS3 foi identificada como da seleção versionada e limitada a 7 das 16
  combinações; o veredito de não equivalência e a análise das 256 seleções foram preservados.
- A ressalva 4 (hipótese da 4.6.1) continua valendo, agora com a observação contrária registrada.
