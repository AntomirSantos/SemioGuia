"""Edição do livro nas cores do Consolida Estudos: a mesma página, as mesmas fontes, o mesmo espaçamento e o mesmo
texto da edição Diagno. Mudam a capa e as cores, e sai o Dino, que pertence à Diagno.

Uso (depois de `python3 livro/montar.py`, que prepara o conteúdo e as figuras):
  python3 livro/consolida.py          monta consolida-guia-de-semiologia-AAAA-MM-DD.pdf na raiz
  python3 livro/consolida.py --png    exporta também as páginas em PNG (PPI, padrão 60)

O logo e a fonte da capa (Anton) ficam em livro/marca/, fora do Git; ver livro/LEIAME.md.
"""
import base64, datetime, glob, io, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import typst
from PIL import Image

from montar import AQUI, NITIDEZ, PAPEL, QUALIDADE, RAIZ, enxugar

OBRA = os.path.join(AQUI, 'gerado', 'consolida')
SAIDA = os.path.join(RAIZ, f'consolida-guia-de-semiologia-{datetime.date.today():%Y-%m-%d}.pdf')
PAPEL_C = np.array([251, 250, 247])

# Só a parte desenhada das figuras (rótulos, setas, esquemas). Azul, amarelo e vermelho de anatomia ficam: a legenda conta com eles.
CORES = {
    '#0F4C5C': '#150E09', '#5C3C2A': '#2B2620', '#B93526': '#C23B22', '#93261A': '#C23B22', '#FF6B5B': '#F5730E', '#E4553F': '#F5730E',
    '#1C7A4A': '#2F7A36', '#1D7F52': '#2F7A36', '#17724A': '#2F7A36', '#0F6B45': '#2F7A36', '#2BB673': '#44A04B',
    '#FFC93C': '#E3B916', '#4A5A60': '#655C56', '#5C6B70': '#655C56', '#3E4A50': '#655C56', '#5F6C73': '#655C56', '#3E7584': '#655C56',
    '#F6F1E7': '#F3EDE9', '#E3EFF1': '#F3EDE9', '#E8F1F2': '#F3EDE9', '#E3DCCB': '#D1C9C4', '#D9DEDF': '#D1C9C4', '#D5DDDF': '#D1C9C4',
    '#B9C7CB': '#B4A8A0', '#BFD6DB': '#D1C9C4', '#FFFBF7': '#FBFAF7', '#1D2B30': '#150E09', '#24323A': '#150E09',
}


def figura(orig):
    dest = os.path.join(OBRA, 'gerado/fig', os.path.basename(orig))
    marca = f'<!-- c4 {NITIDEZ} {QUALIDADE} {os.path.getmtime(orig):.0f} -->'
    if os.path.exists(dest) and marca in open(dest, encoding='utf-8').read()[-90:]:
        return
    fotos = []

    def foto(m):
        im = Image.open(io.BytesIO(base64.b64decode(m.group(3))))
        w = min(im.width, round(float(m.group(1)) * NITIDEZ))
        im = im.convert('RGB').resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
        a = np.asarray(im).astype(np.float32)
        k = np.clip((8 - np.abs(a - PAPEL).max(-1, keepdims=True)) / 5, 0, 1)
        a = a * (PAPEL_C / PAPEL)  # o papel da pintura vira o papel desta edição
        b = io.BytesIO()
        Image.fromarray(np.clip(np.round(a + (PAPEL_C - a) * k), 0, 255).astype(np.uint8)).save(b, 'JPEG', quality=QUALIDADE, optimize=True)
        fotos.append(base64.b64encode(b.getvalue()).decode())
        return f'width="{m.group(1)}" height="{m.group(2)}" href="@@{len(fotos) - 1}@@"'

    s = open(orig, encoding='utf-8').read()
    s = re.sub(r'xlink:href="data:image/[^"]*"\s*', '', s)
    s = re.sub(r'width="([\d.]+)" height="([\d.]+)" href="data:image/\w+;base64,([^"]+)"', foto, s)
    s = re.sub(r'#[0-9A-Fa-f]{6}\b', lambda m: CORES.get(m.group(0).upper(), m.group(0)), s)
    s = re.sub(r'@@(\d+)@@', lambda m: 'data:image/jpeg;base64,' + fotos[int(m.group(1))], s)
    open(dest, 'w', encoding='utf-8').write(s + marca)


# laranja-esc é o laranja escuro do logo ("ESTUDOS"), um tom abaixo para passar no contraste em letra pequena
VALORES = {
    'petroleo': '150E09', 'petroleo-cl': 'F3EDE9', 'tinta': '150E09', 'creme': 'F3EDE9', 'papel': 'FBFAF7', 'verde': '44A04B', 'verde-esc': '2F7A36',
    'verde-cl': 'F0F7F0', 'coral': 'D01840', 'coral-esc': 'D01840', 'coral-cl': 'FDF1F4', 'amarelo': 'E3B916', 'amarelo-esc': '6B5600',
    'amarelo-cl': 'FDF8E6', 'cinza': '655C56', 'linha': 'D1C9C4', 'papel-da-prancha': 'FBFAF7',
}
SOLTAS = {'#9DB4BA': '#B4A8A0', '#2C3A40': '#150E09', '#CFE0E3': '#D6CFC9', '#F5F8F8': '#F8F5F2', '#42525A': '#655C56', '#0B3B48': '#150E09'}

CAPA = '''#let capa(volume: none, capitulos: none) = page(margin: 0pt, fill: papel, header: none, footer: none, background: none, {
  place(top + center, dy: 9.35cm, image("gerado/fig/abertura-04.svg", height: 14.2cm))
  place(top + left, block(width: 100%, height: 9cm, fill: tinta))
  place(top + left, dy: 9cm, block(width: 100%, height: 3pt, fill: laranja))
  place(top + left, dx: 1.7cm, dy: 1.3cm, image("marca/logo-escuro.png", height: 1.15cm))
  place(top + left, dx: 1.7cm, dy: 3.3cm, block(width: 14cm, {
    set par(leading: .2em, justify: false)
    text(font: "Anton", size: 56pt, fill: white, hyphenate: false)[GUIA DE \\ #text(fill: laranja)[SEMIOLOGIA]]
  }))
  place(top + left, dx: 1.7cm, dy: 7.75cm, text(font: "Nunito", size: 14pt, weight: 700, fill: rgb("#D6CFC9"))[Da queixa ao diagnóstico.])
})

'''


# o Dino é da Diagno: nesta edição a fala de abertura fica só na caixa, na largura toda
FALA = '''#let dino(pose, titulo, corpo) = block(width: 100%, above: 1.1em, below: 1.7em, breakable: false, fill: creme, radius: 9pt, inset: (x: 14pt, y: 11pt), {
  set text(font: "Nunito", size: 10.2pt, weight: 600, fill: tinta, hyphenate: false)
  set par(justify: false, leading: .62em, spacing: .6em)
  block(above: 0pt, below: 5pt, text(weight: 900, size: 12.4pt, fill: petroleo, titulo))
  corpo
})

'''


def troca(s, de, para, n=1):
    assert s.count(de) >= 1 and (n is None or s.count(de) == n), (s.count(de), de[:90])
    return s.replace(de, para)


def modelo(s):
    for k, v in VALORES.items():
        s, n = re.subn(rf'(?m)^#let {k} = rgb\("#\w+"\)', f'#let {k} = rgb("#{v}")', s)
        assert n == 1, k
    for a, b in SOLTAS.items():
        s = troca(s, a, b, None)
    s = re.sub(r'(titulo: "[^"]+", cor: )(rgb\("#\w+"\)|petroleo)', r'\1laranja-esc', s)
    s = troca(s, '#let fonte-ui', '#let laranja = rgb("#F5730E")\n#let laranja-esc = rgb("#B85206")\n#let fonte-ui')
    # o destaque vira laranja; o vermelho fica só onde é erro ou perigo, e o amarelo onde é atenção
    linhas = []
    for lin in s.split('\n'):
        if not (re.match(r'#let (coral|alarme|pegadinha|must|amarelo)|  (erro|aceitavel):', lin) or 'Não pode esperar' in lin or 'icone("siren"' in lin):
            lin = re.sub(r'(?<!-)\bcoral-esc\b', 'laranja-esc', lin)
            lin = re.sub(r'(?<!-)\b(coral|amarelo)\b(?!-)', 'laranja', lin)
        linhas.append(lin)
    s = '\n'.join(linhas)
    a = s.index('#let capa(')
    s = s[:a] + CAPA + s[s.index('/// Lista do que ainda', a):]
    a = s.index('#let dino(')
    s = s[:a] + FALA + s[s.index('#let fazer(', a):]
    s = troca(s, '"Dica do Dino"', '"Dica"')
    s = troca(s, 'grid(columns: (1fr, 1.5cm), align: (left + horizon, right + bottom), {', '{')
    s = troca(s, '  }, image("dino/dino-" + t.pose + ".png", height: 1.5cm)))', '  })')
    return troca(s, 'author: "Diagno"', 'author: "Consolida Estudos"')


def texto(s):
    s = s.replace('Dica do Dino', 'Dica').replace('Em coral, o lugar', 'Em vermelho, o lugar')
    return s.replace('\\ Diagno. O personagem Dino pertence à Diagno.', '\\ Consolida Estudos.').replace('Fontes Nunito e Source Serif 4 (', 'Fontes Nunito, Source Serif 4 e Anton (')


def main():
    for d in ('gerado/fig', 'capitulos'):
        os.makedirs(os.path.join(OBRA, d), exist_ok=True)
    for d in ('icones', 'marca'):
        shutil.copytree(os.path.join(AQUI, d), os.path.join(OBRA, d), dirs_exist_ok=True)
    for f in glob.glob(os.path.join(AQUI, 'gerado/*.json')):
        shutil.copy(f, os.path.join(OBRA, 'gerado'))
    figs = glob.glob(os.path.join(AQUI, 'figuras/*.svg'))
    proprias = {os.path.basename(f) for f in figs}
    figs += [f for f in glob.glob(os.path.join(AQUI, 'gerado/fig/*.svg')) if os.path.basename(f) not in proprias]
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(figura, figs, chunksize=8))
    for f in ['modelo.typ', 'livro.typ', 'abertura.typ', 'casos.typ'] + [f'capitulos/{os.path.basename(x)}' for x in glob.glob(os.path.join(AQUI, 'capitulos/*.typ'))]:
        s = open(os.path.join(AQUI, f), encoding='utf-8').read()
        open(os.path.join(OBRA, f), 'w', encoding='utf-8').write((modelo if f == 'modelo.typ' else texto)(s))
    ent, fontes = os.path.join(OBRA, 'livro.typ'), [os.path.join(AQUI, 'marca/fontes'), os.path.join(AQUI, 'fontes')]
    typst.compile(ent, output=SAIDA, root=OBRA, font_paths=fontes, ignore_system_fonts=True)
    enxugar(SAIDA)
    print('gerado', SAIDA)
    if '--png' in sys.argv:
        pasta = os.path.join(AQUI, 'gerado', 'consolida-png')
        shutil.rmtree(pasta, ignore_errors=True)
        os.makedirs(pasta)
        typst.compile(ent, output=pasta + '/p{0p}.png', root=OBRA, font_paths=fontes, ignore_system_fonts=True, format='png', ppi=float(os.environ.get('PPI', 60)))


if __name__ == '__main__':
    main()
