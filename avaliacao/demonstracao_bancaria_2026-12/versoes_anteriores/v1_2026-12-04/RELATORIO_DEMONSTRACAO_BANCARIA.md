# Relatório: demonstração bancária offline na interface do FundIA (A.3)

**Data:** 04/12/2026.
**Item do parecer:** A.3 do parecer do orientador de 30/11/2026 ("A tela de um banco").
**Protocolo:** `redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_3.md`, com o adendo de 04/12/2026,
16h25, registrado antes da execução (pasta privada de redação).
**Situação:** executado, aguardando revisão final do autor. No parecer, o A.3 fica **parcialmente
atendido (adaptado)**. A monografia não foi alterada; a incorporação fica para a Etapa 5.5.

---

## 1. Resultado

A tela de resultado do FundIA para um banco foi registrada com o componente real da interface, a
partir da resposta gravada da BBAS3 na terceira rodada da validação manual, sem alterar código e sem
chamar modelo. A figura para a monografia mostra:

- a faixa "Conferência offline: BBAS3, 3ª rodada: narrativa congelada reauditada offline com o
  auditor 2.1";
- o cabeçalho (Banco do Brasil S.A.; BBAS3; 2026-06-30; ITR; Consolidado);
- o cartão "Receitas de Intermediação Financeira", R$ 160,75 bilhões (+7,7%);
- o cartão do lucro líquido, R$ 6,36 bilhões (−18,0%);
- o cartão "Depósitos", R$ 954,02 bilhões (+6,2%), no lugar do de dívida líquida, com a explicação
  "a principal fonte de recursos de um banco (por isso não se fala em dívida líquida)";
- o cartão "EBITDA (aproximado)" com um traço, sem o texto "não aplicável".

A reexecução dos componentes determinísticos a partir do documento congelado confere: os valores
dos cartões são idênticos; as únicas diferenças nas métricas são seis textos de concordância
("bilhões" para "bilhão") da correção A.2, com o mesmo valor numérico; e os auditores 2.0 e 2.1
reexecutados reproduzem exatamente as auditorias gravadas.

## 2. Metodologia

### 2.1 Origem de cada componente

| Componente | Origem |
|---|---|
| Narrativa | armazenada; gerada em 27/09/2026, 01h11 a 01h13 UTC (26/09/2026, 22h11 a 22h13 em Brasília, UTC−3), na terceira rodada (`c5f4464` com alterações pendentes registradas por hash). Modelo pedido: `gemini-2.5-flash`; modelo devolvido pela API: **não registrado** |
| Métricas | armazenadas na resposta histórica; reexecutadas com o código atual para conferência |
| Auditoria exibida | auditor 2.1, gravada na resposta `bbas3_r3_v21.json` em 02/12/2026 e reexecutada hoje |
| Tela | componente real `Analise.jsx` na página de conferência offline da Etapa 3.2 |
| Fluxo da aplicação | não executado |

### 2.2 Página e capturas

- **Página:** a página offline existente, construída com
  `npx vite build --config vite.offline.config.js --outDir ../avaliacao/demonstracao_bancaria_2026-12/build`,
  sem editar a configuração. O build fica fora do git (`.gitignore` da pasta). O pacote JavaScript
  gerado é idêntico ao da Etapa 3.2 (SHA-256 `58748e2c…`).
- **Navegador:** Microsoft Edge 158.0.4370.45, sem interface, a partir do disco.
- **Janela:** 1280 pixels CSS de largura, a mesma das capturas anteriores. Em larguras menores
  (testadas: 1080 e 1180), o rótulo "Receitas de Intermediação Financeira" aparece truncado e os
  valores quebram linha. Escala de dispositivo 2, para dobrar a resolução.
- **Figura da monografia:** retângulo contíguo da captura da janela, de (36, 40) a (1244, 536)
  pixels CSS, sem outra edição; 2416 × 992 pixels, com resolução de 300 ppp registrada no arquivo.
  Na largura útil da página (cerca de 16 cm), equivale a cerca de 380 ppp.
- **Capturas longas:** página integral (2560 × 8997) e painel de auditoria (2560 × 4921). Só se
  removeu o fundo vazio abaixo do conteúdo; o fim da página (botão do PDF) e a última linha da
  trilha estão nas imagens.

Parâmetros, dimensões e SHA-256 em `capturas.json`.

### 2.3 Verificação da reexecução (`verificar_reexecucao.py`)

1. **Hashes dos artefatos históricos**, contra os registros da época: documento congelado (contra o
   `.sha256` e o `fonte_sha256` de `execucao.json`); `resultado_analisar.json`, `narrativa.md`,
   `auditoria.json` e `execucao.json` (contra `RELATORIO_correcao_causalidade.md`); e
   `bbas3_r3_v21.json` (contra o `REGISTRO.md` da reauditoria). Todos conferem.
2. **Mesma base:** a resposta da página offline tem as mesmas métricas e a mesma narrativa da
   resposta histórica da terceira rodada.
3. **Extração e métricas** reexecutadas com o código atual, comparadas campo a campo.
4. **Auditores 2.0 e 2.1** reexecutados sobre a narrativa e as métricas gravadas, comparados com as
   auditorias gravadas; e o 2.1 também sobre as métricas reexecutadas.
5. **Versões:** commit `ec632c2`, sem alterações locais em `modulos/`, `frontend/` e `config.py`;
   SHA-256 dos módulos e dos arquivos da interface; Python 3.12.6, pdfplumber 0.11.9, Pillow
   11.0.0; Node.js 20.16.0, Vite 8.1.3, React e React DOM 19.2.7, @vitejs/plugin-react 6.0.3,
   lucide-react 1.24.0.

## 3. Resultados da verificação

Situação: `CONFERE` (`verificacao_reexecucao.json`).

### 3.1 Diferenças nas métricas reexecutadas

| Campo | Gravado | Reexecutado | Valor numérico |
|---|---|---|---|
| `decomposicao_resultado.abertura_da_ancora.itens[0].contribuicao` | +R$ 1,50 bilhões | +R$ 1,50 bilhão | igual (1,50 × 10⁹) |
| `decomposicao_resultado.ponte[0].contribuicao` | +R$ 1,08 bilhões | +R$ 1,08 bilhão | igual (1,08 × 10⁹) |
| `decomposicao_resultado.ponte[0].valor_anterior` | R$ 1,64 bilhões | R$ 1,64 bilhão | igual (1,64 × 10⁹) |
| `decomposicao_resultado.resultado.variacao_absoluta` | −R$ 1,40 bilhões | −R$ 1,40 bilhão | igual (−1,40 × 10⁹) |
| `demonstracoes_resumidas.fluxo_de_caixa[2].valor_anterior` | −R$ 1,29 bilhões | −R$ 1,29 bilhão | igual (−1,29 × 10⁹) |
| `demonstracoes_resumidas.resultado[4].valor_anterior` | R$ 1,64 bilhões | R$ 1,64 bilhão | igual (1,64 × 10⁹) |

As seis são a concordância de número da correção A.2 (valores de 1,00 a 1,99 bilhão), posterior à
terceira rodada. Não há diferença numérica. Nenhuma delas aparece nos cartões ou na narrativa; no
painel de auditoria, só aparece o nome da métrica conferida, não esse texto.

### 3.2 Valores exibidos nos cartões

Os 15 campos lidos pelos cartões (receita, lucro, depósitos, dívida líquida, captação no mercado
aberto e EBITDA, com anteriores e variações) são idênticos entre a resposta gravada e a
reexecução. `endividamento.divida_liquida` e `ebitda.valor_atual` são `nao_aplicavel` nas duas.

### 3.3 Auditorias

| Auditoria | Conformes | Divergentes | Selo | Comparação |
|---|---:|---:|---|---|
| **Histórica, auditor 2.0** (gravada em 27/09/2026 UTC) | 43 de 48 | 5 | sem selo por classe | referência |
| Reexecução do auditor 2.0, hoje | 43 de 48 | 5 | sem selo por classe | idêntica à histórica |
| **Reauditoria, auditor 2.1** (gravada em 02/12/2026) | 48 de 48 | 0 | verde | referência |
| Reexecução do auditor 2.1, hoje | 48 de 48 | 0 | verde | idêntica à de 02/12 |
| Auditor 2.1 sobre as métricas reexecutadas | 48 de 48 | 0 | verde | mesmas verificações |

A tela exibe a reauditoria com o auditor 2.1, posterior às avaliações e exploratória. O resultado
da avaliação original para essa narrativa continua sendo o do auditor 2.0 (43 de 48), cujos cinco
alarmes a leitura manual mostrou serem falsos.

### 3.4 Uso na defesa

A página foi aberta por servidor estático local (`127.0.0.1`), sem erros no console e sem nenhuma
requisição além dos arquivos do build. Instruções no `LEIAME.md`.

## 4. Limitações

1. **Não é uma execução da aplicação:** o fluxo (busca, download, extração na aplicação, geração)
   não roda; a página offline não tem a barra lateral; os botões do documento e do PDF dependem da
   API. Por isso o A.3 fica parcialmente atendido.
2. **Narrativa armazenada**, de modelo descontinuado em 01/12/2026, com o modelo devolvido pela API
   não registrado; não pode ser regenerada com o mesmo modelo.
3. **EBITDA com traço**, sem o texto "não aplicável": a nota gravada para bancos não é exibida, e a
   explicação do cartão é a genérica. A interface não foi alterada, por decisão do autor.
4. **Captação no mercado aberto sem cartão**; aparece só na narrativa e na trilha de auditoria.
5. **Duas linhas da narrativa com "*" literal**, porque o componente só transforma em lista as
   linhas iniciadas por "- " (visível na página integral, não na figura).
6. **Rótulo da faixa:** é o da página da reauditoria, sem data e modelo, que ficam na legenda.
7. **Auditoria exibida é a 2.1**, exploratória; o resultado da avaliação original é o do 2.0.
8. **Um banco e um documento** (ITR de 30/06/2026, versão 1).

## 5. Proposta definitiva de incorporação à monografia (Etapa 5.5)

### 5.1 Seção 3.1.2, último parágrafo

O trecho atual fica como está, com os bancos na lista do que a demonstração de 11/11/2026 não
exercitou:

> Ficaram de fora o relatório em PDF, os *downloads*, o acesso ao portal da CVM, o tipo DFP, a
> reutilização do *cache* e os bancos, e a narrativa não passou por leitura manual (Quadro [m3]).

Acrescentar, logo depois:

> A apresentação dos indicadores de um banco foi demonstrada depois, por renderização offline de
> uma execução histórica, sem nova execução da análise (Seção 4.1).

### 5.2 Seção 4.1, parágrafo novo depois do parágrafo das Figuras 3 e 4

> A tela de um banco (Figura [b]) foi registrada em 04/12/2026 por renderização offline da resposta
> gravada da BBAS3 na terceira rodada da validação manual, gerada em 27/09/2026 (UTC) com o
> identificador `gemini-2.5-flash`, sem registro do modelo devolvido pela API. A página usa o
> componente real da interface, sem nova execução da análise nem chamada ao modelo, descontinuado
> depois das avaliações. A receita principal é a de intermediação financeira, o cartão de depósitos
> substitui o de dívida líquida, com a explicação de que o indicador não se aplica, e o EBITDA
> aparece sem valor, sem o texto de não aplicável. Recalculadas com o código atual a partir do
> documento congelado, as métricas exibidas são as mesmas da resposta gravada. A auditoria mostrada
> é a da reauditoria exploratória com o auditor 2.1 (48 de 48 valores conformes); na avaliação
> original, o auditor 2.0 marcou 43 de 48, e os cinco alarmes eram falsos (Seção 4.3). A figura
> mostra a apresentação, não uma execução nova do fluxo.

Se o autor preferir texto mais curto, a frase da auditoria pode ir para a nota da figura; o
resultado 43/48 da terceira rodada já aparece na Seção 4.3.

### 5.3 Figura, legenda e nota

Arquivo: `capturas/figura_monografia_bbas3.png` (copiar para `redacao_tcc2/figuras/` e para o
pacote do Overleaf na Etapa 5.5, com um nome no padrão da pasta, por exemplo
`figura5_interface_fundia_bbas3_offline.png`), na largura útil da página.

> **Figura [b]: Tela de resultado da aplicação web para um banco (BBAS3), em renderização offline
> de execução histórica.**
>
> Fonte: elaborado pelo autor.
>
> Nota: recorte contíguo, sem edição, de captura de 04/12/2026 da página de conferência offline,
> que renderiza o componente de resultado da aplicação com a resposta gravada da terceira rodada
> (ITR de 30/06/2026, versão 1; narrativa gerada em 27/09/2026, UTC), sem nova execução da análise
> nem chamada ao modelo. A faixa superior identifica a reprodução; a auditoria associada é a do
> auditor 2.1.

### 5.4 Renumeração das figuras e remissões (registrar agora, aplicar na Etapa 5.5)

A figura nova entra na Seção 4.1, depois da Figura 4: passa a ser a **Figura 5**; a cascata da BBAS3
(hoje Figura 5, Seção 4.2.2) passa a **6**; a pirâmide de fidelidade (hoje Figura 6, Seção 4.6)
passa a **7**.

| Local | Remissão atual | Nova |
|---|---|---|
| Capítulo 2, Seção 2.2.3, último parágrafo ("A Figura 6, na Seção 4.6, situa...") | Figura 6 | Figura 7 |
| Seção 4.2.2 ("A Figura 5 confronta essas explicações...") | Figura 5 | Figura 6 |
| Seção 4.2.2, parágrafo do qualificativo "robusta" | Figura 6 | Figura 7 |
| Seção 4.3, fim do parágrafo dos níveis (Quadro [m8] e Figura 6) | Figura 6 | Figura 7 |
| Seção 4.6 ("nenhum instrumento automático alcança a interpretação") | Figura 6 | Figura 7 |
| Seção 4.7 (frase com o Quadro [n7]) | Figura 6 | Figura 7 |
| `PREPARACAO_DEFESA_V5.md`: pergunta 3 e nota da cascata; quadro "Números para ter à mão" (BBAS3, ponte) | Figura 5 | Figura 6 |
| `PREPARACAO_DEFESA_V5.md`: resposta sobre o qualificativo "robusta" (nível 3) | Figura 6 | Figura 7 |

No LaTeX, as remissões usam `\ref{fig:5}` e `\ref{fig:6}` e se renumeram sozinhas; a figura nova
deve receber um rótulo próprio (por exemplo `fig:bbas3`), para não confundir os rótulos existentes
com os números impressos. No Markdown, os números estão escritos e precisam ser trocados. A lista
de figuras e as páginas da preparação da defesa serão conferidas contra o PDF final.

### 5.5 Matriz do parecer e Apêndice D

- Matriz: A.3 **parcialmente atendido (adaptado)**, com a justificativa da descontinuação e a
  natureza offline da demonstração.
- Apêndice D, parágrafo da reauditoria: uma oração com a pasta
  `avaliacao/demonstracao_bancaria_2026-12/`, se publicada.

## 6. Arquivos e verificações

- Capturas e parâmetros em `capturas/` e `capturas.json`; verificação em
  `verificacao_reexecucao.json`; guia em `LEIAME.md`; hashes em `SHA256_MANIFESTO.txt`.
- Hashes dos seis artefatos históricos conferidos; artefatos não alterados.
- Nenhuma chamada a modelo, narrativa nova ou experimento novo; nenhuma alteração no código, na
  interface, na monografia ou no Overleaf; nenhum commit ou push.
