"""Rótulos do lote 2: cabeça e pescoço. Textos já revisados do livro."""
from placa import *
import sys, json
PL = '../pl/'
def pts(n): return json.load(open(PL + n + '-pts.json'))
def temperatura():
    p = Placa(680, 404, 'temperatura-e-frequencia-respiratoria-1'); g = p.prancha('temperatura', 0, 0, 364, corte=(.045, .015, .955, .985)); k = pts('temperatura')
    p.cheio((g(k['ponta'])[0] + 22, g(k['ponta'])[1] - 6), 1, 11, COR); f = lambda u, v: (364 * (u - .045) / .91, 364 * (v - .015) * 700 / (640 * .91))
    a = f(.565, .343); p.cheio((a[0] + 42, a[1] + 22), 2, 11, PET); p.traco([(a[0] + 31, a[1] + 16), (a[0] + 4, a[1] + 2)], PET, 1.2)
    a = f(.398, .27); p.cheio((a[0] - 44, a[1] + 14), 3, 11, PET); p.traco([(a[0] - 33, a[1] + 11), (a[0] - 3, a[1] + 1)], PET, 1.2)
    a = f(.52, .80); p.cheio(a, 4, 11, PET); p.seta([(a[0], a[1] + 15), (a[0], a[1] + 44)], PET, 2.2)
    x = 394; y = 40
    for n, t, v, ls, c in ((1, 'Axila', '35,5 a 37 °C', ('o padrão no Brasil; seque antes',), COR), (2, 'Boca', '36 a 37,4 °C', ('muda com comida, bebida e cigarro',), PET), (3, 'Ouvido', 'próxima da retal', ('rápido, mas é o que mais varia',), PET), (4, 'Reto', '36 a 37,5 °C', ('uns 0,5 °C acima da axila',), PET)):
        p.item(x, y, n, t, ls, c, tl=13); p.texto(678, y, v, 14, c, 900, 'end'); y += 90
        if n < 4: p.traco([(x, y - 38), (678, y - 38)], '#E2D8C6', 1.)
    p.salva()
def linfonodos():
    p = Placa(680, 470, 'linfonodos-1'); g = p.prancha('linfo-cabeca', 0, 0, 342, corte=(.03, .015, .97, .965)); w, h = 342, 342 * (760 * .95) / (700 * .94); f = lambda x, y: (342 * (x / 700 - .03) / .94, h * (y / 760 - .015) / .95)
    for n, a, d, c in ((1, (252, 366), (-46, 26), PET), (2, (380, 345), (52, -18), PET), (3, (478, 486), (18, 34), PET), (4, (300, 462), (-60, 12), PET), (5, (358, 561), (0, 40), COR)):
        q = f(*a); t = (q[0] + d[0], q[1] + d[1]); p.traco([q, t], CREME, 3.4, alfa=.85); p.traco([q, t], c, 1.2); p.cheio(t, n, 10.6, c)
    W = 176; X = 420; g = p.prancha('linfo-corpo', X, 0, W, corte=(.02, .012, .98, .985)); k = pts('linfo-corpo-R'); L = pts('linfo-corpo-L')
    for n, a, lado, c in ((6, k['axila'], -1, PET), (7, k['cotovelo'], -1, COR), (8, L['virilha'], 1, PET), (9, L['joelho'], 1, PET)):
        q = g(a); t = (X - 22, q[1] + (-16 if n == 6 else 0)) if lado < 0 else (X + W + 26, q[1]); p.traco([(q[0] + lado * 7, q[1]), t], CREME, 3.4, alfa=.85); p.traco([(q[0] + lado * 7, q[1]), t], c, 1.2); p.cheio(t, n, 10.6, c)
    y0 = 410; it = ((1, 'occipitais', PET), (2, 'antes e atrás da orelha', PET), (3, 'sob a mandíbula e o queixo', PET), (4, 'cervicais', PET), (5, 'supraclaviculares', COR), (6, 'axilares', PET), (7, 'epitrocleanos', COR), (8, 'inguinais', PET), (9, 'poplíteos (atrás do joelho)', PET))
    for i, (n, t, c) in enumerate(it): x = (2, 246, 450)[i // 3]; y = y0 + (i % 3) * 26; p.cheio((x + 9.4, y - 4.6), n, 9.4, c); p.texto(x + 25, y, t, 13.4, c, 800)
    p.salva()
for n in sys.argv[1:]: globals()[n]()
