"""Mama em corte: ligamentos e covinha (163), casca de laranja (164), dois nódulos (165), ductos (166).
uso: i_mama.py s163a | s163b | s164a | s164b | s165a | s165b | s166a | s166b"""
import sys, os
from fatia import *
from i_pele import Pele
P.CORES.update({'musc_c': ['#F2B9A8', '#DC8570', '#B95848', '#833630', '#4F1D1B'], 'lobulo': ['#FBD9D2', '#F0AFA5', '#DB857B', '#AB584F', '#6B2F2A'], 'duto_m': ['#FFE9E2', '#F8CBBF', '#E5A08F', '#B46D5D', '#73392E'], 'coop': ['#FFFFFF', '#F5EEDF', '#DCCFB6', '#A8987C', '#665843'], 'pele_c': ['#FCE3D2', '#F5C9AF', '#E2A684', '#B07656', '#704832'], 'areola': ['#EFB49E', '#DA8F78', '#B9695A', '#88443B', '#542622'],
                'carc': ['#FFFBF2', '#EEE2D0', '#CDBBA4', '#93806B', '#54463A'], 'linf': ['#F6FBEA', '#DDEBC6', '#B7CE9A', '#7F9A64', '#4A5E38'], 'sangue_g': ['#F28C7C', '#D4483C', '#A92A25', '#741716', '#430B0B'], 'verde_g': ['#E9F0B8', '#BFD07C', '#8CA24C', '#5D7029', '#374412'], 'benig': ['#FDE7E2', '#F5C5BE', '#E09C95', '#AD6660', '#6B3734'], 'lume': ['#FFFCF4', '#FBF0E0', '#EBD9C0', '#BDA587', '#7A664F'], 'fio_c': ['#FFFFFF', '#EFE7D8', '#CFC2AB', '#968872', '#5A4F40']})
FIN = int(os.environ.get('FINO', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
lin = lambda a, b, t: tuple(G(a, float) * (1 - t) + G(b, float) * t)


def osso_(s, m, base, amp=3., raio=3., k=1.6, esc=1.7, forca=.30, nome=None):
    f = P.sobe(s.ruido(esc, 2, 31), .02, .22); e = P.borra(s.encolhe(m, k).astype(np.float32), .5 / s.mm); q = f * e
    return s.peca('osso_e', m, base, amp, raio, rel=-1.0 * q, linha=1.1, cor=lambda C, T: C * (1 - (forca * q)[..., None] * (1 - P.hexa('#B5674C'))), nome=nome)


def lobos(s, m, passo=2.6, sem=3, alto=1.):
    """relevo de cachinho de lóbulos"""
    l, t, b = s.celulas(passo, sem); return alto * b


def espinhosa(s, c, R, n=11, longo=1.6, sem=2):
    """massa dura de borda irregular, com prolongamentos finos que entram no tecido em volta"""
    g = np.random.default_rng(sem); th = np.arctan2(s.Y - c[1], s.X - c[0]); r = np.hypot(s.X - c[0], s.Y - c[1]); q = 1 + .13 * np.sin(3 * th + 1) + .10 * np.sin(5 * th + 2.) + .06 * np.sin(9 * th) + .05 * np.sin(14 * th + .5); m = r < R * q
    for i in range(n):
        a = 2 * np.pi * (i + g.uniform(-.32, .32)) / n; L_ = R * g.uniform(1.15, longo); cu = g.uniform(-.30, .30); p = lambda k, d: (c[0] + R * k * np.cos(a + d), c[1] + R * k * np.sin(a + d)); e = g.uniform(.13, .24)
        m |= s.tubo([p(.7, 0), p(1.04, cu * .25), p((1.04 + L_ / R) / 2, cu * .55), p(L_ / R, cu)], [R * .28, R * e, R * e * .5, R * .025])
    return m


def s163(q):
    """mama em corte sagital, frente à esquerda. a: ligamentos soltos; b: tumor encurta dois ligamentos e afunda a pele"""
    W, H = 640, 720; s = Fatia(W, H, 128, (3, -1), 6); X, Y = s.X, s.Y; um = np.ones_like(X); pe_ = [(30, 86), (24, 70), (15, 52), (2, 36), (-14, 21), (-30, 8), (-41, -2), (-45.5, -7.5), (-46, -14.5), (-43, -22), (-35, -34), (-20, -43.5), (-2, -47.5), (13, -48.5), (21, -53), (25, -62), (27, -88)]
    c = G(s.curva(pe_, 420)); t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], 1); n = n if (n[200] @ G([1., 0])) > 0 else -n; D0 = G([-7.5, 27.])
    if q == 'b': d = np.linalg.norm(c - D0, axis=1); c = c + n * (7.6 * np.exp(-(d / 6.2) ** 2) - .8 * np.exp(-((d - 12.5) / 5.) ** 2))[:, None]
    dentro = s.poli([tuple(x) for x in c] + [(80, -88), (80, 86)], liso=False); s.peca('gordura2', dentro, 0, 1.6, 8, linha=0)
    # parede do tórax
    fas = [(37, 88), (38.5, 40), (40, 0), (40.5, -30), (39, -47), (38, -88)]; s.peca('musc_c', dentro & s.poli([(x + 4.5, y) for x, y in fas] + [(80, -88), (80, 88)], liso=False), .5, 1., 6, linha=.4, rel=.6 * s.fibras(.25 * um, um, 9, 5, .6), tex=False)
    for y in (66, 35, 4, -27, -58): osso_(s, s.elip((54.5, y), 5.2, 8.4, 8), 2.4, 2.4, 3., nome=f'cost{y}')
    pei = s.poli([(37, 88), (38.5, 40), (40, 0), (40.5, -28), (39.4, -44), (43, -50), (46.5, -40), (47.4, 0), (46.6, 40), (46, 88)]) & dentro; s.peca('musc_c', pei, 2.6, 2.2, 3.5, linha=1., rel=1.1 * s.fibras(-.03 * um, um, 16, 3, .7), tex=False, nome='peitoral')
    # lobos e ductos
    N = G([-43., -10.5]); E = [(20, 41), (28.5, 25), (32, 9), (32.5, -7), (28, -22), (16, -35)]; T_ = G([3.5, 9.5])
    for i, e in enumerate(E):
        e = G(e, float); m0 = N * .55 + e * .45 + G([0, (2.5 - i) * 1.4]); k = [tuple(N + (m0 - N) * .55), tuple(m0), tuple(m0 * .55 + e * .45), tuple(e)]; m = s.tubo(k, [.9, 3.6, 6.4, 3.4]) & dentro; m = m & (s.ruido(3.2, 2, 11 + i) > -.62); m &= (np.hypot(X - T_[0], Y - T_[1]) > 9.0) if q == 'b' else True
        s.peca('lobulo', m, 1.6, 1.6, 2.6, rel=lobos(s, m, 3.0, 4 + i, .9), linha=.7, nome=f'lobo{i}'); g = np.random.default_rng(i); s.peca('duto_m', s.tubo([tuple(N + (m0 - N) * .04), tuple(N + (m0 - N) * .5), tuple(m0), tuple(m0 * .4 + e * .6)], [1.15, 1.05, .95, .5]) & dentro, 3.2, .8, .9, linha=.7, nome=f'duto{i}')
        for j in range(4): u = .22 + .18 * j; a = m0 * (1 - u) + e * u; w = G([-(e - m0)[1], (e - m0)[0]]); w = w / np.linalg.norm(w) * (1 if j % 2 else -1); s.peca('duto_m', s.tubo([tuple(a), tuple(a + w * 2.4 + un(e - m0) * 1.5), tuple(a + w * 4. + un(e - m0) * 3.2)], [.50, .36, .22]) & m, 2.2, .4, .5, linha=.35, nome=f'r{i}{j}')
    # ligamentos suspensores
    idx = [(np.abs(c - G(v)).sum(1)).argmin() for v in ((10, 46), (-7.5, 27), (-20, 16), (-33, 5), (-38, -30), (-22, -42.5), (0, -47.5))]; F = [(38, 56), (38.8, 32), (39.6, 17), (40, 1), (40, -14), (39.6, -29), (38.6, -42)]
    for j, (a, f) in enumerate(zip(idx, F)):
        a = c[a]; f = G(f, float)
        if q == 'b' and j in (1, 2): continue
        L_ = f - a; w = G([-L_[1], L_[0]]) / np.linalg.norm(L_); k = [tuple(a + L_ * u + w * ((2.0 * np.sin(u * 13 + j) + 1.1 * np.sin(u * 23 + 2 * j)) * np.sin(np.pi * u) ** .6)) for u in np.linspace(0, 1, 18)]; s.peca('coop', s.tubo(k, [.95, .55, .5, .55, .95]) & dentro, 4.4, .7, .7, linha=.55, nome=f'coop{j}')
    # pele, aréola e papila
    s.peca('pele_c', s.tubo([tuple(x) for x in c + n * 1.1], 1.45) & (X < 34), 5., .8, 1.4, linha=.9, nome='pele'); ar = [tuple(x) for x in (c + n * .8)[(np.abs(c[:, 1] + 11) < 15.5) & (c[:, 0] < -20)]]; s.peca('areola', s.tubo(ar, 1.35), 5.4, .7, 1.2, linha=.7, nome='areola'); s.peca('areola', s.poli([(-43.5, -5.6), (-49, -6.0), (-53.4, -8.0), (-54.4, -11.0), (-53.2, -14.0), (-49, -15.8), (-43.5, -16.0)]), 5.8, 2., 2.4, linha=1., nome='papila')
    for i in range(3): s.peca('duto_m', s.tubo([(-54.0, -9.4 - 1.6 * i), (-47, -9.2 - 1.6 * i), tuple(N + G([1.5, 1.4 - 1.4 * i]))], .55), 8., .4, .5, linha=.45, nome=f'p{i}')
    if q == 'b':
        fundo = c[np.abs(c - (D0 + n[(np.abs(c - D0).sum(1)).argmin()] * 7.6)).sum(1).argmin()]
        for j, (a, b, r) in enumerate(((fundo + G([-2.2, -1.2]), T_ + G([-3.4, 2.6]), [1.5, .8, 1.3]), (fundo + G([2.4, 1.4]), T_ + G([.6, 4.2]), [1.5, .8, 1.3]), (T_ + G([4.0, 1.6]), G([38.8, 25.]), [1.3, .7, 1.1]), (T_ + G([4., -1.8]), G([39.8, 6.]), [1.3, .7, 1.1]))): s.peca('coop', s.tubo([tuple(a), tuple((a + b) / 2), tuple(b)], r), 6.4, .9, .9, linha=.9, nome=f'preso{j}')
        m = espinhosa(s, T_, 5.6, 15, 1.75, 5); s.peca('carc', m, 6.0, 2.6, 2.6, rel=.8 * s.ruido(1.5, 3, 8), linha=1.3, nome='tumor')
    vin = (P.sobe(-X, -62, -55) * P.sobe(Y, -71, -62) * P.sobe(-Y, -69, -60)).astype(np.float32); s.pinta(hachura=.24, lapis=.12, some=vin); i1 = c[idx[1]]
    s.salva('i163' + q, pele=tuple(c[idx[0]]), lig=(12.0, 39.5) if q == 'a' else tuple((c[idx[1]] + T_) / 2 + G([2.5, 2])), covinha=tuple(i1), tumor=tuple(T_), gordura=(10, -43.5), lobo=(17, 4), duto=(-22, -8), peitoral=(43.4, -8), costela=(54.5, 4), papila=(-52, -11))


def poro_(x, p, L, prof, r): return sum(prof * np.exp(-(((x - a) ** 2 + ((p - b) * 1.05) ** 2) / r ** 2)) for a, b in L)


def s164(q):
    """bloco de pele. a: normal; b: casca de laranja, com linfáticos entupidos, derme inchada e poros presos no fundo"""
    s = Pele(520, 440, 47., 7, (3.6, -5.2 if q == 'a' else -4.2)); X, Y = s.X, s.Y; XP = (-12.4, -4.2, 4., 12.2); L = [(a, 0.) for a in XP] + [(a + 4.1, 3.9) for a in (-20.5, -12.4, -4.2, 4., 12.2)] + [(a, 7.8) for a in XP] + [(a + 4.1, 11.7) for a in (-20.5, -12.4, -4.2, 4., 12.2)] + [(a, 15.6) for a in XP]
    al = 0. if q == 'a' else 4.4; h = (lambda x, p: .08 * np.sin(x * .8) * np.cos(p * .6) - poro_(x, p, L, .55, .55)) if q == 'a' else (lambda x, p: al + .35 * np.sin(x * .7 + p * .4) - poro_(x, p, L, 3.7, 1.55))
    s.base(h, vasos=False); cp = s.pec[0]['cor']
    esc = lambda C, T: C * (1 - (np.clip(poro_(s.tx, s.tp, L, .42 if q == 'a' else .34, .5 if q == 'a' else 1.0), 0, .6))[..., None] * (1 - P.hexa('#8C4A35'))); verm_ = lambda C, T: esc(C, T) * (1 - .24 * (1 - P.hexa('#D9685A'))); s.pec[0]['cor'] = esc if q == 'a' else verm_
    if q == 'b':
        for k in s.pec:
            if k.get('mat') == 'derme' or k.get('nome') == 'derme': pass
        s.peca('derme', s.fr & (Y > s.zd) & (Y <= s.zb + 1.2), .62, .3, 2., linha=0, cor=lambda C, T: C * (1 - (.20 * P.sobe(s.ruido(2.4, 2, 5), -.3, .5))[..., None] * (1 - P.hexa('#E8978A'))))
    s.vasos(.36, 1., (-9.4, -.6, 7.8, 15.0)); s.epiderme()
    # poros (folículos) no corte
    for a in XP: z = float(h(G([a]), G([0.]))[0]); f = -6.2; s.peca('epiderme', s.tubo([(a, z - .1), (a + .15, z * .5 + f * .5), (a + .3, f)], [.62, .5, .74]) & s.fr, 1.4, .5, .6, linha=.7, nome=f'f{a}'); s.peca('cornea', s.tubo([(a, z + .2), (a + .1, z - 1.2)], [.30, .16]) & s.fr, 1.8, .2, .3, linha=.4, nome=f'g{a}')
    # linfáticos
    r = .52 if q == 'a' else 1.25; topo = -3.2 if q == 'a' else -.6
    for i, a in enumerate((-8.3, -.1, 8.1)):
        k = [(a - 2.2, topo - 1.3), (a - .6, topo), (a + 1.2, topo - .4), (a + 1.6, topo - 3.), (a + .4, -8.3), (a - .6, -12.4)]; s.peca('linf', s.tubo(k, [r * .55, r * .85, r, r * 1.05, r * 1.1, r * 1.15]) & s.fr, 2., .8, r * .8, linha=.8, nome=f'l{i}')
        if q == 'b':
            for j, u in enumerate((.60, .66, .72, .78)): z = lin((a + 1.6, topo - 3.), (a + .4, -8.3), (u - .55) * 3.4); [s.peca('carc', s.elip((z[0] + dx, z[1] + dy), .52, .46), 3.4, .6, .4, linha=.6, nome=f'c{i}{j}{dx}', cor=lambda C, T: C * P.hexa('#B98BA8')) for dx, dy in ((-.45, 0), (.42, .3))]
    s.peca('linf', s.tubo([(-17, -14.0), (-8, -13.2), (0, -13.8), (8, -13.2), (17, -13.9)], r * 1.25) & s.fr, 1.8, .8, r, linha=.8, nome='lc'); s.pinta(hachura=.22, lapis=.12); s.salva('i164' + q, poro=(XP[1], float(h(G([XP[1]]), G([0.]))[0]) - .3), linf=(1.3, topo - 1.8), derme=(-6.5, -2.2 if q == 'a' else .6), epi=(6, float(s.zb[0, 0] * 0) + (al - .8 if q == 'b' else -.8)), gordura=(-12.5, -16.5), cima=(-5, 5.5 + al))


def s165(q):
    """bloco de mama. a: nódulo liso que escorrega; b: nódulo de borda irregular, preso à pele e ao músculo"""
    s = Pele(520, 440, 47., 7, (3.6, -5.2)); X, Y = s.X, s.Y; XB, PROF, UX, UY, F = 17., 15., .52, .40, -20.; c = G([-2.4, -7.0]) if q == 'a' else G([-.6, -8.4]); hz = (lambda x, p: .10 * np.sin(x * .5) * np.cos(p * .5)) if q == 'a' else (lambda x, p: .1 * np.sin(x * .5) - 2.9 * np.exp(-(((x - c[0]) / 4.4) ** 2 + ((p - .5) / 5.) ** 2)))
    s.hz = hz; s.topo(hz, PROF, UX, UY, -XB, XB); z0 = hz(X, 0 * X); s.z0 = z0; s.fr = (np.abs(X) <= XB) & (Y >= F) & (Y <= z0); w = lambda x, k=0: -15. + .35 * np.sin(x * .5 + k)
    p = (X - XB) / UX; zl = Y - p * UY; m = (p >= 0) & (p <= PROF); hl = hz(np.full_like(X, XB), np.clip(p, 0, PROF)); esc = lambda C, T: C * G([.90, .87, .86], np.float32); um = np.ones_like(X)
    s.peca('gordura2', m & (zl <= hl - 1.4) & (zl >= F), .2, .8, 2., linha=.9, cor=esc); s.peca('musc_c', m & (zl <= w(p)) & (zl >= F), .5, .8, 2., linha=.7, cor=esc, rel=.5 * s.fibras(um, .6 * um, 8, 3, .6), tex=False); s.peca('pele_c', m & (zl > hl - 1.7) & (zl <= hl), .7, .4, .8, linha=.7, cor=esc)
    s.peca('gordura2', s.fr, .2, 1., 2., linha=1.); s.peca('musc_c', s.fr & (Y <= w(X)), .6, 1.2, 2.4, linha=.9, rel=.9 * s.fibras(um, .02 * um, 14, 4, .7), tex=False, nome='musculo')
    g = np.random.default_rng(6)
    for i, (x, y, a, b, an) in enumerate(((-12.4, -7.2, 3.4, 2.4, 20), (-8.6, -10.8, 3.2, 1.9, -14), (8.2, -5.6, 3.3, 2.2, -18), (12.6, -8.6, 3.2, 2.5, 24), (6.4, -10.9, 3.4, 1.8, 8), (13.6, -3.9, 2.2, 1.5, 0), (-13.8, -11.8, 2.2, 1.5, 0))):
        e = s.elip((x, y), a, b, an) & s.fr; e &= (np.hypot((X - c[0]) / 6.6, (Y - c[1]) / 5.0) > 1) if q == 'a' else True; s.peca('lobulo', e & (s.ruido(1.6, 2, 20 + i) > -.55), 1., 1.2, 1.3, rel=lobos(s, e, 1.25, 7 + i, .5), linha=.7, nome=f'lobo{i}'); s.peca('duto_m', s.tubo([(x - a * .8, y - .4), (x, y + .2), (x + a * .8, y + .6)], [.24, .34, .24]) & s.fr, 2.2, .3, .3, linha=.4, nome=f'du{i}')
    for i, (a, b) in enumerate((((-9.6, -1.5), (-10.8, -14.8)), ((10.4, -1.5), (9.6, -14.8)))): a, b = G(a), G(b); k = [tuple(a + (b - a) * u + G([.7 * np.sin(u * 9 + i), 0])) for u in np.linspace(0, 1, 12)]; s.peca('fio_c', s.tubo(k, [.42, .22, .22, .42]) & s.fr, 2.6, .3, .3, linha=.45, nome=f'coop{i}')
    s.peca('pele_c', s.fr & (Y > z0 - 1.7), 2.8, .5, .9, linha=.8, nome='pele'); s.peca('epiderme', s.fr & (Y > z0 - .55), 3.1, .2, .4, linha=.6, nome='epi')
    if q == 'a': s.peca('fio_c', s.elip(tuple(c), 5.5, 3.9, 6), 3.2, .4, .6, linha=.9, nome='capsula'); s.peca('benig', s.elip(tuple(c), 5.0, 3.4, 6), 3.6, 2.6, 2.8, rel=.25 * s.ruido(1.4, 2, 9), linha=.7, nome='nodulo')
    else:
        for j, (a, b, r) in enumerate((((c[0] - 1.3, c[1] + 2.6), (c[0] - 1.0, float(hz(G([c[0]]), G([0.]))[0]) - 1.4), [1.0, .5, .8]), ((c[0] + 1.5, c[1] + 2.6), (c[0] + 1.3, float(hz(G([c[0]]), G([0.]))[0]) - 1.4), [1.0, .5, .8]), ((c[0] - 1.8, c[1] - 2.6), (c[0] - 2.6, -15.6), [1.0, .55, .8]), ((c[0] + 1.6, c[1] - 2.6), (c[0] + 2.2, -15.6), [1.0, .55, .8]))): s.peca('fio_c', s.tubo([a, lin(a, b, .5), b], [v * .8 for v in r]), 3.2, .5, .5, linha=.8, nome=f'pr{j}')
        s.peca('carc', espinhosa(s, c, 3.1, 16, 1.95, 9), 3.6, 2.4, 1.6, rel=.55 * s.ruido(.9, 3, 8), linha=1.2, nome='nodulo')
    s.pinta(hachura=.22, lapis=.12); s.salva('i165' + q, nodulo=tuple(c), borda=(c[0] - 5.3, c[1] + .3), pele=(-12, -.9), covinha=(c[0], float(hz(G([c[0]]), G([0.]))[0]) + .3), gordura=(4.6, -2.7), lobo=(12.4, -8.4), musculo=(-9, -17.6), preso=(c[0] + 1.6, -4.0), presom=(c[0] + 2., -13.4))


def s166(q):
    """ductos sob a papila. a: um ducto só, com papiloma e gota de sangue; b: vários ductos largos, com líquido verde"""
    W, H = 640, 640; s = Fatia(W, H, 62, (0, -2), 4); X, Y = s.X, s.Y; um = np.ones_like(X); cont = [(-40, 5.6), (-26, 6.4), (-15, 7.4), (-9.6, 8.6), (-8.4, 11.2), (-8.8, 15), (-7.4, 18.6), (-3.4, 20.4), (0, 20.7), (3.4, 20.4), (7.4, 18.6), (8.8, 15), (8.4, 11.2), (9.6, 8.6), (15, 7.4), (26, 6.4), (40, 5.6)]; c = s.curva(cont, 260); corpo = s.poli([tuple(x) for x in c] + [(40, -50), (-40, -50)], liso=False)
    s.peca('gordura2', corpo, 0, 1.4, 6, linha=0); s.peca('derme', corpo & (s.poli([(-40, 5), (-14, 4), (-13, -6), (-17, -40), (17, -40), (13, -6), (14, 4), (40, 5), (40, 30), (-40, 30)])), .6, .8, 5., linha=0, rel=.5 * s.fibras(.12 * um, um, 9, 5, .5), tex=False)
    B = [(-6.0, 19.0, -24.5, -31), (-3.1, 20.0, -11.6, -34), (0, 20.4, .6, -35), (3.1, 20.0, 12.8, -34), (6.0, 19.0, 24.5, -31)]; pt = {}
    K = {}; larg = 1. if q == 'a' else 1.75
    for i, (x0, y0, x1, y1) in enumerate(B):
        k = [(x0, y0 + .8), (x0 * .92, 14.5), (x0 * .95, 8.), (x0 + (x1 - x0) * .16, 1.), (x0 + (x1 - x0) * .42, -9), (x0 + (x1 - x0) * .74, -21), (x1, y1)]; r = [.62, .85, 1.0, 1.9 * larg, 1.35 * larg, 1.25 * larg, 1.0 * larg]
        if q == 'a' and i == 3: r = [.62, .85, 1.1, 2.9, 2.2, 1.35, 1.0]
        K[i] = (k, [v * (1 if n > 2 else (1.0 if q == 'a' else 1.2)) for n, v in enumerate(r)]); g = np.random.default_rng(i)
        for j, (u, sd) in enumerate(((.60, 1), (.70, -1), (.82, 1), (.92, -1))): a = G(lin(k[4], k[6], (u - .5) * 2)); w = G([sd * 1., -.55]); f = a + w * g.uniform(3.4, 4.6); s.peca('duto_m', s.tubo([tuple(a), tuple((a + f) / 2 + G([0, .4])), tuple(f)], [.72 * larg ** .5, .55, .45]) & corpo, 1.2, .5, .5, linha=.6, nome=f'ra{i}{j}'); s.peca('lobulo', (s.elip(tuple(f + w * .9), 2.0, 1.6) | s.elip(tuple(f + w * .9 + G([1.3 * sd, .9])), 1.1, 1.0) | s.elip(tuple(f + w * .9 + G([.3 * sd, -1.3])), 1.2, 1.0)) & corpo, 1.4, 1.2, 1., rel=lobos(s, None, 1.0, 5 + i + j, .45), linha=.65, nome=f'lo{i}{j}')
    sangue_ = P.sobe(Y + .8 * np.sin(X * 1.7), -8.5, -2.5)
    for i in K:
        k, r = K[i]; s.peca('duto_m', s.tubo(k, [v + .75 for v in r]) & corpo, 1.6, 1.1, 1., linha=.95, nome=f'pd{i}'); lu = s.tubo(k, r) & corpo; pt[f'd{i}'] = k[4]
        s.peca('verde_g' if q == 'b' else 'lume', lu, 1.2, .9, 1.2, linha=.8, nome=f'lu{i}', cor=(lambda C, T: C * (1 - sangue_[..., None]) + P.paleta(np.clip(T, 0, 1), 'sangue_g') * sangue_[..., None]) if (q == 'a' and i == 3) else None)
    s.peca('pele_c', s.tubo([tuple(x) for x in G(c) - G([0, .8])], .95) & corpo & (np.abs(X) > 8.0), 2.6, .7, 1., linha=.9, nome='pele'); s.peca('areola', (s.tubo([tuple(x) for x in G(c) - G([0, .7])], .9) & corpo & (np.abs(X) < 17)) , 2.8, .7, 1., linha=.9, nome='areola')
    if q == 'a':
        x, y = G(lin((3.1 + (12.8 - 3.1) * .16, 1.), (3.1 + (12.8 - 3.1) * .42, -9), .22)); m = np.zeros_like(X, bool); g = np.random.default_rng(3)
        for i in range(17): a = g.uniform(0, 2 * np.pi); d = 1.45 * np.sqrt(g.uniform(0, 1)); m |= s.elip((x + .55 + d * np.cos(a), y - .2 + 1.25 * d * np.sin(a)), g.uniform(.42, .62), g.uniform(.42, .62))
        s.peca('benig', m, 3., 1.6, .7, rel=.35 * s.ruido(.5, 2, 3), linha=1.0, cor=lambda C, T: C * P.hexa('#F6A79C'), nome='papiloma'); pt['papiloma'] = (x + .5, y)
        gt = [(3.1, 21.9)]
    else: gt = [(-6.3, 20.5), (-3.2, 21.6), (0.1, 22.0), (3.4, 21.6), (6.5, 20.5)]
    for i, (x, y) in enumerate(gt): r = 1.9 if q == 'a' else 1.25; s.peca('sangue_g' if q == 'a' else 'verde_g', s.elip((x, y - .1), r, r * .92), 4., 1.8, 1.2, linha=1.1, nome=f'gota{i}'); pt[f'gota{i}'] = (x, y)
    vin = (P.sobe(X, -31, -25) * P.sobe(-X, -31, -25) * P.sobe(Y, -33, -26)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin)
    for x, y in gt: s.risco([(x - .75, y + .15), (x - .45, y + .62), (x, y + .8)], .28, '#FFFFFF', .8, claro=True)
    s.salva('i166' + q, papila=(-7.6, 15.5), **pt)


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[:4]](*n[4:])
