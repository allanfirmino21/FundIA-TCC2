# Etapa 5.3 (A.3): capturas da tela de um banco (BBAS3) na página de conferência offline.
#
# Usa a página offline existente (frontend/offline.html e src/offline.jsx, commit dd8e60a), que
# renderiza o componente real de resultado (frontend/src/components/Analise.jsx) com respostas
# gravadas, sem API e sem modelo. A resposta exibida é a da terceira rodada da validação manual
# da BBAS3, reauditada com o auditor 2.1 (bbas3_r3_v21.json, pasta da reauditoria de 02/12/2026).
# Nenhum arquivo do sistema é alterado.
#
# Pré-requisito (em frontend/), sem editar a configuração:
#   npx vite build --config vite.offline.config.js --outDir ../avaliacao/demonstracao_bancaria_2026-12/build
# Uso (na raiz do projeto):
#   python -I avaliacao/demonstracao_bancaria_2026-12/capturar.py
#
# Saídas em capturas/ e o registro capturas.json (parâmetros, dimensões, SHA-256, versão do
# navegador). Os recortes são contíguos e sem edição: a figura da monografia é um retângulo da
# captura da janela; nas capturas longas, só se remove o fundo vazio abaixo do conteúdo.
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import urllib.parse
from datetime import datetime, timezone

from PIL import Image, __version__ as PIL_VERSAO

AQUI = os.path.dirname(os.path.abspath(__file__))
PAGINA = os.path.join(AQUI, "build", "offline.html")
SAIDA = os.path.join(AQUI, "capturas")
NAVEGADOR = os.environ.get("FUNDIA_NAVEGADOR",
                           r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
RESPOSTA = "bbas3_r3_v21"
LARGURA = 1280      # pixels CSS; abaixo disso o rótulo da receita do banco é truncado
ESCALA = 2          # fator de escala do dispositivo: imagens com o dobro da resolução
# Recorte da figura, em pixels CSS: da faixa de conferência offline até abaixo dos quatro cartões.
RECORTE_FIGURA = (36, 40, 1244, 536)

CAPTURAS = [
    # (arquivo, parâmetros da página, altura da janela em pixels CSS, tratamento)
    ("bbas3_topo_janela.png", {}, 560, None),
    ("bbas3_pagina_integral.png", {}, 4600, "aparar_fundo"),
    ("bbas3_painel_auditoria.png", {"so": "auditoria"}, 3200, "aparar_fundo"),
]


def sha256(caminho):
    return hashlib.sha256(open(caminho, "rb").read()).hexdigest()


def capturar(arquivo, parametros, altura):
    url = ("file:///" + urllib.parse.quote(PAGINA.replace("\\", "/")) + "?"
           + urllib.parse.urlencode({"r": RESPOSTA, **parametros}))
    destino = os.path.join(SAIDA, arquivo)
    subprocess.run([NAVEGADOR, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                    f"--user-data-dir={tempfile.mkdtemp(prefix='fundia_a3_')}", "--hide-scrollbars",
                    f"--force-device-scale-factor={ESCALA}", f"--window-size={LARGURA},{altura}",
                    "--virtual-time-budget=5000", f"--screenshot={destino}", url],
                   check=True, capture_output=True)
    return destino, url


def aparar_fundo(caminho, margem=40 * ESCALA):
    """Remove só as linhas finais iguais à cor de fundo; o resto da imagem não muda."""
    img = Image.open(caminho).convert("RGB")
    largura, altura = img.size
    fundo = img.getpixel((2, altura - 1))
    px = img.load()
    fim = altura
    while fim > 1 and all(px[x, fim - 1] == fundo for x in range(0, largura, 2)):
        fim -= 1
    if fim >= altura - 2:
        raise SystemExit(f"FALHA: {os.path.basename(caminho)} sem fundo vazio no fim; aumente a "
                         "altura da janela")
    img.crop((0, 0, largura, min(altura, fim + margem))).save(caminho)
    return {"altura_original_px": altura, "altura_final_px": min(altura, fim + margem)}


def main():
    if not os.path.exists(PAGINA):
        raise SystemExit("FALHA: construa a página antes (ver o cabeçalho deste script)")
    os.makedirs(SAIDA, exist_ok=True)
    versao_nav = subprocess.run([NAVEGADOR, "--version"], capture_output=True,
                                text=True).stdout.strip() or "não informada"
    registro = {"executado_em_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "navegador": versao_nav, "pillow": PIL_VERSAO, "python": sys.version.split()[0],
                "resposta": RESPOSTA, "largura_css": LARGURA, "escala": ESCALA, "capturas": {}}
    for arquivo, parametros, altura, tratamento in CAPTURAS:
        destino, url = capturar(arquivo, parametros, altura)
        info = {"parametros_url": {"r": RESPOSTA, **parametros}, "janela_css": [LARGURA, altura]}
        if tratamento == "aparar_fundo":
            info.update(aparar_fundo(destino))
        info["dimensoes_px"] = list(Image.open(destino).size)
        info["sha256"] = sha256(destino)
        registro["capturas"][arquivo] = info
        print(arquivo, info["dimensoes_px"])

    origem = os.path.join(SAIDA, "bbas3_topo_janela.png")
    figura = os.path.join(SAIDA, "figura_monografia_bbas3.png")
    caixa = tuple(v * ESCALA for v in RECORTE_FIGURA)
    Image.open(origem).crop(caixa).save(figura, dpi=(300, 300))
    registro["capturas"]["figura_monografia_bbas3.png"] = {
        "origem": "bbas3_topo_janela.png", "recorte_css": list(RECORTE_FIGURA),
        "recorte_px": list(caixa), "dimensoes_px": list(Image.open(figura).size),
        "sha256": sha256(figura)}
    print("figura_monografia_bbas3.png", registro["capturas"]["figura_monografia_bbas3.png"]
          ["dimensoes_px"])
    with open(os.path.join(AQUI, "capturas.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(registro, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
