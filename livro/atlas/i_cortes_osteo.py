"""Cortes do aparelho locomotor: disco que aperta a raiz (138), túnel do carpo (149), patela que flutua (155) e articulações dos dedos (161).
uso: i_cortes_osteo.py disco_lado | disco_cima | tunel | patela1 | patela2 | normal | artrose | reumatoide"""
import sys, os
from fatia import *
FIN = int(os.environ.get('FINO', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'anulo': ['#FBF6E8', '#EADFC2', '#CDBD93', '#978760', '#5C5136'], 'nucleo': ['#E9F5FA', '#BFDDEA', '#89B8CE', '#55869F', '#315569'], 'dura': ['#FDF7F0', '#F1E2D3', '#DBC2AC', '#A98A73', '#6C5242'],
                'raiz': ['#FFF8D2', '#FBE48C', '#EDC64A', '#B58C22', '#6B4E0E'], 'musc_c': ['#F2B9A8', '#DC8570', '#B95848', '#833630', '#4F1D1B'], 'liga': ['#FAF4E4', '#E9DDBE', '#CBB98C', '#96825A', '#5B4C31'],
                'fundo_o': ['#FBEBD8', '#F6DDBF', '#E8C49B', '#B58C62', '#745536'], 'cart_a': ['#E6F3F9', '#BADAE8', '#84B4CB', '#50819A', '#2E5165'], 'liqui': ['#FFF9DA', '#FBEEB0', '#F0DA7C', '#C2A646', '#7C6720'],
                'sino_n': ['#FBDCD3', '#F0B4A6', '#DB8576', '#A8564A', '#66302A'], 'sino_r': ['#F7A998', '#E3695A', '#C23A33', '#86201F', '#4E1012'], 'pele_c': ['#FCE3D2', '#F5C9AF', '#E2A684', '#B07656', '#704832'], 'osteof': ['#FFF3D9', '#F3DDB2', '#DDBE86', '#A6875A', '#675234']})


def osso_(s, m, base, amp=3., raio=3., k=1.6, esc=1.7, forca=.30, nome=None, cor=None, dens=None):
    """osso cortado: casca lisa e miolo esponjoso"""
    f = P.sobe(s.ruido(esc, 2, 31), .02, .22); e = P.borra(s.encolhe(m, k).astype(np.float32), .5 / s.mm); q = f * e * (1 if dens is None else dens)
    def c_(C, T): C = C * (1 - (forca * q)[..., None] * (1 - P.hexa('#B5674C'))); return C if cor is None else cor(C, T)
    return s.peca('osso_e', m, base, amp, raio, rel=-1.0 * q, linha=1.1, cor=c_, nome=nome)


def verm(s, c, r, forca=.8, cor='#D23A2C'):
    """mancha vermelha em volta de um ponto"""
    k = np.exp(-(((s.X - c[0]) ** 2 + (s.Y - c[1]) ** 2) / r ** 2)).astype(np.float32)
    return lambda C, T: C * (1 - (k * forca)[..., None]) + (P.hexa(cor) * (.45 + .75 * T[..., None])) * (k * forca)[..., None]


def disco_lado():
    """três vértebras lombares de perfil, frente à esquerda; o disco de baixo escapou para trás"""
    W, H = 640, 740; s = Fatia(W, H, 116, (3, 0), 5); X, Y = s.X, s.Y; um = np.ones_like(X); V = [((-19, 43), -8.), ((-22, 1.5), 0.), ((-19, -39.5), 11.)]
    def leva(i, pts): (cx, cy), a = V[i]; t = np.radians(a); return [(cx + x * np.cos(t) - y * np.sin(t), cy + x * np.sin(t) + y * np.cos(t)) for x, y in pts]
    s.peca('gordura2', X > -58, -2., 0, 3, linha=0); s.peca('musc_c', s.poli([(30, 80), (62, 80), (62, -80), (30, -80), (26, 0)]), -1.4, 1.2, 6, linha=0, rel=.8 * s.fibras(.10 * um, um, 12, 7, .7), tex=False)
    corpo = [(-18.6, 14.0), (-18.0, 14.6), (-9, 12.9), (0, 12.3), (9, 12.7), (17.2, 14.2), (17.8, 13.4), (16.0, 6), (15.4, 0), (16.0, -6), (17.8, -13.4), (17.2, -14.2), (9, -12.7), (0, -12.3), (-9, -12.9), (-18.0, -14.6), (-18.6, -14.0), (-16.6, -6), (-16.0, 0), (-16.6, 6)]
    # canal: gordura, saco dural e raízes
    fr = [leva(i, [(16.6, y)])[0] for i, y in ((0, 30), (0, 8), (0, -8), (1, 10), (1, -10), (2, 8), (2, -10), (2, -34))]; tr = [(x + 17.5, y) for x, y in fr]; s.peca('gordura2', s.poli(fr + tr[::-1], liso=False), .2, .6, 3, linha=.5)
    H_ = G([1.6, -20.0]); emp = lambda y, k: k * np.exp(-((y - H_[1]) / 8.) ** 2)
    ant = [(x + 2.6 + emp(y, 6.6), y) for y in np.linspace(74, -74, 60) for x in [np.interp(y, [q[1] for q in fr[::-1]], [q[0] for q in fr[::-1]])]]; pos = [(x + 14.6 - emp(y, 6.6) + emp(y, .8), y) for (x, _), y in zip([(np.interp(y, [q[1] for q in fr[::-1]], [q[0] for q in fr[::-1]]), 0) for y in np.linspace(74, -74, 60)], np.linspace(74, -74, 60))]
    sac = s.poli(ant + pos[::-1], liso=False); s.peca('dura', sac, .8, 1.2, 2.2, linha=.9)
    for j, t in enumerate((.20, .36, .52, .68, .84)):
        k = [(a[0] * (1 - t) + b[0] * t + .35 * np.sin(y_ * .4 + j), a[1]) for y_, (a, b) in enumerate(zip(ant, pos))]; s.peca('raiz', s.tubo(k, .62) & s.encolhe(sac, .4), 1.6, .5, .5, linha=.45, nome=f'fio{j}', cor=lambda C, T: C * .5 + P.hexa('#F6EBCF') * .5)
    # discos
    def disco(a, b, bojo):
        c = leva(a, [(x, -14.2 + (1.4 * (1 - (x / 17.) ** 2))) for x in np.linspace(-17.4, 16.6, 9)]); d = leva(b, [(x, 14.2 - (1.4 * (1 - (x / 17.) ** 2))) for x in np.linspace(-17.4, 16.6, 9)]); m1 = .5 * (G(c[-1]) + G(d[-1])) + G([bojo, 0]); m0 = .5 * (G(c[0]) + G(d[0])) - G([2.2, 0]); return s.poli(c + [tuple(m1)] + d[::-1] + [tuple(m0)]), .5 * (G(c[4]) + G(d[4]))
    um_ = np.ones_like(X); D1, c1 = disco(0, 1, 1.6); D2, c2 = disco(1, 2, 2.6); lam = lambda c: .55 * np.cos((np.hypot((X - c[0]) / 1.9, (Y - c[1]) / .9)) * 1.75) * P.sobe(np.abs(X - c[0]), 7, 10)
    s.peca('anulo', D1, 2.2, 1.6, 2.4, rel=lam(c1), linha=1.); s.peca('nucleo', s.elip(tuple(c1 + G([1.5, 0])), 9.4, 4.0, -4), 3.8, 2.0, 2.2, linha=.8)
    s.peca('anulo', D2, 2.2, 1.6, 2.4, rel=lam(c2), linha=1.); y2 = c2[1]
    her = s.poli([(c2[0] - 6.4, y2 + .4), (c2[0] - 1, y2 + 2.5), (c2[0] + 8, y2 + 2.0), (c2[0] + 14.5, y2 + 1.3), (c2[0] + 18.6, y2 + 2.4), (c2[0] + 22.6, y2 + 5.0), (c2[0] + 26.2, y2 + 3.6), (c2[0] + 27.4, y2 - .4), (c2[0] + 25.8, y2 - 4.8), (c2[0] + 21.6, y2 - 6.0), (c2[0] + 18.2, y2 - 2.8), (c2[0] + 14, y2 - 1.6), (c2[0] + 6, y2 - 1.6), (c2[0] - 2, y2 - 1.8)]); s.peca('nucleo', her, 4.2, 2.4, 2.4, linha=1.1)
    # vértebras e processos espinhosos
    for i in range(3):
        osso_(s, s.poli(leva(i, corpo)), 3., nome=f'corpo{i}'); esp = leva(i, [(36.5, 5.5), (43, 6.5), (52, 4.0), (63, -1.0), (71, -6.0), (72.6, -12.5), (68, -16.5), (58, -14.0), (47, -11.0), (38.4, -8.8), (35.6, -2)]); osso_(s, s.poli(esp), 3., nome=f'esp{i}')
    for i in (0, 1): a = leva(i, [(42, -10), (60, -14.5)]); b = leva(i + 1, [(44, 6.8), (64, .5)]); s.peca('liga', s.poli([a[0], a[1], b[1], b[0]], liso=False) & (s.I < 0) | (s.poli([a[0], a[1], b[1], b[0]], liso=False) & np.isin(s.I, [0, 1])), 1., .8, 3, linha=.5, rel=.5 * s.fibras(.5 * um, um, 8, 9, .6), nome=f'il{i}')
    s.peca('liga', s.tubo([(x - 1.0, y) for i in range(3) for x, y in leva(i, [(-19.4, 13), (-17.6, 0), (-19.4, -13)])], 1.05), 5., .8, 1., linha=.7, nome='ant')
    # a raiz que passa atrás do disco
    x0 = lambda y: float(np.interp(y, [q[1] for q in fr[::-1]], [q[0] for q in fr[::-1]])); topo = H_[1]; k = [(x0(y) + 2.6 + emp(y, 8.6) + (.8 if y > 0 else 1.0), y) for y in np.linspace(70, -70, 40)]; s.peca('raiz', s.tubo(k, 1.75), 6.4, 1.5, 1.6, linha=1.2, nome='raiz', cor=verm(s, (x0(topo) + 11.0, topo), 9.5, .95))
    vin = (P.sobe(X, -54, -46) * P.sobe(-X, -61, -53) * P.sobe(Y, -66, -58) * P.sobe(-Y, -66, -58)).astype(np.float32); s.pinta(hachura=.24, lapis=.12, some=vin); s.salva('i138a', raiz=(x0(topo) + 11.0, topo), nucleo=tuple(c1), her=(c2[0] + 23, y2), corpo=V[1][0], disco=(c1[0] - 13, c1[1]), saco=(x0(20) + 9, 20.), esp=leva(1, [(54, -5)])[0])


def disco_cima():
    """corte por cima: frente no alto; o núcleo escapa para trás e para um lado e aperta só a raiz desse lado"""
    W, H = 640, 740; s = Fatia(W, H, 112, (0, -4), 6); X, Y = s.X, s.Y; um = np.ones_like(X); s.peca('gordura2', np.ones(X.shape, bool), -2, 0, 3, linha=0)
    for g in (-1, 1): s.peca('musc_c', s.elip((g * 43, 22), 17, 22, g * 8), -1.2, 3., 6, linha=.8, rel=.6 * s.ruido(2.2, 2, 8), tex=False, nome=f'psoas{g}'); s.peca('musc_c', s.poli([(g * 7, -26), (g * 20, -24), (g * 40, -20), (g * 52, -34), (g * 46, -64), (g * 20, -70), (g * 6, -62)]), -1.2, 3., 6, linha=.8, rel=.6 * s.ruido(2.2, 2, 12), tex=False, nome=f'para{g}')
    # arco posterior: lâminas, facetas e processo espinhoso
    for g in (-1, 1):
        osso_(s, s.poli([(g * 13.5, -6.5), (g * 18, -4.0), (g * 23.5, -6.0), (g * 26.5, -12), (g * 24, -19), (g * 18.5, -20.5), (g * 15.2, -14)]), .6, nome=f'fac{g}'); s.peca('cart_a', s.tubo([(g * 14.2, -8.4), (g * 17.0, -14), (g * 21.0, -19.6)], 1.0), 3.6, .6, .8, linha=.5, nome=f'cf{g}')
        osso_(s, s.poli([(g * 12.4, -8.2), (g * 14.8, -14.6), (g * 18.6, -20.4), (g * 17, -26), (g * 9, -27), (g * .0, -31), (g * .0, -22.4), (g * 6.4, -19.0), (g * 10.6, -13.0)]), 1.2, nome=f'lam{g}')
    osso_(s, s.poli([(-4.6, -23), (0, -21.6), (4.6, -23), (4.0, -34), (3.6, -46), (4.6, -54), (0, -57), (-4.6, -54), (-3.6, -46), (-4.0, -34)]), 1.4, nome='esp')
    can = s.poli([(-14.5, 5.4), (0, 4.6), (14.5, 5.4), (14.6, -4), (10.6, -12), (5.4, -18), (0, -20.6), (-5.4, -18), (-10.6, -12), (-14.6, -4)]); s.peca('gordura2', can, .2, -.8, 3, linha=.7, nome='canal'); s.peca('liga', (s.tubo([(-12.2, -8.4), (-6.8, -15.8), (0, -19.4)], 1.5) | s.tubo([(12.2, -8.4), (6.8, -15.8), (0, -19.4)], 1.5)), .9, .8, 1.2, linha=.5, nome='amar', cor=lambda C, T: C * G([1.0, .95, .72], np.float32))
    # disco: anéis e núcleo que escapa
    bor = [(0, 44.6), (13, 43.0), (23.6, 35.4), (27.4, 24.6), (24.8, 13.4), (17.6, 6.6), (8.4, 5.6), (0, 7.4), (-8.4, 5.6), (-17.6, 6.6), (-24.8, 13.4), (-27.4, 24.6), (-23.6, 35.4), (-13, 43.0)]; D = s.poli(bor); d = s.dentro(D); s.peca('anulo', D, 2., 2., 2.4, rel=.42 * np.cos(d * 2 * np.pi / 2.05) * P.sobe(-d, -11, -8), linha=1.2)
    N = s.poli([(-9.5, 25), (-6, 31.5), (2, 33), (9, 30.5), (12.6, 24.5), (13.4, 18.4), (13.6, 12.6), (14.2, 7.6), (17.4, 4.6), (18.2, .6), (15.4, -3.0), (10.6, -3.4), (7.4, -.6), (7.6, 3.4), (9.2, 7.4), (8.4, 12.4), (4.6, 17.0), (-3, 18.6), (-8, 20.4)]); s.peca('nucleo', N, 4.2, 2.8, 3., linha=1.2)
    # saco dural e raízes
    sc = s.poli([(-9.2, 0), (-5.4, 3.0), (0, 3.6), (4.2, 1.6), (6.2, -3.0), (6.4, -8), (3.8, -13), (0, -15), (-4.6, -13), (-8.0, -8)]); s.peca('dura', sc, 2.2, 1.6, 2., linha=1.1)
    for i, (x, y) in enumerate([(-5.6, -1.4), (-2.6, .8), (.8, .6), (-6.2, -5.6), (-3, -3), (.4, -3.2), (3.4, -4.4), (-4.4, -9.2), (-1, -7.0), (2.6, -8.6), (-1.6, -11.6), (1.4, -11.8)]): s.peca('raiz', s.elip((x, y), 1.15), 3.6, .7, .8, linha=.55, nome=f'r{i}')
    s.peca('raiz', s.tubo([(-12.0, .4), (-17.6, 1.2), (-24.6, .2), (-33.0, -3.4)], [2.5, 2.6, 2.9, 2.5]), 4.4, 1.7, 1.8, linha=1.2, nome='livre'); rz = [(12.4, -7.0), (18.0, -5.6), (25.0, -1.8), (33.0, -3.6)]; s.peca('raiz', s.tubo(rz, [1.7, 1.7, 2.7, 2.5]), 5.2, 1.5, 1.6, linha=1.2, nome='presa', cor=verm(s, (15.0, -6.0), 8.4, .95))
    vin = P.sobe(-np.hypot(X / 1.02, (Y + 6) / 1.12), -54, -46).astype(np.float32); s.pinta(hachura=.24, lapis=.12, some=vin); s.salva('i138b', nucleo=(1, 25), escapa=(12.8, 1.2), presa=(17, -5.8), livre=(-19, 1.0), saco=(-2, -6), anel=(-19, 24), esp=(0, -44))


def tunel():
    """corte transversal do punho direito, palma para cima, polegar à direita"""
    W, H = 760, 620; s = Fatia(W, H, 74, (0, 1.5), 4); X, Y = s.X, s.Y; um = np.ones_like(X)
    pe = s.poli([(-31, 0), (-29, 11), (-20, 19), (-8, 20.6), (2, 19.2), (12, 21.4), (23, 19.5), (30.5, 10), (31.5, 0), (28, -11), (18, -19), (4, -22.6), (-10, -21.6), (-22, -16), (-29, -8)]); s.peca('derme', pe, 0, 1.6, 1.6, linha=1.2, tex=False); s.peca('gordura2', s.encolhe(pe, 1.5), .6, 1.6, 3, linha=.6)
    s.peca('musc_c', s.poli([(8, 12.4), (12, 18.2), (20, 18.0), (27.4, 11), (29, 3), (25.6, 1), (22.6, 7.6), (16, 11.4)]), 1., 2.4, 3.4, linha=1., rel=.5 * s.ruido(1.4, 2, 5), tex=False, nome='tenar'); s.peca('musc_c', s.poli([(-22.4, 6.6), (-20.4, 12.6), (-25, 13.6), (-28.4, 6), (-28.4, -1.4), (-25.4, -1.6)]), 1., 2.4, 3.4, linha=1., rel=.5 * s.ruido(1.4, 2, 9), tex=False, nome='hipo')
    # ossos do carpo em arco
    B = dict(hamato=[(-22, -4), (-21.6, 2), (-20.8, 7.4), (-18.6, 9.0), (-16.6, 7.2), (-16.6, 1.6), (-14.6, -2.0), (-9.8, -4.4), (-8.6, -11), (-10.6, -16.6), (-17.4, -15.6), (-21.6, -10.6)], capitato=[(-8.8, -4.6), (-2, -6.0), (3.0, -5.4), (4.0, -11), (3.0, -18.2), (-4, -19.0), (-9.4, -17.0), (-7.6, -11)], trapezoide=[(4.2, -5.0), (9.6, -3.4), (13.8, -3.4), (14.6, -10), (10.6, -16.4), (4.6, -17.8), (5.2, -11)], trapezio=[(14.8, -3.0), (16.4, 2.4), (17.6, 7.2), (20.2, 8.4), (22.6, 6), (24.4, .4), (25.6, -6), (21.2, -11.6), (15.8, -10.0)])
    for n, b in B.items(): m = s.poli(b); osso_(s, m, 1.4, esc=1.1, k=1.1, nome=n); s.peca('cart_a', m & ~s.encolhe(m, .62), 3.0, .3, .4, linha=0, nome='c' + n, tex=False)
    # túnel: bainha, tendões, nervo e ligamento
    tu = s.poli([(-16.0, 6.4), (-15.6, 1.4), (-13.6, -1.6), (-8.6, -3.8), (-2, -5.0), (4, -4.4), (10, -2.4), (14.2, -1.8), (15.8, 2.6), (16.8, 7.0), (10, 9.4), (0, 10.2), (-9, 9.4)]); s.peca('sino_n', tu, 1.8, -1.2, 2.4, linha=.9, nome='bainha', cor=lambda C, T: C * .55 + P.hexa('#F8E4DA') * .45)
    T_ = [((-9.6, 5.2), 2.6, 2.1), ((-3.4, 5.4), 2.7, 2.1), ((-12.0, 1.2), 2.5, 2.2), ((-6.4, .6), 2.7, 2.2), ((-8.8, -2.0), 2.1, 1.5), ((-.6, .9), 2.8, 2.3), ((-2.8, -2.8), 2.5, 1.7), ((5.2, .6), 2.7, 2.2), ((3.2, -2.9), 2.3, 1.4), ((11.6, 2.4), 2.6, 2.2)]
    for i, (c, a, b) in enumerate(T_): m = s.elip(c, a, b); s.peca('liga', m, 3.6, 1.8, 1.7, linha=1., nome=f't{i}', rel=.22 * s.ruido(.55, 2, 40 + i))
    nv = s.elip((5.0, 6.3), 5.0, 2.05, -3); s.peca('raiz', nv, 5., 1.7, 1.5, linha=1.4, nome='mediano')
    for i, (x, y) in enumerate(((1.6, 6.6), (3.4, 5.8), (4.6, 7.2), (6.0, 5.8), (7.4, 6.9), (8.8, 6.0))): s.peca('raiz', s.elip((x, y), .78, .66), 6.3, .5, .5, linha=.5, nome=f'fa{i}', cor=lambda C, T: C * G([1., .93, .72], np.float32))
    s.peca('liga', s.tubo([(-19.4, 8.0), (-12, 10.4), (-4, 11.6), (4, 11.8), (12, 10.6), (19.6, 7.8)], [1.5, 1.75, 1.9, 1.9, 1.75, 1.5]), 6.4, 1.8, 1.6, linha=1.4, nome='retinaculo', rel=.5 * s.fibras(um, .0 * um, 7, 7, .5), tex=False)
    s.peca('parede_a', s.elip((-12.6, 14.6), 1.7), 4., 1.1, 1., linha=1., nome='arteria'); s.peca('sangue', s.elip((-12.6, 14.6), 1.0), 5., -.5, .8, linha=.5, nome='lz'); s.peca('raiz', s.elip((-16.4, 13.6), 1.9, 1.35, 20), 4., 1.1, 1., linha=1.1, nome='ulnar')
    for i, (x, y) in enumerate(((-15, -18.0), (-6.6, -20.4), (-2.6, -20.6), (1.4, -20.4), (8, -19.0), (13.6, -16.2), (24.6, -9.4), (27.2, -4.4))): s.peca('liga', s.elip((x, y), 1.7, .95, -10 + 5 * i), 3., .8, .8, linha=.8, nome=f'ext{i}')
    s.pinta(hachura=.22, lapis=.12); s.salva('i149a', nervo=(5, 6.3), lig=(-6, 11.6), tend=(-6.4, .6), osso=(-2.6, -12), ulnar=(-16.4, 13.6), hamato=(-15, -9), trapezio=(20, -3), arteria=(-12.6, 14.6))


def cola_maos(S, W, H, larg, centro, lista, sombra=(2.2, -2.6, 3.2, .30), QK={}):
    """mãos do médico em 3D coladas sobre a fatia (x direita, y cima, z para o leitor)"""
    from poses import Palco, LZ_, so_antebraco
    for l, d in lista: Q = Palco(S.W // FIN, S.H // FIN, G([centro[0], centro[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), larg); so_antebraco(Q, d, l, .0, **QK); Q.pinta(luz=LZ_); m = np.isfinite(Q.Z); a = P.borra(m.astype(np.float32), .6); S.sombra(m, sombra[:2], sombra[2], sombra[3]); S.cola(np.clip(Q.F.img, 0, 1).astype(np.float32), a)


def patela(q):
    """joelho esticado e inchado, de perfil: coxa à esquerda, frente para cima. 1: o dedo empurra a patela até o fêmur; 2: ela volta a flutuar"""
    from elenco import medico; from poses import pousa, aponta_dedo; W, H, L_, C_ = 760, 840, 214., (-2, 38); s = Fatia(W, H, L_, C_, 9); X, Y = s.X, s.Y; um = np.ones_like(X); ap = q == '1'; yp = 31.6 if ap else 40.6; dp = 9. if ap else 0.
    afunda = lambda x: -(dp + 1.5 * ap) * np.exp(-((x + 14) / 23.) ** 4) + (2.6 * np.exp(-((x + 62) / 18.) ** 2) if ap else 0)
    cima = [(-120, 46), (-96, 51), (-74, 57.5), (-56, 60.5), (-40, 60.0), (-26, 59.0), (-14, 58.6), (0, 57.0), (14, 50), (28, 43), (46, 37), (66, 34), (90, 32), (120, 30)]; xs = [a for a, _ in cima]; topo = lambda x, d=0.: np.interp(x, xs, [b for _, b in cima]) + afunda(x) - d
    g = np.linspace(-120, 120, 90); topo_ = P.G([topo(x) for x in g]) if hasattr(P, 'G') else np.array([topo(x) for x in g]); from scipy.ndimage import gaussian_filter1d as gf; topo_ = gf(topo_, 2.2); Tp = lambda d=0.: [(x, y - d) for x, y in zip(g, topo_)]; base = [(120, -44), (90, -47), (60, -50), (34, -47), (12, -43), (-10, -44), (-40, -50), (-80, -56), (-120, -58)]
    s.peca('derme', s.poli(Tp() + base, liso=False), 0, 1.6, 2.4, linha=1.3, tex=False); s.peca('gordura2', s.poli(Tp(2.6) + [(x, y + 2.6) for x, y in base], liso=False), .6, 1.6, 4., linha=.6)
    s.peca('musc_c', s.poli([(-120, -48), (-70, -46), (-34, -38), (-16, -27), (-30, -22), (-70, -22), (-120, -20)]), 1., 3., 5., linha=.9, rel=.8 * s.fibras(um, .08 * um, 12, 7, .7), tex=False, nome='isq'); s.peca('musc_c', s.poli([(8, -30), (26, -40), (60, -43), (120, -38), (120, -16), (70, -17), (34, -20)]), 1., 3., 5., linha=.9, rel=.8 * s.fibras(um, .02 * um, 12, 9, .7), tex=False, nome='gastro'); s.peca('musc_c', s.poli([(-120, 40), (-96, 44), (-84, 45), (-76, 39), (-84, 30), (-120, 26)]), 1., 2.6, 5., linha=.9, rel=.8 * s.fibras(um, .06 * um, 12, 11, .7), tex=False, nome='quad')
    # líquido: bolsa acima da patela e em volta
    liq = s.poli([(-80, 31), (-78, 42), (-66, 51), (-50, 54 - .1 * dp), (-38, 52 - .5 * dp), (-30, yp + 5), (-14, yp - 3), (4, yp + 1), (14, yp - 5), (24, 25), (30, 17), (26, 10), (6, 24), (-20, 27), (-40, 20), (-60, 19), (-74, 22)]); s.peca('liqui', liq | s.poli([(16, 12), (34, 8), (34, -16), (20, -24), (10, -18)]), 1.8, 1.4, 5., linha=1.2, tex=False, nome='liquido')
    s.peca('gordura2', s.poli([(12, yp - 2), (26, 31), (43, 21), (38, 13), (28, 17), (20, 25)]), 2.4, 2., 4., linha=.8, nome='hoffa')
    # ossos com cartilagem
    fe = s.poli([(-124, 18), (-90, 17), (-60, 16), (-44, 17), (-32, 22), (-16, 24.4), (0, 22.4), (13, 14.6), (19.6, 3), (18.6, -10), (11, -20), (-2, -24.6), (-14, -22), (-24, -14), (-36, -11), (-60, -10), (-90, -10.6), (-124, -11)]); ti = s.poli([(25, 13), (31, 15.6), (39, 15.0), (49, 15.4), (60, 12), (90, 10.6), (124, 10), (124, -12), (90, -12.6), (56, -15), (38, -20.6), (27.6, -21.8), (24.4, -14), (25.6, -2)])
    osso_(s, fe, 2.6, 3.6, 4., k=2.6, esc=2.4, nome='femur', dens=P.sobe(X, -64, -34)); osso_(s, ti, 2.6, 3.6, 4., k=2.6, esc=2.4, nome='tibia', dens=P.sobe(-X, -84, -52))
    for x0, x1, m, n, yc in ((-150, -58, fe, 'mf', 3.2), (70, 150, ti, 'mt', -1.4)): k = s.encolhe(m, 5.2) & (X > x0 + (.16 * (Y - yc) ** 2 if n == 'mt' else 0)) & (X < x1 - (.16 * (Y - yc) ** 2 if n == 'mf' else 0)); s.peca('medula_o', k, 4.4, -1., 3., linha=.6, nome=n)
    s.peca('cart_a', s.tubo([(-31, 22.6), (-16, 25.4), (0, 23.4), (13.6, 15.2), (20.4, 3), (19.4, -10), (11.4, -20.8), (0, -25.4)], [.6, 1.7, 1.8, 1.8, 1.8, 1.8, 1.6, .7]), 5., 1., 1.2, linha=.8, nome='cf'); s.peca('cart_a', s.tubo([(24.6, 12), (24.8, 0), (24.0, -14), (26.6, -21)], [1.0, 1.7, 1.7, .9]), 5., 1., 1.2, linha=.8, nome='ct'); s.peca('liga', s.poli([(21.4, 11), (24.0, 12.4), (24.2, 4)]) | s.poli([(20.0, -13.4), (24.2, -13), (23.2, -20.4)]), 5.6, .8, 1., linha=.8, nome='men')
    # patela, tendões
    pt = lambda q_: [(x, y + yp) for x, y in q_]; s.peca('liga', s.tubo([(-112, 41), (-86, 47.4), (-66, 54.4 - .1 * dp), (-50, 54.4 - .5 * dp), (-34, yp + 7)], [3.0, 3.0, 2.6, 2.6, 3.4]), 3.4, 1.6, 1.8, linha=1., nome='tq', rel=.4 * s.fibras(um, .12 * um, 8, 5, .5), tex=False); s.peca('liga', s.tubo([(6, yp + 3.0), (18, yp - .6 if ap else 37.0), (34, 27.4), (48, 17.2)], [3.0, 2.4, 2.4, 2.6]), 3.4, 1.6, 1.8, linha=1., nome='tp', rel=.4 * s.fibras(um, -.5 * um, 8, 6, .5), tex=False)
    s.peca('cart_a', s.tubo(pt([(-30, -4.4), (-20, -7.4), (-12, -7.6), (-2, -4.8)]), [1.1, 1.9, 1.9, 1.1]), 5.8, 1., 1.2, linha=.9, nome='cp'); osso_(s, s.poli(pt([(-35.5, 3), (-33, 9.6), (-22, 12.4), (-10, 11.8), (2, 8.6), (8.6, 2.4), (4, -2.2), (-4, -4.0), (-12, -6.0), (-20, -5.8), (-29, -3.0)])), 5., 3.4, 3.4, k=1.9, esc=2.2, nome='patela')
    vin = (P.sobe(X, -108, -98) * P.sobe(-X, -104, -94)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin)
    d = medico(3); f = un((.30, -.95, -.05)) if ap else un((.34, -.93, -.05)); ab = un((.86, -.50, -.08)); y0 = float(np.interp(-14, g, topo_)) + (0 if ap else 25); pousa(d, 'R', G([-14, y0, 0.]), un((.1, .3, 1.)), f, ab, folga=6, flex={'indicador': (2, 6, 4), 'medio': (46, 62, 30), 'anelar': (54, 72, 34), 'minimo': (58, 76, 36)}, polegar=(8, 16, 12, 6), abre=2, braco=ab); aponta_dedo(d, 'R', 'indicador', f, 6, 6); t = d.junta('indicador3.R', True); d.base = (d.base[0], d.base[1] + G([-14, y0 + (1.0 if ap else 4.), 0]) - t); d.T = None
    cola_maos(s, W, H, L_, C_, [('R', d)], (2., -2.6, 3., .26 if ap else 0.), dict(quadros=0) if os.environ.get('Q') == '0' else {}); s.salva('i155' + ('a' if ap else 'b'), reduz=760, moldura='ce', patela=(-14, yp + 3), femur=(-6, 0), liquido=(-56, 38), toque=(-14, yp - 9), tibia=(44, 0), tq=(-70, 53), tp=(30, 29), dedo=(-14, y0))


def junta_dedo(q):
    """articulação interfalangiana em corte longitudinal: normal, osteoartrite, artrite reumatoide"""
    W, H = 440, 680; s = Fatia(W, H, 33, (0, 0), 8); X, Y = s.X, s.Y; um = np.ones_like(X); A, R = q == 'artrose', q == 'reumatoide'; inch = lambda y: (5.2 * np.exp(-(y / 8.6) ** 2) if R else 2.2 * np.exp(-(y / 5.6) ** 2) if A else 0.6 * np.exp(-(y / 7.) ** 2)); yy = np.linspace(-28, 28, 60)
    lado = lambda k: [(10.6 + inch(y) - k, y) for y in yy]; dentro = lambda k: s.poli(lado(k) + [(-x, y) for x, y in lado(k)[::-1]], liso=False); s.peca('derme', dentro(0), 0, 1.2, 1., linha=1.2, tex=False); s.peca('gordura2', dentro(1.1), .5, 1.2, 2., linha=.6); s.lob = 2.2
    g = .85 if A else 1.0; pr = [(-4.0, 30), (-4.1, 18), (-4.9, 11), (-6.9, 6.2), (-7.3, 3.6), (-6.0, 1.9), (-3.4, 1.35), (-1.2, 2.0), (0, 2.3), (1.2, 2.0), (3.4, 1.35), (6.0, 1.9), (7.3, 3.6), (6.9, 6.2), (4.9, 11), (4.1, 18), (4.0, 30)]; di = [(-3.7, -30), (-3.8, -18), (-4.8, -11), (-7.0, -6.6), (-7.5, -3.8), (-6.6, -1.7), (-3.4, -2.0), (-1.2, -1.2), (0, -.85), (1.2, -1.2), (3.4, -2.0), (6.6, -1.7), (7.5, -3.8), (7.0, -6.6), (4.8, -11), (3.8, -18), (3.7, -30)]
    if A: pr = [(x, y - .75 * (np.abs(y) < 4)) for x, y in pr]; di = [(x, y + .55 * (np.abs(y) < 5)) for x, y in di]
    # cápsula e membrana sinovial
    cx = lambda y: 8.7 + .92 * inch(y); yc = np.linspace(8.2, -8.2, 24); fora = [(cx(y) - 3.2 * (np.abs(y) / 8.2) ** 5, y) for y in yc]; cav = s.poli(fora + [(-x, y) for x, y in fora[::-1]], liso=False); s.peca('liga', s.engorda(cav, .85), 1.2, 1.0, .8, linha=1., nome='capsula', rel=.3 * s.fibras(.0 * um, um, 5, 5, .4), tex=False)
    s.peca('sino_r' if R else 'sino_n', cav, 1.8, 1.6 if R else .7, 1.2 if R else .5, linha=.9, nome='sinovia', rel=(.9 * s.ruido(1.1, 2, 12) if R else None)); s.peca('liqui', s.encolhe(cav, .55) if not R else s.elip((0, 0), 5.2, .9), 2., .3, 1., linha=.5 if not R else .6, nome='espaco', tex=False)
    bo = lambda C, T: C
    if R:
        mo = s.elip((-7.6, 3.9), 2.3, 1.9, 30) | s.elip((7.7, 4.1), 2.2, 2.0, -30) | s.elip((-7.9, -4.3), 2.2, 1.8, -20) | s.elip((7.9, -4.2), 2.3, 1.8, 20); P1, P2 = s.poli(pr) & ~mo, s.poli(di) & ~mo
    else: P1, P2 = s.poli(pr), s.poli(di)
    if A:
        esp = [s.poli([(g_ * 6.0, 6.6), (g_ * 7.4, 4.9), (g_ * 9.4, 3.9), (g_ * 11.0, 3.6), (g_ * 9.6, 2.2), (g_ * 7.6, 1.25), (g_ * 5.0, 1.2), (g_ * 5.0, 4)]) for g_ in (-1, 1)]; esd = [s.poli([(g_ * 6.0, -6.8), (g_ * 7.8, -5.2), (g_ * 9.8, -4.0), (g_ * 11.2, -2.6), (g_ * 9.4, -1.3), (g_ * 7.2, -.95), (g_ * 5.0, -1.2), (g_ * 5.0, -4)]) for g_ in (-1, 1)]; P1, P2 = P1 | esp[0] | esp[1], P2 | esd[0] | esd[1]
    dn = (1 - .75 * np.exp(-(np.abs(Y) / 3.6) ** 2)) if A else None
    for n, m in (('prox', P1), ('dist', P2)): osso_(s, m, 2.6, 2.4, 1.8, k=.95, esc=1.05, nome=n, dens=dn if dn is None else dn.astype(np.float32), cor=(lambda C, T: C * (1 - .16 * np.exp(-(np.abs(Y) / 2.6) ** 2)[..., None]) + P.hexa('#FFF6E2') * .16 * np.exp(-(np.abs(Y) / 2.6) ** 2)[..., None]) if A else None)
    for m, n in ((P1, 'mp'), (P2, 'md')): s.peca('medula_o', s.encolhe(m, 1.7) & (np.abs(Y) > 12.5 + .42 * X ** 2), 4., -.8, 1.4, linha=.5, nome=n)
    # cartilagem
    c1, c2 = [(-6.9, 2.6), (-5.6, 1.2), (-3.4, .75), (-1.2, 1.4), (0, 1.7), (1.2, 1.4), (3.4, .75), (5.6, 1.2), (6.9, 2.6)], [(-7.0, -2.4), (-5.8, -1.3), (-3.4, -1.45), (-1.2, -.65), (0, -.3), (1.2, -.65), (3.4, -1.45), (5.8, -1.3), (7.0, -2.4)]
    if not A and not R: s.peca('cart_a', s.tubo(c1, [.45, .85, .95, .85, .8, .85, .95, .85, .45]), 4.4, .8, .7, linha=.9, nome='c1'); s.peca('cart_a', s.tubo(c2, [.4, .75, .8, .75, .7, .75, .8, .75, .4]), 4.4, .8, .7, linha=.9, nome='c2')
    elif A:
        for n, k, w in (('c1a', [(-6.6, 1.25), (-5.0, .55), (-3.6, .5), (-2.7, .85)], [.25, .42, .30, .12]), ('c1b', [(.8, 1.05), (2.2, .65), (4.0, .45), (5.4, .7)], [.12, .36, .30, .14]), ('c2a', [(-5.6, -.75), (-4.0, -1.0), (-2.2, -.75), (-.6, -.1)], [.14, .34, .28, .12]), ('c2b', [(3.0, -1.0), (4.6, -1.0), (6.2, -.85)], [.12, .32, .2])): s.peca('cart_a', s.tubo(k, w), 4.4, .5, .4, linha=.8, nome=n)
    else:
        s.peca('cart_a', s.tubo(c1[2:7], [.2, .55, .62, .55, .2]), 4.4, .7, .6, linha=.8, nome='c1'); s.peca('cart_a', s.tubo(c2[2:7], [.2, .5, .55, .5, .2]), 4.4, .7, .6, linha=.8, nome='c2')
        for i, g_ in enumerate((-1, 1)):    # pano de tecido inflamado que avança sobre a cartilagem e morde a borda do osso
            pn = s.poli([(g_ * 13.0, 4.6), (g_ * 10.4, 6.8), (g_ * 7.4, 6.2), (g_ * 5.7, 4.3), (g_ * 5.4, 2.6), (g_ * 3.4, 1.0), (g_ * 1.9, .25), (g_ * 1.9, -.45), (g_ * 3.6, -1.1), (g_ * 5.6, -2.8), (g_ * 6.0, -4.4), (g_ * 7.8, -6.2), (g_ * 10.6, -6.6), (g_ * 13.0, -4.6), (g_ * 13.6, 0)]); s.peca('sino_r', pn & s.engorda(cav, .2), 5.2, 2.0, 1.4, linha=1.2, nome=f'pano{i}', rel=1.1 * s.ruido(1.0, 2, 14 + i), tex=False)
    vin = (P.sobe(Y, -24.6, -22.4) * P.sobe(-Y, -24.6, -22.4)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, escalas=((.5, .6), (1.6, 1.8), (4, 4)), borra=.10, some=vin); s.salva({'normal': 'i161a', 'artrose': 'i161b', 'reumatoide': 'i161c'}[q], cart=(0, 1.6) if not A else (-4.4, .5), espaco=(0, .6), sino=(-8.8, -1) if not R else (-9.6, 0), osso=(0, 9), bico=(10.6, 3.4), pano=(9.5, 0), capsula=(9.2, 5.0))


q = sys.argv[1]
if q.startswith('patela'): patela(q[-1])
elif q in ('normal', 'artrose', 'reumatoide'): junta_dedo(q)
else: globals()[q]()
