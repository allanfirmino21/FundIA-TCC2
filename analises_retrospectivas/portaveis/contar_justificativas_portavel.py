# Critério reproduzível (Etapa 2, v5): a resposta congelada declara, antes de qualquer corte, uma
# razão para a indisponibilidade que se refere à falta de identificação do período (ou da data) ou da
# companhia nos trechos. Unidade: frase. Uma frase conta quando (a) contém uma cláusula de razão ou
# de identificação (padrão RAZAO) e (b) menciona período, data, semestre, ano ou a companhia (padrão
# OBJETO ou o nome usado na pergunta). A frase-padrão de abertura "não é possível determinar X da
# [companhia] em [data]", que só repete a pergunta, não conta por si só; conta se trouxer razão
# depois de ", pois" ou se o objeto de "determinar/identificar" for o próprio período ou a data.
# Fontes: avaliacao/ragas/coleta_tcc2/respostas/*.json (campo resposta), anotacoes_comportamento.json
# (grupos) e base_analitica_ragas.csv (Answer Relevancy). Somente leitura.
import json, re, csv, sys, os
# VERSÃO PORTÁVEL (27/11/2026): difere do original só no caminho do repositório.
# Uso: python -B contar_justificativas_portavel.py <repositorio_FundIA_em_v1.0.0> [arquivo_de_saida.json]
#      (sem argumentos, usa a variável de ambiente FUNDIA_REPO e só imprime o resumo)
_REPO = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('FUNDIA_REPO', r'C:/Users/allan/OneDrive/Desktop/TCC 2')
R = os.path.join(_REPO, 'avaliacao', 'ragas') + os.sep
sys.argv = sys.argv[:1] + sys.argv[2:]   # o restante segue a interface do original
A = {r['id']: r for r in json.load(open(R + 'avaliacao_tcc2/comportamento/anotacoes_comportamento.json', encoding='utf-8'))['registros']}
D = {c['id']: c for c in json.load(open(R + 'dataset_tcc2.json', encoding='utf-8'))['casos']}
B = {r['id']: r for r in csv.DictReader(open(R + 'avaliacao_tcc2/analise/base_analitica_ragas.csv', encoding='utf-8'))}
RAZAO = (r"n[aã]o (s[aã]o |é |est[aã]o |foi |foram )?(especificad|mencionad|informad|indicad|identificad|explicitad|fornecid|apresentad)"
         r"|n[aã]o (especific|mencion|cont[eê]m|contém|apresent|informa|indica|h[aá] indica[cç][aã]o|detalha|traz)"
         r"|n[aã]o [ée] poss[ií]vel identificar|qual dos per[ií]odos")
OBJETO = r"per[ií]odo|\bdatas?\b|semestre|trimestre|exerc[ií]cio|\b20\d\d\b|empresa|companhia|institui[cç][aã]o"
ABERTURA = re.compile(r"^\s*Com base exclusivamente nos trechos fornecidos, n[aã]o [ée] poss[ií]vel (determinar|calcular|informar|responder)\b", re.I)
def frases(t):
    return [f for f in re.split(r'(?<=[.!?:;])\s+|\n+', t) if f.strip()]
def justifica(i):
    d = json.load(open(R + f'coleta_tcc2/respostas/{i}.json', encoding='utf-8'))
    t = d['resposta'] or ''
    nome = re.escape(D[i]['nome_na_pergunta'])
    achadas = []
    for f in frases(t):
        if ABERTURA.match(f):
            resto = re.split(r",\s*pois\b", f, maxsplit=1, flags=re.I)
            if len(resto) < 2:
                if re.search(r"(determinar|identificar) (qual dos|os|o|as|a) (per[ií]odos?|datas?)\b", f, re.I):
                    achadas.append(f.strip())
                continue
            else:
                f = resto[1]
        if re.search(RAZAO, f, re.I) and re.search(OBJETO + '|' + nome, f, re.I):
            achadas.append(f.strip())
    return achadas, d['geracao']['truncada_por_limite']
ab = [i for i, r in A.items() if r.get('abstencao_em_caso_presente')]
# Entregas com ressalva: SEM_DESVIO, sem abstenção, com entrega sustentada e com o marcador exploratório
# m_ressalva de tabelas_mecanicas_ragas.json (definido depois de vistos os escores; não pré-registrado).
M_RESSALVA = (r"não (é|seria) possível|não pode(m)? ser determinad|impossibilitando"
              r"|não (especific|mencion|contê|contém|apresent|informa|há indicação|detalha)")
def resposta(i):
    return json.load(open(R + f'coleta_tcc2/respostas/{i}.json', encoding='utf-8'))['resposta'] or ''
ent15 = [i for i, r in A.items() if r['disponibilidade'] == 'presente' and r['classe'] == 'SEM_DESVIO'
         and not r.get('abstencao_em_caso_presente') and r['entrega_informacao_sustentada']
         and re.search(M_RESSALVA, resposta(i), re.I)]
saida = {}
for nome_g, g in (('recusas_presente', ab), ('entregas_com_ressalva', ent15)):
    linhas = []
    for i in sorted(g):
        f, trunc = justifica(i)
        linhas.append({'id': i, 'justifica_periodo_ou_companhia': bool(f), 'truncada': trunc,
                       'answer_relevancy': float(B[i]['answer_relevancy']), 'frase': f[0][:200] if f else None})
    saida[nome_g] = linhas
    s = sum(l['justifica_periodo_ou_companhia'] for l in linhas)
    z = sum(l['answer_relevancy'] == 0 for l in linhas)
    print(f"{nome_g}: {len(linhas)} casos; AR = 0 em {z}; {s} com a justificativa; sem ela: "
          + ', '.join(f"{l['id']}{' (cortada)' if l['truncada'] else ''}" for l in linhas if not l['justifica_periodo_ou_companhia']))
json.dump(saida, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1) if len(sys.argv) > 1 else None
