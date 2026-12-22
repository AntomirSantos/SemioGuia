#!/usr/bin/env python3
"""Gera o roteiro das imagens do livro a partir das fichas em fichas/*.yaml.

  python3 livro/imagens/roteiro.py

Saídas:
  livro/SemioGuia-prompts-imagens.md   roteiro completo, com um prompt pronto por figura
  livro/SemioGuia-imagens-parte-1.md   metade das figuras, para anexar inteira no ChatGPT
  livro/SemioGuia-imagens-parte-2.md   a outra metade
  livro/gerado/imagens/dados.json      os mesmos dados, para a página (livro/imagens/pagina.html)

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
    ('Lados trocados', 'Os lados estão trocados. O lado esquerdo do paciente fica à DIREITA da imagem. Corrija só isso e mantenha o resto igual.'),
    ('Apareceu cenário', 'Tire o cenário, os móveis e a sombra no chão que eu não pedi. O fundo é creme liso, #FFFBF7. Mantenha o resto igual.'),
    ('Cara de 3D', 'Está com aparência de 3D. Refaça como desenho à mão: linha fina de nanquim marrom e aquarela transparente, sem reflexos e sem degradê digital.'),
    ('Cortou a borda', 'Afaste a cena até sobrar 10% de margem livre em volta de tudo. Mantenha o resto igual.'),
    ('Desenhos misturados', 'Separe os desenhos, na mesma escala e na ordem que eu pedi, com um espaço vazio entre eles. Mantenha o estilo.'),
]

FORA = [
    'Gráficos e esquemas com números ou nomes: ondas de pulso, curvas de febre, ritmos respiratórios, sopros no ciclo, teste do relógio, curva de crescimento. O Claude desenha em vetor, com as medidas certas.',
    'O Dino, que usa só as poses oficiais da marca.',
    'Rótulos, setas e linhas de chamada. Entram no livro, por cima da imagem limpa.',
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


def metade(lista, caps, k, ini, fim):
    """Metade k do roteiro (figuras ini a fim), curta o bastante para anexar no ChatGPT.

    O bloco de estilo aparece uma vez só, e as regras do alto dizem ao ChatGPT como usá-lo.
    """
    total, lote = len(lista), lista[ini - 1:fim]
    q = Counter(x['lote'] for x in lote)
    L = [f'# SemioGuia: imagens do livro, parte {k} de 2 (imagens {ini} a {fim})', '',
         '## Como usar', '',
         f'1. Abra uma conversa nova no ChatGPT, anexe este arquivo e escreva: "Siga as instruções do arquivo e comece pela imagem {ini}."',
         '2. Confira cada imagem com as perguntas que vêm com ela. Se algo saiu errado, use uma das frases de correção.',
         '3. Gostou? Salve com o nome do arquivo indicado e escreva "próxima".',
         '4. O desenho começou a mudar de estilo, ou a conversa ficou longa? Abra outra, anexe de novo este arquivo e uma imagem que você aprovou, '
         'e escreva: "Siga as instruções do arquivo, no mesmo estilo da imagem anexada, e continue da imagem 30" (com o número em que você parou).',
         '5. Se quiser começar pelo mais importante, escreva "só as essenciais".', '',
         f'Nesta parte: {len(lote)} imagens, sendo {q[1]} essenciais, {q[2]} de reforço e {q[3]} de abertura.', '',
         '## Instruções para o ChatGPT', '',
         'Você vai gerar as ilustrações de um livro de semiologia, uma por vez.', '',
         '1. Em todo pedido de imagem, use o ESTILO inteiro, depois a CENA, palavra por palavra, e depois o formato. Não resuma, não traduza e não acrescente elementos.',
         '2. Gere uma imagem por mensagem, na ordem da lista. Nunca junte duas imagens da lista em uma só.',
         '3. Número, título e nome do arquivo servem só para organizar. Não os desenhe na imagem.',
         '4. Depois de cada imagem, escreva apenas o número, o nome do arquivo e as perguntas de conferência dela. Espere a minha resposta.',
         '5. Quando eu escrever "próxima", gere a seguinte. Quando eu escrever um número, gere aquela. Quando eu escrever "só as essenciais", pule as de reforço e as de abertura.',
         '6. Quando eu pedir uma correção, mude só o que eu pedi e mantenha o resto igual.',
         '7. Mantenha em todas o mesmo traço, as mesmas cores e o mesmo fundo da primeira imagem que eu aprovar.', '',
         '## ESTILO (vale para todas as imagens)', '', '```text', ESTILO, '```', '',
         '## Frases de correção', '']
    L += [f'- **{t}:** "{f}"' for t, f in CORRECOES] + ['']
    parte = cap = None
    for i, x in enumerate(lote, ini):
        p = parte_de(x['n'])
        if p != parte:
            parte, cap = p, None
            nome = next(t for n, t, _ in PARTES if n == p)
            L += ['---', '', f'# Parte {p} do livro: {nome}' if p else f'# {nome}', '']
        c = titulo_capitulo(x['n'], caps)
        if c and c != cap:
            cap = c
            L += [f'## {c}', '']
        L += [f"### Imagem {i} de {total} · {rotulo(x['n'])}: {x['t']}", '',
              f"Arquivo: `{nome_arquivo(x['n'])}.png` · {LOTES[x['lote']]}", '',
              '**CENA:**', '', x['p'].strip(), '', FORMATOS[x['f']][1], '',
              '**Confira:** ' + ' '.join(x['v']), '']
    return '\n'.join(L).rstrip() + '\n'


def principal():
    lista, caps = fichas(), capitulos()
    meio = (len(lista) + 1) // 2
    for k, ini, fim in ((1, 1, meio), (2, meio + 1, len(lista))):
        texto = metade(lista, caps, k, ini, fim)
        (LIVRO / f'SemioGuia-imagens-parte-{k}.md').write_text(texto, encoding='utf-8')
        print(f'parte {k}: imagens {ini} a {fim}, de {rotulo(lista[ini - 1]["n"])} a {rotulo(lista[fim - 1]["n"])}, {len(texto) // 1000} mil caracteres')
    (LIVRO / 'SemioGuia-prompts-imagens.md').write_text(markdown(lista, caps), encoding='utf-8')
    saida = LIVRO / 'gerado' / 'imagens'
    saida.mkdir(parents=True, exist_ok=True)
    regs = [{'id': nome_arquivo(x['n']), 'n': x['n'], 't': x['t'], 'parte': parte_de(x['n']),
             'cap': titulo_capitulo(x['n'], caps), 'lote': x['lote'], 'f': x['f'],
             'p': x['p'].strip(), 'v': x['v']} for x in lista]
    comum = {'estilo': ESTILO, 'formatos': FORMATOS, 'lotes': LOTES, 'partes': [[p, t] for p, t, _ in PARTES],
             'correcoes': CORRECOES, 'fora': FORA}
    cabeca = json.dumps(comum, ensure_ascii=False, indent=1)[:-2]
    (saida / 'dados.json').write_text(
        cabeca + ',\n "figuras": [\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in regs) + '\n]}\n',
        encoding='utf-8')
    q = Counter(x['lote'] for x in lista)
    print(f'{len(lista)} figuras: ' + ', '.join(f'{LOTES[k].lower()} {q[k]}' for k in sorted(q)))
    print('capítulos:', len({r["cap"] for r in regs if r["cap"]}))


if __name__ == '__main__':
    principal()
