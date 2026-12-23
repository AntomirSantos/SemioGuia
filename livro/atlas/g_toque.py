"""Toque retal: corte da pelve com o dedo na próstata, e as duas posições de exame."""
from elenco import *
import cena, cv2
from corte import Plano
from scipy.interpolate import CubicSpline
P.CORES.update({'mucosa': ['#FBD9D0', '#F0AEA2', '#DB8076', '#AC534C', '#702E2A'], 'lumen': ['#E3A79C', '#C47F75', '#96524B', '#65302C', '#3E1A18'], 'prostata': ['#FCE8BE', '#F2C878', '#DDA045', '#AB7222', '#6E4611'], 'urina': ['#FEF8DE', '#F8EAB0', '#E6D07C', '#BC9F49', '#826A26'], 'esfinc': ['#EFA99D', '#D66F62', '#B0443B', '#7F2D27', '#4D1916'], 'luva': ['#EFF5FA', '#CFDFEC', '#9EBBD2', '#688CA9', '#3A5A75'], 'vesicula': ['#FBE9D2', '#F0CFA5', '#D9AB76', '#A97C4B', '#6E4D2B']})
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3))


class Mm:
    def __init__(s, mm): s.mm = mm


def corte():
    W, H = 720, 900; larg = 172.; S = Palco(W, H, (0, -44, 780), (0, 1, 0), (0, 0, 1), larg, 5); W0 = W; W, H = S.W, S.H; mm = larg / W; Yy = -44 + (np.arange(W) + .5 - W / 2)[None] * mm * np.ones((H, 1)); Zz = 780 - (np.arange(H) + .5 - H / 2)[:, None] * mm * np.ones((1, W))
    px = lambda q: np.stack([(G(q, float)[:, 0] + 44) / mm + W / 2 - .5, -(G(q, float)[:, 1] - 780) / mm + H / 2 - .5], 1)
    def poli(pts, n=240):
        q = G(list(pts) + [pts[0]], float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; c = CubicSpline(t, q, bc_type='periodic')(np.linspace(0, t[-1], n)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(px(c) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m > 127
    def tubo2(pts, r, n=160):
        q = G(pts, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; u = np.linspace(0, t[-1], n); c = CubicSpline(t, q)(u); rr = np.interp(u, t, r); m = np.zeros((H, W), np.uint8)
        for a, b in zip(px(c), rr): cv2.circle(m, tuple(np.round(a * 16).astype(int).tolist()), int(round(b / mm * 16)), 255, -1, cv2.LINE_AA, 4)
        return m > 127
    elip = lambda c, a, b, g: poli([(c[0] + a * np.cos(t) * np.cos(np.radians(g)) - b * np.sin(t) * np.sin(np.radians(g)), c[1] + a * np.cos(t) * np.sin(np.radians(g)) + b * np.sin(t) * np.cos(np.radians(g))) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)])
    dil = lambda m, r: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) * mm < r
    # peças
    A, T_ = G([-36., 747]), G([-56.5, 799]); eixo = (T_ - A) / np.linalg.norm(T_ - A); n_ = G([eixo[1], -eixo[0]]); dedo = tubo2([A - eixo * 60, A, A + eixo * 26, T_ - eixo * 9], [9.2, 9.0, 8.6, 7.6])
    corpo = poli([(-150, 905), (-60, 915), (6, 905), (16, 868), (24, 834), (23, 808), (10, 785), (-9, 766), (-24, 752), (-35, 746.5), (-46, 742), (-62, 735), (-90, 731), (-125, 730), (-165, 732), (-172, 820)])
    sac = cena.malha('FJ3393'); pl = Plano(-44 - larg / 2, -44 + larg / 2, 780 - larg * H / W / 2, 780 + larg * H / W / 2, 1 / mm); osso = pl.dentro(*sac); osso = cv2.resize(osso.astype(np.uint8), (W, H)) > 0; osso = P.borra(osso.astype(np.float32), 1.6 / mm) > .5
    pubis = elip((-121, 795), 19, 9, -54); bex = poli([(-101, 803), (-83, 797.5), (-68, 803), (-60, 818), (-66, 833), (-92, 839), (-120, 831), (-127, 817)]); bexl = cv2.distanceTransform(bex.astype(np.uint8), cv2.DIST_L2, 5) * mm > 3.6
    pro = poli([(-96, 794), (-84, 799), (-70, 797), (-64, 785), (-70, 772), (-83, 767), (-94, 773), (-99, 784)]); ves = poli([(-68, 800), (-62, 800), (-57, 809), (-54, 820), (-58, 823), (-63, 814)])
    ure = tubo2([(-84, 800), (-82, 785), (-86, 770), (-94, 763), (-112, 762), (-150, 768)], [1.7, 1.5, 1.4, 1.4, 1.4, 1.4]); bulbo = poli([(-78, 758), (-84, 766), (-100, 769), (-125, 773), (-160, 780), (-165, 768), (-130, 757), (-104, 750), (-86, 750)])
    luz_ = tubo2([(-36, 748), (-45, 770), (-46, 786), (-41, 803), (-34, 824), (-33, 846), (-43, 868), (-56, 886), (-62, 905)], [4, 6, 11, 15.5, 16.5, 15.5, 14, 13.5, 13.5]); luz_ = (luz_ | (dil(dedo, 1.0) & (Zz > 746))) & corpo; luz_ = P.borra(luz_.astype(np.float32), 1.1 / mm) > .5; par = dil(luz_, 4.2) & corpo & (Zz > 749)
    lugar = lambda s_, d_: tuple(A + eixo * s_ + n_ * d_); ang = np.degrees(np.arctan2(eixo[1], eixo[0])); ex1 = elip(lugar(13, -19), 13, 5.2, ang); ex2 = elip(lugar(14, 19), 13, 5.4, ang); pub = elip(lugar(36, 19), 5.5, 4.6, ang)
    sub = corpo & ~(cv2.distanceTransform(corpo.astype(np.uint8), cv2.DIST_L2, 5) * mm > 2.3)
    pecas = [('gordura', corpo, 0, 1.5, 9), ('pele', sub, .6, .8, 1), ('osso', osso, 1., 3.2, 5), ('osso', pubis, 1., 3.4, 5), ('mucosa', bulbo, .6, 2.2, 4), ('musculo', bex, 1., 1.6, 2), ('urina', bexl, .2, -2.6, 7), ('vesicula', ves, 1.6, 2., 3), ('prostata', pro, 1.4, 4., 6), ('lumen', ure, .6, -.8, .8), ('mucosa', par, 2., 1.5, 1.6), ('esfinc', ex1, 2.6, 3., 3), ('esfinc', ex2, 2.6, 3., 3), ('esfinc', pub, 2.6, 2.4, 3), ('lumen', luz_, .2, -4.2, 7)]
    Z = np.full((H, W), np.nan, np.float32); I = np.full((H, W), -1); h = np.zeros((H, W), np.float32)
    for i, (m_, k, b0, amp, raio) in enumerate(pecas): d = cv2.distanceTransform(k.astype(np.uint8), cv2.DIST_L2, 5) * mm; v = b0 + amp * (1 - np.exp(-d / raio)); h[k] = v[k]; I[k] = i
    # relevos: pregas da mucosa, linhas entre as vértebras do sacro, lóbulos da vesícula
    gr = P.ruido(H, W, 2.6 / mm, 3, 9) - .5; h += np.where(I == len(pecas) - 1, 1.1 * np.sin(Zz * .62 + 3.2 * P.ruido(H, W, 22 / mm, 2, 4) + .05 * Yy) * P.sobe(Zz, 778, 792), 0); h += np.where(np.isin(I, [2, 3]), .55 * gr, 0) + np.where(I == 0, .9 * gr + 1.3 * (P.ruido(H, W, 7 / mm, 2, 15) - .5), 0) + np.where(I == 7, .9 * np.sin(Zz * 1.5), 0) + np.where(I == 8, .5 * gr, 0)
    for (a, b) in (((-60, 893), (-22, 905)), ((-40, 869), (-8, 881)), ((-24, 846), (2, 853)), ((-16, 822), (0, 826)), ((-14, 802), (-4, 806))): q = px([a, b]); L = np.zeros((H, W), np.uint8); cv2.line(L, tuple(np.round(q[0]).astype(int).tolist()), tuple(np.round(q[1]).astype(int).tolist()), 255, 1); d = cv2.distanceTransform(255 - L, cv2.DIST_L2, 5) * mm; h -= np.where(I == 2, 1.5 * np.exp(-(d / .8) ** 2), 0)
    h = P.borra(h.astype(np.float32), .30 / mm); gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) / mm; gy = -cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) / mm; N = np.stack([-gx, -gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); Z = np.where(I >= 0, h, np.nan).astype(np.float32); nm = [f'{k}{i}' for i, (k, *_) in enumerate(pecas)]
    cena.pinta(S.F, Mm(mm), Z, N.astype(np.float32), I, nm, lambda n: pecas[int(''.join(c for c in n if c.isdigit()))][0], hachura=.34, lapis=.16, linha=.95, fio=.30, escalas=((1.2, 1.4), (4, 4), (12, 9)), forca_oc=.55, comp=22, suave=8, salto=60.)
    cena.moldura(S.F, lados='ce', amp=.05)
    # mão do médico, de luva
    if '-m' not in sys.argv:
        d = medico(NV); mao(membro(d, 'R', braco=(0, .3, -1), antebraco=(.05, -.30, 1)), 'R', (0, -.10, 1), (0, -1, -.10)); dedos(d, 'R', {'indicador': (0, 3, 3), 'medio': (74, 96, 46), 'anelar': (80, 98, 48), 'minimo': (84, 96, 46)}, (30, 24, 26, 0), abre=0); print(aponta_dedo(d, 'R', 'indicador', (0, eixo[0], eixo[1]), -12, -3)); pt = d.junta('indicador3.R', True); d.base = (np.eye(3), G([30., T_[0], T_[1]]) - pt); d.T = None
        so_antebraco(S, d, 'R', .9, luva='luva'); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05)
    S.salva('toque-corte', reduz=int(W0 * ESC)); anota('toque-corte', entrada=(0, 30, 747), prostata=(0, 30, 783), alcance=(0, 30, 847), pro=(0, -84, 783), anel=(0, *lugar(13, -19)), ponta=(0, *T_), costas=(0, 24, 830))
GIRA = float(os.environ.get('GIRA', -70))


def posicao(q):
    W, H = 900, 520; p = paciente(NV)
    if q == 'lado':   # decúbito lateral esquerdo, visto de trás (o lado do examinador), cabeça à esquerda
        s_, l_ = G([-1, 0, 0.]), G([0, 0, -1.]); corpo_em(p, np.stack([l_, -np.cross(l_, s_), s_], 1)); p.dobra('lombar', ('x', 12)); p.dobra('torax', ('x', 10)); p.dobra('pescoco', ('x', 14))
        membro(p, 'L', coxa=(.62, .78, -.02), perna=(.80, -.60, .0), pe=(.95, .10, .06)); membro(p, 'R', coxa=(.30, .95, -.05), perna=(.72, -.62, -.18), pe=(.95, .20, -.12))
        membro(p, 'L', braco=(-.10, 1, -.06), antebraco=(-.95, .25, .10)); mao(p, 'L', (-1, .1, 0), (0, 0, 1)); membro(p, 'R', braco=(.45, .80, -.30), antebraco=(-.55, .80, -.18)); mao(p, 'R', (-.7, .7, -.1), (-.1, -.1, -1))
    else:             # genupeitoral, de lado, cabeça à esquerda
        a = np.radians(43); s_ = G([-np.cos(a), 0, -np.sin(a)]); l_ = G([0, -1., 0]); corpo_em(p, np.stack([l_, -np.cross(l_, s_), s_], 1)); p.dobra('lombar', ('x', -14)); p.dobra('torax', ('x', 4)); p.barra, p.dentro, p.lisa = 972., 4., 80; p.dobra('pescoco', ('x', -38), ('z', GIRA * .34)); p.dobra('cabeca', ('x', -20), ('z', GIRA * .66))
        for l, s in (('L', -1), ('R', 1)): membro(p, l, coxa=(-.02, s * .10, -1), perna=(1, s * .03, -.02), pe=(1, 0, -.12)); membro(p, l, braco=(-.72, s * .62, -.26), antebraco=(-.66, -s * .74, -.12)); mao(p, l, (-.70, -s * .70, 0), (0, 0, -1)); dedos(p, l, 4, (6, 6, 6, 0))
    apoia(p, 0, 0, 0); v, _ = p.pele(); x0, x1 = float(v[:, 0].min()), float(v[:, 0].max()); print(q, v.min(0).round(), v.max(0).round()); e = np.radians(12 if q == 'joelhos' else 20)
    S = Palco(W, H, (0, 0, float(v[:, 2].max()) / 2 - 20), (1, 0, 0), (0, np.sin(e), np.cos(e)), 1720, 5); ele(S, p, ('camiseta', 'short'), oculos=False); moveis(S, maca(x0 - 30, x1 + 30, -4, larg=700, gros=80))
    if q == 'lado': moveis(S, travesseiro(x0 + 150, -4, 60, tam=(300, 430, 90)))
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.04); S.salva('toque-' + q, reduz=int(W * ESC))
if qual == 'corte': corte()
else: posicao(qual)
