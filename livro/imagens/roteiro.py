#!/usr/bin/env python3
"""Gera o roteiro das imagens do livro a partir das fichas em fichas/*.yaml.

  python3 livro/imagens/roteiro.py

Saídas:
  livro/SemioGuia-prompts-imagens.md   roteiro completo, com um prompt pronto por figura
  livro/gerado/imagens/figuras.json    os mesmos dados, um registro por linha, para a página

Cada prompt = bloco de estilo + cena da ficha + formato. O título da figura fica fora do
prompt de propósito, para não ser desenhado como texto.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
LIVRO = AQUI.parent
RAIZ = LIVRO.parent

ESTILO = """\
Ilustração médica de livro didático, no estilo de atlas de anatomia desenhado à mão: traço fino de nanquim marrom escuro e pintura em aquarela leve, com textura de papel. Fundo creme liso (#FFFBF7), sem cenário. Paleta: músculo cardíaco e demais músculos em vermelho tijolo e rosado, artérias em vermelho tijolo, veias em azul acinzentado, nervos em amarelo pálido, gordura em amarelo creme, ossos e cartilagens em bege claro, pulmões em rosa claro, fígado em marrom avermelhado, pele em tom neutro e claro. Anatomicamente correto, como num atlas usado por estudantes de medicina.

Proibido: qualquer texto, letra, número, seta ou legenda; logotipo ou marca d'água; brilho 3D, aparência de plástico, reflexos, luzes, partículas, degradê neon ou estilo de render digital; personagens de desenho animado ou mascotes.

Composição centralizada com 10% de margem livre em volta, para eu acrescentar os rótulos depois. Imagem em alta resolução."""

FORMATOS = {
    '1:1': ('Quadrado', 'Formato: quadrado, 1:1.'),
    '3:2': ('Paisagem', 'Formato: paisagem, 3:2.'),
    '2:3': ('Retrato', 'Formato: retrato, 2:3.'),
}
LOTES = {1: 'Essencial', 2: 'Reforço', 3: 'Abertura'}

PARTES = [
    (0, 'Capa e abertura', []),
    (1, 'Anamnese', range(1, 5)),
    (2, 'Exame físico geral', range(5, 12)),
    (3, 'Cabeça e pescoço', range(12, 16)),
    (4, 'Aparelho cardiovascular', range(16, 20)),
    (5, 'Aparelho respiratório', range(20, 24)),
    (6, 'Abdome', range(24, 28)),
    (7, 'Sistema vascular periférico', range(28, 32)),
    (8, 'Sistema osteoarticular', range(32, 38)),
    (9, 'Mamas e geniturinário', range(38, 43)),
    (10, 'Sistema nervoso', range(43, 49)),
    (11, 'Exame psíquico', range(49, 53)),
    (12, 'Semiologia da criança', range(53, 56)),
    (13, 'Aplicar clinicamente', range(56, 57)),
]

CORRECOES = [
    ('Mudou o estilo', 'Refaça no mesmo estilo da primeira imagem desta conversa: traço fino de nanquim marrom, aquarela leve e fundo creme liso #FFFBF7. Mantenha a cena igual.'),
    ('Apareceu texto', 'Apague todo texto, letra, número, seta e legenda da imagem. Não mude mais nada.'),
    ('Os lados estão trocados', 'Os lados estão trocados. O lado esquerdo do paciente fica à DIREITA da imagem. Corrija só isso e mantenha o resto igual.'),
    ('Apareceu cenário', 'Tire o cenário, os móveis e a sombra no chão que eu não pedi. O fundo é creme liso, #FFFBF7. Mantenha o resto igual.'),
    ('Ficou com cara de 3D', 'Está com aparência de 3D. Refaça como desenho à mão: linha fina de nanquim marrom e aquarela transparente, sem reflexos e sem degradê digital.'),
    ('Cortou a borda', 'Afaste a cena até sobrar 10% de margem livre em volta de tudo. Mantenha o resto igual.'),
    ('Os desenhos se misturaram', 'Separe os desenhos, na mesma escala e na ordem que eu pedi, com um espaço vazio entre eles. Mantenha o estilo.'),
]

FORA = [
    'Os gráficos e esquemas com números ou nomes: ondas de pulso, curvas de febre, ritmos respiratórios, sopros no ciclo, teste do relógio, curva de crescimento. Eu desenho esses em vetor, com as medidas certas.',
    'O Dino, que usa só as poses oficiais da marca.',
    'Os rótulos, as setas e as linhas de chamada. Eu coloco no livro, em cima da imagem limpa.',
    'Imagens de puberdade e da genitália externa. O livro usa peças de anatomia em corte e esquemas simples.',
]


def capitulos():
    """Número do capítulo -> título, na ordem do livro (lidos dos próprios capítulos ou do app)."""
    dados = json.loads((RAIZ / 'assets/generated/content.json').read_text(encoding='utf-8'))
    titulos = {}

    def anda(o):
        if isinstance(o, dict):
            if 'blocos' in o and 'id' in o:
                titulos.setdefault(o['id'].split('/')[-1], o['titulo'])
            for v in o.values():
                anda(v)
        elif isinstance(o, list):
            for v in o:
                anda(v)

    anda(dados)
    sys.path.insert(0, str(LIVRO))
    from conferir import ORDEM  # mesma ordem usada pelo livro
    return {i: titulos[s] for i, s in enumerate(ORDEM, 1)}


def nome_arquivo(n):
    if n == 'Capa':
        return 'capa'
    if n.startswith('Abertura '):
        return 'abertura-%02d' % int(n.split()[1])
    cap, fig = n.split('.')
    return 'fig-%02d-%d' % (int(cap), int(fig))


def parte_de(n):
    if n == 'Capa' or n.startswith('0.'):
        return 0
    if n.startswith('Abertura '):
        return int(n.split()[1])
    cap = int(n.split('.')[0])
    return next(p for p, _, caps in PARTES if cap in caps)


def fichas():
    saida, erros = [], []
    for arq in sorted((AQUI / 'fichas').glob('*.yaml')):
        for x in yaml.safe_load(arq.read_text(encoding='utf-8')):
            onde = f"{arq.name} {x.get('n')}"
            if set(x) != {'n', 't', 'lote', 'f', 'p', 'v'}:
                erros.append(f'{onde}: campos {sorted(x)}')
                continue
            if x['f'] not in FORMATOS or x['lote'] not in LOTES:
                erros.append(f'{onde}: formato ou lote desconhecido')
            if not (1 <= len(x['v']) <= 3) or any(not str(q).endswith('?') for q in x['v']):
                erros.append(f'{onde}: perguntas de conferência')
            tudo = ' '.join([x['t'], x['p'], *x['v']])
            if re.search('[\u2010-\u2015\u2212]', tudo):
                erros.append(f'{onde}: travessão ou meia-risca')
            if re.search(r'\b(escreva|rótulo|rótulos|legenda|setas?)\b', x['p'], re.I):
                erros.append(f'{onde}: a cena pede texto ou seta')
            saida.append(x)
    repetidos = [n for n, q in Counter(x['n'] for x in saida).items() if q > 1]
    if repetidos:
        erros.append(f'números repetidos: {repetidos}')
    com_figura = {x['n'].split('.')[0] for x in saida if '.' in x['n']}
    faltam = [c for c in range(1, 57) if str(c) not in com_figura]
    if faltam:
        erros.append(f'capítulos sem figura: {faltam}')
    if erros:
        sys.exit('Erros nas fichas:\n  ' + '\n  '.join(erros))

    def ordem(x):
        n = x['n']
        if n == 'Capa':
            return (0, 0, 0)
        if n.startswith('Abertura '):
            return (int(n.split()[1]), 0, 0)
        c, f = n.split('.')
        return (parte_de(n), int(c) + 1, int(f))

    return sorted(saida, key=ordem)


def prompt(x):
    return f"{ESTILO}\n\n{x['p'].strip()}\n\n{FORMATOS[x['f']][1]}"


def rotulo(n):
    return n if n[0].isalpha() else f'Figura {n}'


def titulo_capitulo(n, caps):
    if not n[0].isdigit():
        return ''
    c = int(n.split('.')[0])
    if c == 0:
        return 'Antes de começar'
    if c == 56:
        return 'O roteiro completo'
    return f'Capítulo {c}: {caps[c]}'


def markdown(lista, caps):
    q = Counter(x['lote'] for x in lista)
    L = ['# SemioGuia: roteiro das imagens do livro', '',
         f'{len(lista)} ilustrações para gerar no ChatGPT, no estilo do Mini Guia de ECG. '
         'Cada prompt já está completo: estilo, cena e formato. Copie o bloco inteiro e cole.', '',
         '## Como usar', '',
         '1. Abra uma conversa nova no ChatGPT e cole o primeiro prompt.',
         '2. Confira a imagem com as perguntas que ficam embaixo dele.',
         '3. Se algo saiu errado, cole uma das frases de correção. Peça uma mudança por vez.',
         '4. Quando a primeira imagem ficar boa, continue na mesma conversa. Antes de colar o próximo prompt, escreva: "Mantenha o mesmo estilo da imagem anterior."',
         '5. Salve com o nome indicado na figura. Esse nome diz em que lugar do livro ela entra.', '',
         'Outro jeito: anexe este arquivo no ChatGPT e peça "Gere a Figura 5.1, seguindo o texto do arquivo ao pé da letra". '
         'Colar o prompt inteiro ainda é o caminho mais fiel.', '',
         '## Por onde começar', '',
         f'- **Essenciais ({q[1]}):** comece por elas. Todo capítulo tem pelo menos uma.',
         f'- **Reforço ({q[2]}):** ajudam muito, mas o capítulo funciona sem elas.',
         f'- **Aberturas ({q[3]}):** o desenho grande da primeira página de cada parte.', '',
         '## Frases de correção', '']
    L += [f'- **{t}:** "{f}"' for t, f in CORRECOES]
    L += ['', '## O que não está aqui', ''] + [f'- {t}' for t in FORA] + ['']
    parte = cap = None
    for x in lista:
        p = parte_de(x['n'])
        if p != parte:
            parte, cap = p, None
            nome = next(t for n, t, _ in PARTES if n == p)
            L += ['---', '', f'# Parte {p}: {nome}' if p else f'# {nome}', '']
        c = titulo_capitulo(x['n'], caps)
        if c and c != cap:
            cap = c
            L += [f'## {c}', '']
        L += [f"### {rotulo(x['n'])}: {x['t']}", '',
              f"Salve como `{nome_arquivo(x['n'])}.png` · {FORMATOS[x['f']][0]} {x['f']} · {LOTES[x['lote']]}", '',
              '```text', prompt(x), '```', '', 'Confira antes de aceitar:', '']
        L += [f'- {v}' for v in x['v']] + ['']
    return '\n'.join(L).rstrip() + '\n'


def principal():
    lista, caps = fichas(), capitulos()
    (LIVRO / 'SemioGuia-prompts-imagens.md').write_text(markdown(lista, caps), encoding='utf-8')
    saida = LIVRO / 'gerado' / 'imagens'
    saida.mkdir(parents=True, exist_ok=True)
    regs = [{'id': nome_arquivo(x['n']), 'n': x['n'], 't': x['t'], 'parte': parte_de(x['n']),
             'cap': titulo_capitulo(x['n'], caps), 'lote': x['lote'], 'f': x['f'],
             'p': x['p'].strip(), 'v': x['v']} for x in lista]
    (saida / 'figuras.json').write_text(
        '[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in regs) + '\n]\n', encoding='utf-8')
    (saida / 'comum.json').write_text(json.dumps({
        'estilo': ESTILO, 'formatos': FORMATOS, 'partes': [[p, t] for p, t, _ in PARTES],
        'correcoes': CORRECOES, 'fora': FORA}, ensure_ascii=False, indent=1), encoding='utf-8')
    q = Counter(x['lote'] for x in lista)
    print(f'{len(lista)} figuras: ' + ', '.join(f'{LOTES[k].lower()} {q[k]}' for k in sorted(q)))
    print('capítulos:', len({r["cap"] for r in regs if r["cap"]}))


if __name__ == '__main__':
    principal()
