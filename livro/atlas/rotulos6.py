"""Rótulos do lote 5: via da visão e pupilas, campo visual por confrontação e pulso venoso jugular."""
import sys, json
from placa import *
from rotulos5 import pts, _cab, PL
G = np.array; AM = '#B07A00'


def suave(q, n=60):
    from scipy.interpolate import CubicSpline
    q = np.array(q, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; return [tuple(a) for a in CubicSpline(t, q)(np.linspace(0, t[-1], n))]


def fio(p, q, c, esp=3., cab=10):
    q = suave(q); p.seta(q, CREME, esp + 2.6, cab=cab + 2) if cab else p.traco(q, CREME, esp + 2.6); p.seta(q, c, esp, cab=cab) if cab else p.traco(q, c, esp)


def pupilas():
    w = 324; h = w * 960 / 900; X = 346; w2 = 680 - X; p = Placa(680, 392, 'pares-cranianos-i-a-vi-2'); p.titulo(0, 14, w, 'Via da pupila', PET, 'vista de cima'); g_ = p.prancha('visual', 0, 32, w, corte=(0, 0, 1, .985)); g = lambda x, y, z=1537: g_([x, y, z]); k = pts('visual')
    e = g(30, -166); p.livre(f'<path d="M{e[0] - 15:.1f} 32 L{e[0] + 15:.1f} 32 L{e[0] + 7:.1f} {e[1] + 2:.1f} L{e[0] - 7:.1f} {e[1] + 2:.1f} Z" fill="#FFD84D" fill-opacity=".62"/>'); p.texto(e[0] - 21, 50, 'luz', 15.4, AM, 900, 'end')
    fio(p, [g(28.5, -140), g(22, -130), g(14.5, -121), g(6.5, -110.5), g(1.5, -106)], AZUL, 3., 0); [fio(p, [g(1.5, -106), g(s * 9, -102.5), g(s * 18.5, -94), g(s * 22, -84), g(s * 18.5, -75.5), g(s * 12, -72.6)], AZUL, 3., 10) for s in (1, -1)]
    [fio(p, [g(s * 2.6, -87), g(s * 7.4, -98), g(s * 13.4, -108), g(s * 17, -118), g(s * 20.5, -128), g(s * 24, -137)], VERDE, 3., 10) for s in (1, -1)]
    q = g(0, -131); p.linhas(q[0], q[1] - 9, ('nervo II', 'entra'), 14.6, AZUL, 900, 'middle'); q = g(56, -112); p.linhas(q[0], q[1], ('nervo III', 'sai, para', 'os dois'), 15.4, VERDE, 900)
    q = g(-35, -134); p.linhas(q[0], q[1], ('sem luz', 'neste olho,', 'e a pupila', 'fecha igual'), 13.6, NAN, 700); q = g(0, -66.); p.texto(q[0], q[1] + 17, 'mesencéfalo', 15.4, PET, 900, 'middle'); p.texto(q[0], q[1] + 33, 'soma e manda igual', 13.4, NAN, 700, 'middle')
    hi = w2 * 452 / 1360; y = 14
    for n, t, c, l, xl in (('luz', 'Luz no olho sadio', VERDE, 'as duas fecham', X + 208), ('troca', 'Troca: luz no olho doente', COR, 'as duas abrem', X + 126)):
        p.titulo(X, y, w2, t, c); p.imagem(PL + f'olhos-{n}.png', X, y + 28, w2, (0, 0, 1, 1)); p.texto(X + w2 * .739, y + 25, 'doente', 14, COR, 900, 'middle'); p.texto(xl, y + 28 + hi - 13, l, 16.4, c, 900, 'middle'); y += 206
    p.salva()


def jugular():
    """nível (na pessoa, com a régua na vertical) e desenho (a curva)"""
    w = 424; X = 446; w2 = 680 - X; p = Placa(680, 360, 'pulso-venoso-jugular-e-turgencia-1'); p.titulo(0, 14, w, 'O nível: quanto?', PET, 'cabeceira ajustada até ver o topo'); p.titulo(X, 14, w2, 'O desenho: como?')
    g = p.prancha('jug', 0, 30, w); k = pts('jug'); A = G(k['ang']); cm = lambda n, dx=0: g(A + G([dx, 0, 10. * n])); a = cm(0); t = g(G([k['topo'][0], 0, A[2] + 20]))
    # régua na vertical, do ângulo esternal para cima
    p.traco([cm(0), cm(4.6)], CREME, 6.4); p.traco([cm(0), cm(4.6)], PET, 2.6); [p.traco([(a[0] - 5.5, cm(n)[1]), (a[0] + 5.5, cm(n)[1])], PET, 1.9) for n in range(5)]
    for n, c, x in ((2, AZUL, t[0] - 3), (3, COR, t[0] - 44)): y = cm(n)[1]; p.traco([(a[0] - 7, y), (x, y)], CREME, 4.4); p.traco([(a[0] - 7, y), (x, y)], c, 2.1, '5 4')
    p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="5" fill="#FFC93C" stroke="{PET}" stroke-width="1.8"/>'); xl = a[0] + 17
    p.texto(xl, a[1] - 3.4, 'ângulo esternal', 13.2, PET, 900); p.texto(xl, cm(2)[1] - 6, 'topo: 2 cm', 13.2, AZUL, 900); p.texto(xl, cm(3)[1] - 15, 'limite: 3 cm', 13.2, COR, 900)
    for n, c, y in ((2, AZUL, cm(2)[1] - 10.5), (3, COR, cm(3)[1] - 19.5)): p.traco([(a[0] + 7, cm(n)[1]), (xl - 2, y)], c, 1.2)
    p.linhas(a[0] + 4, cm(4.6)[1] - 36, ('na vertical,', '1 cm por risco'), 12.6, CINZA, 700, 'middle', 1.1); p.linhas(w - 2, 60, ('Mais de 3 cm:', 'pressão venosa alta'), 17.4, COR, 900, 'end', 1.16)
    # o que está por dentro
    v = g(.5 * (G(k['topo']) + G(k['vcs'])) + G([0, 0, -2])); p.chamada(182, 306, ('veia jugular', 'interna direita'), v, 'start', AZUL, 13.4, 900, saida=(232, 292), halo=True); q = g(k['atrio']); p.linhas(q[0] + 36, q[1] + 24, ('átrio', 'direito'), 13.4, COR, 900, halo=True)
    m = g(k['mus']); p.chamada(20, 226, ('músculo', 'esternocleido', 'mastóideo'), m, 'start', NAN, 12.4, 800, halo=True) if False else None
    # curva: ondas a, c e v; descidas x linha e y
    f = lambda x, y: (X + (x - 362) * w2 / 302, 34 + (y - 52) * 1.10); c = [f(*q) for q in json.load(open(PL + 'jug-curva.json'))]; b1, b2 = f(426.93, 0)[0], f(531.12, 0)[0]; base = f(0, 292)[1]
    p.livre(f'<rect x="{b1:.1f}" y="34" width="{b2 - b1:.1f}" height="{base - 34:.1f}" fill="#DCEBEE"/>'); d = ' L'.join(f'{x:.1f} {y:.1f}' for x, y in c); p.livre(f'<path d="M{c[0][0]:.1f} {base:.1f} L{d} L{c[-1][0]:.1f} {base:.1f} Z" fill="{AZUL}" fill-opacity=".16"/><path d="M{d}" stroke="{AZUL}" stroke-width="4.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    for n, x, y, co, tm in (('a', 401.3, 141, PET, 18), ('c', 449.6, 186, CINZA, 15), ('v', 559.8, 163, PET, 18), ('x′', 491.9, 285, COR, 18), ('y', 606.6, 249, COR, 18)): u = f(x, y); p.texto(u[0], u[1], n, tm, co, 900, 'middle')
    for x, y0, y1, ls, dx in ((491.9, 100, 251, ('afunda', 'mais'), 0), (606.6, 136, 212, ('afunda', 'pouco'), 6)): u = f(x, y0); p.seta([u, f(x, y1)], COR, 3., cab=9); p.linhas(u[0] + dx, u[1] - 21, ls, 14, COR, 900, 'middle', 1.12)
    p.traco([(X, base), (680, base)], '#9DB9BF', 1.6); [p.traco([(x, base - 11), (x, base + 11)], PET, e) for x, e in ((b1, 7.5), (b2, 4.2))]
    for x, n, co, tm, pe_ in ((b1, 'B1', PET, 14.6, 900), (b2, 'B2', PET, 14.6, 900), ((b1 + b2) / 2, 'sístole', CINZA, 13, 700)): p.texto(x, base + 28, n, tm, co, pe_, 'middle')
    p.salva()

def campo():
    """confrontação e o que cada falha diz sobre o lugar da lesão"""
    w = 680; p = Placa(680, 486, 'pares-cranianos-i-a-vi-1'); g = p.prancha('campo', 0, 0, w, corte=(0, 0, 1, .965)); k = pts('campo'); e, m = g(k['oe']), g(k['md']); mao = g(k['mao'])
    y = (e[1] + m[1]) / 2; [(p.traco([(a, y), (b, y)], CREME, 5.4), p.traco([(a, y), (b, y)], AZUL, 2.2, '6 5')) for a, b in ((e[0] + 12, mao[0] - 26), (mao[0] + 26, m[0] - 14))]
    p.linhas(e[0] + 20, y + 19, ('olha para o seu olho,', 'e não para a mão'), 13.4, AZUL, 900); p.texto(mao[0] + 36, 24, 'quantos dedos?', 16.4, VERDE, 900)
    p.chamada(2, 32, ('o paciente', 'tapa', 'um olho'), (e[0] - 45, y - 16), 'start', PET, 13.2, 900, corl=PET); c = g(k['me']); p.chamada(m[0] - 18, 46, ('você fecha o olho', 'que fica em frente'), (c[0] + 1, c[1] - 1), 'end', COR, 13.6, 900, corl=COR)
    ya = 272; p.seta([(g(k['oe'])[0] + 42, ya), (m[0] - 30, ya)], CINZA, 1.6, cab=7, duas=True); p.linhas((e[0] + m[0]) / 2 + 6, ya - 7, ('um braço de distância,',), 13.2, NAN, 800, 'middle'); p.texto((e[0] + m[0]) / 2 + 6, ya + 17, '~olhos na mesma altura', 13.2, NAN, 800, 'middle')
    # a via da visão e as três falhas
    Y = 330; v = p.prancha('visual-campo', 0, Y + 2, 166); q = pts('visual-campo'); f = lambda x, y_: v([x, y_, 1537]); p.disco(f(23, -132), '1', 8.6, COR, 1); p.disco(f(0, -105), '2', 8.6, OCRE, 1); p.disco(f(19.8, -90), '3', 8.6, VERDE, 1); p.linhas(83, Y + 15, ('visto', 'de cima'), 11.4, CINZA, 700, 'middle')
    R = 27.5; xs = (186, 356, 526)
    for x, n, co, t, ls in zip(xs, '123', (COR, OCRE, VERDE), ('Retina ou nervo', 'Quiasma: hipófise', 'Atrás do quiasma'), (('Falha monocular: um', 'olho só, e ela cruza', 'a linha do meio'), ('Hemianopsia bitemporal:', 'as metades de fora,', 'nos dois olhos'), ('Hemianopsia homônima:', 'a mesma metade,', 'nos dois olhos'))):
        p.titulo(x, Y + 12, 154, f'{n}. {t}', co, tam=14.4); cy = Y + 55
        for i in (0, 1):
            cx = x + 40 + i * 72; p.livre(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#FFFFFF"/>'); esc = '#3E4A50'
            if n == '1' and i == 0: p.livre(f'<path d="M{cx - 17} {cy - 3} C{cx - 17} {cy - 14} {cx - 8} {cy - 18} {cx + 1} {cy - 17} C{cx + 11} {cy - 16.5} {cx + 17} {cy - 8} {cx + 16} {cy + 2} C{cx + 15.5} {cy + 11} {cx + 8} {cy + 16} {cx - 2} {cy + 15.5} C{cx - 11} {cy + 15} {cx - 17} {cy + 7} {cx - 17} {cy - 3} Z" fill="{esc}"/>')
            if n == '2': s = -1 if i == 0 else 1; p.livre(f'<path d="M{cx} {cy - R} A{R} {R} 0 0 {1 if s > 0 else 0} {cx} {cy + R} Z" fill="{esc}"/>')
            if n == '3': p.livre(f'<path d="M{cx} {cy - R} A{R} {R} 0 0 1 {cx} {cy + R} Z" fill="{esc}"/>')
            p.livre(f'<path d="M{cx - R} {cy} H{cx + R}" stroke="#B9C7CB" stroke-width="1"/><path d="M{cx} {cy - R - 4} V{cy + R + 4}" stroke="{co}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{PET}" stroke-width="1.8"/>')
            p.texto(cx, cy + R + 14, ('olho E', 'olho D')[i], 11.4, CINZA, 800, 'middle')
        p.linhas(x + 1, cy + R + 33, ls, 13.2, NAN, 700)
    p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
