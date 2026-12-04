# Etapa 5.3 (A.3): correspondência entre os arquivos usados na demonstração e um checkout.
#
# A verificação de 04/12/2026 (verificacao_reexecucao.json) foi feita na cópia privada de
# desenvolvimento, no commit privado ec632c2, que não é público. Este script confere, num checkout
# qualquer (por exemplo, um clone limpo do repositório público), se os arquivos de código e os
# artefatos históricos têm o conteúdo registrado naquela verificação. Os hashes de referência
# ficam fixos abaixo, copiados de verificacao_reexecucao.json como publicado, porque uma nova
# execução de verificar_reexecucao.py sobrescreve aquele arquivo.
#
# O fim de linha depende do checkout: a cópia privada tinha arquivos com CRLF e com LF; o
# repositório público guarda LF; o Git no Windows pode converter para CRLF. Por isso cada arquivo é
# aceito se o SHA-256 coincidir com o registrado nos bytes como estão, com o fim de linha trocado
# para LF ou com o fim de linha trocado para CRLF (mesmo conteúdo). Somente leitura; sem rede.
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
R3 = "avaliacao/validacao_manual/BBAS3_ITR_2026-06-30_v1_pos_decomposicao_v2/"
REGISTRADOS = {
    "avaliacao/reauditoria_auditor_21_2026-12-02/interface/respostas/bbas3_r3_v21.json":
        "8dffc00a3a97a778d81e85a5d872bbdab8ff14d0e008323831c0c0a732c742d2",
    R3 + "BBAS3_ITR_2026-06-30.txt":
        "96c321232278beb5eb5a4eff167b5cedf76611b55e47f8ccb62c6c051c96bde8",
    R3 + "auditoria.json": "1afb01486944bbfcef5a5088fae78f66165799872c450390c9d400d50d4becb4",
    R3 + "execucao.json": "71b86bb157a7157f681d7be57d7577844fadfba1012e4a96c543821cbcdb5af1",
    R3 + "narrativa.md": "5f2ce482ae87d9e2df7f115849a52f4274627b920c0fb36d5b324c0c9401e9eb",
    R3 + "resultado_analisar.json":
        "36c60292341c91d0f77388907969049c1535888a849c40656f216033d5cc2d28",
    "frontend/offline.html": "8a38f084eca955dff2ef9c208ab9972859154b14a36f6273be842be412322c30",
    "frontend/src/components/Analise.jsx":
        "de950c34fc4e17d968152569d2198a35d65e26def67faca008448f328d30cb14",
    "frontend/src/offline.jsx": "68a72e769a707b0847fc5e90a1c4096ea575c134125460f4c8fd1c2436ce4b51",
    "frontend/vite.offline.config.js":
        "213a8fd26f8a49f16581f79dcba376e9bba1e44f9953f7f04e804ac28df0298c",
    "modulos/auditoria.py": "e71e2023d831be7661059f3ca211cf1138164ede3e7e78efdfcb8dfb5fff1e77",
    "modulos/extracao.py": "29b0ca4bab74d37d06c81ede58c35fc0c97ec0657045db70a97a6a4be4bed1e7",
    "modulos/metricas.py": "7cd6dfc8538594c35f59f43b56f7aee7bc325a6eb360553ccc286a8a72b48fde",
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    resultado, falhas = {}, []
    for caminho, esperado in sorted(REGISTRADOS.items()):
        p = os.path.join(RAIZ, caminho)
        if not os.path.exists(p):
            resultado[caminho] = {"situacao": "ausente"}
            falhas.append(caminho)
            continue
        b = open(p, "rb").read()
        lf = b.replace(b"\r\n", b"\n")
        crlf = lf.replace(b"\n", b"\r\n")
        if sha(b) == esperado:
            situacao = "bytes iguais"
        elif sha(lf) == esperado:
            situacao = "mesmo conteúdo; registrado com LF, checkout com CRLF"
        elif sha(crlf) == esperado:
            situacao = "mesmo conteúdo; registrado com CRLF, checkout com LF"
        else:
            situacao = "diferente"
            falhas.append(caminho)
        resultado[caminho] = {"registrado_ec632c2": esperado, "sha256_checkout": sha(b),
                              "sha256_conteudo_lf": sha(lf), "situacao": situacao}
    head = subprocess.run(["git", "-C", RAIZ, "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()
    saida = {"executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "checkout_head": head or "não é repositório git",
             "referencia": "hashes registrados em verificacao_reexecucao.json (cópia privada, "
                           "commit ec632c2), fixados neste script",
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
