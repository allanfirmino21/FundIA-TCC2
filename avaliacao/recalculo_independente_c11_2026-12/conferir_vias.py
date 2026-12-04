# Etapa 5.1 (C.1.1), Fase 2: confere a planilha recalculada pelo LibreOffice (valores gravados)
# contra a segunda via em aritmética decimal. Não compara com as narrativas.
# Uso: python -I conferir_vias.py  (grava concordancia_vias.json)
import csv
import json
import os
import sys
from datetime import datetime, timezone
from decimal import Decimal

from openpyxl import load_workbook

PASTA = os.path.dirname(os.path.abspath(__file__))
PLANILHA = os.path.join(PASTA, "recalculo_independente_c11.xlsx")


def ler(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f, delimiter=";")}


def igual_integral(x, d: Decimal) -> bool:
    return abs(Decimal(repr(x)) - d) <= max(Decimal("1e-6"), abs(d) * Decimal("1e-12"))


def igual_arredondado(x, d: str) -> bool:
    if d == "n/a" or x == "n/a":
        return x == d
    return abs(Decimal(repr(x)) - Decimal(d)) < Decimal("1e-9")


def main() -> int:
    wb = load_workbook(PLANILHA, data_only=True)
    sv, sf = ler("segunda_via.csv"), ler("segunda_via_fechamentos.csv")
    dif, n = [], 0
    for r in wb["Recalculo"].iter_rows(min_row=2, values_only=True):
        if r[0] is None:
            continue
        n += 1
        s = sv[r[0]]
        checks = {"valor_integral": igual_integral(r[6], Decimal(s["valor_integral"])),
                  "P": igual_arredondado(r[11], s["P"]), "A1": igual_arredondado(r[12], s["A1"]),
                  "A2": igual_arredondado(r[15], s["A2"]), "status_contas": r[18] == "OK"}
        if not all(checks.values()):
            dif.append({"id": r[0], "planilha": [r[6], r[11], r[12], r[15], r[18]],
                        "segunda_via": [s["valor_integral"], s["P"], s["A1"], s["A2"]], "checks": checks})
    dif_f, nf = [], 0
    for r in wb["Fechamentos"].iter_rows(min_row=2, values_only=True):
        if r[0] is None:
            continue
        nf += 1
        s = sf[r[0]]
        ok = (igual_integral(r[5], Decimal(s["esquerda"])) and igual_integral(r[6], Decimal(s["direita"]))
              and r[8] == s["situacao"] and r[9] == "OK")
        if not ok:
            dif_f.append({"id": r[0], "planilha": [r[5], r[6], r[8], r[9]], "segunda_via": s})
    contas = [r for r in wb["Contas"].iter_rows(min_row=2, values_only=True) if r[0]]
    rel = {"fase": 2, "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "afirmacoes_comparadas": n, "afirmacoes_divergentes": dif,
           "fechamentos_comparados": nf, "fechamentos_divergentes": dif_f,
           "contas_referenciadas": len(contas),
           "contas_status": {s: sum(1 for c in contas if c[10] == s) for s in ("OK", "AUSENTE", "DUPLICADA")},
           "criterio": "valor integral: diferença <= max(1e-6; 1e-12 x |valor|); P, A1, A2: iguais a 1e-9"}
    rel["resultado"] = "CONCORDANCIA_TOTAL" if not dif and not dif_f else "DIVERGENCIA_ENTRE_VIAS"
    with open(os.path.join(PASTA, "concordancia_vias.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rel, f, ensure_ascii=False, indent=2, default=str)
        f.write("\n")
    print(rel["resultado"], "| afirmações:", n, "divergentes:", len(dif), "| fechamentos:", nf,
          "divergentes:", len(dif_f), "| contas:", rel["contas_status"])
    return 0 if rel["resultado"] == "CONCORDANCIA_TOTAL" else 1


if __name__ == "__main__":
    sys.exit(main())
