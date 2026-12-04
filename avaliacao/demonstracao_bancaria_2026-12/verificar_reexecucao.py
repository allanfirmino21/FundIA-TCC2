# Etapa 5.3 (A.3): verificação da reexecução dos componentes determinísticos da BBAS3.
#
# Somente leitura sobre os artefatos históricos. Confere os SHA-256 da terceira rodada da
# validação manual e da resposta gravada da página offline contra os registros da época;
# reexecuta, com o código atual, a extração e o cálculo das métricas a partir do documento
# congelado e compara com as métricas gravadas; reexecuta os auditores 2.0 e 2.1 e compara com as
# auditorias gravadas. Registra as versões do código e das dependências. Sem rede, sem modelo.
#
# Uso (na raiz do projeto): python -I -B avaliacao/demonstracao_bancaria_2026-12/verificar_reexecucao.py
# Saída: verificacao_reexecucao.json, nesta pasta.
import copy
import glob
import hashlib
import importlib.metadata as md
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)

from modulos.auditoria import auditar_narrativa  # noqa: E402
from modulos.extracao import extrair_documento  # noqa: E402
from modulos.metricas import calcular_metricas  # noqa: E402

R3 = os.path.join(RAIZ, "avaliacao", "validacao_manual", "BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2")
REAUD = os.path.join(RAIZ, "avaliacao", "reauditoria_auditor_21_2026-12-02")
RESPOSTA = os.path.join(REAUD, "interface", "respostas", "bbas3_r3_v21.json")
REG_R3 = os.path.join(RAIZ, "avaliacao", "validacao_manual", "RELATORIO_correcao_causalidade.md")
REG_REAUD = os.path.join(REAUD, "REGISTRO.md")
BUILD = os.path.join(AQUI, "build")
UNIDADES = {"trilhão": 1e12, "trilhões": 1e12, "bilhão": 1e9, "bilhões": 1e9,
            "milhão": 1e6, "milhões": 1e6, "mil": 1e3}
CARTOES = [("receita_principal", "descricao"), ("receita_principal", "valor_atual"),
           ("receita_principal", "valor_anterior"), ("receita_principal", "variacao_pct"),
           ("lucro_liquido", "valor_atual"), ("lucro_liquido", "valor_anterior"),
           ("lucro_liquido", "variacao_pct"), ("endividamento", "depositos"),
           ("endividamento", "depositos_anterior"), ("endividamento", "variacao_depositos_pct"),
           ("endividamento", "divida_liquida"), ("endividamento", "captacao_mercado_aberto"),
           ("ebitda", "valor_atual"), ("ebitda", "variacao_pct"), ("ebitda", "valor_anterior")]


def sha256(caminho):
    return hashlib.sha256(open(caminho, "rb").read()).hexdigest()


def registro_r3():
    """Hashes registrados em RELATORIO_correcao_causalidade.md para a pasta da terceira rodada."""
    reg = {}
    for linha in open(REG_R3, encoding="utf-8"):
        m = re.match(r"^([0-9a-f]{64})\s+(BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2/\S+)$",
                     linha.strip())
        if m:
            reg[m.group(2).split("/", 1)[1]] = m.group(1)
    return reg


def registro_reauditoria(nome):
    for linha in open(REG_REAUD, encoding="utf-8"):
        if f"`interface/respostas/{nome}`" in linha:
            return re.search(r"`([0-9a-f]{64})`", linha).group(1)
    return None


def folhas(obj, caminho=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from folhas(v, f"{caminho}.{k}" if caminho else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from folhas(v, f"{caminho}[{i}]")
    else:
        yield caminho, obj


def valor_monetario(texto):
    m = re.fullmatch(r"([+-]?)R\$ ([\d.]+,\d+) (\w+)", str(texto))
    if not m:
        return None
    numero = float(m.group(2).replace(".", "").replace(",", "."))
    return (-1 if m.group(1) == "-" else 1) * numero * UNIDADES[m.group(3)]


def comparar_auditoria(a, b):
    """Igualdade das verificações (valor citado, seção, veredito, classe) e do resumo."""
    def chave(v):
        return (v.get("texto"), v.get("secao"), v.get("veredito"), v.get("classe"))
    va = [chave(v) for v in a["verificacoes"]]
    vb = [chave(v) for v in b["verificacoes"]]
    return {"verificacoes_iguais": va == vb, "resumo_igual": a["resumo"] == b["resumo"],
            "auditoria_identica": a == b}


def resumo_curto(aud):
    r = aud["resumo"]
    return {"versao": r.get("auditor", {}).get("versao", "1.0"), "conferem": r["conferem"],
            "total_numeros": r["total_numeros"], "divergentes": r.get("divergentes"),
            "nao_encontrados": r.get("nao_encontrados"), "verificar": r.get("verificar"),
            "selo": (r.get("selo") or {}).get("nivel")}


def versao(dist):
    try:
        return md.version(dist)
    except md.PackageNotFoundError:
        return None


def pacote_node(nome):
    p = os.path.join(RAIZ, "frontend", "node_modules", *nome.split("/"), "package.json")
    return json.load(open(p, encoding="utf-8"))["version"] if os.path.exists(p) else None


def git(*args):
    return subprocess.run(["git", "-C", RAIZ, *args], capture_output=True, text=True).stdout.strip()


def main():
    falhas = []
    reg = registro_r3()
    hashes = {}
    for nome in ("BBAS3_ITR_2026-06-30.txt", "resultado_analisar.json", "narrativa.md",
                 "auditoria.json", "execucao.json"):
        atual = sha256(os.path.join(R3, nome))
        if nome.endswith(".txt"):
            registrado = open(os.path.join(R3, nome + ".sha256"), encoding="utf-8").read().split()[0]
            fonte = f"{nome}.sha256 e execucao.json (fonte_sha256)"
        else:
            registrado = reg.get(nome)
            fonte = "validacao_manual/RELATORIO_correcao_causalidade.md"
        hashes[f"validacao_manual/BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2/{nome}"] = {
            "sha256": atual, "registrado": registrado, "registro": fonte, "confere": atual == registrado}
    atual = sha256(RESPOSTA)
    registrado = registro_reauditoria("bbas3_r3_v21.json")
    hashes["reauditoria_auditor_21_2026-12-02/interface/respostas/bbas3_r3_v21.json"] = {
        "sha256": atual, "registrado": registrado, "registro": "reauditoria .../REGISTRO.md",
        "confere": atual == registrado}
    for k, v in hashes.items():
        if not v["confere"]:
            falhas.append(f"hash diverge: {k}")
    execucao = json.load(open(os.path.join(R3, "execucao.json"), encoding="utf-8"))
    if execucao.get("fonte_sha256") != hashes[next(iter(hashes))]["sha256"]:
        falhas.append("fonte_sha256 de execucao.json difere do documento")

    hist = json.load(open(os.path.join(R3, "resultado_analisar.json"), encoding="utf-8"))
    resp = json.load(open(RESPOSTA, encoding="utf-8"))
    mesma_base = {"dados_extraidos_iguais": hist["analise"]["dados_extraidos"]
                  == resp["analise"]["dados_extraidos"],
                  "secoes_iguais": hist["analise"]["secoes"] == resp["analise"]["secoes"]}
    if not all(mesma_base.values()):
        falhas.append("a resposta da página offline não usa a mesma base da terceira rodada")

    secoes_doc = extrair_documento(glob.glob(os.path.join(R3, "*_ITR_*.txt"))[0])
    dados_novos = calcular_metricas(secoes_doc)
    dados_hist = hist["analise"]["dados_extraidos"]
    antigas, novas = dict(folhas(dados_hist)), dict(folhas(dados_novos))
    diferencas = []
    for caminho in sorted(set(antigas) | set(novas)):
        a, n = antigas.get(caminho), novas.get(caminho)
        if a == n:
            continue
        va, vn = valor_monetario(a), valor_monetario(n)
        singular = bool(re.fullmatch(r"[+-]?R\$ 1,\d\d bilhões", str(a))) and \
            str(n) == str(a).replace("bilhões", "bilhão")
        diferencas.append({"campo": caminho, "gravado": a, "reexecutado": n,
                           "valor_gravado": va, "valor_reexecutado": vn,
                           "mesmo_valor_numerico": va is not None and va == vn,
                           "tipo": "concordancia de numero (correcao A.2)" if singular else "outra"})
    if len(diferencas) != 6 or not all(d["mesmo_valor_numerico"] and d["tipo"] != "outra"
                                       for d in diferencas):
        falhas.append(f"diferenças inesperadas nas métricas: {len(diferencas)}")
    cartoes = {f"{b}.{c}": {"gravado": dados_hist.get(b, {}).get(c),
                            "reexecutado": dados_novos.get(b, {}).get(c)} for b, c in CARTOES}
    for k, v in cartoes.items():
        v["igual"] = v["gravado"] == v["reexecutado"]
        if not v["igual"]:
            falhas.append(f"valor de cartão diverge: {k}")

    narrativa = hist["analise"]["secoes"]
    aud20 = auditar_narrativa(narrativa, secoes_doc, copy.deepcopy(dados_hist), versao="2.0")
    aud21 = auditar_narrativa(narrativa, secoes_doc, copy.deepcopy(dados_hist), versao="2.1")
    aud21_novos = auditar_narrativa(narrativa, secoes_doc, copy.deepcopy(dados_novos), versao="2.1")
    gravada20 = hist["analise"]["auditoria"]
    gravada20_arquivo = json.load(open(os.path.join(R3, "auditoria.json"), encoding="utf-8"))
    gravada21 = resp["analise"]["auditoria"]
    auditorias = {
        "historica_2_0_gravada": resumo_curto(gravada20),
        "auditoria_json_igual_a_resposta_historica": gravada20_arquivo == gravada20,
        "reexecucao_2_0": {**resumo_curto(aud20), **comparar_auditoria(aud20, gravada20)},
        "reauditoria_2_1_gravada_em_02_12": resumo_curto(gravada21),
        "reexecucao_2_1": {**resumo_curto(aud21), **comparar_auditoria(aud21, gravada21)},
        "reexecucao_2_1_com_metricas_reexecutadas": {
            **resumo_curto(aud21_novos),
            "verificacoes_iguais_a_2_1_gravada":
                comparar_auditoria(aud21_novos, gravada21)["verificacoes_iguais"]},
    }
    if not (auditorias["reexecucao_2_0"]["verificacoes_iguais"]
            and auditorias["reexecucao_2_1"]["verificacoes_iguais"]):
        falhas.append("reexecução dos auditores difere das auditorias gravadas")

    build = {}
    if os.path.isdir(BUILD):
        for p in sorted(glob.glob(os.path.join(BUILD, "**", "*.*"), recursive=True)):
            if p.endswith((".html", ".js", ".css")):
                build[os.path.relpath(p, AQUI).replace("\\", "/")] = sha256(p)
    alterados = git("status", "--porcelain", "--", "modulos", "frontend", "config.py")
    versoes = {
        "git_head": git("rev-parse", "HEAD"), "git_describe": git("describe", "--tags", "--always"),
        "modulos_frontend_config_sem_alteracao_local": alterados == "",
        "codigo_sha256": {f: sha256(os.path.join(RAIZ, f)) for f in
                          ("modulos/extracao.py", "modulos/metricas.py", "modulos/auditoria.py",
                           "frontend/src/components/Analise.jsx", "frontend/src/offline.jsx",
                           "frontend/offline.html", "frontend/vite.offline.config.js")},
        "python": sys.version.split()[0],
        "pacotes_python": {d: versao(d) for d in ("pdfplumber", "pillow")},
        "node": subprocess.run(["node", "--version"], capture_output=True, text=True,
                               shell=(os.name == "nt")).stdout.strip(),
        "pacotes_node": {p: pacote_node(p) for p in ("vite", "react", "react-dom",
                                                      "@vitejs/plugin-react", "lucide-react")},
        "build_sha256": build,
    }
    if not versoes["modulos_frontend_config_sem_alteracao_local"]:
        falhas.append("há alterações locais em modulos/, frontend/ ou config.py")

    saida = {
        "executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "narrativa_historica": {
            "pasta": "avaliacao/validacao_manual/BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2",
            "inicio_utc": execucao["inicio_utc"], "fim_utc": execucao["fim_utc"],
            "horario_de_brasilia": "26/09/2026, 22h11 a 22h13 (UTC-3)",
            "modelo_pedido": execucao.get("modelo_llm_narrativa"),
            "modelo_devolvido": "não registrado",
            "git_commit": execucao.get("git_commit"),
            "diff_pendente_sha256": execucao.get("codigo_pendente", {}).get("git_diff_head_sha256")},
        "hashes_artefatos_historicos": hashes,
        "resposta_offline_mesma_base_da_terceira_rodada": mesma_base,
        "metricas_diferencas": diferencas,
        "cartoes_exibidos": cartoes,
        "auditorias": auditorias,
        "versoes": versoes,
        "falhas": falhas,
        "situacao": "CONFERE" if not falhas else "DIVERGE",
    }
    with open(os.path.join(AQUI, "verificacao_reexecucao.json"), "w", encoding="utf-8",
              newline="\n") as f:
        json.dump(saida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(saida["situacao"], "| diferenças de métricas:", len(diferencas), "| 2.0:",
          auditorias["reexecucao_2_0"]["conferem"], "/", auditorias["reexecucao_2_0"]["total_numeros"],
          "| 2.1:", auditorias["reexecucao_2_1"]["conferem"], "/",
          auditorias["reexecucao_2_1"]["total_numeros"])
    for x in falhas:
        print("  FALHA:", x)
    return 0 if not falhas else 1


if __name__ == "__main__":
    sys.exit(main())
