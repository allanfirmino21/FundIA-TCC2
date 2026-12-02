# Reauditoria exploratória do auditor 2.1 (TCC 2, revisão v6, Etapa 3.2).
#
# Avaliação exploratória posterior, sobre narrativas já conhecidas: não é
# validação independente. Não chama API de modelo, não regenera narrativas e
# não grava fora desta pasta. Protocolo: redacao_tcc2/relatorios/
# DIAGNOSTICO_V6_ETAPA3.md, Seção 8 e adendo de 02/12/2026.
#
# Uso (na raiz do projeto):  python -B avaliacao/reauditoria_auditor_21_2026-12-02/reauditar.py
#
# Produz, nesta pasta:
#   resultado_reauditoria.json  reprodução 1.0/2.0 (K1), comparação 2.0 → 2.1 nas
#                               19 narrativas, efeito acumulado de cada correção
#                               (A1, C1, D, B1, B2, R, C2) e SHA-256 dos insumos.

import datetime
import glob
import hashlib
import json
import os
import platform
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)

from modulos import auditoria as A  # noqa: E402
from modulos.extracao import extrair_documento  # noqa: E402

VM = os.path.join(RAIZ, "avaliacao", "validacao_manual")
EX = os.path.join(RAIZ, "avaliacao", "execucao_exploratoria_2026-10-18")
PRINCIPAIS = [f"{t}_ITR_2026-06-30_v1{s}" for s in ("_final", "_pos_decomposicao_v2")
              for t in ("WEGE3", "BBAS3", "ZAMP3")]


def sha(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def corpus():
    """Narrativas congeladas: (id, conjunto, secoes, dados, documento, auditoria gravada, caminhos)."""
    itens = []
    for pasta in sorted(os.listdir(VM)):
        base = os.path.join(VM, pasta)
        if not os.path.isdir(base):
            continue
        ra = os.path.join(base, "resultado_analisar.json")
        au = os.path.join(base, "auditoria.json")
        txt = glob.glob(os.path.join(base, "*_ITR_*.txt"))[0]
        analise = json.load(open(ra, encoding="utf-8"))["analise"]
        gravada = json.load(open(au, encoding="utf-8"))
        conjunto = ("principal" if pasta in PRINCIPAIS else "secundario")
        itens.append({"id": pasta, "conjunto": conjunto, "secoes": analise["secoes"],
                      "dados": analise["dados_extraidos"], "doc": txt, "gravada": gravada,
                      "arquivo_auditoria": au,
                      "sha256": {"resultado_analisar.json": sha(ra), "auditoria.json": sha(au),
                                 "documento": sha(txt)}})
    for t in ("WEGE3", "BBAS3", "ZAMP3"):
        rj = os.path.join(EX, t, "resultado.json")
        r = json.load(open(rj, encoding="utf-8"))
        txt = os.path.join(VM, f"{t}_ITR_2026-06-30_v1_pos_decomposicao_v2", f"{t}_ITR_2026-06-30.txt")
        itens.append({"id": f"exploratoria_2026-10-18/{t}", "conjunto": "secundario",
                      "secoes": r["analise"]["secoes"], "dados": r["analise"]["dados_extraidos"],
                      "doc": txt, "gravada": r["analise"]["auditoria"], "arquivo_auditoria": None,
                      "sha256": {"resultado.json": sha(rj), "documento": sha(txt)}})
    return itens


_RE_NUM = re.compile(r"-?\d[\d.]*(?:,\d+)?")


def numeros(v):
    """Todos os números das cadeias de uma verificação, em ordem, normalizados."""
    out = []
    for k in sorted(v):
        if isinstance(v[k], str):
            out += [x.replace(".", "").replace(",", ".") for x in _RE_NUM.findall(v[k])]
    return out


def niveis_reproducao(item, novo):
    """Níveis de igualdade com a auditoria gravada. As auditorias da versão 1.0
    foram gravadas antes do commit 27dfdd5, que acrescentou ao resumo a chave
    "auditor" (versão e metodologia); essa chave, e só ela, é desconsiderada
    na comparação da 1.0, como já faz test_versao_1_reproduz_as_auditorias_congeladas."""
    g = item["gravada"]
    if "auditor" not in g["resumo"]:
        novo = {"verificacoes": novo["verificacoes"],
                "resumo": {k: v for k, v in novo["resumo"].items() if k != "auditor"}}
    ver = [v["veredito"] for v in novo["verificacoes"]] == [v["veredito"] for v in g["verificacoes"]]
    num = ([numeros(v) for v in novo["verificacoes"]] == [numeros(v) for v in g["verificacoes"]]
           and all(novo["resumo"].get(k) == g["resumo"].get(k)
                   for k in ("total_numeros", "conferem", "divergentes", "nao_encontrados",
                             "taxa_conformidade")))
    txt = novo == g
    byt = None
    if item["arquivo_auditoria"]:
        serial = json.dumps(novo, ensure_ascii=False, indent=2).encode("utf-8").replace(b"\n", b"\r\n")
        byt = serial == open(item["arquivo_auditoria"], "rb").read()
    return {"vereditos": ver, "valores_numericos": num, "campos_textuais": txt, "bytes": byt}


def versao_gravada(g):
    return g["resumo"].get("auditor", {}).get("versao", "1.0")


def conforme(v):
    return v["veredito"] in ("CONFERE", "IGNORADO")


def frase(texto, trecho):
    i = texto.find(trecho)
    if i < 0:
        return None
    ini = A._inicio_da_frase(texto, i)
    fim = next((m.start() for m in A._RE_FIM_FRASE.finditer(texto, i + len(trecho))), len(texto))
    return texto[ini:fim + 1].strip().replace("\n", " ")


def classificar_mudanca(a, b):
    """a: verificação 2.0; b: verificação 2.1."""
    ca, cb = conforme(a), b["classe"] in ("conforme", "nao_aplicavel")
    if not ca and cb:
        return "alarme_eliminado"
    if ca and not cb:
        return "novo_verificar" if b["classe"] == "verificar" else "nova_divergencia_objetiva"
    if not ca and not cb:
        if b["classe"] == "verificar":
            return "reclassificado_verificar" if a.get("motivo", "").startswith("o texto atribui") \
                else "objetivo_para_verificar"
        return "alarme_objetivo_mantido"
    if a.get("conceito_reivindicado") != b.get("conceito_reivindicado"):
        return "conceito_mudou_sem_mudar_conformidade"
    return None


def comparar(item, v20, v21):
    assert len(v20["verificacoes"]) == len(v21["verificacoes"]), item["id"]
    mudancas, neutralizados = [], []
    for a, b in zip(v20["verificacoes"], v21["verificacoes"]):
        assert (a["secao"], a["trecho"], a["tipo"]) == (b["secao"], b["trecho"], b["tipo"])
        tipo = classificar_mudanca(a, b)
        alarme_20 = not conforme(a)
        if tipo or alarme_20:
            mudancas.append({
                "secao": a["secao"], "trecho": a["trecho"], "tipo_valor": a["tipo"],
                "mudanca": tipo or "alarme_mantido_identico",
                "frase": frase(item["secoes"][a["secao"]], a["trecho"]),
                "v20": {k: a.get(k) for k in ("veredito", "motivo", "conceito_reivindicado",
                                               "conceito_do_fato", "origem_fato")},
                "v21": {k: b.get(k) for k in ("veredito", "classe", "motivo", "conceito_reivindicado",
                                               "conceito_do_fato", "origem_fato", "sinal_origem",
                                               "alerta_conceitual")}})
        if b.get("sinal_origem") == "neutro_variacao":
            texto = item["secoes"][b["secao"]]
            i = texto.find(b["trecho"])
            s20 = A._sinal_contexto(texto, i) if i >= 0 else None
            neutralizados.append({"secao": b["secao"], "trecho": b["trecho"], "sinal_2_0": s20,
                                  "classe_2_1": b["classe"], "frase": frase(texto, b["trecho"])})
    outros_tipos_iguais = all(
        (a["veredito"], a.get("fato_mais_proximo") if a["tipo"] != "moeda" else None) ==
        (b["veredito"], b.get("fato_mais_proximo") if b["tipo"] != "moeda" else None)
        for a, b in zip(v20["verificacoes"], v21["verificacoes"]) if a["tipo"] != "moeda")
    r20, r21 = v20["resumo"], v21["resumo"]
    compat = {
        # "motivo" só existe quando há divergência, nas duas versões; ausente
        # quando a 2.1 confere um valor que a 2.0 acusava.
        "campos_2_0_presentes_nas_verificacoes_2_1": all(
            set(a) - {"motivo"} <= set(b) and ("motivo" in b) == (b["veredito"] != "CONFERE"
                                                                  and "motivo" in b)
            for a, b in zip(v20["verificacoes"], v21["verificacoes"])),
        "campos_2_0_presentes_no_resumo_2_1": set(r20) <= set(r21),
        "campos_novos_nas_verificacoes": sorted(set().union(*(set(b) - set(a) for a, b in
                                                              zip(v20["verificacoes"], v21["verificacoes"])))),
        "campos_novos_no_resumo": sorted(set(r21) - set(r20)),
        "itens_verificar_com_veredito_divergente": all(b["veredito"] == "DIVERGENTE" for b in
                                                       v21["verificacoes"] if b["classe"] == "verificar"),
    }
    return {
        "compatibilidade": compat,
        "resumo_2_0": {k: r20[k] for k in ("total_numeros", "conferem", "divergentes",
                                           "nao_encontrados", "taxa_conformidade")},
        "resumo_2_1": {k: r21[k] for k in ("total_numeros", "conferem", "divergentes",
                                           "nao_encontrados", "taxa_conformidade",
                                           "divergencias_objetivas", "para_verificar",
                                           "por_classe", "selo")},
        "alertas_conceituais_2_1": r21["verificacao_conceitual"]["alertas_conceituais"],
        "sinal_origem_2_1": r21["verificacao_conceitual"]["sinal_origem"],
        "percentuais_razoes_reais_identicos": outros_tipos_iguais,
        "mudancas": mudancas, "sinal_neutralizado": neutralizados}


# ── Efeito acumulado de cada correção (desligando regras por substituição em memória) ──

_NUNCA = re.compile(r"(?!x)x")
_ORIG = {n: getattr(A, n) for n in ("_LEXICO_21", "_apagar_parenteses_21", "_parenteses_fechados",
                                    "_RE_ROTULO_DEPOIS_21", "_MARCA_POS_21", "_RE_TRANSITIVO",
                                    "_RE_INTRANSITIVO", "_RE_SUBSTANTIVO", "_RE_VARIACAO_SEM_DIRECAO",
                                    "_enumeracao_ambigua", "_conceitos_entre_parenteses")}
_LEX20 = dict((c, r) for c, r in A._LEXICO_CONCEITOS)


def _apagar_20(trecho, lexico):
    t = A._RE_PARENTESE.sub(lambda m: " " * len(m.group(0)), trecho)
    i = t.rfind(")")
    return (" " * (i + 1) + t[i + 1:]) if i >= 0 else t


def configurar(ativas):
    for n, v in _ORIG.items():
        setattr(A, n, v)
    lex = []
    for c, r in _ORIG["_LEXICO_21"]:
        if c == "tributos_sobre_lucro" and "A1" not in ativas:
            r = _LEX20[c]
        if c == "variacao_caixa" and "C1" not in ativas:
            r = _LEX20[c]
        lex.append((c, r))
    A._LEXICO_21 = lex
    if "C1" not in ativas:
        A._apagar_parenteses_21 = _apagar_20
        A._parenteses_fechados = lambda trecho, lexico: [m.group(0)[1:-1] for m in
                                                         A._RE_PARENTESE.finditer(trecho)]
    if "D" not in ativas:
        A._RE_ROTULO_DEPOIS_21 = A._RE_ROTULO_DEPOIS
    if "B1" not in ativas:
        A._MARCA_POS_21 = A._MARCA_POS
    if "B2" not in ativas:
        for n in ("_RE_TRANSITIVO", "_RE_INTRANSITIVO", "_RE_SUBSTANTIVO", "_RE_VARIACAO_SEM_DIRECAO"):
            setattr(A, n, _NUNCA)
    if "R" not in ativas:
        A._enumeracao_ambigua = lambda *a, **k: None
    if "C2" not in ativas:
        A._conceitos_entre_parenteses = lambda *a, **k: []


ETAPAS = ["A1", "C1", "D", "B1", "B2", "R", "C2"]


def main():
    itens = corpus()
    saida = {
        "procedimento": "reauditoria exploratória do auditor 2.1 sobre narrativas congeladas; "
                        "não é validação independente; sem chamada a API e sem regeneração",
        "executado_em_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "chamadas_api": 0,
        "codigo_sha256": {f: sha(os.path.join(RAIZ, "modulos", f))
                          for f in ("auditoria.py", "metricas.py", "extracao.py")},
        "insumos": {it["id"]: it["sha256"] for it in itens},
        "reproducao_historica": {}, "comparacao_2_0_2_1": {}, "efeito_por_correcao": [],
    }
    docs = {it["id"]: extrair_documento(it["doc"]) for it in itens}

    # K1: reprodução com a versão gravada
    for it in itens:
        vg = versao_gravada(it["gravada"])
        novo = json.loads(json.dumps(A.auditar_narrativa(it["secoes"], docs[it["id"]], it["dados"],
                                                         versao=vg), ensure_ascii=False))
        saida["reproducao_historica"][it["id"]] = {
            "versao": vg, "chave_auditor_desconsiderada": "auditor" not in it["gravada"]["resumo"],
            **niveis_reproducao(it, novo)}

    # Comparação 2.0 → 2.1 com todas as correções
    configurar(set(ETAPAS))
    for it in itens:
        v20 = A.auditar_narrativa(it["secoes"], docs[it["id"]], it["dados"], versao="2.0")
        v21 = A.auditar_narrativa(it["secoes"], docs[it["id"]], it["dados"], versao="2.1")
        saida["comparacao_2_0_2_1"][it["id"]] = {"conjunto": it["conjunto"], **comparar(it, v20, v21)}

    # Efeito acumulado por correção (todas as 19 narrativas)
    ativas = set()
    for etapa in ["nenhuma"] + ETAPAS:
        if etapa != "nenhuma":
            ativas.add(etapa)
        configurar(ativas)
        linha = {"etapa": etapa, "ativas": [e for e in ETAPAS if e in ativas], "narrativas": {}}
        for it in itens:
            v21 = A.auditar_narrativa(it["secoes"], docs[it["id"]], it["dados"], versao="2.1")
            linha["narrativas"][it["id"]] = [
                {"secao": v["secao"], "trecho": v["trecho"], "classe": v["classe"]}
                for v in v21["verificacoes"] if v["classe"] not in ("conforme", "nao_aplicavel")]
        saida["efeito_por_correcao"].append(linha)
    configurar(set(ETAPAS))

    with open(os.path.join(AQUI, "resultado_reauditoria.json"), "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)

    for k, r in saida["reproducao_historica"].items():
        print("K1", k, r)
    for k, c in saida["comparacao_2_0_2_1"].items():
        r0, r1 = c["resumo_2_0"], c["resumo_2_1"]
        print(f"{k:48} 2.0 {r0['conferem']}/{r0['total_numeros']} -> 2.1 {r1['conferem']}/"
              f"{r1['total_numeros']} obj={r1['divergencias_objetivas']} ver={r1['para_verificar']} "
              f"selo={r1['selo']['nivel']} outros_iguais={c['percentuais_razoes_reais_identicos']}")
        for m in c["mudancas"]:
            print(f"     {m['mudanca']:38} {m['secao'][:14]:14} {m['trecho']:20} "
                  f"{m['v21']['classe']:20} {m['v21']['sinal_origem']} {m['v21']['alerta_conceitual']}")
    for linha in saida["efeito_por_correcao"]:
        n_pri = sum(len(linha["narrativas"][p]) for p in PRINCIPAIS)
        n_tot = sum(len(v) for v in linha["narrativas"].values())
        print(f"etapa {linha['etapa']:8} não conformes: principais {n_pri}, todas {n_tot}")


if __name__ == "__main__":
    main()
