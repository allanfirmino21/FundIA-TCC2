# tests/test_recuperacao_regressao.py
#
# Regressão da base contábil única na recuperação, com o modelo de embeddings
# real e os documentos do ITR 2026-06-30 v1 (tests/fixtures/). Os contextos de
# referência em tests/fixtures/contextos/ foram gravados ANTES da correção, a
# partir do índice usado na validação manual (mesmos tamanhos do log:
# WEGE3 10.620/2.059, BBAS3 8.807/4.177, ZAMP3 8.541/4.241 caracteres).
#
# Lento (~1 min): carrega o sentence-transformers.
#
# Execução (na raiz do projeto):
#   python -m unittest tests.test_recuperacao_regressao -v

import importlib.util
import os
import sys
import unittest
from unittest import mock

import chromadb

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from modulos.extracao import extrair_documento  # noqa: E402
from modulos.metricas import calcular_metricas  # noqa: E402

FIXTURES = os.path.join(RAIZ, "tests", "fixtures")
TICKERS  = ("WEGE3", "BBAS3", "ZAMP3")
SEP      = "\n" + "-" * 40 + "\n"


def _carregar(nome, pesados):
    """Carrega um módulo de modulos/ de verdade, ignorando stubs em sys.modules."""
    with mock.patch.dict(sys.modules, pesados):
        spec = importlib.util.spec_from_file_location(
            f"{nome}_real", os.path.join(RAIZ, "modulos", f"{nome}.py"))
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
    return modulo


def _ler(caminho):
    with open(caminho, encoding="utf-8", newline="") as f:
        return f.read()


def _referencia(ticker, canal):
    return _ler(os.path.join(FIXTURES, "contextos", f"{ticker}_ITR_2026-06-30_ctx_{canal}.txt"))


def _trechos(ctx):
    """Conteúdo de cada [Trecho N], na ordem."""
    corpo = ctx.split(SEP, 1)[1].rsplit(SEP.rstrip("\n"), 1)[0]
    return [t.split("\n", 1)[1] for t in corpo.split(SEP)]


def _secao(trecho):
    return trecho.split("\n", 1)[0]


class TestRegressaoRecuperacao(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        from sentence_transformers import SentenceTransformer
        from config import MODELO_EMBEDDINGS
        cls.chunking = _carregar("chunking", {"chromadb": mock.MagicMock()})
        cls.rec      = _carregar("recuperacao", {"modulos.chunking": cls.chunking})
        cls.modelo   = SentenceTransformer(MODELO_EMBEDDINGS)
        cls.cli      = chromadb.EphemeralClient()
        cls.ctx, cls.base = {}, {}
        for t in TICKERS:
            caminho = os.path.join(FIXTURES, f"{t}_ITR_2026-06-30_cd_conta.txt")
            secoes  = extrair_documento(caminho)
            chunks  = cls.chunking.criar_chunks(secoes)
            nome    = f"regressao_{t.lower()}"
            try:
                cls.cli.delete_collection(nome)
            except Exception:
                pass
            col = cls.cli.create_collection(nome)
            col.add(ids=[c["id"] for c in chunks],
                    documents=[c["texto"] for c in chunks],
                    metadatas=[c["metadata"] for c in chunks],
                    embeddings=cls.modelo.encode([c["texto"] for c in chunks],
                                                 show_progress_bar=False).tolist())
            cls.ctx[t]  = cls.rec._contextos(col, cls.modelo)
            cls.base[t] = calcular_metricas(secoes)["base_dados"]

    def test_wege3_narrativo_sem_tabela_individual(self):
        _, nar = self.ctx["WEGE3"]
        self.assertNotIn("(Individual)", nar)

    def test_wege3_narrativo_troca_so_a_dre_individual_pela_dfc_consolidada(self):
        _, nar = self.ctx["WEGE3"]
        antes_nar = _trechos(_referencia("WEGE3", "nar"))
        antes_num = _trechos(_referencia("WEGE3", "num"))
        self.assertEqual(_secao(antes_nar[1]), "[TABELA | Demonstração de Resultado (Individual)]")
        dfc = next(t for t in antes_num
                   if _secao(t) == "[TABELA | Demonstração de Fluxo de Caixa (Consolidado)]")
        # Mesmo Cabeçalho; o segundo trecho passa a ser a DFC consolidada
        esperado = self.rec._formatar_contexto([antes_nar[0], dfc], "narrativo")
        self.assertEqual(nar, esperado)

    def test_wege3_numerico_identico(self):
        num, _ = self.ctx["WEGE3"]
        self.assertEqual(num, _referencia("WEGE3", "num"))

    def test_bbas3_e_zamp3_identicos_nos_dois_canais(self):
        for t in ("BBAS3", "ZAMP3"):
            num, nar = self.ctx[t]
            with self.subTest(ticker=t, canal="num"):
                self.assertEqual(num, _referencia(t, "num"))
            with self.subTest(ticker=t, canal="nar"):
                self.assertEqual(nar, _referencia(t, "nar"))

    def test_toda_tabela_do_contexto_tem_a_base_das_metricas(self):
        for t in TICKERS:
            for canal, ctx in zip(("num", "nar"), self.ctx[t]):
                with self.subTest(ticker=t, canal=canal):
                    tabelas = [_secao(x) for x in _trechos(ctx) if x.startswith("[TABELA")]
                    self.assertTrue(tabelas)
                    for s in tabelas:
                        self.assertIn(f"({self.base[t]})", s)


if __name__ == "__main__":
    unittest.main()
