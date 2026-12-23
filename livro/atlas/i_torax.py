"""Tórax e pescoço de frente, pele transparente: 65 (coração isolado), 74 (para onde o sopro caminha), 78 (o pescoço como manômetro). uso: i_torax.py s65 | s74a | s74b | s74c | s78"""
from tronco import *
from pe import por_dentro, livre_de
from poses import tubo_var, anota
import cena
ESC = float(os.environ.get('ESC', 1.)); FI = float(os.environ.get('FINO', 2)) / 2.
P.CORES.update({'veia_c': ['#E3EAF3', '#BFCEE1', '#92A9C6', '#5F7797', '#384A63'], 'veia_v': ['#D3DDEA', '#9FB4CF', '#6D88AC', '#465F82', '#2A3C56'], 'vazia': ['#F7F2EE', '#E9E2E0', '#CFCACD', '#9C98A0', '#66626C']})


def banho(t, caminhos, cor='#C0342A', forca=.62, borda=5.):
    """mancha de aquarela que nasce forte e se espalha: lista de (pontos (x, z), raios em mm)"""
    A = np.zeros((t.H, t.W), np.float32); n = 260
    for pts_, r in caminhos:
        q = G(pts_, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; from scipy.interpolate import CubicSpline
        w = np.linspace(0, u[-1], n); c = CubicSpline(u, q, bc_type='natural')(w) if len(q) > 2 else np.stack([np.interp(w, u, q[:, i]) for i in (0, 1)], 1); rr = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r)
        k = 4; xx, zz = t.xx[::k, ::k], t.zz[::k, ::k]; m = np.zeros(xx.shape, np.float32)
        for i in range(0, n, 2): m = np.maximum(m, P.sobe(rr[i] - np.hypot(xx - c[i, 0], zz - c[i, 1]) + 2.6 * (t.r1[::k, ::k] - .5) * 2, -borda, borda) * (1 - .42 * i / n))
        A = np.maximum(A, cv2.resize(m, (t.W, t.H), interpolation=cv2.INTER_CUBIC))
    g = P.ruido(t.H, t.W, 26 / t.mm, 4, 9); A = np.clip(A, 0, 1) * forca * (.80 + .40 * g); A = A.astype(np.float32); e = P.borra(A, 1.2 / t.mm).astype(np.float32); bd = np.clip(np.hypot(cv2.Sobel(e, cv2.CV_32F, 1, 0), cv2.Sobel(e, cv2.CV_32F, 0, 1)) / t.mm * .9, 0, .16); a = np.clip(A + bd, 0, .9)[..., None]; t.F.img = (t.F.img * (1 - a * (1 - P.hexa(cor)))).astype(np.float32)


def base(PX, H, c, larg, z0, z1, semi=0): t = Tronco(int(PX * ESC * FI), int(H * ESC * FI), c, larg); t.pele(z0=z0, z1=z1, corte_braco=1160); return t


def s74(nome, caminhos):
    PX, H = 1240, 1480; t = base(PX, H, (16, -100, 1268), 372, 1052, 1470); J = t.janela_costal(); jan = J * .92; t.janela(jan); t.orgaos([('pulmao', 'pulmao')], .55, jan); Z, N, I, n = t.coracao(some=jan, vasos=False)
    a = t.transparencia(I, .60, largo=135); t.ossos(costelas() + list(NC) + ESTERNO, alfa=1 - a, vis=(J > .02)); t.ossos(CLAV, .9)
    banho(t, caminhos); t.fim(f'../pl/{nome}.png', 620); anota(nome, ao=(-24, -100, 1263), ac=(25, -100, 1229), mi=(76, -100, 1163), axi=(140, -100, 1206), pesc=(-36, -100, 1408), pesc2=(36, -100, 1402))


def s65():
    PX, H = 1500, 1500; t = Tronco(int(PX * ESC * FI), int(H * ESC * FI), (22, -100, 1256), 204); zz, xx, ch = t.zz, t.xx, t.ch; som = (P.sobe(1344 - zz - 5 * ch, 0, 9) * P.sobe(100 - np.abs(xx - 22) - 5 * ch, 0, 9)).astype(np.float32); so = som * np.where(zz > 1296, P.sobe(50 - np.abs(xx - 2) - 5 * ch, 0, 7), 1).astype(np.float32)
    t.coracao(some=so, cisco=300); t.fim('../pl/i65.png', 1000); anota('i65', ponta=(74, -100, 1178))


def s78():
    PX = 1500; t = Tronco(int(PX * ESC * FI), int(PX * ESC * FI), (-2, -100, 1322), 316); t.pele(z0=1160, z1=1496, corte_braco=1150, bracos=False); zz, xx, ch = t.zz, t.xx, t.ch
    som = (P.sobe(zz - 1172 - 8 * ch, 0, 10) * P.sobe(1462 - zz - 8 * ch, 0, 10) * P.sobe(148 - np.abs(xx + 2) - 8 * ch, 0, 10)).astype(np.float32); j = som * (1 - P.sobe(((xx + 14) / 92.) ** 2 + ((zz - 1316) / 136.) ** 2, .84, 1.02)).astype(np.float32)
    t.orgaos([(['FJ2541'], 'traqueia')], .55, j); t.coracao(some=j, alfa=.34, vasos=False); t.orgaos([(['FJ2439'], 'veia_v')], .92, j); t.orgaos([(['FJ3645', 'FJ3583'], 'veia_v')], .98, j)
    car = tubo_var([(-13, -112, 1306), (-18, -116, 1330), (-20, -120, 1360), (-22, -124, 1396), (-25, -126, 1430), (-28, -126, 1456)], [5.4, 4.6, 4.3, 4.3, 4.8, 4.2]); por_dentro(t, [('car', *car)], 'arteria', .96, j, linha=.9)
    J_ = [(-20, -119, 1312), (-26, -121, 1336), (-31, -124, 1360), (-36, -126, 1390), (-41, -124, 1420), (-46, -118, 1456)]; R = [7.4, 7.2, 7.0, 7.0, 6.6, 6.2]; TOP = 1386.
    por_dentro(t, [('jug', *tubo_var(J_, R))], 'vazia', .72, j * (zz >= TOP - .5), linha=.8); por_dentro(t, [('jug', *tubo_var(J_, [r + .5 for r in R]))], 'veia_v', 1., (j * (zz < TOP)).astype(np.float32), linha=1.)
    por_dentro(t, [('ecm', *cena.malha('FJ1595'))], 'musculo', .34, j * (xx < 0), linha=.7)
    ext = tubo_var([(-39, -132, 1458), (-47, -131, 1430), (-56, -126, 1402), (-65, -117, 1374), (-70, -108, 1352), (-60, -105, 1338)], [2.9, 3.0, 3.1, 3.3, 3.4, 3.4]); por_dentro(t, [('ext', *ext)], 'veia_v', .98, j, linha=.9)
    t.ossos(CLAV + ['FJ3290', 'FJ3178'], .72, j); t.fim('../pl/i78.png', 1000); anota('i78', topo=(-35, -100, TOP), jugi=(-28, -100, 1352), vazia=(-42, -100, 1424), jext=(-62, -100, 1392), car=(-22, -100, 1396), vcs=(-15, -100, 1290), atrio=(-24, -100, 1226), clav=(-92, -100, 1350), ecm=(-56, -100, 1446), manu=(0, -100, 1310), angulo=(0, -100, 1283))


SO = {'s74a': [([(-24, 1262), (-15, 1310), (-28, 1360), (-37, 1412)], [19, 15, 12, 8]), ([(-24, 1262), (0, 1306), (26, 1356), (36, 1408)], [19, 15, 12, 8])], 's74b': [([(26, 1230), (44, 1200), (70, 1166)], [16, 17, 20])], 's74c': [([(74, 1164), (108, 1178), (140, 1206)], [21, 18, 14])]}
if __name__ == '__main__':
    for n in sys.argv[1:]: s74(n, SO[n]) if n in SO else globals()[n]()
