"""Álbum das 214 imagens do roteiro, numeradas de 1 a 214, para o autor comentar pelo número.

Uso: python3 livro/album214.py
Saída: Diagno-Album-das-214-imagens.pdf, na raiz. As prontas aparecem desenhadas; as
que ainda faltam aparecem com a cena que vai ser desenhada. Requer typst, pypdf e pillow.
Uma imagem está pronta quando existe livro/figuras/<id>.svg ou quando livro/imagens/feitas.json
aponta para uma figura que o livro já usa.
"""
import base64, io, json, os, re

import typst
from PIL import Image
from pypdf import PdfReader

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SAIDA = os.path.join(RAIZ, 'Diagno-Album-das-214-imagens.pdf')
GER = os.path.join(AQUI, 'gerado', 'album214')
FIG = os.path.join(AQUI, 'figuras')


def leve(slug, densidade, sufixo, q=80):
    """copia a figura com as pinturas em resolução menor, para o PDF abrir bem no celular"""
    orig, dest = os.path.join(FIG, slug + '.svg'), os.path.join(GER, f'{slug}{sufixo}.svg')
    if os.path.exists(dest) and os.path.getmtime(dest) > os.path.getmtime(orig):
        return dest

    def troca(m):
        larg = float(m.group(1))
        im = Image.open(io.BytesIO(base64.b64decode(m.group(3))))
        w = min(im.width, int(larg * densidade))
        im = im.convert('RGB').resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=q, optimize=True)
        return f'width="{m.group(1)}" height="{m.group(2)}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"'

    s = open(orig, encoding='utf-8').read()
    s = re.sub(r'xlink:href="data:image/[^"]*"\s*', '', s)
    s = re.sub(r'width="([\d.]+)" height="([\d.]+)" href="data:image/\w+;base64,([^"]+)"', troca, s)
    open(dest, 'w', encoding='utf-8').write(s)
    return dest


def limpo(t):
    return re.sub(r'([#$*_@\\<>\[\]`~])', r'\\\1', t)


def cena(p):
    out = []
    for lin in p.split('\n'):
        out.append('- ' + limpo(lin[2:]) if lin.startswith('- ') else limpo(lin) + '\n')
    return '\n'.join(out)


MODELO = '''#import "../../modelo.typ": *
#set document(title: "Álbum das 214 imagens: Guia de Semiologia", author: "Diagno")
#set text(font: "Nunito", size: 10.5pt, fill: rgb("#24323A"), lang: "pt", region: "br", hyphenate: false)
#set page(width: 17cm, height: auto, margin: (x: 1cm, top: 1cm, bottom: .8cm), fill: papel)
#let selo(n, t: 19pt, w: 40pt, c: petroleo) = box(baseline: 30%, fill: c, radius: 5pt, inset: (x: 4pt, y: 4pt), width: w, align(center, text(size: t, weight: 900, fill: white, str(n))))
#let foto(arq, w, h: auto) = {
  if read(arq).contains("data:image/") { image(arq, width: w) } else { block(fill: white, stroke: .6pt + linha, radius: 4pt, inset: w * .03, width: w, image(arq, width: 100%)) }
}
#let cabeca(n, tit, onde) = grid(columns: (auto, 1fr), column-gutter: 10pt, align: horizon, [#selo(n)<f>#label("f" + str(n))], [#text(weight: 900, size: 13pt, fill: petroleo, tit)\\ #text(size: 9pt, fill: cinza, onde)])
#let pronta(n, tit, onde, arq) = { cabeca(n, tit, onde); v(8pt); foto(arq, 100%); pagebreak(weak: true) }
#let falta(n, tit, onde, corpo) = { cabeca(n, tit, onde); v(8pt); block(fill: creme, radius: 6pt, inset: 12pt, width: 100%, { text(weight: 900, size: 9pt, fill: rgb("#B93526"), "AINDA EM DESENHO"); parbreak(); set text(size: 9.6pt); corpo }); pagebreak(weak: true) }
'''


def main():
    os.makedirs(GER, exist_ok=True)
    dados = json.load(open(os.path.join(AQUI, 'gerado', 'imagens', 'dados.json'), encoding='utf-8'))
    feitas = json.load(open(os.path.join(AQUI, 'imagens', 'feitas.json'), encoding='utf-8'))
    figs, prontas = dados['figuras'], {}
    for i, f in enumerate(figs, 1):
        slug = f['id'] if os.path.exists(os.path.join(FIG, f['id'] + '.svg')) else feitas.get(str(i))
        if slug:
            prontas[i] = slug
    partes = {}
    for i, f in enumerate(figs, 1):
        partes.setdefault(f['parte'], []).append(i)
    nomes = dict(dados['partes'])
    t = [MODELO, f'#text(size: 24pt, weight: 900, fill: petroleo)[Álbum das {len(figs)} imagens]\n\n#text(size: 12pt)[Guia de Semiologia: da queixa ao diagnóstico]\n#v(6pt)\n',
         '#block(fill: creme, radius: 6pt, inset: 12pt, width: 100%)[*Como comentar:* diga o número da imagem e o que mudar. Por exemplo: “Imagem 43: a mão está baixa demais”. '
         f'Toque em uma miniatura para ir até ela. ' + (f'\n\n*Prontas: {len(prontas)}. Ainda em desenho: {len(figs) - len(prontas)}*. As que faltam já trazem a cena que vou desenhar, para você ajustar antes.' if len(prontas) < len(figs) else '') + ']\n#v(4pt)\n']
    for p, ns in partes.items():
        t.append(f'#text(size: 13pt, weight: 900, fill: petroleo)[{limpo(nomes[p])}]\n#grid(columns: 6, column-gutter: 6pt, row-gutter: 7pt,\n')
        for n in ns:
            f = figs[n - 1]
            if n in prontas:
                leve(prontas[n], .42, '-mini', 74)
                mio = f'image("{prontas[n]}-mini.svg", width: 100%, height: 50pt, fit: "contain")'
            else:
                mio = 'text(size: 7pt, weight: 800, fill: rgb("#B93526"))[em desenho]'
            t.append(f'  link(label("f{n}"), block(width: 100%, breakable: false)[#block(height: 52pt, width: 100%, clip: true, radius: 4pt, stroke: .5pt + linha, fill: papel, align(center + horizon, {mio}))#v(-6pt)#grid(columns: (auto, 1fr), column-gutter: 4pt, align: horizon, selo({n}, t: 8pt, w: 20pt), text(size: 6.2pt, fill: cinza)[{limpo(f["t"])}])]),\n')
        t.append(')\n#v(6pt)\n')
    t.append('#pagebreak()\n')
    for i, f in enumerate(figs, 1):
        tit = json.dumps(f['t'], ensure_ascii=False)
        onde = json.dumps(f['cap'], ensure_ascii=False)
        if i in prontas:
            leve(prontas[i], 1.95, '-tela')
            t.append(f'#pronta({i}, {tit}, {onde}, "{prontas[i]}-tela.svg")\n')
        else:
            t.append(f'#falta({i}, {tit}, {onde})[{cena(f["p"])}]\n')
    ger = os.path.join(GER, '_album.typ')
    open(ger, 'w', encoding='utf-8').write(''.join(t))
    typst.compile(ger, output=SAIDA, root=AQUI, font_paths=[os.path.join(AQUI, 'fontes')], ignore_system_fonts=True)
    print(f'{len(prontas)} prontas de {len(figs)}, {len(PdfReader(SAIDA).pages)} páginas, {os.path.getsize(SAIDA) / 1e6:.1f} MB: {SAIDA}')


if __name__ == '__main__':
    main()
