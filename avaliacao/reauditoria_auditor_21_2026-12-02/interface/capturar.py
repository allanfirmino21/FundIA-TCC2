# Capturas da conferência offline do painel de auditoria (TCC 2, Etapa 3.2).
# Abre a página construída por frontend/vite.offline.config.js num navegador
# Chromium sem interface (headless), a partir do disco, sem servidor e sem API.
#
# Pré-requisito: npx vite build --config vite.offline.config.js (em frontend/)
# Uso (na raiz do projeto):
#   python -B avaliacao/reauditoria_auditor_21_2026-12-02/interface/capturar.py

import os
import subprocess
import tempfile
import urllib.parse

AQUI = os.path.dirname(os.path.abspath(__file__))
# Navegador Chromium (Edge, Chrome ou Chromium); outro caminho pela variável
# de ambiente FUNDIA_NAVEGADOR. As capturas desta pasta foram feitas com o Edge.
EDGE = os.environ.get("FUNDIA_NAVEGADOR",
                      r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
PAGINA = os.path.join(AQUI, "build", "offline.html")
SAIDA = os.path.join(AQUI, "capturas")

# (arquivo, resposta, parâmetros extras, altura da janela)
CAPTURAS = [
    ("01_wege3_r3_historica_auditor_2_0.png", "wege3_r3_historica", {}, 1500),
    ("02_wege3_r3_auditor_2_1.png", "wege3_r3_v21", {}, 1250),
    ("03_wege3_r3_auditor_2_1_todos.png", "wege3_r3_v21", {"todos": "1"}, 3000),
    ("04_bbas3_r3_auditor_2_1.png", "bbas3_r3_v21", {}, 1100),
    ("05_zamp3_r3_auditor_2_1.png", "zamp3_r3_v21", {}, 1100),
    ("06_zamp3_pos_prompt2_auditor_2_1.png", "zamp3_pos_prompt2_v21", {}, 1250),
    ("07_zamp3_exploratoria_auditor_2_1.png", "zamp3_exploratoria_v21", {}, 1400),
    ("08_bbas3_r1_historica_auditor_1_0.png", "bbas3_r1_historica_v10", {}, 1100),
    ("09_sintetica_laranja.png", "sintetica_laranja", {}, 1250),
    ("10_sintetica_vermelha.png", "sintetica_vermelha", {}, 1250),
    ("11_sintetica_neutra.png", "sintetica_neutra", {}, 1000),
]


def main():
    os.makedirs(SAIDA, exist_ok=True)
    base = "file:///" + urllib.parse.quote(PAGINA.replace("\\", "/"))
    perfil = tempfile.mkdtemp(prefix="fundia_offline_")
    for arquivo, resposta, extras, altura in CAPTURAS:
        query = urllib.parse.urlencode({"r": resposta, "so": "auditoria", **extras})
        destino = os.path.join(SAIDA, arquivo)
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                        f"--user-data-dir={perfil}", "--hide-scrollbars",
                        f"--window-size=1280,{altura}", "--virtual-time-budget=5000",
                        f"--screenshot={destino}", f"{base}?{query}"],
                       check=True, capture_output=True)
        print(arquivo, os.path.getsize(destino), "bytes")


if __name__ == "__main__":
    main()
