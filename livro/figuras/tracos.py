"""Traços comuns das figuras do livro: cores da marca, texto, setas e bonecos.

Cada figura é uma função em `desenhar.py` que devolve o miolo do SVG.
Rodar `python3 livro/figuras/desenhar.py` refaz todos os arquivos `.svg`.
"""
import math
import re

PET, PET2, PETC, PETCC = '#0F4C5C', '#3E7584', '#BFD6DB', '#E3EFF1'
CREME, AREIA, OSSO = '#F6F1E7', '#E7DCC6', '#EADBC0'
VERDE, VERDEC = '#2BB673', '#D3F0E1'
CORAL, CORALE, CORALC = '#FF6B5B', '#B93526', '#FFE0DB'
AMAR, AMARC = '#FFC93C', '#FFF0C4'
AZUL, AZULC = '#3F6FD8', '#DBE5FA'
CINZA, CINZAC = '#5C6B70', '#D9DEDF'
PELE, PELEC = '#E9C7AE', '#F6E3D6'
BRANCO = '#FFFFFF'


FIG = {}


def fig(nome, w, h):
    """Registra a figura `nome`, de `w` por `h` unidades."""
    def deco(f):
        FIG[nome] = (w, h, f)
        return f
    return deco


def svg(w, h, miolo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'fill="none" stroke-linecap="round" stroke-linejoin="round">\n{miolo}\n</svg>\n')


def mai(t):
    """Todo rótulo começa com maiúscula. Um `~` na frente marca a linha que continua a de cima; letras soltas (a, b, x′) ficam como são."""
    if t.startswith('~'):
        return t[1:]
    m = re.match(r'(\d+\. )?(\S+)', t)
    if not m or len(t.strip()) <= 2 or m.group(2) in ('mmHg', 'mm', 'cm'):
        return t
    i = m.start(2)
    return t[:i] + t[i].upper() + t[i + 1:]


def txt(x, y, s, t=17, cor=PET, peso=600, a='middle', it=False):
    """Texto; `s` pode ser lista (uma linha por item: da segunda em diante, a linha continua a de cima)."""
    linhas = [mai(s[0]), *(l.removeprefix('~') for l in s[1:])] if isinstance(s, (list, tuple)) else [mai(s)]
    est = ' font-style="italic"' if it else ''
    return ''.join(
        f'<text x="{x}" y="{y + i * t * 1.22:.1f}" font-family="Nunito" font-size="{t}" font-weight="{peso}" '
        f'fill="{cor}" stroke="none" text-anchor="{a}"{est}>{l}</text>' for i, l in enumerate(linhas))


def lin(x1, y1, x2, y2, cor=PET, e=2.5, tr=None):
    d = f' stroke-dasharray="{tr}"' if tr else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{cor}" stroke-width="{e}"{d}/>'


def cam(d, cor=PET, e=2.5, f='none', tr=None, op=None):
    t = f' stroke-dasharray="{tr}"' if tr else ''
    o = f' opacity="{op}"' if op else ''
    s = f'stroke="{cor}" stroke-width="{e}"' if cor else 'stroke="none"'
    return f'<path d="{d}" {s} fill="{f}"{t}{o}/>'


def ret(x, y, w, h, f=CREME, cor=None, e=2, r=8):
    s = f'stroke="{cor}" stroke-width="{e}"' if cor else 'stroke="none"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {s}/>'


def cir(x, y, r, f='none', cor=PET, e=2.5, tr=None):
    t = f' stroke-dasharray="{tr}"' if tr else ''
    s = f'stroke="{cor}" stroke-width="{e}"' if cor else 'stroke="none"'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {s}{t}/>'


def eli(x, y, rx, ry, f='none', cor=PET, e=2.5, g=0):
    s = f'stroke="{cor}" stroke-width="{e}"' if cor else 'stroke="none"'
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {s} transform="rotate({g} {x} {y})"/>'


def ponta(x, y, ang, cor=PET, t=11):
    """Ponta de seta cheia em (x, y), apontando para `ang` graus."""
    a = math.radians(ang)
    p = [(x, y)] + [(x - t * math.cos(a + s * 0.45), y - t * math.sin(a + s * 0.45)) for s in (1, -1)]
    return '<polygon points="' + ' '.join(f'{u:.1f},{v:.1f}' for u, v in p) + f'" fill="{cor}" stroke="{cor}" stroke-width="1.5"/>'


def seta(x1, y1, x2, y2, cor=PET, e=3, t=11, tr=None):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1)); a = math.radians(ang)
    return lin(x1, y1, round(x2 - t * .7 * math.cos(a), 1), round(y2 - t * .7 * math.sin(a), 1), cor, e, tr) + ponta(x2, y2, ang, cor, t)


def curva(d, x, y, ang, cor=PET, e=3, t=11, tr=None):
    """Caminho livre que termina em ponta de seta."""
    return cam(d, cor, e, tr=tr) + ponta(x, y, ang, cor, t)


def num(x, y, n, f=PET, cor=BRANCO, r=13, t=16):
    return cir(x, y, r, f, None) + txt(x, y + t * .36, str(n), t, cor, 800)


def chip(x, y, s, f=PETCC, cor=PET, t=15, pad=10, peso=700):
    """Etiqueta arredondada centrada em x."""
    w = len(s) * t * .56 + 2 * pad
    return ret(round(x - w / 2, 1), y, round(w, 1), t * 1.75, f, None, r=t * .87) + txt(x, y + t * 1.22, s, t, cor, peso)


def membro(pts, cor=PET, e=16):
    """Membro grosso de boneco: linha com cantos redondos."""
    return cam('M' + ' L'.join(f'{x} {y}' for x, y in pts), cor, e)


def recorte(x, y, w, h, r, miolo, _n=[0]):
    """Desenha `miolo` só dentro de um retângulo de cantos redondos."""
    _n[0] += 1
    i = f'rec{_n[0]}-{x}-{y}'
    return (f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
            f'<g clip-path="url(#{i})">{miolo}</g>')


def linha(pts, cor=PET, e=3.5, f='none', tr=None, op=None):
    """Linha pelos pontos, sem suavizar (as curvas já vêm amostradas)."""
    return cam('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), cor, e, f, tr, op)


def area(pts, base, f, op=None):
    """Área entre a linha e a altura `base`."""
    return cam('M' + f'{pts[0][0]:.1f} {base} L' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f' L{pts[-1][0]:.1f} {base} Z', None, 0, f, op=op)


def amostra(f, a, b, n=200):
    """Pontos (x, f(x)) de a até b."""
    return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
