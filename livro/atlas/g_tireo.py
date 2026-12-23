"""Tireoide: o pescoço de frente, com a glândula modelada (o atlas 3D não a tem) sobre a traqueia, e o perfil normal e com bócio."""
import sys, os
from tronco import *
from skimage.measure import marching_cubes
from elenco import *; import cena
P.CORES.update({'tireoide': ['#F0AE97', '#CE7059', '#A44635', '#702A20', '#401510'], 'musc_claro': ['#FBE3D8', '#EFBFAF', '#DB9A89', '#AE6A5B', '#6E3A30'], 'ligamento': ['#FBF3E0', '#EFE0C0', '#D8C295', '#A88D5E', '#665231']})


def glandula(passo=.75):
    """dois lobos de 4 a 5 cm e o istmo na frente do 2º ao 4º anel, por união macia de esferas"""
    x, y, z = [np.arange(a, b, passo) for a, b in ((-40, 40), (-126, -70), (1348, 1428))]; X = np.stack(np.meshgrid(x, y, z, indexing='ij'), -1).astype(np.float32)
    def cadeia(pts, n=26):
        p = np.array(pts, float); t = np.linspace(0, 1, len(p)); u = np.linspace(0, 1, n); from scipy.interpolate import PchipInterpolator as I; q = I(t, p)(u); return q
    esf = []
    for s, g in ((1, .97), (-1, 1.05)):
        for q in cadeia([(s * 18.5, -99, 1413.5, 3.0), (s * 21., -99, 1404, 6.4), (s * 22.6, -99.5, 1392, 8.9 * g), (s * 21.8, -100, 1379, 10.2 * g), (s * 19.6, -99.5, 1368.5, 8.2 * g), (s * 17.6, -98, 1361.5, 4.4)]): esf.append((q[:3], q[3], (1., .92, 1.18)))
    for a in np.linspace(-1, 1, 15): esf.append((np.array([a * 17., -(104.5 + 8.2 * np.cos(a * 1.35)), 1375.5 - 2. * (1 - a * a)]), 4.6 + 1.6 * a * a, (1., .78, 1.45)))
    k = 1.5; ac = np.zeros(X.shape[:3], np.float32)
    for c, r, esc in esf: ac += np.exp(-(np.linalg.norm((X - c) / np.array(esc), axis=-1) - r) / k)
    f = -k * np.log(ac + 1e-9) + 1.9; rr = np.random.default_rng(3)
    for lam, am in ((7.5, .62), (4.2, .34)):
        for _ in range(9): d = rr.normal(0, 1, 3); d /= np.linalg.norm(d); f += am / 3.4 * np.sin(X @ d.astype(np.float32) * 2 * np.pi / lam + rr.uniform(0, 6.28))
    from scipy import ndimage as nd; lb, _ = nd.label(f < 0); m = np.bincount(lb.ravel())[1:].argmax() + 1; f = np.where((lb == m) | (f >= 0), f, 1.); v, t, _, _ = marching_cubes(f, 0.); return (v * passo + [x[0], y[0], z[0]]).astype(np.float32), t.astype(np.int32)


if sys.argv[1] == 'frente':
    D = G([0, 42., 33.])                                   # leva as peças do atlas para o pescoço do paciente (fúrcula com fúrcula)
    PE = ['FJ1521', 'FJ1521M', 'FJ2541', 'FJ2808', 'FJ2440', 'FJ2769', 'FJ2786', 'FJ2804', 'FJ2790', 'FJ2789', 'FJ2781', 'FJ2783', 'FJ2799', 'FJ2801', 'FJ2772', 'FJ1573', 'FJ1595', 'FJ1562', 'FJ1583'] + CLAV + ach('manubrium')
    for k in PE: v, f_ = malha(k); cena._c[k] = (v + D.astype(v.dtype), f_)
    v, f_ = glandula(); cena._c['TIREO'] = (v + D.astype(np.float32), f_); cena.IND['TIREO'] = {'n': 'Thyroid gland', 'v': 1}
    p = paciente(3); de_pe(p, .14); p.dobra('pescoco', ('x', -14 * .35)); p.dobra('cabeca', ('x', -14 * .65)); C, L = (0, -70, 1429), 252.; S = cena_(860, 860, C, 0, -12, L); ele(S, p, (), oculos=False)
    corte = np.linspace(0, 1, S.H)[:, None] * np.ones((1, S.W)); ch = .3 * cena.cerdas(S.H, S.W, 7 * S.e, 16, 31) + .7 * cena.cerdas(S.H, S.W, 26 * S.e, 5, 32); S.pinta(luz=LZ_, amostras=16, some=(P.sobe(.985 - corte - .03 * ch, 0, .02) * P.sobe(corte - .035 - .03 * ch, 0, .02)).astype(np.float32))
    t = Tronco(S.W, S.H, C, L); t.F, t.vi = S.F, S.vi; xx, zz = t.xx, t.zz - C[2]; py = lambda q: (S.H / 2 - S.vi.pixel(G(q, float))[1]) * S.vi.mm; a, b = py([0, -87, 1477]), py([0, -92, 1336]); mz, hz = (a + b) / 2, (a - b) / 2; print('janela', a, b)
    q = (zz - mz) / hz; j = P.sobe(1 - (np.abs(xx) / (50 - 7 * q)) ** 2.4 - np.abs(q) ** 3.2 + .05 * (t.r1 - .5), 0, .05).astype(np.float32); t.janela(j)
    def aneis(cc, T, tipo, c, I):
        s_ = (zz - (1370 - C[2]) + .010 * xx ** 2) / 5.4; f = s_ - np.floor(s_); w = (P.sobe(f, .60, .70) * (1 - P.sobe(f, .86, .96)) * (tipo == 'traqueia') * .52)[..., None]; cc = cc * (1 - w * (1 - P.hexa('#A9786A'))); k = (np.isin(I, [c.nomes.index(n) for n in ('FJ2440',)]))[..., None]; return np.where(k, cc * .55 + .45 * P.hexa('#F7D9A0'), cc)
    t.orgaos([(['FJ1521', 'FJ1521M', 'FJ1562', 'FJ1583'], 'musculo')], some=j, extra=.40)
    t.orgaos([(['FJ2541'], 'traqueia'), (['FJ2808', 'FJ2440'], 'cartilagem'), (['FJ2786', 'FJ2804', 'FJ2790', 'FJ2789'], 'ligamento')], some=j, corfun=aneis)
    t.ossos(['FJ2772'], some=j); Zt, _, It, _ = t.orgaos([(['TIREO'], 'tireoide')], some=j, linha=1., extra=.10, devolve=True); gl = P.sobe(P.borra(cv2.dilate((It >= 0).astype(np.float32), np.ones((3, 3))), 1.6 * t.e), .3, .8)
    t.orgaos([(['FJ1573', 'FJ1595'], 'musc_claro')], some=j, alfa=(.95 - .74 * gl).astype(np.float32)); t.ossos(ach('manubrium') + CLAV, some=j)
    # borda da janela: sombra de dentro e fio de tinta
    g = P.borra(j, 5 * t.e); s1 = np.clip(P.borra(1 - j, 9 * t.e) * j, 0, 1) * .5; t.F.img = t.F.img * (1 - s1[..., None] * (1 - P.hexa('#7A3A2C')))
    t.fim(os.path.join(PL, 'tireo-frente.png'), reduz=int(860 * ESC)); d = lambda x, y, z: G([x, y, z]) + D
    anota('tireo-frente', hioide=d(-18, -120, 1431), tireoide=d(-13, -113, 1414), cricoide=d(-9, -110, 1396), istmo=d(0, -115, 1375), loboD=d(-24, -104, 1385), loboE=d(24, -104, 1385), furcula=d(0, -131, 1325))

if sys.argv[1] in ('perfil-a', 'perfil-b'):
    p = paciente(3); v = p.v0
    if sys.argv[1] == 'perfil-b': A = 17 * np.exp(-((v[:, 2] - 1396) / 19.) ** 2 - (np.abs(v[:, 0]) / 34.) ** 2.4) * (v[:, 1] < -20); v[:, 1] -= A; v[:, 2] -= .12 * A
    de_pe(p, .14); p.dobra('pescoco', ('x', -4)); p.dobra('cabeca', ('x', -7)); C = (0, -88, 1428); S = cena_(400, 560, C, -90, 0, 148); ele(S, p, (), oculos=False); W, H = S.W, S.H; u = np.linspace(0, 1, H)[:, None] * np.ones((1, W)); w = np.linspace(0, 1, W)[None] * np.ones((H, 1)); ch = .3 * cena.cerdas(H, W, 7 * S.e, 16, 31) + .7 * cena.cerdas(H, W, 26 * S.e, 5, 32)
    S.pinta(luz=LZ_, amostras=16, some=(P.sobe(.98 - u - .04 * ch, 0, .025) * P.sobe(u - .02 - .04 * ch, 0, .025) * P.sobe(w - .02 - .05 * ch, 0, .05)).astype(np.float32)); S.salva('tireo-' + sys.argv[1], reduz=int(400 * ESC))
    pel, _ = p.pele(); m = np.abs(pel[:, 0]) < 4; f_ = lambda z: pel[m & (np.abs(pel[:, 2] - z) < 3)][:, 1].min(); anota('tireo-' + sys.argv[1], cric=G([0, f_(1440), 1440]), furc=G([0, f_(1374), 1374]), meio=G([0, f_(1396), 1396]))
