"""Encéfalo inteiro de lado (173). uso: i_enc.py s173 [AZ EL]"""
import sys, os, json
from elenco import *
import cena
from cena import tubo
from poses import anota, tubo_var
from palco import Palco
P.CORES.update({'giro': ['#FBE6DB', '#EFC9B8', '#D49F8B', '#965F4D', '#5B362B'], 'giro_m': ['#FBD9C6', '#F0B49A', '#D08468', '#8E4A36', '#552A1F'], 'giro_s': ['#F6E3D2', '#E6C5A9', '#C89A79', '#8A6045', '#543828'], 'cereb3': ['#F6D3C2', '#E3AC95', '#BF7F68', '#824F3E', '#4C2D23'], 'tronco3': ['#FFF6E2', '#F2E3C6', '#DCC5A0', '#A78E69', '#66553D'], 'raiz3': ['#FFF3C6', '#F6DE92', '#DDBE60', '#A78A3A', '#665322']})
IDX = json.load(open('indice.json')); LZ = locals().get('LZ_')


def achar(*w, no=()): return [k for k, v in IDX.items() if all(a in v['n'].lower() for a in w) and not any(a in v['n'].lower() for a in no)]


def junta_malha(ids):
    V, F, n = [], [], 0
    for k in ids: v, f = cena.malha(k); V.append(np.asarray(v, float)); F.append(np.asarray(f) + n); n += len(v)
    return np.concatenate(V), np.concatenate(F)


GIROS_E = ['FJ1833', 'FJ1787', 'FJ1744', 'FJ1793', 'FJ1800', 'FJ1797', 'FJ1835', 'FJ1841', 'FJ1732', 'FJ1791', 'FJ1839', 'FJ1837', 'FJ1789', 'FJ1746', 'FJ1783', 'FJ1739']


def s173():
    W, H = 900, 900; az, el = float(os.environ.get('AZ', 84)), float(os.environ.get('EL', 6)); r, u = olha(az, el); S = Palco(int(W * ESC), int(H * ESC), (30., -76., 1529.), r, u, 214, 5)
    for k in GIROS_E:
        v, f = cena.malha(k); S.objeto('g' + k, v, f, 'giro' if k not in () else 'giro_m', hachura=.13, quina=2.)
    v, f = cena.malha('FJ1758'); S.objeto('branca', v, f, 'giro_s', hachura=.12, quina=2.)
    v, f = cena.malha('FJ1748'); S.objeto('insula', v, f, 'giro_s', hachura=.12, quina=2.)
    # cerebelo com folhas finas
    v, f = junta_malha(['FJ1781', 'FJ1830']); cz = G([0., -40., 1514.])
    def folhas(c, T, A): y, z = A[..., 1], A[..., 2]; an = np.arctan2(z - 1512., y + 104.); k = np.sin(an * 215. + 1.1 * np.sin(an * 13.) + .5 * np.sin(y * .22)); return (c * (1 - (.30 * np.nan_to_num(P.sobe(-k, .30, .95)))[..., None] * G([.6, .95, 1.05], np.float32))).astype(np.float32)
    S.objeto('cerebelo', [('cerebelo', v, f, v.astype(np.float32))], None, 'cereb3', corfun=folhas, hachura=.10, quina=2.)
    for n, ids in (('mes', ['FJ1770', 'FJ1817', 'FJ1774', 'FJ1821']), ('ponte', ['FJ1775', 'FJ1822']), ('bulbo', ['FJ1769', 'FJ1831'])): v, f = junta_malha(ids); S.objeto(n, v, f, 'tronco3', hachura=.18)
    # medula e raízes
    md = [(-.8, -64.6, 1486.), (-.8, -61.0, 1476.), (-.8, -58.4, 1466.), (-.9, -55.6, 1454.), (-.9, -55.4, 1440.), (-.9, -57.4, 1420.), (-.9, -61.0, 1398.)]; S.objeto('medula', *tubo_var([G(p) for p in md], [7.2, 7.7, 7.75, 7.3, 6.9, 6.8, 6.8], 110, 40), 'tronco3', hachura=.2); rz = []
    for k in range(5):
        z0 = 1462. - 13.5 * k; yc = np.interp(z0, [1398, 1420, 1440, 1454, 1466], [-61, -57.4, -55.4, -55.6, -57.4]); g = G([12.5, yc - 7., z0 - 15.])
        for frente in (1, 0):
            for j in range(5): zz = z0 + 5.6 - 2.7 * j; a = G([4.6, yc - 4.8, zz]) if frente else G([5.0, yc + 3.6, zz]); m_ = (a + g) / 2 + G([2.2, .5, 1.6]); rz.append(('r%d%d%d' % (k, frente, j), *tubo_var([a, m_, g], [.42, .5, .8], 24, 10)))
        rz.append(('n%d' % k, *tubo_var([g + G([-.6, .8, 1.8]), g + G([2.4, -3.6, -4.]), g + G([5.6, -9.5, -9.5]), g + G([8., -17., -15.5])], [1.5, 2.5, 1.9, 1.7], 34, 16)))
    S.objeto('raizes', rz, None, 'raiz3', hachura=.2)
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('i173', reduz=int(W * ESC))
    anota('i173', central=G([54., -66., 1604.]), lateral=G([68., -84., 1562.]), frontal=G([44., -130., 1590.]), parietal=G([50., -30., 1602.]), temporal=G([66., -80., 1540.]), occipital=G([36., -4., 1548.]), cerebelo=G([46., -36., 1510.]), ponte=G([14., -92., 1516.]), bulbo=G([12., -74., 1490.]), medula=G([5., -56., 1431.]), raiz=G([18., -76., 1438.]), pre=G([56., -80., 1594.]), pos=G([60., -58., 1590.]))


def s200():
    """perfil sereno com o encéfalo em corte sagital, na mesma escala da cabeça"""
    from fatia import Fatia
    import i_nervo as IN, corte_at as CA
    W, H = 900, 900; larg = 330.; p = mulher(2); de_pe(p, .14); solto(p, 'L'); solto(p, 'R'); c = (0, -6., 1514.); S = cena_(W, H, c, 90, 0, larg); ela(S, p, ('regata', 'legging'), cabelo='preso'); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05)
    s = Fatia(W, H, larg, (c[1], c[2]), 6); lv = lambda q: np.stack([q[:, 0] * .922 + 32.2, q[:, 1] * .983 + 25.6], 1); X, Y = s.X, s.Y; T = s.tubo; le = lambda pts: [tuple(v) for v in lv(np.array(pts, float))]
    M = IN.cerebro(s, 0, -4., lv, sem=('FJ1843', 'FJ1820', 'FJ1818', 'FJ1819', 'FJ1821', 'FJ1364', 'FJ1824'), base=2.)
    # árvore da vida do cerebelo
    cb = M['FJ1830']; tr = T(le([(-61, 1514), (-52, 1515), (-43, 1513)]), [2.2, 2.4, 1.8]); g = np.random.default_rng(4)
    for a, l in ((78, 17), (52, 20), (26, 22), (2, 23), (-24, 22), (-50, 20), (-78, 16), (-112, 13), (112, 13)):
        b = np.radians(a); o = G([-48., 1513.6]); e = o + G([np.cos(b), np.sin(b)]) * l; m_ = (o + e) / 2 + G([-np.sin(b), np.cos(b)]) * g.uniform(-1.4, 1.4); tr |= T(le([tuple(o), tuple(m_), tuple(e)]), [1.3, .8, .35])
        for u, sg in ((.45, 1), (.62, -1), (.80, 1)): q = o + (e - o) * u; b2 = b + sg * .75; tr |= T(le([tuple(q), tuple(q + G([np.cos(b2), np.sin(b2)]) * l * .26)]), [.55, .25])
    s.peca('calo', tr & s.encolhe(cb, .8), 6., .6, .8, linha=.55, nome='arvore')
    # medula descendo pelo pescoço
    s.peca('tron', T(le([(-61.5, 1478), (-58.0, 1466), (-55.4, 1452), (-54.0, 1436), (-54.5, 1418), (-57, 1396)]), [7.0, 6.8, 6.2, 5.9, 5.8, 5.8]), 3., 2.2, 4., linha=.95, nome='medula'); s.peca('tron', s.engorda(M['FJ1831'], .2) & ~T(le([(-55.4, 1452), (-54, 1436)]), 6), 3.1, 2.4, 5., linha=0, nome='bulbo2')
    vin = P.sobe(Y, 1428, 1446).astype(np.float32); s.pinta(hachura=.20, lapis=.12, some=vin); A = P.borra((s.I >= 0).astype(np.float32), .35 / s.mm) * vin; h = np.clip(P.borra(s.engorda(s.I >= 0, 3.2).astype(np.float32), 2.6 / s.mm), 0, 1) * vin * .74; S.F.img = (S.F.img * (1 - h[..., None]) + P.hexa('#FFF7EC') * h[..., None]).astype(np.float32); S.F.img = (S.F.img * (1 - .94 * A[..., None]) + s.F.img * .94 * A[..., None]).astype(np.float32); S.salva('i200', reduz=int(W * ESC))
    q = lambda y, z: G([0., y * .922 + 32.2, z * .983 + 25.6]); anota('i200', caloso=q(-82, 1580.), lobo=q(-130, 1590.), cerebelo=q(-36, 1512.), ponte=q(-84, 1516.), bulbo=q(-68, 1488.), talamo=q(-84, 1553.), medula=q(-54.4, 1440.), mesen=q(-76, 1538.), hipofise=q(-107, 1529.))


def s180(q):
    """músculos que movem o olho direito: a de lado (de fora), b de cima"""
    MU = dict(rl='FJ1355', rm='FJ1359', rs='FJ1374', ri='FJ1346', oi='FJ1345', os='FJ1373', tr='FJ1380', lev='FJ1357'); C = {k: cena.malha(v)[0].astype(float).mean(0) for k, v in MU.items()}
    W, H = 900, 760 if q == 'a' else 900
    if q == 'a': S = Palco(int(W * ESC), int(H * ESC), (-34., -138., 1520.), *olha(-90, 0), 67, 5)
    else: S = Palco(int(W * ESC), int(H * ESC), (-25., -140., 1521.), G([-1., 0, 0]), G([0, -1., 0]), 62, 5)
    def fib(k):
        """fibras ao longo do músculo e tendão claro na ponta que prende no olho"""
        v = cena.malha(MU[k])[0].astype(float); c0 = v.mean(0); d = np.linalg.svd(v[::3] - c0, full_matrices=False)[2]; ax, tr = d[0], d[1]; ax = ax * np.sign(-ax[1]); t_ = (v - c0) @ ax; a, b = np.percentile(t_, [1, 99]); ten = {'rl': .74, 'rm': .76, 'rs': .77, 'ri': .77, 'os': .60, 'lev': .80, 'oi': 2.}[k]
        def cor(c, T, A):
            D = A - c0; u = np.nan_to_num((D @ ax - a) / (b - a)); w = np.nan_to_num(D @ tr); x = np.nan_to_num(D @ d[2]); q = sum(np.sin(w * f + x * f * .6 + 1.7 * np.sin(u * 5 + f) + 3 * f) for f in (3.1, 5.3, 8.9, 13.7)) / 4; c = c * (1 + (.17 * q)[..., None] * G([.6, 1., 1.05], np.float32)); k_ = (P.sobe(u + .035 * q, ten - .05, ten + .06) * .94)[..., None]; k2 = (P.sobe(-u, -.10, -.02) * .8)[..., None] if k not in ('oi',) else 0; k_ = np.maximum(k_, k2); return (c * (1 - k_) + P.paleta(np.clip(T * 1.03 + .05 * q, 0, 1), 'tend3') * k_).astype(np.float32)
        return cor
    P.CORES.update({'tend3': ['#FFFCF0', '#F3EAD3', '#D9CBAC', '#A49577', '#63573F'], 'musc3': ['#F4A694', '#DB7462', '#B64E40', '#7E2D24', '#4A1812'], 'escl3': ['#FFFFFF', '#F7F3EC', '#E0DACE', '#ABA396', '#69635A'], 'nerv3': ['#FFF3C6', '#F6DE92', '#DDBE60', '#A78A3A', '#665322'], 'iri3': ['#D9B48C', '#B4834F', '#87592D', '#573617', '#321E0C'], 'corn3': ['#F2F8FB', '#D3E2EA', '#A9BFCC', '#73899A', '#43535F'], 'polia3': ['#F3F6EC', '#D6DEC9', '#ACB79B', '#76815F', '#454D36']})
    v, f = direito('FJ1368'); S.objeto('esclera', v, f, 'escl3', hachura=.10); v, f = direito('FJ1340'); S.objeto('cornea', v, f, 'corn3', hachura=.05); v, f = cena.malha('FJ1348'); v = (v - v.mean(0)) * [1.02, 1., 1.02] + v.mean(0); S.objeto('iris', v, f, 'iri3', hachura=.1); v, f = cena.malha('FJ1364'); S.objeto('nervo', v, f, 'nerv3', hachura=.2)
    for k, n in MU.items():
        if k == 'lev' and q == 'b': continue
        v, f = cena.malha(n); S.objeto(k, v, f, 'polia3', hachura=.2) if k == 'tr' else S.objeto(k, [(k, v, f, v.astype(np.float32))], None, 'musc3', corfun=fib(k), hachura=.0, quina=2.)
    S.pinta(luz=LZ_, amostras=16); S.salva('i180' + q, reduz=int(W * ESC)); anota('i180' + q, **{k: v for k, v in C.items()})


def direito(k):
    """malha de uma peça do lado direito, sem os pontos soltos do outro lado"""
    v, f = cena.malha(k); v, f = np.asarray(v, float), np.asarray(f); return v, f[(v[f][..., 0] < -1.).all(1)]


def s180a(): s180('a')
def s180b(): s180('b')


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
