# Registro da reauditoria contrafactual da correção A1

Classificação: análise retrospectiva exploratória, realizada sobre casos conhecidos. Os resultados
não são evidência de generalização nem de melhoria da sensibilidade do auditor. O auditor avaliado
no TCC continua sendo a versão 2.0; a correção A1 não foi incorporada ao FundIA.

Autorização: dada pelo autor em 26/11/2026, ao aprovar o diagnóstico metodológico da Etapa 2
(`../DIAGNOSTICO_METODOLOGICO_V5_ETAPA2.md`, Seção 6), restrita à correção A1.

## Condições de execução

- **Data:** 26/11/2026, 23:35:37 UTC.
- **Ambiente:** Python 3.12.6, ambiente principal do projeto.
- **Chamadas a API:** nenhuma. A auditoria é determinística; o script não importa clientes de
  modelo.
- **Local:** executada numa pasta temporária fora do repositório; os arquivos desta pasta são cópia
  fiel da execução.
- **Escrita no repositório:** nenhuma; Python rodou com `-B` e `PYTHONDONTWRITEBYTECODE=1`.
- **Estado do repositório:** `git status` igual antes e depois. O único arquivo modificado,
  `dados/ticker_map.csv`, já estava assim antes desta etapa.
- **Código oficial:** `modulos/auditoria.py` não foi alterado. Seu SHA-256 (`57efc290...`) é igual
  ao da cópia `auditoria_copia_original.py`.
- **Uso do código do repositório:** o script importa do repositório apenas
  `modulos.extracao.extrair_documento` e, por dependência das cópias do auditor,
  `modulos.metricas`.

## Arquivos

| Arquivo | Conteúdo | SHA-256 |
|---|---|---|
| `auditoria_copia_original.py` | cópia sem alteração de `modulos/auditoria.py` (versão 2.0, commit `27dfdd5`) | `57efc2907010991c676261ca08aa22edee70eced45b5bd7aaf362c94fd3d4291` |
| `auditoria_a1.py` | a mesma cópia com a correção A1 | `323845278ac7acbb1937db3fb494cfcbbdf103771022cff984f6d265cc6ac3f7` |
| `correcao_a1.diff` | diferença entre as duas cópias (uma linha) | `8bbe6e48e7414c1d200ac60c1dd5eacf5ad402058a34771974079bd2fd7f1a2d` |
| `executar.py` | script da reauditoria | `f7092c991a74e7994cc0262f9d1d6843c0d343d42cef9b509eedba8b9d9706cc` |
| `resultado_contrafactual_a1.json` | resultado completo, com os SHA-256 de cada insumo | `1c97989d8d3142e5af6ae7c801b46a26f0dead5211016766886d526a374b57df` |

## Alteração realizada (A1)

Somente a entrada `tributos_sobre_lucro` do léxico (linha 175) mudou:

```
antes:  r"imposto de renda|tributos sobre o lucro"
depois: r"imposto de renda(?: e contribuição social)?(?: sobre o lucro)?|tributos sobre o lucro"
```

Com isso, o nome "Imposto de Renda e Contribuição Social sobre o Lucro" passa a ser um único
conceito, e a palavra "Lucro" do fim do nome deixa de gerar o conceito `lucro_liquido`. As demais
correções do diagnóstico (A2, B, C e D) não foram implementadas, e a regra de sinal, que também lê
"lucro" como marcador positivo, ficou inalterada.

## Insumos

São as seis narrativas congeladas da 2ª rodada (`*_v1_final`) e da 3ª rodada
(`*_v1_pos_decomposicao_v2`) da WEGE3, do BBAS3 e da ZAMP3, em `avaliacao/validacao_manual/`. De
cada pasta foram usados:

- as seções da narrativa e os dados calculados exatamente como entregues ao auditor
  (`resultado_analisar.json`, campos `analise.secoes` e `analise.dados_extraidos`);
- o documento congelado (`<TICKER>_ITR_2026-06-30.txt`), lido por `extrair_documento`;
- `auditoria.json`, usado como referência.

Os hashes de cada insumo estão no JSON de resultado.

## Procedimento

1. Auditar cada narrativa com a cópia original e comparar com o `auditoria.json` congelado
   (verificações idênticas e mesmo resumo).
2. Auditar as mesmas entradas com a cópia A1.
3. Comparar verificação a verificação e classificar os alarmes em eliminados, mantidos e
   introduzidos.

## Resultados

Linha de base: a cópia original reproduziu exatamente as seis auditorias congeladas.

| Rodada | Empresa | Original | A1 | Eliminados | Mantidos | Introduzidos |
|---|---|---|---|---|---|---|
| 2ª | WEGE3 | 49/50 (98,0%) | 49/50 (98,0%) | 0 | 1 | 0 |
| 2ª | BBAS3 | 43/44 (97,7%) | 44/44 (100,0%) | 1 | 0 | 0 |
| 2ª | ZAMP3 | 47/47 (100,0%) | 47/47 (100,0%) | 0 | 0 | 0 |
| 3ª | WEGE3 | 43/50 (86,0%) | 45/50 (90,0%) | 2 | 5 | 0 |
| 3ª | BBAS3 | 43/48 (89,6%) | 43/48 (89,6%) | 0 | 5 | 0 |
| 3ª | ZAMP3 | 49/52 (94,2%) | 52/52 (100,0%) | 3 | 0 | 0 |
| **3ª, total** | | 135/150 | 140/150 | **5 de 15** | 10 | **0** |

Alarmes eliminados:

- 2ª rodada: BBAS3, R$ 3,64 bilhões;
- 3ª rodada:
  - WEGE3, R$ 38,11 milhões (Resumo e Lucro);
  - ZAMP3, −R$ 18,22 milhões, R$ 6,06 milhões e −R$ 12,16 milhões.

Nos cinco casos o conceito reivindicado passou de `lucro_liquido` para `tributos_sobre_lucro`, e o
veredito, para CONFERE.

Verificações alteradas sem mudança de veredito (3 casos):

- WEGE3, R$ 18,22 milhões (Resumo): o conceito reivindicado passou a `tributos_sobre_lucro`, mas o
  valor é do resultado financeiro. A frase enumera dois rótulos e dois valores com
  "respectivamente", e o auditor associa o rótulo mais próximo.
- BBAS3, R$ 2,48 bilhões (Resumo e Lucro): o conceito passou a `tributos_sobre_lucro`, mas o
  veredito continua divergente pelo sinal. A regra de sinal ainda lê o "Lucro" do nome da conta como
  marcador positivo, e o fato é negativo.

Nenhuma outra verificação das seis narrativas mudou, em conceito ou veredito, e nenhum alarme novo
surgiu. Os 10 alarmes mantidos na 3ª rodada são os dos padrões não tratados pela A1:

- sinal: 3, mais os 2 do BBAS3 acima;
- parêntese de "Aumento (Redução) de Caixa": 3;
- rótulo entre crases: 1;
- enumeração com "respectivamente": 1.

Na 2ª rodada, ficou mantido o alarme do parêntese da WEGE3.

## Alcance

- O resultado coincide com a previsão por leitura de código do diagnóstico: 5 de 15 na 3ª rodada e
  1 de 2 na 2ª.
- Os casos são os mesmos que motivaram a correção, de modo que a eliminação dos alarmes era
  esperada por construção. O teste mostra apenas que, nessas seis narrativas, a A1 não criou alarmes
  novos nem alterou outros vereditos.
- Não há estimativa de precisão em textos novos nem de sensibilidade, porque as narrativas não
  contêm erro real de associação.
- O alarme de R$ 22,27 milhões da demonstração web (Figura 4) segue o mesmo padrão, mas não fez
  parte desta execução.
