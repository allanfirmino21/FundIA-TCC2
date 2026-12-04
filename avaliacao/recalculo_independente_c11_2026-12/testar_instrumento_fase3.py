# Etapa 5.1 (C.1.1), Fase 3: teste do instrumento de comparação com divergências plantadas.
# Copia os insumos para uma pasta temporária, altera literais ou atributos de algumas afirmações,
# roda comparar_narrativas.py na cópia e confere a classe obtida contra a esperada pelo protocolo.
# Nada nesta pasta é alterado, exceto teste_instrumento_fase3.json.
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile

PASTA = os.path.dirname(os.path.abspath(__file__))
MUTACOES = [  # (id, campo, novo valor, classe esperada, o que simula)
    ("W01a", "literal_citado", "R$ 3,33 bilhões", "DIV_PERIODO", "lucro do período anterior citado como atual"),
    ("W07", "literal_citado", "R$ 6,63 milhões", "DIV_BASE", "resultado financeiro da DRE individual (erro da rodada inicial)"),
    ("W10a", "literal_citado", "R$ 14,28 bilhões", "DIV_CONCEITUAL", "liquidez com 1.01.01.02 somada (erro da rodada inicial)"),
    ("Z06b", "literal_citado", "R$ 169,28 milhões", "DIV_SINAL_DIRECAO", "sinal invertido"),
    ("W05", "atributos", "aumentou o resultado: valor>0", "DIV_SINAL_DIRECAO", "verbo de direção contrário"),
    ("B15a", "literal_citado", "R$ 190,76 bilhões", "DIV_ARREDONDAMENTO", "uma unidade abaixo, reproduzida por truncamento (A1)"),
    ("WC1a", "literal_citado", "R$ 2,47 bilhões", "DIV_NUMERICA", "valor sem coincidência"),
    ("Z01a", None, None, "CONFERE", "controle sem alteração"),
]


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="teste_fase3_") as tmp:
        for nome in ("comparar_narrativas.py", "segunda_via.csv", "ocorrencias.csv", "fonte_extraida.csv"):
            shutil.copy(os.path.join(PASTA, nome), tmp)
        with open(os.path.join(PASTA, "afirmacoes.csv"), encoding="utf-8", newline="") as f:
            linhas = list(csv.DictReader(f, delimiter=";"))
        for ida, campo, valor, _e, _d in MUTACOES:
            if campo:
                next(l for l in linhas if l["id"] == ida)[campo] = valor
        with open(os.path.join(tmp, "afirmacoes.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";", lineterminator="\n")
            w.writeheader()
            w.writerows(linhas)
        subprocess.run([sys.executable, "-I", "comparar_narrativas.py"], cwd=tmp, check=True,
                       stdout=subprocess.DEVNULL)
        with open(os.path.join(tmp, "comparacao.csv"), encoding="utf-8", newline="") as f:
            obtido = {r["id"]: r["classe_operacional"] for r in csv.DictReader(f, delimiter=";")}
    res = [{"id": i, "simula": d, "esperada": e, "obtida": obtido[i], "ok": obtido[i] == e}
           for i, _c, _v, e, d in MUTACOES]
    with open(os.path.join(PASTA, "teste_instrumento_fase3.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"casos": res, "todos_ok": all(r["ok"] for r in res)}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for r in res:
        print(r["id"], r["esperada"], r["obtida"], "OK" if r["ok"] else "FALHA")
    return 0 if all(r["ok"] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
