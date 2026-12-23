"""Blocos de pele em corte: 32 (seis lesões), 33 (perda e reparo de tecido), 22 (a pele na febre), 163 a 165 e outros usam o mesmo bloco."""
import sys; from fatia import *
UX, UY, PROF, XB, FUNDO, ZD = .52, .40, 15., 17., -20., -9.


def onda_(x, a, l, f=0.): return a * np.sin(2 * np.pi * x / l + f)


class Pele(Fatia):
    """bloco: frente = corte (x, z); em cima a superfície; à direita a lateral"""
    def __init__(s, W=430, H=360, larg=47., sem=7, centro=(3.6, -5.2)): super().__init__(W, H, larg, centro, sem); s.lob = 1.9
    def base(s, hz, cor=None, epi=1.7, cornea=.34, epi_fundo=None, vasos=True, lado=True):
        X, Y = s.X, s.Y; s.hz = hz; s.topo(hz, PROF, UX, UY, -XB, XB, cor=cor)
        z0 = hz(X, np.zeros_like(X)); s.z0 = z0; s.fr = (np.abs(X) <= XB) & (Y >= FUNDO) & (Y <= z0); s.zb = (z0 - epi if epi_fundo is None else epi_fundo) - .62 * (.5 + .5 * np.sin(2 * np.pi * X / 2.5 + .6 * np.sin(X * .7))) ** 1.6; s.zd = ZD + onda_(X, .55, 11.) + onda_(X, .3, 4.7, 1.)
        if lado:
            p = (X - XB) / UX; zl = Y - p * UY; m = (p >= 0) & (p <= PROF); hl = hz(np.full_like(X, XB), np.clip(p, 0, PROF)); esc = lambda C, T: C * G([.90, .87, .86], np.float32); w = p * 1.1 + 40
            s.peca('gordura2', m & (zl >= FUNDO) & (zl <= ZD + onda_(w, .55, 11.)), .2, .8, 2., linha=.9, cor=esc); s.peca('derme', m & (zl > ZD + onda_(w, .55, 11.)) & (zl <= hl), .5, .4, 2., linha=.5, cor=esc); s.peca('epiderme', m & (zl > hl - epi - .6 * (.5 + .5 * np.sin(w * 2.5)) ** 1.6) & (zl <= hl), .7, .3, .8, linha=.5, cor=esc); s.peca('cornea', m & (zl > hl - cornea) & (zl <= hl), .8, .2, .4, linha=.5, cor=esc)
        s.peca('gordura2', s.fr & (Y <= s.zd), .2, .8, 2., linha=1.); s.peca('derme', s.fr & (Y > s.zd) & (Y <= s.zb + 1.2), .6, .3, 2., linha=.55)
        if vasos: s.vasos()
        return s
    def epiderme(s, onde=None, cornea=.34):
        X, Y = s.X, s.Y; m = s.fr & (Y > s.zb); m = m if onde is None else m & onde; s.peca('epiderme', m, .9, .5, .9, linha=.7); k = m & (Y > s.z0 - cornea); s.peca('cornea', k, 1.1, .2, .4, linha=.7); return s
    def vasos(s, r=.42, cheio=1., n=(-14, -8.6, -3.2, 2.4, 8., 13.4)):
        for i, x in enumerate(n): d = .35 * np.sin(i * 2.1); s.peca('parede_a', s.tubo([(x - 1.5, -7.6 + d), (x - .9, -5.4), (x - .55, -3.6 + d), (x, -2.9 + d), (x + .5, -3.7 + d), (x + .9, -5.6), (x + 1.9, -7.9 + d)], r * cheio) & s.fr, 1., .5, .4, linha=.35, tex=False, cor=lambda C, T, x=x: np.where((s.X > x)[..., None], C * .0 + P.paleta(np.clip(T, 0, 1), 'parede_v'), P.paleta(np.clip(T, 0, 1), 'sangue')))
        s.peca('sangue', s.tubo([(-XB, -8.1), (-9, -7.7), (0, -8.2), (9, -7.6), (XB, -8.)], .5 * cheio) & s.fr, 1., .5, .4, linha=.4); s.peca('sangue_v', s.tubo([(-XB, -9.3), (-8, -9.0), (0, -9.5), (9, -8.9), (XB, -9.3)], .62 * cheio) & s.fr, 1., .5, .4, linha=.4); return s


def domo(r, R, H, e=2.6, q=.7): return H * np.clip(1 - (np.abs(r) / R) ** e, 0, 1) ** q
def raio(x, p, x0=0., p0=0., k=1.15): return np.sqrt((x - x0) ** 2 + ((p - p0) * k) ** 2)
def tinge_(cor, f, r, a, b):
    """cor na superfície: f(r) some de a até b"""
    return lambda s: (lambda C, T: C * (1 - (f * (1 - P.sobe(raio(s.tx, s.tp), a, b)))[..., None] * (1 - P.hexa(cor))))


def lesao(q):
    s = Pele(); X, Y = s.X, s.Y; verm = lambda f, a, b, c='#D4574A': (lambda C, T: C * (1 - (f * (1 - P.sobe(raio(s.tx, s.tp) + .8 * s.ruido(3., 2, 4), a, b)))[..., None] * (1 - P.hexa(c)))); fr = lambda f, a, b, z=-6., c='#D4574A': (lambda C, T: C * (1 - (f * (1 - P.sobe(np.abs(X), a, b)) * P.sobe(Y, z - 2, z + 2))[..., None] * (1 - P.hexa(c))))
    nada = lambda x, p: np.zeros_like(x) + .10 * np.sin(x * .8) * np.cos(p * .6)
    if q == 'mancha': s.base(nada, verm(.62, 8.2, 9.6)); s.epiderme(); s.pec[-2]['cor'] = fr(.42, 8, 9.6, -9.); s.peca('derme', s.fr & (Y > -4.6) & (Y < s.zb) & (np.abs(X) < 9.4), .7, .1, 1., linha=0, cor=lambda C, T: P.paleta(np.clip(T, 0, 1), 'derme') * (1 - (.36 * (1 - P.sobe(np.abs(X), 7, 9.4)) * P.sobe(Y, -4.6, -3))[..., None] * (1 - P.hexa('#D4574A')))); s.vasos(.62, 1.15, (-7.2, -3.6, 0, 3.6, 7.2)); s.epiderme(); s.pec[-2]['cor'] = fr(.42, 8, 9.6, -9.)
    if q == 'papula':
        h = lambda x, p: domo(raio(x, p), 4.4, 2.7, 2.2, .8); s.base(h, verm(.42, 3.6, 5.2), epi_fundo=.72 * h(X, 0 * X) - 1.7); m = s.poli([(-3.9, -1.6), (-2.6, .1), (0, .95), (2.6, .1), (3.9, -1.6), (3.0, -4.2), (0, -5.0), (-3.0, -4.2)]) & s.fr; s.peca('tumor', m, .9, .5, 1.4, linha=.5); s.epiderme(); s.pec[-2]['cor'] = fr(.30, 3.6, 5.4, -9.); s.cel = m
    if q == 'nodulo':
        h = lambda x, p: domo(raio(x, p), 11., 1.15, 1.8, 1.2); s.base(h, None, epi_fundo=h(X, 0 * X) - 1.7); m = s.elip((0, -12.2), 6.9, 5.6) ; s.peca('tumor', m & s.fr, 1., 2.6, 3.2, linha=1.); s.epiderme(); s.cel = m
    if q in ('vesicula', 'pustula'):
        R, H_ = (3.7, 2.9) if q == 'vesicula' else (3.9, 3.0); h = lambda x, p: domo(raio(x, p), R, H_, 2.4, .62); s.base(h, (verm(.20, 3.2, 4.8) if q == 'vesicula' else None), epi_fundo=np.zeros_like(X) - 1.9); 
        if q == 'pustula': s.pec[0]['cor'] = lambda C, T: (lambda r: (C * (1 - (.62 * P.sobe(r, 2.9, 3.9) * (1 - P.sobe(r, 5.2, 8.)))[..., None] * (1 - P.hexa('#D0493D')))) * (1 - (.80 * (1 - P.sobe(r, 2.6, 3.6)))[..., None]) + P.hexa('#F2DF9A') * (.80 * (1 - P.sobe(r, 2.6, 3.6)))[..., None])(raio(s.tx, s.tp))
        else: s.pec[0]['cor'] = lambda C, T: (lambda w: C * (1 - w) + P.hexa('#F3F1DC') * (.75 + .3 * T[..., None]) * w)((.58 * (1 - P.sobe(raio(s.tx, s.tp), 2.7, 3.7)))[..., None])
        s.epiderme(); 
        if q == 'pustula': s.pec[-2]['cor'] = fr(.42, 5, 8, -9.)
        s.peca('soro' if q == 'vesicula' else 'pus', s.encolhe(s.fr & (Y > -.95 - .10 * np.cos(X)) & (np.abs(X) < R - .35), .42) & (Y < s.z0 - .55), .3, .9, 1.4, linha=.7)
    if q == 'bolha': h = lambda x, p: domo(raio(x, p), 10.6, 6.6, 2.5, .60); s.base(h, None, epi_fundo=np.zeros_like(X) - 1.5); s.pec[0]['cor'] = lambda C, T: (lambda w: C * (1 - w) + P.hexa('#F6F3DE') * (.72 + .34 * T[..., None]) * w)((.62 * (1 - P.sobe(raio(s.tx, s.tp), 8.8, 10.6)))[..., None]); s.epiderme(); s.peca('soro', s.fr & (Y > -1.7 - .16 * np.cos(X * 1.1)) & (np.abs(X) < 10.2) & (Y < s.z0 - 1.05), .3, 1.2, 3., linha=.75)
    if q == 'erosao': h = lambda x, p: -1.75 * (1 - P.sobe(raio(x, p) + .5 * np.sin(3 * np.arctan2(p, x)), 7.4, 8.2)); s.base(h, None, epi_fundo=0 * X - 1.7); s.pec[0]['cor'] = lambda C, T: (lambda w: C * (1 - w) + P.paleta(np.clip(T + .1 * s.ruido(1.2, 2, 6), 0, 1), 'mucosa') * w)((.92 * (1 - P.sobe(raio(s.tx, s.tp) + .5 * np.sin(3 * np.arctan2(s.tp, s.tx)), 7.3, 7.9)))[..., None]); s.epiderme(np.abs(X) > 7.6)
    if q == 'ulcera': f = lambda x, p: raio(x, p) + .5 * np.sin(3 * np.arctan2(p, x) + .4); h = lambda x, p: -6.4 * (1 - P.sobe(f(x, p), 5.6, 8.4)); s.base(h, None, epi_fundo=0 * X - 1.7); s.pec[0]['cor'] = lambda C, T: (lambda r: (lambda w, g: C * (1 - w) + (P.paleta(np.clip(T - .06 + .3 * s.ruido(1.4, 2, 6), 0, 1), 'mucosa') * (1 - g) + P.hexa('#E9CF90') * g) * w)((.96 * (1 - P.sobe(r, 7.7, 8.3)))[..., None], (.55 * P.sobe(s.ruido(3.2, 2, 14) + .5, .55, .8) * (1 - P.sobe(r, 4.6, 6.2)))[..., None]))(f(s.tx, s.tp)); s.epiderme(np.abs(X) > 7.9)
    if q == 'fissura': h = lambda x, p: -6.2 * np.exp(-((x - .5 * np.sin(p * .55)) / .62) ** 2) * (1 - P.sobe(p, 10.5, 13.)); s.base(h, None, epi_fundo=0 * X - 1.7); s.pec[0]['cor'] = lambda C, T: (lambda d: C * (1 - (.75 * np.exp(-(d / .95) ** 2) * (1 - P.sobe(s.tp, 11, 13.2)))[..., None] * (1 - P.hexa('#8F342B'))))(s.tx - .5 * np.sin(s.tp * .55)); s.epiderme(np.abs(X) > .80)
    if q == 'escama':
        s.base(nada, verm(.34, 9., 11.)); s.epiderme(); R_ = np.random.default_rng(4)
        for i, (x, p) in enumerate(((-6.5, 9.4), (1.6, 10.2), (8.2, 8.6), (-9.2, 5.2), (-2.4, 5.8), (4.6, 5.4), (-6.0, 1.8), (.8, 1.9), (7.4, 1.6))): c = G([x + p * UX, p * UY]); a = 3.1; t = np.linspace(0, 2 * np.pi, 9, endpoint=False); k = R_.uniform(.78, 1.12, 9); q_ = [(c[0] + a * k[j] * np.cos(z), c[1] + .52 * a * k[j] * np.sin(z) + (.75 if np.cos(z) > .2 else 0.)) for j, z in enumerate(t)]; m = s.poli(q_); s.peca('cornea', m, 1.6, .9, 1.2, rel=.18 * (X - c[0]), linha=.85)
        for x0, x1, up in ((-12.6, -7.2, 1.5), (-4.6, .8, 1.9), (3.4, 8.8, 1.4)): s.peca('cornea', s.tubo([(x0, .05), ((x0 + x1) / 2, .22), (x1, up)], [.30, .26, .10]), 1.8, .4, .4, linha=.8)
    if q == 'crosta':
        f = lambda x, p: raio(x, p) + .6 * np.sin(3 * np.arctan2(p, x) + 1.); bu = lambda x, p: .42 * np.sin(x * 1.7 + 1.1 * np.sin(p * 1.3)) + .34 * np.sin(p * 2.1 + x); h = lambda x, p: (1.9 + bu(x, p)) * (1 - P.sobe(f(x, p), 6.6, 7.9)); s.base(h, None, epi_fundo=0 * X - 1.7); s.pec[0]['cor'] = lambda C, T: (lambda r: (lambda w: (C * (1 - (.35 * (1 - P.sobe(r, 8, 10.4)))[..., None] * (1 - P.hexa('#D4574A')))) * (1 - w) + P.paleta(np.clip(T + .55 * s.ruido(1.3, 2, 6), 0, 1), 'crosta') * w)((1 - P.sobe(r, 7.1, 7.9))[..., None]))(f(s.tx, s.tp)); s.epiderme(np.abs(X) > 7.5); s.peca('mucosa', s.fr & (np.abs(X) < 7.6) & (Y > -3.0 + .3 * np.sin(X)) & (Y < -.6), .7, .3, 1., linha=.4); s.peca('crosta', s.fr & (np.abs(X) < 7.7) & (Y > -1.0 + .22 * np.sin(X * 1.6)), 1.2, .8, 1., rel=.5 * s.ruido(1.4, 2, 8), linha=.95)
    if q == 'queloide':
        h = lambda x, p: domo(np.sqrt(x ** 2 + (np.maximum(p - 9.5, 0) * 2.2) ** 2), 11.5, 5.4, 2.1, .85); s.base(h, None, epi_fundo=h(X, 0 * X) - 1.15); s.pec[0]['cor'] = lambda C, T: (lambda r: C * (1 - (.40 * (1 - P.sobe(r, 9.6, 12.)))[..., None] * (1 - P.hexa('#D86F63'))))(np.sqrt(s.tx ** 2 + (np.maximum(s.tp - 9.5, 0) * 2.2) ** 2)); m = s.poli([(-11.4, -1.2), (-8, 2.4), (0, 4.6), (8, 2.4), (11.4, -1.2), (8.5, -6.3), (0, -7.6), (-8.5, -6.3)]) & s.fr
        g = 2.2 * np.sin(X * .42 + .9 * np.sin(Y * .8)) + .8 * np.sin(Y * 1.3); s.peca('derme_f', m, .8, .7, 2., linha=.55, direc=(np.cos(g * .45), np.sin(g * .45)), rel=.30 * s.fibras(np.cos(g * .45), np.sin(g * .45), 4.5, 31, .22)); s.zb = h(X, 0 * X) - 1.15 - .12 * np.sin(X * 2); s.epiderme()
    s.pinta(hachura=.24, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.10)
    if getattr(s, 'cel', None) is not None: s.hemacias(s.cel & s.fr, 1.25, .42, 9, cor=('#D9B3C2', '#94607F', '#5D3550'), folga=.6, achata=(.8, 1.), forca=.62)
    if q == 'queloide': s.risco([(-.15, 5.0), (.12, 2.2), (-.1, -.8), (.1, -3.6), (0, -6.2)], .34, '#8F342B', .85)
    if q == 'mancha': pass
    s.salva({'mancha': 'i32-1', 'papula': 'i32-2', 'nodulo': 'i32-3', 'vesicula': 'i32-4', 'bolha': 'i32-5', 'pustula': 'i32-6', 'erosao': 'i33-1', 'ulcera': 'i33-2', 'fissura': 'i33-3', 'escama': 'i33-4', 'crosta': 'i33-5', 'queloide': 'i33-6'}[q])


def febre(sobe):
    """22: a pele quando a febre sobe (vasos finos, pelo em pé, seca) e quando ela cede (vasos cheios, pelo deitado, suor)"""
    s = Pele(W=430, H=400, larg=47., centro=(3.6, -2.6), sem=9); X, Y = s.X, s.Y; xp = -8.2; h = (lambda x, p: 1.5 * np.exp(-(raio(x, p, xp + .4, 2.2) / 2.1) ** 2) + .10 * np.sin(x * .8) * np.cos(p * .6)) if sobe else (lambda x, p: .10 * np.sin(x * .8) * np.cos(p * .6)); s.base(h, tinge_('#E4654F', .30, None, 40, 41)(s) if not sobe else None, vasos=False); fr = s.fr
    s.vasos(.36 if sobe else .72, .48 if sobe else 1., (-14.6, -3.4, .8, 13.6) if not sobe else (-14.6, -3.4, 1.2, 13.6))
    # folículo, pelo e músculo eretor
    a, b = (G([xp + .1, 1.4]), G([xp - .8, -10.4])) if sobe else (G([xp - .6, 0.]), G([xp + 3.0, -9.6])); m_ = (a * .52 + b * .48); s.epiderme()
    s.peca('epiderme', s.tubo([a + G([0, .2]), a * .65 + b * .35, a * .25 + b * .75, b], [.95, .80, .95, 1.75]) & (fr | (Y > s.z0 - .1) & (Y < s.z0 + .2)), 1.2, .9, 1., linha=.8); s.peca('mucosa', s.elip(b - G([0, .5]), .62, .85), 2., .5, .5, linha=.4)
    ate = G([xp + 5.9, -2.0]) if sobe else G([xp - 5.6, -2.0]); de = a * .36 + b * .64 + G([.7 if sobe else -.7, 0]); me = .5 * (ate + de); s.peca('musculo', s.tubo([de, me, ate], [.55, .95 if sobe else .42, .42 if sobe else .32]) & fr, 1.5, .9, .8, linha=.7, direc=tuple((ate - de) / np.linalg.norm(ate - de)))
    v = (a - b) / np.linalg.norm(a - b); pt = [b, a * .5 + b * .5, a, a + v * 5 + G([0, .0]), a + v * 9.2 + G([.5, .2])] if sobe else [b, a * .5 + b * .5, a, a + G([-3.4, 2.6]), a + G([-8.0, 3.1])]
    # glândula de suor: novelo e ducto até a superfície
    gx = 7.4; du = [(gx + 1.1, -10.9), (gx + .4, -9.4), (gx - .5, -7.6), (gx + .5, -5.6), (gx - .35, -3.8), (gx + .3, -2.0), (gx, .15)]; f = 1. if not sobe else .84; T_ = np.linspace(0, 1, 240); no = np.stack([gx + .2 + 2.0 * np.cos(2 * np.pi * 1.0 * T_ + 2.4) + 1.15 * np.cos(2 * np.pi * 5.0 * T_), -13.0 + 1.35 * np.sin(2 * np.pi * 1.0 * T_ + 2.4) + 1.05 * np.sin(2 * np.pi * 5.0 * T_)], 1)
    for k in range(0, 240, 20):
        q = [tuple(z) for z in no[k:k + 24:4]]; s.peca('mucosa', s.tubo(q, .52 * f) & fr, 1.6 + .02 * k / 20, .8, .5, linha=.6)
        if not sobe: s.peca('agua', s.tubo(q, .24) & fr, 2.2 + .02 * k / 20, .3, .3, linha=0)
    s.peca('mucosa', s.tubo(du, .56 * f) & fr, 2.6, .7, .6, linha=.7)
    s.peca('agua' if not sobe else 'branca', s.tubo(du, .30 if not sobe else .15) & fr, 3.2, .3, .3, linha=.2)
    s.pinta(hachura=.24, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.10); s.risco(pt, .74, '#4A3022', .95, .25)
    if sobe:
        for dx, dp in ((9.6, 8.), (-1.6, 9.2), (4.2, 4.6)): x, y = xp + dx + dp * UX + 7.5, dp * UY + .2; s.risco([(x, y), (x + .1, y + 3), (x + .5, y + 6.2)], .42, '#5A3D2C', .85, .3)
    else:
        for dx, dp in ((9.6, 8.), (-1.6, 9.2)): x, y = xp + dx + dp * UX + 5.5, dp * UY + .2; s.risco([(x, y), (x - 2.2, y + 1.5), (x - 5.6, y + 1.9)], .42, '#5A3D2C', .85, .3)
        for c, r in (((gx, 1.25), 1.35), ((gx + 6.4, 3.6), 1.1), ((gx - 3.8, 2.4), .85), ((gx + 3.2, 5.2), .8), ((gx + 10.2, 5.6), .95), ((gx - 7.8, 4.9), .8)): s.gota(c, r)
    s.salva('i22-' + ('1' if sobe else '2'))


if __name__ == '__main__': [febre(z == 'febre1') if z[:5] == 'febre' else lesao(z) for z in sys.argv[1:]]
