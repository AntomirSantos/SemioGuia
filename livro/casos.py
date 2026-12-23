"""Passa os casos do app para o livro: gerado/casos.json.

No app o caso se ramifica. No papel, o livro segue o caminho da melhor escolha e
traz o comentário de todas as opções. A ordem das opções é embaralhada (sempre do
mesmo jeito), porque no app a melhor costuma vir primeiro.
"""
import hashlib, json, os, random, re

import yaml

AQUI = os.path.dirname(os.path.abspath(__file__))


# Siglas que o app usa e o livro escreve por extenso (PA, FC e FR são explicadas antes do índice).
SIGLAS = [
    (r'PAS ≥ (\d+) com PAD ≥ (\d+) mmHg', r'sistólica de \1 ou mais com diastólica de \2 mmHg ou mais'),
    (r'\bPAS < ', 'sistólica abaixo de '), (r'\bPAS\b', 'sistólica'), (r'\bPAD\b', 'diastólica'),
    (r'^ECG\b', 'Eletrocardiograma'), (r'\bECG\b', 'eletrocardiograma'),
    (r'\bno QID\b', 'no quadrante inferior direito'),
    (r'intervalos RR irregularmente irregulares', 'intervalos entre os batimentos irregularmente irregulares'),
    (r'\bUTI\b', 'terapia intensiva'), (r'\bUPA\b', 'unidade de pronto atendimento'),
    (r'\bPCR\b', 'proteína C reativa'), (r'^SpO2\b', 'Saturação'), (r'\bSpO2\b', 'saturação'),
    (r'\bAGORA\b', 'agora'), (r'\bMELHOR\b', 'melhor'), (r'\bSEU\b', 'seu'),
]


def limpo(s: str) -> str:
    s = re.sub(r"(?<!\w)'([^'\n]+)'(?!\w)", r'“\1”', s)
    s = re.sub(r'"([^"\n]+)"', r'“\1”', s)
    s = re.sub(r'(?<=\d) x (?=\d)', ' × ', s)
    for de, para in SIGLAS:
        s = re.sub(de, para, s)
    return s


def exportar_casos(mk) -> int:
    C = json.load(open(os.path.join(AQUI, '../assets/generated/content.json'), encoding='utf-8'))
    ordem = json.load(open(os.path.join(AQUI, 'gerado/ordem.json'), encoding='utf-8'))
    por_id = {c['id']: c for c in C['casos']}
    grupos = yaml.safe_load(open(os.path.join(AQUI, 'casos.yaml'), encoding='utf-8'))
    listados = [i for g in grupos for i in g['casos']]
    assert sorted(listados) == sorted(por_id), set(por_id) ^ set(listados)
    f = lambda s: mk(limpo(s))
    n, saida = 0, []
    for g in grupos:
        casos = []
        for id_ in g['casos']:
            n += 1
            c = por_id[id_]
            nos = {x['id']: x for x in c['nos']}
            etapas, cena, atual = [], {'textos': [], 'dados': []}, c['inicio']
            while True:
                no = nos[atual]
                if no['tipo'] == 'cena':
                    cena['textos'].append(f(no['texto']))
                    cena['dados'] += [f(d) for d in no.get('dados') or []]
                    atual = no['proximo']
                elif no['tipo'] == 'decisao':
                    ops = list(no['opcoes'])
                    semente = int(hashlib.sha256(f'{id_}/{no["id"]}'.encode()).hexdigest(), 16)
                    random.Random(semente).shuffle(ops)
                    certa = [k for k, o in enumerate(ops) if o['avaliacao'] == 'otima']
                    assert certa, (id_, no['id'])
                    etapas.append({**cena, 'pergunta': f(no['pergunta']), 'certa': certa[0],
                                   'opcoes': [{'texto': f(o['texto']), 'nota': o['avaliacao'], 'porque': f(o['feedback'])} for o in ops]})
                    cena, atual = {'textos': [], 'dados': []}, ops[certa[0]]['proximo']
                else:
                    fim = {'antes': cena['textos'], 'texto': f(no['texto']), 'ensino': f(no['ensino'])}
                    break
            casos.append({'n': n, 'id': id_, 'titulo': f(c['titulo']), 'urgente': c['cenario'] == 'urgencia', 'contexto': f(c['contexto']),
                          'etapas': etapas, 'fim': fim, 'caps': sorted(ordem[t.split('/')[-1]] for t in c['topicosDeApoio'])})
        saida.append({'id': g['id'], 'titulo': g['titulo'], 'casos': casos})
    json.dump(saida, open(os.path.join(AQUI, 'gerado/casos.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return n
