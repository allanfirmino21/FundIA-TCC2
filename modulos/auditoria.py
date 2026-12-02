# modulos/auditoria.py
#
# Melhoria 2 — Auditoria automática de fidelidade numérica
#
# Verifica, após a geração da narrativa, se cada número citado pelo LLM
# existe de fato na fonte: o documento estruturado da CVM ou as métricas
# calculadas deterministicamente (modulos/metricas.py). Produz a métrica
# "taxa de conformidade numérica", complementar ao RAGAS: enquanto o RAGAS
# mede consistência semântica, esta auditoria mede exatidão aritmética.
#
# Cada verificação registra a PROVENIÊNCIA do fato usado na comparação
# (linha do documento CVM com valor bruto, ou métrica calculada), para que
# qualquer pessoa possa conferir a fonte por conta própria — o selo mostra
# o trabalho, não só a conclusão.
#
# Vereditos por número citado:
#   CONFERE        — bate com um fato da fonte, com sinal e direção compatíveis
#   DIVERGENTE     — próximo de um fato mas fora da tolerância, com sinal
#                    trocado, com direção do verbo invertida, ou percentual que
#                    só existe como derivação do documento (provável cálculo
#                    próprio do LLM)
#   NAO_ENCONTRADO — não corresponde a nenhum fato: possível alucinação
#   IGNORADO       — recurso didático ("a cada R$ 100..."), não conta na taxa
#
# Endurecimentos após verificação independente (falsos CONFERE detectados):
#   1. Sinal: "lucrou R$ 1,47 mi" quando o fato é −1,47 não passa mais.
#   2. Tolerância de percentuais: só a base curada (métricas calculadas) dá
#      CONFERE; match apenas com variações deriváveis do documento → DIVERGENTE.
#   3. Direção: o verbo (cresceu/caiu) deve bater com o sinal da variação;
#      "prejuízo aumentou X%" inverte a polaridade.
#   4. Conceito (versão 2.0, só valores monetários): o valor precisa pertencer
#      ao conceito a que o texto o atribui. Validação manual do TCC 2: na
#      ZAMP3, "Resultado Antes do Resultado Financeiro e dos Tributos ... foi
#      de R$ 289,21 milhões" dava CONFERE porque 289,21 existe — como EBITDA.
#      Desligável (verificar_conceito=False) para reproduzir a versão 1.0.
#
# Versão 2.1 (TCC 2, parecer de 30/11/2026, A.1; diagnóstico e adendo em
# redacao_tcc2/relatorios/DIAGNOSTICO_V6_ETAPA3.md). Iteração exploratória
# posterior à avaliação, motivada pelos falsos alarmes da 2.0:
#   A1. "Imposto de Renda e Contribuição Social sobre o Lucro" é um conceito
#       único (o "Lucro" do fim do nome deixa de virar lucro líquido).
#   B1. "positivo"/"positiva" são marcadores de sinal, como "negativo".
#   B2. Variação antes de um valor monetário: o verbo ou substantivo de
#       variação dá o sinal quando o referente é o resultado ("reduziu o
#       resultado em R$ X"); variação sem direção ou de outra conta deixa o
#       sinal neutro. Cada moeda registra a origem do sinal (sinal_origem).
#   C1. Expressões do léxico com parêntese ("Aumento (Redução) de Caixa") não
#       são apagadas com os parênteses explicativos.
#   D.  Rótulo depois do valor pode vir entre crases ou aspas.
#   C2. Rótulo entre parênteses de outro conceito, quando o valor corresponde
#       a só um dos dois rótulos: o valor vai a "verificar".
#   R.  Enumeração com "respectivamente": valor que não corresponde ao rótulo
#       mais próximo, mas a outro rótulo da frase, vai a "verificar".
#   Cada verificação ganha "classe" (conforme, nao_encontrado,
#   sinal_incompativel, valor_divergente, fora_da_base_calculada,
#   direcao_incompativel, verificar, nao_aplicavel), e o resumo, contagens e
#   o selo. Itens a verificar têm veredito DIVERGENTE e não contam como
#   conformes. As versões 1.0 e 2.0 continuam reproduzíveis por
#   auditar_narrativa(..., versao="1.0" | "2.0"), com a formatação monetária
#   anterior à correção A.2 (formatar_moeda_legado).

import re
from typing import Callable, List, Optional

from modulos.metricas import formatar_moeda, formatar_moeda_legado, variacao_pct

# ── Regex de tokens numéricos na narrativa ────────────────────────────────────

# "R$ 1,10 trilhões" | "R$ 1,66 bilhões" | "-R$ 108,86 milhoes" | "R$ 523 mil"
_RE_MOEDA = re.compile(
    r"(-\s*)?R\$\s*([\d.]+(?:,\d+)?)\s*"
    r"(trilh(?:ão|ao|ões|oes)|bilh(?:ão|ao|ões|oes)|milh(?:ão|ao|ões|oes)|mil)\b",
    re.IGNORECASE,
)
# "R$ 15,99" sem unidade (contexto "a cada R$ 100...")
_RE_REAIS = re.compile(r"-?\s*R\$\s*([\d.]+(?:,\d+)?)(?!\s*(?:trilh|bilh|milh|mil))",
                       re.IGNORECASE)
# "8,9%" | "+17,0%" | "-1,3%"
_RE_PCT = re.compile(r"([+\-]?)\s*(\d+(?:,\d+)?)\s*%")
# "2,5 vezes"
_RE_RAZAO = re.compile(r"(\d+(?:,\d+)?)\s*vez(?:es)?\b", re.IGNORECASE)

# Separador nome→valor com \s+ (não \s{2,}): nomes de conta com mais de 55
# caracteres estouram o padding do cvm.py e sobra um único espaço. O âncora
# "(anterior: ...)" no fim da linha evita ambiguidade.
_RE_LINHA_DOC = re.compile(
    r"^(.*?)\s+(-?\d+(?:\.\d+)?)\s+\(anterior:\s*(-?\d+(?:\.\d+)?)\)\s*$"
)


def _num_br(texto: str) -> float:
    """'1.655,24' → 1655.24"""
    return float(texto.replace(".", "").replace(",", "."))


def _fmt_mil(v: float) -> str:
    """1655238.0 → '1.655.238' (para exibir o valor bruto da fonte)."""
    return f"{v:,.0f}".replace(",", ".")


def _moeda_para_mil(valor: float, unidade: str) -> float:
    u = unidade.lower()
    if u.startswith("trilh"):
        return valor * 1_000_000_000
    if u.startswith("bilh"):
        return valor * 1_000_000
    if u.startswith("milh"):
        return valor * 1_000
    return valor  # mil


# ── Sinal e direção reivindicados pelo texto ──────────────────────────────────

_MARCA_NEG = ("prejuízo", "prejuizo", "perda", "perdeu", "negativo", "negativa")
_MARCA_POS = ("lucro", "lucrou", "ganho", "ganhou", "sobraram", "sobrou")

_VERBO_POS = ("cresceu", "crescimento", "subiu", "aumentou", "aumento", "alta",
              "avançou", "avancou", "elevou", "elevação", "elevacao", "elevando")
_VERBO_NEG = ("caiu", "queda", "diminuiu", "diminuição", "diminuicao", "recuou",
              "reduziu", "redução", "reducao", "baixa", "retração", "retracao")

# Substantivos que invertem a polaridade do verbo: "o prejuízo aumentou 150%"
# descreve uma variação NEGATIVA do resultado.
_POLARIDADE_NEG = ("prejuízo", "prejuizo", "perda")


def _mais_proximo_no_trecho(trecho: str, palavras: tuple) -> int:
    """Posição da última ocorrência de qualquer palavra no trecho (-1 se nenhuma)."""
    return max((trecho.rfind(p) for p in palavras), default=-1)


def _sinal_contexto(texto: str, inicio: int, janela: int = 45) -> int:
    """
    Sinal reivindicado pelo texto para um valor monetário: -1, +1 ou 0 (neutro).
    Decide pelo marcador mais próximo antes do valor.
    "variação negativa/positiva" descreve o percentual (auditado à parte),
    não o sinal da moeda — é neutralizado antes da busca por marcadores.
    """
    trecho = texto[max(0, inicio - janela):inicio].lower()
    trecho = re.sub(r"varia[çc][ãa]o\s+(negativ|positiv)\w*", " ", trecho)
    pos_neg = _mais_proximo_no_trecho(trecho, _MARCA_NEG)
    pos_pos = _mais_proximo_no_trecho(trecho, _MARCA_POS)
    if pos_neg < 0 and pos_pos < 0:
        return 0
    return -1 if pos_neg > pos_pos else +1


def _direcao_contexto(texto: str, inicio: int, janela: int = 60) -> int:
    """
    Direção reivindicada pelo verbo antes de um percentual: -1, +1 ou 0.
    "prejuízo"/"perda" na janela invertem a polaridade do verbo.
    """
    trecho = texto[max(0, inicio - janela):inicio].lower()
    pos_neg = _mais_proximo_no_trecho(trecho, _VERBO_NEG)
    pos_pos = _mais_proximo_no_trecho(trecho, _VERBO_POS)
    if pos_neg < 0 and pos_pos < 0:
        return 0
    direcao = -1 if pos_neg > pos_pos else +1
    if _mais_proximo_no_trecho(trecho, _POLARIDADE_NEG) >= 0:
        direcao = -direcao
    return direcao


# ── Sinal na versão 2.1 (B1 e B2) ─────────────────────────────────────────────
#
# B1: "positivo"/"positiva" passam a ser marcadores positivos.
# B2: uma construção de variação imediatamente antes do valor decide o sinal
# antes dos marcadores de nível (lucro, prejuízo...):
#   - verbo transitivo com objeto de resultado ("reduziu o resultado em R$ X",
#     "aumentou o lucro em", "reduziu o prejuízo em", com inversão): sinal do verbo;
#   - verbo intransitivo ("que diminuiu em R$ X") ou substantivo ("queda de
#     R$ X", "um aumento de R$ X"): sinal do verbo se o referente for o
#     resultado (lucro/prejuízo, caixa, "resultado", "subtotal"); se o
#     referente for outra conta (despesas, imposto, receita...), neutro, porque
#     o valor pode ser a variação da conta ou a sua contribuição, de sinais
#     opostos;
#   - "variação (do lucro...) em/de R$ X", sem direção: neutro.
# O sinal neutro aceita fato de qualquer sinal: é perda de verificação,
# registrada em sinal_origem = "neutro_variacao".

_MARCA_POS_21 = _MARCA_POS + ("positivo", "positiva")
_DIRECAO_VERBO = {
    **{v: +1 for v in ("aumentou", "aumentaram", "elevou", "elevaram", "cresceu", "cresceram",
                       "subiu", "subiram", "avançou", "avançaram", "elevou-se")},
    **{v: -1 for v in ("reduziu", "reduziram", "diminuiu", "diminuíram", "caiu", "caíram",
                       "recuou", "recuaram", "reduziu-se", "encolheu")},
}
_DIRECAO_SUBST = {
    **{s: +1 for s in ("aumento", "alta", "crescimento", "elevação", "avanço")},
    **{s: -1 for s in ("queda", "redução", "diminuição", "baixa", "retração", "recuo")},
}
_RE_TRANSITIVO = re.compile(
    r"\b(reduziu|reduziram|diminuiu|diminuíram|aumentou|aumentaram|elevou|elevaram)\s+"
    r"(?:o|a)\s+(resultado|lucro|prejuízo|subtotal)(?:\s+(?:final|líquido|do período))?"
    r"\s+em\s*$")
_RE_INTRANSITIVO = re.compile(
    r"\b(" + "|".join(sorted(_DIRECAO_VERBO, key=len, reverse=True)) + r")\s+(?:em\s+)?$")
_RE_SUBSTANTIVO = re.compile(
    r"\b(" + "|".join(sorted(_DIRECAO_SUBST, key=len, reverse=True)) + r")\s+de\s+$")
_RE_VARIACAO_SEM_DIRECAO = re.compile(r"\bvaria[çc][ãa]o\b[^.;!?]{0,40}?\s(?:em|de)\s+$")
_RE_PREPOSICAO_DEPOIS = re.compile(r"\s*(?:em|no|na|nos|nas|de|do|da|dos|das)\s+[`\"'“”‘’]?")
_RE_PALAVRA_RESULTADO = re.compile(
    r"\b(resultado|subtotal)\b(?!\s+(?:bruto|financeiro|operacional|antes|líquido))")


def _referente_antes(texto: str, ini_frase: int, pos: int) -> Optional[tuple]:
    """(conceito ou palavra, trecho) do último referente antes de pos na mesma frase."""
    trecho = _apagar_parenteses_21(texto[ini_frase:pos], _LEXICO_21)
    itens = [(a, c, trecho[a:b]) for a, b, c in _achar_conceitos_spans(trecho, _LEXICO_21)]
    ocupados = [(a, b) for a, b, _ in _achar_conceitos_spans(trecho, _LEXICO_21)]
    itens += [(m.start(), m.group(1).lower(), m.group(0)) for m in _RE_PALAVRA_RESULTADO.finditer(trecho)
              if not any(a <= m.start() < b for a, b in ocupados)]
    return max(itens)[1:] if itens else None


def _e_resultado(ref: Optional[tuple]) -> Optional[int]:
    """+1 ou -1 (com inversão por prejuízo/perda) se o referente for o resultado; None se não."""
    if ref is None:
        return None
    conceito, trecho = ref
    if conceito in _REFERENTES_RESULTADO or conceito in ("resultado", "subtotal"):
        return -1 if re.search(r"preju|perda", trecho, re.IGNORECASE) else +1
    return None


def _sinal_contexto_21(texto: str, inicio: int, fim: int, janela: int = 45) -> tuple:
    """(sinal, origem) reivindicados para o valor monetário em texto[inicio:fim]."""
    trecho = texto[max(0, inicio - janela):inicio].lower()
    ini_frase = _inicio_da_frase(texto, inicio)
    base = max(0, inicio - janela)

    m = _RE_TRANSITIVO.search(trecho)
    if m:
        direcao = _DIRECAO_VERBO[m.group(1)]
        return (-direcao if m.group(2) == "prejuízo" else direcao), "variacao"

    m = _RE_INTRANSITIVO.search(trecho) or _RE_SUBSTANTIVO.search(trecho)
    if m:
        palavra = m.group(1)
        direcao = _DIRECAO_VERBO.get(palavra) or _DIRECAO_SUBST.get(palavra)
        ref = None
        if palavra in _DIRECAO_SUBST:
            d = _RE_PREPOSICAO_DEPOIS.match(texto, fim)
            if d:
                seguinte = _achar_conceitos_spans(texto[d.end():d.end() + 60], _LEXICO_21)
                palavra_res = _RE_PALAVRA_RESULTADO.match(texto[d.end():d.end() + 60].lower())
                if seguinte and seguinte[0][0] == 0:
                    a, b, c = seguinte[0]
                    ref = (c, texto[d.end() + a:d.end() + b])
                elif palavra_res:
                    ref = (palavra_res.group(1), palavra_res.group(0))
        if ref is None:
            ref = _referente_antes(texto, ini_frase, base + m.start())
        polaridade = _e_resultado(ref)
        if polaridade is None:
            return 0, "neutro_variacao"
        return direcao * polaridade, "variacao"

    trecho_n = re.sub(r"varia[çc][ãa]o\s+(negativ|positiv)\w*", " ", trecho)
    if _RE_VARIACAO_SEM_DIRECAO.search(trecho_n):
        return 0, "neutro_variacao"
    pos_neg = _mais_proximo_no_trecho(trecho_n, _MARCA_NEG)
    pos_pos = _mais_proximo_no_trecho(trecho_n, _MARCA_POS_21)
    if pos_neg < 0 and pos_pos < 0:
        return 0, "nenhum"
    return (-1 if pos_neg > pos_pos else +1), "marcador"


# ── Conceito: léxico fechado ──────────────────────────────────────────────────
#
# O mesmo léxico classifica o que a narrativa diz ("o EBITDA foi de R$ X") e
# os fatos da fonte (nome da conta, campo das métricas). A ORDEM é a
# prioridade e as ocorrências não se sobrepõem: expressões compostas vêm antes
# das genéricas contidas nelas — "Resultado Antes do Resultado Financeiro e dos
# Tributos" é EBIT inteiro, não "resultado financeiro" nem "tributos";
# "dívida líquida com arrendamentos" não é "dívida líquida"; "Caixa Líquido
# Atividades Operacionais" é fluxo de caixa, não "caixa líquido".

AUDITOR_VERSAO = {False: "1.0", True: "2.0"}
AUDITOR_METODOLOGIA = {
    False: "existência do valor na fonte (documento CVM ou métricas calculadas), "
           "com sinal e direção do verbo",
    True:  "existência do valor na fonte, com sinal e direção do verbo; em valores "
           "monetários, também o par conceito + valor: quando o texto atribui o "
           "valor a um conceito do léxico e a fonte tem fatos desse conceito, o "
           "valor precisa corresponder a um deles",
}
VERSAO_ATUAL = "2.1"
AUDITOR_METODOLOGIA_21 = (
    "existência do valor na fonte, com sinal e direção do verbo; em valores "
    "monetários, o par conceito + valor, com o conceito reconhecido por um léxico "
    "fechado; associações conceituais duvidosas (conceito divergente, rótulo entre "
    "parênteses conflitante, enumeração com 'respectivamente') vão a 'verificar' e "
    "não contam como conformes")

_LEXICO_CONCEITOS = [
    ("ebitda", r"\bebitda\b|lucro antes de juros, impostos, depreciação"),
    ("ebit", r"resultado antes do resultado financeiro e dos tributos|resultado operacional"
             r"|lucro operacional|\bebit\b|(?:lucro|resultado) antes de juros e (?:impostos|tributos)"),
    # "prejuízo antes de impostos" (narrativa) e "Prejuízo antes do imposto de
    # renda e contribuição social" (DFC) não são lucro/prejuízo líquido.
    ("resultado_antes_tributos", r"resultado antes dos tributos sobre o lucro"
                                 r"|(?:lucro|prejuízo|resultado)(?: ou prejuízo)?(?: líquido)? antes d[aeo]s? "
                                 r"(?:impostos?|tributos)"),
    ("resultado_bruto", r"resultado bruto|lucro bruto"),
    ("resultado_financeiro", r"resultado financeiro"),
    ("receitas_financeiras", r"receitas? financeiras?"),
    ("despesas_financeiras", r"despesas? financeiras?"),
    ("despesas_receitas_operacionais", r"(?:outras )?despesas(?:/| e )receitas operacionais"
                                       r"|(?:outras )?despesas operacionais|outras receitas operacionais"),
    ("custo_vendas", r"custos? d[oa]s? (?:bens|produtos|serviços|mercadorias)"),
    ("tributos_sobre_lucro", r"imposto de renda|tributos sobre o lucro"),
    ("fluxo_operacional", r"(?:fluxo de caixa|caixa)(?: líquido)?[^.;()]{0,30}?atividades operacionais"
                          r"|geração (?:operacional )?de caixa|caixa gerado (?:n|pel)as operações"),
    ("fluxo_investimento", r"(?:fluxo de caixa|caixa)(?: líquido)?[^.;()]{0,30}?atividades de investimento"
                           r"|atividades de investimento"),
    ("fluxo_financiamento", r"(?:fluxo de caixa|caixa)(?: líquido)?[^.;()]{0,30}?atividades de financiamento"
                            r"|atividades de financiamento"),
    ("variacao_caixa", r"aumento \(redução\) de caixa|variação (?:líquida )?d[eo] caixa"),
    ("divida_liquida_com_arrendamentos",
     r"dívida líquida (?:total )?(?:com|incluindo|considerando)(?: os)? (?:passivos de )?arrendamentos?"),
    ("divida_bruta_com_arrendamentos",
     r"dívida (?:bruta )?(?:total )?(?:com|incluindo|considerando)(?: os)? (?:passivos de )?arrendamentos?"
     r"|dívida bruta total|dívida total"),
    ("divida_liquida", r"dívida líquida|caixa líquido"),
    ("divida_bruta", r"dívida bruta|empréstimos(?: e financiamentos)?"),
    ("arrendamentos", r"arrendamentos?"),
    ("liquidez_total", r"liquidez total"),
    ("aplicacoes_financeiras", r"aplicaç(?:ão|ões) financeiras?"),
    ("caixa", r"caixa e equivalentes(?: de caixa)?|\bcaixa\b"),
    ("patrimonio_liquido", r"patrimônio líquido"),
    ("ativo_total", r"ativo total"),
    ("captacao_mercado_aberto", r"captaç(?:ão|ões) no mercado aberto"),
    ("depositos", r"depósitos"),
    ("receita_diferida", r"receitas? diferidas?|faturamento para entrega futura"),
    ("lucro_por_acao", r"lucro (?:básico |diluído )?por ação"),
    ("receita", r"receitas? (?:de venda|líquida|operacional|total|d[ae] intermediação financeira)"
                r"|\breceitas?\b|faturamento|faturou"),
    ("lucro_liquido", r"lucro(?: ou prejuízo)? líquido|prejuízo líquido|resultado líquido"
                      r"|\bprejuízo\b|\blucro\b|lucrou|atribuído a"),
]
_LEXICO_CONCEITOS = [(c, re.compile(p, re.IGNORECASE)) for c, p in _LEXICO_CONCEITOS]

# Léxico da versão 2.1: só duas entradas mudam (A1 e as variantes de C1).
_SUBSTITUICOES_21 = {
    "tributos_sobre_lucro": r"imposto de renda(?: e contribuição social)?(?: sobre o lucro)?"
                            r"|tributos sobre o lucro",
    "variacao_caixa": r"aumento ?/? ?\((?:redução|diminuição)\) d[eo] caixa"
                      r"|variação (?:líquida )?d[eo] caixa",
}
_LEXICO_21 = [(c, re.compile(_SUBSTITUICOES_21[c], re.IGNORECASE) if c in _SUBSTITUICOES_21 else r)
              for c, r in _LEXICO_CONCEITOS]

# Conceitos de palavra genérica, que não contam como rótulo entre parênteses (C2).
_CONCEITOS_GENERICOS = {"lucro_liquido", "receita", "caixa"}
# Referentes de resultado para a direção da variação (B2).
_REFERENTES_RESULTADO = {"lucro_liquido", "caixa", "variacao_caixa"}

# Campos das métricas calculadas com conceito fixo. Os demais campos com
# valores em R$ (outros_destaques, advertencias) são frases: o conceito de
# cada valor é extraído como o de uma frase da narrativa.
_CONCEITO_POR_BLOCO = {"receita_principal": "receita", "lucro_liquido": "lucro_liquido",
                       "ebitda": "ebitda"}
_CONCEITO_POR_CAMPO = {
    "divida_bruta": "divida_bruta", "divida_bruta_anterior": "divida_bruta",
    "caixa_e_equivalentes": "caixa", "caixa_anterior": "caixa",
    "aplicacoes_financeiras": "aplicacoes_financeiras",
    "liquidez_total": "liquidez_total",
    "divida_liquida": "divida_liquida", "divida_liquida_anterior": "divida_liquida",
    "passivos_arrendamento": "arrendamentos",
    "divida_bruta_com_arrendamentos": "divida_bruta_com_arrendamentos",
    "divida_liquida_com_arrendamentos": "divida_liquida_com_arrendamentos",
    "depositos": "depositos", "depositos_anterior": "depositos",
    "captacao_mercado_aberto": "captacao_mercado_aberto",
}

_RE_FIM_FRASE = re.compile(r"(?<!\d)[.;!?\n](?!\d)")
# Rótulo logo depois do valor: "R$ 13,23 bilhões em liquidez total"
_RE_ROTULO_DEPOIS = re.compile(r"\s*(?:em|de)\s+([^.;!?\n(),]{0,40})")
_RE_PARENTESE = re.compile(r"\([^()]*\)")
_RE_PREFIXO_CODIGO = re.compile(r"^\[\d+(?:\.\d+)*\]\s+")
# D (2.1): o rótulo depois do valor pode abrir com crase ou aspas.
_RE_ROTULO_DEPOIS_21 = re.compile(r"\s*(?:em|de)\s+[`\"'“”‘’]?([^.;!?\n(),]{0,40})")


def _achar_conceitos_spans(texto: str, lexico=None) -> list:
    """[(início, fim, conceito)] em ordem de posição, sem sobreposição; em
    disputa pelo mesmo trecho vence o conceito que vem antes no léxico."""
    ocupados = []
    for conceito, regex in (lexico or _LEXICO_CONCEITOS):
        for m in regex.finditer(texto):
            if any(m.start() < fim and ini < m.end() for ini, fim, _ in ocupados):
                continue
            ocupados.append((m.start(), m.end(), conceito))
    return sorted(ocupados)


def _achar_conceitos(texto: str, lexico=None) -> list:
    """[(posição, conceito)] em ordem de posição, sem sobreposição; em disputa
    pelo mesmo trecho vence o conceito que vem antes no léxico."""
    return [(ini, c) for ini, _, c in _achar_conceitos_spans(texto, lexico)]


def _conceito_do_nome(nome: str, lexico=None) -> Optional[str]:
    """Conceito de um nome de conta ("[3.05] Resultado Antes do...") ou None."""
    achados = _achar_conceitos(_RE_PREFIXO_CODIGO.sub("", nome), lexico)
    return achados[0][1] if achados else None


def _inicio_da_frase(texto: str, inicio: int) -> int:
    return max((m.end() for m in _RE_FIM_FRASE.finditer(texto, 0, inicio)), default=0)


def _apagar_parenteses_21(trecho: str, lexico) -> str:
    """Apaga parênteses fechados (explicações), preservando os que fazem parte
    de uma expressão do léxico ("Aumento (Redução) de Caixa", C1). Depois,
    descarta o que vem antes de um ')' solto (parêntese aberto antes do trecho)."""
    protegidos = [(m.start(), m.end()) for _, rx in lexico if r"\(" in rx.pattern
                  for m in rx.finditer(trecho)]

    def dentro(i, j):
        return any(a <= i and j <= b for a, b in protegidos)

    trecho = _RE_PARENTESE.sub(
        lambda m: m.group(0) if dentro(m.start(), m.end()) else " " * len(m.group(0)), trecho)
    soltos = [i for i, ch in enumerate(trecho) if ch == ")" and not dentro(i, i + 1)]
    return (" " * (soltos[-1] + 1) + trecho[soltos[-1] + 1:]) if soltos else trecho


def _parenteses_fechados(trecho: str, lexico) -> list:
    """Conteúdos dos parênteses fechados do trecho que não fazem parte de uma
    expressão do léxico."""
    protegidos = [(m.start(), m.end()) for _, rx in lexico if r"\(" in rx.pattern
                  for m in rx.finditer(trecho)]
    return [m.group(0)[1:-1] for m in _RE_PARENTESE.finditer(trecho)
            if not any(a <= m.start() and m.end() <= b for a, b in protegidos)]


def _conceito_reivindicado_21(texto: str, inicio: int, fim: int) -> Optional[str]:
    """Versão 2.1 de _conceito_reivindicado: léxico 2.1 (A1, C1), rótulo
    depois do valor entre crases ou aspas (D) e parênteses do léxico
    preservados (C1). O restante é igual ao da 2.0."""
    depois = _RE_ROTULO_DEPOIS_21.match(texto, fim)
    if depois:
        achados = _achar_conceitos(depois.group(1), _LEXICO_21)
        if achados and achados[0][0] <= 12:
            return achados[0][1]
    ini = _inicio_da_frase(texto, inicio)
    abre = texto.rfind("(", ini, inicio)
    if abre > texto.rfind(")", ini, inicio):
        trecho = texto[abre + 1:inicio]
    else:
        trecho = _apagar_parenteses_21(texto[ini:inicio], _LEXICO_21)
    achados = _achar_conceitos(trecho, _LEXICO_21)
    return achados[-1][1] if achados else None


def _conceito_reivindicado(texto: str, inicio: int, fim: int) -> Optional[str]:
    """
    Conceito a que o texto atribui o valor em texto[inicio:fim], ou None.
    1. Rótulo logo depois do valor ("R$ X em liquidez total", "R$ X de receita").
    2. Senão, o rótulo mais próximo antes do valor, na mesma frase. Parênteses
       fechados são explicações e ficam de fora ("O EBIT (lucro antes de...)
       foi de R$ X" é EBIT). Valor dentro de parêntese aberto só considera o
       conteúdo do parêntese ("(ou R$ X se incluirmos os arrendamentos)").
    """
    depois = _RE_ROTULO_DEPOIS.match(texto, fim)
    if depois:
        achados = _achar_conceitos(depois.group(1))
        if achados and achados[0][0] <= 12:
            return achados[0][1]

    ini = max((m.end() for m in _RE_FIM_FRASE.finditer(texto, 0, inicio)), default=0)
    abre = texto.rfind("(", ini, inicio)
    if abre > texto.rfind(")", ini, inicio):
        trecho = texto[abre + 1:inicio]
    else:
        trecho = _RE_PARENTESE.sub(lambda m: " " * len(m.group(0)), texto[ini:inicio])
        trecho = trecho[trecho.rfind(")") + 1:]   # parêntese aberto antes da frase
    achados = _achar_conceitos(trecho)
    return achados[-1][1] if achados else None


# ── Base de fatos: (valor com sinal, origem legível) ──────────────────────────

def _fatos_do_documento(secoes_doc: List) -> tuple:
    """
    Valores (em R$ mil) e variações % deriváveis de cada linha do documento,
    cada um acompanhado da origem: nome da conta e valor bruto, para que o
    leitor possa localizar a linha no documento da CVM.
    Retorna (moedas, pcts) como listas de (valor, origem).
    """
    moedas, pcts = _fatos_do_documento_com_conceito(secoes_doc)
    return [(v, o) for v, o, _ in moedas], pcts


def _fatos_do_documento_com_conceito(secoes_doc: List, lexico=None) -> tuple:
    """Como _fatos_do_documento, com moedas (valor, origem, conceito): o
    conceito vem do nome da conta."""
    moedas, pcts = [], []
    for s in secoes_doc:
        for linha in s.conteudo.split("\n"):
            m = _RE_LINHA_DOC.match(linha.strip())
            if not m:
                continue
            nome = m.group(1).strip()
            conceito = _conceito_do_nome(nome, lexico)
            atual, anterior = float(m.group(2)), float(m.group(3))
            if atual != 0:
                moedas.append((atual, f'documento CVM: "{nome}" = {_fmt_mil(atual)} (R$ mil)',
                               conceito))
            if anterior != 0:
                moedas.append((anterior,
                               f'documento CVM: "{nome}" (anterior) = {_fmt_mil(anterior)} (R$ mil)',
                               conceito))
            var = variacao_pct(atual, anterior)
            if var is not None:
                pcts.append((round(var, 1),
                             f'variação derivável de "{nome}" ({var:+.1f}%)'.replace(".", ",")))
    return moedas, pcts


def _fatos_dos_dados(dados: dict) -> tuple:
    """
    Valores presentes nas métricas calculadas (strings formatadas), com a
    origem apontando o campo do JSON de métricas de onde vieram.
    Retorna (moedas, pcts, razoes, reais) como listas de (valor, origem).
    """
    moedas, pcts, razoes, reais = _fatos_dos_dados_com_conceito(dados)
    return [(v, o) for v, o, _ in moedas], pcts, razoes, reais


def _fatos_dos_dados_com_conceito(dados: dict, v21: bool = False) -> tuple:
    """Como _fatos_dos_dados, com moedas (valor, origem, conceito). O conceito
    vem do campo (receita_principal, endividamento.divida_bruta...), do nome da
    conta nos itens de demonstracoes_resumidas ou, nos campos em texto livre
    (outros_destaques, advertencias), do rótulo junto ao valor."""
    moedas, pcts, razoes, reais = [], [], [], []

    def _varrer(obj, caminho, conceito=None):
        if isinstance(obj, str):
            origem = f"métrica calculada: {caminho}" if caminho else "métrica calculada"
            for m in _RE_MOEDA.finditer(obj):
                v = _moeda_para_mil(_num_br(m.group(2)), m.group(3))
                c = conceito or (_conceito_reivindicado_21 if v21 else _conceito_reivindicado)(
                    obj, m.start(), m.end())
                moedas.append((-v if m.group(1) else v, origem, c))
            sem_moeda = _RE_MOEDA.sub(" ", obj)
            for m in _RE_REAIS.finditer(sem_moeda):
                reais.append((_num_br(m.group(1)), origem))
            for m in _RE_PCT.finditer(obj):
                v = _num_br(m.group(2))
                pcts.append((-v if m.group(1) == "-" else v, origem))
            for m in _RE_RAZAO.finditer(obj):
                razoes.append((_num_br(m.group(1)), origem))
        elif isinstance(obj, list):
            for x in obj:
                _varrer(x, caminho, conceito)
        elif isinstance(obj, dict):
            if isinstance(obj.get("conta"), str):
                conceito = _conceito_do_nome(obj["conta"], _LEXICO_21 if v21 else None)
            for k, x in obj.items():
                c = (_CONCEITO_POR_BLOCO.get(k) if not caminho else None) \
                    or _CONCEITO_POR_CAMPO.get(k) or conceito
                _varrer(x, f"{caminho}.{k}" if caminho else k, c)

    _varrer(dados, "")
    return moedas, pcts, razoes, reais


# ── Comparação com tolerância, sinal e direção ────────────────────────────────

def _compativel(sinal_reivindicado: int, fato: float) -> bool:
    if sinal_reivindicado == 0:
        return True
    return fato >= 0 if sinal_reivindicado > 0 else fato < 0


def _match_moeda(valor_mil: float, sinal: int, fatos: list) -> tuple:
    """
    Compara magnitude (tolerância relativa/arredondamento canônico) exigindo
    sinal compatível para CONFERE.
    Retorna (veredito, motivo, fato_valor, origem).
    """
    veredito, motivo, fato = _match_moeda_fato(valor_mil, sinal, fatos)
    return veredito, motivo, (fato[0] if fato else None), (fato[1] if fato else None)


def _match_moeda_fato(valor_mil: float, sinal: int, fatos: list,
                      fmt: Callable = formatar_moeda_legado) -> tuple:
    """Como _match_moeda, devolvendo a tupla inteira do fato escolhido
    ((valor, origem) ou (valor, origem, conceito)). fmt é a forma canônica
    usada na comparação por arredondamento (a legada reproduz 1.0 e 2.0).
    Retorna (veredito, motivo, fato)."""
    def _bate(v, f, rel):
        return rel <= 0.005 or fmt(abs(v)) == fmt(abs(f))

    melhor = melhor_ok = None            # tupla do fato
    rel_melhor = rel_ok = float("inf")
    for fato in fatos:
        f = fato[0]
        rel = abs(abs(valor_mil) - abs(f)) / max(abs(f), 1.0)
        if rel < rel_melhor:
            melhor, rel_melhor = fato, rel
        if _compativel(sinal, f) and rel < rel_ok:
            melhor_ok, rel_ok = fato, rel

    if melhor_ok is not None and _bate(valor_mil, melhor_ok[0], rel_ok):
        return "CONFERE", None, melhor_ok
    if melhor is not None and _bate(valor_mil, melhor[0], rel_melhor):
        return "DIVERGENTE", "sinal incompatível com o fato", melhor
    if melhor is not None and rel_melhor <= 0.02:
        return "DIVERGENTE", "valor próximo, provável arredondamento incorreto", melhor
    return "NAO_ENCONTRADO", None, melhor


def _match_pct(valor: float, direcao: int, fatos_dados: list, fatos_doc: list) -> tuple:
    """
    Percentuais: só a base curada (métricas calculadas) dá CONFERE, e a direção
    do verbo precisa ser compatível com o sinal do fato.
    Retorna (veredito, motivo, fato_valor, origem).
    """
    def _melhor_abs(fatos):
        melhor, menor = None, float("inf")
        for f, origem in fatos:
            d = abs(valor - abs(f))
            if d < menor:
                melhor, menor = (f, origem), d
        return melhor, menor

    # 1. Base curada (métricas calculadas)
    candidatos = [(f, o) for f, o in fatos_dados if abs(valor - abs(f)) <= 0.06]
    if candidatos:
        compativeis = [(f, o) for f, o in candidatos if _compativel(direcao, f)]
        if compativeis:
            f, o = compativeis[0]
            return "CONFERE", None, f, o
        f, o = candidatos[0]
        return "DIVERGENTE", "direção do verbo incompatível com o sinal da variação", f, o

    # 2. Só bate com variação derivável do documento
    fato_doc, dif_doc = _melhor_abs(fatos_doc)
    if fato_doc is not None and dif_doc <= 0.06:
        return ("DIVERGENTE",
                "não consta nas métricas calculadas; coincide apenas com variação "
                "derivável do documento", fato_doc[0], fato_doc[1])

    # 3. Próximo de algo, mas errado
    fato_dd, dif_dd = _melhor_abs(fatos_dados)
    if fato_dd is not None and (fato_doc is None or dif_dd <= dif_doc):
        fato_prox, dif_prox = fato_dd, dif_dd
    else:
        fato_prox, dif_prox = fato_doc, dif_doc
    if fato_prox is not None and dif_prox <= 0.55:
        return "DIVERGENTE", "valor próximo, provável arredondamento incorreto", fato_prox[0], fato_prox[1]
    return "NAO_ENCONTRADO", None, (fato_prox[0] if fato_prox else None), (fato_prox[1] if fato_prox else None)


def _conferir_conceito(texto, m, valor_mil, sinal, veredito, motivo, fato, fatos) -> tuple:
    """
    Par conceito + valor de uma moeda. Só pode rebaixar um CONFERE: quando o
    texto atribui o valor a um conceito que tem fatos na fonte e nenhum deles
    corresponde, o valor pertence a outra coisa → DIVERGENTE. Conceito não
    identificado (ou sem fato na fonte) mantém o veredito da versão 1.0.
    Retorna (veredito, motivo, fato, campos extras da verificação).
    """
    reivindicado = _conceito_reivindicado(texto, m.start(), m.end())
    do_conceito = [f for f in fatos if f[2] == reivindicado] if reivindicado else []
    if reivindicado is None:
        situacao = "conceito_nao_identificado"
    elif not do_conceito:
        situacao = "conceito_sem_fato_na_fonte"
    else:
        situacao = "verificado"
        v_c, _, fato_c = _match_moeda_fato(valor_mil, sinal, do_conceito)
        if v_c == "CONFERE":
            veredito, motivo, fato = v_c, None, fato_c
        elif veredito == "CONFERE":
            veredito = "DIVERGENTE"
            motivo = (f'o texto atribui o valor a "{reivindicado}", mas ele corresponde a '
                      f'"{fato[2] or "fato sem conceito identificado"}" ({fato[1]}); '
                      f'o fato mais próximo de "{reivindicado}" é '
                      f'{formatar_moeda_legado(fato_c[0])} ({fato_c[1]})')
    extra = {"conceito_reivindicado": reivindicado,
             "conceito_do_fato": fato[2] if fato is not None else None,
             "verificacao_conceitual": situacao}
    return veredito, motivo, fato, extra


# C2: um parêntese conta como rótulo alternativo só quando começa pelo nome de
# um conceito específico ("(EBITDA aproximado, ...)", "(liquidez total)").
# Glosas definicionais ("(receitas financeiras ... menos despesas
# financeiras)", "(dívida bruta menos o dinheiro disponível)") e explicações
# que não começam por um conceito não contam.
_RE_GLOSA_FORMULA = re.compile(r"\b(?:menos|mais)\b|[+−]|\s-\s", re.IGNORECASE)


def _conceitos_entre_parenteses(texto: str, inicio: int, ini_seg: int) -> list:
    """Rótulos alternativos (C2) entre parênteses fechados de ini_seg até o valor."""
    achados = []
    for conteudo in _parenteses_fechados(texto[ini_seg:inicio], _LEXICO_21):
        if _RE_GLOSA_FORMULA.search(conteudo):
            continue
        limpo = conteudo.lstrip(" `\"'“”‘’")
        conceitos = _achar_conceitos(limpo, _LEXICO_21)
        if not conceitos or conceitos[0][0] > 0:
            continue
        c = conceitos[0][1]
        if c not in _CONCEITOS_GENERICOS and c not in achados:
            achados.append(c)
    return achados


_RE_ENTRE_VALORES = re.compile(r"\s*(?:,\s*(?:e\s+)?|e\s+)$")
_RE_RESPECTIVAMENTE = re.compile(r"\s*,?\s*respectivamente\b", re.IGNORECASE)


def _enumeracao_ambigua(texto, m, ini_frase, reivindicado, valor_mil, sinal, fatos, fmt):
    """R: o valor faz parte de uma enumeração "R$ X e R$ Y, respectivamente";
    devolve o outro rótulo listado antes do grupo ao qual o valor corresponde
    (ou None). Os rótulos são procurados entre o valor anterior ao grupo e o
    primeiro valor do grupo, na mesma frase."""
    moedas = list(_RE_MOEDA.finditer(texto))
    i = next((k for k, x in enumerate(moedas) if x.start() == m.start()), None)
    if i is None:
        return None
    a = b = i
    while a > 0 and _RE_ENTRE_VALORES.fullmatch(texto[moedas[a - 1].end():moedas[a].start()]):
        a -= 1
    while b + 1 < len(moedas) and _RE_ENTRE_VALORES.fullmatch(
            texto[moedas[b].end():moedas[b + 1].start()]):
        b += 1
    if a == b or not _RE_RESPECTIVAMENTE.match(texto, moedas[b].end()):
        return None
    ini = max(ini_frase, moedas[a - 1].end() if a > 0 else 0)
    trecho = _apagar_parenteses_21(texto[ini:moedas[a].start()], _LEXICO_21)
    for _, c in reversed(_achar_conceitos(trecho, _LEXICO_21)):
        if c == reivindicado:
            continue
        do_c = [f for f in fatos if f[2] == c]
        if do_c and _match_moeda_fato(valor_mil, sinal, do_c, fmt)[0] == "CONFERE":
            return c
    return None


def _conferir_conceito_21(texto, m, valor_mil, sinal, veredito, motivo, fato, fatos, fmt,
                          ini_seg) -> tuple:
    """
    Versão 2.1 do par conceito + valor. Como na 2.0, só atua sobre um valor
    cuja existência, magnitude e sinal conferem (CONFERE); divergências
    objetivas ficam como estão. Acrescenta a classe "verificar" (via
    alerta_conceitual) para: conceito divergente; enumeração com
    "respectivamente" (R); rótulo entre parênteses de outro conceito quando o
    valor corresponde a só um dos dois rótulos (C2).
    Retorna (veredito, motivo, fato, campos extras da verificação).
    """
    reivindicado = _conceito_reivindicado_21(texto, m.start(), m.end())
    do_conceito = [f for f in fatos if f[2] == reivindicado] if reivindicado else []
    alerta = None
    if reivindicado is None:
        situacao = "conceito_nao_identificado"
    elif not do_conceito:
        situacao = "conceito_sem_fato_na_fonte"
    else:
        situacao = "verificado"
        v_c, _, fato_c = _match_moeda_fato(valor_mil, sinal, do_conceito, fmt)
        if v_c == "CONFERE":
            veredito, motivo, fato = v_c, None, fato_c
        elif veredito == "CONFERE":
            veredito = "DIVERGENTE"
            outro = _enumeracao_ambigua(texto, m, _inicio_da_frase(texto, m.start()),
                                        reivindicado, valor_mil, sinal, fatos, fmt)
            if outro:
                alerta = "enumeracao"
                motivo = (f'enumeração com "respectivamente": o rótulo mais próximo é '
                          f'"{reivindicado}", mas o valor corresponde a "{outro}", outro rótulo da '
                          f'frase ({fato[1]}); a associação entre rótulos e valores não foi '
                          f'verificada e precisa de leitura humana')
            else:
                alerta = "conceito_divergente"
                motivo = (f'o texto atribui o valor a "{reivindicado}", mas ele corresponde a '
                          f'"{fato[2] or "fato sem conceito identificado"}" ({fato[1]}); '
                          f'o fato mais próximo de "{reivindicado}" é '
                          f'{fmt(fato_c[0])} ({fato_c[1]})')
    if reivindicado and (veredito == "CONFERE" or alerta == "conceito_divergente"):
        for c in _conceitos_entre_parenteses(texto, m.start(), ini_seg):
            if c == reivindicado:
                continue
            do_c = [f for f in fatos if f[2] == c]
            if not do_c:
                continue
            ok_par = _match_moeda_fato(valor_mil, sinal, do_c, fmt)[0] == "CONFERE"
            ok_rei = veredito == "CONFERE"
            if ok_par == ok_rei:
                continue
            if ok_rei:
                veredito = "DIVERGENTE"
                motivo = (f'rótulos conflitantes: o valor corresponde a "{reivindicado}" '
                          f'({fato[1]}), mas o texto também o chama, entre parênteses, de '
                          f'"{c}", a que ele não corresponde; precisa de leitura humana')
            else:
                motivo += (f'; o rótulo entre parênteses ("{c}") corresponde ao valor, e a '
                           f'associação precisa de leitura humana')
            alerta = "rotulo_entre_parenteses"
            break
    extra = {"conceito_reivindicado": reivindicado,
             "conceito_do_fato": fato[2] if fato is not None else None,
             "verificacao_conceitual": situacao,
             "alerta_conceitual": alerta}
    return veredito, motivo, fato, extra


_CLASSES_OBJETIVAS = ("nao_encontrado", "sinal_incompativel", "valor_divergente",
                      "fora_da_base_calculada", "direcao_incompativel")


def _classe(v: dict) -> str:
    """Classe da verificação na versão 2.1 (severidade para o selo)."""
    veredito, motivo = v["veredito"], v.get("motivo") or ""
    if veredito == "IGNORADO":
        return "nao_aplicavel"
    if veredito == "CONFERE":
        return "conforme"
    if veredito == "NAO_ENCONTRADO":
        return "nao_encontrado"
    if v.get("alerta_conceitual"):
        return "verificar"
    if motivo.startswith("sinal incompatível"):
        return "sinal_incompativel"
    if motivo.startswith("direção do verbo"):
        return "direcao_incompativel"
    if motivo.startswith("não consta nas métricas"):
        return "fora_da_base_calculada"
    return "valor_divergente"


def _selo(total: int, conferem: int, objetivas: int, verificar: int, nao_encontrados: int) -> dict:
    """Nível e textos do selo da 2.1: a cor é a da pior classe presente."""
    if total == 0:
        return {"nivel": "neutro", "titulo": "Nenhum valor auditável no texto",
                "detalhe": "a narrativa não cita valores que o auditor reconheça"}
    titulo = f"{conferem} de {total} valores conferem com a fonte"
    if objetivas == 0 and verificar == 0:
        return {"nivel": "verde",
                "titulo": (f"Todos os {total} valores verificados conferem com a fonte"
                           if total > 1 else "O valor verificado confere com a fonte"),
                "detalhe": "sem divergências nem itens a verificar"}
    pend = f"{verificar} a verificar por um leitor"
    if objetivas == 0:
        return {"nivel": "amarelo", "titulo": titulo, "detalhe": pend}
    nivel = "vermelho" if nao_encontrados > 0 or objetivas / total > 0.10 else "laranja"
    detalhe = f"{objetivas} " + ("divergência objetiva" if objetivas == 1 else "divergências objetivas")
    if verificar:
        detalhe += " · " + pend
    return {"nivel": nivel, "titulo": titulo, "detalhe": detalhe}


# ── Auditoria principal ───────────────────────────────────────────────────────

def auditar_narrativa(secoes_narrativa: dict, secoes_doc: List, dados: dict,
                      verificar_conceito: bool = True, versao: Optional[str] = None) -> dict:
    """
    Confere cada número citado nas seções da narrativa contra a base de fatos.
    Retorna {"verificacoes": [...], "resumo": {...}}. Cada verificação carrega
    a origem do fato usado (linha do documento CVM ou métrica calculada).

    versao: "1.0", "2.0" ou "2.1". Sem versao, verificar_conceito=True usa a
    versão atual (2.1) e verificar_conceito=False reproduz a 1.0 (só
    existência do valor), usada nos experimentos anteriores à validação
    manual do TCC 2. As versões 1.0 e 2.0 reproduzem as trilhas gravadas,
    inclusive a formatação monetária anterior à correção A.2.
    """
    if versao is None:
        versao = VERSAO_ATUAL if verificar_conceito else "1.0"
    if versao not in ("1.0", "2.0", "2.1"):
        raise ValueError(f"versão do auditor desconhecida: {versao!r}")
    verificar_conceito = versao != "1.0"
    v21 = versao == "2.1"
    fmt = formatar_moeda if v21 else formatar_moeda_legado
    doc_moedas, doc_pcts = _fatos_do_documento_com_conceito(secoes_doc, _LEXICO_21 if v21 else None)
    dd_moedas, dd_pcts, dd_razoes, dd_reais = _fatos_dos_dados_com_conceito(dados, v21)
    fatos_conceito = doc_moedas + dd_moedas
    fatos_moedas = [(v, o) for v, o, _ in fatos_conceito]

    verificacoes = []

    def _registrar(secao, trecho, tipo, veredito, motivo, fato_fmt, origem, extra=None):
        v = {
            "secao":   secao,
            "trecho":  trecho,
            "tipo":    tipo,
            "veredito": veredito,
            "fato_mais_proximo": fato_fmt,
            "origem_fato": origem,
        }
        if motivo:
            v["motivo"] = motivo
        if extra:
            v.update(extra)
        verificacoes.append(v)

    for nome_secao, texto in (secoes_narrativa or {}).items():
        if not texto:
            continue

        # 1. Moedas com unidade — magnitude + sinal reivindicado (+ conceito)
        fim_anterior = 0
        for m in _RE_MOEDA.finditer(texto):
            valor_mil = _moeda_para_mil(_num_br(m.group(2)), m.group(3))
            if v21:
                sinal, origem_sinal = ((-1, "explicito") if m.group(1)
                                       else _sinal_contexto_21(texto, m.start(), m.end()))
            else:
                sinal = -1 if m.group(1) else _sinal_contexto(texto, m.start())
            veredito, motivo, fato = _match_moeda_fato(valor_mil, sinal, fatos_conceito, fmt)
            extra = None
            if v21:
                ini_seg = max(_inicio_da_frase(texto, m.start()), fim_anterior)
                veredito, motivo, fato, extra = _conferir_conceito_21(
                    texto, m, valor_mil, sinal, veredito, motivo, fato, fatos_conceito, fmt,
                    ini_seg)
                extra = {"sinal_origem": origem_sinal, **extra}
            elif verificar_conceito:
                veredito, motivo, fato, extra = _conferir_conceito(
                    texto, m, valor_mil, sinal, veredito, motivo, fato, fatos_conceito)
            fim_anterior = m.end()
            _registrar(nome_secao, m.group(0).strip(), "moeda", veredito, motivo,
                       fmt(fato[0]) if fato is not None else None,
                       fato[1] if fato is not None else None, extra)

        # 2. Valores "R$ X" sem unidade — contexto didático por R$ 100
        sem_moeda = _RE_MOEDA.sub(" ", texto)
        for m in _RE_REAIS.finditer(sem_moeda):
            valor = _num_br(m.group(1))
            if valor == 100:               # "a cada R$ 100..." — recurso didático
                _registrar(nome_secao, m.group(0).strip(), "reais", "IGNORADO", None,
                           None, "recurso didático (não conta na taxa)")
                continue
            fato, origem, dif = None, None, float("inf")
            for f, o in dd_reais:
                d = abs(valor - f)
                if d < dif:
                    fato, origem, dif = f, o, d
            if fato is not None and dif <= 0.011:
                _registrar(nome_secao, m.group(0).strip(), "reais", "CONFERE", None,
                           f"R$ {fato}".replace(".", ","), origem)
                continue
            # Fallback: o LLM pode ter copiado um valor bruto do documento (que
            # está em R$ mil) sem converter a escala — ex.: "R$ 113.787" quando
            # a linha da CVM diz 113787 (= R$ 113,79 milhões).
            fato_mil, origem_mil, rel_mil = None, None, float("inf")
            for f, o in fatos_moedas:
                rel = abs(valor - abs(f)) / max(abs(f), 1.0)
                if rel < rel_mil:
                    fato_mil, origem_mil, rel_mil = f, o, rel
            if fato_mil is not None and rel_mil <= 0.005:
                _registrar(nome_secao, m.group(0).strip(), "reais", "DIVERGENTE",
                           "valor em R$ mil citado sem conversão de escala",
                           fmt(fato_mil), origem_mil)
            else:
                _registrar(nome_secao, m.group(0).strip(), "reais", "NAO_ENCONTRADO", None,
                           f"R$ {fato}".replace(".", ",") if fato is not None else None, origem)

        # 3. Percentuais — base curada + direção do verbo
        for m in _RE_PCT.finditer(texto):
            valor = _num_br(m.group(2))
            if m.group(1):                          # sinal explícito no texto
                direcao = -1 if m.group(1) == "-" else +1
            else:
                direcao = _direcao_contexto(texto, m.start())
            veredito, motivo, fato, origem = _match_pct(valor, direcao, dd_pcts, doc_pcts)
            _registrar(nome_secao, m.group(0).strip(), "percentual", veredito, motivo,
                       f"{fato}%".replace(".", ",") if fato is not None else None, origem)

        # 4. Razões ("2,5 vezes")
        for m in _RE_RAZAO.finditer(texto):
            valor = _num_br(m.group(1))
            fato, origem, dif = None, None, float("inf")
            for f, o in dd_razoes:
                d = abs(valor - f)
                if d < dif:
                    fato, origem, dif = f, o, d
            veredito = "CONFERE" if fato is not None and dif <= 0.06 else "NAO_ENCONTRADO"
            _registrar(nome_secao, m.group(0).strip(), "razao", veredito, None,
                       f"{fato} vezes".replace(".", ",") if fato is not None else None, origem)

    # ── Resumo ──
    if v21:
        for v in verificacoes:
            v["classe"] = _classe(v)
    contadas = [v for v in verificacoes if v["veredito"] != "IGNORADO"]
    conferem = sum(1 for v in contadas if v["veredito"] == "CONFERE")
    resumo = {
        "total_numeros":     len(contadas),
        "conferem":          conferem,
        "divergentes":       sum(1 for v in contadas if v["veredito"] == "DIVERGENTE"),
        "nao_encontrados":   sum(1 for v in contadas if v["veredito"] == "NAO_ENCONTRADO"),
        "taxa_conformidade": round(conferem / len(contadas) * 100, 1) if contadas else None,
        "escopo": "Verifica valores monetários, percentuais e razões citados no texto, "
                  "com sinal e direção. Não verifica afirmações qualitativas nem números "
                  "por extenso.",
        "auditor": {"versao": versao,
                    "verificar_conceito": verificar_conceito,
                    "metodologia": (AUDITOR_METODOLOGIA_21 if v21
                                    else AUDITOR_METODOLOGIA[verificar_conceito])},
    }
    if verificar_conceito:
        moedas = [v for v in contadas if v["tipo"] == "moeda"]
        situacoes = [v["verificacao_conceitual"] for v in moedas]
        verificadas = situacoes.count("verificado")
        resumo["verificacao_conceitual"] = {
            "moedas":                     len(moedas),
            "verificadas":                verificadas,
            "conceito_nao_identificado":  situacoes.count("conceito_nao_identificado"),
            "conceito_sem_fato_na_fonte": situacoes.count("conceito_sem_fato_na_fonte"),
            "divergencias_de_conceito":   sum(1 for v in moedas if v["veredito"] == "DIVERGENTE"
                                              and v.get("motivo", "").startswith("o texto atribui")),
            "cobertura_pct":              round(verificadas / len(moedas) * 100, 1) if moedas else None,
            "nao_verifica": "período (valor anterior citado como atual) e base contábil "
                            "(valor individual citado como consolidado); percentuais e "
                            "razões seguem só a verificação de existência",
        }
    if v21:
        por_classe = {}
        for v in verificacoes:
            por_classe[v["classe"]] = por_classe.get(v["classe"], 0) + 1
        objetivas = sum(por_classe.get(c, 0) for c in _CLASSES_OBJETIVAS)
        verificar = por_classe.get("verificar", 0)
        vc = resumo["verificacao_conceitual"]
        moedas = [v for v in contadas if v["tipo"] == "moeda"]
        alertas = [v.get("alerta_conceitual") for v in moedas]
        vc["divergencias_de_conceito"] = verificar
        vc["alertas_conceituais"] = {a: alertas.count(a) for a in
                                     ("conceito_divergente", "rotulo_entre_parenteses", "enumeracao")}
        vc["sinal_origem"] = {o: sum(1 for v in moedas if v["sinal_origem"] == o) for o in
                              ("explicito", "variacao", "neutro_variacao", "marcador", "nenhum")}
        resumo.update({
            "divergencias_objetivas": objetivas,
            "para_verificar":         verificar,
            "nao_aplicaveis":         por_classe.get("nao_aplicavel", 0),
            "por_classe":             por_classe,
            "selo": _selo(len(contadas), conferem, objetivas, verificar,
                          por_classe.get("nao_encontrado", 0)),
        })
        resumo["escopo"] = ("Verifica valores monetários, percentuais e razões citados no texto, "
                            "com sinal e direção; em valores monetários, também o conceito, quando "
                            "reconhecido pelo léxico. Itens a verificar não contam como conformes. "
                            "Não verifica período, base contábil, correção das métricas calculadas, "
                            "interpretação causal, afirmações qualitativas nem números por extenso.")
    return {"verificacoes": verificacoes, "resumo": resumo}
