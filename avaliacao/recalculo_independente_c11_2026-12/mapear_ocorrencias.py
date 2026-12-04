# Etapa 5.1 (C.1.1): mapeia cada ocorrência numérica das três narrativas da terceira rodada
# a uma afirmação de afirmacoes.csv. Lê só o texto das narrativas (narrativa.md), nunca as
# saídas do sistema. Uso: python -I mapear_ocorrencias.py
import csv
import os
import re
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(PASTA, "..", ".."))
VM = os.path.join(RAIZ, "avaliacao", "validacao_manual")
PADRAO = re.compile(r"[-−+]?R\$\s?[-−+]?\d[\d.]*(?:,\d+)?(?:\s(?:bilhões|bilhão|milhões|milhão|mil))?"
                    r"|\d[\d.]*,\d+%|\d+%|\d+,\d+\svezes|\d+\svezes")
EMPRESAS = ("WEGE3", "BBAS3", "ZAMP3")


def main() -> int:
    with open(os.path.join(PASTA, "afirmacoes.csv"), encoding="utf-8", newline="") as f:
        afirm = list(csv.DictReader(f, delimiter=";"))
    por_literal = {}
    for a in afirm:
        chave = (a["empresa"], a["literal_citado"])
        if chave in por_literal:
            print(f"ERRO: literal repetido na especificação: {chave}")
            return 1
        por_literal[chave] = a["id"]
    linhas, faltas = [], []
    for emp in EMPRESAS:
        caminho = os.path.join(VM, f"{emp}_ITR_2026-06-30_v1_pos_decomposicao_v2", "narrativa.md")
        secao, n = "", 0
        with open(caminho, encoding="utf-8") as f:
            texto = f.read()
        for linha in texto.split("\n"):
            if linha.startswith("### "):
                secao = linha[4:].strip()
                continue
            for m in PADRAO.finditer(linha):
                n += 1
                lit = m.group(0)
                a, b = max(0, m.start() - 80), min(len(linha), m.end() + 40)
                contexto = (linha[a:m.start()] + "[[" + lit + "]]" + linha[m.end():b]).replace(";", ",")
                if lit == "R$ 100":
                    ida, situacao = "", "recurso_didatico_fora_do_inventario"
                else:
                    ida = por_literal.get((emp, lit), "")
                    situacao = "mapeada" if ida else "SEM_AFIRMACAO"
                    if not ida:
                        faltas.append((emp, n, lit))
                linhas.append({"empresa": emp, "ocorrencia": f"{n:02d}", "secao": secao, "literal": lit,
                               "id_afirmacao": ida, "situacao": situacao, "contexto": contexto})
    with open(os.path.join(PASTA, "ocorrencias.csv"), "w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    usadas = {l["id_afirmacao"] for l in linhas if l["id_afirmacao"]}
    sem_ocorrencia = [a["id"] for a in afirm if a["id"] not in usadas]
    mapeadas = sum(1 for l in linhas if l["situacao"] == "mapeada")
    print(f"ocorrências: {len(linhas)}; mapeadas: {mapeadas}; didáticas: "
          f"{sum(1 for l in linhas if l['situacao'].startswith('recurso'))}; sem afirmação: {len(faltas)}")
    print(f"afirmações: {len(afirm)}; sem ocorrência: {sem_ocorrencia}")
    for emp in EMPRESAS:
        print(emp, "ocorrências mapeadas:", sum(1 for l in linhas if l["empresa"] == emp and l["situacao"] == "mapeada"),
              "| afirmações:", sum(1 for a in afirm if a["empresa"] == emp))
    return 0 if not faltas and not sem_ocorrencia else 1


if __name__ == "__main__":
    sys.exit(main())
