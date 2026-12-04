# Etapa 5.1 (C.1.1), Fase 2: gera a planilha de recálculo com fórmulas explícitas a partir de
# fonte_extraida.csv, afirmacoes.csv e fechamentos.csv. As fórmulas de célula são traduzidas do
# texto pré-registrado; os valores são calculados depois pelo LibreOffice. Não importa código do
# FundIA e não lê nenhuma saída do sistema. A planilha não contém os valores citados.
# Uso: python -I construir_planilha.py  (grava recalculo_independente_c11_formulas.xlsx)
import csv
import os
import re
import sys
from decimal import Decimal

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQ_TIPO = {"DRE": "DRE_con", "DFC": "DFC_MI_con", "BPA": "BPA_con", "BPP": "BPP_con"}
PERIODOS = {"S26": ("ÚLTIMO", "2026-01-01", "2026-06-30"), "S25": ("PENÚLTIMO", "2025-01-01", "2025-06-30"),
            "J26": ("ÚLTIMO", "", "2026-06-30"), "D25": ("PENÚLTIMO", "", "2025-12-31")}
DIVISOR = {"bi": "1000000000", "mi": "1000000", "%": "1", "R$": "1", "x": "1"}
REF = re.compile(r"(DRE|DFC|BPA|BPP)\(([\d.]+),(S26|S25|J26|D25)\)")
FUNCS = {"PCT": "(100*(({a})-({b}))/ABS({b}))", "PCTM": "(100*(ABS({a})-ABS({b}))/ABS({b}))",
         "VEZES": "(ABS({a})/ABS({b}))"}


def ler(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def traduzir_funcoes(expr: str) -> str:
    """PCT(a,b), PCTM(a,b), VEZES(a,b) -> expressão de planilha (argumentos sem vírgula interna)."""
    m = re.search(r"\b(PCTM|PCT|VEZES)\(", expr)
    if not m:
        return expr
    i, nivel, partes, ini = m.end(), 1, [], m.end()
    while nivel:
        c = expr[i]
        if c == "(":
            nivel += 1
        elif c == ")":
            nivel -= 1
        elif c == "," and nivel == 1:
            partes.append(expr[ini:i])
            ini = i + 1
        i += 1
    partes.append(expr[ini:i - 1])
    if len(partes) != 2:
        raise ValueError(f"{m.group(1)} com {len(partes)} argumentos em {expr}")
    a, b = (traduzir_funcoes(p) for p in partes)
    return traduzir_funcoes(expr[:m.start()] + FUNCS[m.group(1)].format(a=a, b=b) + expr[i:])


def main() -> int:
    fonte = ler("fonte_extraida.csv")
    afirm = ler("afirmacoes.csv")
    fech = ler("fechamentos.csv")
    wb = Workbook()
    neg = Font(bold=True)

    # LEIAME
    ws = wb.active
    ws.title = "LEIAME"
    for linha in (
        "Recálculo independente das métricas citadas nas narrativas da terceira rodada (C.1.1, Etapa 5.1)",
        "Fonte: ZIP de dados abertos do ITR 2026 da CVM, baixado em 18/10/2026 (SHA-256 em integridade_fonte.json);",
        "linhas das três empresas extraídas sem operação aritmética para a aba Fonte (fonte_extraida.csv).",
        "Valores da CVM em R$ mil (ESCALA_MOEDA = MIL), multiplicados por 1.000 na aba Contas.",
        "Contas: cada referência é localizada pela chave ARQUIVO|CD_CVM|ORDEM_EXERC|DT_INI|DT_FIM|CD_CONTA,",
        "com contagem exata (SUMPRODUCT): 0 linhas = AUSENTE, 1 = OK (zero permitido), >1 = DUPLICADA.",
        "Recalculo: fórmulas de afirmacoes.csv traduzidas para fórmulas de célula. P = arredondamento meio para",
        "cima na precisão exibida; A1 = truncamento; A2 = parcelas arredondadas (só com 2 ou mais contas).",
        "Proteção de ponto flutuante: valor na unidade arredondado a 9 casas antes de P, A1 e A2.",
        "Períodos: S26 = 01/01 a 30/06/2026; S25 = 01/01 a 30/06/2025; J26 = 30/06/2026; D25 = 31/12/2025.",
        "Fechamentos: identidades contábeis e conferências de qualidade dos dados, fora dos denominadores.",
        "Esta planilha não contém os valores citados nas narrativas; a comparação é a Fase 3.",
        "Não usa código, métricas ou resultados do FundIA."):
        ws.append([linha])
    ws.column_dimensions["A"].width = 120

    # Fonte
    wf = wb.create_sheet("Fonte")
    cab = ["ARQUIVO", "TICKER", "CD_CVM", "VERSAO", "ORDEM_EXERC", "DT_INI_EXERC", "DT_FIM_EXERC", "CD_CONTA",
           "DS_CONTA", "VL_CONTA_TEXTO", "VL_CONTA_MIL", "ESCALA_MOEDA", "MOEDA", "ST_CONTA_FIXA", "LINHA_ORIGEM",
           "CHAVE"]
    wf.append(cab)
    for c in wf[1]:
        c.font = neg
    for n, r in enumerate(fonte, start=2):
        v = Decimal(r["VL_CONTA"])
        num = int(v) if v == v.to_integral_value() else float(v)
        wf.append([r["ARQUIVO"], r["TICKER"], r["CD_CVM"], r["VERSAO"], r["ORDEM_EXERC"], r["DT_INI_EXERC"],
                   r["DT_FIM_EXERC"], r["CD_CONTA"], r["DS_CONTA"], r["VL_CONTA"], num, r["ESCALA_MOEDA"],
                   r["MOEDA"], r["ST_CONTA_FIXA"], int(r["LINHA_ORIGEM"]),
                   f'=A{n}&"|"&C{n}&"|"&E{n}&"|"&F{n}&"|"&G{n}&"|"&H{n}'])
        for col in ("C", "D", "H", "J"):
            wf[f"{col}{n}"].number_format = "@"
    ult = len(fonte) + 1
    faixa = f"Fonte!$P$2:$P${ult}"

    # Contas: referências únicas usadas por afirmações e fechamentos
    refs = []
    for linha in afirm + fech:
        cd = linha["cd_cvm"]
        exprs = [linha["formula"]] if "formula" in linha else [linha["expr_esquerda"], linha["expr_direita"]]
        for e in exprs:
            for t, cod, p in REF.findall(e):
                k = (linha["empresa"], cd, t, cod, p)
                if k not in refs:
                    refs.append(k)
    wc = wb.create_sheet("Contas")
    wc.append(["ID_REF", "TICKER", "ARQUIVO", "CD_CVM", "ORDEM_EXERC", "DT_INI_EXERC", "DT_FIM_EXERC", "CD_CONTA",
               "CHAVE", "N_LINHAS", "STATUS", "LINHA_FONTE", "DS_CONTA", "VALOR_MIL", "VALOR_REAIS"])
    for c in wc[1]:
        c.font = neg
    celula = {}
    for n, (emp, cd, t, cod, p) in enumerate(refs, start=2):
        ordem, ini, fim = PERIODOS[p]
        wc.append([f"{emp}|{t}|{cod}|{p}", emp, ARQ_TIPO[t], cd, ordem, ini, fim, cod,
                   f'=C{n}&"|"&D{n}&"|"&E{n}&"|"&F{n}&"|"&G{n}&"|"&H{n}',
                   f"=SUMPRODUCT(--({faixa}=I{n}))",
                   f'=IF(J{n}=0,"AUSENTE",IF(J{n}>1,"DUPLICADA","OK"))',
                   f"=IF(J{n}=1,SUMPRODUCT(({faixa}=I{n})*ROW({faixa})),NA())",
                   f'=IF(J{n}=1,INDEX(Fonte!$I:$I,L{n}),"")',
                   f"=IF(J{n}=1,INDEX(Fonte!$K:$K,L{n}),NA())",
                   f"=N{n}*1000"])
        for col in ("D", "H"):
            wc[f"{col}{n}"].number_format = "@"
        wc[f"O{n}"].number_format = "#,##0"
        celula[(emp, t, cod, p)] = (f"Contas!$O${n}", f"Contas!$K${n}")

    def montar(expr, emp, a2_unid=None):
        """Troca referências por células (ou por parcelas arredondadas, em A2) e traduz funções."""
        usados = []

        def sub(m):
            ref, st = celula[(emp, m.group(1), m.group(2), m.group(3))]
            usados.append(st)
            if a2_unid is None:
                return ref
            if a2_unid in ("bi", "mi"):
                u = DIVISOR[a2_unid]
                return f"(ROUND({ref}/{u},2)*{u})"
            return f"IF(ABS({ref})>=1E9,ROUND({ref}/1E9,2)*1E9,ROUND({ref}/1E6,2)*1E6)"
        corpo = REF.sub(sub, expr)
        return "=" + traduzir_funcoes(corpo), usados

    # Recalculo
    wr = wb.create_sheet("Recalculo")
    wr.append(["ID", "TICKER", "INDICADOR", "BLOCO", "DESCRICAO", "FORMULA_TEXTO", "VALOR_INTEGRAL", "UNIDADE",
               "DIVISOR", "CASAS", "VALOR_NA_UNIDADE", "P_MEIO_PARA_CIMA", "A1_TRUNCAMENTO", "A2_APLICAVEL",
               "A2_VALOR_INTEGRAL", "A2_PARCELAS_ARREDONDADAS", "MODO", "ATRIBUTOS", "STATUS_CONTAS"])
    for c in wr[1]:
        c.font = neg
    for n, a in enumerate(afirm, start=2):
        f_int, usados = montar(a["formula"], a["empresa"])
        n_refs = len(REF.findall(a["formula"]))
        a2 = "SIM" if n_refs >= 2 else "NAO"
        f_a2 = montar(a["formula"], a["empresa"], a2_unid=a["unidade"])[0] if a2 == "SIM" else ""
        status = "=IF(AND(" + ",".join(f'{s}="OK"' for s in usados) + '),"OK","VERIFICAR")'
        wr.append([a["id"], a["empresa"], a["indicador"], a["bloco"], a["descricao"], a["formula"], f_int,
                   a["unidade"], int(DIVISOR[a["unidade"]]), int(a["casas"]), f"=G{n}/I{n}",
                   f"=ROUND(ROUND(K{n},9),J{n})", f"=TRUNC(ROUND(K{n},9),J{n})", a2, f_a2,
                   f'=IF(N{n}="SIM",ROUND(ROUND(O{n}/I{n},9),J{n}),"n/a")', a["modo"], a["atributos"], status])
        wr[f"G{n}"].number_format = "#,##0.00########"
        wr[f"K{n}"].number_format = "0.000000########"
        for col in ("L", "M", "P"):
            wr[f"{col}{n}"].number_format = "0.00"

    # Fechamentos
    wfe = wb.create_sheet("Fechamentos")
    wfe.append(["ID", "TICKER", "DESCRICAO", "EXPR_ESQUERDA", "EXPR_DIREITA", "ESQUERDA_REAIS", "DIREITA_REAIS",
                "DIFERENCA", "SITUACAO", "STATUS_CONTAS"])
    for c in wfe[1]:
        c.font = neg
    for n, fe in enumerate(fech, start=2):
        fe_e, u1 = montar(fe["expr_esquerda"], fe["empresa"])
        fe_d, u2 = montar(fe["expr_direita"], fe["empresa"])
        status = "=IF(AND(" + ",".join(f'{s}="OK"' for s in u1 + u2) + '),"OK","VERIFICAR")'
        wfe.append([fe["id"], fe["empresa"], fe["descricao"], fe["expr_esquerda"], fe["expr_direita"], fe_e, fe_d,
                    f"=F{n}-G{n}", f'=IF(H{n}=0,"FECHA","NAO_FECHA")', status])
        for col in ("F", "G", "H"):
            wfe[f"{col}{n}"].number_format = "#,##0"
    for w in (wr, wfe, wc):
        w.freeze_panes = "B2"
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = 18
    wr.column_dimensions["E"].width = 55
    wr.column_dimensions["F"].width = 60
    wfe.column_dimensions["C"].width = 70
    for w in (wr, wfe):
        for row in w.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(vertical="top")
    destino = os.path.join(PASTA, "recalculo_independente_c11_formulas.xlsx")
    wb.save(destino)
    print(f"Fonte: {len(fonte)} linhas | Contas: {len(refs)} referências | Recalculo: {len(afirm)} | "
          f"Fechamentos: {len(fech)} -> {os.path.basename(destino)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
