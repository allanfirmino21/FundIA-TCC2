<!-- Cópia para publicação de redacao_tcc2/relatorios/DIAGNOSTICO_ETAPA5_3.md (pasta privada de
redação), na versão aprovada, com o adendo de 04/12/2026, 16h25, anterior à execução. SHA-256 do
original: 4d9b5fb4e8f3ca1ca966d84c7e93de53d6fac6bcae36043a0cc468c3b7b621ec. Única alteração: na
Seção 12, o caminho local da pasta temporária da sessão foi substituído por
"<pasta temporária da sessão>", por conter dados da máquina do autor. -->

# Diagnóstico da Etapa 5.3: demonstração bancária na interface (A.3)

**Data:** 04/12/2026.
**Item do parecer:** A.3 do parecer do orientador de 30/11/2026 ("A tela de um banco").
**Natureza:** diagnóstico técnico e documental. Nenhuma alteração no código, na interface, nos
artefatos históricos, na monografia ou no Overleaf; nenhuma chamada a modelo; nenhum commit ou push.
**Situação da monografia:** v6, Etapa 4.2 (85 páginas), sem alteração.

---

## 0. Síntese

1. **A interface real já sabe exibir um banco, e isso pode ser capturado sem alterar nada.** A
   página de conferência offline criada na Etapa 3.2 (`frontend/offline.html`, `src/offline.jsx`)
   renderiza o componente real `Analise` a partir de respostas gravadas. Uma delas é a resposta da
   BBAS3 na terceira rodada da validação manual (`bbas3_r3_v21.json`). Num teste feito neste
   diagnóstico, na pasta temporária da sessão, a página foi construída e capturada sem nenhuma
   mudança de código: a tela mostra o cartão "Receitas de Intermediação Financeira", o cartão
   "Depósitos" no lugar da dívida líquida e o EBITDA sem valor (Seção 3.4).
2. **A premissa do parecer vale em parte.** O cartão de depósitos existe e explica por que não se
   fala em dívida líquida. O EBITDA, porém, aparece só com um traço, sem o texto "não aplicável": a
   nota que o cálculo grava para bancos não é exibida, e a explicação do cartão continua a genérica.
   A captação no mercado aberto não tem cartão; aparece só no texto da narrativa. A Seção 3.1.2 da
   monografia já descreve isso corretamente ("o EBITDA aparece sem valor").
3. **Os componentes determinísticos se reexecutam.** Com o código atual (v1.1.0) e o documento
   congelado da BBAS3, o cálculo reproduz as métricas gravadas, exceto seis textos em que a correção
   A.2 trocou "bilhões" por "bilhão" (valores de 1,00 a 1,99); nenhum aparece nos cartões nem na
   narrativa. O auditor 2.1 reexecutado dá 48 de 48 conformes, selo verde, como na resposta gravada.
4. **Recomendação:** demonstração por renderização offline da execução histórica, com a página
   offline existente, sem alterar código: construção numa pasta nova, captura real no navegador sem
   interface e uma verificação de reexecução registrada. Uma figura na Seção 4.1, rotulada como
   reprodução offline. No parecer, o A.3 fica **parcialmente atendido (adaptado)**, como já decidido
   em 03/12/2026.
5. **Execução estimada:** de 1,5 a 2,5 horas.

---

## 1. Pedido original do orientador

Parecer de 30/11/2026, item A.3, resumido: falta a captura da interface para o BBAS3, com o cartão
de depósitos no lugar da dívida líquida e o EBITDA "não aplicável". O pedido responde à preocupação
setorial da banca do TCC 1, "custa uma execução da aplicação" e permitiria fechar o objetivo (c) com
menos ressalvas, porque a Seção 3.1.2 diz que essa função não foi exercitada.

Restrições posteriores ao parecer, já registradas:

- **Descontinuação:** desde 01/12/2026, `gemini-2.5-flash` é atendido por `gemini-3.5-flash-lite`
  (`DIAGNOSTICO_D1.md`, adendos). Uma execução ao vivo hoje não usaria o modelo avaliado, e a
  interface não mostra qual modelo respondeu.
- **Decisão do autor de 03/12/2026** (`PLANEJAMENTO_ETAPA5.md`, Seção 3): A.3 adaptado para
  demonstração bancária offline, identificada como tal, e registrado na matriz do parecer como
  parcialmente atendido (adaptado), não como atendido.
- **Execução ao vivo:** fora do escopo; se o autor quiser mostrá-la na defesa, só como complemento
  declarado.

## 2. Inventário dos artefatos

### 2.1 Validação manual da BBAS3 (ITR de 30/06/2026, versão 1)

Pasta `avaliacao/validacao_manual/`. Cada subpasta tem o documento congelado (`.txt`, com SHA-256),
`execucao.json`, `resultado_analisar.json` (a resposta completa de `/analisar`), `narrativa.md` e
`auditoria.json`.

| Subpasta | Execução (UTC) | Papel | Auditor gravado |
|---|---|---|---|
| `BBAS3_ITR_2026-06-30_v1` | 23/09/2026 00h23 | rodada inicial | 1.0 |
| `BBAS3_ITR_2026-06-30_v1_pos_prompt2` | 26/09/2026 03h33 | intermediária | 2.0 |
| `BBAS3_ITR_2026-06-30_v1_final` | 26/09/2026 21h35 | **segunda rodada** (`e4d96e1`) | 2.0 |
| `BBAS3_ITR_2026-06-30_v1_pos_decomposicao` | 26/09/2026 23h57 | primeira tentativa da decomposição, fora das rodadas | 2.0 |
| `BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2` | 27/09/2026 01h11 | **terceira rodada** (versão validada) | 2.0 (43/48, 5 divergentes) |

**Correção ao planejamento:** a Seção 3 de `PLANEJAMENTO_ETAPA5.md` cita `_v1_final` como "a
narrativa final da validação manual". Pelo Apêndice D e por `RELATORIO_correcao_causalidade.md`, a
`_v1_final` é a segunda rodada; a terceira, validada, é a `_pos_decomposicao_v2`. A demonstração
deve usar a terceira.

Fatos da terceira rodada, conferidos na resposta gravada:

- documento congelado com SHA-256 `96c32123…`, igual ao registrado ao lado;
- receita principal "Receitas de Intermediação Financeira", R$ 160,75 bilhões (+7,7%); lucro
  líquido R$ 6,36 bilhões (−18,0%);
- `ebitda.valor_atual` e `margem_pct` = `nao_aplicavel`, com nota explicativa;
- `endividamento`: dívida bruta e líquida `nao_aplicavel`; depósitos R$ 954,02 bilhões (+6,2%);
  captação no mercado aberto R$ 845,41 bilhões; caixa R$ 65,02 bilhões;
- narrativa com parágrafo sobre por que a dívida líquida não se aplica a bancos e com depósitos e
  mercado aberto (seção "Saúde do caixa e dívidas").

### 2.2 Interface offline da reauditoria (Etapa 3.2, 02/12/2026)

| Artefato | Situação |
|---|---|
| `frontend/offline.html`, `frontend/src/offline.jsx`, `frontend/vite.offline.config.js` | versionados no commit `dd8e60a`; fora do build da aplicação (`vite.config.js`) |
| `avaliacao/reauditoria_auditor_21_2026-12-02/interface/respostas/bbas3_r3_v21.json` | resposta da terceira rodada com a auditoria refeita pelo auditor 2.1; SHA-256 `8dffc00a…`, igual ao do `REGISTRO.md` da reauditoria |
| `.../interface/build/` | página construída em 02/12; não versionada, reconstruível |
| `.../interface/capturas/04_bbas3_r3_auditor_2_1.png` | captura existente da BBAS3, **só do painel de auditoria** (parâmetro `so=auditoria`); não mostra os cartões |
| `.../interface/capturas/08_bbas3_r1_historica_auditor_1_0.png` | rodada inicial, auditor 1.0; não representa a versão validada |
| `.../interface/capturar.py` | capturas no Microsoft Edge sem interface, a partir do disco |

A faixa no alto da página offline exibe o campo `_conferencia_offline` da resposta; para a BBAS3:
"Conferência offline: BBAS3, 3ª rodada: narrativa congelada reauditada offline com o auditor 2.1".

### 2.3 Outros

- `avaliacao/execucao_exploratoria_2026-10-18/BBAS3/` (`resultado.json`, `narrativa.md`): execução
  fora de protocolo, de 18/10/2026; não passou por leitura manual e não é a candidata adequada.
- Capturas da demonstração de 11/11/2026 (Figuras 2 a 4): WEGE3, versão documentada.

## 3. Diagnóstico técnico

### 3.1 Identificação e tratamento de instituições financeiras

Em `modulos/metricas.py` (`calcular_metricas`):

- **Identificação:** `eh_banco` é verdadeiro quando a descrição da receita principal contém
  "Intermediação Financeira" (plano de contas bancário da CVM). "Depósitos" não identifica banco,
  porque há empresas comerciais com subcontas desse nome.
- **Receita:** "Receitas de Intermediação Financeira" (ou "da Intermediação") como receita
  principal.
- **EBITDA:** não calculado; `valor_atual` e `margem_pct` = `nao_aplicavel`, com `nota`.
- **Endividamento:** dívida bruta e líquida `nao_aplicavel`; no lugar, depósitos (com anterior e
  variação), captação no mercado aberto (conta 2.02.02, sem anterior) e caixa; `criterio` e `nota`
  explicam a substituição. Os destaques textuais registram depósitos e captação.

### 3.2 O que a interface mostra (`frontend/src/components/Analise.jsx`)

| Elemento | Banco | Observação |
|---|---|---|
| Cartão 1 | rótulo = descrição da receita ("Receitas de Intermediação Financeira") | explicação genérica de receita |
| Cartão 2 | lucro líquido | igual às demais empresas |
| Cartão 3 | **Depósitos**, com variação e barras, quando `endividamento.depositos` existe | explicação visível: "a principal fonte de recursos de um banco (por isso não se fala em dívida líquida)"; dica ao passar o mouse |
| Cartão 4 | **EBITDA (aproximado)** com um traço | a função `val` converte `nao_aplicavel` em traço; a `nota` do EBITDA não é exibida; a explicação visível é a genérica, sobre a operação do negócio |
| Captação no mercado aberto | sem cartão | aparece só se a narrativa a citar (na terceira rodada, cita) |
| Narrativa | sete seções; lista só para linhas com "- " | a narrativa da BBAS3 usa "*" em duas linhas, que aparecem com o asterisco literal |
| Painel de auditoria | selo por classe (auditor 2.1) | na resposta gravada: 48 de 48, verde |

### 3.3 Compatibilidade dos artefatos com a interface e o auditor atuais

- `bbas3_r3_v21.json` foi gerado em 02/12/2026 com o código da v1.1.0 e já tem a auditoria 2.1. A
  interface atual (commit `dd8e60a`) lê o selo por classe dessa resposta; o código do componente não
  mudou depois disso.
- A resposta histórica da terceira rodada, com a auditoria 2.0 gravada (43/48), também é legível:
  o painel aplica a regra antiga, com aviso, a respostas sem selo. Ela não está entre as respostas
  da página offline; usá-la exigiria uma resposta nova numa pasta nova (alternativa B).

### 3.4 Carregar a narrativa histórica na interface real, sem modelo

Teste de viabilidade feito neste diagnóstico, só na pasta temporária da sessão:

- `npx vite build --config vite.offline.config.js --outDir <pasta temporária>`: a opção `--outDir`
  muda o destino sem editar a configuração; o build de 02/12 na pasta da reauditoria ficou intacto;
- captura no Edge sem interface, `offline.html?r=bbas3_r3_v21`, janela de 1280 × 1500, sem
  `so=auditoria`;
- resultado: faixa "Conferência offline…", cabeçalho (BBAS3, 2026-06-30, ITR, Consolidado), os
  quatro cartões descritos na Seção 3.2, o resumo executivo e as seções da narrativa, inclusive
  "Caixa e Dívidas" com depósitos e mercado aberto.

Nenhum arquivo do projeto foi alterado. A página offline não é a aplicação completa: não tem a barra
lateral, não executa o fluxo (busca, download, extração, geração) e os botões que dependem da API
não funcionam. Abrir a página direto do disco exige um navegador com permissão para arquivos locais
(como nas capturas) ou um servidor estático local, sem API.

### 3.5 Reexecução dos componentes determinísticos

Teste somente leitura (sem gravar arquivos), com o código atual e o documento congelado da terceira
rodada:

| Componente | Resultado |
|---|---|
| Extração e `calcular_metricas` | iguais a `dados_extraidos` gravado, exceto 6 textos com "R$ 1,xx bilhões" que passaram a "bilhão" pela correção A.2, em `demonstracoes_resumidas` e `decomposicao_resultado`; nenhum aparece nos cartões nem na narrativa |
| `auditar_narrativa`, versão 2.1 (padrão) | 48/48, verde, igual à resposta `bbas3_r3_v21.json` |
| `auditar_narrativa`, versão 2.0 | 43/48, 5 divergentes, igual à auditoria gravada da terceira rodada |
| Geração da narrativa | não reexecutável com o modelo avaliado (descontinuado); fora do escopo |

## 4. Alternativas de demonstração

| Alternativa | O que faz | Mudança no código | Atende | Riscos |
|---|---|---|---|---|
| **A. Página offline existente** (recomendada) | constrói a página da Etapa 3.2 numa pasta nova (`--outDir`) e captura `bbas3_r3_v21` inteira; registra a reexecução determinística | nenhuma; só scripts novos na pasta da demonstração | interface real, artefato histórico, rótulo offline na própria tela | a faixa usa o rótulo da reauditoria ("Conferência offline… reauditada com o auditor 2.1"), sem data e modelo, que vão na legenda |
| B. Entrada offline nova, isolada | cria `demonstracao_bancaria.html`, `.jsx` e configuração própria, com resposta nova (narrativa e métricas gravadas, auditoria 2.1) e faixa "Reprodução offline da execução de 27/09/2026 (Gemini 2.5 Flash)…" | três arquivos novos em `frontend/`, sem tocar nos existentes | igual a A, com rótulo mais preciso | mais código para revisar; arquivos novos no repositório do sistema |
| C. Aplicação completa com resposta simulada pela API | servir a resposta gravada pelo `api.py` | altera o comportamento do servidor | mostraria a barra lateral | mistura demonstração e sistema; não recomendado |
| D. Execução ao vivo | rodar a aplicação | nenhuma | fluxo completo | usaria `gemini-3.5-flash-lite` e o ITR mais recente, fora das avaliações; contraria a decisão de 03/12 |
| E. Reaproveitar capturas existentes | 04 (só auditoria) ou 08 (rodada inicial) | nenhuma | não | não mostram os cartões bancários da versão validada |

**Adaptação opcional, não recomendada nesta etapa:** exibir "não aplicável" e a nota do EBITDA no
cartão quando o valor for `nao_aplicavel` (cerca de três linhas em `Analise.jsx`). Riscos: muda a
interface publicada na v1.1.0, depois das avaliações, exige nova versão e faz a captura mostrar uma
interface que nunca foi a avaliada. Melhor registrar como limitação e trabalho futuro.

## 5. Recomendação

Alternativa A. É a mais simples, não altera código, usa o componente real e a resposta histórica da
versão validada, e a própria tela traz o rótulo de conferência offline. A distinção pedida fica
assim:

| Componente | Origem na demonstração |
|---|---|
| Narrativa | **armazenada**: gerada em 27/09/2026 pelo Gemini 2.5 Flash, terceira rodada |
| Métricas dos cartões | **armazenadas**; **reexecutadas** com o código atual para conferência, iguais nos valores exibidos |
| Auditoria | **reexecutada** com o auditor 2.1 (gravada na resposta de 02/12 e conferida de novo) |
| Renderização | **componente real** da interface (`Analise.jsx`), na página offline |
| Fluxo da aplicação (busca, download, geração) | **não executado** |

## 6. Roteiro de execução (após aprovação)

1. Criar `avaliacao/demonstracao_bancaria_2026-12/`.
2. Construir a página offline com `--outDir` para `build/` dessa pasta (fora do git, como o build da
   reauditoria), sem editar a configuração.
3. Script `capturar.py` próprio da pasta, com as mesmas opções do Edge da Etapa 3.2: tela de
   resultado (topo, para a figura), página inteira e painel de auditoria (para a defesa).
4. Script `verificar_reexecucao.py`: recalcula métricas e auditoria a partir do documento congelado,
   compara com a resposta gravada e grava o resultado em JSON (valores dos cartões, diferenças de
   formatação, 48/48).
5. Conferir as capturas: legibilidade, ausência de edição, faixa visível; recorte contíguo para a
   figura, se necessário.
6. `LEIAME.md` com origem de cada componente, comandos e uso na defesa; manifesto SHA-256.
7. Atualizar `PLANEJAMENTO_ETAPA5.md` (incluindo a correção da pasta da terceira rodada) e
   `PREPARACAO_DEFESA_V5.md`.

## 7. Incorporação à monografia (Etapa 5.5)

### 7.1 Local e figuras

- **Seção 4.1**, depois do parágrafo que apresenta as Figuras 3 e 4: é onde a monografia mostra a
  interface. **Uma figura** basta: a tela de resultado da BBAS3, com a faixa offline, o cabeçalho,
  os quatro cartões e o resumo, e, se couber, o início do cartão "Caixa e Dívidas".
- A figura entra como Figura 5; a atual Figura 5 (cascata da BBAS3) e a Figura 6 passam a 6 e 7. As
  remissões no texto e em `PREPARACAO_DEFESA_V5.md` precisam acompanhar.

O que a figura deve evidenciar: a receita de intermediação financeira como receita principal; o
cartão de depósitos com a explicação sobre a dívida líquida; o EBITDA sem valor; a faixa de
conferência offline.

### 7.2 Redação proposta

Seção 3.1.2, último parágrafo. Trecho atual: "Ficaram de fora o relatório em PDF, os *downloads*, o
acesso ao portal da CVM, o tipo DFP, a reutilização do *cache* e os bancos, e a narrativa não passou
por leitura manual (Quadro [m3])." Proposta:

> Ficaram de fora o relatório em PDF, os *downloads*, o acesso ao portal da CVM, o tipo DFP e a
> reutilização do *cache*, e a narrativa não passou por leitura manual (Quadro [m3]). A tela de um
> banco foi registrada depois, por renderização offline de uma execução histórica (Seção 4.1).

Seção 4.1, parágrafo novo depois do parágrafo das Figuras 3 e 4:

> A tela de um banco (Figura [b]) foi registrada em [data] por renderização offline da resposta
> gravada da BBAS3 na terceira rodada da validação manual (27/09/2026, Gemini 2.5 Flash), com o
> componente real da interface e a auditoria refeita pelo auditor 2.1, sem nova chamada ao modelo,
> que foi descontinuado depois das avaliações. A receita principal é a de intermediação financeira,
> o cartão de depósitos substitui o de dívida líquida, com a explicação de que o indicador não se
> aplica, e o EBITDA aparece sem valor, sem o texto de não aplicável. Recalculadas com o código
> atual, as métricas exibidas são as mesmas da resposta gravada. A figura mostra a apresentação, não
> uma execução nova do fluxo.

Legenda e nota:

> **Figura [b]: Tela de resultado da aplicação web para um banco (BBAS3), em renderização offline
> de execução histórica.**
>
> Nota: captura de [data] da página de conferência offline, que renderiza o componente de resultado
> da aplicação com a resposta gravada em 27/09/2026 (ITR de 30/06/2026, versão 1; narrativa do
> Gemini 2.5 Flash), sem nova execução da análise nem chamada ao modelo; auditoria refeita com o
> auditor 2.1. Recorte contíguo, sem edição.

Apêndice D, parágrafo da reauditoria: acrescentar a pasta da demonstração e o commit, se publicada.

### 7.3 Atendimento ao pedido e limitações que permanecem

- **Atende:** captura real da interface para um banco, com o cartão de depósitos e o EBITDA sem
  valor; exercita a exibição de uma instituição financeira, que a Seção 3.1.2 dava como não
  exercitada.
- **Não atende integralmente:** não é "uma execução da aplicação"; o fluxo não roda, a narrativa é
  armazenada e o EBITDA aparece com traço, não como "não aplicável". Na matriz: **parcialmente
  atendido (adaptado)**, com a justificativa da descontinuação.
- **Objetivo (c):** a ressalva diminui (bancos passam a ter tela registrada), mas não some: a
  demonstração funcional continua sendo a de 11/11/2026, da WEGE3.

## 8. Defesa

- **Mostrar:** a página offline aberta por servidor estático local, sem API, com a BBAS3 inteira e o
  painel de auditoria; anunciar "renderização offline de uma resposta gravada em 27/09/2026, sem
  execução ao vivo".
- **Pergunta provável, "por que não rodou ao vivo?":** o modelo avaliado foi descontinuado em
  01/12/2026; uma execução hoje usaria outro modelo e o ITR mais recente, fora das avaliações; os
  componentes determinísticos foram reexecutados e conferem.
- **Pergunta provável, "por que o EBITDA aparece com traço?":** o cálculo marca o EBITDA como não
  aplicável a bancos e grava a explicação, mas o cartão mostra só um traço; é uma limitação de
  exibição registrada, sem efeito sobre os números.
- **Quadro de números:** depósitos, receita, lucro e 48/48 da reauditoria 2.1.

## 9. Limitações

1. Renderização offline: sem fluxo da aplicação, sem barra lateral e com botões dependentes da API
   inativos.
2. Narrativa armazenada, de modelo descontinuado; não regenerável com o mesmo modelo.
3. EBITDA exibido com traço, sem o texto "não aplicável"; captação no mercado aberto sem cartão.
4. Duas linhas da narrativa com "*" literal, por causa da regra de lista do componente.
5. A faixa da página usa o rótulo da reauditoria (alternativa A); data e modelo ficam na legenda.
6. Um único banco e um único documento.

## 10. Decisões que dependem do autor

| Nº | Decisão | Opções | Recomendação |
|---|---|---|---|
| D1 | Caminho da demonstração | (a) página offline existente, sem alterar código; (b) entrada offline nova, isolada, com faixa própria | **(a)** |
| D2 | Resposta exibida | (a) `bbas3_r3_v21` (terceira rodada, auditoria 2.1); (b) terceira rodada com auditoria 2.0 gravada (exige D1 = b) | **(a)** |
| D3 | EBITDA "não aplicável" no cartão | (a) não alterar a interface; registrar a limitação; (b) alteração mínima em `Analise.jsx`, com nova versão | **(a)** |
| D4 | Figuras na monografia | (a) uma figura em 4.1; capturas extras só para a defesa; (b) duas figuras (tela e painel) | **(a)** |
| D5 | Verificação de reexecução | (a) script e resultado gravados na pasta da demonstração; (b) só menção no texto | **(a)** |
| D6 | Build da página | (a) fora do git, reconstruível, como na reauditoria; (b) versionado | **(a)** |
| D7 | Correção da pasta da terceira rodada no planejamento | registrar na atualização do `PLANEJAMENTO_ETAPA5.md` | **registrar** |
| D8 | Publicação no repositório público | decidir depois da revisão, em autorização própria | **depois** |

## 11. Estimativa de tempo

| Passo | Tempo |
|---|---|
| Pasta, build com `--outDir` e capturas | 30 min |
| Verificação de reexecução | 20 min |
| Conferência visual e recorte da figura | 20 min |
| `LEIAME.md`, manifesto e relatório curto | 30 min |
| Planejamento e preparação da defesa | 20 min |
| **Total** | **de 1,5 a 2,5 horas** |
| Texto na monografia (Etapa 5.5: 3.1.2, 4.1, figura, renumeração) | cerca de 30 min |

## 12. Restrições cumpridas

- Nenhuma chamada a modelo, nenhuma narrativa nova, nenhum experimento novo.
- Nenhuma alteração em código, interface, artefatos históricos, monografia ou Overleaf; nenhum
  commit ou push.
- Testes de viabilidade só na pasta temporária da sessão: build da página offline e duas capturas
  (em `<pasta temporária da sessão>\teste_a3\`)
  e a reexecução somente leitura das métricas e da auditoria. No projeto, só este relatório.

---

## Adendo de 04/12/2026, 16h25: decisões e ajustes aprovados antes da execução

O texto acima foi preservado sem alteração; a versão anterior a este adendo está em
`versoes_anteriores/relatorios_pre_adendo_etapa5_3_2026-12-04/`.

**Decisões.** O autor aprovou as oito decisões da Seção 10 nas opções recomendadas: página offline
existente, sem alterar código; resposta `bbas3_r3_v21.json`; cartão do EBITDA sem alteração; uma
figura na monografia; verificação de reexecução gravada; build fora do git; correção da pasta da
terceira rodada no planejamento; publicação só com autorização própria. O A.3 continua
**parcialmente atendido (adaptado)**.

**Ajustes, registrados antes da execução:**

1. **Figura da monografia:** recorte contíguo com a faixa de conferência offline, o cabeçalho e os
   quatro cartões superiores, priorizando a legibilidade na largura útil da página.
2. **Capturas adicionais:** página integral e painel de auditoria, preservados para a defesa e uma
   eventual publicação.
3. **Seção 3.1.2:** os bancos **permanecem** na lista do que a demonstração de 11/11/2026 não
   exercitou. A proposta da Seção 7.2, que os retirava da lista, fica substituída: acrescenta-se uma
   frase dizendo que a apresentação dos indicadores bancários foi demonstrada depois, por
   renderização offline.
4. **Auditores:** o texto distingue o resultado histórico do auditor 2.0 na terceira rodada (43 de
   48 conformes, cinco divergentes) do resultado da reauditoria com o auditor 2.1 (48 de 48).
5. **Modelo e datas:** a execução registrou só o modelo **pedido** (`modelo_llm_narrativa` =
   `gemini-2.5-flash` em `execucao.json`); o modelo devolvido pela API não foi registrado. As datas
   levam o fuso: a narrativa da terceira rodada foi gerada em 27/09/2026, às 01h11 UTC, isto é, em
   26/09/2026, às 22h11 no horário de Brasília (UTC−3). As menções a "27/09/2026" sem fuso nas
   Seções 5, 7 e 8 deste diagnóstico ficam corrigidas por esta forma.
