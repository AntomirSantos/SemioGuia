"""Cortes de artéria e veia (120, 124, 127, 131, 132). uso: i_cortes_vasc.py livre|placa|fechada | bomba1|bomba2|bomba3 | trombo | embolia|trombose | aneurisma"""
import sys, os
import numpy as np, pintura as P
from fatia import Fatia
G = np.array; q = sys.argv[1]
P.CORES.update({'musc_v': ['#F3A794', '#DB7563', '#B64A3E', '#7F2B25', '#4C1613'], 'musc_m': ['#F6C4B2', '#E3A08C', '#C27B69', '#8E5145', '#57302A'], 'musc_p': ['#FBE9DF', '#F0D2C3', '#D6AE9D', '#A67F70', '#6E5148'], 'lum_a': ['#FF9C87', '#F0604B', '#CF3625', '#8F1B12', '#560D08'], 'lum_vz': ['#C5D5E8', '#93AECD', '#6487AE', '#3F5F85', '#243B57'], 'par_v': ['#E9EEF4', '#C3D0DF', '#92A8C1', '#5F7893', '#394C62'], 'coag': ['#B0605A', '#7E3434', '#561D20', '#351013', '#1D0709'], 'placa_c': ['#FFF6CE', '#F7E09A', '#E4BE62', '#A98334', '#6B501B'], 'par_a2': ['#FFD3C4', '#F2A48F', '#D97661', '#A24A3A', '#692A20'], 'valv': ['#F7F9FC', '#DCE5EF', '#B0C1D4', '#76899F', '#46566A']})
suave = lambda x, a, b: P.sobe(x, a, b)


def lado(x, ys): return [(x(y), y) for y in ys]


def tubo_v(S, c, r, y0=-90., y1=90.):
    """máscara de um canal vertical: centro c(y) e meia largura r(y)"""
    return (np.abs(S.X - c(S.Y)) < r(S.Y)) & (S.Y > y0) & (S.Y < y1)


def fibra(S, x, n, cor, forca=.36):
    """feixes do músculo, em traços longos"""
    for i in range(n): S.risco([(x(i, y), y) for y in np.linspace(-60, 60, 40)], .42 if i % 2 else .62, cor, forca * (1 if i % 2 else .8))


def arteria(q):
    """artéria da perna ao comprido, com o músculo do lado"""
    W, H = 520, 760; S = Fatia(W, H, 74., (4., 0.), {'livre': 3, 'placa': 5, 'fechada': 8}[q]); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); c = lambda y: -13 + 1.2 * np.sin(y / 24.); R = lambda y: 10.5 + 0 * y; m_ = {'livre': 'musc_v', 'placa': 'musc_m', 'fechada': 'musc_p'}[q]
    S.peca('gordura2', X > -40, 0., 1.2, 4., linha=0, nome='fundo'); xm = 7.5 + 1.6 * np.sin(Y / 17.); S.peca(m_, X > xm, 1.2, 3.4, 7., linha=1.1, direc=(.10 * um, um), nome='musculo')
    par = np.abs(X - c(Y)) < R(Y) + 3.4; S.peca('par_a2', par, 3., 2.4, 3.4, linha=1.2, direc=(ze, um), nome='parede')
    # colaterais: saem acima do bloqueio e voltam abaixo dele
    if q == 'fechada':
        for i, (dx, am, r) in enumerate(((11.5, 2.4, 1.9), (17.5, 3.0, 1.5), (-10.5, 1.9, 1.6))):
            t = np.linspace(0, 1, 60); yy = 41 - 82 * t; s_ = 1 if dx > 0 else -1; xx = c(yy) + s_ * 10.5 + dx * np.sin(np.pi * t) ** .55 + am * np.sin(t * (21 + 3 * i)) * np.sin(np.pi * t) ** .5; S.peca('par_a2', S.tubo(list(zip(xx, yy)), r + .8), 5. + .3 * i, 1.6, 1.8, linha=1., nome=f'col{i}', tex=False); S.peca('lum_a', S.tubo(list(zip(xx, yy)), r), 5.2 + .3 * i, .8, 1.4, linha=.4, nome=f'cl{i}', tex=False)
    luz = np.abs(X - c(Y)) < R(Y); S.peca('lum_a', luz, 4., -2.2, 9., linha=.9, nome='luz', tex=False)
    if q != 'livre':
        k = .60 if q == 'placa' else .80; f = lambda y, a=1.: np.exp(-((y - 2) / 21.) ** 4) * a; e = c(Y) - R(Y) + 2 * R(Y) * k * .62 * f(Y); d = c(Y) + R(Y) - 2 * R(Y) * k * .40 * f(Y - 3); irr = .8 * np.sin(Y / 3.1) * f(Y); S.peca('placa_c', luz & ((X < e + irr) | (X > d + .6 * irr)) & (np.abs(Y - 2) < 30), 5., 2.6, 4., linha=1., nome='placa')
        if q == 'fechada': S.peca('coag', luz & (X > e + irr - .2) & (X < d + .6 * irr + .2) & (np.abs(Y - 9) < 17 + 1.6 * np.cos((X + 13) / 3.4)), 6., 2.4, 4., linha=1., nome='coagulo')
    S.pinta(hachura=.22, lapis=.10); fibra(S, lambda i, y: 12.5 + 4.6 * i + 1.4 * np.sin(y / 15. + .5 * i), 7, {'livre': '#7A2B22', 'placa': '#8E5145', 'fechada': '#A67F70'}[q])
    m = luz.copy()
    if q != 'livre': m &= ~((X < e + irr + .9) & (np.abs(Y - 2) < 31)) & ~((X > d + .6 * irr - .9) & (np.abs(Y - 2) < 31))
    if q == 'fechada': m &= np.abs(Y - 9) > 19
    S.hemacias(S.encolhe(m, 1.2), 4.1, 1.75, 4, densidade=.8 if q != 'fechada' else .62); S.salva('i120-' + q, moldura='cb')


def veia(q):
    """veia da perna com válvulas, entre dois ventres da panturrilha"""
    W, H = 520, 760; S = Fatia(W, H, 74., (0., 0.), 11); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); dil = q == 'bomba3'; aper = q == 'bomba1'
    c = (lambda y: 4.2 * np.sin(y / 15. + .6)) if dil else (lambda y: 0. * y); r = (lambda y: 13.2 + 1.8 * np.sin(y / 11.)) if dil else ((lambda y: 9.4 - 4.6 * np.exp(-((y + 6) / 17.) ** 2)) if aper else (lambda y: 9.4 + 0 * y))
    S.peca('gordura2', X > -40, 0., 1., 4., linha=0, nome='fundo')
    for s in (-1, 1):
        b = (c(Y) + s * (r(Y) + (2.6 if aper else 4.6) + (0 if aper else 1.2 * np.exp(-((Y) / 26.) ** 2)))); m = (X * s > b * s); S.peca('musc_v', m, 1.4, 5.5 if aper else 3.0, 11. if aper else 7., linha=1.2, direc=(s * (-.35 if aper else -.06) * np.tanh(Y / 18.) * um, um), nome=f'musc{s}')
    par = np.abs(X - c(Y)) < r(Y) + 2.1; S.peca('par_v', par, 3., 2., 2.4, linha=1.2, direc=(ze, um), nome='parede'); luz = np.abs(X - c(Y)) < r(Y); S.peca('lum_vz', luz, 4., -2., 9., linha=.8, nome='luz', tex=False)
    V = (24., -26.)
    for j, y0 in enumerate(V):
        for s in (-1, 1):
            # cada aba nasce na parede e termina livre, mais para cima
            c0, r0 = float(c(y0)), float(r(y0)); ab = {'bomba1': [(.98, -7), (.93, -1), (.84, 5), (.80, 10.5)] if j == 0 else [(.98, -7), (.90, -1.5), (.66, 3.5), (.40, 8)], 'bomba2': [(.98, -7), (.74, -5), (.40, 0.), (.10, 7.), (.055, 10.5)], 'bomba3': [(.99, -6), (.86, -3), (.66, 2), (.50, 8)]}[q]
            if aper and j == 1: ab = [(.98, -7), (.74, -5), (.40, 0.), (.10, 7.), (.055, 10.5)]      # a de baixo fecha quando o músculo aperta
            pts = [(float(c(y0 + dy)) + s * float(r(y0 + dy)) * f, y0 + dy) for f, dy in ab]; S.peca('valv', S.tubo(pts, [1.35, 1.15, .95, .75, .6][:len(pts)]), 6., 1.4, 1.2, linha=1.1, nome=f'v{j}{s}', tex=False)
    S.pinta(hachura=.22, lapis=.10); [fibra(S, lambda i, y, s=s: s * (float(r(y)) + 7.5 + 4.8 * i + (1.6 + .5 * i) * (1 if aper else .2) * np.cos(y / 16.)) + float(c(y)), 5, '#7A2B22') for s in (-1, 1)]; S.salva('i124-' + q, moldura='cb')


def trombo():
    """a veia funda aberta ao comprido: coágulo preso à parede, ponta solta balançando"""
    W, H = 640, 760; S = Fatia(W, H, 78., (0., 0.), 21); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); c = lambda y: 1.5 * np.sin(y / 26.); r = lambda y: 14.5 + .8 * np.sin(y / 15.)
    S.peca('musc_v', X > -60, 0., 2., 9., linha=0, direc=(.08 * um, um), nome='musc')
    S.peca('par_v', np.abs(X - c(Y)) < r(Y) + 2.6, 2., 2.4, 2.8, linha=1.3, direc=(ze, um), nome='parede'); luz = np.abs(X - c(Y)) < r(Y); S.peca('lum_vz', luz, 3., -2.6, 12., linha=.9, nome='luz', tex=False)
    corpo = S.poli([(-13.6, -46), (-13.4, -30), (-13.6, -10), (-12.8, 2), (-8, 7), (-4.5, 14), (-4.2, 22), (-1.5, 30), (1.2, 33.5), (3.4, 31.5), (2.4, 25), (2.2, 16), (4.6, 7), (6.8, -4), (6.2, -16), (7.6, -28), (5.6, -40), (-2, -47)]) & luz; S.peca('coag', corpo, 6., 5., 7., linha=1.3, nome='coagulo')
    S.pinta(hachura=.24, lapis=.12); [fibra(S, lambda i, y, s=s: s * (20.5 + 4.4 * i + 1.1 * np.sin(y / 14. + i)), 5, '#7A2B22') for s in (-1, 1)]
    for i in range(5): S.risco([(-11 + 15 * t, -38 + 9.5 * i + 3 * np.sin(3.1 * t)) for t in np.linspace(0, 1, 16)], .5, '#D08A80', .30, claro=True)
    S.hemacias(S.encolhe(luz & ~S.engorda(corpo, 1.4), 1.2), 4.4, 1.7, 6, densidade=.45, forca=.45); S.salva('i127-trombo', moldura='cbed')


def bifurca(q):
    """artéria da coxa com a bifurcação embaixo: êmbolo preso na bifurcação, ou coágulo sobre a placa"""
    W, H = 560, 760; S = Fatia(W, H, 80., (0., 0.), 5 if q == 'embolia' else 9); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); emb = q == 'embolia'; R, r = 9.6, 6.6; S.peca('gordura2', X > -60, 0., 1., 4., linha=0, nome='fundo')
    tr = [(0, 60), (0, 20), (0, -14)]; ra = lambda s: [(s * 1.0, -8), (s * 5.0, -19), (s * 11.5, -33), (s * 17., -60)]; esp = 2.6 if emb else 5.0
    fora = S.tubo(tr, R + esp) | S.tubo(ra(-1), r + esp * .92) | S.tubo(ra(1), r + esp * .92); luz = S.tubo(tr, R) | S.tubo(ra(-1), r) | S.tubo(ra(1), r); S.peca('par_a2', fora, 3., 2.6, 3.4, linha=1.3, direc=(ze, um), nome='parede'); S.peca('lum_a', luz, 4., -2.4, 9., linha=.9, nome='luz', tex=False); m = luz.copy()
    if emb: co = S.poli([(-9.4, -4), (-7, 6), (0, 9.5), (7.4, 5.5), (9.4, -4), (9.8, -14), (12.2, -23), (7.8, -24.5), (4.0, -19.5), (0, -16.5), (-4.0, -19.5), (-7.6, -24.0), (-12, -22), (-9.8, -14)]) & luz; pl = np.zeros_like(co)
    else:
        def placa(s, y0, a, h): return luz & (np.abs(Y - y0) < h * 1.75) & (X * s > R - 2 * R * a * np.exp(-np.abs((Y - y0) / h) ** 2.6) + .7 * np.sin(Y / 2.7) * np.exp(-np.abs((Y - y0) / h) ** 2.6) + .15)
        pl = placa(-1, 16, .40, 15) | placa(1, 18, .30, 13) | placa(1, -2, .22, 5.5) | (S.tubo([(-16.6, -33), (-19.6, -43), (-22.8, -55)], [1.2, 3.4, 1.2]) & luz) | placa(-1, 47, .16, 8); S.peca('placa_c', pl, 5., 2.4, 3.6, linha=1., nome='placas'); co = luz & ~pl & (np.abs(Y - 20) < 17 + 1.6 * np.cos(X / 3.4))
    S.peca('coag', co, 6., 4.2, 6., linha=1.3, nome='coagulo'); S.pinta(hachura=.22, lapis=.10); m &= ~S.engorda(co | pl, 1.2); S.hemacias(S.encolhe(m & (Y > (0 if emb else 20)), 1.2), 4.2, 1.75, 4, densidade=.85); S.hemacias(S.encolhe(m & (Y < (-10 if emb else 5)), 1.2), 4.2, 1.6, 7, densidade=.25)
    for i in range(3): S.risco([(-7 + 14 * t, (-6 if emb else 10) + 5.5 * i + 2 * np.sin(3.1 * t)) for t in np.linspace(0, 1, 16)], .5, '#D08A80', .28, claro=True)
    S.salva('i131-' + q, moldura='cb')


def aneurisma():
    """poplítea dilatada, com trombo grudado na parede e pedaços descendo"""
    W, H = 640, 640; S = Fatia(W, H, 72., (0., 0.), 31); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); c = lambda y: 0 * y; r = lambda y: 6.2 + 14.5 * np.exp(-(np.abs((y - 4) / 17.)) ** 2.6); S.peca('gordura2', X > -60, 0., 1., 4., linha=0, nome='fundo'); S.peca('par_a2', np.abs(X) < r(Y) + 2.4, 3., 2.6, 3.2, linha=1.4, direc=(ze, um), nome='parede'); luz = np.abs(X) < r(Y); S.peca('lum_a', luz, 4., -2.6, 10., linha=.9, nome='luz', tex=False)
    d = r(Y) - np.abs(X); tr = luz & (d < 6.6 * np.exp(-(np.abs((Y - 3) / 16.)) ** 4) * (1 + .22 * np.sin(Y / 2.6 + 2 * (X > 0)))) & (np.abs(Y - 3) < 19); S.peca('coag', tr, 6., 3., 3.4, linha=1.2, nome='trombo'); fr = [((-1.6, -19), 2.0, 1.5, 20), ((2.0, -26), 1.6, 1.2, -30), ((-1.0, -33), 1.3, 1.0, 10)]
    for i, (a, u, v, g) in enumerate(fr): S.peca('coag', S.elip(a, u, v, g), 7., 1.6, 1.4, linha=1.1, nome=f'frag{i}')
    S.pinta(hachura=.22, lapis=.10); m = luz & ~S.engorda(tr, 1.); 
    for a, u, v, g in fr: m &= ~S.elip(a, u + 1.4, v + 1.4, g)
    S.hemacias(S.encolhe(m, 1.), 4., 1.6, 4, densidade=.8); S.salva('i132-aneurisma', moldura='cbed')


{'livre': arteria, 'placa': arteria, 'fechada': arteria, 'bomba1': veia, 'bomba2': veia, 'bomba3': veia, 'embolia': bifurca, 'trombose': bifurca}[q](q) if q not in ('trombo', 'aneurisma') else {'trombo': trombo, 'aneurisma': aneurisma}[q]()
