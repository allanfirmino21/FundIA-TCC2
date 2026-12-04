# Evidências das fontes de preço e de câmbio

Arquivos baixados em 04/12/2026, entre 12h05 e 12h07 (horário de Brasília, UTC−3), e guardados
byte a byte como recebidos. Nenhum foi editado. Os arquivos `.html.gz` vieram comprimidos em gzip
pelo servidor e foram mantidos assim; o hash é o dos bytes recebidos.

## Preços da Gemini API (Internet Archive)

Os endereços com `id_` devolvem a página original arquivada, sem a barra de navegação do Archive.
O endereço de consulta humana é o mesmo sem `id_`.

| Arquivo | Página original | Captura do Archive (UTC) | "Last updated" na página | Endereço baixado | SHA-256 |
|---|---|---|---|---|---|
| `precos_gemini_api_wayback_20260830231358.html` | `https://ai.google.dev/gemini-api/docs/pricing` | 30/08/2026 23:13:58 | 2026-08-28 UTC | `http://web.archive.org/web/20260830231358id_/https://ai.google.dev/gemini-api/docs/pricing` | `8ea66d44da88a2c11a2ffb2956d4d01d5508559e32535a45e377d9afe8e688ec` |
| `precos_gemini_api_wayback_20260802003957.html.gz` | idem | 02/08/2026 00:39:57 | 2026-07-30 UTC | `http://web.archive.org/web/20260802003957id_/https://ai.google.dev/gemini-api/docs/pricing` | `3194be213dfb9df21596d4e2fefef2d4bb515672e7547a47a88f3e17a40eff92` |
| `precos_gemini_api_wayback_20261102112127.html.gz` | idem | 02/11/2026 11:21:27 | 2026-10-30 UTC | `http://web.archive.org/web/20261102112127id_/https://ai.google.dev/gemini-api/docs/pricing` | `796b9debf77c61fc3647b6fb7dcac77466a4cba50279a6fac4533d7edaf954ec` |
| `cache_gemini_api_wayback_20260901185550.html.gz` | `https://ai.google.dev/gemini-api/docs/caching` | 01/09/2026 18:55:50 | 2026-08-13 UTC | `http://web.archive.org/web/20260901185550id_/https://ai.google.dev/gemini-api/docs/caching` | `9a6c64f9d2420679f00ef370e51718b9f94ab6ef999d2df28e6ecb1613ee2b2e` |

As capturas foram localizadas pelo serviço de disponibilidade do Archive
(`https://archive.org/wayback/available?url=ai.google.dev/gemini-api/docs/pricing&timestamp=AAAAMMDD`),
consultado em 04/12/2026 com as datas 20260830, 20260801, 20261115 e 20261130 (as duas últimas
devolveram a captura de 02/11/2026) e, para a página de cache, com 20260830.

A cópia de 30/08/2026 é a fonte principal: foi capturada durante a coleta do experimento (20h25 a
23h56 UTC de 30/08/2026). As de 02/08 e 02/11 servem de corroboração. `calcular_custos.py` confere
os hashes e procura, no bloco "Standard" de cada modelo nas três cópias, os trechos de preço
listados em `../tarifas.csv`.

## Câmbio: PTAX do Banco Central do Brasil

Serviço de dados abertos do Banco Central, recurso `CotacaoDolarPeriodo`, consultado em 04/12/2026,
às 12h05 (horário de Brasília).

| Arquivo | Período pedido | Endereço | SHA-256 |
|---|---|---|---|
| `ptax_bcb_2026-08-24_a_2026-09-04.json` | 24/08/2026 a 04/09/2026 | `https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarPeriodo(dataInicial=@dataInicial,dataFinalCotacao=@dataFinalCotacao)?@dataInicial='08-24-2026'&@dataFinalCotacao='09-04-2026'&$format=json` | `3380284be76de2d0fad914cb69d1854c0bce945c38c219c99ddf062206b1e8ed` |
| `ptax_bcb_2026-11-27_a_2026-12-04.json` | 27/11/2026 a 04/12/2026 | idem, com `'11-27-2026'` e `'12-04-2026'` | `88909f54ec7c9ddcd411ce155012ae8fbf0edc6040fcfc4b65a1e6ac1b225aad` |

A segunda resposta termina em 03/12/2026: a PTAX de 04/12 ainda não tinha sido publicada no horário
da consulta (o boletim de fechamento sai por volta das 13h).

Cotações usadas, lidas desses arquivos por `calcular_custos.py`:

| Data | Papel | Venda (R$ por US$) |
|---|---|---|
| 28/08/2026 | principal: último boletim antes da coleta (30/08/2026 foi domingo) | 5,2005 |
| 31/08/2026 | sensibilidade: primeiro boletim depois da coleta | 5,1816 |
| 03/12/2026 | sensibilidade: último boletim disponível na consulta | 5,6065 |
