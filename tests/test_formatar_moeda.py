# tests/test_formatar_moeda.py
#
# Concordância de número em formatar_moeda (TCC 2, parecer de 30/11/2026,
# A.2): singular quando a parte inteira exibida é 1 (1,00 a 1,99), plural nos
# demais casos, com unidade e número decididos pelo valor já arredondado. A
# forma anterior (sempre no plural) fica em formatar_moeda_legado e no
# contexto formatacao_legada(), usados para reproduzir os resultados
# históricos.
#
# Execução (na raiz do projeto):
#   python -m unittest tests.test_formatar_moeda -v

import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from modulos import metricas as M  # noqa: E402
from modulos.auditoria import _RE_MOEDA, _moeda_para_mil, _num_br  # noqa: E402

# (valor em R$ mil, forma corrigida, forma anterior)
CASOS = [
    (1_000, "R$ 1,00 milhão", "R$ 1,00 milhões"),
    (1_499, "R$ 1,50 milhão", "R$ 1,50 milhões"),
    (1_994.9, "R$ 1,99 milhão", "R$ 1,99 milhões"),
    (1_995, "R$ 2,00 milhões", "R$ 2,00 milhões"),
    (2_040, "R$ 2,04 milhões", "R$ 2,04 milhões"),
    (523, "R$ 523 mil", "R$ 523 mil"),
    (999.4, "R$ 999 mil", "R$ 999 mil"),
    (999.6, "R$ 1,00 milhão", "R$ 1000 mil"),
    (999_994, "R$ 999,99 milhões", "R$ 999,99 milhões"),
    (999_996, "R$ 1,00 bilhão", "R$ 1000,00 milhões"),
    (1_000_000, "R$ 1,00 bilhão", "R$ 1,00 bilhões"),
    (1_050_000, "R$ 1,05 bilhão", "R$ 1,05 bilhões"),
    (1_994_999, "R$ 1,99 bilhão", "R$ 1,99 bilhões"),
    (1_995_000, "R$ 2,00 bilhões", "R$ 2,00 bilhões"),
    (2_040_000, "R$ 2,04 bilhões", "R$ 2,04 bilhões"),
    (9_468_313, "R$ 9,47 bilhões", "R$ 9,47 bilhões"),
    (999_996_000, "R$ 1,00 trilhão", "R$ 1000,00 bilhões"),
    (1_000_000_000, "R$ 1,00 trilhão", "R$ 1,00 trilhões"),
    (1_500_000_000, "R$ 1,50 trilhão", "R$ 1,50 trilhões"),
    (2_500_000_000, "R$ 2,50 trilhões", "R$ 2,50 trilhões"),
]


class TestFormatarMoeda(unittest.TestCase):

    def test_concordancia_e_fronteiras(self):
        for valor, esperado, _ in CASOS:
            with self.subTest(valor=valor):
                self.assertEqual(M.formatar_moeda(valor), esperado)
                self.assertEqual(M.formatar_moeda(-valor), "-" + esperado)

    def test_forma_legada_inalterada(self):
        for valor, _, legado in CASOS:
            with self.subTest(valor=valor):
                self.assertEqual(M.formatar_moeda_legado(valor), legado)
                self.assertEqual(M.formatar_moeda_legado(-valor), "-" + legado)

    def test_contexto_legado(self):
        with M.formatacao_legada():
            self.assertEqual(M.formatar_moeda(1_050_000), "R$ 1,05 bilhões")
            with M.formatacao_legada():
                self.assertEqual(M.formatar_moeda(1_000), "R$ 1,00 milhões")
            self.assertEqual(M.formatar_moeda(1_000), "R$ 1,00 milhões")
        self.assertEqual(M.formatar_moeda(1_050_000), "R$ 1,05 bilhão")

    def test_nao_disponivel(self):
        self.assertEqual(M.formatar_moeda(None), "nao_disponivel")
        self.assertEqual(M.formatar_moeda_legado(None), "nao_disponivel")

    def test_ida_e_volta_com_o_auditor(self):
        for valor, esperado, _ in CASOS:
            for s in (esperado, "-" + esperado):
                with self.subTest(texto=s):
                    m = _RE_MOEDA.search(s)
                    self.assertIsNotNone(m, s)
                    lido = _moeda_para_mil(_num_br(m.group(2)), m.group(3))
                    self.assertLessEqual(abs(lido - abs(valor)) / abs(valor), 0.005)
                    self.assertEqual(bool(m.group(1)), s.startswith("-"))

    def test_mesmo_numero_nas_duas_formas(self):
        # A correção muda só a palavra da unidade (e a escala nos casos de
        # arredondamento para 1000); o número lido pelo auditor é o mesmo.
        for valor, novo, legado in CASOS:
            a, b = _RE_MOEDA.search(novo), _RE_MOEDA.search(legado)
            with self.subTest(valor=valor):
                self.assertAlmostEqual(_moeda_para_mil(_num_br(a.group(2)), a.group(3)),
                                       _moeda_para_mil(_num_br(b.group(2)), b.group(3)), places=6)

    def test_prompt1_usa_a_mesma_forma(self):
        # Carrega o arquivo real: outros testes da suíte substituem
        # modulos.prompt1 em sys.modules por um módulo falso.
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "prompt1_real_para_teste", os.path.join(RAIZ, "modulos", "prompt1.py"))
        prompt1 = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(prompt1)
        except ImportError as e:                       # depende do cliente do modelo
            self.skipTest(f"prompt1 indisponível: {e}")
        self.assertEqual(prompt1._normalizar_valores("R$ 1.655,24 milhoes"), "R$ 1,66 bilhão")
        self.assertEqual(prompt1._normalizar_valores("R$ 9.468,31 milhões"), "R$ 9,47 bilhões")
        self.assertEqual(prompt1._normalizar_valores("R$ 1,5 milhao"), "R$ 1,50 milhão")
        self.assertEqual(prompt1._normalizar_valores("R$ 523 mil"), "R$ 523 mil")


if __name__ == "__main__":
    unittest.main()
