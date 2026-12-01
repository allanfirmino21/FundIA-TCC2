# Pacote privado de análises retrospectivas do TCC 2 (FundIA)

Montado em 27/11/2026 com os registros produzidos na Etapa 2 da revisão v5 do TCC 2 (26/11/2026).
O pacote não integra o repositório público nem a release `v1.0.0`, que não foram alterados. Ele está
disponível mediante solicitação ao autor, como informa o Apêndice D do TCC.

## Classificação metodológica

**Análise contrafactual A1.** Análise retrospectiva exploratória, feita sobre casos já conhecidos.
Uma cópia do auditor 2.0, mantida fora do repositório, foi alterada só no léxico, para tratar como um
único conceito o nome "Imposto de Renda e Contribuição Social sobre o Lucro". O resultado não indica
desempenho em textos novos nem ganho de sensibilidade, e a correção não foi incorporada ao FundIA.

**Contagem das justificativas das recusas.** Critério descritivo, aplicado por script às respostas
congeladas depois de conhecidos os resultados (Seção 4.5.1 e Apêndice D do TCC).

Nenhum dos procedimentos chama API de modelo.

## Release usada

| Item | Valor |
|---|---|
| Repositório | https://github.com/allanfirmino21/FundIA-TCC2 |
| Tag | `v1.0.0` (objeto da tag `1657d47e2dd9675b1be980369f72b4f8d76bd295`) |
| Commit | `bbe134537d316c92290fda45f0ffe32bbfd60b32` |
| Execução original | 26/11/2026, cópia de trabalho local equivalente; Python 3.12.6 |

## Conteúdo

- `originais/`: os arquivos exatamente como produzidos em 26/11/2026, sem nenhuma alteração.
  - `contrafactual_a1/`: script, as duas cópias do auditor, o diff, o resultado e o registro.
  - `criterios_etapa2/`: script e resultado da contagem.
- `portaveis/`: versões dos dois scripts que diferem dos originais só nos caminhos.
  - O repositório passa a vir de argumento ou da variável `FUNDIA_REPO`, e a saída vai para uma pasta
    indicada.
  - `executar_portavel.py` carrega as cópias do auditor de `originais/contrafactual_a1/`.

| Arquivo | SHA-256 |
|---|---|
| `originais/contrafactual_a1/REGISTRO_CONTRAFACTUAL_A1.md` | `3cfd5dac4f0c042e4b618257aed41d327099083809ec515b1728ddd15c4581a6` |
| `originais/contrafactual_a1/auditoria_a1.py` | `323845278ac7acbb1937db3fb494cfcbbdf103771022cff984f6d265cc6ac3f7` |
| `originais/contrafactual_a1/auditoria_copia_original.py` | `57efc2907010991c676261ca08aa22edee70eced45b5bd7aaf362c94fd3d4291` |
| `originais/contrafactual_a1/correcao_a1.diff` | `8bbe6e48e7414c1d200ac60c1dd5eacf5ad402058a34771974079bd2fd7f1a2d` |
| `originais/contrafactual_a1/executar.py` | `f7092c991a74e7994cc0262f9d1d6843c0d343d42cef9b509eedba8b9d9706cc` |
| `originais/contrafactual_a1/resultado_contrafactual_a1.json` | `1c97989d8d3142e5af6ae7c801b46a26f0dead5211016766886d526a374b57df` |
| `originais/criterios_etapa2/contar_justificativas.py` | `13a99772d506e1dd7892afd0aec97dbb90e43ea344308403af933b343a15d201` |
| `originais/criterios_etapa2/resultado_justificativas.json` | `61cfe18c4210792e2c9b9ac59e3a11fde34503cc262be85708b42825bd465a0d` |
| `portaveis/contar_justificativas_portavel.py` | `ef472e8e0023d19cb6ee9fd3bbafb848ae6e8f3e03c54cb4924df848bf87652b` |
| `portaveis/executar_portavel.py` | `44c9a882179bc4582390b1e9dcf0a932cbe19615f65717543136908886e30481` |

## Reprodução

Pré-requisitos:

- clone do repositório público na tag `v1.0.0`;
- o ambiente principal do projeto (`requirements.txt`). Os scripts usam `modulos/extracao.py` e
  `modulos/metricas.py` do clone e leem os artefatos em `avaliacao/`.

```
git clone https://github.com/allanfirmino21/FundIA-TCC2 && cd FundIA-TCC2 && git checkout v1.0.0
python -B <pacote>/portaveis/executar_portavel.py <clone> <pasta_de_saida>
python -B <pacote>/portaveis/contar_justificativas_portavel.py <clone> <pasta_de_saida>/resultado_justificativas.json
```

Resultado esperado:

- **A1:** as seis auditorias congeladas reproduzidas (`reproduz_auditoria_congelada: true`); 5 dos
  15 alarmes da terceira rodada e 1 dos 2 da segunda eliminados; nenhum alarme introduzido.
- **Contagem:** 30 das 34 recusas e 15 das 15 entregas com ressalva com a justificativa.

## Verificação feita em 27/11/2026

As versões portáveis, extraídas do pacote, foram executadas contra o checkout público em `v1.0.0`:

- o campo `narrativas` do novo `resultado_contrafactual_a1.json` é idêntico ao do original;
- o `resultado_justificativas.json` é idêntico ao original, byte a byte;
- o repositório público continuou sem alterações (`git status` vazio).

O campo `auditor_oficial_sha256` difere entre a cópia local (`57efc290...`) e o clone público
(`ef9d6206...`) só pelo fim de linha (CRLF na cópia local, LF no clone). O conteúdo do arquivo é o
mesmo, e as cópias do auditor usadas na análise são as de `originais/`.
