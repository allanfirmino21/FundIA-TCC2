# Etapa 5.2 (A.4): custo estimado de redação por narrativa no experimento Flash x Pro.
#
# Primeira via, em aritmética Decimal. Lê, sem alterar, os registros congelados do experimento
# (../experimento_flash_pro.csv e ../experimento_flash_pro_descartadas.csv), as tarifas de
# tarifas.csv e as cotações PTAX de fontes/. Antes de calcular, confere os SHA-256 das entradas e
# procura cada tarifa no bloco "Standard" do modelo nas três cópias arquivadas da página oficial de
# preços. Sem rede, sem chamada a modelo, sem código do FundIA.
#
# Fontes da Google em dois modos (ver fontes/FONTES.md):
# - integral: as quatro cópias arquivadas estão em fontes/; o script confere seus hashes, lê as
#   tarifas delas e confere que fontes/trechos_fontes_google.txt é exatamente o que elas geram;
# - trechos: nenhuma cópia integral presente (caso do repositório público); o script lê os mesmos
#   blocos de fontes/trechos_fontes_google.txt, conferido pelo hash. As saídas são idênticas.
#
# Uso: python -I calcular_custos.py
#      python -I calcular_custos.py --gerar-trechos   (só no modo integral; regrava os trechos)
# Saídas: custos_individuais.csv e custos_consolidados.json, nesta pasta.
import csv
import gzip
import hashlib
import json
import os
import re
import sys
from decimal import Decimal, getcontext
from html.parser import HTMLParser

getcontext().prec = 60
PASTA = os.path.dirname(os.path.abspath(__file__))
AVALIACAO = os.path.dirname(PASTA)
FONTES = os.path.join(PASTA, "fontes")
MILHAO = Decimal(1000000)

# SHA-256 esperados. Os CSVs do experimento são conferidos com CRLF normalizado para LF, como em
# flash_pro/RESUMO_EXPERIMENTO_FLASH_PRO.md (os arquivos não têm -text no .gitattributes).
ENTRADAS_LF = {
    "experimento_flash_pro.csv": "a618a73b8aba3765bd637fcbcf7939609e87fed881af44dec0e4df67eaaddfda",
    "experimento_flash_pro_descartadas.csv":
        "fe73b1ad317dc6984202d41631b72e69fa9176b8ca4874c1764a28a88e677805",
}
FONTES_INTEGRAIS = {
    "precos_gemini_api_wayback_20260830231358.html":
        "8ea66d44da88a2c11a2ffb2956d4d01d5508559e32535a45e377d9afe8e688ec",
    "precos_gemini_api_wayback_20260802003957.html.gz":
        "3194be213dfb9df21596d4e2fefef2d4bb515672e7547a47a88f3e17a40eff92",
    "precos_gemini_api_wayback_20261102112127.html.gz":
        "796b9debf77c61fc3647b6fb7dcac77466a4cba50279a6fac4533d7edaf954ec",
    "cache_gemini_api_wayback_20260901185550.html.gz":
        "9a6c64f9d2420679f00ef370e51718b9f94ab6ef999d2df28e6ecb1613ee2b2e",
}
TRECHOS = "trechos_fontes_google.txt"
TRECHOS_SHA = "93d17ebb39c04fdc48cd0e2c9253170f521d7ec81f9ad8507dad884c19eb4b4a"
FONTES_SHA = {
    TRECHOS: TRECHOS_SHA,
    "ptax_bcb_2026-08-24_a_2026-09-04.json":
        "3380284be76de2d0fad914cb69d1854c0bce945c38c219c99ddf062206b1e8ed",
    "ptax_bcb_2026-11-27_a_2026-12-04.json":
        "88909f54ec7c9ddcd411ce155012ae8fbf0edc6040fcfc4b65a1e6ac1b225aad",
}
PAGINA_CACHE = "cache_gemini_api_wayback_20260901185550.html.gz"
FRASE_CACHE = "Implicit caching is enabled by default for all Gemini 2.5 and newer models."
CABECALHO_TRECHOS = """\
# Trechos de texto das páginas de documentação da Gemini API (Google), extraídos por
# calcular_custos.py --gerar-trechos das cópias arquivadas pelo Internet Archive listadas em
# FONTES.md, sem alteração além da extração do texto do HTML. Cada seção começa com "=== " e o
# nome do arquivo integral de origem (não publicado; endereços e SHA-256 em FONTES.md).
# Conteúdo: Google, documentação da Gemini API, licenciado sob Creative Commons Attribution 4.0
# (CC BY 4.0), conforme o rodapé das páginas; https://creativecommons.org/licenses/by/4.0/
"""
PAGINA_PRINCIPAL = "precos_gemini_api_wayback_20260830231358.html"
PAGINAS_CORROBORACAO = ["precos_gemini_api_wayback_20260802003957.html.gz",
                        "precos_gemini_api_wayback_20261102112127.html.gz"]
CAMBIOS = {"20260828": "principal", "20260831": "sensibilidade", "20261203": "sensibilidade"}
CAMBIO_PRINCIPAL = "20260828"
ROTULO_LINHA = {"entrada": "Input price",
                "saida_com_raciocinio": "Output price (including thinking tokens)",
                "cache": "Context caching price"}
NOME_MODELO = {"flash": ("Gemini 2.5 Flash", "gemini-2.5-flash"),
               "pro": ("Gemini 2.5 Pro", "gemini-2.5-pro")}


def sha256(caminho, normalizar_lf=False):
    b = open(caminho, "rb").read()
    if normalizar_lf:
        b = b.replace(b"\r\n", b"\n")
    return hashlib.sha256(b).hexdigest()


def falhar(msg):
    print("FALHA:", msg)
    sys.exit(1)


class _Texto(HTMLParser):
    def __init__(self):
        super().__init__()
        self.partes, self.ignorar = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignorar += 1
        if tag in ("tr", "p", "h1", "h2", "h3", "h4", "li", "div", "br", "td", "th"):
            self.partes.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignorar -= 1

    def handle_data(self, dado):
        if not self.ignorar:
            self.partes.append(dado)


_TRECHOS_LIDOS = {}


def ler_trechos():
    secoes, atual = {}, None
    for linha in open(os.path.join(FONTES, TRECHOS), encoding="utf-8").read().split("\n"):
        if linha.startswith("=== "):
            atual = linha[4:]
            secoes[atual] = []
        elif atual is not None and linha:
            secoes[atual].append(linha)
    return secoes


def linhas_da_pagina(nome):
    if not os.path.exists(os.path.join(FONTES, nome)):
        if not _TRECHOS_LIDOS:
            _TRECHOS_LIDOS.update(ler_trechos())
        return _TRECHOS_LIDOS[nome]
    return linhas_do_html(nome)


def linhas_do_html(nome):
    b = open(os.path.join(FONTES, nome), "rb").read()
    if b[:2] == b"\x1f\x8b":
        b = gzip.decompress(b)
    p = _Texto()
    p.feed(b.decode("utf-8"))
    texto = re.sub(r"[ \t]+", " ", "".join(p.partes))
    return [l.strip() for l in texto.split("\n") if l.strip()]


def bloco_standard(linhas, modelo):
    titulo, ident = NOME_MODELO[modelo]
    for i in range(len(linhas) - 1):
        if linhas[i] == titulo and linhas[i + 1] == ident:
            fim = next(j for j in range(i + 2, len(linhas)) if linhas[j] == "Batch")
            return linhas[i:fim]
    falhar(f"bloco de {titulo} não encontrado")


def conferir_tarifas(tarifas):
    resultado = {}
    for nome in [PAGINA_PRINCIPAL] + PAGINAS_CORROBORACAO:
        linhas = linhas_da_pagina(nome)
        atualizada = next((l for l in linhas if l.startswith("Last updated")), None)
        achados = {}
        for t in tarifas:
            # O valor usado no cálculo tem de ser o número do próprio trecho da fonte.
            numero = re.match(r"\$([0-9]+(?:\.[0-9]+)?)", t["trecho_na_fonte"])
            if numero is None or Decimal(numero.group(1)) != Decimal(t["usd_por_milhao"]):
                falhar(f"tarifas.csv: valor de {t['modelo']}/{t['componente']} difere do trecho")
            bloco = bloco_standard(linhas, t["modelo"])
            if "Standard" not in bloco:
                falhar(f"{nome}: bloco de {t['modelo']} sem modalidade Standard")
            i = next((k for k, l in enumerate(bloco) if l == ROTULO_LINHA[t["componente"]]), None)
            if i is None:
                falhar(f"{nome}: linha '{ROTULO_LINHA[t['componente']]}' ausente ({t['modelo']})")
            # Colunas da linha: nível gratuito, depois nível pago. O trecho de preço tem de estar
            # entre as três linhas seguintes ao rótulo.
            janela = bloco[i + 1:i + 4]
            ok = any(l.startswith(t["trecho_na_fonte"]) for l in janela)
            if not ok:
                falhar(f"{nome}: '{t['trecho_na_fonte']}' não encontrado para "
                       f"{t['modelo']}/{t['componente']}; janela={janela}")
            achados[f"{t['modelo']}/{t['componente']}"] = t["trecho_na_fonte"]
        resultado[nome] = {"last_updated": atualizada, "trechos_encontrados": achados}
    return resultado


def gerar_trechos():
    partes = [CABECALHO_TRECHOS]
    for nome in [PAGINA_PRINCIPAL] + PAGINAS_CORROBORACAO:
        linhas = linhas_do_html(nome)
        partes.append(f"=== {nome}")
        for modelo in ("pro", "flash"):
            partes.extend(bloco_standard(linhas, modelo) + ["Batch"])
        partes.append(next(l for l in linhas if l.startswith("Last updated")))
    linhas = linhas_do_html(PAGINA_CACHE)
    ini = next(i for i, l in enumerate(linhas) if FRASE_CACHE in l) - 1
    fim = linhas.index("Gemini 2.5 Pro") + 1
    if not ini < linhas.index("Gemini 2.5 Flash") < fim:
        falhar("tabela de mínimos do cache fora do trecho previsto")
    partes.append(f"=== {PAGINA_CACHE}")
    partes.extend(linhas[ini:fim + 1])
    partes.append(next(l for l in linhas if l.startswith("Last updated")))
    return "\n".join(partes) + "\n"


def conferir_cache_doc():
    linhas = linhas_da_pagina(PAGINA_CACHE)
    texto = "\n".join(linhas)
    esperado = FRASE_CACHE
    if esperado not in texto:
        falhar("documentação de cache sem a frase sobre cache implícito")
    minimos = {}
    for modelo, (titulo, _) in NOME_MODELO.items():
        i = linhas.index(titulo)
        minimos[modelo] = int(linhas[i + 1].replace(",", ""))
    atualizada = next((l for l in linhas if l.startswith("Last updated")), None)
    return {"frase": esperado, "minimo_tokens_cache_implicito": minimos, "last_updated": atualizada}


def ler_ptax():
    cot = {}
    for nome in ("ptax_bcb_2026-08-24_a_2026-09-04.json", "ptax_bcb_2026-11-27_a_2026-12-04.json"):
        # parse_float=str preserva os dígitos publicados, sem passar por ponto flutuante.
        dados = json.loads(open(os.path.join(FONTES, nome), encoding="utf-8").read(),
                           parse_float=str)
        for v in dados["value"]:
            data = v["dataHoraCotacao"][:10].replace("-", "")
            cot[data] = {"compra": v["cotacaoCompra"], "venda": v["cotacaoVenda"],
                         "dataHoraCotacao": v["dataHoraCotacao"], "arquivo": nome}
    faltando = [d for d in CAMBIOS if d not in cot]
    if faltando:
        falhar(f"cotações ausentes: {faltando}")
    return {d: cot[d] for d in CAMBIOS}


def mediana(valores):
    v = sorted(valores)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def estat(valores):
    return {"n": len(valores), "media": sum(valores) / len(valores), "mediana": mediana(valores),
            "minimo": min(valores), "maximo": max(valores), "soma": sum(valores)}


def texto(obj):
    if isinstance(obj, Decimal):
        if obj == obj.to_integral():
            return format(obj.normalize(), "f")
        # Razões e médias podem ter dízima; grava-se com 20 casas, sem efeito na apresentação.
        if -obj.as_tuple().exponent > 20:
            obj = obj.quantize(Decimal(1).scaleb(-20))
        return format(obj, "f")
    if isinstance(obj, dict):
        return {k: texto(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [texto(v) for v in obj]
    return obj


def main():
    presentes = [n for n in FONTES_INTEGRAIS if os.path.exists(os.path.join(FONTES, n))]
    if presentes and len(presentes) != len(FONTES_INTEGRAIS):
        falhar(f"cópias integrais incompletas em fontes/: {presentes}")
    integral = bool(presentes)
    for nome, esperado in FONTES_INTEGRAIS.items():
        if integral and sha256(os.path.join(FONTES, nome)) != esperado:
            falhar(f"SHA-256 de fontes/{nome} difere do registrado")
    if "--gerar-trechos" in sys.argv:
        if not integral:
            falhar("--gerar-trechos exige as quatro cópias integrais em fontes/")
        with open(os.path.join(FONTES, TRECHOS), "w", encoding="utf-8", newline="\n") as f:
            f.write(gerar_trechos())
        print("gravado fontes/" + TRECHOS, sha256(os.path.join(FONTES, TRECHOS)))
        return 0
    if integral:
        atual = open(os.path.join(FONTES, TRECHOS), encoding="utf-8", newline="").read()
        if atual != gerar_trechos():
            falhar("fontes/trechos_fontes_google.txt difere do gerado pelas cópias integrais")
    print("modo das fontes da Google:", "integral" if integral else "trechos")
    for nome, esperado in ENTRADAS_LF.items():
        if sha256(os.path.join(AVALIACAO, nome), normalizar_lf=True) != esperado:
            falhar(f"SHA-256 de {nome} difere do registrado")
    for nome, esperado in FONTES_SHA.items():
        if sha256(os.path.join(FONTES, nome)) != esperado:
            falhar(f"SHA-256 de fontes/{nome} difere do registrado")

    with open(os.path.join(PASTA, "tarifas.csv"), encoding="utf-8", newline="") as f:
        tarifas = list(csv.DictReader(f, delimiter=";"))
    conferencia_tarifas = conferir_tarifas(tarifas)
    preco = {(t["modelo"], t["componente"]): Decimal(t["usd_por_milhao"]) for t in tarifas}
    cache_doc = conferir_cache_doc()
    ptax = ler_ptax()
    venda = {d: Decimal(c["venda"]) for d, c in ptax.items()}

    linhas = []
    for nome, grupo in (("experimento_flash_pro.csv", "versionada"),
                        ("experimento_flash_pro_descartadas.csv", "descartada")):
        with open(os.path.join(AVALIACAO, nome), encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["finish_reason"] != "STOP":
                    falhar(f"finish_reason inesperado em {r['ticker']}")
                m = r["modelo"]
                e, s, rz = (int(r["tokens_prompt"]), int(r["tokens_saida"]),
                            int(r["tokens_raciocinio"]))
                if e + s + rz != int(r["tokens_total"]):
                    falhar(f"total de tokens não fecha em {r['ticker']}/{m}/{r['execucao']}")
                ue = e * preco[(m, "entrada")] / MILHAO
                us = s * preco[(m, "saida_com_raciocinio")] / MILHAO
                ur = rz * preco[(m, "saida_com_raciocinio")] / MILHAO
                total = ue + us + ur
                reducao = e * (preco[(m, "entrada")] - preco[(m, "cache")]) / MILHAO
                linha = {"grupo": grupo, "ticker": r["ticker"], "modelo": m,
                         "execucao": int(r["execucao"]), "ordem_global": int(r["ordem_global"]),
                         "timestamp": r["timestamp"], "tokens_entrada": e,
                         "tokens_saida_visivel": s, "tokens_raciocinio": rz,
                         "usd_entrada": ue, "usd_saida_visivel": us, "usd_raciocinio": ur,
                         "usd_total": total}
                for d in CAMBIOS:
                    linha[f"brl_total_ptax_{d}"] = total * venda[d]
                linha["usd_reducao_maxima_cache"] = reducao
                linha["usd_total_com_cache_maximo"] = total - reducao
                linha["latencia_s"] = Decimal(r["latencia_s"])
                linha["total_numeros"] = int(r["total_numeros"])
                linha["conferem"] = int(r["conferem"])
                linhas.append(linha)
    if len(linhas) != 28:
        falhar(f"esperadas 28 gerações, lidas {len(linhas)}")

    def sel(grupo=None, modelo=None):
        return [l for l in linhas if (grupo is None or l["grupo"] == grupo)
                and (modelo is None or l["modelo"] == modelo)]

    brl = f"brl_total_ptax_{CAMBIO_PRINCIPAL}"
    versionadas = {}
    for m in ("flash", "pro"):
        g = sel("versionada", m)
        if len(g) != 10:
            falhar(f"esperadas 10 versionadas em {m}")
        soma_total = sum(l["usd_total"] for l in g)
        versionadas[m] = {
            "n": len(g),
            "tokens_entrada": estat([Decimal(l["tokens_entrada"]) for l in g]),
            "tokens_saida_visivel": estat([Decimal(l["tokens_saida_visivel"]) for l in g]),
            "tokens_raciocinio": estat([Decimal(l["tokens_raciocinio"]) for l in g]),
            "usd_total": estat([l["usd_total"] for l in g]),
            "brl_total_ptax_principal": estat([l[brl] for l in g]),
            "participacao_raciocinio_no_custo": sum(l["usd_raciocinio"] for l in g) / soma_total,
            "participacao_saida_visivel_no_custo":
                sum(l["usd_saida_visivel"] for l in g) / soma_total,
            "participacao_entrada_no_custo": sum(l["usd_entrada"] for l in g) / soma_total,
            "latencia_s": estat([l["latencia_s"] for l in g]),
            "conferem": sum(l["conferem"] for l in g),
            "total_numeros": sum(l["total_numeros"] for l in g),
            "mediana_total_numeros": mediana([Decimal(l["total_numeros"]) for l in g]),
        }
    razao = {k: versionadas["pro"]["usd_total"][k] / versionadas["flash"]["usd_total"][k]
             for k in ("media", "mediana")}

    descartadas = {}
    for m in ("flash", "pro"):
        g = sel("descartada", m)
        descartadas[m] = {"n": len(g), "usd_total": estat([l["usd_total"] for l in g]),
                          "brl_total_ptax_principal": estat([l[brl] for l in g])}
    g = sel("descartada")
    descartadas["total"] = {"n": len(g), "usd_soma": sum(l["usd_total"] for l in g),
                            "brl_soma_ptax_principal": sum(l[brl] for l in g)}

    registradas = {}
    for m in ("flash", "pro", None):
        g = sel(None, m)
        registradas[m or "total"] = {"n": len(g), "usd_soma": sum(l["usd_total"] for l in g),
                                     "brl_soma_ptax_principal": sum(l[brl] for l in g)}

    cache = {}
    for m in ("flash", "pro"):
        g = sel("versionada", m)
        cache[m] = {
            "tarifa_cache_usd_por_milhao": preco[(m, "cache")],
            "reducao_maxima_usd": estat([l["usd_reducao_maxima_cache"] for l in g]),
            "custo_com_cache_maximo_usd": estat([l["usd_total_com_cache_maximo"] for l in g]),
            "reducao_maxima_relativa_media":
                sum(l["usd_reducao_maxima_cache"] for l in g) / sum(l["usd_total"] for l in g),
        }
    cache["razao_pro_flash_media_com_cache_maximo"] = (
        cache["pro"]["custo_com_cache_maximo_usd"]["media"]
        / cache["flash"]["custo_com_cache_maximo_usd"]["media"])

    sensibilidade = {}
    for d, papel in CAMBIOS.items():
        sensibilidade[d] = {"papel": papel, "ptax_venda": venda[d]}
        for m in ("flash", "pro"):
            g = sel("versionada", m)
            sensibilidade[d][m] = estat([l[f"brl_total_ptax_{d}"] for l in g])
        sensibilidade[d]["registradas_brl_soma"] = sum(l[f"brl_total_ptax_{d}"] for l in linhas)

    resumo_exp = json.load(open(os.path.join(AVALIACAO, "flash_pro",
                                             "resumo_experimento_flash_pro.json"),
                                encoding="utf-8"))
    fid = resumo_exp["resultado"]["fidelidade"]["agregado"]
    cob = resumo_exp["resultado"]["cobertura"]["mediana_total_numeros"]
    for m in ("flash", "pro"):
        if (versionadas[m]["conferem"] != fid[m]["conferem"]
                or versionadas[m]["total_numeros"] != fid[m]["total_numeros"]
                or float(versionadas[m]["mediana_total_numeros"]) != cob[m]):
            falhar(f"resultados originais não conferem com o CSV em {m}")
    preservados = {"fonte": "flash_pro/resumo_experimento_flash_pro.json (lido, sem alteração)",
                   "fidelidade_agregada": fid, "mediana_total_numeros": cob,
                   "equivalentes_pelo_criterio_pre_registrado": resumo_exp["resultado"]
                   ["equivalentes"],
                   "observacao": "medidas de custo são descritivas e não alteram o veredito"}

    campos = list(linhas[0].keys())
    with open(os.path.join(PASTA, "custos_individuais.csv"), "w", encoding="utf-8",
              newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow(texto(l))

    saida = {
        "descricao": "Custo estimado de redação por narrativa, experimento Flash x Pro (Etapa 5.2, "
                     "A.4). Estimativa pelas tarifas públicas do nível pago, modalidade Standard, "
                     "sem desconto por cache. Não é despesa efetivamente paga.",
        "formulas": {
            "usd_total": "(E * p_entrada + (S + R) * p_saida) / 1.000.000",
            "brl_total": "usd_total * PTAX de venda; arredondamento só na apresentação",
            "reducao_maxima_cache": "E * (p_entrada - p_cache) / 1.000.000",
            "razao_pro_flash": "estatística do Pro / mesma estatística do Flash",
            "participacao_raciocinio": "soma(R * p_saida / 1.000.000) / soma(usd_total), por braço",
        },
        "tarifas_usd_por_milhao": {f"{m}/{c}": v for (m, c), v in preco.items()},
        "conferencia_tarifas_nas_fontes": conferencia_tarifas,
        "documentacao_cache": cache_doc,
        "ptax": ptax,
        "cambio_principal": CAMBIO_PRINCIPAL,
        "versionadas": versionadas,
        "razao_pro_flash_usd": razao,
        "descartadas": descartadas,
        "geracoes_registradas": registradas,
        "cache_reducao_maxima_teorica": cache,
        "sensibilidade_cambial": sensibilidade,
        "resultados_originais_preservados": preservados,
    }
    with open(os.path.join(PASTA, "custos_consolidados.json"), "w", encoding="utf-8",
              newline="\n") as f:
        json.dump(texto(saida), f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("gravados custos_individuais.csv e custos_consolidados.json")
    for m in ("flash", "pro"):
        u = versionadas[m]["usd_total"]
        print(m, "media", round(u["media"], 6), "mediana", round(u["mediana"], 6),
              "min", round(u["minimo"], 6), "max", round(u["maximo"], 6))
    print("razao media", round(razao["media"], 4), "registradas USD",
          round(registradas["total"]["usd_soma"], 6))
    return 0


if __name__ == "__main__":
    sys.exit(main())
