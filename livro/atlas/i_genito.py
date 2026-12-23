"""Geniturinário em corte: cinco testículos (168), pelve feminina (169), útero e anexos (170), quatro próstatas (172).
uso: i_genito.py s168normal|hidro|varico|tumor|torcao  s169  s170  s172normal|aguda|hiper|cancer"""
import sys, os
from fatia import *
P.CORES.update({'testi': ['#FDEBD6', '#F4D2B0', '#E0AE84', '#AB7853', '#6C472D'], 'albug': ['#FFFFFF', '#F3F1EE', '#D6D3D0', '#A19D9A', '#625F5D'], 'epidi': ['#FCE0CE', '#F0B99C', '#D48F70', '#9A5A43', '#5E3427'], 'defer': ['#FFF9EA', '#F1E4C4', '#D3BE93', '#9C865D', '#5E4F33'], 'veia_g': ['#C9D6E8', '#93ACCB', '#6480A8', '#40587E', '#263651'], 'cord_f': ['#FDEAE0', '#F5CFC0', '#E0A996', '#B27B69', '#744B3E'],
                'testi_t': ['#D9B7C4', '#B07A92', '#864F6B', '#5A3049', '#35192A'], 'epi_t': ['#D3A9BA', '#A56C86', '#7A4560', '#512A41', '#301624'], 'tum_t': ['#FFFBF0', '#F0E2CC', '#D2BC9F', '#997F66', '#5B4736'], 'osso_v': ['#FFF8E6', '#F2E2BF', '#D9C08F', '#A5895C', '#665033'], 'bexig': ['#FBD9CB', '#EDB09A', '#CF8069', '#944D3D', '#5B2B23'], 'urina': ['#FFFBE0', '#FBF0B8', '#EFDA84', '#C0A54C', '#7B672A'],
                'miom': ['#F7C3B4', '#E59584', '#C76B5C', '#8C4038', '#562421'], 'endom': ['#F9A99B', '#E2776A', '#BE4B42', '#842B27', '#4F1615'], 'vagin': ['#FCD6CE', '#F2AFA5', '#D98379', '#A05650', '#64312D'], 'reto_c': ['#FBD8C2', '#F0B494', '#D38C69', '#985B40', '#5E3626'], 'luz_r': ['#F6E9D6', '#E9D2B4', '#CFAE88', '#987857', '#5E4833'], 'musc_c': ['#F2B9A8', '#DC8570', '#B95848', '#833630', '#4F1D1B'], 'pele_c': ['#FCE3D2', '#F5C9AF', '#E2A684', '#B07656', '#704832'], 'alca_g': ['#FFE3D3', '#F6C3AA', '#E09D80', '#AA6B52', '#6D4232'],
                'cavid': ['#FFFDF6', '#FBF2E4', '#EBDBC8', '#BFA891', '#7D6A58'], 'perit': ['#FFFFFF', '#DDEBF2', '#A9C6D6', '#6E93A8', '#3E5F72'], 'ovar': ['#FFFAF2', '#F4E3D3', '#DDC1AC', '#A98975', '#695143'], 'tuba': ['#FCD3C8', '#F1A898', '#D57E6D', '#9B5145', '#602F29'], 'ligl': ['#FEF1EA', '#FADCD0', '#EDBFAE', '#C2917F', '#84604F'], 'prost': ['#FBD8C6', '#EFB39A', '#D28B70', '#985A45', '#5D3528'], 'pros_a': ['#FBB3A2', '#EA6F5C', '#C73E32', '#8A211C', '#530F0E'], 'vesic': ['#FFF1DC', '#F6DAB2', '#E0B981', '#AB8451', '#6B4F2F'], 'pros_c': ['#FAE6D6', '#E8C7AF', '#C69F86', '#8D6A56', '#554034']})
FIN = int(os.environ.get('FINO', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
rot = lambda pts, c, g: [(c[0] + (x - c[0]) * np.cos(np.radians(g)) - (y - c[1]) * np.sin(np.radians(g)), c[1] + (x - c[0]) * np.sin(np.radians(g)) + (y - c[1]) * np.cos(np.radians(g))) for x, y in pts]


def osso_(s, m, base, amp=3., raio=3., k=1.6, esc=1.7, forca=.30, nome=None):
    f = P.sobe(s.ruido(esc, 2, 31), .02, .22); e = P.borra(s.encolhe(m, k).astype(np.float32), .5 / s.mm); q = f * e
    return s.peca('osso_v', m, base, amp, raio, rel=-1.0 * q, linha=1.1, cor=lambda C, T: C * (1 - (forca * q)[..., None] * (1 - P.hexa('#B5674C'))), nome=nome)


def s168(q):
    """testículo em corte lateral, frente à esquerda; mesma escala nas cinco peças"""
    W, H = 420, 560; s = Fatia(W, H, 78, (0, 4), 5); X, Y = s.X, s.Y; um = np.ones_like(X); tor = q == 'torcao'; c = (-2., -17.) if not tor else (-1., 2.); g = 14 if not tor else 98; e = 1. if not tor else 1.13; R = lambda pts: rot([(c[0] + x * e, c[1] + y * e) for x, y in pts], c, g)
    TE, EP = ('testi', 'epidi') if not tor else ('testi_t', 'epi_t'); topo = R([(6, 21)])[0]
    # cordão
    if not tor:
        dx = 0 if q != 'hidro' else 0; fx = [(topo[0] + 1, topo[1] - 2), (topo[0] + 3.5, topo[1] + 12), (5.5, 26), (7, 60)]; s.peca('cord_f', s.tubo(fx, [8.6, 6.8, 6.4, 6.6]) if q != 'varico' else s.tubo(fx, [12, 11.5, 9.5, 8.0]), 0, 1.4, 4, linha=.8, rel=.35 * s.fibras(.12 * um, um, 9, 4, .5), tex=False, nome='fascia')
        r = 1.0 if q != 'varico' else 2.5; am = 1.1 if q != 'varico' else 4.2; g_ = np.random.default_rng(3)
        for i, d in enumerate((-4.2, -2.0, .4, 2.6) if q != 'varico' else (-7.0, -3.4, .4, 4.0, 7.2)):
            k = [(np.interp(t, [0, .35, .65, 1], [v[0] for v in fx]) + d * (1 - .25 * t) + am * np.sin(t * (15 if q != 'varico' else 17) + i * 2.1) * (1 - .55 * t ** 2), np.interp(t, [0, .35, .65, 1], [v[1] for v in fx])) for t in np.linspace(-.02, 1., 46)]; s.peca('veia_g', s.tubo(k, [r * v for v in (.9, 1.1, 1.05, .9, .75)]), 1.6 + .3 * (i % 2), 1.4, r, linha=.7, nome=f'veia{i}')
        k = [(np.interp(t, [0, .35, .65, 1], [v[0] for v in fx]) - 1.2 + 1.2 * np.sin(t * 11), np.interp(t, [0, .35, .65, 1], [v[1] for v in fx])) for t in np.linspace(0, 1., 30)]; s.peca('sangue', s.tubo(k, .85), 3., .9, .8, linha=.6, nome='arteria'); s.peca('defer', s.tubo([R([(13.5, -14)])[0], R([(17.6, -4)])[0], R([(17.8, 10)])[0], (topo[0] + 7.6, topo[1] + 6), (topo[0] + 8.0, topo[1] + 16), (11.0, 30), (12.2, 60)], 1.35), 2.8, 1.4, 1.3, linha=.8, nome='defer')
    else:
        T = np.linspace(0, 1, 260); y0, y1 = 14., 54.; fas = [(0., 'cord_f', 2.7), (2.09, 'veia_g', 2.3), (4.19, 'defer', 1.7)]; A = lambda t: 3.6 * (.55 + .45 * np.cos((t - .42) * 5.6) ** 2 if False else 1 - .42 * np.exp(-((t - .40) / .26) ** 2)); seg = []
        for f, m, r in fas:
            for i in range(0, 250, 6): t = T[i:i + 12]; a = t * 20. + f; seg.append((np.cos(a).mean(), m, [(3.0 + 1.8 * u + A(u) * np.sin(v), y0 + (y1 - y0) * u) for u, v in zip(t, a)], r, f))
        s.peca('epi_t', s.tubo([(3, 11), (4, 20), (5, 58)], [6, 3.6, 4.8]), 0, 1., 3, linha=0, nome='fundo')
        for z, m, k, r, f in sorted(seg, key=lambda v: v[0]): s.peca(m, s.tubo(k, r), 1.6 + 1.3 * z, 1.5, r, linha=.8, nome=f'fio{f}', cor=lambda C, T: C * P.hexa('#D9BCCB'))
    # túnica vaginal e líquido
    if q == 'hidro': sac = s.poli([(-20, 2), (-9, 12.5), (5, 12), (16, 3), (21, -14), (18, -33), (5, -42), (-11, -42), (-23, -33), (-27, -15)]); s.peca('cord_f', s.engorda(sac, 1.3), .6, 1.2, 2., linha=1., nome='saco'); s.peca('agua', sac, .2, 2.4, 7, linha=.7, nome='liquido')
    else: s.peca('cord_f', s.poli(R([(-17.2, 2), (-13, 17), (0, 25.5), (12, 23.5), (15, 10), (14, -8), (8, -21.5), (-3, -25), (-13, -18)])), .5, .8, 2, linha=.8, nome='vaginal', cor=(lambda C, T: C * P.hexa('#CFA6B8')) if tor else None)
    # epidídimo: cabeça em cima, corpo atrás, cauda embaixo
    ep = [R([(x, y)])[0] for x, y in ((-3, 24.0), (4, 25.2), (10.5, 22), (14.0, 13), (14.6, 2), (13.6, -9), (10.6, -17.5), (13.0, -13))]; m = s.tubo(ep, [2.6, 4.8, 4.6, 3.2, 2.7, 2.9, 3.4, 1.6]); sd, t, dx, dy = s.guia(ep); s.peca(EP, m, 2.2, 2.6, 2.6, rel=.75 * np.cos(t * 150 + 1.6 * np.sin(sd * 1.3)) * P.sobe(3.6 - np.abs(sd), 0, 1.6), linha=1., nome='epididimo')
    # testículo: casca branca, lóbulos e septos que correm para trás
    ov = s.poli(R([(-14.2, 1), (-11.8, 12.5), (-4, 20.2), (4.5, 19.6), (10.4, 11.5), (11.6, 0), (9.2, -12.5), (2.6, -20.0), (-5, -20.2), (-11.8, -12)])); s.peca('albug', ov, 2.6, 1.6, 2., linha=1.2, nome='albuginea', cor=(lambda C, T: C * P.hexa('#C9A4B6')) if tor else None); mi = s.encolhe(ov, 1.25); M0 = G(R([(9.0, 1)])[0]); a = np.arctan2(Y - M0[1], X - M0[0]); d = np.hypot(X - M0[0], Y - M0[1])
    u = np.radians(g); al = np.arctan2(np.sin(a - u - np.pi), np.cos(a - u - np.pi)); sep = np.abs(np.sin(al * 6.2 + .35 * np.sin(d * .35))) ** .5; vm = s.ruido(.9, 2, 9); s.peca(TE, mi, 2.4, 1.2, 1.6, rel=1.0 * sep + .55 * vm + .35 * np.sin(d * 2.6 + 2.2 * np.sin(al * 22)), linha=.7, nome='testiculo'); s.peca('albug', s.elip(tuple(M0), 2.6 * e, 6.6 * e, g) & mi, 3., .8, 1.4, linha=.6, nome='mediastino', cor=(lambda C, T: C * P.hexa('#C9A4B6')) if tor else None)
    if q == 'tumor':
        o = R([(-3.6, -4.0)])[0]; th = np.arctan2(Y - o[1], X - o[0]); r = np.hypot(X - o[0], Y - o[1]); m = (r < 8.4 * (1 + .12 * np.sin(3 * th) + .09 * np.sin(5 * th + 1) + .05 * np.sin(9 * th))) & s.encolhe(ov, .5); bo = s.ruido(2.2, 2, 14); s.peca('tum_t', m, 3.6, 3.0, 2.8, rel=1.2 * bo, linha=1.2, nome='tumor', cor=lambda C, T: C * (1 - (.22 * P.sobe(s.ruido(1.6, 2, 3), .1, .5))[..., None] * (1 - P.hexa('#C96F5E'))))
    s.pinta(hachura=.22, lapis=.12, some=P.sobe(-Y, -45., -38.).astype(np.float32)); k = dict(testiculo=R([(-5, 5)])[0], epididimo=ep[3], cordao=(7.0, 32), cabeca=ep[1], arteria=(5.5, 30)); k.update({'hidro': dict(liquido=(-16.5, -26)), 'varico': dict(veia=(-1.5, 15)), 'tumor': dict(tumor=R([(-3.6, -4.0)])[0]) , 'torcao': dict(giro=(4, 26))}.get(q, {})); s.salva('i168' + q, **k)


def s169():
    """pelve feminina em corte sagital mediano, frente à esquerda"""
    W, H = 1000, 960; s = Fatia(W, H, 200, (2, 22), 6); X, Y = s.X, s.Y; um = np.ones_like(X)
    corpo = s.poli([(-88, 140), (-92, 96), (-94, 60), (-91, 30), (-84, 10), (-74, -8), (-66, -26), (-56, -41), (-44, -50), (-34, -49), (-26, -50.5), (-10, -54), (4, -55.5), (13, -51), (20, -55), (32, -64), (52, -68), (76, -58), (93, -32), (97, 4), (90, 36), (81, 62), (79, 90), (82, 140)]); s.peca('gordura2', corpo, 0, 1.6, 8, linha=0, nome='gordura'); s.peca('pele_c', corpo & ~s.encolhe(corpo, 2.6), 5.5, .7, 1.2, linha=.9, nome='pele')
    s.peca('musc_c', s.poli([(-79, 140), (-82, 90), (-81, 50), (-73, 18), (-65, 5), (-60, 8), (-68, 24), (-73, 52), (-73, 92), (-70, 140)]), 1.4, 1.6, 3, linha=.9, rel=.8 * s.fibras(-.06 * um, um, 12, 4, .6), tex=False, nome='reto_abd')
    # cavidade peritoneal com alças
    cav = s.poli([(-69, 140), (-72, 92), (-72, 52), (-67, 26), (-58, 13), (-44, 17), (-30, 19), (-15, 13), (-3, 12), (6, 4), (14, 3), (22, 12), (32, 30), (38, 46), (33, 62), (22, 72), (6, 82), (-6, 98), (-8, 140)]); s.peca('cavid', cav, .4, .4, 2, linha=.9, nome='cavidade')
    alc = [((-55, 36), 10.5, 9.5, 10), ((-60, 57), 9.5, 11.5, 8), ((-37, 60), 12.5, 9.0, -14), ((-57, 82), 11.5, 11, 20), ((-34, 80), 11.5, 10, 6), ((-13, 60), 10.5, 11.5, 30), ((-13, 84), 9.5, 11.5, -10), ((12, 54), 10, 9.0, 40), ((-48, 104), 13.5, 10, -8), ((-24, 103), 10.5, 11.5, 14), ((-61, 126), 10, 11.5, 0), ((-38, 126), 12, 10.5, 12), ((-66, 103), 5.6, 9.5, 0)]
    for i, (c, a, b, gr) in enumerate(alc):
        g_ = np.random.default_rng(i + 3); th = np.linspace(0, 2 * np.pi, 12, endpoint=False); f1, f2 = g_.uniform(0, 6.28, 2); q = 1 + .07 * np.sin(2 * th + f1) + .06 * np.sin(3 * th + f2); k = rot([(c[0] + a * u * np.cos(v), c[1] + b * u * np.sin(v)) for u, v in zip(q, th)], c, gr); m = s.poli(k) & s.encolhe(cav, .8); s.peca('alca_g', m, 1.2 + .1 * i, 2.4, 3, linha=1., nome=f'alca{i}')
        an = np.arctan2(Y - c[1], X - c[0]); r = np.hypot((X - c[0]) / a, (Y - c[1]) / b); m2 = (r < .56 + .10 * np.sin(an * 7 + f1) + .05 * np.sin(an * 12 + f2)) & s.encolhe(m, 2.2); s.peca('luz_r', m2, .9 + .1 * i, 1.2, 2, linha=.7, nome=f'luza{i}', cor=lambda C, T: C * P.hexa('#F9DCCB'))
    # coluna, sacro e cóccix
    V = [((27, 105), 20.5, 14.0, 24, 'l5'), ((41.5, 77.5), 18.5, 14.0, 47, 's1'), ((55.0, 57.0), 13.5, 11.0, 63, 's2'), ((61.2, 38.0), 10.6, 9.4, 80, 's3'), ((61.2, 20.4), 8.6, 7.8, 98, 's4'), ((56.6, 5.4), 7.0, 6.4, 114, 's5')]
    cx = lambda c, a, b, g: rot([(c[0] + x, c[1] + y) for x, y in ((-a, b), (0, b * .9), (a, b), (a * .93, 0), (a, -b), (0, -b * .9), (-a, -b), (-a * .93, 0))], c, -g + (0 if g < 60 else 0)); disc = [((34.0, 91.0), 19.5, 3.4, 36)]
    s.peca('musc_c', s.poli([(60, 140), (56, 118), (64, 98), (74, 78), (79, 56), (80, 34), (76, 14), (82, 24), (88, 44), (82, 66), (80, 92), (82, 140)]), .8, 1.2, 4, linha=.6, rel=.7 * s.fibras(-.1 * um, um, 12, 4, .6), tex=False, nome='dorso')
    can = [(47, 140), (47, 118), (57, 98), (66, 80), (72, 60), (74, 40), (72, 24)]; s.peca('raiz_c' if 'raiz_c' in P.CORES else 'nervo', s.tubo(can, [6, 6, 5.4, 4.6, 3.6, 2.6, 1.2]), 1.4, 1., 2., linha=.8, nome='canal')
    for c, a, b, g in disc: s.peca('cartil', s.poli(cx(c, a, b, g)), 2.2, 1., 1.5, linha=.8, nome='disco')
    for c, a, b, g, n in V[::-1]: osso_(s, s.poli(cx(c, a, b, g)), 2.6, nome=n)
    for i, (c, a, b, g) in enumerate((((49.0, -6.6), 5.0, 4.6, 128), ((41.6, -14.8), 4.2, 3.8, 140), ((34.4, -20.4), 3.6, 3.0, 154))): osso_(s, s.elip(c, a, b, -g + 180), 2.4, 2., 2., nome=f'coc{i}')
    osso_(s, s.poli([(33, 128), (49, 137), (44, 146), (26, 146), (10, 143), (14, 118)]) , 2.4, nome='l4')
    # púbis
    pb = s.poli(rot([(-57 + x, -11 + y) for x, y in ((-7, 17), (0, 20.5), (6.4, 16), (7.6, 0), (6, -15), (0, -20), (-6.4, -15), (-8, 0))], (-57, -11), 28)); osso_(s, pb, 3., nome='pubis')
    # assoalho: elevador, esfíncteres, corpo perineal
    s.peca('musc_c', s.poli([(33, -23), (27, -25), (22, -20), (21, -10), (26, -8), (32, -14)]), 2.2, 1.6, 2, linha=.8, nome='elevador'); s.peca('musc_c', s.poli([(4, -22), (9, -27), (10.4, -44), (8.6, -53), (3, -54), (-3, -50), (-6, -38), (-3, -27)]), 2., 1.6, 3, linha=.8, rel=.6 * s.fibras(um, .4 * um, 8, 4, .5), tex=False, nome='perineal'); s.peca('musc_c', s.poli([(21.4, -24), (27.4, -28), (29, -42), (26, -54), (20.6, -54), (19.6, -42)]), 2.1, 1.6, 2.4, linha=.8, nome='esfincter')
    # reto e canal anal
    re = [(-2, 142), (-1, 118), (1, 98), (11, 80), (27, 67), (42, 50), (46.5, 30), (43, 10), (33, -7), (22, -17), (14.4, -26), (14.6, -40), (15.6, -53)]; s.peca('reto_c', s.tubo(re, [8, 8, 7.6, 7.6, 8.5, 9.8, 11.2, 11.8, 10.6, 8.2, 4.6, 4.0, 4.0]), 2.8, 2.0, 2.4, linha=1., nome='reto'); sd, t, _, _ = s.guia(re); lr = s.tubo(re, [4.6, 4.6, 4.2, 4.2, 5.0, 6.4, 7.8, 8.6, 7.4, 4.6, 1.2, .9, 1.4]); s.peca('luz_r', lr, 1.4, 1.4, 3, linha=.9, rel=.9 * P.sobe(np.sin(t * 84 + .6 * np.sin(sd)), .35, .95) * P.sobe(np.abs(sd), 1.5, 6), nome='luz_reto')
    # bexiga e uretra
    bx = s.poli([(-46, -14), (-51.5, -4), (-51, 6), (-43, 12), (-30, 14.4), (-17, 10.5), (-9.5, 3), (-11, -5), (-22, -11), (-34, -16)]); s.peca('bexig', bx, 3., 2.2, 2.6, linha=1.1, nome='bexiga'); s.peca('urina', s.encolhe(bx, 3.4), 1.8, 1.8, 3, linha=.9, nome='urina'); ur = [(-40.5, -12.5), (-39.5, -24), (-36.5, -36), (-34.5, -46.5)]; s.peca('bexig', s.tubo(ur, 3.6) & ~s.encolhe(bx, 3.4), 3.1, 1.6, 2, linha=.9, nome='uretra'); s.peca('cavid', s.tubo([(-41, -10.5)] + ur[1:], [.9, .7, .7, .9]), 2., .4, .6, linha=.7, nome='luz_ur')
    # vagina
    va = [(-24, -50), (-19, -36), (-11, -21), (-3, -8), (5, 1)]; s.peca('vagin', s.tubo(va, [4.6, 5.4, 6.0, 7.0, 8.0]), 3.0, 1.8, 2.4, linha=1., rel=.55 * np.sin(s.guia(va)[1] * 90), nome='vagina')
    # útero
    ut = s.poli([(5.4, -4.6), (-2.2, -5.4), (-8.4, -.6), (-10.0, 7.4), (-15, 13.2), (-26, 16.4), (-41, 19.0), (-50.5, 26.0), (-52.4, 36.0), (-46, 46.4), (-33, 50.4), (-18, 47.2), (-4, 38.0), (6.4, 25.4), (12.4, 11.6), (13.6, 2.4)]); s.peca('miom', ut, 4.2, 3.4, 5., linha=1.3, rel=.9 * s.fibras(-.9 * um, .5 * um, 9, 5, .7), tex=False, nome='utero')
    ca = [(3.8, -4.4), (.4, 6.4), (-3.8, 15.2), (-11, 23.0), (-22, 30.2), (-33, 35.0), (-38, 36.4)]; s.peca('endom', s.tubo(ca, [2.4, 3.2, 2.7, 3.9, 5.4, 5.8, 4.4]), 4.6, 1.2, 1.6, linha=.9, nome='endometrio'); s.peca('cavid', s.tubo(ca, [1.0, 1.2, .8, 1.1, 1.6, 1.8, 1.2]), 3.8, .4, .6, linha=.7, nome='cav_ut')
    s.peca('cavid', s.tubo([(-23.4, -51), (-18.5, -36), (-10.5, -21), (-3.6, -10.2), (2.2, -6.6), (8.8, -5.2), (14.8, 1.0), (15.6, 7)], [.9, .7, .7, .8, .8, .8, 1.0, .7]), 5., .3, .6, linha=.8, nome='luz_va'); s.peca('cavid', s.tubo([(-3.6, -10.2), (-10.4, -4.4), (-12.4, 1.6)], [.8, .8, .6]), 5., .3, .6, linha=.8, nome='forn_a')
    vin = (P.sobe(Y, -70, -60) * P.sobe(-Y, -118, -108) * P.sobe(X, -97, -91) * P.sobe(-X, -101, -95)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin)
    s.salva('i169', pubis=(-57, -9), bexiga=(-28, 1), uretra=(-37.8, -31), utero=(-30, 43), endometrio=(-24, 31), colo=(9.4, 3.4), vagina=(-13.4, -26), douglas=(19.4, 8.6), fundov=(-14.6, 12.6), reto=(41, 22), sacro=(55, 57), coccix=(41.6, -14.8), l5=(27, 105), anus=(15.4, -52), perineo=(1, -40), alca=(-34, 57))


def s170():
    """útero aberto pela frente, tubas e ovários"""
    W, H = 1200, 800; s = Fatia(W, H, 176, (0, -4), 8); X, Y = s.X, s.Y; um = np.ones_like(X); aX = np.abs(X); E = lambda pts: [(-x, y) for x, y in pts]
    tb = [(20, 33), (31, 38), (43, 41.5), (56, 41), (67.5, 33), (71.0, 20.5), (66.5, 10.5)]; rt = [1.9, 1.7, 2.0, 3.0, 4.2, 4.5, 3.9]
    for k, sg in (('d', -1), ('e', 1)):
        f = (lambda p: p) if sg > 0 else E
        s.peca('ligl', s.poli(f([(16, 32), (30, 36), (44, 39), (57, 38), (65, 28), (64, 14), (52, 2), (38, -8), (24, -22), (14, -30), (12, -10), (15, 10)])), 0, .8, 4, linha=.7, rel=.4 * s.fibras(um * sg, .5 * um, 12, 6, .5), tex=False, nome='largo' + k)
        for i, (pts_, m_, r_) in enumerate((([(16, 2), (20, 12), (25, 20), (33, 25), (42, 27), (52, 30)], 'sangue', .75), ([(17, -2), (22, 9), (27, 16.5), (35, 22), (44, 24.5), (54, 27.5)], 'sangue_v', .85))):
            q_ = s.curva(f(pts_), 80, fecha=False); w_ = np.linspace(0, 1, len(q_)); q_ = [(x, y + .8 * np.sin(v * 34 + i)) for (x, y), v in zip(q_, w_)]; s.peca(m_, s.tubo(q_, [r_, r_ * .9, r_ * .7, r_ * .4]), .5, .7, .6, linha=.45, nome=f'vaso{k}{i}')
            for n_ in (24, 36, 48, 60): x, y = q_[n_]; s.peca(m_, s.tubo([(x, y), (x + 1.6 * sg, y + 3.6), (x + 3.4 * sg, y + 6.4)], [r_ * .5, r_ * .4, r_ * .2]), .45, .4, .4, linha=.35, nome=f'rv{k}{i}{n_}')
        s.peca('defer', s.tubo(f([(17, 24), (28, 20), (39, 16.5)]), [2.3, 1.7, 2.1]), 1.4, 1.4, 1.6, linha=.9, nome='lig_ov' + k); ov = s.elip((50 * sg, 13.5), 14.2, 8.4, 12 * sg); s.peca('ovar', ov, 2.4, 5.2, 7, linha=1.2, rel=1.0 * s.ruido(3.6, 2, 5 + sg), nome='ovario' + k); s.peca('ovar', s.elip((46 * sg, 16.6), 3.0, 2.6) & ov, 4.6, 2.0, 2.0, linha=.7, nome='foli' + k); s.peca('ovar', s.elip((55.5 * sg, 11.5), 2.4, 2.1) & ov, 4.6, 1.6, 1.6, linha=.6, nome='folj' + k)
        s.peca('tuba', s.tubo(f(tb), rt), 3.2, 3.0, 3., linha=1.2, rel=.35 * np.sin(s.guia(f(tb))[1] * 70), nome='tuba' + k); o = G(f([(65.6, 9.0)])[0]); g_ = np.random.default_rng(4)
        for i in range(13): a = np.radians(-168 + 13.4 * i); L_ = g_.uniform(7.2, 10.8); d = G([np.cos(a) * sg if sg > 0 else -np.cos(a), np.sin(a)]); b = G([-d[1], d[0]]) * g_.uniform(-1.6, 1.6); s.peca('tuba', s.tubo([tuple(o + d * 1.2), tuple(o + d * L_ * .55 + b), tuple(o + d * L_)], [1.7, 1.35, .75]), 3.4 + .12 * (i % 3), 1.3, 1., linha=.8, nome=f'fimb{k}{i}', cor=lambda C, T: C * P.hexa('#F7B9AE'))
        s.peca('endom', s.elip(tuple(o + G([0, -.6])), 2.6, 1.7), 4.6, .6, .8, linha=.7, nome='ostio' + k)
        s.peca('defer', s.tubo(f([(19, 29), (27, 18), (33, 2), (36, -12)]), [1.6, 1.3, 1.1, .7]), 1.2, 1.1, 1.2, linha=.7, nome='redondo' + k)
    # vagina aberta e colo
    s.peca('vagin', s.poli([(-15.5, -30), (-18.5, -42), (-19.5, -58), (-19, -70), (19, -70), (19.5, -58), (18.5, -42), (15.5, -30)]), 1.2, 1.8, 3, linha=1.1, nome='par_vag'); s.peca('vagin', s.poli([(-12.4, -31), (-15.2, -42), (-16.2, -58), (-16, -70), (16, -70), (16.2, -58), (15.2, -42), (12.4, -31)]), .2, .8, 4, linha=.8, rel=.9 * np.sin(Y * 1.5 + .8 * np.sin(X * .35)) * P.sobe(aX, 0, 7), nome='vagina')
    ut = s.poli([(-24.5, 26), (-21, 35), (-11, 40.4), (0, 41.6), (11, 40.4), (21, 35), (24.5, 26), (22.6, 12), (16.4, -4), (12.6, -14), (12.8, -24), (13.0, -34), (9.4, -41.4), (0, -43.4), (-9.4, -41.4), (-13.0, -34), (-12.8, -24), (-12.6, -14), (-16.4, -4), (-22.6, 12)]); s.peca('miom', ut, 4.2, 3.2, 4., linha=1.4, rel=.9 * s.fibras(.45 * np.sign(X), um, 10, 5, .7), tex=False, nome='miometrio')
    cav = s.poli([(-15.6, 27.4), (-8, 25.8), (0, 25.4), (8, 25.8), (15.6, 27.4), (9.6, 15), (5.0, 2), (2.9, -9), (3.2, -14), (4.6, -23), (4.2, -32), (2.6, -42.6), (-2.6, -42.6), (-4.2, -32), (-4.6, -23), (-3.2, -14), (-2.9, -9), (-5.0, 2), (-9.6, 15)]); s.peca('endom', s.engorda(cav, 1.5) & ut, 4.4, .8, 1.4, linha=.9, nome='endometrio'); s.peca('cavid', cav, 2.6, .8, 3, linha=.9, nome='cavidade', cor=lambda C, T: C * P.hexa('#F9DCD2'))
    for sg in (-1, 1): s.peca('cavid', s.tubo([(15.0 * sg, 27.2), (20 * sg, 31.6), (25 * sg, 35.2)], [.8, .42, .3]), 4.0, .3, .5, linha=.35, nome=f'istmo{sg}', cor=lambda C, T: C * P.hexa('#F9DCD2'))
    for i in range(5): y = -19 - 3.6 * i; [s.peca('endom', s.tubo([(sg * .5, y - 1.2), (sg * 3.2, y + .8)], .32), 4., .4, .4, linha=.4, nome=f'prega{i}{sg}') for sg in (-1, 1)]
    vin = P.sobe(Y, -61, -53).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin); s.salva('i170', fundo=(0, 35.5), cavidade=(4, 18), endometrio=(-10.4, 13), miometrio=(-17.5, 11), colo=(-10.4, -30), canal=(0, -26), vagina=(9, -50), tubae=(43, 41.5), tubad=(-43, 41.5), fimbd=(-66, 1.5), fimbe=(66, 1.5), ovarioe=(50, 11), ovariod=(-50, 11), largo=(-36, 3), ligov=(28, 20))


def s172(q):
    """próstata isolada, vista por trás, com as vesículas seminais em cima"""
    W, H = 420, 480; s = Fatia(W, H, 82, (0, 6), 4); X, Y = s.X, s.Y; um = np.ones_like(X); e = {'normal': .80, 'aguda': 1.16, 'hiper': 1.20, 'cancer': 1.12}[q]; M = {'normal': 'prost', 'aguda': 'pros_a', 'hiper': 'prost', 'cancer': 'pros_c'}[q]; yo = -8.
    base = [(-20.5, 10.5), (-13, 14.6), (-5, 12.8), (0, 11.2), (5, 12.8), (13, 14.6), (20.5, 10.5), (22.4, 2.5), (18.4, -7), (10.5, -14.8), (4.2, -18.6), (0, -19.4), (-4.2, -18.6), (-10.5, -14.8), (-18.4, -7), (-22.4, 2.5)]
    if q in ('aguda', 'hiper'): base = [(-19.5, 12.5), (-11, 16.2), (0, 16.6), (11, 16.2), (19.5, 12.5), (23.4, 3.2), (22, -6.5), (14.6, -14.6), (5, -18.4), (0, -18.8), (-5, -18.4), (-14.6, -14.6), (-22, -6.5), (-23.4, 3.2)]
    if q == 'cancer': base = [(-20.5, 11.0), (-13, 15.0), (-5, 13.0), (1, 12.2), (7, 15.6), (15, 18.6), (24.6, 14.0), (27.6, 5.2), (23.4, -2.0), (24.4, -8.5), (16.4, -15.4), (8.0, -17.4), (2.0, -20.4), (-4.2, -18.6), (-10.5, -14.8), (-18.4, -7), (-22.4, 2.5)]
    B = [(x * e, yo + y * e) for x, y in base]; topo = yo + 12.5 * e
    s.peca('bexig', s.poli([(-21, topo - 4), (-26, topo + 12), (-27, topo + 30), (-20, topo + 44), (20, topo + 44), (27, topo + 30), (26, topo + 12), (21, topo - 4)]), -1.6, 3.4, 9, linha=.8, rel=.8 * s.fibras(.5 * np.sign(X), um, 11, 6, .5), tex=False, nome='bexiga')
    s.peca('vagin', s.tubo([(0, yo - 15 * e), (0, yo - 26 * e), (0, yo - 34 * e)], [4.2, 3.4, 3.4]), .4, 2.6, 3., linha=1., rel=.4 * s.fibras(0 * um, um, 8, 4, .5), tex=False, nome='uretra')
    for sg in (-1, 1):
        k = [(sg * 2.8, topo - 3), (sg * 9, topo + 5), (sg * 17.5, topo + 11), (sg * 25.5, topo + 14.5)]; sd, t, _, _ = s.guia(k); s.peca('vesic', s.tubo(k, [2.2, 4.6, 5.4, 3.6]) | s.elip((sg * 20, topo + 16.4), 4.2, 3.2) | s.elip((sg * 13.4, topo + 11.6), 4.4, 3.2), 1.6, 2.8, 2.6, linha=1.1, rel=.95 * np.cos(t * 44 + sd * .9) * np.cos(sd * 1.1), nome=f'vesicula{sg}'); d = [(sg * 1.7, topo - 3), (sg * 2.4, topo + 7), (sg * 4.6, topo + 17), (sg * 10.5, topo + 27), (sg * 22, topo + 38), (sg * 34, topo + 50)]; s.peca('defer', s.tubo(d, [1.5, 2.5, 2.4, 1.6, 1.5, 1.5]), 3.2, 1.9, 1.9, linha=1., rel=.3 * np.sin(s.guia(d)[1] * 60) * P.sobe(-Y, -(topo + 24), -(topo + 12)), nome=f'defer{sg}')
    m = s.poli(B); pf = {'normal': 2.9, 'aguda': 1.7, 'hiper': .35, 'cancer': 1.1}[q]; su = -pf * np.exp(-(X / (2.1 * e)) ** 2) * P.sobe(-Y, -(yo + 13 * e), -(yo + 6 * e) + 0.) ** .4 * (1 - .75 * P.sobe(-(Y - yo), 6 * e, 17 * e)); lisa = .16 * s.ruido(3.4, 2, 8)
    if q == 'cancer':
        nod = [((11.5, 5.0), 6.4), ((19.4, 10.4), 5.0), ((18.6, -4.6), 5.4), ((7.0, -7.4), 4.4), ((12.4, -12.0), 3.6), ((-8.5, -5.0), 3.2)]; rel = su + lisa + .9 * s.ruido(1.5, 3, 4); wx, wy = 2.2 * s.ruido(3.2, 2, 21), 2.2 * s.ruido(3.2, 2, 22)
        for (x, y), r in nod: rel = rel + 2.3 * np.clip(1 - ((X + wx - x * e) ** 2 + (Y + wy - yo - y * e) ** 2) / (r * e) ** 2, 0, 1) ** .62
        w = sum(np.exp(-(((X - x * e) ** 2 + (Y - yo - y * e) ** 2) / (r * e * .95) ** 2)) for (x, y), r in nod); w = np.clip(w, 0, 1); s.peca(M, m, 3., 7.5, 11 * e, linha=1.3, rel=rel, nome='prostata', cor=lambda C, T: C * (1 - (.75 * w)[..., None]) + P.paleta(np.clip(T + .05, 0, 1), 'tum_t') * (.75 * w)[..., None])
        for i, ((x, y), r) in enumerate(nod): pass
    else:
        ve = (lambda C, T: C * (1 - (.30 * P.sobe(s.ruido(5., 2, 3), -.1, .5))[..., None] * (1 - P.hexa('#B8241C')))) if q == 'aguda' else None; s.peca(M, m, 3., 7.5 if q == 'normal' else 9.5, 11 * e, linha=1.3, rel=su + lisa, nome='prostata', cor=ve)
    vin = P.sobe(-Y, -(topo + 40), -(topo + 26)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin)
    s.salva('i172' + q, prostata=(-9 * e, yo + 2), sulco=(0, yo - 1), vesicula=(-17.5, topo + 12), defer=(-10.5, topo + 27), uretra=(0, yo - 28 * e), nodulo=(18.6 * e, yo - 4.6 * e))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[:4]](*([n[4:]] if n[4:] else []))
