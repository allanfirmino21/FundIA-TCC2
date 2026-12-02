# Gera as respostas gravadas usadas na conferência visual offline da interface
# (TCC 2, revisão v6, Etapa 3.2). Sem chamada a API: cada resposta é a
# resposta congelada de /analisar (resultado_analisar.json ou resultado.json
# da execução exploratória), com a auditoria original (histórica) ou
# substituída pela reauditoria offline com o auditor 2.1. As três respostas
# "sintetica_*" usam a base da WEGE3 (3ª rodada) com frases construídas para
# exercitar os níveis laranja, vermelho e neutro do selo; não são narrativas
# do sistema.
#
# Uso (na raiz do projeto):
#   python -B avaliacao/reauditoria_auditor_21_2026-12-02/interface/gerar_respostas.py

import copy
import glob
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, RAIZ)

from modulos.auditoria import auditar_narrativa  # noqa: E402
from modulos.extracao import extrair_documento  # noqa: E402

VM = os.path.join(RAIZ, "avaliacao", "validacao_manual")
EX = os.path.join(RAIZ, "avaliacao", "execucao_exploratoria_2026-10-18")
SAIDA = os.path.join(AQUI, "respostas")


def carregar(pasta):
    d = os.path.join(VM, pasta)
    r = json.load(open(os.path.join(d, "resultado_analisar.json"), encoding="utf-8"))
    return r, extrair_documento(glob.glob(os.path.join(d, "*_ITR_*.txt"))[0])


def com_auditoria(resposta, secoes_doc, secoes=None):
    r = copy.deepcopy(resposta)
    if secoes is not None:
        r["analise"]["secoes"] = secoes
    r["analise"]["auditoria"] = auditar_narrativa(r["analise"]["secoes"], secoes_doc,
                                                  r["analise"]["dados_extraidos"], versao="2.1")
    return r


def gravar(nome, resposta, descricao):
    resposta = dict(resposta)
    resposta["_conferencia_offline"] = descricao
    with open(os.path.join(SAIDA, f"{nome}.json"), "w", encoding="utf-8") as f:
        json.dump(resposta, f, ensure_ascii=False, indent=1)
    a = resposta["analise"]["auditoria"]["resumo"]
    print(f"{nome:32} {a.get('auditor', {}).get('versao', '1.0')} {a['conferem']}/{a['total_numeros']} "
          f"selo={a.get('selo', {}).get('nivel', '(sem selo: resposta histórica)')}")


def main():
    os.makedirs(SAIDA, exist_ok=True)
    r3 = "_ITR_2026-06-30_v1_pos_decomposicao_v2"
    wege, doc_wege = carregar("WEGE3" + r3)
    gravar("wege3_r3_historica", wege, "WEGE3, 3ª rodada: resposta congelada, auditoria 2.0 gravada")
    gravar("wege3_r3_v21", com_auditoria(wege, doc_wege),
           "WEGE3, 3ª rodada: mesma narrativa, reauditada offline com o auditor 2.1")
    for t in ("BBAS3", "ZAMP3"):
        r, d = carregar(t + r3)
        gravar(f"{t.lower()}_r3_v21", com_auditoria(r, d),
               f"{t}, 3ª rodada: narrativa congelada reauditada offline com o auditor 2.1")
    r, d = carregar("ZAMP3_ITR_2026-06-30_v1_pos_prompt2")
    gravar("zamp3_pos_prompt2_v21", com_auditoria(r, d),
           "ZAMP3, estado intermediário com o erro real de R$ 289,21 milhões, auditor 2.1")
    r = json.load(open(os.path.join(EX, "ZAMP3", "resultado.json"), encoding="utf-8"))
    _, d = carregar("ZAMP3" + r3)
    gravar("zamp3_exploratoria_v21", com_auditoria(r, d),
           "ZAMP3, execução exploratória de 18/10/2026 (R$ 26,76 milhões), auditor 2.1")
    r, _ = carregar("BBAS3_ITR_2026-06-30_v1")
    gravar("bbas3_r1_historica_v10", r, "BBAS3, 1ª rodada: resposta congelada, auditoria 1.0 gravada")

    base = {k: "" for k in wege["analise"]["secoes"]}
    ok = ("O lucro foi de R$ 3,23 bilhões, e a dívida bruta somou R$ 5,07 bilhões. "
          "A receita foi de R$ 19,61 bilhões. ")
    casos = {
        "sintetica_laranja": ok * 4 + "O prejuízo foi de R$ 3,23 bilhões.",
        "sintetica_vermelha": ok + "O lucro foi de R$ 4,44 trilhões.",
        "sintetica_neutra": "A empresa teve um semestre de resultados estáveis.",
    }
    for nome, texto in casos.items():
        secoes = dict(base, RESUMO=texto)
        gravar(nome, com_auditoria(wege, doc_wege, secoes),
               f"frases construídas sobre a base da WEGE3 (3ª rodada), para o nível do selo: {nome}")


if __name__ == "__main__":
    main()
