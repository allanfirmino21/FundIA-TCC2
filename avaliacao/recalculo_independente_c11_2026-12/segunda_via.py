# Etapa 5.1 (C.1.1), Fase 2, segunda via: recalcula as 106 afirmações e as 23 conferências de
# fechamentos.csv em aritmética decimal exata, direto de fonte_extraida.csv, sem ler a planilha.
# Implementação própria (sem compartilhar código com construir_planilha.py) e sem código do
# FundIA. Uso: python -I segunda_via.py  (grava segunda_via.csv e segunda_via_fechamentos.csv)
import csv
import os
import re
import sys
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal, getcontext

getcontext().prec = 60
PASTA = os.path.dirname(os.path.abspath(__file__))
TIPO_ARQ = {"DRE": "DRE_con", "DFC": "DFC_MI_con", "BPA": "BPA_con", "BPP": "BPP_con"}
PER = {"S26": ("ÚLTIMO", "2026-01-01", "2026-06-30"), "S25": ("PENÚLTIMO", "2025-01-01", "2025-06-30"),
       "J26": ("ÚLTIMO", "", "2026-06-30"), "D25": ("PENÚLTIMO", "", "2025-12-31")}
UNID = {"bi": Decimal(10) ** 9, "mi": Decimal(10) ** 6, "%": Decimal(1), "R$": Decimal(1), "x": Decimal(1)}
TOKEN = re.compile(r"(DRE|DFC|BPA|BPP)\(([\d.]+),(S26|S25|J26|D25)\)")
BI, MI = Decimal(10) ** 9, Decimal(10) ** 6


def ler(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def q(x: Decimal, casas: int, modo) -> Decimal:
    return x.quantize(Decimal(1).scaleb(-casas), rounding=modo)


def PCT(a, b):
    return Decimal(100) * (a - b) / abs(b)


def PCTM(a, b):
    return Decimal(100) * (abs(a) - abs(b)) / abs(b)


def VEZES(a, b):
    return abs(a) / abs(b)


def main() -> int:
    base, problemas = {}, []
    for r in ler("fonte_extraida.csv"):
        k = (r["TICKER"], r["ARQUIVO"], r["ORDEM_EXERC"], r["DT_INI_EXERC"], r["DT_FIM_EXERC"], r["CD_CONTA"])
        if k in base:
            problemas.append(("DUPLICADA", k))
        base[k] = Decimal(r["VL_CONTA"]) * 1000

    def valor(emp, tipo, cod, p):
        k = (emp, TIPO_ARQ[tipo], *PER[p], cod)
        if k not in base:
            problemas.append(("AUSENTE", k))
            raise KeyError(k)
        return base[k]

    def avaliar(expr, emp, arred=None):
        """arred: None (integral), unidade monetária ('bi'/'mi') ou 'tamanho' (convenção bi/mi)."""
        def troca(m):
            v = valor(emp, m.group(1), m.group(2), m.group(3))
            if arred in ("bi", "mi"):
                v = q(v / UNID[arred], 2, ROUND_HALF_UP) * UNID[arred]
            elif arred == "tamanho":
                u = BI if abs(v) >= BI else MI
                v = q(v / u, 2, ROUND_HALF_UP) * u
            return f'Decimal("{v}")'
        py = TOKEN.sub(troca, expr)
        return eval(py, {"__builtins__": {}}, {"Decimal": Decimal, "PCT": PCT, "PCTM": PCTM, "VEZES": VEZES})

    saida = []
    for a in ler("afirmacoes.csv"):
        casas, u = int(a["casas"]), UNID[a["unidade"]]
        g = avaliar(a["formula"], a["empresa"])
        k = g / u
        linha = {"id": a["id"], "empresa": a["empresa"], "valor_integral": str(g), "valor_na_unidade": str(k),
                 "P": str(q(k, casas, ROUND_HALF_UP)), "A1": str(q(k, casas, ROUND_DOWN)), "A2": "n/a"}
        if len(TOKEN.findall(a["formula"])) >= 2:
            modo = a["unidade"] if a["unidade"] in ("bi", "mi") else "tamanho"
            linha["A2"] = str(q(avaliar(a["formula"], a["empresa"], modo) / u, casas, ROUND_HALF_UP))
        saida.append(linha)
    with open(os.path.join(PASTA, "segunda_via.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(saida[0]), delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(saida)
    fe = []
    for x in ler("fechamentos.csv"):
        e, d = avaliar(x["expr_esquerda"], x["empresa"]), avaliar(x["expr_direita"], x["empresa"])
        fe.append({"id": x["id"], "empresa": x["empresa"], "esquerda": str(e), "direita": str(d),
                   "diferenca": str(e - d), "situacao": "FECHA" if e == d else "NAO_FECHA"})
    with open(os.path.join(PASTA, "segunda_via_fechamentos.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fe[0]), delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(fe)
    print(f"afirmações: {len(saida)} | fechamentos: {len(fe)} "
          f"(FECHA {sum(1 for x in fe if x['situacao'] == 'FECHA')}) | problemas: {problemas}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
