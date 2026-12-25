"""Rins, ureteres, bexiga, aorta e cava, vista anterior, com o rim esquerdo em corte (162). uso: i_rins.py s162"""
import sys, os
from fatia import *
P.CORES.update({'rim_i': ['#F2A894', '#D67A64', '#B05341', '#7A352A', '#471B14'], 'cortex_r': ['#F9C6B2', '#E89E86', '#CB7159', '#944838', '#5A2820'], 'piram': ['#EE9583', '#CF6252', '#A64036', '#722620', '#421311'], 'pelve_r': ['#FFF9E6', '#F6E9C6', '#DFC998', '#AB935F', '#685736'], 'supra_r': ['#FFF0C2', '#F6D78C', '#DEB058', '#A67D35', '#664D20'], 'bexig': ['#FBD9CB', '#EDB09A', '#CF8069', '#944D3D', '#5B2B23'],
                'aorta_': ['#FF9C87', '#EC5E49', '#C8301F', '#8B1810', '#530B07'], 'cava_': ['#BFD3EC', '#86A8D2', '#587EB2', '#375684', '#1F3458'], 'seio': ['#FFF1BE', '#F8DE8E', '#E6C160', '#B28F3B', '#6F5922'], 'caps': ['#FBE3D6', '#EFC2AE', '#D29A84', '#976757', '#5D3E35']})


def s162():
    W, H = 1000, 1000; s = Fatia(W, H, 236, (0, -9), 6); X, Y = s.X, s.Y; um = np.ones_like(X)
    cR, cL, tR, tL = G([-63., 26.]), G([63., 38.]), 12., 12.
    def loc(c, sg, t, pts):
        """(u para fora, v para cima) no rim → folha"""
        a = np.radians(t); return [(c[0] + sg * (u * np.cos(a) - v * np.sin(a)), c[1] + u * np.sin(a) * 0 + v * np.cos(a) - 0 * u + u * np.sin(a)) if False else (c[0] + sg * (u * np.cos(a) - v * np.sin(a)), c[1] + v * np.cos(a) + u * np.sin(a)) for u, v in pts]
    D = lambda pts: loc(cR, -1, tR, pts); E = lambda pts: loc(cL, 1, tL, pts); bean = [(0, 55), (15, 51), (26, 36), (31, 13), (31, -10), (27, -32), (16, -49), (1, -55), (-12, -50), (-19, -36), (-18, -22), (-11.5, -10), (-9.5, 0), (-11.5, 10), (-18, 22), (-19, 36), (-13, 50)]
    # aorta, ilíacas e artérias renais: uma peça só, sem emendas; depois cava, ilíacas e veias renais
    hr, hl = G(D([(-13, 2)])[0]), G(E([(-13, 2)])[0]); T = s.tubo
    ili = T([(9, -20), (3.5, -34), (-13, -54), (-28, -74), (-35, -92), (-39, -134)], [6.8, 5.8, 5.0, 4.6, 4.2, 4.0]) | T([(10, -20), (15.5, -34), (28, -54), (38, -74), (43, -92), (47, -134)], [6.8, 5.8, 5.0, 4.6, 4.2, 4.0])
    art = T([(9, 112), (9.4, 70), (9.8, 20), (9.6, -16), (9, -27)], [8.8, 8.8, 8.0, 7.6, 7.6]) | ili | T([(10, 45), (-19, 41), tuple((G([-19, 41]) + hr) / 2 + G([0, 1.4])), tuple(hr + G([-6, 5]))], [3.8, 3.6, 3.4, 3.2]) | T([(10, 50), (18, 48), tuple((G([15, 46]) + hl) / 2 + G([0, 3.6])), tuple(hl + G([5, 7]))], [3.8, 3.8, 3.5, 3.2])
    s.peca('aorta_', art, 2., 5.4, 6, linha=1.2, nome='aorta')
    vei = T([(-10, 112), (-10.6, 70), (-10.4, 20), (-9.6, -16), (-8, -36)], [10.4, 10.6, 9.8, 9.6, 9.6]) | T([(-9, -28), (-17, -48), (-31, -70), (-41, -88), (-47, -134)], [8.6, 7.2, 6.2, 5.8, 5.2]) | T([(-7, -30), (8, -46), (27, -68), (39, -88), (45, -134)], [8.6, 7.0, 6.2, 5.8, 5.2]) | T([(-10, 33), tuple((G([-16, 33]) + hr) / 2 + G([0, -.6])), tuple(hr + G([-5, -1.4]))], [5.4, 4.8, 4.2]) | T([(-10, 33.5), (8, 37.6), (26, 38.6), tuple(hl + G([5, -1.0]))], [4.8, 4.8, 4.6, 4.2])
    s.peca('cava_', vei & ~s.engorda(ili, .15), 3., 5.4, 6, linha=1.2, nome='cava')
    for q, sg, f in (('d', -1, D), ('e', 1, E)):
        a = G(f([(-24, -9)])[0]); k = [tuple(a), (a[0] - sg * 3.5, a[1] - 14), (sg * 31, -20), (sg * 28, -50), (sg * 34, -76), (sg * 29, -95), (sg * 17, -103)]; s.peca('pelve_r', T(k, [4.6, 3.1, 2.7, 2.7, 2.9, 2.7, 2.6]), 8., 2.4, 2.4, linha=1.1, nome='ureter' + q)
    # rim direito inteiro, com a pelve
    s.peca('pelve_r', s.poli(D([(-6, 9), (-14, 8), (-22, 1), (-26, -9), (-23, -13), (-17, -9), (-10, -10), (-5, -9)])), 1.0, 2.4, 3, linha=1., nome='pelved'); s.peca('rim_i', s.poli(D(bean)), 3., 13., 15, linha=1.4, rel=.10 * s.ruido(6., 2, 3) + .05 * s.ruido(1.6, 2, 4), nome='rimd')
    # rim esquerdo em corte
    m = s.poli(E(bean)); s.peca('caps', m, 3., 1.6, 2., linha=1.4, nome='capsula'); mi = s.encolhe(m, 1.1); s.peca('cortex_r', mi, 3.2, 1.0, 2.4, linha=.7, rel=.55 * s.ruido(1.0, 2, 5) + .35 * s.ruido(2.6, 2, 6), nome='cortex'); seio = s.poli(E([(-10.4, 0), (-15.5, 12), (-12.5, 25), (-5, 33.5), (4.5, 30.5), (9.6, 16), (11., 0), (9.6, -16), (4.5, -30.5), (-5, -33.5), (-12.5, -25), (-15.5, -12)])) & mi; s.peca('seio', seio, 2.4, 1.8, 3., linha=.8, nome='seio')
    papilas = []; ph = np.radians([112, 82, 55, 30, 6, -18, -43, -70, -100])
    for i, f in enumerate(ph):
        c, sn = np.cos(f), np.sin(f); ap = G([10.2 * c - 1.6, 28.0 * sn]); ba = G([23.4 * c - .6, 46.0 * sn]); ax = ba - ap; L_ = np.linalg.norm(ax); ax /= L_; n = G([-ax[1], ax[0]]); w = 6.6 if 1 < i < 7 else 6.2; q = [ap + n * 1.4 - ax * .4, ap + n * 3.0 + ax * L_ * .35, ba + n * w * .98 - ax * 1.4, ba + n * w * .55 + ax * 1.4, ba + ax * 2.3, ba - n * w * .55 + ax * 1.4, ba - n * w * .98 - ax * 1.4, ap - n * 3.0 + ax * L_ * .35, ap - n * 1.4 - ax * .4, ap - ax * 1.0]; k = E([tuple(v) for v in q]); A, B = G(E([tuple(ap)])[0]), G(E([tuple(ba)])[0]); d = (B - A) / np.linalg.norm(B - A)
        s.peca('piram', s.poli(k) & mi, 3.6, 1.3, 1.8, rel=.75 * s.fibras(d[0] * um, d[1] * um, 9, 5 + i, .5), linha=.95, tex=False, nome=f'pir{i}'); papilas.append((A, d))
    # cálices e pelve
    H0 = G(E([(-15.5, -3)])[0]); maj = [G(E([v])[0]) for v in ((-6.4, 17), (-3.2, -1), (-6.4, -18))]; G_ = [(0, 1, 2), (3, 4, 5), (6, 7, 8)]; mk = s.poli(E([(-7, 6), (-14, 8), (-22, 1.5), (-26, -9), (-22.5, -13.5), (-17, -10), (-11, -10), (-7, -8)]))
    for M_, g in zip(maj, G_):
        mk |= s.tubo([tuple(H0), tuple((H0 + M_) / 2), tuple(M_)], [4.4, 3.4, 2.7])
        for i in g: A, d = papilas[i]; mk |= s.tubo([tuple(M_), tuple((M_ + A) / 2 - d * 1.2), tuple(A - d * 1.4)], [2.4, 1.5, 1.7]); n = G([-d[1], d[0]]); mk |= s.poli([tuple(A - d * 2.6 + n * 1.2), tuple(A + n * 3.4 + d * 1.6), tuple(A + n * 2.2 + d * 1.2), tuple(A - d * .2), tuple(A - n * 2.2 + d * 1.2), tuple(A - n * 3.4 + d * 1.6), tuple(A - d * 2.6 - n * 1.2)])
    s.peca('pelve_r', mk, 4.0, 2.2, 2.2, linha=1.0, nome='pelvee')
    # suprarrenais
    s.peca('supra_r', s.poli(D([(-21, 42), (-18, 53), (-10, 63.5), (-3, 70), (2, 69), (6, 61), (11, 53.6), (9, 50.4), (0, 51.6), (-9, 49.0), (-15, 41.5), (-18.6, 39)])), 4.2, 3.2, 3.4, linha=1.2, rel=.45 * s.ruido(1.8, 2, 7), nome='suprad'); s.peca('supra_r', s.poli(E([(-23, 37), (-24, 48), (-17, 58), (-6, 64.5), (4, 64), (9, 58), (3, 55.8), (-7, 54.8), (-14.6, 49.4), (-17.8, 38)])), 4.6, 3.2, 3.4, linha=1.2, rel=.45 * s.ruido(1.8, 2, 8), nome='suprae')
    # bexiga
    bx = s.poli([(-29, -93), (-19, -86.5), (0, -84), (19, -86.5), (29, -93), (30, -104), (22, -115), (8, -121.6), (0, -122.6), (-8, -121.6), (-22, -115), (-30, -104)]); s.peca('bexig', bx, 4.4, 9., 11, linha=1.4, rel=.55 * s.fibras(.35 * np.sign(X) * P.sobe(np.abs(X), 0, 14), um, 10, 6, .5), tex=False, nome='bexiga'); s.peca('bexig', s.tubo([(0, -120), (0, -140)], 3.6), 3.4, 2.2, 2.6, linha=1.1, nome='uretra')
    vin = (P.sobe(-Y, -105, -92) * P.sobe(Y, -127, -120)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin)
    s.salva('i162', rimd=tuple(cR + G([-6, 0])), cortex=E([(27.5, 8)])[0], piramide=tuple(papilas[4][0] + papilas[4][1] * 8), pelve=E([(-15, -2)])[0], suprad=D([(-4, 60)])[0], suprae=E([(-6, 60)])[0], ureterd=(-28.6, -40), uretere=(28.8, -40), bexiga=(0, -102), aorta=(9.6, 14), cava=(-10.4, 14))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
