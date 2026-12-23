"""Álbum numerado das figuras do livro, para o autor comentar pelo número.

Uso: python3 livro/album.py   (depois de python3 livro/montar.py)
Saída: Diagno-Album-das-figuras.pdf, na raiz. Uma figura por página, na ordem do
livro, com o capítulo, a página no livro e a legenda. Requer typst e pypdf.
"""
import glob, os, re
from concurrent.futures import ProcessPoolExecutor

import typst
from pypdf import PdfReader

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
LIVRO = os.path.join(RAIZ, 'Diagno-Guia-de-Semiologia.pdf')
SAIDA = os.path.join(RAIZ, 'Diagno-Album-das-figuras.pdf')
so_letras = lambda t: re.sub(r'\W', '', t.lower())


def figuras():
    """(slug, número do capítulo ou 0, título, legenda em Typst), na ordem do livro"""
    for arq in [os.path.join(AQUI, 'abertura.typ'), *sorted(glob.glob(os.path.join(AQUI, 'capitulos', '*.typ')))]:
        s = open(arq, encoding='utf-8').read()
        cap = re.search(r'#capitulo\("([^"]+)"', s)
        num = int(os.path.basename(arq)[:2]) if cap else 0
        for m in re.finditer(r'#figura\("([\w-]+)"[^\[]*\[', s):
            i = j = m.end()
            fundo = 1
            while fundo:
                fundo += {'[': 1, ']': -1}.get(s[j], 0)
                j += 1
            yield m.group(1), num, cap.group(1) if cap else 'Antes de começar', s[i:j - 1]


def le(faixa):
    r = PdfReader(LIVRO)
    return [so_letras(r.pages[i].extract_text() or '') for i in range(*faixa)]


def paginas(figs):
    n = len(PdfReader(LIVRO).pages)
    passo = -(-n // 4)
    with ProcessPoolExecutor(4) as ex:
        texto = [t for parte in ex.map(le, [(a, min(n, a + passo)) for a in range(0, n, passo)]) for t in parte]
    for slug, _, _, leg in figs:
        chave = so_letras(re.sub(r'\("[^"]*"\)', '', re.sub(r'#(conferir|ver)\b', '', leg)))[:38]
        achou = [i + 1 for i, t in enumerate(texto) if chave in t]
        assert len(achou) == 1, (slug, achou)
        yield achou[0]


MODELO = '''#import "../modelo.typ": *
#set document(title: "Álbum das figuras: Guia de Semiologia", author: "Diagno")
#set text(font: "Nunito", size: 10.5pt, fill: rgb("#24323A"), lang: "pt", region: "br", hyphenate: false)
#set page(width: 17cm, height: auto, margin: (x: 1cm, top: 1cm, bottom: .8cm), fill: papel)
#let selo(n, t: 19pt, w: 34pt) = box(baseline: 30%, fill: petroleo, radius: 5pt, inset: (x: 5pt, y: 4pt), width: w, align(center, text(size: t, weight: 900, fill: white, str(n))))
#let foto(slug, w) = {
  let arq = "fig/" + slug + ".svg"
  if read(arq).contains("data:image/") { image(arq, width: w) } else { block(fill: white, stroke: .6pt + linha, radius: 4pt, inset: w * .03, width: w, image(arq, width: 100%)) }
}
#let pagina(n, onde, pag, slug, legenda) = {
  grid(columns: (auto, 1fr), column-gutter: 10pt, align: horizon, [#selo(n)<f>#label("f" + str(n))], [
    #text(weight: 800, size: 12pt, fill: petroleo, onde) #h(1fr) #text(size: 9pt, fill: cinza)[página #pag do livro]])
  v(8pt)
  foto(slug, 100%)
  v(2pt)
  block(width: 100%, { set text(size: 10pt, fill: cinza); legenda })
  pagebreak(weak: true)
}
'''


def main():
    figs = list(figuras())
    pags = list(paginas(figs))
    t = [MODELO]
    t.append('#text(size: 24pt, weight: 900, fill: petroleo)[Álbum das %d figuras]\n\n' % len(figs))
    t.append('#text(size: 12pt)[Guia de Semiologia: da queixa ao diagnóstico]\n#v(6pt)\n')
    t.append('#block(fill: creme, radius: 6pt, inset: 12pt, width: 100%)[*Como comentar:* diga o número da figura e o que mudar. '
             'Por exemplo: “Figura 15: o traço 7 está fora do lugar”. Toque em uma miniatura para ir até ela.]\n#v(4pt)\n')
    t.append('#grid(columns: 4, column-gutter: 8pt, row-gutter: 12pt,\n')
    for n, (slug, num, titulo, _) in enumerate(figs, 1):
        nome = f'Cap. {num}: {titulo}' if num else titulo
        t.append(f'  link(label("f{n}"), block(width: 100%, breakable: false)[#block(height: 78pt, width: 100%, clip: true, radius: 4pt, stroke: .5pt + linha, fill: papel, align(center + horizon, '
                 f'image("fig/{slug}.svg", width: 100%, height: 74pt, fit: "contain")))#v(-5pt)#grid(columns: (auto, 1fr), column-gutter: 5pt, align: horizon, selo({n}, t: 9pt, w: 19pt), text(size: 7.4pt, fill: cinza)[{nome}])]),\n')
    t.append(')\n#pagebreak()\n')
    for n, ((slug, num, titulo, leg), pag) in enumerate(zip(figs, pags), 1):
        nome = f'Capítulo {num}: {titulo}' if num else titulo
        t.append(f'#pagina({n}, "{nome}", {pag}, "{slug}")[{leg}]\n')
    ger = os.path.join(AQUI, 'gerado', '_album.typ')
    open(ger, 'w', encoding='utf-8').write(''.join(t))
    typst.compile(ger, output=SAIDA, root=AQUI, font_paths=[os.path.join(AQUI, 'fontes')], ignore_system_fonts=True)
    print(f'{len(figs)} figuras, {len(PdfReader(SAIDA).pages)} páginas, {os.path.getsize(SAIDA) / 1e6:.1f} MB: {SAIDA}')


if __name__ == '__main__':
    main()
