# Etapa 5.3 (A.3): correspondência entre os arquivos usados na demonstração e um checkout.
#
# A verificação de 04/12/2026 (verificacao_reexecucao.json) foi feita na cópia privada de
# desenvolvimento, no commit privado ec632c2, que não é público. Este script confere, num checkout
# qualquer (por exemplo, um clone limpo do repositório público), se os arquivos de código e os
# artefatos históricos têm o mesmo conteúdo registrado naquela verificação. Os arquivos de código
# da cópia privada usam fim de linha CRLF; no repositório público, LF. Por isso cada arquivo é
# aceito se o SHA-256 dos bytes coincidir com o registrado ou se coincidir depois de trocar LF por
# CRLF (mesmo conteúdo, outro fim de linha). Somente leitura; sem rede.
#
# Uso (na raiz do checkout):
#   python -I avaliacao/demonstracao_bancaria_2026-12/conferir_correspondencia.py [saida.json]
# Sem argumento, grava correspondencia_checkout.json nesta pasta.
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    reg = json.load(open(os.path.join(AQUI, "verificacao_reexecucao.json"), encoding="utf-8"))
    alvos = dict(reg["versoes"]["codigo_sha256"])
    for caminho, info in reg["hashes_artefatos_historicos"].items():
        alvos["avaliacao/" + caminho] = info["sha256"]
    resultado, falhas = {}, []
    for caminho, esperado in sorted(alvos.items()):
        p = os.path.join(RAIZ, caminho)
        if not os.path.exists(p):
            resultado[caminho] = {"situacao": "ausente"}
            falhas.append(caminho)
            continue
        b = open(p, "rb").read()
        lf = b.replace(b"\r\n", b"\n")
        if sha(b) == esperado:
            situacao = "bytes iguais"
        elif b"\r" not in b and sha(lf.replace(b"\n", b"\r\n")) == esperado:
            situacao = "mesmo conteúdo, fim de linha LF (registrado com CRLF)"
        else:
            situacao = "diferente"
            falhas.append(caminho)
        resultado[caminho] = {"registrado_ec632c2": esperado, "sha256_checkout": sha(b),
                              "sha256_conteudo_lf": sha(lf), "situacao": situacao}
    head = subprocess.run(["git", "-C", RAIZ, "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()
    saida = {"executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "checkout_head": head or "não é repositório git",
             "referencia": "verificacao_reexecucao.json (cópia privada, commit ec632c2)",
             "arquivos": resultado, "falhas": falhas,
             "situacao": "CORRESPONDE" if not falhas else "NAO_CORRESPONDE"}
    destino = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "correspondencia_checkout.json")
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        json.dump(saida, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(saida["situacao"], "|", len(resultado), "arquivos |", "checkout", head[:7])
    for x in falhas:
        print("  FALHA:", x)
    return 0 if not falhas else 1


if __name__ == "__main__":
    sys.exit(main())
