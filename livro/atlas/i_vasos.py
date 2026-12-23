"""Vasos em corte: 13 (o que o manguito faz com a artéria), 19 (a onda de pulso), 120, 124, 127, 131..."""
import sys; from fatia import *
q = sys.argv[1]


def manguito(caso):
    c, fecha = {'cheio': (9., 1.), 'meio': (6., .74), 'vazio': (1., 0.)}[caso]; S = Fatia(430, 640, 118., (0, 88), 7); S.lob = 3.4; X, Y = S.X, S.Y
    b = P.sobe(Y, 44, 62) * (1 - P.sobe(Y, 116, 134)); b1 = P.sobe(Y, 48, 78) * (1 - P.sobe(Y, 100, 130)); L, R = -45 + c * b, 45 - c * b; esp = {'cheio': 13, 'meio': 9.5, 'vazio': 5.}[caso]
    dirv = (np.zeros_like(X), np.ones_like(X)); dentro = (X > L) & (X < R)
    # manguito dos dois lados
    y0, y1 = 52., 126.; u = np.clip((Y - (y0 + y1) / 2) / ((y1 - y0) / 2), -1, 1); ar = esp * np.sqrt(np.clip(1 - np.abs(u) ** 3.2, 0, 1)); mz = (Y > y0) & (Y < y1)
    for sg, B in ((-1, L), (1, R)):
        e = (X - B) * sg; S.peca('pano_az', mz & (e > -.6) & (e < ar + 3.6), 1., 3., 4., linha=1.1, direc=dirv); S.peca('ar', mz & (e > 1.5) & (e < ar + 1.2) & (np.abs(u) < .97), .5, 2.2 if caso != 'vazio' else .8, 5., linha=.55)
    S.peca('pele', dentro, 1.2, .8, 1.2, linha=1.1); S.peca('gordura2', (X > L + 2.4) & (X < R - 2.4), .8, .6, 2., linha=.45); k = .45 * c * b; S.peca('musculo', (X > L + 9.5 - k) & (X < R - 9.5 + k), .9, 2.4, 9., linha=.7, direc=dirv)
    ox = -12; S.peca('osso', np.abs(X - ox) < 10.5, 1.6, 2.4, 4., linha=.9, direc=dirv); S.peca('placa_g', np.abs(X - ox) < 5.6, .3, -1.2, 3., linha=.45)
    # artéria aberta ao comprido: em cima vem do ombro
    ax = 17. - .30 * c * b; w = 5.6 * (1 - fecha * b1); baixo = 1 - P.sobe(Y, 52, 66)
    if caso == 'cheio': w = w * (1 - .62 * baixo)
    par = 2.3; S.peca('parede_a', np.abs(X - ax) < w + par, 2., 1.6, 1.6, linha=.85, direc=dirv, tex=False); lum = np.abs(X - ax) < np.maximum(w, .0); lum &= w > .28
    vaz = caso == 'cheio'; S.peca('intima', lum, .6, -.6, 2., linha=.55); sang = lum & (np.abs(X - ax) < w - .35); 
    if vaz: sang &= Y > 92
    S.peca('sangue', sang, .8, 1.1, 3., linha=0, direc=dirv)
    S.pinta(some=(P.sobe(Y, -3 + 0, 2) * (1 - P.sobe(Y, 173, 178))).astype(np.float32), hachura=.26, lapis=.13); cx = lambda y: float(17 - .30 * c * (P.sobe(y, 44, 62) * (1 - P.sobe(y, 116, 134)))); wy = lambda y: float(5.6 * (1 - fecha * P.sobe(y, 48, 78) * (1 - P.sobe(y, 100, 130))))
    if caso == 'cheio': S.hemacias(sang & (Y < 171), 3.0, 1.15, 5)
    if caso == 'vazio':
        S.hemacias(sang & (Y > 2) & (Y < 171), 3.3, 1.15, 5, direc=(0., 1.), densidade=.8)
        for d in (-3.1, -1.05, 1.05, 3.1): S.risco([(cx(y) + d * wy(y) / 5.6, y) for y in np.linspace(6, 168, 12)], .50, '#FFF3E8', .80, .8, claro=True)
    if caso == 'meio':
        S.hemacias(sang & (Y > 2) & (Y < 171), 3.2, 1.1, 5, densidade=.62)
        for d in (-2.6, 0, 2.6): S.risco([(cx(y) + d * wy(y) / 5.6, y) for y in np.linspace(62, 168, 12)], .50, '#FFF3E8', .80, .8, claro=True)
        for i, (dx, y, r, sg) in enumerate(((-2.3, 47, 2.3, 1), (2.4, 42, 2.4, -1), (-2.2, 33, 2.7, 1), (2.5, 26, 2.6, -1), (-2.1, 17, 2.5, 1))): t = np.linspace(0, 2 * np.pi * 1.45, 26); rr = r * (1 - .72 * t / t[-1]); S.risco([(17 + dx + sg * a * np.cos(z + .4), y + a * np.sin(z + .4)) for a, z in zip(rr, t)], .55, '#FFF3E8', .92, .6, n=90, claro=True)
    S.salva('i13-' + caso, art=1)


if q in ('cheio', 'meio', 'vazio'): manguito(q)


def onda(i):
    """19: coração à esquerda, artéria comprida até a mão; a dilatação corre"""
    from tronco import CORACAO, CORON; S = Fatia(1000, 250, 420., (0, 0), 7); X, Y = S.X, S.Y; x0 = {1: -92., 2: 12., 3: 118.}[i]
    ax = lambda x: 6. * np.exp(-((x + 150) / 34.) ** 2) - 4.; r0 = np.interp(X, [-150, -60, 160], [10.5, 9., 7.]); g = 7.5 * np.exp(-((X - x0) / 21.) ** 2); r = r0 + g; m = (X > -142) & (X < 172)
    eixo = 6. * np.exp(-((X + 150) / 34.) ** 2) - 4.; d = Y - eixo; S.peca('parede_a', m & (np.abs(d) < r + 3.4), 2., 2.4, 2.4, linha=1.05, direc=(np.ones_like(X), np.zeros_like(X))); S.peca('intima', m & (np.abs(d) < r), .6, -1., 2., linha=.6); sang = m & (np.abs(d) < r - .9); S.peca('sangue', sang, .8, 1.4, 5., linha=0); S.pinta(hachura=.24, lapis=.12); S.hemacias(sang, 5.2, 1.9, 5 + i, densidade=.75, direc=(1., 0.))
    S.salva(f'i19-{i}')


if q in ('onda1', 'onda2', 'onda3'): onda(int(q[-1]))
