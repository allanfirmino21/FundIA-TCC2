# Etapa 5.1 (C.1.1), Fase 1: extrai do ZIP oficial da CVM as linhas das três empresas, sem
# nenhuma operação aritmética. Grava fonte_extraida.csv (UTF-8, tudo como texto) e
# integridade_fonte.json (unicidade da chave contábil, versão, moeda, escala).
# Não importa código do FundIA. Uso: python -I extrair_fonte.py [caminho_do_zip]
import csv
import hashlib
import io
import json
import os
import sys
import zipfile
from collections import Counter
from datetime import datetime, timezone

PASTA = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(PASTA, "..", ".."))
ZIP_PADRAO = os.path.join(RAIZ, "auditoria_execucao_2026-10-18", "itr_cia_aberta_2026.zip")
ARQUIVOS = ("BPA_con", "BPP_con", "DRE_con", "DFC_MI_con", "BPA_ind", "BPP_ind", "DRE_ind", "DFC_MI_ind")
EMPRESAS = {"5410": "WEGE3", "1023": "BBAS3", "24317": "ZAMP3"}
DT_REFER, VERSAO = "2026-06-30", "1"
COLUNAS = ("ARQUIVO", "LINHA_ORIGEM", "TICKER", "CNPJ_CIA", "DT_REFER", "VERSAO", "DENOM_CIA", "CD_CVM",
           "GRUPO_DFP", "MOEDA", "ESCALA_MOEDA", "ORDEM_EXERC", "DT_INI_EXERC", "DT_FIM_EXERC",
           "CD_CONTA", "DS_CONTA", "VL_CONTA", "ST_CONTA_FIXA")
CHAVE = ("ARQUIVO", "CD_CVM", "VERSAO", "GRUPO_DFP", "ORDEM_EXERC", "DT_INI_EXERC", "DT_FIM_EXERC", "CD_CONTA")


def main(argv) -> int:
    zip_path = argv[1] if len(argv) > 1 else ZIP_PADRAO
    with open(zip_path, "rb") as f:
        zb = f.read()
    z = zipfile.ZipFile(io.BytesIO(zb))
    saida, outras_versoes = [], Counter()
    for arq in ARQUIVOS:
        with z.open(f"itr_cia_aberta_{arq}_2026.csv") as f:
            for i, r in enumerate(csv.DictReader(io.TextIOWrapper(f, encoding="latin-1"), delimiter=";"), start=2):
                cd = r["CD_CVM"].lstrip("0")
                if cd not in EMPRESAS or r["DT_REFER"] != DT_REFER:
                    continue
                if r["VERSAO"] != VERSAO:
                    outras_versoes[(EMPRESAS[cd], arq, r["VERSAO"])] += 1
                    continue
                linha = {c: r.get(c, "") for c in COLUNAS if c not in ("ARQUIVO", "LINHA_ORIGEM", "TICKER")}
                linha.update({"ARQUIVO": arq, "LINHA_ORIGEM": str(i), "TICKER": EMPRESAS[cd]})
                linha["CD_CVM"] = cd
                saida.append(linha)
    cont = Counter(tuple(l[c] for c in CHAVE) for l in saida)
    dup = [list(k) for k, n in cont.items() if n > 1]
    integ = {"fase": 1, "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "zip_sha256": hashlib.sha256(zb).hexdigest(), "linhas_extraidas": len(saida),
             "chave_contabil": list(CHAVE), "duplicidades": dup,
             "outras_versoes_descartadas": {"|".join(k): n for k, n in outras_versoes.items()},
             "por_empresa_arquivo": {}, "conferencias": {}}
    for emp in EMPRESAS.values():
        for arq in ARQUIVOS:
            sel = [l for l in saida if l["TICKER"] == emp and l["ARQUIVO"] == arq]
            integ["por_empresa_arquivo"][f"{emp}|{arq}"] = {
                "linhas": len(sel), "versao": sorted({l["VERSAO"] for l in sel}),
                "moeda": sorted({l["MOEDA"] for l in sel}), "escala": sorted({l["ESCALA_MOEDA"] for l in sel}),
                "cnpj": sorted({l["CNPJ_CIA"] for l in sel}),
                "periodos": sorted({f"{l['ORDEM_EXERC']}|{l['DT_INI_EXERC']}|{l['DT_FIM_EXERC']}" for l in sel})}
    todas = integ["por_empresa_arquivo"].values()
    integ["conferencias"] = {
        "sem_duplicidade": not dup,
        "versao_unica_1": all(v["versao"] == ["1"] for v in todas if v["linhas"]),
        "moeda_real": all(v["moeda"] == ["REAL"] for v in todas if v["linhas"]),
        "escala_mil": all(v["escala"] == ["MIL"] for v in todas if v["linhas"]),
        "um_cnpj_por_empresa": all(len(v["cnpj"]) == 1 for v in todas if v["linhas"]),
        "arquivos_sem_linhas": [k for k, v in integ["por_empresa_arquivo"].items() if not v["linhas"]]}
    with open(os.path.join(PASTA, "fonte_extraida.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writeheader()
        w.writerows(saida)
    with open(os.path.join(PASTA, "integridade_fonte.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(integ, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("linhas:", len(saida), "| duplicidades:", len(dup), "| conferências:", integ["conferencias"])
    ok = all(v for k, v in integ["conferencias"].items() if k != "arquivos_sem_linhas")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
