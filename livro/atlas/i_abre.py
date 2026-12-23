"""Aberturas das partes do livro: metade pele, metade anatomia. uso: i_abre.py s47"""
import sys; from poses import *
import pe, cena, maos, raios
from corta import Janela, recorta, parede, lamina, fibras
from pescoco import Alinha
from gente import tubo
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'veia_v': ['#D3DDEA', '#9FB4CF', '#6D88AC', '#465F82', '#2A3C56'], 'esclera3': ['#FFFFFF', '#F4F1EC', '#D8D6D4', '#A9A8A8', '#77767A'], 'cart_c': ['#FBFAF3', '#E4E6E0', '#C2C9C8', '#8E999C', '#58646A'], 'tireoide': ['#F0AE97', '#CE7059', '#A44635', '#702A20', '#401510'], 'parot': ['#FBEFD8', '#F1D6AE', '#DDB184', '#B07F58', '#7A5238'], 'gengiv': ['#F8CDBF', '#E79C8C', '#C56E62', '#8B4340', '#4E2224'], 'carne': ['#E9B3A0', '#CC8070', '#A2574B', '#6E332D', '#3E1916'], 'iris_c': ['#C9A173', '#8A5A34', '#5B3A22', '#3A2416', '#1E120B']})


def glandula_():
    a = sys.argv[:]; sys.argv = ['g_tireo.py', 'nada']
    try: import g_tireo
    finally: sys.argv = a
    return g_tireo.glandula()


if q == 's47':
    p = paciente(NV); de_pe(p, .14); al = Alinha(p); s01 = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
    def M(v):        # do atlas para a cabeça e o pescoço dele
        v = np.asarray(v, float); a = al(v); b = np.stack([v[:, 0] * .985, v[:, 1] * .975 + 29.5, v[:, 2] + np.interp(v[:, 2], [1420, 1560, 1640], [44., 47., 53.])], 1); t = s01((v[:, 2] - 1396) / 46.)[:, None]; r = a * (1 - t) + b * t; return p.leva(r, *p.perto(r)).astype(np.float32)
    zc = lambda x: np.interp(x, [0, 26, 60, 92, 112, 130], [1342, 1346, 1358, 1390, 1434, 1480]); ore = lambda v: np.where(v[:, 0] > 60, ((v[:, 1] + 32 - .10 * (v[:, 2] - 1560)) / 23.) ** 2 + ((v[:, 2] - 1561) / 34.) ** 2 - 1, 9.) * 20
    XP = -17.; xc = lambda z: np.interp(z, [1440, 1464], [XP, .8]); fi = lambda v: np.minimum(v[:, 0] - xc(v[:, 2]), v[:, 2] - zc(v[:, 0]) - 34 * P.sobe(v[:, 1], -44, 34) * P.sobe(v[:, 0], 14, 74)); fp = lambda v: np.minimum(fi(v), ore(v))
    pv, pf = p.pele(); wv, wf, _ = recorta(*parede(pv, pf, .9, 2.4), [], lambda v: 1452 - v[:, 2]); w2, g2, _ = recorta(*parede(pv, pf, XP + .4, 2.4), [], lambda v: np.maximum(1300 - v[:, 2], v[:, 2] - 1458))
    S = cena_(1000, 1000, (6, -42, 1522), float(os.environ.get('AZ', 33)), 3, 404)
    with Janela(fi, {'pele': fp}): ele(S, p, (), oculos=False, sobrancelha=1.45)
    lado_ = lambda v: .6 - v[:, 0]      # só a metade esquerda
    FR = G([0, -float(os.environ.get('FR', 9)), 0], np.float32)      # laringe, traqueia e tireoide um pouco à frente, para aparecerem
    meio_ = lambda v: XP + 1. - v[:, 0]
    def peca(k, d=0.): v, f = cena.malha(k); v = M(v) + np.float32(d); v, f, _ = recorta(v, f, [], meio_ if v[:, 2].max() < 1500 and k != 'FJ1573' and not k.startswith('FJ125') and not k.startswith('FJ126') else lado_); return (k, v, f)
    def poe_(mt, ks, nome=None, d=0., **kw): S.objeto(nome or mt, [peca(k, d) for k in ks], None, mt, **kw)
    S.objeto('parede', [('w1', wv, wf), ('w2', w2, g2)], None, 'carne', corfun=lambda c, T, A: c * (1 - (P.sobe(np.nan_to_num(A)[..., 2], 1560, 1600) * .8)[..., None]) + P.hexa('#EFC3AE') * (.72 + .3 * T[..., None]) * (P.sobe(np.nan_to_num(A)[..., 2], 1560, 1600) * .8)[..., None])
    OSSOS = ['FJ3200', 'FJ3274', 'FJ3309', 'FJ3281', 'FJ3394', 'FJ3287', 'FJ3269', 'FJ3272', 'FJ3265', 'FJ3199', 'FJ3289']; poe_('osso', OSSOS + ['FJ3237', 'FJ3290']); poe_('osso', ['FJ2772'], 'hioide', FR)
    poe_('cart_c', ['FJ2556', 'FJ2555'], 'nariz'); poe_('cart_c', ['FJ2808', 'FJ2440'], None, FR); poe_('traqueia', ['FJ2541'], None, FR); poe_('gengiv', ['FJ1252', 'FJ1253']); poe_('dente', [f'FJ{i}' for i in range(1254, 1268)])
    # olho na órbita, com três músculos
    poe_('esclera3', ['FJ1317']); poe_('iris_c', ['FJ1297'])
    # pescoço
    poe_('musculo', ['FJ1573', 'FJ1577', 'FJ1555', 'FJ1560', 'FJ1578', 'FJ1562', 'FJ1532M', 'FJ1571', 'FJ1570', 'FJ1538M', 'FJ1520', 'FJ2740', 'FJ1572'], 'mus_pesc'); poe_('parot', ['FJ2766'], 'subm')
    gv, gf_ = glandula_(); gv, gf_, _ = recorta(M(gv) + FR, gf_, [], meio_); S.objeto('tireo', gv, gf_, 'tireoide')
    tb = lambda pts, r: (lambda v, f: (M(v), f))(*tubo_var(G(pts, float), G(r, float), 90, 20))
    ec = cena.malha('FJ1573')[0]; bo = lambda z: (lambda m: (ec[m][np.argmin(ec[m, 1] - .75 * ec[m, 0])]))(np.abs(ec[:, 2] - z) < 4); print({z: bo(z).round() for z in (1330, 1350, 1370, 1390, 1410, 1430, 1450, 1470)})
    dz = float(os.environ.get('DV', 0)); C_ = lambda z, dx, dy: (bo(z)[0] + dx + 3., bo(z)[1] + dy + 1., z)
    S.objeto('carot', [('c1', *tb([(17, -104, 1322), (21, -108, 1350), C_(1376, -9, -3), C_(1396, -11, -7)], (4.4, 4.6, 4.8, 5.6))), ('c2', *tb([C_(1395, -11, -6), C_(1420, -10, -5), C_(1446, -8, 2), (36, -100, 1482)], (4., 3.6, 3.2, 2.8))), ('c3', *tb([C_(1394, -12, -8), C_(1412, -13, -13), C_(1434, -8, -14), (44, -104, 1476)], (3.4, 3.2, 2.8, 2.2)))], None, 'arteria')
    S.objeto('jug', [('j', *tb([(24, -116, 1322), (30, -116, 1346), C_(1372, -3, 2), C_(1396, -3, 0), C_(1420, -2, 0), C_(1446, 0, 2), (44, -92, 1476)], (6.4, 6.6, 6.6, 6.4, 6., 5.6, 5.)))], None, 'veia_v')
    # músculos da face, sobre o osso
    cv = [cena.malha(k) for k in ('FJ3200', 'FJ3274', 'FJ3281', 'FJ3394', 'FJ3287', 'FJ3269', 'FJ3289', 'FJ3309', 'FJ1252', 'FJ1253') + tuple(f'FJ{i}' for i in range(1254, 1268))]; o = np.cumsum([0] + [len(v) for v, _ in cv])[:-1]; casco = (np.vstack([v for v, _ in cv]), np.vstack([f + i for (_, f), i in zip(cv, o)]))
    def mus(nome, a, b, tend=(.0, .0), forca=.30, n=34, sem=2, cor='musculo', **k): v, f, A = lamina(a, b, casco, **k); v, f, (A,) = recorta(M(v), f, [A], lado_); S.objeto(nome, [(nome, v, f, A)], None, cor, corfun=fibras(n, forca, tend, sem=sem), hachura=.06)
    mus('temporal', [(60, -150, 1548), (62, -146, 1572), (62, -128, 1590), (64, -100, 1596), (66, -72, 1588), (66, -50, 1566), (64, -46, 1546)], [(50, -140, 1506), (50, -132, 1502), (50, -124, 1500)], (.0, .22), nu=46, nv=46, grosso=4.2, sem=4, n=44)
    mus('masseter', [(56, -146, 1484), (60, -132, 1488), (62, -118, 1492), (62, -106, 1494)], [(38, -130, 1440), (40, -118, 1440), (43, -106, 1446), (45, -98, 1458)], (.10, .05), grosso=8.5, sem=5, n=30, afina=(.12, .30), ventre=.10)
    mus('bucinador', [(44, -146, 1476), (42, -142, 1462), (40, -140, 1450)], [(30, -166, 1470), (28, -168, 1461), (28, -166, 1452)], grosso=3., sem=6, dire=(1, -.7, 0))
    mus('zigomatico', [(56, -142, 1498), (52, -148, 1498)], [(27, -171, 1466), (25, -173, 1470)], (.06, .10), nu=16, grosso=4., sem=7, dire=(1, -.8, 0), curva=(1.5, -1.5, -2), afina=(.5, .5), ventre=.25)
    mus('levantador', [(38, -160, 1504), (24, -168, 1506)], [(20, -178, 1476), (10, -183, 1477)], (.05, .10), nu=18, grosso=2.8, sem=8, dire=(.6, -1, 0), afina=(.35, .3))
    mus('abaixador', [(38, -152, 1432), (22, -166, 1428)], [(26, -172, 1456), (22, -174, 1455)], (.05, .10), nu=16, grosso=2.8, sem=9, dire=(.8, -1, 0), afina=(.3, .5))
    # orbicular da boca: meia rosca em volta dos lábios
    t = np.linspace(-90, 90, 60) * np.pi / 180; cx = G([30 * np.cos(t), np.zeros(60), 1461.5 + 15.5 * np.sin(t)]).T; cx[:, 1] = -186 + .0165 * cx[:, 0] ** 2 + 2.; tb2 = tubo_var(cx, np.full(60, 6.2), 80, 22); v, f = tb2; i_ = np.argmin(np.linalg.norm(v[:, None, [0, 2]] - cx[None, :, [0, 2]], axis=2), 1); e = v - cx[i_]; r_ = np.stack([np.cos(t[i_]), np.zeros(len(v)), np.sin(t[i_])], 1); esc = (e * r_).sum(1); v = cx[i_] + r_ * (esc * 1.05)[:, None] + G([0, 1., 0]) * (e[:, 1] * .55)[:, None]; At = np.stack([(esc / 6.2 + 1) / 2, (t[i_] / np.pi + .5), np.ones(len(v))], 1); v, f, (At,) = recorta(M(v), f, [At], lado_); S.objeto('orbicular', [('orb', v, f, At)], None, 'musculo', corfun=fibras(14, .34, (.0, .0), sem=11), hachura=.06)
    # parótida: massa lobulada na frente e abaixo da orelha, com o ducto
    rg = np.random.default_rng(3); from skimage.measure import marching_cubes
    cs = [(G([57 - .10 * abs(z - 1470) * .3, y, z]) + rg.normal(0, 1.2, 3), rg.uniform(4.2, 6.2)) for z in np.arange(1444, 1500, 7.) for y in np.arange(-108, -78, 6.5) if ((y + 92) / 18.) ** 2 + ((z - 1472) / 30.) ** 2 < 1]; lo, hi = np.min([c for c, _ in cs], 0) - 12, np.max([c for c, _ in cs], 0) + 12; gx = [np.arange(a, b, 1.) for a, b in zip(lo, hi)]; X = np.stack(np.meshgrid(*gx, indexing='ij'), -1); ac = sum(np.exp(-(np.linalg.norm(X - c, axis=-1) - r) / 1.6) for c, r in cs); v, f, _, _ = marching_cubes(-1.6 * np.log(ac + 1e-9), 0.); v, f, _ = recorta(M(v + lo), f[:, ::-1], [], lado_); S.objeto('parotida', v, f, 'parot')
    S.objeto('ducto', [('d', *tb([(62, -106, 1482), (61, -120, 1483), (57, -134, 1481), (48, -148, 1476)], (1.7, 1.7, 1.6, 1.4)))], None, 'parot')
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva('i47' + os.environ.get('SUF', ''), reduz=1000)
