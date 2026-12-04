# Etapa 5.1 (C.1.1), Fase 3: compara as 106 afirmações citadas nas narrativas com o recálculo
# congelado (segunda_via.csv, que concorda com a planilha), pelas regras pré-registradas no
# diagnóstico (Seções 5.2 a 5.4) e no adendo de 03/12/2026, 22h35 (A.1, A.2, A.5, A.6).
# Não usa código, métricas ou resultados do FundIA.
# Uso: python -I comparar_narrativas.py  (grava comparacao.csv, divergencias.csv, resumo_fase3.json)
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import ROUND_HALF_UP, Decimal, getcontext

getcontext().prec = 60
PASTA = os.path.dirname(os.path.abspath(__file__))
TOKEN = re.compile(r"(DRE|DFC|BPA|BPP)\(([\d.]+),(S26|S25|J26|D25|T26|T25)\)")
UNID = {"bi": Decimal(10) ** 9, "mi": Decimal(10) ** 6, "%": Decimal(1), "R$": Decimal(1), "x": Decimal(1)}
PER = {"S26": ("ÚLTIMO", "2026-01-01", "2026-06-30"), "S25": ("PENÚLTIMO", "2025-01-01", "2025-06-30"),
       "T26": ("ÚLTIMO", "2026-04-01", "2026-06-30"), "T25": ("PENÚLTIMO", "2025-04-01", "2025-06-30"),
       "J26": ("ÚLTIMO", "", "2026-06-30"), "D25": ("PENÚLTIMO", "", "2025-12-31")}
# Alternativas conceituais listadas no protocolo (Seção 5.4, item 3), aplicadas só onde a conta aparece
ALTERNATIVAS = {"WEGE3": [("DRE(3.11,", "DRE(3.11.01,"),
                          ("BPP(2.03,J26)", "(" + "+".join(f"BPP(2.03.0{i},J26)" for i in range(1, 9)) + ")"),
                          ("BPP(2.03,D25)", "(" + "+".join(f"BPP(2.03.0{i},D25)" for i in range(1, 9)) + ")"),
                          ("BPA(1.01.01,J26)+BPA(1.01.02,J26)", "BPA(1.01.01,J26)+BPA(1.01.02,J26)+BPA(1.01.01.02,J26)")],
                "BBAS3": [("DRE(3.11,", "DRE(3.11.01,"), ("BPP(2.07,", "BPP(2.07.01,")],
                "ZAMP3": [("DRE(3.11,", "DRE(3.11.01,")]}


def ler(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def PCT(a, b):
    return Decimal(100) * (a - b) / abs(b)


def PCTM(a, b):
    return Decimal(100) * (abs(a) - abs(b)) / abs(b)


def VEZES(a, b):
    return abs(a) / abs(b)


def ler_literal(lit):
    """'-R$ 1,42 bilhões' -> (Decimal('-1.42'), 'bi'); '3,1%' -> (3.1, '%'); 'R$ 16,45' -> (16.45, 'R$')."""
    neg = lit.strip().startswith(("-", "−"))
    m = re.search(r"(\d[\d.]*,\d+|\d+)", lit)
    num = Decimal(m.group(1).replace(".", "").replace(",", "."))
    if "bilh" in lit:
        u = "bi"
    elif "milh" in lit:
        u = "mi"
    elif "%" in lit:
        u = "%"
    elif "vezes" in lit:
        u = "x"
    else:
        u = "R$"
    return (-num if neg else num), u


def main() -> int:
    afirm, sv = ler("afirmacoes.csv"), {r["id"]: r for r in ler("segunda_via.csv")}
    ocorr = ler("ocorrencias.csv")
    base = {}
    for r in ler("fonte_extraida.csv"):
        base[(r["TICKER"], r["ARQUIVO"], r["ORDEM_EXERC"], r["DT_INI_EXERC"], r["DT_FIM_EXERC"], r["CD_CONTA"])] = \
            Decimal(r["VL_CONTA"]) * 1000

    def avaliar(expr, emp, sufixo="_con"):
        def troca(m):
            arq = {"DRE": "DRE", "DFC": "DFC_MI", "BPA": "BPA", "BPP": "BPP"}[m.group(1)] + sufixo
            k = (emp, arq, *PER[m.group(3)], m.group(2))
            if k not in base:
                raise KeyError(k)
            return f'Decimal("{base[k]}")'
        return eval(TOKEN.sub(troca, expr), {"__builtins__": {}},
                    {"Decimal": Decimal, "PCT": PCT, "PCTM": PCTM, "VEZES": VEZES})

    def arred(v, unidade, casas):
        return (v / UNID[unidade]).quantize(Decimal(1).scaleb(-casas), rounding=ROUND_HALF_UP)

    def iguais(c, x, modo):
        return (abs(c) == abs(x)) if modo == "M" else (c == x)

    def atributos_ok(a, valor):
        if not a["atributos"]:
            return True, []
        cond = a["atributos"].split(":", 1)[1].strip()
        detalhes = []
        for elo in cond.split(" e "):
            termos = re.split(r"\s*([<>])\s*", elo.strip())
            vals = []
            for t in termos[0::2]:
                vals.append(valor if t == "valor" else (Decimal(t) if re.fullmatch(r"-?\d+", t) else avaliar(t, a["empresa"])))
            for i, op in enumerate(termos[1::2]):
                ok = vals[i] < vals[i + 1] if op == "<" else vals[i] > vals[i + 1]
                detalhes.append(f"{termos[2*i]} {op} {termos[2*i+2]}: {'sim' if ok else 'NAO'}")
        return all(d.endswith("sim") for d in detalhes), detalhes

    def variantes(a):
        """Busca da Seção 5.4, na ordem: período, base individual, alternativas conceituais, sinal."""
        f, emp = a["formula"], a["empresa"]
        out = []
        troca = {"S26": "S25", "S25": "S26", "J26": "D25", "D25": "J26"}
        out.append(("DIV_PERIODO", "atual e anterior trocados",
                    TOKEN.sub(lambda m: f"{m.group(1)}({m.group(2)},{troca[m.group(3)]})", f), "_con"))
        if "DRE(" in f:
            tri = {"S26": "T26", "S25": "T25", "J26": "J26", "D25": "D25"}
            out.append(("DIV_PERIODO", "trimestre no lugar do semestre",
                        TOKEN.sub(lambda m: f"{m.group(1)}({m.group(2)},{tri[m.group(3)] if m.group(1) == 'DRE' else m.group(3)})", f),
                        "_con"))
        out.append(("DIV_BASE", "demonstração individual", f, "_ind"))
        for de, para in ALTERNATIVAS[emp]:
            if de in f:
                out.append(("DIV_CONCEITUAL", f"{de} -> {para}", f.replace(de, para), "_con"))
        return out

    linhas, n_ocorr = [], Counter(o["id_afirmacao"] for o in ocorr if o["id_afirmacao"])
    for a in afirm:
        s = sv[a["id"]]
        casas, modo = int(a["casas"]), a["modo"]
        c, u_lit = ler_literal(a["literal_citado"])
        if u_lit != a["unidade"]:
            print(f"ERRO DE ESPECIFICAÇÃO: unidade do literal {a['id']}: {u_lit} x {a['unidade']}")
            return 1
        valor = Decimal(s["valor_integral"])
        p, a1 = Decimal(s["P"]), Decimal(s["A1"])
        a2 = None if s["A2"] == "n/a" else Decimal(s["A2"])
        at_ok, at_det = atributos_ok(a, valor)
        eq_p, eq_a1, eq_a2 = iguais(c, p, modo), iguais(c, a1, modo), (a2 is not None and iguais(c, a2, modo))
        coincid, procedimento = [], ""
        if eq_p and at_ok:
            classe = "CONFERE"
        elif eq_p:
            classe = "DIV_SINAL_DIRECAO"
        elif (eq_a1 or eq_a2) and at_ok:
            classe = "DIV_ARREDONDAMENTO"
            procedimento = " e ".join(x for x, ok in (("A1 truncamento", eq_a1), ("A2 parcelas arredondadas", eq_a2)) if ok)
        else:
            for cls, desc, expr, suf in variantes(a):
                try:
                    v = avaliar(expr, a["empresa"], suf)
                except (KeyError, ZeroDivisionError, ArithmeticError):
                    continue
                if iguais(c, arred(v, a["unidade"], casas), modo):
                    coincid.append(f"{cls}: {desc}")
            if modo == "S" and c == -p:
                coincid.append("DIV_SINAL_DIRECAO: sinal invertido")
            if not at_ok and (eq_a1 or eq_a2):
                coincid.insert(0, "DIV_SINAL_DIRECAO: atributo de direção não confere")
            classe = coincid[0].split(":")[0] if coincid else "DIV_NUMERICA"
        linhas.append({"id": a["id"], "empresa": a["empresa"], "indicador": a["indicador"], "bloco": a["bloco"],
                       "descricao": a["descricao"], "literal_citado": a["literal_citado"], "valor_citado": str(c),
                       "unidade": a["unidade"], "casas": casas, "modo": modo, "valor_integral": s["valor_integral"],
                       "P": s["P"], "A1": s["A1"], "A2": s["A2"], "confere_P": eq_p, "confere_A1": eq_a1,
                       "confere_A2": eq_a2, "atributos": a["atributos"], "atributos_ok": at_ok,
                       "atributos_detalhe": " | ".join(at_det), "classe_operacional": classe,
                       "procedimento_arredondamento": procedimento, "coincidencias": " | ".join(coincid),
                       "ocorrencias": n_ocorr[a["id"]]})
    with open(os.path.join(PASTA, "comparacao.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    div = [l for l in linhas if l["classe_operacional"] != "CONFERE"]
    with open(os.path.join(PASTA, "divergencias.csv"), "w", encoding="utf-8", newline="") as f:
        campos = ["id", "empresa", "indicador", "descricao", "literal_citado", "P", "A1", "A2", "valor_integral",
                  "classe_operacional", "procedimento_arredondamento", "coincidencias", "atributos_detalhe",
                  "ocorrencias"]
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(div)
    # Resumo por empresa (A.1 e A.6): afirmações, indicadores, ocorrências
    res = {"fase": 3, "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "empresas": {}}
    for emp in ("WEGE3", "BBAS3", "ZAMP3", "TOTAL"):
        sel = [l for l in linhas if emp == "TOTAL" or l["empresa"] == emp]
        por_ind = defaultdict(list)
        for l in sel:
            por_ind[(l["empresa"], l["indicador"])].append(l["classe_operacional"])
        estrito = sum(1 for l in sel if l["classe_operacional"] == "CONFERE")
        justif = sum(1 for l in sel if l["classe_operacional"] in ("CONFERE", "DIV_ARREDONDAMENTO"))
        oc_total = sum(l["ocorrencias"] for l in sel)
        res["empresas"][emp] = {
            "afirmacoes_previstas": len(sel), "afirmacoes_verificaveis": len(sel), "nao_verificaveis": 0,
            "nao_aplicaveis": 0, "afirmacoes_conformes_estrito": estrito,
            "afirmacoes_conformes_com_arredondamento_justificado": justif,
            "classes": dict(Counter(l["classe_operacional"] for l in sel)),
            "indicadores_previstos": len(por_ind),
            "indicadores_integralmente_conformes_estrito": sum(1 for v in por_ind.values() if all(c == "CONFERE" for c in v)),
            "indicadores_integralmente_conformes_com_arredondamento": sum(
                1 for v in por_ind.values() if all(c in ("CONFERE", "DIV_ARREDONDAMENTO") for c in v)),
            "ocorrencias_previstas": oc_total, "ocorrencias_cobertas": oc_total,
            "ocorrencias_conformes_estrito": sum(l["ocorrencias"] for l in sel if l["classe_operacional"] == "CONFERE"),
            "ocorrencias_conformes_com_arredondamento": sum(
                l["ocorrencias"] for l in sel if l["classe_operacional"] in ("CONFERE", "DIV_ARREDONDAMENTO"))}
    with open(os.path.join(PASTA, "resumo_fase3.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for emp, r in res["empresas"].items():
        print(emp, r["afirmacoes_conformes_estrito"], "/", r["afirmacoes_previstas"], "estrito |",
              r["afirmacoes_conformes_com_arredondamento_justificado"], "com arred. | indicadores",
              r["indicadores_integralmente_conformes_estrito"], "/", r["indicadores_previstos"], "|", r["classes"])
    for l in div:
        print("DIV", l["id"], l["literal_citado"], "P=", l["P"], "A1=", l["A1"], "A2=", l["A2"], "->",
              l["classe_operacional"], l["procedimento_arredondamento"], l["coincidencias"], l["atributos_detalhe"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
