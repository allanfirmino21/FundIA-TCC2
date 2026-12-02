# tests/test_auditoria_21.py
#
# Auditor 2.1 (TCC 2, parecer de 30/11/2026, A.1). Frases fixadas antes da
# implementação no adendo de 02/12/2026 de
# redacao_tcc2/relatorios/DIAGNOSTICO_V6_ETAPA3.md (Seção A.4), sobre os
# artefatos congelados da validação manual como base de fatos; reprodução das
# versões 1.0 e 2.0; e a lista de verificações não conformes da 2.1 nas 19
# narrativas congeladas, gravada depois da leitura de cada mudança
# (avaliacao/reauditoria_auditor_21_2026-12-02/).
#
# Execução (na raiz do projeto):
#   python -m unittest tests.test_auditoria_21 -v

import glob
import json
import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from modulos.auditoria import auditar_narrativa  # noqa: E402
from modulos.extracao import extrair_documento  # noqa: E402

VM = os.path.join(RAIZ, "avaliacao", "validacao_manual")
EX = os.path.join(RAIZ, "avaliacao", "execucao_exploratoria_2026-10-18")
R3 = "_ITR_2026-06-30_v1_pos_decomposicao_v2"

_cache = {}


def _base(pasta):
    if pasta not in _cache:
        d = os.path.join(VM, pasta)
        with open(os.path.join(d, "resultado_analisar.json"), encoding="utf-8") as f:
            analise = json.load(f)["analise"]
        secoes = extrair_documento(glob.glob(os.path.join(d, "*_ITR_*.txt"))[0])
        _cache[pasta] = (analise, secoes)
    return _cache[pasta]


def _moeda(pasta, frase, versao="2.1", trecho=None):
    analise, secoes = _base(pasta)
    res = auditar_narrativa({"T": frase}, secoes, analise["dados_extraidos"], versao=versao)
    moedas = [v for v in res["verificacoes"] if v["tipo"] == "moeda"]
    if trecho is not None:
        moedas = [v for v in moedas if v["trecho"] == trecho]
    assert len(moedas) == 1, (frase, moedas)
    return moedas[0]


WEGE3, BBAS3, ZAMP3 = "WEGE3" + R3, "BBAS3" + R3, "ZAMP3" + R3
ZAMP3_P2 = "ZAMP3_ITR_2026-06-30_v1_pos_prompt2"
WEGE3_P2 = "WEGE3_ITR_2026-06-30_v1_pos_prompt2"
IR = "Imposto de Renda e Contribuição Social sobre o Lucro"


class TestPositivos(unittest.TestCase):
    """Valores corretos que a 2.0 acusava e a 2.1 deve aceitar."""

    def confere(self, pasta, frase, conceito=None, sinal_origem=None):
        v = _moeda(pasta, frase)
        self.assertEqual(v["veredito"], "CONFERE", v)
        self.assertEqual(v["classe"], "conforme", v)
        if conceito:
            self.assertEqual(v["conceito_reivindicado"], conceito, v)
        if sinal_origem:
            self.assertEqual(v["sinal_origem"], sinal_origem, v)
        return v

    def test_nome_da_conta_de_ir_cs(self):
        for nome in (IR, f"`{IR}`", f'"{IR}"', IR + " Corrente"):
            with self.subTest(nome=nome):
                self.confere(WEGE3, f"O {nome} aumentou o resultado em R$ 38,11 milhões.",
                             "tributos_sobre_lucro")

    def test_reduziu_o_resultado_em(self):
        self.confere(BBAS3, f"O {IR} reduziu o resultado em R$ 2,48 bilhões.",
                     "tributos_sobre_lucro", "variacao")

    def test_variacao_sem_direcao_fica_neutra(self):
        self.confere(WEGE3, "A variação do lucro em R$ 103,60 milhões pode ser explicada assim.",
                     sinal_origem="neutro_variacao")

    def test_verbo_com_sujeito_lucro(self):
        self.confere(BBAS3, "A variação do lucro líquido, que diminuiu em R$ 1,40 bilhão, pode ser "
                            "explicada assim.", sinal_origem="variacao")

    def test_positivo_e_marcador(self):
        self.confere(WEGE3, "Já o Caixa Líquido Atividades de Financiamento passou de negativo para "
                            "positivo, atingindo R$ 627,84 milhões.", "fluxo_financiamento", "marcador")

    def test_aumento_reducao_de_caixa(self):
        self.confere(WEGE3, "No geral, o `Aumento (Redução) de Caixa e Equivalentes` passou de negativo "
                            "para positivo, totalizando um aumento de R$ 1,45 bilhões no período.",
                     "variacao_caixa")

    def test_rotulo_posterior_entre_crases_ou_aspas(self):
        for rotulo in ("`passivos de arrendamento`", '"passivos de arrendamento"'):
            with self.subTest(rotulo=rotulo):
                self.confere(WEGE3, f"Além disso, a empresa tem R$ 768,39 milhões em {rotulo}.",
                             "arrendamentos")


class TestNegativos(unittest.TestCase):
    """Erros construídos que a 2.1 não pode aceitar."""

    def nao_conforme(self, pasta, frase, classe=None, trecho=None, versao="2.1"):
        v = _moeda(pasta, frase, versao, trecho)
        self.assertNotEqual(v["veredito"], "CONFERE", v)
        if versao == "2.1":
            self.assertNotIn(v["classe"], ("conforme", "nao_aplicavel"), v)
            if classe:
                self.assertEqual(v["classe"], classe, v)
        return v

    def test_ir_com_valor_de_outra_conta(self):
        self.nao_conforme(WEGE3, f"O {IR} aumentou o resultado em R$ 18,22 milhões.", "verificar")

    def test_verbo_de_alta_com_variacao_negativa(self):
        self.nao_conforme(WEGE3, "A variação do lucro líquido, que aumentou em R$ 103,60 milhões, pode "
                                 "ser explicada assim.", "sinal_incompativel")

    def test_aumentou_o_resultado_com_contribuicao_negativa(self):
        self.nao_conforme(BBAS3, f"O {IR} aumentou o resultado em R$ 2,48 bilhões.",
                          "sinal_incompativel")

    def test_aumento_reducao_de_caixa_com_valor_do_caixa(self):
        self.nao_conforme(WEGE3, "No geral, o `Aumento (Redução) de Caixa e Equivalentes` totalizou "
                                 "R$ 7,75 bilhões.", "verificar")

    def test_rotulo_entre_crases_com_valor_da_divida(self):
        self.nao_conforme(WEGE3, "Além disso, a empresa tem R$ 5,07 bilhões em "
                                 "`passivos de arrendamento`.", "verificar")

    def test_rotulo_entre_parenteses_conflitante(self):
        v = self.nao_conforme(WEGE3, "A dívida bruta (dívida total com arrendamentos) foi de "
                                     "R$ 5,07 bilhões.", "verificar")
        self.assertEqual(v["alerta_conceitual"], "rotulo_entre_parenteses")

    def test_ebitda_aproximado_da_zamp3_exploratoria(self):
        # Mesmo documento e mesmas métricas da execução exploratória (MANIFESTO
        # da pasta execucao_exploratoria_2026-10-18): base da 3ª rodada.
        frase = ("O Resultado Antes do Resultado Financeiro e dos Tributos (EBITDA aproximado, ou "
                 "lucro antes de descontar juros, impostos e depreciação) aumentou 18,8%, para "
                 "R$ 26,76 milhões.")
        v = self.nao_conforme(ZAMP3, frase, "verificar")
        self.assertEqual(v["alerta_conceitual"], "rotulo_entre_parenteses")
        # na 2.0, aceitação indevida
        self.assertEqual(_moeda(ZAMP3, frase, "2.0")["veredito"], "CONFERE")

    def test_erro_real_de_289_21_continua_nao_conforme(self):
        frase = ("O Resultado Antes do Resultado Financeiro e dos Tributos (EBITDA aproximado, "
                 "que é o lucro antes de descontar juros, impostos e depreciação e amortização) "
                 "foi de R$ 289,21 milhões, com uma margem de 10,65% sobre a receita.")
        v = self.nao_conforme(ZAMP3_P2, frase, "verificar")
        self.assertEqual(v["veredito"], "DIVERGENTE")
        self.assertIn('atribui o valor a "ebit"', v["motivo"])
        self.assertIn('corresponde a "ebitda"', v["motivo"])

    def test_sinal_de_nivel(self):
        self.nao_conforme(WEGE3, "O prejuízo foi de R$ 3,23 bilhões.", "sinal_incompativel")

    @unittest.expectedFailure
    def test_sinal_de_nivel_lucro_com_prejuizo_zamp3(self):
        # Pré-registrado no adendo (A.4) como não conforme. Falha nas versões
        # 2.0 e 2.1: as métricas congeladas da ZAMP3 têm, em "advertencias", a
        # frase "A empresa registrou prejuízo de R$ 154,68 milhões no período",
        # com o valor absoluto, e esse fato positivo confere com "lucro". Limitação
        # anterior à 2.1, fora do escopo aprovado; ver EXECUCAO_V6_ETAPA3_2.md.
        self.nao_conforme(ZAMP3, "O lucro foi de R$ 154,68 milhões.", "sinal_incompativel")

    def test_sinal_de_nivel_lucro_com_prejuizo_zamp3_igual_na_2_0(self):
        frase = "O lucro foi de R$ 154,68 milhões."
        self.assertEqual(_moeda(ZAMP3, frase, "2.0")["veredito"], _moeda(ZAMP3, frase)["veredito"])

    def test_trocas_construidas_da_versao_2_0(self):
        trocas = [
            (ZAMP3_P2, "O Resultado Antes do Resultado Financeiro e dos Tributos foi de R$ 289,21 milhões."),
            (ZAMP3_P2, "O EBITDA foi de R$ 26,76 milhões."),
            (WEGE3_P2, "A dívida bruta é de R$ 5,83 bilhões."),
            (WEGE3_P2, "A dívida bruta com arrendamentos é de R$ 5,07 bilhões."),
            (WEGE3_P2, "O caixa e equivalentes somava R$ 8,80 bilhões."),
            (WEGE3_P2, "A liquidez total somava R$ 7,75 bilhões."),
            (WEGE3_P2, "A dívida líquida é negativa em R$ 2,97 bilhões."),
            (WEGE3_P2, "A dívida líquida com arrendamentos é negativa em R$ 3,73 bilhões."),
        ]
        for pasta, frase in trocas:
            with self.subTest(frase=frase):
                self.nao_conforme(pasta, frase, "verificar")


class TestFronteira(unittest.TestCase):

    FRASE_DESPESAS = ("O lucro caiu, pressionado por um aumento de R$ 24,68 milhões nas despesas "
                      "financeiras.")

    def test_aumento_nas_despesas_nao_cria_alarme_de_sinal(self):
        v = _moeda(ZAMP3, self.FRASE_DESPESAS)
        self.assertEqual(v["sinal_origem"], "neutro_variacao", v)
        self.assertNotEqual(v["classe"], "sinal_incompativel", v)
        self.assertNotIn(v["classe"], ("nao_encontrado", "valor_divergente"), v)
        # na 2.0, o "lucro" antes do valor dava sinal positivo e alarme de sinal
        self.assertEqual(_moeda(ZAMP3, self.FRASE_DESPESAS, "2.0")["motivo"],
                         "sinal incompatível com o fato")

    @unittest.expectedFailure
    def test_aumento_nas_despesas_conforme(self):
        # Pré-registrado no adendo (A.4) como conforme. Na 2.1 o sinal fica
        # neutro, como previsto, mas o conceito reivindicado é "lucro" (rótulo
        # mais próximo antes do valor), porque o rótulo depois do valor vem com
        # preposição contraída ("nas despesas"), não reconhecida: é a correção
        # E, não aprovada. O valor vai a "verificar".
        self.assertEqual(_moeda(ZAMP3, self.FRASE_DESPESAS)["classe"], "conforme")

    def test_data_depois_do_valor_nao_cria_conceito(self):
        v = _moeda(WEGE3, "O lucro foi de R$ 3,23 bilhões em 30/06/2026.")
        self.assertEqual(v["classe"], "conforme", v)
        self.assertEqual(v["conceito_reivindicado"], "lucro_liquido")

    def test_enumeracao_so_o_valor_ambiguo_vai_a_verificar(self):
        analise, _ = _base(WEGE3)
        texto = analise["secoes"]["RESUMO"]
        frase = texto[texto.index("Essa redução no lucro"):texto.index("respectivamente.") + 16]
        v18 = _moeda(WEGE3, frase, trecho="R$ 18,22 milhões")
        v38 = _moeda(WEGE3, frase, trecho="R$ 38,11 milhões")
        self.assertEqual((v18["classe"], v18["alerta_conceitual"]), ("verificar", "enumeracao"))
        self.assertEqual(v38["classe"], "conforme")


def _corpus():
    itens = []
    for pasta in sorted(os.listdir(VM)):
        d = os.path.join(VM, pasta)
        if os.path.isdir(d):
            analise, secoes = _base(pasta)
            with open(os.path.join(d, "auditoria.json"), encoding="utf-8") as f:
                gravada = json.load(f)
            itens.append((pasta, analise["secoes"], secoes, analise["dados_extraidos"], gravada))
    for t in ("WEGE3", "BBAS3", "ZAMP3"):
        with open(os.path.join(EX, t, "resultado.json"), encoding="utf-8") as f:
            a = json.load(f)["analise"]
        _, secoes = _base(t + R3)
        itens.append((f"exploratoria/{t}", a["secoes"], secoes, a["dados_extraidos"], a["auditoria"]))
    return itens


# Verificações não conformes da 2.1 nas 19 narrativas, depois da leitura de
# cada mudança (resultado_reauditoria.json, 02/12/2026).
NAO_CONFORMES_21 = {
    ("WEGE3_ITR_2026-06-30_v1_final", "SAUDE DO CAIXA E DIVIDAS", "R$ 8,80 bilhões", "verificar"),
    ("WEGE3_ITR_2026-06-30_v1_pos_cd_conta", "O QUE FOI POSITIVO", "R$ 8,80 bilhões", "verificar"),
    ("WEGE3_ITR_2026-06-30_v1_pos_decomposicao", "RESUMO", "R$ 159,93 milhões", "verificar"),
    ("WEGE3_ITR_2026-06-30_v1_pos_decomposicao_v2", "RESUMO", "R$ 18,22 milhões", "verificar"),
    ("ZAMP3_ITR_2026-06-30_v1_pos_prompt2", "O QUE FOI POSITIVO", "R$ 289,21 milhões", "verificar"),
    ("exploratoria/WEGE3", "RESUMO", "R$ 159,93 milhões", "verificar"),
    ("exploratoria/WEGE3", "SAUDE DO CAIXA E DIVIDAS", "R$ 8,80 bilhões", "verificar"),
    ("exploratoria/ZAMP3", "LUCRO", "R$ 278,33 milhões", "verificar"),
    ("exploratoria/ZAMP3", "LUCRO", "R$ 274,11 milhões", "verificar"),
    ("exploratoria/ZAMP3", "O QUE FOI POSITIVO", "R$ 26,76 milhões", "verificar"),
}


class TestCorpusCongelado(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.itens = _corpus()

    def test_versoes_1_0_e_2_0_reproduzem_as_trilhas_gravadas(self):
        for nome, secoes_nar, secoes, dados, gravada in self.itens:
            versao = gravada["resumo"].get("auditor", {}).get("versao", "1.0")
            with self.subTest(narrativa=nome, versao=versao):
                novo = json.loads(json.dumps(auditar_narrativa(secoes_nar, secoes, dados,
                                                               versao=versao), ensure_ascii=False))
                self.assertEqual(novo["verificacoes"], gravada["verificacoes"])
                resumo = dict(novo["resumo"])
                if "auditor" not in gravada["resumo"]:      # gravada antes de 27dfdd5
                    resumo.pop("auditor")
                self.assertEqual(resumo, gravada["resumo"])

    def test_lista_de_nao_conformes_da_2_1(self):
        obtidos = set()
        for nome, secoes_nar, secoes, dados, _ in self.itens:
            r = auditar_narrativa(secoes_nar, secoes, dados, versao="2.1")
            self.assertEqual(r["resumo"]["divergencias_objetivas"], 0, nome)
            obtidos |= {(nome, v["secao"], v["trecho"], v["classe"]) for v in r["verificacoes"]
                        if v["classe"] not in ("conforme", "nao_aplicavel")}
        self.assertEqual(obtidos, NAO_CONFORMES_21)

    def test_percentuais_razoes_e_reais_iguais_entre_2_0_e_2_1(self):
        for nome, secoes_nar, secoes, dados, _ in self.itens:
            v20 = auditar_narrativa(secoes_nar, secoes, dados, versao="2.0")["verificacoes"]
            v21 = auditar_narrativa(secoes_nar, secoes, dados, versao="2.1")["verificacoes"]
            with self.subTest(narrativa=nome):
                self.assertEqual([(a["trecho"], a["veredito"], a["fato_mais_proximo"]) for a in v20
                                  if a["tipo"] != "moeda"],
                                 [(b["trecho"], b["veredito"], b["fato_mais_proximo"]) for b in v21
                                  if b["tipo"] != "moeda"])

    def test_nenhum_conforme_da_2_0_vira_divergencia_objetiva(self):
        for nome, secoes_nar, secoes, dados, _ in self.itens:
            v20 = auditar_narrativa(secoes_nar, secoes, dados, versao="2.0")["verificacoes"]
            v21 = auditar_narrativa(secoes_nar, secoes, dados, versao="2.1")["verificacoes"]
            for a, b in zip(v20, v21):
                if a["veredito"] == "CONFERE":
                    with self.subTest(narrativa=nome, trecho=b["trecho"]):
                        self.assertIn(b["classe"], ("conforme", "verificar"))


class TestResumoESelo(unittest.TestCase):

    def resumo(self, frases, pasta=WEGE3):
        analise, secoes = _base(pasta)
        return auditar_narrativa({"T": frases}, secoes, analise["dados_extraidos"], versao="2.1")["resumo"]

    def test_selo_verde_amarelo_laranja_vermelho_neutro(self):
        ok = "O lucro foi de R$ 3,23 bilhões. A dívida bruta é de R$ 5,07 bilhões. "
        self.assertEqual(self.resumo(ok)["selo"]["nivel"], "verde")
        amarelo = self.resumo(ok + "A liquidez total somava R$ 7,75 bilhões.")
        self.assertEqual((amarelo["selo"]["nivel"], amarelo["para_verificar"]), ("amarelo", 1))
        self.assertEqual(amarelo["conferem"], 2)          # a verificar não conta como conforme
        self.assertEqual(amarelo["total_numeros"], 3)     # mas fica no denominador
        laranja = self.resumo(ok * 5 + "O prejuízo foi de R$ 3,23 bilhões.")
        self.assertEqual(laranja["selo"]["nivel"], "laranja")
        vermelho = self.resumo(ok + "O lucro foi de R$ 4,44 trilhões.")
        self.assertEqual(vermelho["selo"]["nivel"], "vermelho")
        neutro = self.resumo("A empresa teve um bom semestre.")
        self.assertEqual((neutro["selo"]["nivel"], neutro["total_numeros"]), ("neutro", 0))

    def test_resumo_mantem_campos_da_versao_2_0(self):
        r = self.resumo("O lucro foi de R$ 3,23 bilhões.")
        for campo in ("total_numeros", "conferem", "divergentes", "nao_encontrados",
                      "taxa_conformidade", "escopo", "auditor", "verificacao_conceitual"):
            self.assertIn(campo, r)
        self.assertEqual(r["auditor"]["versao"], "2.1")

    def test_versao_desconhecida(self):
        with self.assertRaises(ValueError):
            auditar_narrativa({}, [], {}, versao="3.0")


if __name__ == "__main__":
    unittest.main()
