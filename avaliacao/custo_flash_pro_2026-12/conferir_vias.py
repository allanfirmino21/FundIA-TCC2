# Etapa 5.2 (A.4): confere a primeira via (calcular_custos.py, Decimal) contra a segunda
# (custo_flash_pro.xlsx, fórmulas recalculadas no LibreOffice).
#
# Compara, para as 28 gerações, os tokens e os custos em US$ e R$ por linha, e, no Resumo, cada
# valor com a chave correspondente de custos_consolidados.json. Tolerância: diferença absoluta de
# até 1e-12 × max(1, |valor|), folga para a representação binária da planilha.
#
# Uso: python -I conferir_vias.py
import csv
import json
import os
import sys
from datetime import datetime, timezone
from decimal import Decimal

from openpyxl import load_workbook

PASTA = os.path.dirname(os.path.abspath(__file__))
TOL = Decimal("1e-12")
COLUNAS = {"tokens_entrada": "F", "tokens_saida_visivel": "G", "tokens_raciocinio": "H",
           "usd_entrada": "N", "usd_saida_visivel": "O", "usd_raciocinio": "P", "usd_total": "Q",
           "brl_total_ptax_20260828": "R", "brl_total_ptax_20260831": "S",
           "brl_total_ptax_20261203": "T", "usd_reducao_maxima_cache": "U",
           "usd_total_com_cache_maximo": "V", "latencia_s": "W"}


def igual(a, b):
    a, b = Decimal(str(a)), Decimal(str(b))
    return abs(a - b) <= TOL * max(Decimal(1), abs(b)), abs(a - b)


def main():
    wb = load_workbook(os.path.join(PASTA, "custo_flash_pro.xlsx"), data_only=True)
    wg, wr = wb["Geracoes"], wb["Resumo"]
    with open(os.path.join(PASTA, "custos_individuais.csv"), encoding="utf-8", newline="") as f:
        decimal_linhas = {(r["grupo"], r["ticker"], r["modelo"], r["execucao"]): r
                          for r in csv.DictReader(f, delimiter=";")}
    consolidado = json.load(open(os.path.join(PASTA, "custos_consolidados.json"), encoding="utf-8"))

    falhas, comparados, maior = [], 0, Decimal(0)
    vistas = set()
    for n in range(2, 30):
        chave = (wg[f"A{n}"].value, wg[f"B{n}"].value, wg[f"C{n}"].value, str(wg[f"D{n}"].value))
        vistas.add(chave)
        r = decimal_linhas.get(chave)
        if r is None:
            falhas.append(f"linha {n}: {chave} ausente na primeira via")
            continue
        if wg[f"J{n}"].value is not True:
            falhas.append(f"linha {n}: total de tokens não fecha na planilha")
        for campo, col in COLUNAS.items():
            v = wg[f"{col}{n}"].value
            if v is None:
                falhas.append(f"linha {n}: {col} sem valor (planilha não recalculada?)")
                continue
            ok, dif = igual(v, r[campo])
            maior = max(maior, dif)
            comparados += 1
            if not ok:
                falhas.append(f"linha {n} {campo}: planilha {v} x Decimal {r[campo]}")
    if vistas != set(decimal_linhas):
        falhas.append("conjuntos de gerações diferem entre as vias")

    resumo_comparados = 0
    for n in range(2, wr.max_row + 1):
        chave, v = wr[f"B{n}"].value, wr[f"C{n}"].value
        if not chave:
            if v is not True:
                falhas.append(f"Resumo linha {n}: verificação lógica falhou ({v})")
            continue
        alvo = consolidado
        for parte in chave.split("."):
            alvo = alvo[parte]
        ok, dif = igual(v, alvo)
        maior = max(maior, dif)
        resumo_comparados += 1
        if not ok:
            falhas.append(f"Resumo {chave}: planilha {v} x Decimal {alvo}")

    resultado = {
        "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "geracoes": len(vistas), "valores_por_geracao_comparados": comparados,
        "valores_do_resumo_comparados": resumo_comparados,
        "tolerancia": "1e-12 * max(1, |valor|)",
        "maior_diferenca_absoluta": format(maior, "e"),
        "falhas": falhas,
        "situacao": "CONCORDANCIA_TOTAL" if not falhas else "DIVERGENCIA",
    }
    with open(os.path.join(PASTA, "concordancia_vias.json"), "w", encoding="utf-8",
              newline="\n") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(resultado["situacao"], comparados, "valores por geração,", resumo_comparados,
          "no resumo; maior diferença", resultado["maior_diferenca_absoluta"])
    for x in falhas[:20]:
        print(" ", x)
    return 0 if not falhas else 1


if __name__ == "__main__":
    sys.exit(main())
