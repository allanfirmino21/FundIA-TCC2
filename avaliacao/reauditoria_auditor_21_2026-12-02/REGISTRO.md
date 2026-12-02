# Reauditoria exploratória do auditor 2.1 (02/12/2026)

Classificação: avaliação exploratória posterior, sobre narrativas já conhecidas, feita depois que
os casos motivaram as correções. Não é validação independente e não substitui os resultados da
versão 2.0, que continua sendo o auditor avaliado no TCC 2. Protocolo e critérios:
`redacao_tcc2/relatorios/DIAGNOSTICO_V6_ETAPA3.md` (Seção 8 e adendo de 02/12/2026, 14h04).
Relato completo: `redacao_tcc2/relatorios/EXECUCAO_V6_ETAPA3_2.md`.

## Condições

- Ramo `auditor-2.1` do repositório privado, a partir de `29aa6b1`, sem commit no momento da
  execução; publicado na release `v1.1.0`. `resultado_reauditoria.json` foi regravado em
  02/12/2026 depois da retirada de um import sem uso de `modulos/auditoria.py`; só os campos de
  data e de SHA-256 do código mudaram.
- Python 3.12.6, com `-B` e `PYTHONDONTWRITEBYTECODE=1`.
- Nenhuma chamada a API de modelo; nenhuma narrativa regenerada; os artefatos congelados de
  `avaliacao/validacao_manual/` e `avaliacao/execucao_exploratoria_2026-10-18/` só foram lidos.
- Código usado (SHA-256 da cópia de trabalho, fim de linha LF):
  - `modulos/auditoria.py`: `8fb9ab7161e585a025da88ff8a7b3969a6329afb728711507284b4ef925fceb8`
  - `modulos/metricas.py`: `7cd6dfc8538594c35f59f43b56f7aee7bc325a6eb360553ccc286a8a72b48fde`
  - `modulos/extracao.py`: `29b0ca4bab74d37d06c81ede58c35fc0c97ec0657045db70a97a6a4be4bed1e7`
- SHA-256 de cada insumo (documento, `resultado_analisar.json`, `auditoria.json` ou
  `resultado.json`): campo `insumos` de `resultado_reauditoria.json`.

## Conteúdo

| Arquivo | O que é |
|---|---|
| `reauditar.py` | reprodução das versões 1.0 e 2.0 (K1), comparação 2.0 → 2.1 nas 19 narrativas, efeito acumulado de cada correção, compatibilidade dos campos |
| `resultado_reauditoria.json` | resultado do script acima |
| `experimentos_sinteticos.py` | experimento sintético do TCC 1 (sementes 0 a 19) e frases plantadas, com 1.0, 2.0 e 2.1, usando os scripts históricos sem alterá-los |
| `resultado_experimentos_sinteticos.json` | resultado do script acima |
| `reproduzir_a1_formatacao_legada.py` | invólucro que executa o script portável da análise A1 publicada dentro de `formatacao_legada()` |
| `interface/gerar_respostas.py` | respostas gravadas para a conferência offline do painel |
| `interface/respostas/` | as respostas (congeladas, com a auditoria original ou reauditada com a 2.1; três sintéticas para os níveis do selo) |
| `interface/capturar.py` | capturas no Microsoft Edge sem interface, a partir do disco |
| `interface/capturas/` | 11 capturas |
| `interface/build/` | página construída por `frontend/vite.offline.config.js`; não versionada (`.gitignore`), reconstruível pelos comandos abaixo |

## Reprodução

Na raiz do repositório:

```
python -B avaliacao/reauditoria_auditor_21_2026-12-02/reauditar.py
python -B avaliacao/reauditoria_auditor_21_2026-12-02/experimentos_sinteticos.py
python -B avaliacao/reauditoria_auditor_21_2026-12-02/interface/gerar_respostas.py
cd frontend && npx vite build --config vite.offline.config.js && cd ..
python -B avaliacao/reauditoria_auditor_21_2026-12-02/interface/capturar.py
```

Os campos de data e de SHA-256 do código podem diferir; os demais devem coincidir. A captura
usa um navegador Chromium: o Edge no caminho padrão do Windows ou outro indicado na variável de
ambiente `FUNDIA_NAVEGADOR`; a página construída abre do disco, sem servidor
(`--allow-file-access-from-files`).

## SHA-256 dos arquivos produzidos

| Arquivo | SHA-256 |
|---|---|
| `reauditar.py` | `e179500d2c954a3e2a6267a12a6206502b762247ce6629c92449afa583389856` |
| `resultado_reauditoria.json` | `fc42458ca1a19fed6039a4f3cd1cf0a2ed77c3fdcc350a1652d8530639319f52` |
| `experimentos_sinteticos.py` | `66de98aa93c6db542c9165d3264ab1107ce90241e37f37b6e54995c2c2d007fa` |
| `resultado_experimentos_sinteticos.json` | `99577c7bf2e74709b8b6c48ca439c4aa55fa0521d7622e171345f62daa48acc3` |
| `reproduzir_a1_formatacao_legada.py` | `eb412b77bf2a0c7e844894bc1dbffdfb82f4669d5978848b3496f066109b9b6f` |
| `interface/gerar_respostas.py` | `32f6420a57690c4d649c5337d68c68556177e2cb4f2056a4d26538bf9c631463` |
| `interface/capturar.py` | `fd4ae18264a532bc1869648af5bcf0c1059133694fb0d8a57c0266fec64f8058` |
| `interface/respostas/wege3_r3_historica.json` | `82518cf9a5da08aed8feba853c42265688e38d153e9c103c93e5c4146afd4ac8` |
| `interface/respostas/wege3_r3_v21.json` | `8a48dbe26ee0e083beb04d8461478f5277db51f8e17c2c2462b6855a5c5d25da` |
| `interface/respostas/bbas3_r3_v21.json` | `8dffc00a3a97a778d81e85a5d872bbdab8ff14d0e008323831c0c0a732c742d2` |
| `interface/respostas/zamp3_r3_v21.json` | `b46b57e53d340d7f956dd9b564242c1966eb15f1df1189abf18c7e174a367a42` |
| `interface/respostas/zamp3_pos_prompt2_v21.json` | `3a1729ccdfe29e7ff0bfd08a9fcf4d2b96a25ea60cc4f1ea70606edfdcc412f1` |
| `interface/respostas/zamp3_exploratoria_v21.json` | `4150163746bf005bf232444a38108650c60c81bcce118dd2668f87fbdd2378ea` |
| `interface/respostas/bbas3_r1_historica_v10.json` | `31ae3381d6c98426ce6d88dcf29cfd349c3fb44f6a70d7eccd4cd25853d7ece7` |
| `interface/respostas/sintetica_laranja.json` | `48ce1f554266ee4546747f328afd3b1194d4a4f55f00686fa495ff2b0d50677e` |
| `interface/respostas/sintetica_vermelha.json` | `d9dc60eeb177444342f0a460fa7951453c8dfe53c10e658d81d27b2b809dd090` |
| `interface/respostas/sintetica_neutra.json` | `dbae77ba2923b396c57d68097f63e56ad962f29b02d9aee2adbfb95da8c62920` |
| `interface/capturas/01_wege3_r3_historica_auditor_2_0.png` | `ebe457b936cc978d1ba721e67c02d8c7ae9e2a65892e51d3491676bbdef884b4` |
| `interface/capturas/02_wege3_r3_auditor_2_1.png` | `50c1cb33142089c8cb45984e68845fb44607f129c3d3f71905523405ce3ace92` |
| `interface/capturas/03_wege3_r3_auditor_2_1_todos.png` | `e38bd45c5525bf18c6f32202726d1366c104a65e374bd1e752ba7198447e4ec9` |
| `interface/capturas/04_bbas3_r3_auditor_2_1.png` | `38ed81641a8fe0c6afb8c826b24ba11f115480699c31a4eba89b42fbc28c4ad6` |
| `interface/capturas/05_zamp3_r3_auditor_2_1.png` | `408479749872c4d357778943ee8ff59cee084244dcab9661565dad86968bcadd` |
| `interface/capturas/06_zamp3_pos_prompt2_auditor_2_1.png` | `c6c881516e168d6597d5b5bacd7e2a3c90afd445b0a5dfa8d8b53a68c8367121` |
| `interface/capturas/07_zamp3_exploratoria_auditor_2_1.png` | `f8a8667f3ed1b04b3fd547b750d57b4f92e9beaa46971fa927dff306d777f708` |
| `interface/capturas/08_bbas3_r1_historica_auditor_1_0.png` | `5c17bd2b7e067537629198a8c8ca48b09bba86edc0eed86e737a8d42de5ec568` |
| `interface/capturas/09_sintetica_laranja.png` | `f6638a3a3cb7d63ae36ce2bf9eeae62daf5ff96f89411c66ea88d2793f8e5caa` |
| `interface/capturas/10_sintetica_vermelha.png` | `af415f77ef27f8687215c5f000412981f4269613c8dd87bff870a2807ea2fa4e` |
| `interface/capturas/11_sintetica_neutra.png` | `cc5ff119d0ec280c532d29ed923247d8f89f8e1ee6e1b901f9485fff69234d78` |

As capturas PNG não são reproduzíveis byte a byte (dependem do navegador e das fontes); seus
SHA-256 só identificam os arquivos desta execução.
