"""Rótulos do lote 1 (parte 2). Textos já revisados do livro."""
from placa import *
import sys, json
PL = '../pl/'
def pts(n): return json.load(open(PL + n + '-pts.json'))
def antropometria():
    p = Placa(680, 420, 'antropometria-e-hidratacao-1'); k = json.load(open(PL + 'antropo-pontos.json')); h = 424; w = h * 420 / 1000; p.titulo(0, 14, 288, 'Altura'); g = p.prancha('antropo-perfil', 0, 28, w * .94, corte=(0, .02, 1, .985))
    par = k['par']
    for z in range(0, 1760, 50):
        a = g((0, par - 13, z)); m = z % 100 == 0; p.traco([(a[0] - (9 if m else 5.5), a[1]), (a[0] - 1.6, a[1])], PET, 1. if m else .6)
    x = 190
    for n, t, q in ((5, 'ombros', 'ombro'), (4, 'escápulas', 'escapula'), (3, 'glúteos', 'gluteo'), (2, 'panturrilhas', 'panturrilha'), (1, 'calcanhares', 'calcanhar')):
        z = {'ombro': 1392, 'escapula': 1262}.get(q, k[q][2]); a = g((0, par, z)); p.traco([(a[0] + 9, a[1]), (x - 5, a[1])], CREME, 3.4, alfa=.85); p.traco([(a[0] + 9, a[1]), (x - 5, a[1])], COR, 1.1, '4 3'); p.cheio(a, n, 9., COR); p.texto(x, a[1] + 4.6, t, 13.4, PET, 800)
    a = g((0, par - 250, k['topo'] + 13)); p.linhas(x, a[1] + 5, ['a régua toca o', 'topo da cabeça'], 13.4, PET, 800); p.traco([(a[0] + 12, a[1]), (x - 5, a[1])], PET, 1.)
    X = 312; W = 368; p.titulo(X, 14, W, 'Cintura'); q = pts('cintura') if False else json.load(open(PL + 'cintura-pts.json')); g = p.prancha('cintura', X, 30, W, corte=(.075, .035, .925, .93)); C = g((104, 0, 1019)); I = g((128, 0, 957)); mz = q['meio']; M = g((120, 0, mz)); xr = X + W - 6
    for a, t, y in ((C, 'última costela', -1), (I, 'crista ilíaca', 1)): p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="5.6" fill="#FFFFFF" stroke="{PET}" stroke-width="2.4"/>')
    p.texto(X + W / 2, g((0, 0, 1068))[1], 'última costela', 14, PET, 900, 'middle', halo=True); b = g((0, 0, 1068)); p.traco([(b[0] + largura('última costela', 14, 900) / 2 + 6, b[1] - 4), (C[0] - 6, C[1] - 4)], PET, 1.3)
    b = g((0, 0, 898)); p.texto(b[0], b[1], 'crista ilíaca', 14, PET, 900, 'middle', halo=True); p.traco([(b[0] + largura('crista ilíaca', 14, 900) / 2 + 6, b[1] - 5), (I[0] - 5, I[1] + 5)], PET, 1.3)
    b = g((0, 0, mz + 17)); p.texto(b[0], b[1], 'no meio, a fita', 15, COR, 900, 'middle', halo=True)
    u = g((0, 0, 962)); p.texto(u[0] + 14, u[1] + 6, 'umbigo: não serve', 12.8, PET, 700, halo=True); xs = g((-150, 0, 0))[0]
    p.seta([(xs, C[1]), (xs, g((0, 0, mz + 13))[1])], PET, 2., duas=True, cab=6.); p.seta([(xs, g((0, 0, mz - 13))[1]), (xs, I[1])], PET, 2., duas=True, cab=6.)
    for a in (C, I): p.traco([(xs - 5, a[1]), (a[0] - 200, a[1])], PET, .0)
    p.salva()
def palpacao_abdome():
    p = Placa(680, 494, 'palpacao-do-abdome-1'); g = p.prancha('palpfigado', 0, 0, 352, corte=(.075, .018, .925, .955)); x = 396; y = 30
    # caminho da mão: da fossa ilíaca até a borda do fígado, em degraus
    a, b = g((-86, 0, 948)), g((-86, 0, 1052)); p.traco([a, b], CREME, 5.4, alfa=.85); p.traco([a, b], PET, 2.4)
    for z in (966, 984, 1002, 1020, 1036): q = g((-86, 0, z)); p.traco([(q[0] - 7, q[1]), (q[0] + 7, q[1])], CREME, 4.4, alfa=.85); p.traco([(q[0] - 7, q[1]), (q[0] + 7, q[1])], PET, 2.)
    p.livre(f'<path d="M{b[0]:.1f} {b[1] - 6:.1f} l-7 12 h14 z" fill="{PET}"/>')
    # fígado aumentado: linha tracejada
    pts_ = [g((x_, 0, z)) for x_, z in ((-118, 1100), (-122, 1040), (-112, 984), (-86, 968), (-52, 990), (-14, 1022), (34, 1052), (66, 1074), (84, 1096))]
    d = 'M%.1f %.1f ' % pts_[0]
    for i in range(1, len(pts_) - 1): m = ((pts_[i][0] + pts_[i + 1][0]) / 2, (pts_[i][1] + pts_[i + 1][1]) / 2); d += 'Q%.1f %.1f %.1f %.1f ' % (*pts_[i], *m)
    d += 'L%.1f %.1f' % pts_[-1]; p.livre(f'<path d="{d}" fill="{COR}" fill-opacity=".10" stroke="{CREME}" stroke-width="4" stroke-opacity=".7"/><path d="{d}" fill="none" stroke="{COR}" stroke-width="2" stroke-dasharray="7 4.5" stroke-linecap="round"/>')
    t = g((52, 0, 1082)); p.texto(t[0], t[1], 'fígado normal', 14, NAN, 800, 'start', halo=True); t0 = g((20, 0, 1098)); p.traco([(t[0] - 4, t[1] - 5), t0], NAN, .9)
    t = g((24, 0, 1012)); p.texto(t[0], t[1], 'hepatomegalia', 14, COR, 900, 'start', halo=True); t0 = g((-6, 0, 1026)); p.traco([(t[0] - 4, t[1] - 5), t0], COR, 1.1)
    for n, t, ls, c, z in ((1, 'Comece bem embaixo', ('na fossa ilíaca direita, e não', 'colado no rebordo costal'), COR, 938), (2, 'Suba 1 a 2 cm', ('a cada respiração.', 'Na expiração, ajuste a mão'), PET, 993), (3, 'Espere a borda', ('na inspiração, ela desce.', 'Aprofunde e vá ao encontro'), VERDE, 1052)):
        p.item(x, y, n, t, ls, c, tl=13); y += 84
        q = g((-86, 0, z)); p.cheio((q[0] + (0 if n == 1 else 24), q[1] + (30 if n == 1 else 0 if n == 2 else -2)), n, 10.6, c)
    p.traco([(x, y - 14), (674, y - 14)], '#D9CDB8', 1.1); p.texto(x, y + 12, 'Por que tão baixo?', 14.8, COR, 900); p.linhas(x, y + 32, ['Quem começa em cima já pode', 'estar sobre o fígado, e nada sente.'], 13); p.salva()
def queixa():
    p = Placa(680, 452, 'da-queixa-ao-exame-1'); w = 170; h = 452; c = (.03, .012, .97, .988); g = p.prancha('queixa-f', 170, 0, w, corte=c); b = p.prancha('queixa-c', 340, 0, w, corte=c)
    f_ = lambda q: g((q[0], -100, q[1])); t_ = lambda q: b((q[0], 100, q[1]))
    E = ((1, 'Otalgia', ('ouvido normal? Veja', 'dentes, mandíbula', 'e garganta'), f_((-80, 1560)), 34), (3, 'Dor epigástrica', ('pode ser o coração:', 'faça o ECG'), f_((0, 1130)), 138), (5, 'Dor abdominal', ('no menino, examine', 'a bolsa escrotal'), f_((-52, 905)), 242), (6, 'Gonalgia', ('joelho normal? Gire o', 'quadril antes de pedir', 'exame'), f_((-88, 505)), 346))
    D = ((2, 'Omalgia', ('ombro que se move bem?', 'Pense em coração', 'e abdome'), t_((-150, 1395)), 62), (4, 'Lombalgia', ('pense em rim,', 'pâncreas e aorta'), t_((-52, 1085)), 178), (7, 'Claudicação', ('a panturrilha dói ao', 'andar: artéria', 'ou coluna'), t_((-88, 350)), 338))
    for n, t, ls, q, y in E:
        p.traco([(163, y - 5), (q[0] - 11, q[1])], CREME, 3.2, alfa=.8); p.traco([(163, y - 5), (q[0] - 11, q[1])], COR, 1.1); p.texto(158, y, t, 13.4, COR, 900, 'end'); p.linhas(158, y + 17, ls, 12.8, NAN, 600, 'end'); p.cheio(q, n, 10.4, COR)
    for n, t, ls, q, y in D:
        p.traco([(508, y - 5), (q[0] + 11, q[1])], CREME, 3.2, alfa=.8); p.traco([(508, y - 5), (q[0] + 11, q[1])], COR, 1.1); p.texto(513, y, t, 13.4, COR, 900); p.linhas(513, y + 17, ls, 12.8, NAN, 600); p.cheio(q, n, 10.4, COR)
    p.salva()
for n in sys.argv[1:]: globals()[n]()
