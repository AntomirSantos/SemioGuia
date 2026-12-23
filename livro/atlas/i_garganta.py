"""Boca aberta de frente (figuras 58 e 59). uso: i_garganta.py s58a | s58b | s59"""
import sys; from i_lesoes import *
P.CORES.update({'rosa': ['#FBDDD3', '#F1B9AC', '#DE8D83', '#B25F59', '#763735'], 'rubra': ['#F9AFA3', '#E8736A', '#C94543', '#93292C', '#59161A'], 'lingua_n': ['#F9D0C6', '#ECA79D', '#D67F79', '#A95452', '#6F3034'], 'labio_r': ['#F3C6B6', '#E0A192', '#C27B6E', '#8E4F47', '#572D2B'], 'pus_b': ['#FFFDF0', '#F8EFD2', '#E6D7A6', '#BCA670', '#857244'], 'pal_mad': ['#FBE9C8', '#EFD2A0', '#D9B277', '#AE8449', '#75552B'], 'gaze': ['#FFFFFF', '#F5F4F0', '#DEDCD5', '#B6B2AA', '#85817A']})
esp = lambda q, s: [(s * x, y) for x, y in q]


def dentes_(s, ex, cima=True):
    dn = lambda x, y, a, b, g: s.peca('dente', s.poli([(x + a * np.cos(t) * (1 - .16 * np.cos(4 * t)) * np.cos(g) - b * np.sin(t) * np.sin(g), y + a * np.cos(t) * np.sin(g) + b * np.sin(t) * (1 - .12 * np.cos(4 * t)) * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]) & ex, 3., 1.8, 1.6, linha=.7)
    if cima:
        for x, l in ((4.35, 4.75), (12.2, 3.95), (18.4, 3.5), (23.2, 2.8)):
            for g in (1, -1): dn(g * x, 25.0 - .024 * x * x, l, 4.9 - .02 * x, -g * .040 * x * .55)
    else:
        for x, l in ((2.7, 3.0), (8.0, 3.15), (13.4, 3.35), (18.8, 3.1)):
            for g in (1, -1): dn(g * x, -25.6 + .021 * x * x, l, 4.0, g * .034 * x * .5)


def garganta(nome, mal=False):
    s = Fatia(760, 760, 84, (0, -3), 9); X, Y = s.X, s.Y; mu = 'rubra' if mal else 'rosa'; mis = lambda f: (lambda C, T: C * (1 - f) + P.paleta(np.clip(T, 0, 1), 'rosa') * f)
    s.peca('pele', np.ones(X.shape, bool), 0, 0, 1, rel=1.4 * s.ruido(24, 2, 4) + 3.0 * np.exp(-((np.hypot(X / 34, (Y + 1) / 38) - 1) / .2) ** 2), linha=0)
    ex = s.poli([(-31, -1), (-25, 17), (-13, 28.6), (-4.6, 32.2), (0, 30.8), (4.6, 32.2), (13, 28.6), (25, 17), (31, -1), (25, -21), (12, -34.0), (0, -37.2), (-12, -34.0), (-25, -21)]); inn = s.poli([(-26.8, -1), (-21.4, 15), (-11, 23.6), (0, 25.6), (11, 23.6), (21.4, 15), (26.8, -1), (21.6, -18), (10, -27.6), (0, -29.4), (-10, -27.6), (-21.6, -18)]); f = s.fibras(X * .03, np.ones_like(X), 5, 3, .5)
    s.peca('labio_r', ex, 1.5, 3.2, 3.4, rel=.16 * f, linha=.8); s.peca('goela_e', inn, -7, -2.5, 4, linha=1.)
    # bochechas por dentro
    for g in (1, -1): s.peca(mu, inn & s.poli(esp([(17, 16), (28, 14), (31, -4), (26, -20), (18.5, -14), (20.5, 0)], g)), -5.4, 2.0, 4, linha=.5, cor=mis(.6 if mal else 0))
    # parede do fundo da garganta
    v = s.fibras(np.ones_like(X), X * .05, 6, 6, .5); s.peca(mu, inn & s.poli([(-15, 9), (0, 13), (15, 9), (16, -4), (13, -12), (-13, -12), (-16, -4)]), -7., 1.2, 5, rel=.10 * v + .22 * s.ruido(2.6, 2, 7), linha=.5, tom=-.10, cor=mis(.18 if mal else 0))
    # pilar de trás
    for g in (1, -1): s.peca(mu, s.tubo(esp([(3.6, 9.6), (8.6, 7.4), (11.6, 1.6), (11.8, -5), (10.4, -11)], g), [1.2, 1.5, 1.5, 1.4, 1.1]) & inn, -5.8, 1.6, 1.6, linha=.6, cor=mis(.15 if mal else 0))
    # amígdalas
    A = []
    for g in (1, -1):
        c, a, b, an = ((g * 11.6, -1.6), 7.0, 9.8, g * 6) if mal else ((g * 14.8, -1.8), 3.5, 6.6, g * 8); u = (X - c[0]) / a; w_ = (Y - c[1]) / b; cr = s.ruido(1.9 if mal else 1.6, 2, 17 + g); m = s.elip(c, a * (1 + .0 * u.mean()), b, an); s.peca(mu, m & inn, -4.6, 5.4 if mal else 2.4, a * .95, rel=.75 * cr if mal else .5 * cr, linha=.9, cor=mis(.0 if mal else 0)); A.append((c, a, b, m))
        for x, y, r in (((-.35, .45, .75), (.30, .20, .85), (-.15, -.10, .7), (.35, -.40, .8), (-.30, -.55, .7)) if mal else ((-.2, .4, .42), (.1, -.05, .45), (-.15, -.5, .42))): s.sombra(s.elip((c[0] + x * a, c[1] + y * b), r * .75, r * 1.25, g * 20) & m, (0, 0), .35, .55)
    if mal:
        R_ = RG(31); no = s.ruido(1.5, 3, 41) + .6 * s.ruido(.7, 2, 42)
        for (c, a, b, m), g in zip(A, (1, -1)):
            ch = np.zeros(X.shape, np.float32)
            for x, y, r in ((-.40, .46, 2.3), (.10, .26, 1.7), (-.30, -.06, 2.0), (.28, -.26, 1.6), (-.34, -.50, 1.8), (.02, -.66, 1.3)): ch = np.maximum(ch, np.exp(-(((X - c[0] - x * g * a) / r) ** 2 + ((Y - c[1] - y * b) / (r * 1.15)) ** 2)))
            s.peca('pus_b', (ch + .55 * no > .50) & s.encolhe(m, .7), .4, .45, .8, rel=.35 * s.ruido(1.1, 2, 5), linha=.28)
    # palato mole com o arco e a úvula
    arco = [(0, 8.6), (3.4, 9.8), (7.2, 11.6), (12.0, 10.2), (16.2, 5.6), (18.6, -1.0), (19.4, -9.0)]; pal = s.poli([(-27, 10), (-22, 17), (-11, 25), (0, 27), (11, 25), (22, 17), (27, 10), (28, -8), (24, -20), (20.4, -20)] + [(19.4, -9.0), (18.6, -1.0), (16.2, 5.6), (12.0, 10.2), (7.2, 11.6), (3.4, 9.8), (0, 8.6), (-3.4, 9.8), (-7.2, 11.6), (-12.0, 10.2), (-16.2, 5.6), (-18.6, -1.0), (-19.4, -9.0), (-20.4, -20), (-24, -20), (-28, -8)]) & inn
    s.peca(mu, pal, -2.6, 2.6, 3.6, rel=-.9 * np.exp(-((X / 9) ** 2)) * P.sobe(Y, 10, 20) + .14 * s.ruido(5, 2, 8), linha=.9, cor=mis(.30 if mal else 0))
    for y0, l, k in ((21.0, 7.5, .9), (18.4, 9.6, .8)):
        for g in (1, -1): s.peca(mu, s.tubo([(g * 1.2, y0 + .2), (g * l * .45, y0 + .7), (g * l, y0 - 1.0)], [.55 * k, .65 * k, .25 * k]) & pal, -.4, .8, .7, linha=.3, cor=mis(.7 if mal else 0))
    for g in (1, -1): s.peca(mu, s.tubo(esp([(9.8, 11.4), (15.2, 7.4), (18.6, .4), (19.7, -8.6), (20.2, -17)], g), [.7, 1.3, 1.5, 1.4, 1.3]) & inn, -.8, 1.6, 1.4, linha=.5, cor=mis(.18 if mal else 0))
    s.peca(mu, s.poli([(-4.0, 10.8), (4.0, 10.8), (2.8, 7.2), (2.5 + .5 * mal, 3.2), (1.5 + .4 * mal, .4), (0, -.6), (-1.5 - .4 * mal, .4), (-2.5 - .5 * mal, 3.2), (-2.8, 7.2)]), -.6, 3.0, 2., linha=.9, cor=mis(.2 if mal else 0))
    # língua, dentes e abaixador
    ph = s.celulas(1.05, 13)[2]; lg = s.poli([(-20.5, -14), (-17.4, -9.2), (-9.5, -7.6), (0, -8.2), (9.5, -7.6), (17.4, -9.2), (20.5, -14), (19.4, -22), (11, -27.4), (0, -28.6), (-11, -27.4), (-19.4, -22)]) & inn; s.peca('lingua_n', lg, -1.6, 5.4, 7, rel=.26 * ph - 1.1 * np.exp(-(X / 1.4) ** 2) * P.sobe(-Y, 7, 14), linha=1.)
    dentes_(s, ex, True); dentes_(s, ex, False)
    lb = s.poli([(-27.6, -1), (-21.6, 14.6), (-11, 23.0), (0, 24.8), (11, 23.0), (21.6, 14.6), (27.6, -1), (21.8, -18), (10, -27.2), (0, -28.8), (-10, -27.2), (-21.8, -18)]); s.peca('labio_r', ex & ~lb, 5.0, 2.8, 3.0, rel=.16 * f, linha=.9)
    t = np.linspace(0, np.pi, 25); ab = s.poli([(-9.2, -56)] + [(-8.0 * np.sign(np.cos(a)) * abs(np.cos(a)) ** .85, -21 + 7.4 * np.sin(a) ** .85) for a in t] + [(9.2, -56)], liso=False); s.sombra(ab, (1.4, -1.2), 1.4, .42); s.peca('pal_mad', ab, 8.2, 1.4, 1.1, rel=.10 * s.fibras(X * .02, np.ones_like(X), 9, 21, .5), linha=1.)
    s.pinta(hachura=.20, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14)
    L = [(-1.0, 4.6, .5, 1.7, .55), (-15.6, 0.6, .7, 1.6, .42), (14.0, .8, .7, 1.6, .42), (-6, -25.4, 3, .5, .3), (-8, 14.6, 2.6, .8, .22), (7.6, 14.8, 2.4, .7, .20)] if not mal else [(-1.0, 4.8, .5, 1.8, .55), (-14.2, 4.2, 1.1, 2.0, .5), (9.4, 4.8, 1.1, 2.0, .5), (-13.6, -7.2, .9, 1.2, .3), (-8, 14.6, 2.6, .8, .30), (7.6, 14.8, 2.4, .7, .28)]
    br = sum(k * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k in L); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32); s.salva(nome, moldura='cbed')


def cola_luvas(s, W, H, larg, centro, dedos, mat='luva_az'):
    """dedos com luva, em 3D, colados sobre a fatia (x para a direita, y para cima, z para o leitor)"""
    from ponta import poe_dedo; from poses import Palco, LZ_; import objetos
    Q = Palco(W, H, G([centro[0], centro[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), larg)
    def dobras(c, T, *a): n = P.ruido(*T.shape, 7 * Q.e, 3, 5) - .5; return c * (1 + .10 * n[..., None])
    for i, k in enumerate(dedos): d, u = poe_dedo(**k); Q.objeto(f'd{i}', [(f'd{i}', d[0], d[1])], None, mat, corfun=dobras)
    Q.pinta(luz=LZ_); m = np.isfinite(Q.Z); a = P.borra(m.astype(np.float32), .6); s.sombra(m, (1.3, -1.7), 1.8, .34); s.cola(np.clip(Q.F.img, 0, 1).astype(np.float32), a)


def lingua59():
    W, H, L_, C_ = 1080, 720, 132., (6., -3.); s = Fatia(W, H, L_, C_, 11); X, Y = s.X, s.Y; f = s.fibras(X * .03, np.ones_like(X), 5, 3, .5)
    s.peca('pele', np.ones(X.shape, bool), 0, 0, 1, rel=1.4 * s.ruido(24, 2, 4) + 3.0 * np.exp(-((np.hypot((X + 12) / 47, Y / 34) - 1) / .2) ** 2), linha=0)
    ex = s.poli([(-55, 0), (-46, 15), (-28, 26.5), (-15.5, 30.6), (-11, 29.2), (-6.5, 30.6), (6, 26.5), (23, 15), (31, 0), (22, -17), (4, -29), (-12, -32.6), (-28, -29), (-46, -17)]); inn = s.poli([(-50.5, 0), (-42, 13.2), (-26, 22), (-11, 24.2), (4, 22), (19, 13.2), (26.5, 0), (18, -15), (3, -24), (-12, -26.4), (-27, -24), (-42, -15)]); s.peca('labio_r', ex, 1.5, 3.2, 3.4, rel=.16 * f, linha=.8); s.peca('goela_e', inn, -7, -2.5, 4, linha=1.)
    s.peca('rosa', inn & s.poli([(-52, 4), (-44, 15), (-34, 17), (-36, 4), (-37, -8), (-34, -20), (-44, -17), (-52, -4)]), -4.6, 1.6, 4, linha=.3, tom=-.16)
    s.peca('rosa', inn & s.poli([(-44, 13), (-26, 23), (-11, 25), (4, 23), (20, 13), (14, 9), (0, 14.4), (-11, 15.4), (-24, 14.4), (-38, 9)]), -3.8, 1.8, 3, linha=.5, tom=-.06)
    dn = lambda x, y, a, b, g: s.peca('dente', s.poli([(x + a * np.cos(t) * (1 - .16 * np.cos(4 * t)) * np.cos(g) - b * np.sin(t) * np.sin(g), y + a * np.cos(t) * np.sin(g) + b * np.sin(t) * (1 - .12 * np.cos(4 * t)) * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]) & ex, 3., 1.8, 1.6, linha=.7)
    for x, l in ((4.35, 4.7), (12.4, 4.0), (19.2, 3.7), (26., 3.6), (32.6, 3.4)):
        for g in (1, -1): dn(-11 + g * x, 22.6 - .0135 * x * x, l, 5.0 - .02 * x, -g * .024 * x * .6)
    for x, l in ((2.7, 3.0), (8.4, 3.2), (14.4, 3.4), (20.8, 3.4), (27.4, 3.5)):
        for g in (1, -1): dn(-12 + g * x, -22.8 + .0125 * x * x, l, 4.2, g * .022 * x * .5)
    lb = s.poli([(-51.4, 0), (-42.4, 12.8), (-26, 21.4), (-11, 23.6), (4, 21.4), (19.4, 12.8), (27.4, 0), (18.4, -14.8), (3, -23.6), (-12, -25.9), (-27, -23.6), (-42.4, -14.8)]); s.peca('labio_r', ex & ~lb, 5.0, 2.8, 3.0, rel=.16 * f, linha=.9)
    # língua puxada para o lado: dorso em cima, borda no meio, face de baixo
    top = [(-41, 7.0), (-30, 11.0), (-14, 12.4), (4, 11.4), (22, 8.2), (38, 3.6), (52, -1.5)]; bei = [(-41, 1.6), (-28, 4.4), (-12, 5.0), (6, 3.6), (22, .4), (38, -4.2), (52, -8.6)]; bai = [(-41, -7.4), (-28, -11.6), (-12, -13.8), (6, -14.8), (22, -15.4), (38, -15.8), (52, -15.4)]; ven = [(-41, -9.6), (-28, -15.6), (-12, -18.4), (6, -19.2), (22, -19.0), (38, -18.0), (52, -16.4)]
    tudo = s.poli(top + ven[::-1]); s.sombra(tudo, (1.6, -2.4), 2.6, .46); s.peca('lingua_n', tudo, 3.0, 8.5, 10, linha=1.1); ph = s.celulas(1.0, 13)[2]
    dors = s.poli(top + bei[::-1]) & s.encolhe(tudo, .2); bord = s.poli(bei + bai[::-1]); vent = s.poli(bai + ven[::-1]) & s.encolhe(tudo, .2); mist = lambda pal, k, d=0: (lambda C, T: C * (1 - k) + P.paleta(np.clip(T + d, 0, 1), pal) * k)
    fol = sum(np.exp(-((X - x0 - .10 * (Y + 4)) / .55) ** 2) for x0 in (-37.6, -35.6, -33.6, -31.6, -29.6)) * np.exp(-((Y + 3.0) / 5.0) ** 4)
    s.peca('lingua_n', tudo, 3.2, 8.8, 10, rel=dors * .34 * ph + bord * (.10 * s.fibras(np.ones_like(X), X * 0, 6, 6, .5) - .9 * fol) + vent * .06 * f, linha=.6, cor=lambda C, T: C * (1 - (.30 * P.borra(bord.astype(np.float32), 2 / s.mm))[..., None] * (1 - P.hexa('#E58A80'))) * (1 - (.22 * P.borra(vent.astype(np.float32), 1.4 / s.mm))[..., None] * (1 - P.hexa('#D8707A'))))
    [s.peca('sangue_v', s.tubo(q_, r_) & tudo, 9.4, .4, .7, linha=.08, cor=lambda C, T: C * .34 + P.paleta(np.clip(T, 0, 1), 'lingua_n') * .66) for q_, r_ in (([(-22, -14.0), (-12, -15.4), (-3, -15.2), (6, -16.8), (16, -16.2), (27, -17.0)], [.3, .55, .65, .6, .5, .2]), ([(-3, -15.2), (3, -14.0), (10, -14.4), (17, -13.4)], [.5, .4, .3, .12]))]
    # úlcera no terço de trás
    R_ = RG(12); c = (-20.4, -4.4); a_ = np.linspace(0, 2 * np.pi, 15, endpoint=False); k = 1 + .10 * np.sin(2 * a_ + .7) + .07 * np.sin(3 * a_ + 2.) + R_.uniform(-.05, .05, 15); forma = lambda r: s.poli([(c[0] + r * 1.25 * kk * np.cos(t), c[1] + r * kk * np.sin(t)) for t, kk in zip(a_, k)]); s.peca('rubra', forma(4.7), 11.2, 1.5, 2.0, linha=.22, rel=.3 * s.ruido(1.2, 2, 4), cor=lambda C, T: C * .62 + P.paleta(np.clip(T, 0, 1), 'lingua_n') * .38); s.peca('pus_b', forma(3.05), 11.6, -1.0, 1.0, linha=.5, rel=.5 * s.ruido(.9, 2, 5), cor=lambda C, T: C * (1 - .30 * P.sobe(s.ruido(1.3, 2, 9), -.05, .25)[..., None] * (1 - P.hexa('#B4524C'))))
    # gaze enrolada na ponta
    gz = s.poli([(35, 8.6), (42, 6.4), (50, 5.4), (60, 2.6), (72, 4.0), (74, -14), (62, -23), (52, -21), (43, -24.4), (36.4, -20.4), (34.0, -12), (36.2, -4)]); tr = (np.abs(((X * .94 + Y * .34) / 1.05) % 1 - .5) < .17) * .5 + (np.abs(((-X * .34 + Y * .94) / 1.05) % 1 - .5) < .17) * .5; do = s.fibras(X * .25 + 1, .28 * np.ones_like(X), 12, 9, .5) + 1.2 * np.sin((X * .5 + Y * 1.1) / 2.6 + 2.2 * s.ruido(9, 2, 3)); s.sombra(gz, (1.0, -1.8), 2.0, .36); s.peca('gaze', gz, 10.5, 3.2, 3.0, rel=.42 * do + .20 * tr, linha=.9, cor=lambda C, T: C * (1 - .10 * tr[..., None]))
    s.pinta(hachura=.20, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14)
    fu = P.sobe(-X, 30, 48) * inn * .62; s.F.img = (s.F.img * (1 - fu[..., None] * (1 - P.hexa('#5A2422')))).astype(np.float32)
    br = sum(k_ * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k_ in ((-6, 1.2, 6, .7, .42), (12, -1.6, 5, .6, .38), (-29, .6, 2.4, .6, .3), (2, -9, 9, 1.0, .20), (-23.4, -1.6, .8, .5, .5))); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32)
    cola_luvas(s, W, H, L_, C_, [dict(ponta=(49.5, 1.2, 15.), eixo=(-.88, -.40, -.22), dorso=(-.20, .72, .66), esc=1.12, atras=80., curva_=8.), dict(ponta=(47.5, -18.2, 13.), eixo=(-.90, .36, -.24), dorso=(.12, -.76, .62), esc=1.0, atras=80., curva_=8.)])
    s.salva('i59', moldura='cbed')


if __name__ == '__main__':
    q = sys.argv[1]
    if q == 's58a': garganta('i58a')
    if q == 's58b': garganta('i58b', True)
    if q == 's59': lingua59()
