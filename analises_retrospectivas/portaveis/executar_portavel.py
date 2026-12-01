# Reauditoria contrafactual offline (análise retrospectiva exploratória sobre casos conhecidos).
# Não chama API, não grava no repositório.
# VERSÃO PORTÁVEL (27/11/2026): difere do original só nos caminhos.
# Uso: python -B executar_portavel.py <repositorio_FundIA_em_v1.0.0> <pasta_de_saida>
#      (ou variável de ambiente FUNDIA_REPO no lugar do primeiro argumento)
import sys, os, json, hashlib, importlib.util, datetime, platform
REPO = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('FUNDIA_REPO', r'C:/Users/allan/OneDrive/Desktop/TCC 2')
SAIDA = sys.argv[2] if len(sys.argv) > 2 else os.getcwd()
AQUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'originais', 'contrafactual_a1')
sys.path.insert(0, REPO)
from modulos.extracao import extrair_documento

def carregar(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, arq))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ORIG = carregar('aud_orig', 'auditoria_copia_original.py')
A1 = carregar('aud_a1', 'auditoria_a1.py')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()

PASTAS = [(r, t, f'{t}_ITR_2026-06-30_v1{s}') for r, s in (('R2', '_final'), ('R3', '_pos_decomposicao_v2'))
          for t in ('WEGE3', 'BBAS3', 'ZAMP3')]
saida = {'procedimento': 'reauditoria contrafactual offline da correção A1; análise retrospectiva exploratória sobre casos conhecidos',
         'executado_em_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
         'python': platform.python_version(), 'chamadas_api': 0,
         'auditor_oficial_sha256': sha(os.path.join(REPO, 'modulos/auditoria.py')),
         'copia_original_sha256': sha(os.path.join(AQUI, 'auditoria_copia_original.py')),
         'copia_a1_sha256': sha(os.path.join(AQUI, 'auditoria_a1.py')), 'narrativas': []}
chave = lambda v: (v['secao'], v['trecho'], v['tipo'])
for rod, tk, pasta in PASTAS:
    base = os.path.join(REPO, 'avaliacao/validacao_manual', pasta)
    res = json.load(open(os.path.join(base, 'resultado_analisar.json'), encoding='utf-8'))
    congelada = json.load(open(os.path.join(base, 'auditoria.json'), encoding='utf-8'))
    txt = os.path.join(base, f'{tk}_ITR_2026-06-30.txt')
    secoes_doc = extrair_documento(txt)
    secoes_nar = res['analise']['secoes']; dados = res['analise']['dados_extraidos']
    o = ORIG.auditar_narrativa(secoes_nar, secoes_doc, dados)
    a = A1.auditar_narrativa(secoes_nar, secoes_doc, dados)
    reproduz = o['verificacoes'] == congelada['verificacoes'] and \
        {k: o['resumo'][k] for k in ('total_numeros', 'conferem', 'divergentes')} == \
        {k: congelada['resumo'][k] for k in ('total_numeros', 'conferem', 'divergentes')}
    assert len(o['verificacoes']) == len(a['verificacoes'])
    mud = []
    for vo, va in zip(o['verificacoes'], a['verificacoes']):
        assert chave(vo) == chave(va)
        if vo != va:
            mud.append({'secao': vo['secao'], 'trecho': vo['trecho'],
                        'antes': {k: vo.get(k) for k in ('veredito', 'motivo', 'conceito_reivindicado', 'conceito_do_fato', 'origem_fato')},
                        'depois': {k: va.get(k) for k in ('veredito', 'motivo', 'conceito_reivindicado', 'conceito_do_fato', 'origem_fato')}})
    div = lambda r: [(v['secao'], v['trecho']) for v in r['verificacoes'] if v['veredito'] == 'DIVERGENTE']
    do, da = div(o), div(a)
    saida['narrativas'].append({
        'rodada': rod, 'ticker': tk, 'pasta': pasta,
        'sha256': {'auditoria.json': sha(os.path.join(base, 'auditoria.json')),
                   'resultado_analisar.json': sha(os.path.join(base, 'resultado_analisar.json')),
                   'documento_txt': sha(txt)},
        'reproduz_auditoria_congelada': reproduz,
        'original': {k: o['resumo'][k] for k in ('total_numeros', 'conferem', 'divergentes', 'taxa_conformidade')},
        'a1': {k: a['resumo'][k] for k in ('total_numeros', 'conferem', 'divergentes', 'taxa_conformidade')},
        'alarmes_eliminados': [x for x in do if x not in da],
        'alarmes_mantidos': [x for x in do if x in da],
        'alarmes_introduzidos': [x for x in da if x not in do],
        'verificacoes_alteradas': mud})
json.dump(saida, open(os.path.join(SAIDA, 'resultado_contrafactual_a1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for n in saida['narrativas']:
    print(n['rodada'], n['ticker'], 'reproduz:', n['reproduz_auditoria_congelada'], n['original'], '->', n['a1'])
    print('   eliminados', n['alarmes_eliminados']); print('   mantidos', n['alarmes_mantidos']); print('   introduzidos', n['alarmes_introduzidos'])
    print('   verificacoes alteradas:', len(n['verificacoes_alteradas']))
