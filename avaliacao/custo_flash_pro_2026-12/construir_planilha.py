# Etapa 5.2 (A.4): segunda via do custo estimado de redação, em planilha com fórmulas.
#
# Copia para a planilha só os dados de entrada (tokens dos CSVs do experimento, tarifas de
# tarifas.csv e cotações PTAX de fontes/); todos os custos e estatísticas são fórmulas. Não lê as
# saídas de calcular_custos.py. A planilha gerada não tem valores calculados: recalcule com o
# LibreOffice (ver LEIAME.md) antes de rodar conferir_vias.py.
#
# Uso: python -I construir_planilha.py
import csv
import json
import os
import sys

from openpyxl import Workbook
from openpyxl.styles import Font

PASTA = os.path.dirname(os.path.abspath(__file__))
AVALIACAO = os.path.dirname(PASTA)
DESTINO = os.path.join(PASTA, "custo_flash_pro_formulas.xlsx")
DATAS_CAMBIO = [("2026-08-28", "principal"), ("2026-08-31", "sensibilidade"),
                ("2026-12-03", "sensibilidade")]


def cabecalho(ws, nomes):
    ws.append(nomes)
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.freeze_panes = "A2"


def ler_csv(caminho, delim=","):
    with open(caminho, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delim))


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "LEIAME"
    for t in (
        "Custo estimado de redação por narrativa, experimento Flash x Pro (Etapa 5.2, item A.4).",
        "Segunda via, independente de calcular_custos.py: entradas copiadas dos registros; custos e",
        "estatísticas em fórmulas. Estimativa pelas tarifas públicas do nível pago, modalidade",
        "Standard, sem desconto por cache. Não é despesa efetivamente paga.",
        "Tarifas: cópia arquivada de 30/08/2026 da página oficial de preços (ver fontes/FONTES.md).",
        "Câmbio: PTAX de venda do Banco Central (principal: 28/08/2026).",
        "Geracoes: linhas 2-11 Flash versionadas; 12-21 Pro versionadas; 22-25 Flash descartadas;",
        "26-29 Pro descartadas. Resumo: uma linha por valor, com a chave do custos_consolidados.json.",
    ):
        ws.append([t])

    wt = wb.create_sheet("Tarifas")
    cabecalho(wt, ["MODELO", "COMPONENTE", "USD_POR_MILHAO", "TRECHO_NA_FONTE"])
    tarifas = ler_csv(os.path.join(PASTA, "tarifas.csv"), ";")
    ordem = [("flash", "entrada"), ("flash", "saida_com_raciocinio"), ("flash", "cache"),
             ("pro", "entrada"), ("pro", "saida_com_raciocinio"), ("pro", "cache")]
    idx = {(t["modelo"], t["componente"]): t for t in tarifas}
    for chave in ordem:
        t = idx[chave]
        wt.append([t["modelo"], t["componente"], float(t["usd_por_milhao"]), t["trecho_na_fonte"]])

    wc = wb.create_sheet("Cambio")
    cabecalho(wc, ["DATA", "PAPEL", "PTAX_VENDA", "ARQUIVO"])
    cot = {}
    for nome in ("ptax_bcb_2026-08-24_a_2026-09-04.json", "ptax_bcb_2026-11-27_a_2026-12-04.json"):
        dados = json.load(open(os.path.join(PASTA, "fontes", nome), encoding="utf-8"))
        for v in dados["value"]:
            cot[v["dataHoraCotacao"][:10]] = (v["cotacaoVenda"], nome)
    for data, papel in DATAS_CAMBIO:
        wc.append([data, papel, cot[data][0], cot[data][1]])

    wg = wb.create_sheet("Geracoes")
    cabecalho(wg, ["GRUPO", "TICKER", "MODELO", "EXECUCAO", "ORDEM_GLOBAL", "TOKENS_ENTRADA",
                   "TOKENS_SAIDA_VISIVEL", "TOKENS_RACIOCINIO", "TOKENS_TOTAL_API", "TOTAL_FECHA",
                   "P_ENTRADA", "P_SAIDA", "P_CACHE", "USD_ENTRADA", "USD_SAIDA_VISIVEL",
                   "USD_RACIOCINIO", "USD_TOTAL", "BRL_PTAX_20260828", "BRL_PTAX_20260831",
                   "BRL_PTAX_20261203", "USD_REDUCAO_MAXIMA_CACHE", "USD_TOTAL_COM_CACHE_MAXIMO",
                   "LATENCIA_S"])
    vers = ler_csv(os.path.join(AVALIACAO, "experimento_flash_pro.csv"))
    desc = ler_csv(os.path.join(AVALIACAO, "experimento_flash_pro_descartadas.csv"))
    blocos = [("versionada", "flash", vers), ("versionada", "pro", vers),
              ("descartada", "flash", desc), ("descartada", "pro", desc)]
    n = 2
    for grupo, modelo, fonte in blocos:
        for r in fonte:
            if r["modelo"] != modelo:
                continue
            wg.append([
                grupo, r["ticker"], modelo, int(r["execucao"]), int(r["ordem_global"]),
                int(r["tokens_prompt"]), int(r["tokens_saida"]), int(r["tokens_raciocinio"]),
                int(r["tokens_total"]), f"=F{n}+G{n}+H{n}=I{n}",
                f'=IF(C{n}="flash",Tarifas!$C$2,Tarifas!$C$5)',
                f'=IF(C{n}="flash",Tarifas!$C$3,Tarifas!$C$6)',
                f'=IF(C{n}="flash",Tarifas!$C$4,Tarifas!$C$7)',
                f"=F{n}*K{n}/1000000", f"=G{n}*L{n}/1000000", f"=H{n}*L{n}/1000000",
                f"=N{n}+O{n}+P{n}", f"=Q{n}*Cambio!$C$2", f"=Q{n}*Cambio!$C$3",
                f"=Q{n}*Cambio!$C$4", f"=F{n}*(K{n}-M{n})/1000000", f"=Q{n}-U{n}",
                float(r["latencia_s"])])
            n += 1
    if n != 30:
        print("FALHA: esperadas 28 gerações")
        return 1

    faixas = {"vf": "2:11", "vp": "12:21", "df": "22:25", "dp": "26:29"}

    def rg(col, f):
        a, b = faixas[f].split(":")
        return f"Geracoes!{col}{a}:{col}{b}"

    wr = wb.create_sheet("Resumo")
    cabecalho(wr, ["DESCRICAO", "CHAVE_JSON", "VALOR"])
    linhas = []
    for m, f in (("flash", "vf"), ("pro", "vp")):
        b = f"versionadas.{m}"
        for col, nome in (("F", "tokens_entrada"), ("G", "tokens_saida_visivel"),
                          ("H", "tokens_raciocinio")):
            linhas.append((f"{m}: média de {nome}", f"{b}.{nome}.media", f"=AVERAGE({rg(col, f)})"))
        for col, nome in (("Q", "usd_total"), ("R", "brl_total_ptax_principal")):
            for est, fn in (("media", "AVERAGE"), ("mediana", "MEDIAN"), ("minimo", "MIN"),
                            ("maximo", "MAX"), ("soma", "SUM")):
                linhas.append((f"{m}: {est} de {nome}", f"{b}.{nome}.{est}",
                               f"={fn}({rg(col, f)})"))
        for col, nome in (("P", "raciocinio"), ("O", "saida_visivel"), ("N", "entrada")):
            linhas.append((f"{m}: participação de {nome} no custo",
                           f"{b}.participacao_{nome}_no_custo",
                           f"=SUM({rg(col, f)})/SUM({rg('Q', f)})"))
        linhas.append((f"{m}: mediana da latência (s)", f"{b}.latencia_s.mediana",
                       f"=MEDIAN({rg('W', f)})"))
    linhas.append(("razão Pro/Flash da média", "razao_pro_flash_usd.media",
                   f"=AVERAGE({rg('Q', 'vp')})/AVERAGE({rg('Q', 'vf')})"))
    linhas.append(("razão Pro/Flash da mediana", "razao_pro_flash_usd.mediana",
                   f"=MEDIAN({rg('Q', 'vp')})/MEDIAN({rg('Q', 'vf')})"))
    for m, f in (("flash", "df"), ("pro", "dp")):
        for est, fn in (("media", "AVERAGE"), ("soma", "SUM"), ("minimo", "MIN"),
                        ("maximo", "MAX")):
            linhas.append((f"descartadas {m}: {est} USD", f"descartadas.{m}.usd_total.{est}",
                           f"={fn}({rg('Q', f)})"))
        linhas.append((f"descartadas {m}: soma BRL", f"descartadas.{m}.brl_total_ptax_principal.soma",
                       f"=SUM({rg('R', f)})"))
    linhas.append(("descartadas: soma USD", "descartadas.total.usd_soma",
                   f"=SUM({rg('Q', 'df')})+SUM({rg('Q', 'dp')})"))
    linhas.append(("descartadas: soma BRL", "descartadas.total.brl_soma_ptax_principal",
                   f"=SUM({rg('R', 'df')})+SUM({rg('R', 'dp')})"))
    for m, fs in (("flash", ("vf", "df")), ("pro", ("vp", "dp"))):
        linhas.append((f"gerações registradas {m}: soma USD", f"geracoes_registradas.{m}.usd_soma",
                       f"=SUM({rg('Q', fs[0])})+SUM({rg('Q', fs[1])})"))
        linhas.append((f"gerações registradas {m}: soma BRL",
                       f"geracoes_registradas.{m}.brl_soma_ptax_principal",
                       f"=SUM({rg('R', fs[0])})+SUM({rg('R', fs[1])})"))
    linhas.append(("gerações registradas: soma USD", "geracoes_registradas.total.usd_soma",
                   "=SUM(Geracoes!Q2:Q29)"))
    linhas.append(("gerações registradas: soma BRL",
                   "geracoes_registradas.total.brl_soma_ptax_principal", "=SUM(Geracoes!R2:R29)"))
    for m, f in (("flash", "vf"), ("pro", "vp")):
        b = f"cache_reducao_maxima_teorica.{m}"
        for est, fn in (("media", "AVERAGE"), ("minimo", "MIN"), ("maximo", "MAX")):
            linhas.append((f"cache {m}: {est} da redução máxima USD",
                           f"{b}.reducao_maxima_usd.{est}", f"={fn}({rg('U', f)})"))
            linhas.append((f"cache {m}: {est} do custo com cache máximo USD",
                           f"{b}.custo_com_cache_maximo_usd.{est}", f"={fn}({rg('V', f)})"))
        linhas.append((f"cache {m}: redução máxima relativa", f"{b}.reducao_maxima_relativa_media",
                       f"=SUM({rg('U', f)})/SUM({rg('Q', f)})"))
    linhas.append(("cache: razão Pro/Flash da média com cache máximo",
                   "cache_reducao_maxima_teorica.razao_pro_flash_media_com_cache_maximo",
                   f"=AVERAGE({rg('V', 'vp')})/AVERAGE({rg('V', 'vf')})"))
    for col, data in (("R", "20260828"), ("S", "20260831"), ("T", "20261203")):
        for m, f in (("flash", "vf"), ("pro", "vp")):
            for est, fn in (("media", "AVERAGE"), ("minimo", "MIN"), ("maximo", "MAX")):
                linhas.append((f"câmbio {data}, {m}: {est} BRL",
                               f"sensibilidade_cambial.{data}.{m}.{est}", f"={fn}({rg(col, f)})"))
        linhas.append((f"câmbio {data}: soma BRL das gerações registradas",
                       f"sensibilidade_cambial.{data}.registradas_brl_soma",
                       f"=SUM(Geracoes!{col}2:{col}29)"))
    linhas.append(("todas as 28 linhas fecham o total de tokens", "", "=AND(Geracoes!J2:J29)"))
    for l in linhas:
        wr.append(list(l))

    for w in (wt, wc, wg, wr):
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = 18
    wr.column_dimensions["A"].width = 52
    wr.column_dimensions["B"].width = 64
    wb.save(DESTINO)
    print("gravado", os.path.basename(DESTINO), "com", len(linhas), "linhas no Resumo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
