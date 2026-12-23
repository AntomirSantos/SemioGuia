"""Fácies: atípica, hipocrática, cushingoide, basedowiana. O mesmo rosto em quatro estados."""
from elenco import *
import cena, cv2, maos
from expressao import *
qual = sys.argv[1]; p = paciente(3); de_pe(p, .14); a0 = p.a0; ax, z = np.abs(a0[:, 0]), a0[:, 2]; k = dict(oculos=False, sobrancelha=1.45); mais = []; fr = lambda x0, z0, rx, rz, s=1: (lambda c, T, A, sk: 0)
def mancha(cor, forca, regioes, tudo=False):
    def f(c, T, A, sk):
        x, zz = np.abs(A[..., 0]), A[..., 2]; m = np.zeros(x.shape, np.float32)
        for x0, z0, rx, rz, g in regioes: m = np.maximum(m, g * np.exp(-(((x - x0) / rx) ** 2 + ((zz - z0) / rz) ** 2)))
        m = m * sk * (1. if tudo else P.sobe(-A[..., 1], 38, 60)); return c * (1 - (forca * m)[..., None] * (1 - P.hexa(cor)))
    return f
def larga(z0, rz, dx, y0=-20, xm=20, fy=None):
    """engorda (ou afina, dx negativo) as laterais do rosto numa altura"""
    w = np.exp(-((z - z0) / rz) ** 2) * P.sobe(ax, xm, 62) * ((a0[:, 1] < y0 + 45) if fy is None else P.sobe(-a0[:, 1], *fy)) * (1 - P.sobe(ax, 76, 84) * (z > 1530)); p.v0 = (p.v0 + np.stack([np.sign(a0[:, 0]) * dx * w, np.zeros_like(w), np.zeros_like(w)], 1)).astype(np.float32)
if qual == 'hipocratica':
    larga(1535, 24, -9.5); larga(1606, 20, -6.5); larga(1505, 20, -5.); move(p, (0, 1552), (13, 20), (0, -1.8, 0))
    for s in (1, -1): move(p, (s * 33, 1594), (17, 8), (0, 1.2, -1.)); move(p, (s * 40, 1532), (15, 16), (0, 7.5, 0)); move(p, (s * 47, 1556), (13, 7), (0, -2.6, 0)); o, f = p.olho0['L' if s > 0 else 'R']; p.olho0['L' if s > 0 else 'R'] = (o + np.float32([0, 1.4, 0]), f)
    n = np.exp(-((ax / 17) ** 2 + ((z - 1548) / 14) ** 2)) * (a0[:, 1] < -118); p.v0[:, 0] *= 1 - .20 * n; [palpebra(p, l, fecha=.26, sobe=0) for l in 'LR']; b = np.exp(-((ax / 30) ** 4 + ((z - 1508) / 11) ** 4)) * (a0[:, 1] < -90); p.v0[:, 2] += (1508 - p.v0[:, 2]) * .42 * b
    mais += [mancha('#D8C8A8', .60, [(0, 1500, 900, 900, 1)], True), mancha('#6E5560', .54, [(31, 1569, 15, 8.5, 1), (22, 1583, 8, 8, .6)]), mancha('#8A6A58', .46, [(43, 1528, 11, 19, 1), (64, 1604, 13, 17, .7)]), rugas([[(s * 18, 1546), (s * 27, 1534), (s * 34, 1518), (s * 35, 1505)] for s in (1, -1)] + [[(s * 20, 1563.5), (s * 30, 1559.5), (s * 41, 1563)] for s in (1, -1)], .9, forca=.5)]; k.update(cor_labio=.30, bochecha=.0)
if qual == 'cushingoide':
    larga(1530, 34, 12.5); larga(1497, 24, 9.5); larga(1562, 22, 5.); larga(1470, 17, 13., xm=2, fy=(62, 100))
    for s in (1, -1): move(p, (s * 42, 1524), (23, 24), (0, -7., 0)); move(p, (s * 30, 1482), (24, 15), (s * 4, -4.5, -2.5)); palpebra(p, 'L' if s > 0 else 'R', fecha=.16, sobe=.55)
    move(p, (0, 1458), (52, 15), (0, -4, -6.), frente=-30); mais += [mancha('#E8745C', .34, [(46, 1530, 27, 23, 1), (0, 1534, 13, 10, .5), (0, 1476, 20, 10, .55)])]; k.update(bochecha=.10)
if qual == 'basedowiana':
    larga(1530, 26, -6.5); larga(1604, 20, -3.5); larga(1500, 18, -3.5)
    for s in (1, -1):
        l = 'L' if s > 0 else 'R'; move(p, (s * 41, 1531), (15, 17), (0, 6.0, 0)); c = p.olho0[l][0].mean(0); w = np.exp(-(np.linalg.norm(p.v0 - c, axis=1) / 17.5) ** 4) * (a0[:, 1] < -100); p.v0 = (p.v0 + w[:, None] * np.float32([0, -3.6, 0])).astype(np.float32); o, f = p.olho0[l]; p.olho0[l] = (o + np.float32([0, -4.2, 0]), f); palpebra(p, l, fecha=0, abre=3.1, cai=2.5)
    move(p, (0, 1604), (60, 10), (0, 0, 2.5)); g = np.exp(-((ax / 34) ** 2 + ((z - 1392) / 21) ** 2)) * P.sobe(-a0[:, 1], 8, 40) * (z < 1440); p.v0 = (p.v0 + g[:, None] * np.float32([0, -15, 0]) + (g * 6.)[:, None] * np.stack([np.sign(a0[:, 0]) * P.sobe(ax, 4, 30), 0 * ax, 0 * ax], 1)).astype(np.float32); mais += [mancha('#EE8F78', .16, [(44, 1540, 20, 14, 1)]), mancha('#A8745C', .30, [(44, 1524, 10, 17, 1)])]; k.update(pupila=.36)
W, H = 420, 580; S = cena_(W, H, (0, -60, 1540), 0, 0, 224); ele(S, p, ('camiseta',), **k)
if mais: S.cam[0]['k']['mais'] = maos.soma(*mais)
S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05); S.salva('ecto-' + qual, reduz=int(W * ESC))
