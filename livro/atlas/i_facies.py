"""Fácies: 23 (renal, mixedematosa), 24 (acromegálica, parkinsoniana, esclerodérmica), 25 (leonina, adenoidiana, depressão). As outras vêm de g_ecto.py. uso: i_facies.py renal"""
from poses import *
from expressao import *
from boca3d import *
import maos
qual = sys.argv[1]; W, H = 420, 580


def mancha(cor, forca, regioes, tudo=False):
    def f(c, T, A, sk):
        x, zz = np.abs(A[..., 0]), A[..., 2]; m = np.zeros(x.shape, np.float32)
        for x0, z0, rx, rz, g in regioes: m = np.maximum(m, g * np.exp(-(((x - x0) / rx) ** 2 + ((zz - z0) / rz) ** 2)))
        m = m * sk * (1. if tudo else P.sobe(-A[..., 1], 38, 60)); return c * (1 - (forca * m)[..., None] * (1 - P.hexa(cor)))
    return f


if qual == 'adenoidiana':
    from cria import *
    p = cria('crianca', 3); chao(p); abre(p, 8.5); a0 = p.a0; ax, z = np.abs(a0[:, 0]), a0[:, 2]; v = p.v0
    n = np.exp(-((ax / 17) ** 4 + ((z - 1502) / 15) ** 4)) * (a0[:, 1] < -78); v[:, 0] *= 1 - .20 * n      # nariz fino e pequeno
    for s in (1, -1): b = np.exp(-(((a0[:, 0] - s * 30) / 17) ** 2 + ((z - 1509) / 6.5) ** 2)) * (a0[:, 1] < -40); v[:, 1] += 1.2 * b
    p.v0 = v; p.T = None; c = p.ponto('cabeca', p.junta('cabeca') * 0); e = .5 * sum(p.olhos()[l][0].mean(0) for l in 'LR'); S = cena_(W, H, (0, -60, float(e[2]) - 24), 0, 0, 184)
    def olheira(c_, T, A, sk): m = np.exp(-(((np.abs(A[..., 0]) - 31) / 15) ** 2 + ((A[..., 2] - 1515) / 4.5) ** 2)) * sk * (A[..., 1] < -40); return c_ * (1 - (.20 * m)[..., None] * (1 - P.hexa('#9C7A78')))
    poe_cria(S, p, roupinha(p, 'camiseta'), 7., cor_labio=.55, bochecha=.04, mais=maos.soma(pinta_mucosa(p), olheira)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva('ecto-' + qual, reduz=420)
if qual != 'adenoidiana':
    p = paciente(3); de_pe(p, .14); a0 = p.a0; ax, z = np.abs(a0[:, 0]), a0[:, 2]; k = dict(sobrancelha=1.45); mais = []; roupa = ('camiseta',)
    def larga(z0, rz, dx, y0=-20, xm=20, fy=None):
        w = np.exp(-((z - z0) / rz) ** 2) * P.sobe(ax, xm, 62) * ((a0[:, 1] < y0 + 45) if fy is None else P.sobe(-a0[:, 1], *fy)) * (1 - P.sobe(ax, 76, 84) * (z > 1530)); p.v0 = (p.v0 + np.stack([np.sign(a0[:, 0]) * dx * w, np.zeros_like(w), np.zeros_like(w)], 1)).astype(np.float32)
    def nariz(esc, frente_=0.):
        n = np.exp(-((ax / 19) ** 4 + ((z - 1550) / 16) ** 4)) * (a0[:, 1] < -112); p.v0[:, 0] *= 1 + (esc - 1) * n; p.v0[:, 1] -= frente_ * n
    def labios(esc, larg=1.):
        b = np.exp(-((ax / 32) ** 4 + ((z - 1508) / 12) ** 4)) * (a0[:, 1] < -90); p.v0[:, 2] += (p.v0[:, 2] - 1508) * (esc - 1) * b; p.v0[:, 0] *= 1 + (larg - 1) * b; p.v0[:, 1] -= max(0, esc - 1) * 5 * b
    if qual == 'renal':
        for s, l in ((1, 'L'), (-1, 'R')):
            move(p, (s * 33, 1561), (20, 8.5), (0, -7.6, -1.5)); move(p, (s * 33, 1587), (20, 8), (0, -6.0, -1.)); palpebra(p, l, fecha=.40, sobe=.52)
        larga(1545, 26, 3.5); mais += [mancha('#F4EEDF', .46, [(0, 1500, 900, 900, 1)], True), mancha('#E9B8A6', .30, [(33, 1562, 21, 8, 1), (33, 1587, 20, 7, .8)]), rugas([[(s * 13, 1562), (s * 24, 1551.5), (s * 36, 1549.5), (s * 49, 1555)] for s in (1, -1)], 1.1, forca=.44)]; k.update(cor_labio=.40, bochecha=.0)
    if qual == 'mixedematosa':
        larga(1530, 36, 9.); larga(1497, 24, 7.); larga(1470, 17, 9., xm=2, fy=(62, 100)); nariz(1.24, 2.); labios(1.34, 1.05)
        for s, l in ((1, 'L'), (-1, 'R')): move(p, (s * 33, 1561), (20, 9), (0, -5., -2.)); move(p, (s * 34, 1588), (21, 9), (0, -5.4, -2.4)); palpebra(p, l, fecha=.46, sobe=.22); move(p, (s * 42, 1528), (22, 22), (0, -4.5, -1.5))
        mais += [mancha('#EBD8B0', .32, [(0, 1500, 900, 900, 1)], True), mancha('#B08A62', .24, [(33, 1561, 19, 8, 1)]), rugas([[(s * 14, 1561), (s * 26, 1551), (s * 38, 1549.5), (s * 50, 1555)] for s in (1, -1)] + [[(s * 19, 1545), (s * 29, 1532), (s * 36, 1515)] for s in (1, -1)], 1.2, forca=.40)]; k.update(cor_labio=.46, bochecha=.0, sobrancelha=.85)
    if qual == 'acromegalica':
        move(p, (0, 1598), (52, 9), (0, -8.5, 1)); larga(1557, 12, 3.5); larga(1484, 20, 7., fy=(30, 70)); nariz(1.34, 5.5); labios(1.36, 1.06)
        for s in (1, -1): move(p, (s * 45, 1556), (15, 10), (s * 1.5, -7.5, 0)); move(p, (s * 40, 1530), (13, 13), (0, 4.5, 0))
        w = np.exp(-((ax / 34) ** 4 + ((z - 1462) / 24) ** 4)) * (a0[:, 1] < -70); p.v0[:, 1] -= 10 * w; p.v0[:, 2] -= 9 * w * P.sobe(1490 - z, 0, 26); p.v0[:, 0] *= 1 + .16 * w; q_ = np.exp(-((ax / 60) ** 4 + ((z - 1428) / 22) ** 4)) * (a0[:, 1] < -30) * P.sobe(1452 - z, 0, 10); p.v0[:, 1] += 9 * q_
        for s in (1, -1): e = P.sobe(ax, 72, 80) * (np.sign(a0[:, 0]) == s) * (z > 1520) * (z < 1610); c = G([s * 74., -20., 1566.]); p.v0 = (p.v0 + e[:, None] * (p.v0 - c) * .24).astype(np.float32)
        p.v0 = p.v0.astype(np.float32); mais += [rugas([[(s * 20, 1545), (s * 31, 1531), (s * 38, 1512), (s * 38, 1500)] for s in (1, -1)] + [[(-34, 1621), (0, 1624), (34, 1621)], [(-30, 1611), (0, 1614), (30, 1611)]], 1.3, forca=.52)]; k.update(cor_labio=1.)
    if qual == 'parkinsoniana':
        for s, l in ((1, 'L'), (-1, 'R')): move(p, (s * 33, 1600), (26, 10), (0, 0, 4.6)); palpebra(p, l, fecha=0, abre=.7, cai=.2); move(p, (s * 27, 1507), (9, 7), (0, .5, -3.4))
        mais += [mancha('#F3E3CC', .20, [(0, 1500, 900, 900, 1)], True)]; k.update(bochecha=.0); p.dobra('pescoco', ('x', 16)); p.dobra('cabeca', ('x', 4)); k.update(olhar=(0, 0, 0)) if 0 else None
    if qual == 'esclerodermica':
        larga(1535, 26, -5.5); larga(1505, 20, -4.); nariz(.76); labios(.50, .80)
        for s, l in ((1, 'L'), (-1, 'R')): move(p, (s * 41, 1531), (15, 17), (0, 4.2, 0)); palpebra(p, l, fecha=.10, sobe=.3)
        raios = [[(s * a, 1508 + b), (s * (a + 1.5 * a / 20), 1508 + b * 1.9)] for s in (1, -1) for a, b in ((3, 7), (9, 6.6), (15, 5.6), (20, 4), (4, -8), (10, -7.2), (16, -5.6))]; raios = [[q[0], ((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2 + .01), q[1]] for q in raios]
        mais += [rugas(raios, .75, forca=.5), mancha('#FBEFDD', .30, [(0, 1500, 900, 900, 1)], True), mancha('#D8604E', .5, [(44, 1541, 1.6, 1.4, 1), (39, 1533, 1.4, 1.2, 1), (50, 1531, 1.5, 1.3, 1), (24, 1620, 1.5, 1.3, 1), (12, 1493, 1.3, 1.2, 1)])]; k.update(cor_labio=.55, bochecha=.0); BR = [(0, 1616, 40, 12), (46, 1553, 11, 6)]
        mais += [lambda c, T, A, sk: c + (1 - c) * (.42 * sum(np.exp(-(((np.abs(A[..., 0]) - a) / c_) ** 2 + ((A[..., 2] - b) / d) ** 2)) for a, b, c_, d in BR) * sk * (A[..., 1] < -60))[..., None]]
    if qual == 'leonina':
        nariz(1.36, 2.); labios(1.30, 1.04); move(p, (0, 1596), (50, 9), (0, -5, 0)); larga(1530, 30, 5.); rg = np.random.default_rng(5); N = []
        fixos = [(12, 1602, 9), (-12, 1602, 9), (30, 1600, 9), (-30, 1600, 9), (46, 1596, 8), (-46, 1596, 8), (0, 1617, 9), (20, 1619, 9), (-20, 1619, 9), (39, 1614, 8), (-39, 1614, 8), (9, 1634, 8), (-10, 1635, 7), (30, 1634, 7), (-29, 1633, 8), (43, 1549, 8), (-43, 1549, 8), (52, 1534, 9), (-52, 1535, 9), (38, 1532, 8), (-38, 1531, 8), (48, 1515, 8), (-48, 1516, 8), (57, 1551, 7), (-57, 1552, 7), (0, 1478, 8), (13, 1472, 8), (-13, 1473, 8), (27, 1482, 8), (-27, 1483, 8), (37, 1497, 7), (-37, 1498, 7), (14, 1553, 6), (-14, 1553, 6)]
        n_ = P.borra if 0 else None; d_ = p.v0 - G([0, 10., 1555]); d_ = d_ / np.linalg.norm(d_, axis=1, keepdims=True); h = np.zeros(len(z))
        for x, zz, r in fixos: r *= rg.uniform(.9, 1.2); q_ = ((a0[:, 0] - x) / r) ** 2 + ((z - zz) / (r * .9)) ** 2; h = np.maximum(h, r * .46 * np.clip(1 - q_ / 1.25, 0, 1) ** .72 * (a0[:, 1] < -50))
        COR_N = [(x, zz, r * .8) for x, zz, r in fixos]
        p.v0 = (p.v0 + d_ * h[:, None]).astype(np.float32); mais += [mancha('#D79A72', .34, [(0, 1500, 900, 900, 1)], True), lambda c, T, A, sk: c * (1 - (.30 * sk * (A[..., 1] < -50) * np.minimum(1, sum(np.exp(-(((A[..., 0] - x) / r) ** 2 + ((A[..., 2] - zz) / r) ** 2)) for x, zz, r in COR_N)))[..., None] * (1 - P.hexa('#C4705A'))), rugas([[(s * 6, 1610), (s * 5, 1600), (s * 4, 1590)] for s in (1, -1)] + [[(s * 21, 1545), (s * 31, 1530), (s * 34, 1512)] for s in (1, -1)], 1.5, forca=.55)]; k.update(sobrancelha=0., cor_labio=.8, bochecha=.1); [palpebra(p, l, fecha=.22, sobe=.2) for l in 'LR']
    if qual == 'depressao':
        for s, l in ((1, 'L'), (-1, 'R')): move(p, (s * 27, 1507), (9, 7), (0, .5, -4.6)); move(p, (s * 16, 1597), (10, 8), (0, 0, 3.4)); move(p, (s * 46, 1594), (11, 8), (0, 0, -2.6)); palpebra(p, l, fecha=.40, sobe=.06)
        mais += [rugas([[(s * 19, 1545), (s * 30, 1531), (s * 38, 1512), (s * 39, 1497)] for s in (1, -1)] + [[(s * 30, 1503), (s * 34, 1494), (s * 35, 1486)] for s in (1, -1)] + [[(s * 15, 1562), (s * 26, 1556), (s * 40, 1558)] for s in (1, -1)], 1.1, forca=.56), mancha('#8E7480', .30, [(30, 1564, 16, 7, 1)])]; k.update(bochecha=.0, cor_labio=.55); p.dobra('pescoco', ('x', 12)); p.dobra('cabeca', ('x', 12)); k['olhar'] = (0, -.35) if 0 else None; k.pop('olhar')
    c = p.ponto('cabeca', G([0, -60., 1540.])); S = cena_(W, H, (0, -60, float(c[2]) - (0 if qual not in ('parkinsoniana', 'depressao') else 6)), 0, 0, 224); (idoso if qual in ('parkinsoniana', 'depressao') else ele)(S, p, roupa, oculos=False, **k)
    if mais: S.cam[0]['k']['mais'] = maos.soma(*mais) if 'mais' not in S.cam[0]['k'] else maos.soma(S.cam[0]['k']['mais'], *mais)
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva('ecto-' + qual, reduz=420)
