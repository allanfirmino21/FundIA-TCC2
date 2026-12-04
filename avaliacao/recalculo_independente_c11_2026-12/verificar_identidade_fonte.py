# Etapa 5.1 (C.1.1), Fase 0: identidade entre o CSV oficial da CVM (ZIP de 18/10/2026) e os
# documentos congelados da terceira rodada. Só compara dados (conta, período, valor e
# descrição); não calcula métrica. Não importa código do FundIA.
# Uso: python -I verificar_identidade_fonte.py [caminho_do_zip]
import csv
import hashlib
import io
import json
import os
import re
import sys
import zipfile
from datetime import datetime, timezone
from decimal import Decimal

PASTA = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(PASTA, "..", ".."))
ZIP_PADRAO = os.path.join(RAIZ, "auditoria_execucao_2026-10-18", "itr_cia_aberta_2026.zip")
VM = os.path.join(RAIZ, "avaliacao", "validacao_manual")
DT_REFER = "2026-06-30"
EMPRESAS = {"WEGE3": ("5410", "500d0c0d51df24cf9d0a166c24f3eea033b74a6eb63285cc4349036857bb8ba6"),
            "BBAS3": ("1023", "96c321232278beb5eb5a4eff167b5cedf76611b55e47f8ccb62c6c051c96bde8"),
            "ZAMP3": ("24317", "044d8ad11f532cc3f65127a798d06bd689aad50f20da38a0b42e80d0f3bcf983")}
SECOES = {"Demonstração de Resultado (Consolidado)": "DRE_con",
          "Demonstração de Resultado (Individual)": "DRE_ind",
          "Balanço Patrimonial — Ativo (Consolidado)": "BPA_con",
          "Balanço Patrimonial — Passivo (Consolidado)": "BPP_con",
          "Demonstração de Fluxo de Caixa (Consolidado)": "DFC_MI_con"}
# Execução 1 exigia dois espaços antes do valor e perdeu 6 linhas de descrição longa da BBAS3
# (registro em identidade_fonte_execucao1_parser_2espacos.json); a execução 2 aceita um espaço.
LINHA = re.compile(r"^\[(?P<cod>[\d.]+)\]\s+(?P<desc>.*?)\s+(?P<atual>-?\d+(?:\.\d+)?)"
                   r"(?:\s+\(anterior:\s*(?P<ant>-?\d+(?:\.\d+)?)\))?\s*$")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def ler_csv(z, nome):
    with z.open(f"itr_cia_aberta_{nome}_2026.csv") as f:
        return list(csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";"))


def linhas_csv(rows, cd, arquivo):
    """Linhas da empresa; na DRE e na DFC, só o acumulado do ano (DT_INI_EXERC = AAAA-01-01)."""
    sel = [r for r in rows if r["CD_CVM"].lstrip("0") == cd and r["DT_REFER"] == DT_REFER]
    if arquivo.startswith(("DRE", "DFC")):
        sel = [r for r in sel if r["DT_INI_EXERC"].endswith("-01-01")]
    por = {}
    dup = []
    for r in sel:
        ordem = "ULTIMO" if r["ORDEM_EXERC"].upper().startswith(("ÚLT", "ULT")) else "PENULTIMO"
        chave = (r["CD_CONTA"], ordem)
        if chave in por:
            dup.append(list(chave))
        por[chave] = r
    return por, dup, sel


def ler_documento(caminho):
    secoes, atual = {}, None
    with open(caminho, encoding="utf-8") as f:
        for linha in f.read().split("\n"):
            linha = linha.rstrip()
            if linha in SECOES:
                atual = SECOES[linha]
                secoes[atual] = {}
                continue
            m = LINHA.match(linha)
            if m and atual:
                secoes[atual][m.group("cod")] = (m.group("desc").strip(), m.group("atual"), m.group("ant"))
    return secoes


def main(argv) -> int:
    zip_path = argv[1] if len(argv) > 1 else ZIP_PADRAO
    with open(zip_path, "rb") as f:
        zb = f.read()
    z = zipfile.ZipFile(io.BytesIO(zb))
    csvs = {a: ler_csv(z, a) for a in ("DRE_con", "DRE_ind", "BPA_con", "BPP_con", "DFC_MI_con")}
    rel = {"fase": 0, "descricao": "identidade CSV CVM x documentos congelados da terceira rodada",
           "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "zip": {"caminho": os.path.relpath(zip_path, RAIZ).replace("\\", "/"), "sha256": sha256(zb),
                   "bytes": len(zb)}, "empresas": {}}
    bloqueio = False
    for emp, (cd, sha_esp) in EMPRESAS.items():
        doc = os.path.join(VM, f"{emp}_ITR_2026-06-30_v1_pos_decomposicao_v2", f"{emp}_ITR_2026-06-30.txt")
        with open(doc, "rb") as f:
            sha_doc = sha256(f.read())
        secoes = ler_documento(doc)
        r_emp = {"documento": os.path.relpath(doc, RAIZ).replace("\\", "/"), "sha256_documento": sha_doc,
                 "sha256_confere_registro": sha_doc == sha_esp, "secoes": {}}
        bloqueio |= sha_doc != sha_esp
        for arq, linhas_doc in secoes.items():
            por, dup, sel = linhas_csv(csvs[arq], cd, arq)
            versoes = sorted({r["VERSAO"] for r in sel})
            escalas = sorted({r["ESCALA_MOEDA"] for r in sel})
            cods_csv = {c for (c, _o) in por}
            iguais, dif_valor, dif_desc = 0, [], []
            for cod, (desc, atual, ant) in linhas_doc.items():
                u, p = por.get((cod, "ULTIMO")), por.get((cod, "PENULTIMO"))
                if u is None:
                    continue
                ok = Decimal(u["VL_CONTA"]) == Decimal(atual)
                if ant is not None:
                    ok = ok and p is not None and Decimal(p["VL_CONTA"]) == Decimal(ant)
                elif p is not None and Decimal(p["VL_CONTA"]) != 0:
                    ok = False
                if ok:
                    iguais += 1
                else:
                    dif_valor.append({"cd_conta": cod, "doc": [atual, ant],
                                      "csv": [u["VL_CONTA"], p["VL_CONTA"] if p else None]})
                if u["DS_CONTA"].strip() != desc:
                    dif_desc.append({"cd_conta": cod, "doc": desc, "csv": u["DS_CONTA"].strip()})
            so_doc = sorted(set(linhas_doc) - cods_csv)
            so_csv = sorted(cods_csv - set(linhas_doc))
            so_csv_det = [{"cd_conta": c, "ds_conta": por[(c, "ULTIMO")]["DS_CONTA"] if (c, "ULTIMO") in por else None,
                           "valores": [por[(c, o)]["VL_CONTA"] for o in ("ULTIMO", "PENULTIMO") if (c, o) in por]}
                          for c in so_csv]
            r_emp["secoes"][arq] = {
                "contas_no_documento": len(linhas_doc), "contas_no_csv": len(cods_csv),
                "comparadas": len(linhas_doc) - len(so_doc), "iguais_atual_e_anterior": iguais,
                "diferencas_de_valor": dif_valor, "diferencas_de_descricao": dif_desc,
                "so_no_documento": so_doc, "so_no_csv": so_csv_det, "duplicidades_csv": dup,
                "versoes_csv": versoes, "escalas_csv": escalas}
            bloqueio |= bool(dif_valor or so_doc or dup) or versoes != ["1"] or escalas != ["MIL"]
        r_emp["secoes_ausentes_no_documento"] = sorted(set(SECOES.values()) - set(secoes))
        rel["empresas"][emp] = r_emp
    rel["resultado"] = "BLOQUEIO" if bloqueio else "IDENTIDADE_CONFIRMADA"
    with open(os.path.join(PASTA, "identidade_fonte.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rel, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for emp, r in rel["empresas"].items():
        print(emp, "doc sha confere:", r["sha256_confere_registro"])
        for arq, s in r["secoes"].items():
            print(f"  {arq:<11} doc={s['contas_no_documento']:>3} csv={s['contas_no_csv']:>3} "
                  f"iguais={s['iguais_atual_e_anterior']:>3} dif_valor={len(s['diferencas_de_valor'])} "
                  f"dif_desc={len(s['diferencas_de_descricao'])} so_doc={len(s['so_no_documento'])} "
                  f"so_csv={len(s['so_no_csv'])} dup={len(s['duplicidades_csv'])} "
                  f"versao={s['versoes_csv']} escala={s['escalas_csv']}")
    print("RESULTADO:", rel["resultado"], "| zip sha256:", rel["zip"]["sha256"])
    return 1 if bloqueio else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
