# Reproduz a análise contrafactual A1 (analises_retrospectivas/, 26/11/2026) com
# o código posterior à correção A.2, sem alterar os arquivos originais: executa
# o script portável publicado dentro de formatacao_legada(), porque as cópias
# do auditor 2.0 da análise importam formatar_moeda do repositório, e a forma
# corrigida (singular de 1,00 a 1,99) muda as cadeias das trilhas.
#
# Uso (na raiz do repositório):
#   python -B avaliacao/reauditoria_auditor_21_2026-12-02/reproduzir_a1_formatacao_legada.py \
#       <pasta_das_analises_retrospectivas> <pasta_de_saida>

import os
import runpy
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, RAIZ)

from modulos.metricas import formatacao_legada  # noqa: E402


def main():
    pacote, saida = sys.argv[1], sys.argv[2]
    script = os.path.join(pacote, "portaveis", "executar_portavel.py")
    sys.argv = [script, RAIZ, saida]
    with formatacao_legada():
        runpy.run_path(script, run_name="__main__")


if __name__ == "__main__":
    main()
