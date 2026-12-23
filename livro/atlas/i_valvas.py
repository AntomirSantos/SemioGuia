"""Coração em corte frontal, esquemático, com as quatro valvas (figuras 71 e 73). Milímetros; o lado esquerdo do paciente fica à direita da imagem."""
import sys
from fatia import *
P.CORES.update({'cav_e': ['#F9D3C9', '#F0AEA2', '#DC8A7D', '#AA5B50', '#6B302A'], 'cav_d': ['#D9E3EE', '#B6C7DA', '#92A8C1', '#657D98', '#3E5168'], 'miocardio': ['#E9A48F', '#CF7B66', '#AC5B4A', '#7C3D32', '#4E261F'], 'miocardio_a': ['#EFB5A1', '#D98F7B', '#B86D5B', '#87493D', '#552D26'], 'valva': ['#FFFDF6', '#FBF3E1', '#EBDDC2', '#BFAB88', '#7F6C50'], 'valva_g': ['#FBF0D2', '#EBD7A6', '#CDB075', '#98794A', '#5F4A2C']})
mist = lambda a, b, t: [(p[0] * (1 - t) + q[0] * t, p[1] * (1 - t) + q[1] * t) for p, q in zip(a, b)]

# contornos: diástole (d) e sístole (s), com o mesmo número de pontos
FORA_D = [(-34, 44), (-48, 32), (-56, 10), (-55, -12), (-46, -32), (-28, -45), (-6, -55), (16, -66), (36, -76), (50, -76), (61, -62), (66, -42), (67, -22), (65, -6), (71, 10), (72, 28), (65, 44), (48, 51), (28, 48), (8, 44), (-14, 44)]
FORA_S = [(-34, 44), (-49, 32), (-57, 10), (-55, -10), (-45, -29), (-28, -40), (-7, -49), (14, -59), (33, -68), (47, -68), (58, -56), (63, -39), (65, -21), (65, -6), (71, 10), (72, 28), (65, 44), (48, 51), (28, 48), (8, 44), (-14, 44)]
AD = [(-30, 39), (-43, 30), (-51, 10), (-50, -8), (-43, -16), (-30, -11), (-16, -4), (-14, 8), (-15, 22), (-19, 35)]
VD_D = [(-42, -18), (-29, -12), (-15, -5), (-10, 8), (-11, 24), (8, 26), (8, 12), (5, -6), (9, -26), (19, -46), (30, -62), (22, -62), (4, -52), (-18, -43), (-36, -31)]
VD_S = [(-42, -18), (-29, -12), (-15, -5), (-9, 8), (-11, 24), (8, 26), (7, 12), (0, -4), (1, -20), (8, -36), (18, -50), (12, -49), (-3, -41), (-20, -33), (-35, -26)]
VE_D = [(12, 9), (15, -4), (18, -18), (25, -36), (34, -52), (43, -63), (51, -55), (55, -38), (56, -20), (57, -5), (44, 2), (31, 8), (30, 12)]
VE_S = [(12, 9), (17.5, -4), (26, -17), (32, -29), (37, -40), (41, -47), (44, -40), (46, -29), (49, -17), (56, -6), (44, 2), (31, 8), (30, 12)]
FORA_E = [(13, 13), (5, 9), (0, 0), (0, -11), (5, -28), (14, -47), (26, -64), (38, -75), (50, -76), (61, -62), (66, -42), (67, -22), (65, -6), (71, 10), (72, 28), (65, 44), (48, 51), (35, 47), (31, 36), (31, 20), (22, 11)]
AE = [(32, 11), (30, 26), (33, 40), (46, 46), (60, 40), (66, 24), (63, 7), (58, -1), (45, 5)]


def cor(nome, W=640, H=760, larg=150., c=(8., 6.), sist=True, mitral='', aortica='', tric='', pulm='', ae=0., ve=0., jato=(), direita=True, salva=True, reduz=None):
    """valvas: 'fecha', 'abre', 'estreita', 'vaza'. jato: lista de (pontos, raios)"""
    s = Fatia(W, H, larg, c); s.lob = 2.6; t = 1. if sist else 0.
    if ve: k = lambda q: [(x + ve * (5 if x > 40 else -1), y + ve * (-5 if y < -30 else 0)) for x, y in q]
    else: k = lambda q: q
    base = mist(FORA_D, FORA_S, t) if direita else [(x + 3 * t * (x < 30 and y < -20) - 3 * t * (x > 55 and y < -30), y + 7 * t * np.clip(-(y + 30) / 40, 0, 1)) for x, y in FORA_E]
    fora = [(x + ae * 7 * np.exp(-((y - 26) / 20) ** 2) * (x > 40), y + ae * 7 * np.exp(-((x - 48) / 18) ** 2) * (y > 30)) for x, y in k(base)]
    vd, vecav = mist(VD_D, VD_S, t), k(mist(VE_D, VE_S, t)); aes = [((x - 47) * (1 + .20 * ae) + 47 + 2 * ae, (y - 4) * (1 + .20 * ae) + 4) if y > 8 else (x, y) for x, y in AE]
    rg = np.random.default_rng(4)
    def ruga(q, a, n):
        c = s.curva(q, 700, True, True)[:-1]; T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; w = np.convolve(np.r_[rg.normal(0, 1, 699), np.zeros(0)], np.ones(9) / 3., 'same'); w = np.clip(w, -1.3, 1.6); return [(x + a * k_ * -ty, y + a * k_ * tx) for (x, y), (tx, ty), k_ in zip(c, T, w)]

    # vasos de trás: aorta (com o arco e os três ramos), veias cavas e veias pulmonares
    ao = [(20.5, 8), (21, 20), (15, 40), (3, 62), (0, 78), (10, 95), (30, 100), (47, 90), (53, 70), (54, 40)]; R = [10, 14, 13., 12., 11.6, 11.2, 10.6, 10., 9.6, 9.6]
    if not direita: ao, R = [(20.5, 8), (20.5, 22), (16, 38), (8, 54), (0, 74)], [10, 13.4, 12.8, 12.2, 12]
    for b, r in () if not direita else (([(5, 92), (-3, 116)], 5.6), ([(20, 102), (20, 124)], 4.2), ([(35, 101), (40, 124)], 4.6)): s.peca('parede_a', s.tubo(b, r), 0, 3.4, 4); s.peca('cav_e', s.tubo(b, r - 1.7), .2, -2, 4, linha=.5)
    s.peca('parede_a', s.tubo(ao, [r + 2. for r in R]), 0, 4, 5, direc=None); s.peca('cav_e', s.tubo(ao, R), .4, -3.4, 7, linha=.55)
    if direita:
        s.peca('parede_v', s.tubo([(-60, 58), (-20, 60), (10, 56)], 9.4), -.4, 3, 4); s.peca('cav_d', s.tubo([(-60, 58), (-20, 60), (10, 56)], 7.8), -.3, -2.6, 5, linha=.5); s.pec[-2]['m'] &= True
        for b, r in (([(-32, 90), (-31, 54), (-30, 30)], 9.), ([(-39, -80), (-39, -40), (-40, -10)], 9.5)): s.peca('parede_v', s.tubo(b, r + .2), 0, 4, 5)
    for b in ([(88, 34), (60, 30)], [(88, 16), (60, 14)]): s.peca('parede_a', s.tubo(b, 6.2), 0, 3, 4); s.peca('cav_e', s.tubo(b, 4.9), .2, -2, 4, linha=.5)

    # músculo do coração
    M = s.poli(fora); ve_m = s.poli(vecav); d = s.fora(ve_m | s.poli(vd)); g = P.borra(d, 3 / s.mm); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), -cv2.Sobel(g, cv2.CV_32F, 0, 1); n = np.hypot(gx, gy) + 1e-6
    s.peca('miocardio', M, 3, 5, 6, direc=(-gy / n, gx / n), linha=1.1)
    atrio = M & (s.Y > np.interp(s.X, [-60, -42, -16, 0, 31, 57, 75], [-17, -16, -3, 6, 8, -4, -8])); s.peca('miocardio_a', atrio, 3, 4, 5, linha=0)
    # gordura dos sulcos, com a coronária em corte
    for cx, cy, a in ((-50, -21, 5.6), (65, -8, 5.6), (10, 28, 0)):
        if a: m = s.elip((cx, cy), a, a * .8, 60) & M; s.peca('gordura2', m, 4, 2.4, 3); s.peca('parede_a', s.elip((cx, cy), 2.1), 5, 1, 1); s.peca('cav_e', s.elip((cx, cy), 1.2), 5, -.5, 1, linha=.4)

    # cavidades: cada lado é um espaço só, para não haver parede onde fica a valva
    corta = lambda m, y0=None, y1=None: m & (s.Y < (1e9 if y1 is None else y1)) & (s.Y > (-1e9 if y0 is None else y0))
    if direita:
        cavas = s.tubo([(-32, 90), (-31, 54), (-30, 34), (-29, 22)], [7.6, 7.6, 7.8, 9]) | s.tubo([(-39, -80), (-39, -40), (-41, -16), (-38, 0)], [8, 8, 7.4, 8]); D = s.poli(AD) | s.poli(ruga(vd, .75, 0)) | cavas | s.poli([(-43, -10), (-43, -20), (-28, -15), (-14, -8), (-14, 0), (-30, -6)]) | s.poli([(-11.5, 10), (-12, 27), (9, 29), (8, 10)], False)
        s.peca('intima', s.engorda(D, 1.1) & (M | cavas), 4.4, .8, 1, linha=.45); funda = lambda u: -6.5 * (1 - np.exp(-s.dentro(u) / 8)); s.peca('cav_d', D, 3.6, -6.5, 8, linha=.5)
    raiz = s.poli([(11, 6), (8.5, 16), (8, 26), (12, 40), (26, 44), (33, 32), (33.6, 18), (30.5, 8), (21, 5)]) & ~s.tubo([(34, 9), (35, 30)], 1.6)
    s.peca('parede_a', s.engorda(raiz, 1.8) & (s.Y > 9), 4, 1, 1.4, linha=.6); vp = corta(s.tubo([(94, 34), (60, 30)], 4.9) | s.tubo([(94, 16), (60, 14)], 4.9)); A = s.poli(aes) | vp
    E_ = A | s.poli(ruga(vecav, .7, 0)) | s.poli([(33, 14), (32, 6), (44, 0), (57, -7), (60, 0), (46, 8)]) | s.poli([(12, 4), (12, 14), (30, 15), (30, 5)], False)
    E_ = cv2.morphologyEx(E_.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(1.2 / s.mm) + 1,) * 2)) > 0
    s.peca('intima', s.engorda(E_, 1.1) & (M | vp) & ~raiz, 4.4, .8, 1, linha=.45); s.peca('cav_e', E_ | raiz | (s.tubo(ao, R) & (s.Y > 24) if not direita else False), 3.6, -6.5, 8, linha=.5); s.peca('miocardio_a', s.tubo([(32.4, 10.5), (34, 18), (34.6, 32)], 1.7), 5, 1, 1, linha=.5)

    # tronco da artéria pulmonar, na frente da aorta
    if direita:
        tp = [(-1.5, 24), (0, 37), (11, 50), (27, 56)]; Rp = [10.5, 12.5, 12., 11.]; E, D_ = [(24, 55), (44, 60), (66, 66), (96, 68)], None
        s.peca('parede_v', s.tubo(E, [9.4, 9, 8, 7.4]) , 6, 4, 5); s.peca('cav_d', s.tubo(E, [7.8, 7.4, 6.4, 5.8]), 6.2, -3, 6, linha=.5)
        T_ = (s.tubo(tp, Rp) & (s.Y > 25)) | s.tubo(E, [7.8, 7.4, 6.4, 5.8]); base_ = s.poli([(-11.4, 9), (-11.6, 27), (9, 29), (8, 9)], False) & (D | (s.Y > 24)); s.peca('parede_v', s.tubo(tp, [r + 1.7 for r in Rp]) & (s.Y > 25), 7, 4, 5); f_ = funda(T_ | D | base_); s.peca('cav_d', T_, 3.6, 0, 1, rel=f_, linha=.5); s.peca('cav_d', base_, 3.6, 0, 1, rel=f_, linha=0)

    # músculos papilares e cordas
    beiras = []
    def papilar(a, b, r):
        a, b = G(a, float), G(b, float); L = np.linalg.norm(b - a); d_ = (b - a) / L; n_ = G([-d_[1], d_[0]]); cav = E_ if a[0] > 20 else D; s.peca('miocardio', s.tubo([a - 3 * d_, .5 * (a + b), b], [r * 1.25, r * .8, r * .42]) & s.engorda(cav, 1.5) & ~(s.engorda(D, 1.) if direita and a[0] > 20 else np.zeros_like(cav)), 5, 2.6, 3, direc=(d_[0], d_[1]), linha=0)
        beiras.append([a + d_ * L * u + n_ * sg * np.interp(u, [0, .5, 1], [r * 1.22, r * .8, r * .42]) for sg, us in ((1, (.06, .25, .5, .75, .94)), (0, ()), (-1, (.94, .75, .5, .25, .06))) for u in us])
    lv = lambda p: (p[0] * (1 - t) + p[2] * t, p[1] * (1 - t) + p[3] * t)
    pp = {'m1': (lv((27, -51, 29, -43)), lv((35, -28, 36.5, -23)), 5.2), 'm2': (lv((55, -52, 50, -41)), lv((49, -29, 45, -22)), 5.2)}
    if direita: pp.update({'t1': (lv((8, -55, 1, -45)), lv((-7, -33, -10, -26)), 4.), 't2': (lv((-27, -44, -26, -37)), lv((-25, -29, -26, -24)), 3.4)})
    for a, b, r in pp.values(): papilar(a, b, r)

    def folheto(pts, r=1.05, mat='valva', nos=()):
        s.peca(mat, s.tubo(pts, r), 9, 1.3, 1.1, linha=.75)
        for q, rr in nos: s.peca('valva_g', s.elip(q, rr, rr * .85, 30), 9.4, 1.6, 1.2, linha=.7)
        return pts[-1]
    def av(A, B, C, estado, p1, p2, pontas):
        """valva atrioventricular: A e B são os cantos do anel; C a direção do ventrículo (unitária)"""
        A, B, C = G(A, float), G(B, float), G(C, float); L = B - A; m = .5 * (A + B); q = lambda u, w: tuple(A + L * u + C * w)
        if estado == 'fecha': a = folheto([q(0, 0), q(.16, 2.2), q(.34, 3.8), q(.485, 6.2), q(.50, 9.5)]); b = folheto([q(1, 0), q(.84, 2.2), q(.66, 3.8), q(.535, 6.2), q(.52, 9.5)])
        elif estado == 'vaza': a = folheto([q(0, 0), q(.15, 1.4), q(.29, .8), q(.40, -1.6)], 1.35, nos=((q(.40, -1.6), 1.7),)); b = folheto([q(1, 0), q(.88, 3.0), q(.76, 5.2), q(.66, 7.4)], 1.35, nos=((q(.66, 7.4), 1.7),))
        elif estado == 'estreita': a = folheto([q(0, 0), q(.13, 5), q(.28, 9.5), q(.41, 13.5)], [1.6, 2.1, 2.5, 2.3], 'valva_g', ((q(.40, 13.2), 2.5), (q(.20, 7.6), 2.0))); b = folheto([q(1, 0), q(.87, 5), q(.72, 9.5), q(.59, 13.5)], [1.6, 2.1, 2.5, 2.3], 'valva_g', ((q(.60, 13.2), 2.5), (q(.82, 7), 2.0)))
        else: a = folheto([q(0, 0), q(.05, 6), q(.10, 12), q(.15, 18)]); b = folheto([q(1, 0), q(.97, 5), q(.93, 10), q(.88, 15)])
        s._cordas = getattr(s, '_cordas', []) + [(a, p1), (b, p2), (tuple(G(a) * .55 + G(q(0, 0)) * .45 + C * 1.), p1), (tuple(G(b) * .55 + G(q(1, 0)) * .45 + C * 1.), p2)]
    def semi(A, B, U, estado, h=1.):
        """valva semilunar: A e B são os cantos do anel; U a direção do vaso (unitária)"""
        A, B, U = G(A, float), G(B, float), G(U, float); L = B - A; q = lambda u, w: tuple(A + L * u + U * w * h)
        for f in (0, 1):
            z = lambda u, w: q(u if f == 0 else 1 - u, w)
            if estado == 'fecha': folheto([z(-.04, 7.5), z(.10, 1.6), z(.26, -.6), z(.42, 2.4), z(.487, 7.2)])
            elif estado == 'vaza': folheto([z(-.04, 7.5), z(.08, 2.0), z(.20, .8), z(.31, 3.2), z(.36, 7.0)], 1.35, nos=((z(.36, 7.), 1.7),))
            elif estado == 'estreita': folheto([z(-.02, 1), z(.13, 4.4), z(.28, 8.4), z(.40, 12.4)], [1.6, 2.2, 2.6, 2.3], 'valva_g', ((z(.38, 11.8), 2.4), (z(.20, 6.4), 2.2), (z(.05, 2.6), 1.9)))
            else: folheto([z(0, .5), z(.035, 5), z(.05, 10), z(.11, 14.5)])
    if direita: av((-42.5, -17), (-15.5, -4.5), (.42, -.907), tric, pp['t2'][1], pp['t1'][1], None); semi((-11, 25), (8.2, 27), (-.10, .995), pulm)
    av((31, 8.6), (57.5, -3.6), (-.42, -.907), mitral, pp['m1'][1], pp['m2'][1], None); semi((11, 9.4), (31, 11.4), (-.10, .995), aortica)
    s.pinta(hachura=.24, lapis=.12)
    for q in beiras:
        c_ = s.curva(q[:5] + [q[4] * .5 + q[5] * .5 + (q[4] - q[3]) * .22] + q[5:], 90); i_ = [k_ for k_, u in enumerate(s.px(c_)) if (E_ | (D if direita else False))[int(np.clip(u[1], 0, s.H - 1)), int(np.clip(u[0], 0, s.W - 1))]]; s.risco(c_[i_[0]:i_[-1] + 1], .34, None, .8, .8)
    for a, b in s._cordas: s.risco([a, (.5 * (a[0] + b[0]) + .6, .5 * (a[1] + b[1])), b], .62, '#FFF6E2', .95, .7, claro=True); s.risco([a, (.5 * (a[0] + b[0]) + 1.1, .5 * (a[1] + b[1])), b], .22, None, .5, .7)
    for pts, r in jato:
        m = s.tubo(pts, r).astype(np.float32); a = np.clip(P.borra(m, .9 / s.mm), 0, 1); g_, tt, ux, uy = s.guia(pts); f = .5 + .5 * s.fibras(ux, uy, 12., 9, .5); C = P.hexa('#C4261F') * (1 - .22 * f[..., None]) + G([1, .86, .80], np.float32) * (.16 * f[..., None]); a = a * .95 * P.sobe(tt, 0, .10) * (1 - .92 * P.sobe(tt, .62, 1.)); s.cola(C, a.astype(np.float32))
    if salva: s.salva(nome, reduz=reduz)
    return s


U = {'v71-1': dict(sist=True, mitral='fecha', tric='fecha', aortica='abre', pulm='abre'), 'v71-2': dict(sist=False, mitral='abre', tric='abre', aortica='fecha', pulm='fecha')}
Q = dict(W=620, H=760, larg=116., c=(37., -10.), direita=False)
U['v73-1'] = dict(Q, sist=True, mitral='fecha', aortica='estreita', tric='fecha', pulm='abre', jato=(([(27, -12), (22, 6), (21, 20), (18, 38), (10, 56)], [4.2, 2.4, 1.7, 3.0, 3.8]),))
U['v73-2'] = dict(Q, sist=True, mitral='vaza', aortica='abre', tric='fecha', pulm='abre', jato=(([(40, -16), (43, -2), (46, 6), (52, 20), (54, 34)], [3.4, 2.1, 2.1, 4.6, 5.6]),))
U['v73-3'] = dict(Q, sist=False, mitral='abre', aortica='vaza', tric='abre', pulm='fecha', ve=1., jato=(([(19, 34), (21, 19), (21.5, 10), (26, -8), (33, -26)], [3.6, 2.6, 2.4, 4.4, 5.4]),))
U['v73-4'] = dict(Q, sist=False, mitral='estreita', aortica='fecha', tric='abre', pulm='fecha', ae=1., jato=(([(47, 16), (42.5, 2), (38.6, -9), (36, -24), (37, -38)], [4.6, 2.2, 1.6, 3.2, 4.2]),))
if __name__ == '__main__':
    for n in sys.argv[1:]: cor(n, **U[n])
