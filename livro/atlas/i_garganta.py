"""Boca aberta de frente (figuras 58 e 59). uso: i_garganta.py s58a | s58b | s59"""
import sys; from i_lesoes import *
P.CORES.update({'rosa': ['#FBDDD3', '#F1B9AC', '#DE8D83', '#B25F59', '#763735'], 'rubra': ['#F9AFA3', '#E8736A', '#C94543', '#93292C', '#59161A'], 'lingua_n': ['#F9D0C6', '#ECA79D', '#D67F79', '#A95452', '#6F3034'], 'labio_r': ['#F3C6B6', '#E0A192', '#C27B6E', '#8E4F47', '#572D2B'], 'pus_b': ['#FFFDF0', '#F8EFD2', '#E6D7A6', '#BCA670', '#857244'], 'pal_mad': ['#FBE9C8', '#EFD2A0', '#D9B277', '#AE8449', '#75552B'], 'gaze': ['#FFFFFF', '#F5F4F0', '#DEDCD5', '#B6B2AA', '#85817A']})
esp = lambda q, s: [(s * x, y) for x, y in q]


def dentes_(s, ex, cima=True):
    dn = lambda x, y, a, b, g: s.peca('dente', s.poli([(x + a * np.cos(t) * (1 - .16 * np.cos(4 * t)) * np.cos(g) - b * np.sin(t) * np.sin(g), y + a * np.cos(t) * np.sin(g) + b * np.sin(t) * (1 - .12 * np.cos(4 * t)) * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]) & ex, 3., 1.8, 1.6, linha=.7)
    if cima:
        for x, l in ((4.35, 4.75), (12.2, 3.95), (18.4, 3.5), (23.2, 2.8)):
            for g in (1, -1): dn(g * x, 25.0 - .024 * x * x, l, 4.9 - .02 * x, -g * .040 * x * .55)
    else:
        for x, l in ((2.7, 3.0), (8.0, 3.15), (13.4, 3.35), (18.8, 3.1)):
            for g in (1, -1): dn(g * x, -25.6 + .021 * x * x, l, 4.0, g * .034 * x * .5)


P.CORES.update({'pal_duro': ['#FDEBDF', '#F8D6C7', '#E9B5A5', '#BF8678', '#7E4F45'], 'veu_r': ['#FBD8CC', '#F2B0A2', '#DD867B', '#B05B55', '#6F3331'], 'faringe': ['#EDA99B', '#CF7C70', '#A9544E', '#743532', '#43191B'], 'dente_o': ['#FFFFFB', '#F9F5E8', '#E7DFC9', '#BCAF92', '#7E7259']})


CIMA_D = (('m2', 22.9, -3.9, 2.80, 4.1, -86, 4), ('m1', 22.5, 1.9, 3.05, 4.4, -82, 4), ('p2', 21.4, 7.6, 2.55, 3.9, -73, 2), ('p1', 19.6, 12.5, 2.65, 3.8, -61, 2), ('c', 16.7, 17.3, 3.25, 4.3, -38, 1), ('i2', 11.5, 20.7, 3.45, 4.1, -14, 0), ('i1', 4.28, 22.1, 4.42, 4.6, -2, 0))
BAIXO_D = (('p2', 20.3, -14.9, 2.5, 3.6, 248, 2), ('p1', 17.9, -19.4, 2.6, 3.7, 230, 2), ('c', 13.6, -23.2, 2.75, 3.9, 210, 1), ('i2', 8.3, -25.5, 2.75, 3.8, 192, 0), ('i1', 2.72, -26.3, 2.70, 3.8, 183, 0))


def arcada(s, onde, dentes_d=CIMA_D, so_mascara=False):
    """dentes vistos de dentro: incisivos de frente, caninos, pré-molares e molares seguindo para trás, com as cúspides. Devolve a máscara e os sulcos (para riscar depois de pintar)"""
    X, Y = s.X, s.Y; T = np.zeros(X.shape, bool); sul = []
    for nome, x, y, a, b, g, cusp in dentes_d:
        for l in (1, -1):
            t = np.radians(g); u = np.array([np.cos(t), np.sin(t)]); w = np.array([-np.sin(t), np.cos(t)]); dx, dy = X * l - x, Y - y; p, q = dx * u[0] + dy * u[1], dx * w[0] + dy * w[1]      # p ao longo da arcada, q para fora (gengiva)
            la = a * (1 - (.13 if cusp < 2 else .02) * np.clip((q + b) / (2 * b), 0, 1)); m = (np.abs(p / la) ** 3.6 + np.abs(q / b) ** (3.6 if cusp != 1 else 2.5)) < 1
            if cusp == 0: rel = .20 * np.cos(p / a * 2 * np.pi) * np.exp(-((q + b) / 2.4) ** 2)
            elif cusp == 1: rel = 1.1 * np.exp(-(p / 1.1) ** 2) * np.exp(-((q + b * .3) / 2.6) ** 2)
            else:
                cs = [(0, .50), (0, -.46)] if cusp == 2 else [(-.48, .5), (.48, .5), (-.48, -.45), (.48, -.45)]; rel = sum(1.35 * np.exp(-(((p - k * a) / (.36 * a if cusp == 4 else .62 * a)) ** 2 + ((q - h * b) / (.34 * b)) ** 2)) for k, h in cs); pt = lambda k, h: (l * (x + k * a * u[0] + h * b * w[0]), y + k * a * u[1] + h * b * w[1])
                sul += ([[pt(-.60, .10), pt(-.2, -.03), pt(.2, .02), pt(.60, -.06)]] if cusp == 2 else [[pt(-.66, .02), pt(-.36, .07), pt(0, -.03), pt(.36, .05), pt(.66, 0)], [pt(-.30, .62), pt(-.26, .36), pt(-.34, .06)], [pt(.30, -.02), pt(.24, -.32), pt(.32, -.58)]])
            m = m & onde; T |= m
            if not so_mascara: s.peca('dente_o', m, 3.2 - .02 * abs(x), 1.3, 1.2, rel=rel, linha=.55)
    return T, sul


def garganta(nome, mal=False, fraco=False):
    """Orofaringe de frente, boca bem aberta. Proporção de atlas: palato grande em abóbada (rugas, rafe, papila; palato mole liso), úvula curta e abertura menor.
    De trás para a frente: parede da faringe; véu com a borda livre, a úvula e os arcos palatofaríngeos (mais perto do meio); tonsilas na fossa;
    arcos palatoglossos (mais à frente e mais para fora), que nascem do véu e descem até o lado da língua; prega pterigomandibular; bochecha.
    fraco: nervo vago do lado esquerdo da imagem; o véu desse lado não sobe e a úvula vai para o lado bom."""
    from scipy.interpolate import CubicSpline
    s = Fatia(760, 760, 84, (0, -3), 9); X, Y = s.X, s.Y; ax = np.abs(X); sob = P.sobe; gs = lambda d, w: np.exp(-(d / w) ** 2)
    pal = lambda n, C, T, f: C * (1 - f[..., None]) + P.paleta(np.clip(T, 0, 1), n) * f[..., None]
    s.peca('pele', np.ones(X.shape, bool), 0, 0, 1, rel=1.4 * s.ruido(24, 2, 4) + 3.0 * np.exp(-((np.hypot(X / 34, (Y + 1) / 39) - 1) / .2) ** 2), linha=0)
    ex = s.poli([(-30.5, -1), (-25.6, 18), (-14, 30.2), (-4.8, 33.8), (0, 32.4), (4.8, 33.8), (14, 30.2), (25.6, 18), (30.5, -1), (26, -20.5), (13, -34.2), (0, -37.6), (-13, -34.2), (-26, -20.5)]); inn = s.poli([(-26.2, -1), (-21.8, 16), (-11.8, 25), (0, 27.0), (11.8, 25), (21.8, 16), (26.2, -1), (22.4, -18), (11, -28), (0, -30), (-11, -28), (-22.4, -18)]); f = s.fibras(X * .03, np.ones_like(X), 5, 3, .5)
    s.peca('labio_r', ex, 1.5, 3.2, 3.4, rel=.16 * f, linha=.8); s.peca('goela_e', inn, -8, -2.5, 4, linha=1.)
    # curvas de cada lado, do meio para fora: B = borda livre do véu e arco palatofaríngeo; A = arco palatoglosso
    Bn = [(1.7, 1.0), (2.7, 2.5), (4.4, 3.3), (6.9, 2.9), (9.3, 1.0), (11.0, -2.3), (11.9, -6.6), (12.1, -11), (11.9, -17)]; An = [(1.2, 8.6), (5.0, 8.7), (9.2, 7.4), (12.9, 4.4), (15.5, -.2), (16.9, -5.6), (17.7, -11), (18.4, -18)]
    if fraco: Bd = [(4.9, 2.9), (5.7, 4.5), (7.2, 5.3), (9.1, 4.5), (10.8, 1.9), (11.9, -2.), (12.4, -6.6), (12.3, -11), (12.0, -17)]; Be = [(-.7, 1.4), (-2.6, .8), (-5.0, -.5), (-7.4, -2.3), (-9.5, -4.6), (-11.0, -7.4), (-11.8, -10.2), (-12.0, -13), (-12., -17)]; Ad = [(3.4, 10.6), (7.0, 10.8), (10.8, 9.2), (14.0, 5.8), (16.2, .8), (17.3, -5.), (17.9, -11), (18.4, -18)]; Ae = [(.2, 8.2), (-4.0, 7.0), (-8.2, 4.8), (-12.0, 1.4), (-14.8, -2.8), (-16.6, -7.4), (-17.6, -12.), (-18.4, -18)]; ub, up = (2.3, 3.4), (5.3, -3.9)
    else: Bd, Ad = Bn, An; Be, Ae = esp(Bn, -1), esp(An, -1); ub, up = (0, 3.2), (0, -4.2)
    liso = lambda q, n=90: (lambda t, a: [tuple(v) for v in CubicSpline(t, a)(np.linspace(0, t[-1], n))])(*(lambda a: (np.r_[0, np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))], a))(G(q, float))); Bd, Be, Ad, Ae = map(liso, (Bd, Be, Ad, Ae)); fora_ = [(24, -20), (28, -8), (27, 10), (22, 18), (11, 27), (0, 28.5), (-11, 27), (-22, 18), (-27, 10), (-28, -8), (-24, -20)]
    dt, _ = arcada(s, ex, so_mascara=True); dT = cv2.distanceTransform((~dt).astype(np.uint8), cv2.DIST_L2, 5) / (X.shape[1] / 84.); geng = .75 * np.exp(-((dT - 1.05) / .75) ** 2) - .55 * np.exp(-(dT / .45) ** 2)      # gengiva em volta dos dentes
    # relevo do palato: abóbada, rafe, papila incisiva, rugas, músculo da úvula
    xm = np.interp(Y, [3, 12], [ub[0], 0]); xr = np.abs(X - xm); aboba = 4.6 * (ax / 19.) ** 2.2 * sob(Y, -1, 9) + 2.4 * np.exp(-np.clip(19 - .02 * X ** 2 - Y, 0, 50) / 2.6) + 1.7 * gs(Y - 4.2 + .010 * X ** 2, 4.4); rafe = .42 * gs(xr, .42) * sob(Y, 5.5, 8) * (1 - sob(Y, 15.4, 16.6)) - .30 * gs(xr - 1.25, .8) * sob(Y, 7, 9.5) * (1 - sob(Y, 15, 17)); papila = .8 * np.exp(-((X / 1.0) ** 2 + ((Y - 16.4) / 1.7) ** 2)); mu_uv = 1.0 * gs(xr, 2.2) * sob(-Y, -10, -3)
    ru = np.zeros(X.shape, np.float32)
    for y0, l, q, am, k in ((15.6, 8.2, .9, .95, 3), (13.6, 9.8, 1.6, .85, 5), (11.7, 8.6, 2.0, .60, 8), (10.3, 6.0, 1.6, .34, 11)):
        for g in (1, -1): c = [(g * (1.5 + l * t), y0 + (.35 * g if k % 2 else -.2) + .75 * np.sin(t * 5.2 + k + g) * .55 - q * t ** 1.7) for t in np.linspace(0, 1, 9)]; d_, t_, _, _ = s.guia(c); ru = np.maximum(ru, am * np.exp(-(d_ / (.62 - .18 * np.clip(t_, 0, 1))) ** 2) * (1 - sob(np.clip(t_, 0, 1), .72, 1.)) * (np.abs(X) > 1.0))
    REL = aboba + geng + rafe + papila + mu_uv + ru + .10 * s.ruido(4, 2, 8) + .05 * s.ruido(.9, 2, 18)
    duro = sob(Y + 1.3 * np.cos(X / 7.5) + .7 * s.ruido(5, 2, 31), 7.0, 11.5); cor_p = (lambda C, T: pal('pal_duro', C, T, duro * (.62 if mal else .85))) if True else None
    mat = 'rubra' if mal else 'veu_r'
    # 1. parede de trás da faringe
    v = s.fibras(np.ones_like(X) * .15, np.ones_like(X), 7, 6, .5); s.peca('faringe', inn & s.poli([(-17, 2), (-8, 9), (8, 9), (17, 2), (18, -6), (15, -17), (-15, -17), (-18, -6)]), -10, .6, 5, rel=.12 * v + .30 * s.ruido(2.0, 2, 7) - 1.6 * sob(Y, -7, 5) - .012 * X ** 2, linha=.0, tom=-.10 if not mal else -.02, cor=(lambda C, T: pal('rubra', C, np.clip(T - .06, 0, 1), np.full(T.shape, .50, np.float32))) if mal else None)
    # 2. véu: borda livre, úvula e arcos palatofaríngeos numa peça só
    eixo = G(up) - G(ub); n_ = G([eixo[1], -eixo[0]]) / np.linalg.norm(eixo); q = [tuple(G(ub) + eixo * t + n_ * d) for t, d in ((0, 0), (.45, .12), (.8, .1), (1, 0))]; uv = s.tubo(q, [3.3, 2.15, 1.85, 1.45 + .35 * mal]); veu = (s.enche(Be[::-1] + Bd + fora_) | uv) & inn
    duv, tuv, _, _ = s.guia(q); re_u = 1.5 * np.sqrt(np.clip(1 - (duv / 2.4) ** 2, 0, 1)) * sob(tuv, .02, .35) * (np.abs(duv) < 2.4); s.peca(mat, veu, -5.6, 2.0, 1.7, rel=REL + re_u, linha=.75, cor=cor_p)
    # 3. tonsilas na fossa, entre os dois arcos
    T_ = []
    for g in (1, -1):
        c, a, b, an = ((g * 11.6, -4.8), 5.6, 7.6, g * 5) if mal else ((g * 14.9 + (.3 if fraco and g > 0 else 0), -5.4), 3.5, 5.6, g * 9); cr = s.ruido(1.7 if mal else 1.2, 2, 17 + g); m = s.elip(c, a, b, an) & inn; s.peca(mat, m, -5.4, 4.6 if mal else 2.3, a * .95, rel=.70 * cr if mal else .42 * cr, linha=.7 if mal else .38, tom=-.05); T_.append((c, a, b, m, g))
        for x, y, r in (((-.35, .45, .70), (.30, .20, .80), (-.15, -.10, .66), (.35, -.40, .74), (-.30, -.55, .64)) if mal else ((-.25, .45, .34), (.18, .05, .38), (-.2, -.42, .34))): s.sombra(s.elip((c[0] + x * a, c[1] + y * b), r * .75, r * 1.25, g * 20) & m, (0, 0), .35, .5)
    if mal:
        no = s.ruido(1.5, 3, 41) + .6 * s.ruido(.7, 2, 42)
        for c, a, b, m, g in T_:
            ch = np.zeros(X.shape, np.float32)
            for x, y, r in ((-.40, .46, 1.8), (.10, .26, 1.35), (-.34, -.04, 1.6), (.28, -.26, 1.25), (-.34, -.50, 1.4), (.02, -.66, 1.0)): ch = np.maximum(ch, np.exp(-(((X - c[0] - x * g * a) / r) ** 2 + ((Y - c[1] - y * b) / (r * 1.15)) ** 2)))
            s.peca('pus_b', (ch + .55 * no > .50) & s.encolhe(m, .7), .4, .45, .8, rel=.35 * s.ruido(1.1, 2, 5), linha=.28)
    # 4. frente: palato e arcos palatoglossos (mesmo relevo do véu, mais a prega que se solta aos poucos), prega pterigomandibular e bochecha
    for q, g in ((Ad, 1), (Ae, -1)):
        reg = s.enche(q + [(g * 24, -20), (g * 28, -8), (g * 27, 10), (g * 22, 18), (g * 11, 27), (g * .2, 28.5)]) & inn; d_, t_, _, _ = s.guia(q); d_ = np.abs(d_); so = sob(t_, .16, .56); prega = (1 - np.exp(-d_ / .50)) * np.exp(-(d_ / 2.5) ** 1.7); pt, tp, _, _ = s.guia([(g * 21.0, 1.0), (g * 20.6, -5), (g * 21.2, -11), (g * 21.0, -18)])
        s.peca(mat, reg, -5.6 + 2.0, 0., 1., rel=REL + 2.5 * so * prega - 1.0 * so * np.exp(-((d_ - 3.9) / 1.3) ** 2) + 1.0 * gs(pt, 1.0) * sob(tp, .0, .22) - .30 * np.clip(ax - 21.6, 0, 9) * sob(-Y, -2, 6), linha=0., cor=cor_p)
    # língua, dentes e abaixador
    ph = s.celulas(1.0, 13)[2]; lg = s.poli([(-19.8, -17), (-17.2, -12.6), (-9.5, -11.4), (0, -12.2), (9.5, -11.4), (17.2, -12.6), (19.8, -17), (18.8, -24), (11, -28.6), (0, -29.6), (-11, -28.6), (-18.8, -24)]) & inn; s.peca('lingua_n', lg, -1.6, 5.0, 6, rel=.26 * ph - 1.1 * np.exp(-(X / 1.3) ** 2) * sob(-Y, 11, 18), linha=.9)
    _, sul = arcada(s, ex); _, su2 = arcada(s, ex, BAIXO_D)
    lb = s.poli([(-26.4, -1), (-21.9, 15.8), (-11.8, 24.6), (0, 26.4), (11.8, 24.6), (21.9, 15.8), (26.4, -1), (22.2, -18), (10.6, -27.6), (0, -29.2), (-10.6, -27.6), (-22.2, -18)]); s.peca('labio_r', ex & ~lb, 5.0, 2.8, 3.0, rel=.16 * f, linha=.9)
    t = np.linspace(0, np.pi, 25); ab = s.poli([(-8.6, -56)] + [(-7.5 * np.sign(np.cos(a)) * abs(np.cos(a)) ** .85, -24 + 6.6 * np.sin(a) ** .85) for a in t] + [(8.6, -56)], liso=False); s.sombra(ab, (1.4, -1.2), 1.4, .42); s.peca('pal_mad', ab, 8.2, 1.4, 1.1, rel=.10 * s.fibras(X * .02, np.ones_like(X), 9, 21, .5), linha=1.)
    s.pinta(hachura=.18, lapis=.11, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14)
    for q in (Ad, Ae):      # borda do arco palatoglosso: nasce fina e clara no véu e escurece aos poucos
        for ini, es, al in ((.26, .12, .16), (.34, .14, .20), (.42, .17, .24), (.50, .20, .28), (.60, .22, .30)): s.risco([a for a in q[int(len(q) * ini):] if a[1] > -12.4], es, '#6B2F2B', al, ponta=.95)
    for q in sul + su2: s.risco(q, .17, '#9C8C6C', .48, ponta=.25)
    vas = [[(g * 2.0, -2.4), (g * 4.8, -4.6), (g * 6.4, -8.6)] for g in (1, -1)] + [[(g * 4.8, -4.6), (g * 7.4, -5.0), (g * 9.0, -7.6)] for g in (1, -1)]
    for q in vas: s.risco(q, .15, '#A6322E', .42 if not mal else .55, ponta=.3)
    L = [(ub[0] * .25 + up[0] * .75 - .6, ub[1] * .25 + up[1] * .75, .40, 1.3, .60), (T_[0][0][0] - .8, T_[0][0][1] + 2.2, .6, 1.4, .40), (T_[1][0][0] - .8, T_[1][0][1] + 2.2, .6, 1.4, .40), (-6, -26.4, 3, .5, .3), (-7.6, 6.0, 1.8, .5, .20), (6.8, 6.2, 1.6, .5, .16), (-12.6, -13.6, 2.2, .45, .30), (11.8, -13.5, 1.8, .4, .24)]
    br = sum(k * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k in L); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32); m = lambda q, t: tuple(q[int(len(q) * t)]); s.salva(nome, moldura='cbed', uvula=tuple(.30 * G(ub) + .70 * G(up)), arcod=m(Bd, .30), arcoe=m(Be, .30), glossod=m(Ad, .56), glossoe=m(Ae, .56), faringd=m(Bd, .62), faringe=m(Be, .62), tonsd=T_[0][0], tonse=T_[1][0], parede=(ub[0] * .4 - 4.6, -7.6), veu=(-4.4, 6.6), duro=(-4.6, 11.4), rafe=(0, 12.), lingua=(-13, -17))


def cola_luvas(s, W, H, larg, centro, dedos, mat='luva_az'):
    """dedos com luva, em 3D, colados sobre a fatia (x para a direita, y para cima, z para o leitor)"""
    from ponta import poe_dedo; from poses import Palco, LZ_; import objetos
    Q = Palco(W, H, G([centro[0], centro[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), larg)
    def dobras(c, T, *a): n = P.ruido(*T.shape, 7 * Q.e, 3, 5) - .5; return c * (1 + .10 * n[..., None])
    for i, k in enumerate(dedos): d, u = poe_dedo(**k); Q.objeto(f'd{i}', [(f'd{i}', d[0], d[1])], None, mat, corfun=dobras)
    Q.pinta(luz=LZ_); m = np.isfinite(Q.Z); a = P.borra(m.astype(np.float32), .6); s.sombra(m, (1.3, -1.7), 1.8, .34); s.cola(np.clip(Q.F.img, 0, 1).astype(np.float32), a)


def lingua59():
    W, H, L_, C_ = 1080, 720, 132., (6., -3.); s = Fatia(W, H, L_, C_, 11); X, Y = s.X, s.Y; f = s.fibras(X * .03, np.ones_like(X), 5, 3, .5)
    s.peca('pele', np.ones(X.shape, bool), 0, 0, 1, rel=1.4 * s.ruido(24, 2, 4) + 3.0 * np.exp(-((np.hypot((X + 12) / 47, Y / 34) - 1) / .2) ** 2), linha=0)
    ex = s.poli([(-55, 0), (-46, 15), (-28, 26.5), (-15.5, 30.6), (-11, 29.2), (-6.5, 30.6), (6, 26.5), (23, 15), (31, 0), (22, -17), (4, -29), (-12, -32.6), (-28, -29), (-46, -17)]); inn = s.poli([(-50.5, 0), (-42, 13.2), (-26, 22), (-11, 24.2), (4, 22), (19, 13.2), (26.5, 0), (18, -15), (3, -24), (-12, -26.4), (-27, -24), (-42, -15)]); s.peca('labio_r', ex, 1.5, 3.2, 3.4, rel=.16 * f, linha=.8); s.peca('goela_e', inn, -7, -2.5, 4, linha=1.)
    s.peca('rosa', inn & s.poli([(-52, 4), (-44, 15), (-34, 17), (-36, 4), (-37, -8), (-34, -20), (-44, -17), (-52, -4)]), -4.6, 1.6, 4, linha=.3, tom=-.16)
    s.peca('rosa', inn & s.poli([(-44, 13), (-26, 23), (-11, 25), (4, 23), (20, 13), (14, 9), (0, 14.4), (-11, 15.4), (-24, 14.4), (-38, 9)]), -3.8, 1.8, 3, linha=.5, tom=-.06)
    dn = lambda x, y, a, b, g: s.peca('dente', s.poli([(x + a * np.cos(t) * (1 - .16 * np.cos(4 * t)) * np.cos(g) - b * np.sin(t) * np.sin(g), y + a * np.cos(t) * np.sin(g) + b * np.sin(t) * (1 - .12 * np.cos(4 * t)) * np.cos(g)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)]) & ex, 3., 1.8, 1.6, linha=.7)
    for x, l in ((4.35, 4.7), (12.4, 4.0), (19.2, 3.7), (26., 3.6), (32.6, 3.4)):
        for g in (1, -1): dn(-11 + g * x, 22.6 - .0135 * x * x, l, 5.0 - .02 * x, -g * .024 * x * .6)
    for x, l in ((2.7, 3.0), (8.4, 3.2), (14.4, 3.4), (20.8, 3.4), (27.4, 3.5)):
        for g in (1, -1): dn(-12 + g * x, -22.8 + .0125 * x * x, l, 4.2, g * .022 * x * .5)
    lb = s.poli([(-51.4, 0), (-42.4, 12.8), (-26, 21.4), (-11, 23.6), (4, 21.4), (19.4, 12.8), (27.4, 0), (18.4, -14.8), (3, -23.6), (-12, -25.9), (-27, -23.6), (-42.4, -14.8)]); s.peca('labio_r', ex & ~lb, 5.0, 2.8, 3.0, rel=.16 * f, linha=.9)
    # língua puxada para o lado: dorso em cima, borda no meio, face de baixo
    top = [(-41, 7.0), (-30, 11.0), (-14, 12.4), (4, 11.4), (22, 8.2), (38, 3.6), (52, -1.5)]; bei = [(-41, 1.6), (-28, 4.4), (-12, 5.0), (6, 3.6), (22, .4), (38, -4.2), (52, -8.6)]; bai = [(-41, -7.4), (-28, -11.6), (-12, -13.8), (6, -14.8), (22, -15.4), (38, -15.8), (52, -15.4)]; ven = [(-41, -9.6), (-28, -15.6), (-12, -18.4), (6, -19.2), (22, -19.0), (38, -18.0), (52, -16.4)]
    tudo = s.poli(top + ven[::-1]); s.sombra(tudo, (1.6, -2.4), 2.6, .46); s.peca('lingua_n', tudo, 3.0, 8.5, 10, linha=1.1); ph = s.celulas(1.0, 13)[2]
    dors = s.poli(top + bei[::-1]) & s.encolhe(tudo, .2); bord = s.poli(bei + bai[::-1]); vent = s.poli(bai + ven[::-1]) & s.encolhe(tudo, .2); mist = lambda pal, k, d=0: (lambda C, T: C * (1 - k) + P.paleta(np.clip(T + d, 0, 1), pal) * k)
    fol = sum(np.exp(-((X - x0 - .10 * (Y + 4)) / .55) ** 2) for x0 in (-37.6, -35.6, -33.6, -31.6, -29.6)) * np.exp(-((Y + 3.0) / 5.0) ** 4)
    s.peca('lingua_n', tudo, 3.2, 8.8, 10, rel=dors * .34 * ph + bord * (.10 * s.fibras(np.ones_like(X), X * 0, 6, 6, .5) - .9 * fol) + vent * .06 * f, linha=.6, cor=lambda C, T: C * (1 - (.30 * P.borra(bord.astype(np.float32), 2 / s.mm))[..., None] * (1 - P.hexa('#E58A80'))) * (1 - (.22 * P.borra(vent.astype(np.float32), 1.4 / s.mm))[..., None] * (1 - P.hexa('#D8707A'))))
    [s.peca('sangue_v', s.tubo(q_, r_) & tudo, 9.4, .4, .7, linha=.08, cor=lambda C, T: C * .34 + P.paleta(np.clip(T, 0, 1), 'lingua_n') * .66) for q_, r_ in (([(-22, -14.0), (-12, -15.4), (-3, -15.2), (6, -16.8), (16, -16.2), (27, -17.0)], [.3, .55, .65, .6, .5, .2]), ([(-3, -15.2), (3, -14.0), (10, -14.4), (17, -13.4)], [.5, .4, .3, .12]))]
    # úlcera no terço de trás
    R_ = RG(12); c = (-20.4, -4.4); a_ = np.linspace(0, 2 * np.pi, 15, endpoint=False); k = 1 + .10 * np.sin(2 * a_ + .7) + .07 * np.sin(3 * a_ + 2.) + R_.uniform(-.05, .05, 15); forma = lambda r: s.poli([(c[0] + r * 1.25 * kk * np.cos(t), c[1] + r * kk * np.sin(t)) for t, kk in zip(a_, k)]); s.peca('rubra', forma(4.7), 11.2, 1.5, 2.0, linha=.22, rel=.3 * s.ruido(1.2, 2, 4), cor=lambda C, T: C * .62 + P.paleta(np.clip(T, 0, 1), 'lingua_n') * .38); s.peca('pus_b', forma(3.05), 11.6, -1.0, 1.0, linha=.5, rel=.5 * s.ruido(.9, 2, 5), cor=lambda C, T: C * (1 - .30 * P.sobe(s.ruido(1.3, 2, 9), -.05, .25)[..., None] * (1 - P.hexa('#B4524C'))))
    # gaze enrolada na ponta
    gz = s.poli([(35, 8.6), (42, 6.4), (50, 5.4), (60, 2.6), (72, 4.0), (74, -14), (62, -23), (52, -21), (43, -24.4), (36.4, -20.4), (34.0, -12), (36.2, -4)]); tr = (np.abs(((X * .94 + Y * .34) / 1.05) % 1 - .5) < .17) * .5 + (np.abs(((-X * .34 + Y * .94) / 1.05) % 1 - .5) < .17) * .5; do = s.fibras(X * .25 + 1, .28 * np.ones_like(X), 12, 9, .5) + 1.2 * np.sin((X * .5 + Y * 1.1) / 2.6 + 2.2 * s.ruido(9, 2, 3)); s.sombra(gz, (1.0, -1.8), 2.0, .36); s.peca('gaze', gz, 10.5, 3.2, 3.0, rel=.42 * do + .20 * tr, linha=.9, cor=lambda C, T: C * (1 - .10 * tr[..., None]))
    s.pinta(hachura=.20, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14)
    fu = P.sobe(-X, 30, 48) * inn * .62; s.F.img = (s.F.img * (1 - fu[..., None] * (1 - P.hexa('#5A2422')))).astype(np.float32)
    br = sum(k_ * np.exp(-(((X - x) / a) ** 2 + ((Y - y) / b) ** 2)) for x, y, a, b, k_ in ((-6, 1.2, 6, .7, .42), (12, -1.6, 5, .6, .38), (-29, .6, 2.4, .6, .3), (2, -9, 9, 1.0, .20), (-23.4, -1.6, .8, .5, .5))); s.F.img = (s.F.img + (1 - s.F.img) * np.clip(br, 0, 1)[..., None]).astype(np.float32)
    cola_luvas(s, W, H, L_, C_, [dict(ponta=(49.5, 1.2, 15.), eixo=(-.88, -.40, -.22), dorso=(-.20, .72, .66), esc=1.12, atras=80., curva_=8.), dict(ponta=(47.5, -18.2, 13.), eixo=(-.90, .36, -.24), dorso=(.12, -.76, .62), esc=1.0, atras=80., curva_=8.)])
    s.salva('i59', moldura='cbed')


if __name__ == '__main__':
    q = sys.argv[1]
    if q == 's58a': garganta('i58a')
    if q == 's184a': garganta('i184a', fraco=True)
    if q == 's58b': garganta('i58b', True)
    if q == 's59': lingua59()
