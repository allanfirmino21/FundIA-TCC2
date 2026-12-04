# Demonstração bancária offline (A.3): BBAS3 na interface do FundIA

Capturas da tela de resultado do FundIA para um banco (BBAS3), feitas em 04/12/2026 por
**renderização offline de uma execução histórica**. Atende, de forma adaptada, ao item A.3 do
parecer do orientador de 30/11/2026. Não houve execução nova da análise nem chamada a modelo; o
modelo usado na execução original foi descontinuado em 01/12/2026.

## O que é cada parte

| Parte | Origem |
|---|---|
| Narrativa | **armazenada**: terceira rodada da validação manual, gerada em 27/09/2026, 01h11 UTC (26/09/2026, 22h11 em Brasília, UTC−3). Modelo **pedido**: `gemini-2.5-flash`; modelo **devolvido** pela API: não registrado |
| Métricas dos cartões | **armazenadas** na resposta histórica; **reexecutadas** com o código atual para conferência (valores exibidos idênticos) |
| Auditoria exibida | **reexecutada** com o auditor 2.1 (gravada em 02/12/2026 na resposta `bbas3_r3_v21.json` e conferida de novo): 48 de 48 conformes. Resultado histórico do auditor 2.0 na mesma narrativa: 43 de 48, com 5 divergentes |
| Tela | **componente real** da interface (`frontend/src/components/Analise.jsx`), na página de conferência offline da Etapa 3.2 (`frontend/offline.html`, `src/offline.jsx`) |
| Fluxo da aplicação | **não executado** (busca, download, extração na aplicação, geração) |

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `RELATORIO_DEMONSTRACAO_BANCARIA.md` | metodologia, resultados, limitações e proposta de incorporação à monografia |
| `capturar.py` | capturas no Microsoft Edge sem interface, a partir do disco |
| `capturas/figura_monografia_bbas3.png` | recorte contíguo para a monografia: faixa de conferência offline, cabeçalho e os quatro cartões (2416 × 992 px) |
| `capturas/bbas3_topo_janela.png` | captura da janela da qual a figura foi recortada |
| `capturas/bbas3_pagina_integral.png` | página inteira, para a defesa |
| `capturas/bbas3_painel_auditoria.png` | painel de auditoria inteiro (48 números), para a defesa |
| `capturas.json` | parâmetros, dimensões, SHA-256 e versão do navegador de cada captura |
| `verificar_reexecucao.py` | conferência dos hashes históricos e reexecução de extração, métricas e auditores 2.0 e 2.1 |
| `verificacao_reexecucao.json` | resultado da conferência, com as seis diferenças de formatação e as versões usadas |
| `.gitignore` | mantém `build/` fora do git |
| `SHA256_MANIFESTO.txt` | SHA-256 dos arquivos acima, exceto o próprio manifesto |

## Artefatos históricos usados (somente leitura)

- `avaliacao/validacao_manual/BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2/` (terceira rodada):
  documento congelado, `resultado_analisar.json`, `narrativa.md`, `auditoria.json`,
  `execucao.json`. Hashes conferidos contra o `.sha256` do documento e contra
  `avaliacao/validacao_manual/RELATORIO_correcao_causalidade.md`.
- `avaliacao/reauditoria_auditor_21_2026-12-02/interface/respostas/bbas3_r3_v21.json`. Hash
  conferido contra o `REGISTRO.md` da reauditoria.

A pasta `_v1_final` é a segunda rodada, não a terceira.

## Como reproduzir

Requisitos usados: Python 3.12 com Pillow 11.0.0 e pdfplumber 0.11.9; Node.js 20.16.0 com as
dependências de `frontend/package-lock.json` (Vite 8.1.3, React 19.2.7); Microsoft Edge 158 (outro
Chromium pela variável `FUNDIA_NAVEGADOR`). Código do FundIA no estado do commit `ec632c2`, sem
alterações em `modulos/`, `frontend/` ou `config.py`.

1. **Reconstruir a página** (o build fica fora do git), em `frontend/`, sem editar a configuração:

   ```
   npx vite build --config vite.offline.config.js --outDir ../avaliacao/demonstracao_bancaria_2026-12/build
   ```

   O pacote JavaScript gerado em 04/12/2026 é idêntico ao da Etapa 3.2 (SHA-256 em
   `verificacao_reexecucao.json`, campo `versoes.build_sha256`).
2. **Capturas**, na raiz do projeto:
   `python -I avaliacao/demonstracao_bancaria_2026-12/capturar.py`.
   As imagens novas terão outro SHA-256 se mudarem o navegador ou as fontes do sistema; o
   conteúdo é conferido visualmente.
3. **Verificação**, na raiz do projeto:
   `python -I -B avaliacao/demonstracao_bancaria_2026-12/verificar_reexecucao.py`. Espera-se
   `CONFERE`; só o carimbo `executado_em_utc` muda.
4. `sha256sum -c SHA256_MANIFESTO.txt`, nesta pasta.

## Uso na defesa

1. Reconstruir a página (passo 1), se `build/` não existir.
2. Servir a página localmente, sem API e sem internet, na raiz do projeto:

   ```
   python -m http.server 8765 --bind 127.0.0.1 --directory avaliacao/demonstracao_bancaria_2026-12/build
   ```

3. Abrir `http://127.0.0.1:8765/offline.html?r=bbas3_r3_v21` no navegador. Para mostrar só o
   painel de auditoria, acrescentar `&so=auditoria`.
4. Anunciar: "renderização offline de uma resposta gravada em 27/09/2026 (UTC), sem execução ao
   vivo; a auditoria exibida é a do auditor 2.1".

Teste feito em 04/12/2026: a página abriu pelo servidor local sem erros no console, e as únicas
requisições foram aos arquivos locais do build. Na página offline, os botões do documento analisado
e do PDF dependem da API e não funcionam; a exportação da trilha em CSV é feita no próprio
navegador; os links para a CVM exigem internet.

## Uso de inteligência artificial

Scripts, capturas e relatório foram preparados pelo autor com apoio de Claude, da Anthropic, em
sessão do Claude Code.
