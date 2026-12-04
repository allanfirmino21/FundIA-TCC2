# Etapa 5.1 (C.1.1): sorteio da amostra de conferência pessoal do autor (D10), pela regra
# pré-registrada no adendo de 03/12/2026 (A.7): random.Random(20261204).sample, 5 indicadores
# por empresa, espaço amostral = todos os indicadores da empresa em ordem alfabética, empresas
# na ordem WEGE3, BBAS3, ZAMP3, mesmo gerador. Grava amostra_autor.json (sem valores citados).
import csv
import json
import os
import random
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
SEMENTE = 20261204
TOKEN = re.compile(r"(DRE|DFC|BPA|BPP)\(([\d.]+),(S26|S25|J26|D25)\)")
ARQ = {"DRE": "itr_cia_aberta_DRE_con_2026.csv", "DFC": "itr_cia_aberta_DFC_MI_con_2026.csv",
       "BPA": "itr_cia_aberta_BPA_con_2026.csv", "BPP": "itr_cia_aberta_BPP_con_2026.csv"}
PER = {"S26": "ORDEM_EXERC = ÚLTIMO, DT_INI_EXERC = 2026-01-01, DT_FIM_EXERC = 2026-06-30",
       "S25": "ORDEM_EXERC = PENÚLTIMO, DT_INI_EXERC = 2025-01-01, DT_FIM_EXERC = 2025-06-30",
       "J26": "ORDEM_EXERC = ÚLTIMO, DT_FIM_EXERC = 2026-06-30",
       "D25": "ORDEM_EXERC = PENÚLTIMO, DT_FIM_EXERC = 2025-12-31"}


def main() -> int:
    with open(os.path.join(PASTA, "afirmacoes.csv"), encoding="utf-8", newline="") as f:
        afirm = list(csv.DictReader(f, delimiter=";"))
    with open(os.path.join(PASTA, "fonte_extraida.csv"), encoding="utf-8", newline="") as f:
        desc = {(r["TICKER"], r["CD_CONTA"], r["ARQUIVO"]): r["DS_CONTA"] for r in csv.DictReader(f, delimiter=";")}
    linha_planilha = {a["id"]: i for i, a in enumerate(afirm, start=2)}
    rng = random.Random(SEMENTE)
    saida = {"semente": SEMENTE, "regra": "random.Random(20261204).sample(sorted(indicadores), 5), "
             "empresas na ordem WEGE3, BBAS3, ZAMP3, mesmo gerador", "empresas": {}}
    for emp, cd in (("WEGE3", "5410"), ("BBAS3", "1023"), ("ZAMP3", "24317")):
        inds = sorted({a["indicador"] for a in afirm if a["empresa"] == emp})
        sorteados = rng.sample(inds, 5)
        itens = []
        for ind in sorteados:
            afs = []
            for a in afirm:
                if a["indicador"] != ind:
                    continue
                contas = []
                for t, cod, p in TOKEN.findall(a["formula"]):
                    arq_csv = {"DRE": "DRE_con", "DFC": "DFC_MI_con", "BPA": "BPA_con", "BPP": "BPP_con"}[t]
                    contas.append({"referencia": f"{t}({cod},{p})", "arquivo_no_zip": ARQ[t],
                                   "filtros": f"CD_CVM = {cd}; DT_REFER = 2026-06-30; VERSAO = 1; {PER[p]}; "
                                              f"CD_CONTA = {cod}",
                                   "ds_conta": desc.get((emp, cod, arq_csv))})
                afs.append({"id": a["id"], "descricao": a["descricao"], "formula": a["formula"],
                            "unidade": a["unidade"], "casas": a["casas"],
                            "linha_na_aba_Recalculo": linha_planilha[a["id"]], "contas": contas})
            itens.append({"indicador": ind, "afirmacoes": afs})
        saida["empresas"][emp] = {"espaco_amostral": inds, "sorteados": sorteados, "itens": itens}
    with open(os.path.join(PASTA, "amostra_autor.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(saida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for emp, v in saida["empresas"].items():
        print(emp, len(v["espaco_amostral"]), "->", v["sorteados"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
