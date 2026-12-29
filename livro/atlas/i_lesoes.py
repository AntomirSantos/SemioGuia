"""Pele vista de cima e boca em close: 38 (teste do vidro), 39 (petéquias, víbices, equimose), 35 (freio da língua, palato, olho). uso: i_lesoes.py l38a l38b l38a0 l38b0 l39a l39b l39c b35a b35b b35c"""
import sys; from fatia import *
P.CORES.update({'parda': ['#EED0AE', '#DCB189', '#BF8D63', '#8E6040', '#5A3924'], 'labio_p': ['#E8B39C', '#D08F7A', '#AE6A59', '#7C4439', '#4C2822'], 'mucosa_i': ['#FCEDB6', '#F5DB93', '#E6BD7A', '#BE8A57', '#7E5138'], 'goela_e': ['#A9544A', '#7F3632', '#562120', '#331112', '#1C0808']})
RG = np.random.default_rng


def pele_plana(W=420, H=420, larg=60., cor=None, sem=5, mat='pele'):
    """pele de cima: relevo suave, malha fina de linhas e poros"""
    s = Fatia(W, H, larg, (0, 0), sem); l, t, b = s.celulas(1.25, sem); s.peca(mat, np.ones(s.X.shape, bool), 0, 0, 1, rel=.10 * b + 1.0 * s.ruido(26, 2, sem + 1) + .35 * s.ruido(7, 2, sem + 2), linha=0, cor=cor); s.pinta(hachura=.16, lapis=.10, escalas=((.5, .5), (3, 3), (9, 8)), forca_oc=.35); return s


def pontos(n, r0, r1, area, sem, folga=1.6, centro=(0, 0)):
    R_ = RG(sem); q = []
    for _ in range(9000):
        r = r0 + (r1 - r0) * R_.random() ** 1.8; p = R_.uniform(-1, 1, 2)
        if np.hypot(*p) > 1: continue
        p = p * area + centro
        if all(np.hypot(*(p - a[:2])) > (r + a[2]) * folga for a in q): q.append((*p, r, R_.uniform(.7, 1.), R_.uniform(0, 6.3)))
        if len(q) >= n: break
    return q


def campo(s, q, borda=.25):
    m = np.zeros(s.X.shape, np.float32)
    for x, y, r, f, a in q: t_ = np.arctan2(s.Y - y, s.X - x); d = np.hypot(s.X - x, s.Y - y) + r * (.05 * np.sin(2 * t_ + a) + .04 * np.sin(5 * t_ + 2 * a)); m = np.maximum(m, f * (1 - P.sobe(d, r * (1 - borda), r * (1 + borda))))
    return m


def tinta(C, m, cor): return C * (1 - m[..., None] * (1 - P.hexa(cor)))


def vidro(s, c, a, b, g):
    """lâmina de vidro (retângulo a x b mm, girado g graus) sobre a pele: devolve a máscara"""
    r = np.radians(g); q = [(c[0] + u * np.cos(r) - v * np.sin(r), c[1] + u * np.sin(r) + v * np.cos(r)) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b))]; m = s.poli(q, False); return m, q


def acaba_vidro(s, m, q):
    """o vidro por cima: véu claro, espessura na borda, brilho e contorno"""
    im = s.F.img; im = im * (1 - .10 * m[..., None]) + P.hexa('#DDEEF0') * .10 * m[..., None]; d = s.dentro(m); e = np.exp(-(d / .9) ** 2) * m * .42; im = im * (1 - e[..., None]) + P.hexa('#A9D0D2') * e[..., None]; (ax, ay), (bx, by) = q[0], q[1]; ux, uy = G([bx - ax, by - ay]) / np.hypot(bx - ax, by - ay); u = (s.X - ax) * ux + (s.Y - ay) * uy; v = -(s.X - ax) * uy + (s.Y - ay) * ux
    for u0, l, f in ((7., 2.6, .34), (12.2, .9, .28)): z = np.exp(-(((u - u0 - .34 * v) / l) ** 4)) * m * f; im = im + (1 - im) * z[..., None]
    s.F.img = im.astype(np.float32); s.risco(q + [q[0]], .42, '#3F6F78', .85, 1., False); o = .85; q2 = [(x * (1 - .0) + 0, y) for x, y in q]; s.sombra(m, (1.3, -1.6), 1.3, .30); return s


def dedo_sobre(s, ponta, giro, esc=1.0, tipo='normal'):
    """dedo do examinador visto por cima (unha à vista), apertando em 'ponta'; giro: para onde a ponta olha (graus, 90 = para cima)"""
    from dedo import dedo, unha, pinta_pele_dedo, pinta_unha
    from poses import Palco, LZ_
    W = int(320 * ESC); H = int(620 * ESC); lar = 30.; V, F_, A = dedo(tipo); k = V[:, 1] < 8.; V = V.copy(); V[k, 1] -= (8 - V[k, 1]) * 3.2; S = Palco(W, H, G([0, 24., 0]), G([1., 0, 0]), G([0, 1., 0]), lar, 5); S.objeto('pele', [('dedo', V, F_, A)], None, 'pele', corfun=pinta_pele_dedo(tipo)); S.objeto('unha', [('unha', *unha(tipo))], None, 'unha', corfun=pinta_unha(tipo)); S.pinta(luz=LZ_); Z = S.Z; a = P.borra(np.isfinite(Z).astype(np.float32), .6); im = np.clip(S.F.img, 0, 1).astype(np.float32)
    k = (S.vi.mm / s.mm) * esc; an = np.radians(90 - giro); px, py = s.px(G(ponta)); u0, v0 = S.vi.pixel(G([0, 58., 0]))[:2]; M = np.float32([[k * np.cos(an), -k * np.sin(an), 0], [k * np.sin(an), k * np.cos(an), 0]]); M[:, 2] = np.float32([px, py]) - M[:, :2] @ np.float32([u0, v0]); I2 = cv2.warpAffine(im, M, (s.W, s.H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); A2 = cv2.warpAffine(a, M, (s.W, s.H), flags=cv2.INTER_LINEAR); s.sombra(A2 > .5, (1.6, -1.8), 1.8, .34); s.cola(I2, A2); return s


def l38(q):
    pur = q == 'l38b'; L = pontos(78, .6, 1.6, 33, 8, 1.9); s0 = Fatia(420, 420, 72, (0, 0), 5); m, qv = vidro(s0, (-2, -5), 14., 22., -14); mm = campo(s0, L, .3); d = P.borra(m.astype(np.float32), 1.2 / s0.mm)
    def cor(C, T): C = tinta(C, np.float32(.16 * (1 - (0 * d if pur else d))), '#E59A86'); C = C * (1 - (.62 * d)[..., None]) + P.hexa('#FBEBD9') * (.62 * d)[..., None]; return tinta(C, .88 * mm * (1 if pur else 1 - .94 * d), '#8E2C4C' if pur else '#CF3B34')
    s = pele_plana(larg=72, cor=cor); acaba_vidro(s, m, qv); dedo_sobre(s, (1.5, 1.5), -104, 1.0); s.salva(q, moldura='cbed')


def l38_0(q):
    """as mesmas manchas, antes de encostar o vidro (aula)"""
    L = pontos(78, .6, 1.6, 33, 8, 1.9); s0 = Fatia(420, 420, 72, (0, 0), 5); mm = campo(s0, L, .3)
    def cor(C, T): return tinta(tinta(C, np.full(mm.shape, .16, np.float32), '#E59A86'), .88 * mm, '#8E2C4C' if q == 'l38b0' else '#CF3B34')
    s = pele_plana(larg=72, cor=cor); s.salva(q, moldura='cbed')


def l39(q):
    if q == 'l39a': s0 = Fatia(420, 420, 60, (0, 0), 5); mm = campo(s0, pontos(130, .38, 1.15, 27, 3, 1.7), .3); s = pele_plana(cor=lambda C, T: tinta(C, .90 * mm, '#9A2440'), sem=5)
    if q == 'l39b':
        s0 = Fatia(420, 420, 60, (0, 0), 6); m = np.zeros(s0.X.shape, np.float32); g = s0.ruido(3.2, 3, 8)
        for (a, b, r) in (((-21, 13), (13, 20), 1.7), ((-23, 1), (20, 8), 2.0), ((-15, -11), (23, -4), 1.6), ((-20, -20), (8, -16), 1.35)): h = G([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1.3]); dd, t, _, _ = s0.guia([a, h, b]); m = np.maximum(m, (1 - P.sobe(np.abs(dd) + 1.6 * g, r * .55 * np.clip(4 * np.clip(t * (1 - t), 0, 1), 0, 1) ** .45, r * 1.35 * np.clip(4 * np.clip(t * (1 - t), 0, 1), .02, 1) ** .45)) * P.sobe(t, .01, .07) * P.sobe(1 - t, .01, .07))
        s = pele_plana(cor=lambda C, T: tinta(tinta(C, .80 * m, '#8B2C50'), .30 * m * P.sobe(g, -.1, .25), '#5A2A55'), sem=6)
    if q == 'l39c':
        s0 = Fatia(420, 420, 60, (0, 0), 7); an = np.arctan2(s0.Y, s0.X); r = np.hypot(s0.X / 24.5, s0.Y / 19.5) + .05 * np.sin(3 * an + .6) + .04 * np.sin(5 * an + 2) + .30 * s0.ruido(9, 3, 4); m = 1 - P.sobe(r, .60, .92); bo = (1 - P.sobe(r, .92, 1.16)) * P.sobe(r, .58, .84); g = s0.ruido(6, 3, 9)
        def cor(C, T): C = C * (1 - (.52 * bo)[..., None] * (1 - P.hexa('#D9B24A'))); C = C * (1 - (.30 * bo * P.sobe(1 - r, .0, .35))[..., None] * (1 - P.hexa('#7F9A5A'))); return tinta(tinta(C, .74 * m, '#7C3A6E'), .42 * m * P.sobe(g, -.05, .3), '#3F2B5C')
        s = pele_plana(cor=cor, sem=7)
    s.salva(q, moldura='cbed')


def b35b():
    """boca aberta com a ponta da língua no céu da boca: freio e assoalho à vista"""
    s = Fatia(420, 420, 74, (0, 0), 9); X, Y = s.X, s.Y; ama = lambda f: lambda C, T: C * (1 - f) + P.paleta(np.clip(T, 0, 1), 'mucosa_i') * f
    s.peca('parda', np.ones(X.shape, bool), 0, 0, 1, rel=1.6 * s.ruido(24, 2, 4) + 3.0 * np.exp(-((np.hypot(X / 33, Y / 29) - 1) / .2) ** 2), linha=0)
    ex = s.poli([(-31, 1), (-22, 14.5), (-11, 23.0), (-4.5, 26.2), (0, 24.8), (4.5, 26.2), (11, 23.0), (22, 14.5), (31, 1), (24, -14.5), (12, -25.0), (0, -28.2), (-12, -25.0), (-24, -14.5)]); inn = s.poli([(-27.5, 1), (-19, 12.0), (-9, 17.6), (0, 18.6), (9, 17.6), (19, 12.0), (27.5, 1), (20, -11.5), (9, -18.3), (0, -19.6), (-9, -18.3), (-20, -11.5)]); f = s.fibras(X * .03, np.ones_like(X), 5, 3, .5); s.peca('labio_p', ex, 1.5, 3.2, 3.4, rel=.16 * f, linha=.8); s.peca('goela_e', inn, -4, -2.5, 4, linha=1.)
    s.peca('mucosa', inn & s.poli([(-26, -3), (-15, -5.5), (0, -6.5), (15, -5.5), (26, -3), (22, -14), (0, -21), (-22, -14)]), -2, 1.6, 3, linha=.4, cor=ama(.62))
    for sg in (1, -1): s.peca('mucosa', s.tubo([(sg * 2.6, -9.6), (sg * 7.5, -8.6), (sg * 14, -5.6)], [1.5, 1.7, 1.0]) & inn, -.4, 1.2, 1.4, linha=.45, cor=ama(.6))
    lg = s.poli([(-14.5, -6.2), (-15.6, 1.5), (-12.4, 9.6), (-6.4, 14.4), (0, 15.6), (6.4, 14.4), (12.4, 9.6), (15.6, 1.5), (14.5, -6.2), (8, -9.4), (0, -9.8), (-8, -9.4)]); s.peca('mucosa', lg, .2, 4.2, 5., rel=.12 * s.fibras(0 * X, np.ones_like(X), 4, 6, .5), linha=1., cor=ama(.42))
    for sg in (1, -1): ve = s.tubo([(sg * 4.0, -8.6), (sg * 5.6, -3), (sg * 6.0, 3.5), (sg * 4.4, 9.8)], [1.35, 1.2, 1.0, .4]); s.peca('sangue_v', ve & lg, 3.2, .9, 1.1, linha=.3, cor=lambda C, T: C * .55 + P.paleta(np.clip(T, 0, 1), 'mucosa') * .45); s.peca('mucosa', s.tubo([(sg * 9.6, -7.0), (sg * 10.8, -1), (sg * 9.2, 6.4)], [.5, .55, .2]) & lg, 3.8, .6, .6, linha=.25, cor=ama(.42))
    s.peca('mucosa', s.poli([(-.55, 9.2), (.55, 9.2), (.9, 1), (1.5, -4.8), (4.6, -10.8), (0, -12.4), (-4.6, -10.8), (-1.5, -4.8), (-.9, 1)]), 4.2, 1.6, .9, linha=.7, cor=lambda C, T: C * .15 + P.paleta(np.clip(T + .16, 0, 1), 'mucosa_i') * .85)
    for sg in (1, -1): s.peca('mucosa', s.elip((sg * 2.3, -11.6), 1.5, 1.1), 5.4, .9, .8, linha=.5, cor=ama(.6))
    dn = lambda x, y, a, b, g: s.peca('dente', s.poli([(x + a * np.cos(t) * (1 + .16 * np.cos(4 * t) * -1) * np.cos(g) - b * np.sin(t) * np.sin(g), y + a * np.cos(t) * np.sin(g) + b * np.sin(t) * (1 + .12 * np.cos(4 * t) * -1) * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]) & ex, 3., 1.8, 1.6, linha=.7)
    for x, l in ((4.3, 4.2), (12.0, 3.3), (18.4, 3.0)):
        for sg in (1, -1): dn(sg * x, 18.9 - .021 * x * x, l, 4.4 - .02 * x, -sg * .03 * x * .55)
    for x, l in ((2.7, 2.6), (8.2, 2.8), (14.0, 3.1), (19.5, 2.8)):
        for sg in (1, -1): dn(sg * x, -19.6 + .020 * x * x, l, 3.6, sg * .03 * x * .5)
    s.peca('labio_p', ex & ~inn & (Y > 0) & (Y > 19.2 - .028 * X * X), 5.6, 2.4, 2.8, rel=.16 * f, linha=.8); s.peca('labio_p', ex & ~inn & (Y < 0) & (Y < -20.6 + .026 * X * X), 5.6, 2.8, 3.0, rel=.16 * f, linha=.8)
    s.pinta(hachura=.22, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14); br = sum(k * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k in ((-8.6, 7.5, 1.0, 2.4, .5), (8.9, 6.5, .8, 2.0, .4), (-3, -10.2, 1.2, .5, .6), (3.4, -10.4, 1., .5, .5), (-7, -24, 5, .7, .35), (0.1, 1.5, .28, 5., .55))); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32); s.salva('b35b', moldura='cbed')


def b35c():
    """palato visto de baixo: arcada de cima, pregas do palato duro, palato mole e úvula"""
    s = Fatia(420, 420, 74, (0, -2), 12); X, Y = s.X, s.Y; ama = lambda f, d=0: lambda C, T: C * (1 - f) + P.paleta(np.clip(T + d, 0, 1), 'mucosa_i') * f; s.peca('goela_e', np.ones(X.shape, bool), -6, 0, 1, linha=0, rel=.8 * s.ruido(14, 2, 4)); arco = lambda x: 25.5 - .040 * x * x - .00000 * x ** 4
    s.peca('labio_p', s.poli([(-37, 12), (-26, 26), (-10, 34), (0, 33), (10, 34), (26, 26), (37, 12), (40, 40), (0, 46), (-40, 40)]), 4, 3, 4, linha=.8, rel=.2 * s.fibras(X * .03, np.ones_like(X), 5, 3, .5)); s.peca('mucosa', s.tubo([(x, arco(x)) for x in np.linspace(-26.5, 26.5, 15)], 7.0), -1, 2.6, 3, linha=.6, cor=ama(.25))
    pal = s.poli([(-19.6, 6), (-16.6, 12.5), (-10, 18.6), (0, 21.0), (10, 18.6), (16.6, 12.5), (19.6, 6), (21, -6), (20.6, -16), (15, -23.5), (6, -26.0), (0, -26.4), (-6, -26.0), (-15, -23.5), (-20.6, -16), (-21, -6)]); fu = P.sobe(22 - Y, 0, 26); s.peca('mucosa', pal, -3.4 + 0, -2.4, 9, rel=-1.4 * np.exp(-((X / 13) ** 2)), linha=.8, cor=lambda C, T: (lambda w: C * (1 - w) + P.paleta(np.clip(T + .06, 0, 1), 'mucosa_i') * w)((.50 + .45 * fu)[..., None]))
    for y0, l, k in ((16.8, 6.5, 1.), (13.2, 9.4, 1.), (9.4, 11.0, .9), (5.6, 10.0, .6)):
        for sg in (1, -1): s.peca('mucosa', s.tubo([(sg * 1.3, y0 + .3), (sg * l * .45, y0 + .9), (sg * l, y0 - 1.6)], [.75 * k, .85 * k, .35 * k]) & pal, -3.0, 1.0, .8, linha=.35, cor=ama(.55, .05))
    s.peca('mucosa', s.elip((0, 18.4), 1.7, 2.4), -2.6, 1.5, 1.2, linha=.5, cor=ama(.55, .05)); s.peca('mucosa', s.tubo([(0, 15), (0, 2), (0, -14), (0, -22)], [.3, .35, .35, .2]), -3.3, .4, .5, linha=.12, cor=ama(.9, .05))
    s.peca('mucosa', s.poli([(-4.4, -23.6), (4.4, -23.6), (3.0, -28.5), (2.3, -32.6), (0, -34.6), (-2.3, -32.6), (-3.0, -28.5)]), -1.4, 2.6, 2., linha=.8, cor=ama(.8, .04))
    for i, (d, a, b) in enumerate(((4.4, 4.2, 3.5), (12.2, 3.3, 3.4), (19.0, 3.6, 3.9), (25.8, 3.4, 4.6), (32.4, 3.4, 4.8), (40.4, 4.9, 5.3), (50.4, 4.8, 5.2))):
        x = np.linspace(0, 40, 4000); c = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(arco(x))))]; x0 = float(np.interp(d, c, x)); y0 = arco(x0); an = np.arctan(-.080 * x0)
        for sg in (1, -1):
            g = sg * an; q = [(sg * x0 + a * np.sign(np.cos(t)) * abs(np.cos(t)) ** .8 * np.cos(g) - b * np.sign(np.sin(t)) * abs(np.sin(t)) ** .8 * np.sin(g), y0 + a * np.sign(np.cos(t)) * abs(np.cos(t)) ** .8 * np.sin(g) + b * np.sign(np.sin(t)) * abs(np.sin(t)) ** .8 * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 20, endpoint=False)]; m = s.poli(q); s.peca('dente', m, 2., 2.2, 1.7, linha=.8, rel=(-.9 * np.exp(-((((X - sg * x0) * np.sin(g) - (Y - y0) * np.cos(g)) / .9) ** 2)) if i > 2 else -.7 * np.exp(-(((X - sg * x0) * -np.sin(g) + (Y - y0) * np.cos(g) + 1.2) / 1.3) ** 2)))
    s.pinta(hachura=.22, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14); br = sum(k * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k in ((-9, -8, 1.4, 5, .28), (8.4, -6, 1.1, 4, .24), (-.9, -30, .7, 2., .5))); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32); s.salva('b35c', moldura='cbed')


def b35a():
    import olho; from olho import Olhos
    o = Olhos(640, 640, .098, (32.5, 0), 7); o.rosto(); o.olho(32.5, 1, cor_esclera='#F3DC86'); o.tudo(); F = o.F; b = o.b[0] if hasattr(o, 'b') else None; X_, Y_ = o.x - 32.5, o.y; fe = P.sobe(((X_ + 13.6) / 4) ** 2 + ((Y_ + 1.6) / 3) ** 2, .5, 1.6); dentro_ = np.interp(X_, np.linspace(-15.2, 15.4, 60), olho.Pch(*olho.CIMA, extrapolate=True)(np.linspace(-15.2, 15.4, 60))); emb = np.interp(X_, np.linspace(-15.2, 15.4, 60), olho.Pch(*olho.BAIXO, extrapolate=True)(np.linspace(-15.2, 15.4, 60))); ab = P.sobe(dentro_ - Y_, -.1, .7) * P.sobe(Y_ - emb, -.1, .7) * (np.abs(X_) < 15.2); f_ = (1 - ab)[..., None]; F.img = F.img * (1 - f_) + F.img * P.hexa('#D9AE86') / P.hexa('#FBE6D2') * f_; hh = ww = 640; ch = .4 * cena.cerdas(hh, ww, 6, 15, 31) + .6 * cena.cerdas(hh, ww, 18, 5, 32); cv = .4 * cena.cerdas(hh, ww, 6, 15, 41, True) + .6 * cena.cerdas(hh, ww, 18, 5, 42, True); u = np.linspace(0, 1, hh)[:, None]; w = u.T; f = lambda t, c: P.sobe(t - .006 - .042 * c, 0, .016); bo = f(u, ch) * f(1 - u, ch) * f(w, cv) * f(1 - w, cv); F.img = P.Folha(ww, hh, 7).img * (1 - bo[..., None]) + F.img * bo[..., None]; o.salva('b35a', 640)


if __name__ == '__main__':
    for z in sys.argv[1:]: {'l38': l38_0 if z[-1] == '0' else l38, 'l39': l39}[z[:3]](z) if z[:3] in ('l38', 'l39') else globals()[z]()
