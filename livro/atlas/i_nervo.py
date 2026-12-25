"""Sistema nervoso em corte: via motora (191), via da visão (177), sobre as fatias reais do atlas. uso: i_nervo.py s191 s177a s177b"""
import sys, os
from fatia import *
import corte_at as CA
P.CORES.update({'cinz': ['#F3DCD2', '#DDB9AC', '#BD9184', '#86604F', '#50372D'], 'bran': ['#FFFBF0', '#F6EBD6', '#E2D0B4', '#B09A7B', '#6E5D47'], 'nucl': ['#F0D2C6', '#D6A797', '#B27F6E', '#7C5143', '#4A2F27'], 'vent': ['#DCE7EE', '#B4C8D6', '#87A2B6', '#587387', '#33475A'], 'tron': ['#FFF6E2', '#F1E1C2', '#D9C19A', '#A58C66', '#66553C'], 'calo': ['#FFFDF6', '#F9F0DE', '#E6D8BC', '#B4A37F', '#706349'],
                'via_t': ['#F7AE97', '#E27B60', '#C2523A', '#87301F', '#521A10'], 'via_a': ['#C6D6E6', '#93AFCA', '#6486A8', '#3D5B7B', '#22384F'], 'via_y': ['#FFF3BE', '#F8DE86', '#E3BF51', '#AD8C2F', '#6B561B'], 'cinza_m': ['#E9C9BE', '#CC9E91', '#A7766A', '#734A40', '#452A24'], 'musc_v': ['#F2A08E', '#D8705E', '#B24A3C', '#7A2B22', '#471610'], 'tend_v': ['#FFFDF2', '#F4ECD6', '#DCCFAF', '#A7987A', '#665B45'],
                'cereb': ['#F2CFC0', '#DAA592', '#B67C69', '#7E503F', '#4B2E24'], 'esc_v': ['#FFFFFF', '#F6F2EA', '#DFD8CB', '#A9A092', '#676055'], 'ret_v': ['#FAC3A6', '#EB9470', '#C9694A', '#8B4029', '#542314'], 'iris_v': ['#D9B48C', '#B4834F', '#87592D', '#573617', '#321E0C'], 'crist': ['#F5FAFC', '#DCE8EE', '#B5C8D3', '#7F96A4', '#4C5F6C'], 'hipo': ['#FBC9A2', '#EDA06C', '#CC7743', '#8E4B24', '#552A11'], 'osso_n': ['#FFF8E6', '#F3E5C3', '#DBC492', '#A68E5E', '#665537'], 'seio_n': ['#F6E6DE', '#DFC6BB', '#B79A8E', '#7D6459', '#493830']})
MAT = [(('white matter',), 'bran'), (('callosum',), 'calo'), (('ventricle', 'aqueduct', 'central canal'), 'vent'), (('capsule',), 'calo'), (('midbrain', 'pons', 'medulla'), 'tron'), (('thalam', 'caudate', 'putamen', 'pallid', 'lenti', 'claustr', 'nucleus', 'amygd', 'hippocamp', 'nigra'), 'nucl'), (('fornix', 'septum'), 'calo'), (('cerebell',), 'cereb'), (('tentor',), 'seio_n'), (('pituit',), 'hipo'), (('optic',), 'via_y')]


def cerebro(s, eixo, val, leva=lambda q: q, base=2., sem=(), hemis=True, linha=.95, mat=None):
    """pinta a fatia inteira: fundo branco (substância branca), giros com contorno, núcleos, ventrículos. devolve {id: máscara}"""
    r = {k: x for k, x in CA.corte(eixo, val).items() if k not in sem}; M = {k: CA.mascara(s, pl, leva) for k, (n, pl) in r.items() if pl}; X = s.X; T = np.zeros_like(X, bool)
    for k, m in M.items():
        if not any(w in r[k][0].lower() for w in ('cerebell', 'pons', 'medulla', 'tentor', 'pituit')): T |= m
    f = None
    if hemis and eixo != 0:
        for lado in (X < 0, X > 0): t = T & lado; t = ~s.engorda(~s.engorda(t, 5.), 5.) & lado; f = t if f is None else f | t
    else: f = ~s.engorda(~s.engorda(T, 3.), 3.)
    s.peca('bran', f, base, 1.2, 4., linha=.0, rel=.18 * s.ruido(2.2, 2, 3), nome='fundo')
    def mt(n):
        for ws, m in MAT:
            if any(w in n.lower() for w in ws): return m
        return 'cinz'
    ordem = sorted(M, key=lambda k: ({'bran': 0, 'cinz': 1, 'tron': 2, 'cereb': 2, 'calo': 3, 'nucl': 4, 'vent': 5}.get(mt(r[k][0]), 6), -M[k].sum()))
    for k in ordem:
        m_ = mt(r[k][0]); m = M[k]
        if mat and k in mat: m_ = mat[k]
        if m_ == 'bran': s.peca('bran', s.macio(m, .5), base + .1, 1., 4., linha=0, rel=.18 * s.ruido(2.2, 2, 3), nome=k); continue
        if m_ == 'vent': s.peca('vent', s.macio(m, .4), base - 1.4, -1.6, 2.2, linha=.9, nome=k); continue
        if m_ == 'cinz': s.peca('cinz', s.macio(m, .55), base + .5, 2.2, 3., linha=linha, rel=.35 * s.ruido(1.4, 2, 5), nome=k); continue
        s.peca(m_, s.macio(m, .45), base + (.9 if m_ != 'tron' else 1.4), 1.4 if m_ != 'tron' else 3., 2.6 if m_ != 'tron' else 6., linha=.7 if m_ != 'tron' else 1.05, rel=.3 * s.ruido(1.6, 2, 6), nome=k)
    return M


def neuronio(s, c, mat, r=2.6, ang=90., dend=6., base=9., sem=1, corpo='tri'):
    """corpo de neurônio com dendritos"""
    g = np.random.default_rng(sem); a0 = np.radians(ang); m = s.elip(c, r * 1.05, r * .92, ang)
    for k in range(6 if corpo == 'tri' else 7):
        a = a0 + (np.radians(-62 + 124 * k / 5) if corpo == 'tri' else np.radians(-140 + 280 * k / 6)); p1 = G(c) + G([np.cos(a), np.sin(a)]) * r * .7; p2 = p1 + G([np.cos(a + g.uniform(-.2, .2)), np.sin(a + g.uniform(-.2, .2))]) * dend * g.uniform(.45, .62); p3 = p2 + G([np.cos(a + g.uniform(-.5, .5)), np.sin(a + g.uniform(-.5, .5))]) * dend * g.uniform(.4, .6); p4 = p2 + G([np.cos(a + g.uniform(.5, .9)), np.sin(a + g.uniform(.5, .9))]) * dend * g.uniform(.25, .4)
        m |= s.tubo([tuple(p1), tuple(p2), tuple(p3)], [r * .34, r * .17, r * .07]) | s.tubo([tuple(p2), tuple(p4)], [r * .15, r * .06])
    s.peca(mat, s.macio(m, .12), base, 1.6, 1.4, linha=.9, nome='neuronio%d' % sem); s.peca('via_y' if mat != 'via_y' else 'tend_v', s.elip(c, r * .36), base + 1.6, .5, .5, linha=.6, nome='nucleo%d' % sem)


def s191():
    W, H = 800, 1200; s = Fatia(W, H, 200, (8, 1494), 6); X, Y = s.X, s.Y; T = s.tubo
    # medula (de frente) e bulbo
    zc = 1400.; bul = s.poli([(-13.0, 1502.4), (-13.8, 1494), (-12.6, 1484), (-10.2, 1474), (-9.0, 1458), (-9.4, 1436), (-11.0, 1416), (-12.4, zc), (0, zc - 5), (12.4, zc), (11.0, 1416), (9.4, 1436), (9.0, 1458), (10.2, 1474), (12.6, 1484), (13.8, 1494), (13.0, 1502.4), (0, 1504)]) ; M = cerebro(s, 1, -80., sem=('FJ1831', 'FJ1769', 'FJ1843', 'FJ1773', 'FJ1820', 'FJ1817', 'FJ1770', 'FJ1774', 'FJ1821', 'FJ1822', 'FJ1775', 'FJ1738'))
    r = CA.corte(1, -80.); un = lambda ids: np.logical_or.reduce([CA.mascara(s, r[k][1]) for k in ids if k in r]); u1 = np.ones_like(X); u0 = np.zeros_like(X); mes = s.macio(s.engorda(un(('FJ1817', 'FJ1770', 'FJ1774', 'FJ1821')), .9), 1.6) | s.poli([(-15, 1531), (-19.5, 1546), (19.5, 1546), (15, 1531), (0, 1526)]); pon = s.macio(s.engorda(un(('FJ1822', 'FJ1775')), .6), 1.6)
    s.peca('tron', mes, 2.2, 3.4, 5., linha=1.1, rel=.9 * s.fibras(u0 + .22 * np.sign(X), u1, 9, 4, .5), tex=False, nome='mesencefalo'); s.peca('tron', pon, 3.2, 5.4, 8., linha=1.2, rel=1.0 * s.fibras(u1, -.012 * X * u1, 11, 8, .5), tex=False, nome='ponte')
    s.peca('tron', bul, 3.0, 4.4, 7., linha=1.2, rel=.2 * s.fibras(np.zeros_like(X), np.ones_like(X), 9, 4, .5), nome='bulbo')
    # sulco do meio e pirâmides do bulbo
    for sg in (-1, 1): s.peca('tron', s.poli([(sg * .7, 1502), (sg * 4.4, 1501.5), (sg * 5.4, 1494), (sg * 4.0, 1483), (sg * 1.6, 1475), (sg * .6, 1476)]), 6.6, 1.5, 2., linha=.6, nome='piram%d' % sg); s.peca('tron', s.elip((sg * 9.4, 1494), 2.3, 5.4, sg * 6), 6.6, 1.2, 1.6, linha=.6, nome='oliva%d' % sg)
    # corte da medula na ponta
    ce = (0., zc); el = s.elip(ce, 12.6, 8.6); s.peca('bran', el, 9., .9, 2., linha=1.2, rel=.2 * s.ruido(.8, 2, 4), nome='seccao')
    bo = lambda sg: [(0, zc + 1.0), (sg * 2.4, zc + 1.6), (sg * 3.4, zc + 4.9), (sg * 4.6, zc + 6.6), (sg * 5.3, zc + 5.0), (sg * 4.2, zc + .8), (sg * 6.8, zc - 1.6), (sg * 6.6, zc - 4.8), (sg * 3.8, zc - 5.6), (sg * 2.2, zc - 2.6), (0, zc - 1.2)]
    s.peca('cinza_m', (s.poli(bo(-1)) | s.poli(bo(1))) & el, 9.6, .9, 1.2, linha=.8, rel=.25 * s.ruido(.7, 2, 6), nome='borboleta'); s.peca('vent', s.elip((0, zc + .1), .55), 10.6, -.6, .5, linha=.5, nome='canal')
    # primeiro neurônio: do córtex motor à medula do outro lado
    v = [(-40.6, 1606.5), (-35.0, 1600), (-29.5, 1590), (-24.8, 1576), (-22.2, 1562), (-18.0, 1549), (-13.6, 1537), (-9.6, 1522), (-6.6, 1508), (-4.0, 1494), (-2.2, 1484), (2.4, 1474), (5.8, 1464), (6.6, 1450), (7.4, 1425), (8.2, zc + 2.6)]; rr = [1.25, 1.35, 1.5, 1.6, 1.7, 1.7, 1.75, 1.8, 1.8, 1.8, 1.75, 1.7, 1.6, 1.5, 1.45, 1.3]
    s.peca('via_t', T(v, rr), 12., 1.7, 1.5, linha=1., nome='via1')
    s.peca('via_t', T([(8.2, zc + 2.6), (7.2, zc + .2), (5.4, zc - 1.9)], [1.2, .8, .5]), 12.4, 1., .8, linha=.8, nome='via1b'); neuronio(s, (-41.6, 1607.4), 'via_t', 2.3, 128., 5.4, 13., 2)
    # segundo neurônio: da medula ao músculo do braço
    neuronio(s, (4.6, zc - 3.1), 'via_y', 1.55, 60., 3.0, 13., 5, corpo='estrela'); n = [(5.2, zc - 4.0), (9.2, zc - 9.5), (18, zc - 14), (32, zc - 13), (46, zc - 5), (56.5, zc + 5)]; s.peca('via_y', T(n, [.75, 1.0, 1.35, 1.4, 1.35, 1.2]), 12.6, 1.4, 1.2, linha=1., nome='via2')
    # músculo do braço, com tendões
    e = lambda t, q: (74 + 17 * (t - .5) * -.55 + q * 1.0, zc + 8 + (t - .5) * -86 + q * .10); q0 = [(0., -3.0), (.10, -3.6), (.20, -6.6), (.35, -11.6), (.52, -13.4), (.68, -11.4), (.82, -6.4), (.92, -3.0), (1., -2.4)]
    s.peca('tend_v', s.poli([e(t, a) for t, a in q0] + [e(t, -a * .96) for t, a in q0[::-1]]), 5., 6., 8, linha=1.2, rel=.3 * s.fibras(np.full_like(X, .11), np.ones_like(X) * 1., 9, 4, .5), nome='tendao'); vent = s.poli([e(t, a) for t, a in q0[2:7]] + [e(t, -a * .96) for t, a in q0[2:7][::-1]]); dd, tt, dx, dy = s.guia([e(t, 0) for t in np.linspace(0, 1, 9)]); bico = tt + .035 * s.ruido(2.2, 2, 8) * 2 - .0008 * np.abs(dd) * 10
    s.peca('musc_v', s.poli([e(t, a) for t, a in q0] + [e(t, -a * .96) for t, a in q0[::-1]]) & (bico > .155) & (bico < .86), 5.4, 6., 8, linha=.7, rel=.8 * s.fibras(dx + dd * .012 * np.sign(tt - .5), dy, 12, 9, .5), tex=False, nome='musculo')
    ram = [(56.5, zc + 5), (62, zc + 9), (66, zc + 12)]; s.peca('via_y', T(ram, [1.15, .8, .45]) | T([(58, zc + 6.2), (64, zc + 4.4), (69, zc + 3)], [.8, .6, .35]) | T([(60, zc + 7.6), (65, zc + 17), (68, zc + 22)], [.75, .55, .3]) | s.elip((66.4, zc + 12.2), 1.1) | s.elip((69.4, zc + 2.9), 1.1) | s.elip((68.3, zc + 22.5), 1.1), 15., 1.1, .8, linha=.8, nome='placas')
    s.pinta(hachura=.20, lapis=.12); s.risco([(0, 1500), (.1, 1487)], 1.1, forca=.7); s.risco([(.0, 1466), (.0, zc + 9.6)], 1.2, forca=.6)
    s.salva('i191', cortex=(-41.6, 1607.4), capsula=(-21.4, 1566), pedunculo=(-15.4, 1543), ponte=(-9.6, 1522), cruza=(0, 1479), via1=(7.6, 1440), sinapse=(5.4, zc - 2.4), via2=(32, zc - 13), musculo=(75, zc + 12), medula=(-11.4, 1436), frente=(0, zc - 7.6), seccao=(-9, zc + 2), talamo=(-12.6, 1557), tronco=(16, 1520))


def olho_corte(s, c, lado, R=14.):
    """globo ocular visto de cima, em corte: esclera, retina em duas metades (vermelha = metade da esquerda da imagem; azul = da direita), cristalino, íris e córnea"""
    x, y = c; X, Y = s.X - x, s.Y - y; r = np.hypot(X, Y); s.peca('crist', s.elip((x, y + R * .80), 6.6, 5.6), 5., 1.6, 2., linha=1., nome='cornea%d' % lado); g = r <= R; s.peca('esc_v', g, 6., 2.4, 5., linha=1.2, nome='esclera%d' % lado); fundo = (r < R - 1.3) & (Y < 6.6)
    s.peca('via_t', fundo & (X < 0), 6.6, .4, .8, linha=.5, nome='retE%d' % lado); s.peca('via_a', fundo & (X >= 0), 6.6, .4, .8, linha=.5, nome='retD%d' % lado); s.peca('crist', (r < R - 4.4) & (Y < 7.0) | (r < R - 1.3) & (Y >= 6.6), 6.2, -.6, 2., linha=.7, nome='vitreo%d' % lado); s.peca('iris_v', s.poli([(x - 9.6, y + 6.6), (x - 3., y + 7.6), (x - 3., y + 8.8), (x - 8.6, y + 8.4)], False) | s.poli([(x + 9.6, y + 6.6), (x + 3., y + 7.6), (x + 3., y + 8.8), (x + 8.6, y + 8.4)], False), 7.4, .4, .6, linha=.7, nome='iris%d' % lado); s.peca('crist', s.elip((x, y + 5.0), 5.4, 2.5), 8., 1.8, 1.8, linha=.9, tom=.1, nome='lente%d' % lado)


def s177a():
    """via da visão, vista de cima: esquerda da imagem = esquerda do paciente"""
    W, H = 760, 1130; s = Fatia(W, H, 158, (0, 96), 6); X, Y = s.X, s.Y; T = s.tubo; lv = lambda q: np.stack([-q[:, 0], -q[:, 1]], 1)
    cerebro(s, 2, 1550., lv, sem=('FJ1773', 'FJ1820', 'FJ1771', 'FJ1818', 'FJ1772', 'FJ1819', 'FJ1313', 'FJ1364', 'FJ1843', 'FJ1767', 'FJ1814', 'FJ1741')); s.pinta(hachura=.14, lapis=.10); fr = .40 + .22 * P.sobe(-Y, -150, -40); C = P.hexa('#FFFBF4'); s.F.img = (s.F.img * fr[..., None] + C * (1 - fr[..., None])).astype(np.float32); s.limpa()
    ox, oy = 31., 178.
    for q in (-1, 1): olho_corte(s, (q * ox, oy), q)
    a = 1.75  # raio de cada feixe
    # cada nervo: feixe de fora e feixe de dentro; o de dentro cruza no quiasma
    for q, fora, dentro in ((-1, 'via_t', 'via_a'), (1, 'via_a', 'via_t')):
        f = [(q * (ox + .6), oy - 13.0), (q * (ox - .6), oy - 18), (q * (ox - 6.4), oy - 34), (q * (ox - 14.8), oy - 52), (q * 9.6, oy - 65), (q * 6.6, 104.5), (q * 8.8, 97), (q * 14.6, 87), (q * 20.4, 77.5), (q * 23.4, 71)]; s.peca(fora, T(f, a), 9., 1.6, 1.5, linha=1., nome='fora%d' % q)
        d = [(q * (ox - 2.9), oy - 13.0), (q * (ox - 4.2), oy - 18), (q * (ox - 9.8), oy - 33), (q * (ox - 17.8), oy - 50.4), (q * 6.0, oy - 64), (q * 2.6, 107.6), (0, 103.6), (-q * 4.2, 99), (-q * 6.0, 94.4), (-q * 11.6, 84.6), (-q * 17.6, 75), (-q * 20.6, 69)]; s.peca(dentro, T(d, a), 9.4 if q < 0 else 9.8, 1.6, 1.5, linha=1., nome='dentro%d' % q)
    for q, m in ((-1, 'via_t'), (1, 'via_a')):
        L = [(q * 23.2, 68.5)]; g = np.random.default_rng(5); ram = None
        for k, (x1, x2, y2, xf, yf) in enumerate(((30, 33, 44, 17, 1), (34, 38, 42, 21, -3), (38, 43, 40, 25, -4), (42, 48, 39, 28, -1), (45, 52.5, 40, 31, 3))):
            c = [L[0], (q * x1, 65 - k * .6), (q * x2, y2), (q * (x2 * .90), 20 - k), (q * (xf + 6), 7 + k), (q * xf, yf)]; r = T(c, [1.0, .95, .95, .95, .9, .75]); ram = r if ram is None else ram | r; s.peca(m, r, 9. + .3 * k, .9, .9, linha=.7, nome=f'rad{q}{k}')
        s.peca(m, s.elip((q * 22.6, 68.6), 4.5, 3.2, q * -34), 11., 2.0, 2., linha=1.1, nome='genic%d' % q)
        s.peca(m, s.poli([(q * 2.6, 16), (q * 4.6, 24), (q * 8.0, 23), (q * 9.0, 14), (q * 14, 6.5), (q * 22, 1.5), (q * 33, 2.0), (q * 36, -2.6), (q * 28, -7.6), (q * 16, -9.8), (q * 6, -8.8), (q * 2.6, -3)]), 10., 1.6, 2.2, linha=1.1, rel=.35 * s.ruido(1.6, 2, 8), nome='cortex%d' % q)
    s.pinta(hachura=.22, lapis=.12); s.salva('i177a', olho=(-ox, oy), nervo=(-16.6, oy - 48), quiasma=(0, 103.4), trato=(-14.6, 85), genic=(-23, 68.6), radiacao=(-46, 40), cortex=(-20, -4), retf=(-ox - 9.6, oy - 6), retd=(-ox + 9.6, oy - 6), nervod=(16.6, oy - 48), corted=(20, -4))


def s177b():
    """base do crânio em corte sagital: quiasma e, logo abaixo, a hipófise na sela"""
    W, H = 900, 860; s = Fatia(W, H, 76, (-101, 1532), 6); X, Y = s.X, s.Y; T = s.tubo
    cerebro(s, 0, -3., sem=('FJ1843', 'FJ1820', 'FJ1818', 'FJ1819', 'FJ1796', 'FJ1821', 'FJ1364'), mat={}); s.pinta(hachura=.16, lapis=.10); C = P.hexa('#FFFBF4'); s.F.img = (s.F.img * .62 + C * .38).astype(np.float32); s.limpa()
    s.peca('crist', s.poli([(-150, 1539), (-122, 1542), (-108, 1544.4), (-101, 1541.6), (-96, 1539.6), (-92.6, 1535.6), (-91.8, 1525), (-90, 1512), (-84, 1490), (-79, 1478), (-100, 1486), (-150, 1500)]), 1., .4, 3., linha=0, nome='liquor')
    # osso da base: teto da órbita, sela túrcica, clivo; seio esfenoidal por dentro
    osso = s.poli([(-160, 1533.5), (-140, 1534.6), (-124, 1534.0), (-117.6, 1532.6), (-115.2, 1529), (-113.6, 1524), (-109.4, 1519.6), (-104.4, 1518.6), (-99.6, 1520.4), (-97.0, 1525), (-96.4, 1530.4), (-95.0, 1532.6), (-93.0, 1531.0), (-92.4, 1524), (-90.0, 1514), (-86.4, 1502), (-82.4, 1490), (-79, 1478), (-90, 1476), (-100, 1486), (-112, 1488), (-130, 1487), (-160, 1488)]); s.peca('osso_n', osso, 4., 2.6, 4., linha=1.3, rel=.55 * s.ruido(1.1, 2, 3), nome='osso')
    s.peca('seio_n', s.poli([(-138, 1529.6), (-126, 1529.6), (-119.6, 1527), (-116.8, 1521), (-111.6, 1515.2), (-104, 1513.6), (-98.6, 1514.4), (-97, 1508), (-101, 1499), (-112, 1494), (-126, 1493.6), (-138, 1498), (-142, 1512)]), 2.4, -2.6, 4., linha=1.1, nome='seio')
    # assoalho do hipotálamo, haste e hipófise
    s.peca('nucl', T([(-98.6, 1545.4), (-100.6, 1541), (-102.8, 1536.4), (-104.4, 1532.6), (-105.0, 1529)], [3.4, 2.3, 1.4, 1.15, 1.3]), 5.2, 1.2, 1.2, linha=1., nome='haste')
    hp = s.poli([(-112.4, 1529.4), (-108, 1531.2), (-103.6, 1530.6), (-99.6, 1530.4), (-97.8, 1526.8), (-99.6, 1522.4), (-104.6, 1520.2), (-109.4, 1521.2), (-112.6, 1525)]); s.peca('hipo', hp, 6., 3.4, 3.4, linha=1.3, rel=.3 * s.ruido(1.2, 2, 6), nome='hipofise'); s.peca('nucl', hp & (X > -101.9 + .15 * (Y - 1526)), 6.4, 2.6, 2.4, linha=.8, nome='neuro')
    # nervo óptico chegando da frente e quiasma em corte
    s.peca('via_y', T([(-150, 1530.6 + 8.6), (-134, 1537.8), (-120, 1539.2), (-111, 1541.4)], [2.3, 2.3, 2.2, 1.9]), 6., 1.6, 1.6, linha=1., nome='nervo'); s.peca('via_y', s.elip((-106.4, 1541.6), 6.2, 2.7, 9), 7.4, 2.2, 2., linha=1.3, rel=.2 * s.ruido(.7, 2, 6), nome='quiasma')
    vin = (P.sobe(X, -138, -131) * P.sobe(Y, 1496.6, 1502)).astype(np.float32); s.pinta(hachura=.22, lapis=.12, some=vin); s.salva('i177b', quiasma=(-106.4, 1541.8), hipofise=(-106.5, 1525.4), sela=(-107.4, 1518.6), haste=(-103.4, 1535.6), nervo=(-128, 1538.4), seio=(-118, 1507), ponte=(-80, 1516), clivo=(-90.4, 1505), dorso=(-94.8, 1531))


def s193(cores=True, nome='i193'):
    """medula em corte, parte de trás para cima, com as três estradas"""
    W, H = 1080, 760; s = Fatia(W, H, 27., (0, .1), 6); X, Y = s.X, s.Y; T = s.tubo
    # gânglios e raízes, atrás da medula
    for q in (-1, 1):
        rp = T([(q * 5.3, 4.72), (q * 6.4, 4.95), (q * 7.8, 4.6), (q * 9.6, 3.0), (q * 11.2, 1.4), (q * 14.5, -.6)], [.26, .38, .46, .48, .52, .56]); ra = T([(q * 5.4, -4.08), (q * 6.6, -4.05), (q * 8.2, -3.3), (q * 10.2, -1.2), (q * 11.6, .4)], [.26, .38, .46, .48, .46])
        for k in range(5): rp |= T([(q * (2.7 + .30 * k), 4.55 - .40 * k), (q * 4.3, 4.72 - .24 * k), (q * 5.6, 4.86 - .09 * k), (q * 6.5, 4.92)], [.10, .12, .15, .2]); ra |= T([(q * (2.5 + .40 * k), -4.55 + .34 * k), (q * 4.4, -4.36 + .15 * k), (q * 5.7, -4.18 + .06 * k), (q * 6.7, -4.0)], [.10, .12, .15, .2])
        s.peca('via_y', ra, .1, .5, .5, linha=1.0, rel=.05 * s.ruido(.2, 2, 4), nome='rant%d' % q); s.peca('via_y', rp, .2, .5, .5, linha=1.0, rel=.05 * s.ruido(.2, 2, 3), nome='rpost%d' % q); s.peca('via_y', s.elip((q * 9.0, 3.55), 1.40, .98, -q * 40), .5, .7, .7, linha=1.2, rel=.10 * s.ruido(.25, 2, 5), nome='ganglio%d' % q)
    ro = np.sqrt((X / 7.0) ** 2 + (Y / 5.35) ** 2); th = np.arctan2(Y, X); med = (ro < 1 + .015 * np.cos(4 * th)) & ~s.poli([(-.16, 5.6), (0, 4.75), (.16, 5.6)], False) & ~s.poli([(-.42, -5.7), (-.16, -4.2), (0, -3.2), (.16, -4.2), (.42, -5.7)], False); s.peca('tend_v', s.engorda(med, .13), .8, .3, .3, linha=1.3, nome='pia'); s.peca('bran', med, 1., 1.1, 2.4, linha=.9, rel=.10 * s.ruido(.16, 2, 4) + .10 * s.ruido(.5, 2, 9), nome='branca')
    g = lambda q: [(0, .42), (q * .9, .55), (q * 1.55, 1.2), (q * 1.9, 2.4), (q * 2.35, 3.6), (q * 2.9, 4.42), (q * 3.42, 4.28), (q * 3.25, 3.3), (q * 2.75, 2.1), (q * 2.62, 1.1), (q * 3.15, .35), (q * 3.1, -.35), (q * 2.75, -.8), (q * 3.1, -1.5), (q * 3.15, -2.5), (q * 2.6, -3.4), (q * 1.75, -3.45), (q * 1.2, -2.6), (q * 1.1, -1.5), (q * .75, -.7), (0, -.42)]
    cz = s.poli(g(-1)) | s.poli(g(1)) | (s.elip((0, 0), 1.4, .42)); cz &= med
    def area(m, mat, nome):
        if cores: s.peca(mat, m & med & ~s.engorda(cz, .10), 1.6, .5, .5, linha=1.0, rel=.14 * s.ruido(.16, 2, 7) + .08 * s.ruido(.5, 2, 9), nome=nome)
    for q in (-1, 1):
        area(s.poli([(q * .14, 4.55), (q * .14, 1.0), (q * .8, .95), (q * 1.36, 1.5), (q * 1.72, 2.7), (q * 2.2, 3.8), (q * 2.62, 4.52), (q * 1.9, 4.86), (q * .9, 5.02)]) & (X * q > .07), 'via_a', 'post%d' % q)
        area(s.elip((q * 4.45, 1.75), 1.02, 1.32, -q * 24), 'via_t', 'cortico%d' % q); area(s.poli([(q * 4.4, -1.1), (q * 5.7, -.9), (q * 5.95, -1.75), (q * 5.2, -2.85), (q * 4.1, -3.6), (q * 3.72, -2.9), (q * 4.0, -1.9)]), 'via_y', 'espino%d' % q)
    s.peca('cinza_m', cz, 2., .7, .9, linha=1.2, rel=.12 * s.ruido(.22, 2, 6), nome='cinzenta'); s.peca('vent', s.elip((0, 0), .17, .13), 2.6, -.3, .2, linha=.7, nome='canal')
    vin = (P.sobe(-np.abs(X), -13.3, -12.2)).astype(np.float32); s.pinta(hachura=.20, lapis=.12, some=vin); g_ = np.random.default_rng(4)
    for q in (-1, 1):
        for x, y in ((1.75, -1.75), (2.35, -1.55), (2.8, -2.05), (2.05, -2.45), (2.62, -2.75), (1.72, -3.0)): m = P.sobe(1.15 - np.hypot((X - q * x) / .15, (Y - y) / .13), 0, .3) * .62; s.F.img = (s.F.img * (1 - m[..., None]) + P.hexa('#5A342B') * m[..., None]).astype(np.float32)
    s.salva(nome, post=(-.95, 3.2), postd=(.95, 3.2), cortico=(-4.45, 1.75), corticod=(4.45, 1.75), espino=(-4.9, -2.1), espinod=(4.9, -2.1), cinzenta=(-2.2, -2.4), cinzentad=(2.2, -2.4), raizp=(-6.6, 4.8), raiza=(-6.6, -4.0), raizpd=(6.6, 4.8), raizad=(6.6, -4.0), ganglio=(-9.0, 3.55), gangliod=(9.0, 3.55), tras=(0, 5.2), frente=(0, -5.2))


def s187c(): s193(False, 'i187c')


def s211():
    """cordão umbilical em corte: duas artérias e uma veia"""
    P.CORES.update({'gelat': ['#FFFEF8', '#F6F2E6', '#E2DBC9', '#B0A692', '#6D6557'], 'amnio': ['#FBEFDF', '#EBD3BA', '#C9A98C', '#8F7058', '#594333'], 'par_a': ['#F6B7A2', '#DE8570', '#B95A48', '#7D342A', '#4A1B16'], 'par_v': ['#EFC2C6', '#D39499', '#A8656D', '#703C44', '#431F26'], 'lum_a': ['#C2473B', '#A02E26', '#7A1C18', '#4F0F0E', '#2B0606'], 'lum_v': ['#8C2A38', '#6E1C2A', '#4F111D', '#320811', '#1A0308']})
    W, H = 1000, 820; s = Fatia(W, H, 22.6, (0, 0), 6); X, Y = s.X, s.Y; th = np.arctan2(Y, X); ro = np.hypot(X / 9.6, Y / 8.1) * (1 + .018 * np.sin(3 * th + .6) + .010 * np.sin(7 * th)); s.peca('amnio', ro < 1, 1., 1.0, 1.0, linha=1.5, nome='amnio'); s.peca('gelat', ro < .957, 1.3, .8, 2.4, linha=.7, rel=.22 * s.ruido(1.3, 3, 4) + .12 * s.ruido(.35, 2, 6), nome='gelatina')
    r = np.random.default_rng(3)
    def vaso(nome, c, a, b, g, par, lum_, pr, cam, folga, sem):
        x, y = X - c[0], Y - c[1]; t = np.radians(g); u, v = x * np.cos(t) + y * np.sin(t), -x * np.sin(t) + y * np.cos(t); q = np.sqrt((u / a) ** 2 + (v / b) ** 2); an = np.arctan2(v / b, u / a); q = q * (1 + .025 * np.sin(3 * an + sem) + .012 * np.sin(8 * an + sem * 2)); m = q < 1; rr = np.maximum(np.hypot(u / a, v / b), 1e-3); dx = -(v / b) / rr * a; dy = (u / a) / rr * b; n = np.hypot(dx, dy) + 1e-6; dx, dy = dx / n, dy / n; dx, dy = dx * np.cos(t) - dy * np.sin(t), dx * np.sin(t) + dy * np.cos(t)
        s.peca('gelat', q < 1.10, 1.9, .5, .5, linha=.4, nome=nome + 'a'); s.peca(par, m, 2.3, .8, .8, linha=1.2, rel=cam * s.fibras(dx, dy, 2.2, sem + 3, .2), tex=False, nome=nome); s.peca('crist' if False else 'amnio', q < pr * 1.10, 2.9, .2, .2, linha=.6, nome=nome + 'i'); lu = q * (1 + folga * np.sin(5 * an + 1.) + folga * .7 * np.sin(9 * an)) < pr; s.peca(lum_, lu, .8, -1.0, .9, linha=1., nome=nome + 'l'); return lu
    va = vaso('art1', (-4.1, -2.5), 2.05, 1.9, 20, 'par_a', 'lum_a', .27, .30, .16, 1); vb = vaso('art2', (4.0, -2.9), 1.95, 2.1, -15, 'par_a', 'lum_a', .29, .30, .16, 4); vv = vaso('veia', (.2, 2.6), 3.55, 2.75, 6, 'par_v', 'lum_v', .80, .22, .012, 7)
    s.pinta(hachura=.20, lapis=.12); s.hemacias(vv, .46, .20, 6, densidade=.72); s.hemacias(va | vb, .40, .17, 8, densidade=.8)
    for k in range(60):
        a = r.uniform(0, 2 * np.pi); q = r.uniform(.2, .92); x, y = 9.4 * q * np.cos(a), 7.9 * q * np.sin(a)
        if min(np.hypot(x + 4.1, y + 2.5) / 2.3, np.hypot(x - 4.0, y + 2.9) / 2.4, np.hypot((x - .2) / 3.9, (y - 2.6) / 3.1)) < 1.12: continue
        b = r.uniform(0, np.pi); l = r.uniform(.22, .42); s.risco([(x - l * np.cos(b), y - l * np.sin(b)), (x + r.uniform(-.08, .08), y + r.uniform(-.08, .08)), (x + l * np.cos(b), y + l * np.sin(b))], .06, '#A08F7A', .55)
    s.salva('i211', art1=(-4.1, -2.5), art2=(4.0, -2.9), veia=(.2, 2.6), gelatina=(-6.6, 1.6), amnio=(8.6, 3.2), pare_a=(-5.5, -2.6), pare_v=(3.4, 3.2))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
