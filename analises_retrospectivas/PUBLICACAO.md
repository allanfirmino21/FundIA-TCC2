# Análises retrospectivas do TCC 2: publicação e reprodução

Esta pasta publica, desde 01/12/2026 (release `v1.0.1`), o pacote de análises retrospectivas
montado em 27/11/2026. Até essa data ele era mantido fora do repositório e descrito, no TCC e
no próprio `MANIFESTO.md`, como disponível mediante solicitação.

## O que está aqui

| Caminho | Situação |
|---|---|
| `MANIFESTO.md` | manifesto original de 27/11/2026, sem alteração |
| `originais/contrafactual_a1/` | reauditoria contrafactual A1: script, cópia original e cópia alterada do auditor 2.0, diff, resultado e registro, sem alteração |
| `originais/criterios_etapa2/` | script e resultado da contagem das justificativas das recusas, sem alteração |
| `portaveis/` | versões dos dois scripts que diferem dos originais só nos caminhos, sem alteração |
| `PUBLICACAO.md` | este documento, novo |

Os dez arquivos listados no `MANIFESTO.md` conferem com os SHA-256 registrados nele. Para
conferir:

```
cd analises_retrospectivas
sha256sum originais/*/* portaveis/*
```

e comparar com a tabela "Conteúdo" do `MANIFESTO.md`. O `.gitattributes` da raiz marca esta pasta
como `-text`, para que nenhum checkout altere o fim de linha (a cópia original do auditor foi
gravada com CRLF).

O manifesto e o registro mantêm o texto original. Por isso:
- dizem que o pacote "não integra o repositório público" e está "disponível mediante
  solicitação": isso deixou de valer em 01/12/2026;
- o `REGISTRO_CONTRAFACTUAL_A1.md` cita `../DIAGNOSTICO_METODOLOGICO_V5_ETAPA2.md`, relatório de
  trabalho do autor que não integra a distribuição;
- os scripts originais têm o caminho local da execução de 26/11/2026; use as versões portáveis.

## Natureza das análises

- **Reauditoria contrafactual A1.** Análise retrospectiva exploratória, sobre seis narrativas já
  conhecidas (segunda e terceira rodadas da validação manual). Uma cópia do auditor 2.0 foi
  alterada só no léxico, para tratar "Imposto de Renda e Contribuição Social sobre o Lucro" como
  um único conceito. O resultado não indica desempenho em textos novos nem ganho de
  sensibilidade. A alteração não foi incorporada ao FundIA, e esta análise não é resultado de
  nenhuma versão futura do auditor.
- **Contagem das justificativas das recusas.** Critério descritivo, aplicado por script às
  respostas congeladas da avaliação RAGAS depois de conhecidos os resultados.

Nenhum dos procedimentos chama API de modelo: os scripts usam só a biblioteca padrão e os
módulos `modulos/extracao.py` e `modulos/metricas.py` do FundIA.

## Reprodução a partir da distribuição pública

Pré-requisitos: um clone deste repositório na tag `v1.0.1` (ou `v1.0.0` com esta pasta copiada)
e o ambiente principal do projeto (`requirements.txt`). Os scripts leem os artefatos em
`avaliacao/` e gravam só na pasta de saída indicada.

**A partir da `v1.1.0`.** A correção da concordância em `formatar_moeda` (singular de 1,00 a 1,99)
muda as cadeias das trilhas produzidas pelas cópias do auditor 2.0 desta pasta, que importam a
função do repositório; os vereditos e os resumos não mudam, mas `reproduz_auditoria_congelada`
deixa de ser `true` em quatro das seis narrativas. Os arquivos desta pasta não foram alterados.
Para reproduzir a análise A1 na `v1.1.0` ou depois, use o invólucro que executa o script portável
dentro da formatação histórica:

```
python -B avaliacao/reauditoria_auditor_21_2026-12-02/reproduzir_a1_formatacao_legada.py \
    analises_retrospectivas <saida>
```

Em 02/12/2026, ele reproduziu as seis auditorias (`true` em todas) e o campo `narrativas` idêntico
ao original. A contagem das justificativas não depende da formatação.

```
git clone https://github.com/allanfirmino21/FundIA-TCC2
cd FundIA-TCC2
git checkout v1.0.1
python -B analises_retrospectivas/portaveis/executar_portavel.py . <saida>
python -B analises_retrospectivas/portaveis/contar_justificativas_portavel.py . \
    <saida>/resultado_justificativas.json
```

Resultado esperado:
- **A1:** as seis auditorias congeladas reproduzidas (`reproduz_auditoria_congelada: true`); na
  segunda rodada, 1 dos 2 alarmes eliminado; na terceira, 5 dos 15; nenhum alarme introduzido;
  o campo `narrativas` do novo `resultado_contrafactual_a1.json` idêntico ao do original. Os
  campos de data, versão do Python e SHA-256 do auditor oficial podem diferir (o SHA-256 difere
  quando o fim de linha de `modulos/auditoria.py` difere do da cópia original).
- **Contagem:** `resultado_justificativas.json` idêntico, byte a byte, a
  `originais/criterios_etapa2/resultado_justificativas.json`; 30 das 34 recusas e 15 das 15
  entregas com ressalva com a justificativa.

## Conferência feita em 01/12/2026

Executada antes da publicação, com Python 3.12.6, a partir da cópia de trabalho da distribuição
já com esta pasta: os resultados coincidiram com os esperados acima, e a cópia de trabalho não
foi alterada.
