# Etapa 5.1 (C.1.1), Fase 5: gera a planilha completa a partir da planilha congelada das Fases
# 0 a 2 (que não é alterada), acrescentando as abas da Fase 3 e da Fase 4. As colunas de
# conferência com P, A1 e A2 são fórmulas sobre a aba Recalculo; a classe operacional vem de
# comparacao.csv. Uso: python -I construir_planilha_completa.py
import csv
import json
import os
import sys

from openpyxl import load_workbook
from openpyxl.styles import Font

PASTA = os.path.dirname(os.path.abspath(__file__))
ORIGEM = os.path.join(PASTA, "recalculo_independente_c11.xlsx")
DESTINO = os.path.join(PASTA, "recalculo_independente_c11_completa_formulas.xlsx")


def ler(nome):
    with open(os.path.join(PASTA, nome), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def cabecalho(ws, nomes):
    ws.append(nomes)
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.freeze_panes = "B2"


def main() -> int:
    wb = load_workbook(ORIGEM)
    afirm = ler("afirmacoes.csv")
    comp = {r["id"]: r for r in ler("comparacao.csv")}
    linha_rec = {a["id"]: i for i, a in enumerate(afirm, start=2)}
    causas = {r["id"]: r for r in ler("causas_fase4.csv")}
    ws = wb["LEIAME"]
    for t in ("", "Abas acrescentadas na Fase 5 (planilha completa; a planilha das Fases 0 a 2 está congelada à parte):",
              "Comparacao: cada afirmação citada x P, A1 e A2 da aba Recalculo (fórmulas de conferência) e classe",
              "operacional da Fase 3 (comparacao.csv). Modo S: com sinal; modo M: módulo, sinal pelo atributo.",
              "Ocorrencias: as 153 ocorrências numéricas das narrativas (150 mapeadas, 3 recursos didáticos).",
              "Divergencias: afirmações não classificadas como CONFERE, com a causa investigada na Fase 4.",
              "Quadro_resumo: contagens por empresa (fórmulas sobre Comparacao) e indicadores."):
        ws.append([t])

    wc = wb.create_sheet("Comparacao")
    cabecalho(wc, ["ID", "TICKER", "INDICADOR", "BLOCO", "LITERAL_CITADO", "VALOR_CITADO", "UNIDADE", "CASAS",
                   "MODO", "P", "A1", "A2", "CONFERE_P", "CONFERE_A1", "CONFERE_A2", "ATRIBUTOS",
                   "ATRIBUTOS_DETALHE", "ATRIBUTOS_OK", "CLASSE_OPERACIONAL", "PROCEDIMENTO_ARREDONDAMENTO",
                   "COINCIDENCIAS", "OCORRENCIAS", "CONFERE_ESTRITO", "CONFERE_COM_ARREDONDAMENTO"])
    for n, a in enumerate(afirm, start=2):
        c, r = comp[a["id"]], linha_rec[a["id"]]

        def teste(col):
            return (f'=IF(ISNUMBER({col}{n}),IF(I{n}="M",ABS(ABS(F{n})-ABS({col}{n}))<0.0000001,'
                    f'ABS(F{n}-{col}{n})<0.0000001),FALSE())')
        wc.append([a["id"], a["empresa"], a["indicador"], a["bloco"], a["literal_citado"], float(c["valor_citado"]),
                   a["unidade"], int(a["casas"]), a["modo"], f"=Recalculo!L{r}", f"=Recalculo!M{r}",
                   f"=Recalculo!P{r}", teste("J"), teste("K"), teste("L"), a["atributos"], c["atributos_detalhe"],
                   c["atributos_ok"] == "True", c["classe_operacional"], c["procedimento_arredondamento"],
                   c["coincidencias"], int(c["ocorrencias"]), f'=S{n}="CONFERE"',
                   f'=OR(S{n}="CONFERE",S{n}="DIV_ARREDONDAMENTO")'])
    ult = len(afirm) + 1

    wo = wb.create_sheet("Ocorrencias")
    cabecalho(wo, ["TICKER", "OCORRENCIA", "SECAO", "LITERAL", "ID_AFIRMACAO", "SITUACAO", "CLASSE_OPERACIONAL",
                   "CONTEXTO"])
    for o in ler("ocorrencias.csv"):
        cl = comp[o["id_afirmacao"]]["classe_operacional"] if o["id_afirmacao"] else ""
        wo.append([o["empresa"], o["ocorrencia"], o["secao"], o["literal"], o["id_afirmacao"], o["situacao"], cl,
                   o["contexto"]])

    wd = wb.create_sheet("Divergencias")
    cabecalho(wd, ["ID", "TICKER", "INDICADOR", "DESCRICAO", "LITERAL_CITADO", "VALOR_INTEGRAL", "P", "A1", "A2",
                   "CLASSE_OPERACIONAL", "PROCEDIMENTO", "COINCIDENCIAS", "OCORRENCIAS", "CAUSA_INVESTIGADA_FASE4",
                   "EVIDENCIA_FASE4", "CLASSE_MANTIDA"])
    for d in ler("divergencias.csv"):
        k = causas.get(d["id"], {})
        wd.append([d["id"], d["empresa"], d["indicador"], d["descricao"], d["literal_citado"], d["valor_integral"],
                   d["P"], d["A1"], d["A2"], d["classe_operacional"], d["procedimento_arredondamento"],
                   d["coincidencias"], int(d["ocorrencias"]), k.get("causa_investigada", ""), k.get("evidencia", ""),
                   k.get("classe_mantida", "")])
    wd.append([])
    wd.append(["Registro informativo da Fase 4 (sem divergência): empates exatos na precisão exibida"])
    for k in causas.values():
        if k["classe_operacional"] == "CONFERE":
            wd.append([k["id"], k["empresa"], "", "", k["literal_citado"], "", "", "", "", k["classe_operacional"], "",
                       "", "", k["causa_investigada"], k["evidencia"], k["classe_mantida"]])

    wq = wb.create_sheet("Quadro_resumo")
    cabecalho(wq, ["TICKER", "AFIRMACOES_PREVISTAS", "VERIFICAVEIS", "NAO_VERIFICAVEIS", "NAO_APLICAVEIS",
                   "CONFORMES_ESTRITO", "CONFORMES_COM_ARREDONDAMENTO", "DIV_ARREDONDAMENTO", "DIV_NUMERICA",
                   "DIV_CONCEITUAL", "DIV_PERIODO", "DIV_BASE", "DIV_SINAL_DIRECAO", "OCORRENCIAS_COBERTAS",
                   "OCORRENCIAS_CONFORMES_ESTRITO", "INDICADORES", "INDICADORES_CONFORMES_ESTRITO",
                   "INDICADORES_CONFORMES_COM_ARREDONDAMENTO"])
    res = json.load(open(os.path.join(PASTA, "resumo_fase3.json"), encoding="utf-8"))["empresas"]
    for i, emp in enumerate(("WEGE3", "BBAS3", "ZAMP3"), start=2):
        crit = f'Comparacao!$B$2:$B${ult},"{emp}"'

        def cont(classe):
            return f'=COUNTIFS({crit},Comparacao!$S$2:$S${ult},"{classe}")'
        wq.append([emp, f"=COUNTIF(Comparacao!$B$2:$B${ult},\"{emp}\")", f"=B{i}-D{i}", 0, 0, cont("CONFERE"),
                   f"=F{i}+H{i}", cont("DIV_ARREDONDAMENTO"), cont("DIV_NUMERICA"), cont("DIV_CONCEITUAL"),
                   cont("DIV_PERIODO"), cont("DIV_BASE"), cont("DIV_SINAL_DIRECAO"),
                   f"=SUMIF(Comparacao!$B$2:$B${ult},\"{emp}\",Comparacao!$V$2:$V${ult})",
                   f'=SUMIFS(Comparacao!$V$2:$V${ult},{crit},Comparacao!$S$2:$S${ult},"CONFERE")',
                   res[emp]["indicadores_previstos"], res[emp]["indicadores_integralmente_conformes_estrito"],
                   res[emp]["indicadores_integralmente_conformes_com_arredondamento"]])
    wq.append(["TOTAL"] + [f"=SUM({chr(66 + j)}2:{chr(66 + j)}4)" for j in range(17)])
    wq.append([])
    wq.append(["Indicadores: contagem de comparar_narrativas.py (um indicador é integralmente conforme só se todas "
               "as suas afirmações conformam). Identidades de fechamento ficam na aba Fechamentos, fora destes "
               "denominadores."])
    for w in (wc, wo, wd, wq):
        for col in w.columns:
            w.column_dimensions[col[0].column_letter].width = 16
    wb.save(DESTINO)
    print("gravado", os.path.basename(DESTINO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
