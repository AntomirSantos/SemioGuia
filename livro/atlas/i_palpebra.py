"""Virar a pálpebra de cima (figura 55): segurar os cílios, apoiar a haste, virar. uso: i_palpebra.py s55a | s55b | s55c"""
from olho import *
from ponta import *
from instrumentos import torno
FI = float(os.environ.get('FINO', 2)) / 2.; XS = CIMA[0]; LARG = 74.; CEN = (34.5, 3.5)
PUXA = (XS, [-2.4, -2.5, -3.0, -4.6, -5.0, -4.0, -2.4, -1.2]); BX = (BAIXO[0], [-2.6, -4.2, -6.4, -8.6, -9.0, -7.9, -5.2, -1.6]); VIRADA = (XS, [-1.4, 3.6, 10.4, 14.8, 15.2, 13.4, 7.2, .4]); GLOBO = (XS, [-2.0, -.6, 1.6, 3.6, 3.8, 2.9, 1.0, -.6])


def luvas(o, W, H, dedos, pecas=()):
    """dedos com luva e hastes, em 3D, colados sobre o olho pintado (x para a direita, y para cima, z para o leitor)"""
    Q = Palco(W, H, G([CEN[0], CEN[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), LARG)
    for i, (mat, m) in enumerate(pecas): Q.objeto(f'p{i}', [(f'p{i}', *m)], None, mat)
    def dobras(c, T, *a): n = P.ruido(*T.shape, 7 * Q.e, 3, 5) - .5; return c * (1 + .10 * n[..., None])
    for i, k in enumerate(dedos): d, u = poe_dedo(**k); Q.objeto(f'd{i}', [(f'd{i}', d[0], d[1])], None, 'luva_az', corfun=dobras)
    Q.pinta(luz=LZ_); qi = np.clip(Q.F.img, 0, 1).astype(np.float32); a = P.borra(np.isfinite(Q.Z).astype(np.float32), .6)
    if a.shape != (H, W): qi, a = [cv2.resize(z_, (W, H), interpolation=cv2.INTER_AREA) for z_ in (qi, a)]
    mm = LARG / W; so = P.borra(cv2.warpAffine(a, np.float32([[1, 0, 1.3 / mm], [0, 1, 1.9 / mm]]), (W, H)), 1.5 / mm) * (1 - a); o.F.img = o.F.img * (1 - (.40 * so)[..., None] * (1 - P.hexa('#8A5038'))); o.F.img = o.F.img * (1 - a[..., None]) + qi * a[..., None]


def haste(p, d, comp=95.):
    """cotonete: haste fina e ponta de algodão; p é a ponta, d aponta da haste para a ponta"""
    p, d = G(p, float), un(d); t = np.linspace(0, 1, 26); return [('madeira', torno([(1.15, -9.), (1.15, -comp)], p, d)), ('pano_br', torno([(max(.05, 2.7 * np.sin(np.pi * np.clip(x, 0, 1)) ** .55), -13.5 * x) for x in t], p, d))]


P.CORES.setdefault('pano_br', ['#FFFFFF', '#F6F5F1', '#E2E0DA', '#BDB9B2', '#8D8983'])
if __name__ == '__main__':
    from objetos import P as _p
    q = sys.argv[1]; W, H = int(840 * FI), int(760 * FI); mm = LARG / W; o = Olhos(W, H, mm, CEN, 7); o.rosto()
    if q in ('s55a', 's55b'):
        o.olho(32.5, 1, rp=2.3, cima=PUXA, baixo=BX, olha=(-.2, -6.6), cil=-1); o.bocas[-1]['junta'] = (7.6, -11.2); o.tudo()
        ded = [dict(ponta=(41.6, -9.7, 7.), eixo=(-.93, -.22, -.20), dorso=(-.04, .86, .50), esc=.80, atras=90., curva_=8.), dict(ponta=(41.8, -12.3, 6.), eixo=(-.74, .60, -.24), dorso=(.16, -.70, .70), esc=.88, atras=90., curva_=8.)]
        luvas(o, W, H, ded, haste((38., 5.4, 3.6), (.95, -.28, -.10)) if q == 's55b' else ())
    else:
        o.olho(32.5, 1, rp=2.3, cima=VIRADA, gcima=GLOBO, baixo=BX, olha=(-.2, -5.4), sob=True); o.bocas[-1]['grao'] = (-1.8, 9.2, .95); o.tudo()
        luvas(o, W, H, [dict(ponta=(43.4, 19.0, 4.), eixo=(-.62, -.72, -.30), dorso=(.2, .25, .95), esc=.86, atras=80., curva_=6.)])
    cena.moldura(o.F, lados='cbed', amp=.03); o.salva(q.replace('s', 'i'), 840)
