# Experimento sintético de aceitação acidental (TCC 1) e frases plantadas,
# com os auditores 1.0, 2.0 e 2.1, nas mesmas sementes (0 a 19). Usa as funções
# dos scripts históricos sem alterá-los:
#   avaliacao/testar_falso_positivo_auditor.py  (base de fatos, geração, legítimos)
#   avaliacao/testar_auditor_plantado.py        (5 frases plantadas)
# Os textos aleatórios são gerados uma vez por semente, na formatação monetária
# histórica (formatacao_legada), como no experimento original de 19/07/2026, e
# auditados pelas três versões. Sem chamada a API.
#
# Uso (na raiz do projeto):
#   python -B avaliacao/reauditoria_auditor_21_2026-12-02/experimentos_sinteticos.py

import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "avaliacao"))

from modulos import auditoria as A  # noqa: E402
from modulos.metricas import formatacao_legada  # noqa: E402
import testar_falso_positivo_auditor as FP  # noqa: E402
import testar_auditor_plantado as PL  # noqa: E402

VERSOES = ("1.0", "2.0", "2.1")
# Resultado publicado do experimento original (avaliacao/resultado_falso_positivo_2026-07-19.txt)
ORIGINAL_MOEDAS = [8, 8, 6, 6, 4, 7, 9, 7, 12, 5, 3, 2, 3, 4, 6, 8, 5, 7, 9, 4]


def textos_da_semente(semente, moedas_excl, pcts_excl):
    rng = random.Random(semente)
    pcts = FP.gerar_pcts_fora_da_base(rng, pcts_excl)
    moedas = FP.gerar_moedas_fora_da_base(rng, moedas_excl)
    return (" ".join(f"O indicador apurado ficou em {str(v).replace('.', ',')}%." for v in pcts),
            " ".join(f"O montante registrado foi de {m}." for m in moedas))


def contar(texto, tipo, versao):
    res = A.auditar_narrativa({"TESTE": texto}, FP.SECOES_DOC, FP.DADOS, versao=versao)
    checks = [v for v in res["verificacoes"] if v["tipo"] == tipo]
    assert len(checks) == FP.N_POR_SEMENTE
    return sum(1 for c in checks if c["veredito"] == "CONFERE")


def legitimos(versao):
    res = A.auditar_narrativa({"TESTE": FP.FRASES_LEGITIMAS}, FP.SECOES_DOC, FP.DADOS, versao=versao)
    checks = [v for v in res["verificacoes"] if v["veredito"] != "IGNORADO"]
    return sum(1 for v in checks if v["veredito"] == "CONFERE"), len(checks)


def plantadas(versao):
    out = []
    for frase, esperado, porque in PL.CASOS:
        res = A.auditar_narrativa({"TESTE": frase}, PL.SECOES_DOC, PL.DADOS, versao=versao)
        contadas = [v for v in res["verificacoes"] if v["veredito"] != "IGNORADO"]
        obtido = contadas[0]["veredito"] if contadas else "SEM_NUMERO"
        out.append({"frase": frase, "esperado": esperado, "obtido": obtido, "ok": obtido == esperado,
                    "classe_2_1": contadas[0].get("classe") if contadas else None})
    return out


def main():
    with formatacao_legada():
        moedas_excl, pcts_excl, *_ = FP.montar_exclusoes()
        textos = [textos_da_semente(s, moedas_excl, pcts_excl) for s in range(FP.N_SEMENTES)]
    saida = {"sementes": list(range(FP.N_SEMENTES)), "n_por_semente": FP.N_POR_SEMENTE,
             "original_2026_07_19_moedas": ORIGINAL_MOEDAS, "versoes": {}}
    for versao in VERSOES:
        moedas = [contar(tm, "moeda", versao) for _, tm in textos]
        pcts = [contar(tp, "percentual", versao) for tp, _ in textos]
        ok, total = legitimos(versao)
        saida["versoes"][versao] = {"moedas_aceitas_por_semente": moedas, "moedas_total": sum(moedas),
                                    "percentuais_aceitos_por_semente": pcts, "percentuais_total": sum(pcts),
                                    "legitimos": f"{ok}/{total}", "plantadas": plantadas(versao)}
    m20 = saida["versoes"]["2.0"]["moedas_aceitas_por_semente"]
    m21 = saida["versoes"]["2.1"]["moedas_aceitas_por_semente"]
    saida["pioras_2_1_sobre_2_0"] = [{"semente": s, "2.0": a, "2.1": b}
                                    for s, (a, b) in enumerate(zip(m20, m21)) if b > a]
    saida["v1_reproduz_original"] = saida["versoes"]["1.0"]["moedas_aceitas_por_semente"] == ORIGINAL_MOEDAS
    with open(os.path.join(AQUI, "resultado_experimentos_sinteticos.json"), "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)
    for v, r in saida["versoes"].items():
        print(v, "moedas", r["moedas_total"], r["moedas_aceitas_por_semente"], "| pcts", r["percentuais_total"],
              "| legítimos", r["legitimos"], "| plantadas", sum(p["ok"] for p in r["plantadas"]), "/5")
    print("1.0 reproduz o original:", saida["v1_reproduz_original"], "| pioras 2.1:", saida["pioras_2_1_sobre_2_0"])


if __name__ == "__main__":
    main()
