"""Exame psíquico: 201 (quatro posturas), 202 (ilusão, alucinação, alucinose). uso: i_psi.py s201a..d | s202a..c"""
import os, sys
from poses import *
from elenco import *
import cena, maos, pe, expressao as EX, boca3d as B3
NV = int(os.environ.get('NV', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'cab_preto': ['#6A6462', '#46403E', '#2C2726', '#1A1716', '#0E0C0C'], 'cab_ruivo': ['#E0A071', '#BC7446', '#8E4E2A', '#5E3019', '#3A1C0E'], 'blusa_f': ['#FBD3DC', '#F09DB2', '#D9607F', '#A33A58', '#6A2238'], 'calca_v': ['#D7C4EC', '#B08FD6', '#8460B4', '#5B3D85', '#3A2458'], 'camisa_g': ['#D9DBD6', '#BDC0B8', '#979B91', '#6D7168', '#474A43'], 'calca_g': ['#C6BBA9', '#A59883', '#7F725D', '#594F3E', '#393226'], 'camisa_az': ['#DDEAF3', '#B9D1E2', '#8DADC5', '#5E7F98', '#3B5669'], 'conta': ['#FFE9A8', '#F7C94B', '#D99A1E', '#9A6810', '#5F3F08'], 'conta_v': ['#BFEBD4', '#6CCB9C', '#2F9A6B', '#1C6A48', '#0F422C'], 'conta_r': ['#FFC2B4', '#F2806A', '#CE4A35', '#8F2C1D', '#5A190F'], 'tronco_s': ['#C9B79E', '#A18B6E', '#776248', '#4F3F2D', '#30261B']})
CX = lambda *a: {'camiseta': a[0], 'calca': a[1], 'legging': a[1], 'regata': a[0]}
tec = lambda b, c: (lambda n: b if n in ('camiseta', 'regata') else c if n in ('calca', 'legging', 'short') else None)


def esfera_(c, r, n=2):
    from barriga import esfera
    v, f = esfera(n); return (np.asarray(v) * r + G(c, float)).astype(np.float32), f


def triste(p, k=1.):
    """rosto abatido: sobrancelhas caídas por fora, cantos da boca para baixo"""
    Y = (1508.5, 1595., 28.) if p.sexo == 'male' else (1465.5, 1553., 25.)
    for s in (-1, 1): EX.move(p, (s * Y[2], Y[0]), (11, 9), (0, .4, -2.6 * k)); EX.move(p, (s * 14, Y[1]), (13, 10), (0, 0, 2.8 * k)); EX.move(p, (s * 42, Y[1] - 2), (15, 10), (0, 0, -2.6 * k))


def bravo(p, k=1.):
    """sobrancelhas juntas e baixas (desconfiança, estranheza)"""
    Y = 1595. if p.sexo == 'male' else 1553.
    for s in (-1, 1): EX.move(p, (s * 13, Y), (15, 11), (-s * 3.2 * k, -1. * k, -4.6 * k)); EX.move(p, (s * 40, Y + 2), (16, 9), (0, 0, 1.2 * k))


def susto(p, k=1.):
    """sobrancelhas altas e olhos bem abertos"""
    Y = 1595. if p.sexo == 'male' else 1553.
    for s in (-1, 1): EX.move(p, (s * 28, Y), (30, 13), (0, 0, 5.4 * k)); EX.palpebra(p, 'L' if s > 0 else 'R', fecha=0., abre=1.7 * k)


def senta(p, fr, **k):
    z = na_cadeira(p, (0, 0), fr, **k); return z, dir_(fr)


def s201(q):
    W, H = 500, 930; S = cena_(W, H, (dict(a=0, b=62, c=0, d=0)[q], 0, 640), 0, 11, 848); k = {}; pec = []; lin = {}
    if q == 'a':
        p = paciente(NV); z, D = senta(p, (.10, -1), incl=-3, abre=.17, cabeca=2); [__import__('i_corrige3').na_coxa(p, l, ('calca',), .74) for l in 'LR']; ele(S, p, ('camiseta', 'calca'), tecido=tec('camisa_az', 'calca_ele')); fr = (.10, -1)
    if q == 'b':
        p = mulher(NV); bravo(p, .55); fr = (.72, -1); z, D = senta(p, fr, incl=2, abre=.05, gira=0, cruza=0); p.dobra('pescoco', ('z', -8)); p.dobra('cabeca', ('z', -12))
        cruza_bracos(p, D); ela(S, p, ('camiseta', 'legging'), olhar=(-24, 0), tecido=tec('blusa_v', 'calca_g'))
    if q == 'c':
        p = paciente(NV); triste(p, 1.1); fr = (-.14, -1); lin0 = [EX.palpebra(p, l, fecha=.36, sobe=.2, dobra=12) for l in 'LR']; z, D = senta(p, fr, incl=19, abre=.16, pescoco=12, cabeca=5); [p.dobra(f'clav.{l}', ('y', 9 * s)) for l, s in (('L', 1), ('R', -1))]; p.T = None
        for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=D(s * .12, -.52, -1), antebraco=D(-s * .30, -.80, -.42)); mao(p, l, D(-s * .30, -.62, -.72), D(-s * .55, .2, .6)); dedos(p, l, {'indicador': (20, 26, 12), 'medio': (24, 30, 14), 'anelar': (28, 34, 16), 'minimo': (30, 36, 16)}, (10, 10, 8, 0))
        ele(S, p, ('camiseta', 'calca'), oculos=False, olhar=(0, -18), tecido=tec('camisa_g', 'calca_g'), cor_cab='cab_preto', mais=barba_rala())
    if q == 'd':
        p = mulher(NV); [(EX.move(p, (x0 * 25, 1465.5), (10, 8), (x0 * 3., .8, 4.4)), EX.move(p, (x0 * 38, 1480), (14, 12), (0, -2., 2.4)), EX.move(p, (x0 * 38, 1553), (17, 12), (0, 0, 3.6)), EX.move(p, (x0 * 12, 1553), (13, 10), (0, 0, 1.)), EX.palpebra(p, 'L' if x0 > 0 else 'R', fecha=0., abre=.8)) for x0 in (-1, 1)]; cabelo_da_moca((.13, .040, .014), (.60, .25, .095), ['#EDBE92', '#C67E4C', '#8E4A28', '#57291A', '#33170F'], '#B4643F', '#5A2A18'); fr = (-.10, -1); z, D = senta(p, fr, incl=12, abre=.07, pescoco=-6, cabeca=-6); leva_a(p, 0, -120)
        for l, s, br, an in (('L', 1, (.44, -.36, -.72), (.30, -.52, 1)), ('R', -1, (-.34, -.46, -.80), (-.36, -.80, .62))): membro(p, l, braco=D(*br), antebraco=D(*an)); e = un(p.junta('mao.' + l) - p.junta('antebraco.' + l)); mao(p, l, un(e + D(-s * .12, 0, .3)), D(-s * .55, -.80, .1)); dedos(p, l, {'indicador': (-6, 2, 4), 'medio': (-2, 5, 5), 'anelar': (2, 8, 6), 'minimo': (4, 10, 6)}, (2, 4, 4, -8), abre=-2)
        B3.abre(p, 3.); k['mais'] = B3.pinta_mucosa(p); ela(S, p, ('regata', 'legging'), tecido=tec('blusa_f', 'calca_v'), **k)
        T = np.linspace(-1.42, 1.42, 23)      # colar, pulseiras e brincos
        cor = ('conta', 'conta_v', 'conta_r')
        for i, a in enumerate(T): r = na_frente(p, G([np.sin(a) * 71, -46, 1392 - 104 * np.cos(a) ** 1.15])); pec.append((cor[i % 3], esfera_(p.ponto('torax2', r), 8.2)))
        for l in 'LR':
            w, e = p.junta('mao.' + l), p.junta('antebraco.' + l); u = un(e - w); b1 = un(np.cross(u, [0, 0, 1.] if abs(u[2]) < .9 else [1., 0, 0])); b2 = np.cross(u, b1)
            for j in range(3): c = w + u * (26 + 13 * j); pec.append((cor[j], tubo_var([c + 33 * (np.cos(a) * b1 + np.sin(a) * b2) for a in np.linspace(0, 2 * np.pi, 34)], [4.2, 4.2], 60, 10)))
            pec.append(('conta', esfera_(p.ponto('cabeca', G([(72 if l == 'L' else -72), -40, 1466.])), 9.5)))
    moveis(S, cadeira(0, 0, z, frente=(*fr, 0)) + pec + sapatos(p)); S.pinta(luz=LZ_, amostras=16); chao_som(S, [p], [(a, b, 60) for a in (-180, 180) for b in (-180, 180)]); S.salva('i201' + q, reduz=int(W * ESC)); anota('i201' + q, rosto=p.ponto('cabeca', G([0, -120, 1540.])))


def na_frente(p, r):
    """puxa um ponto de repouso para a superfície da roupa/pele, na direção do nariz"""
    a = p.a0; m = np.hypot(a[:, 0] - r[0], a[:, 2] - r[2]) < 14; m &= (a[:, 1] < -10) if r[1] < 0 else (a[:, 1] > -10)
    if not m.any(): return r
    y = a[m, 1].min() if r[1] < 0 else a[m, 1].max(); return G([r[0], y - 9 if r[1] < 0 else y + 9, r[2]])


def cruza_bracos(p, D):
    """braços cruzados na frente do peito: o direito por cima do esquerdo"""
    ce = p.junta('torax2'); alcanca(p, 'L', ce + D(-120, -205, -120), D(.8, -.3, -.8)); mao(p, 'L', D(-1, .10, .10), D(0, 1, -.1)); dedos(p, 'L', 10, (8, 8, 8, 0)); alcanca(p, 'R', ce + D(105, -262, -96), D(-.8, -.35, -.8)); mao(p, 'R', D(.96, .30, .16), D(-.2, 1, -.1)); dedos(p, 'R', {'indicador': (14, 16, 8), 'medio': (14, 16, 8), 'anelar': (16, 18, 8), 'minimo': (18, 18, 8)}, (8, 8, 8, -4))


def galho(pts, rs, n=12):
    L = np.linalg.norm(np.diff(G(pts, float), axis=0), axis=1).sum(); return ('tronco_s', tubo_var(pts, rs, max(16, int(L / 14)), n))


def arvore(X, Y=36):
    """árvore seca: tronco com casca, dois galhos grossos que lembram braços e raminhos nas pontas"""
    v, f = tubo_var([(X + 6, Y, -26), (X - 6, Y - 4, 130), (X + 10, Y, 420), (X - 10, Y + 2, 760), (X + 6, Y, 1040), (X + 16, Y, 1290), (X - 4, Y - 4, 1470), (X - 26, Y - 6, 1610)], [122, 88, 76, 70, 66, 50, 30, 9], 170, 72); v = np.asarray(v, float); z = v[:, 2]; cx = np.interp(z, [-26, 130, 420, 760, 1040, 1290, 1470, 1610], [X + 6, X - 6, X + 10, X - 10, X + 6, X + 16, X - 4, X - 26]); d = v[:, :2] - np.c_[cx, np.full(len(v), Y)]; th = np.arctan2(d[:, 1], d[:, 0]); r = np.hypot(*d.T); k = (.050 * np.sin(8 * th + 1.6 * np.sin(z / 120)) + .030 * np.sin(15 * th + z / 60) + .045 * np.exp(-((z - 560) / 34) ** 2 - ((th + 1.9) / .5) ** 2) + .05 * np.exp(-((z - 905) / 30) ** 2 - ((th + 1.2) / .4) ** 2)) * (r > 14); v[:, :2] += d * k[:, None]; pec = [('tronco_s', (v.astype(np.float32), f))]
    pec += [galho([(X - 8, Y, 1035), (X - 84, Y - 12, 1096), (X - 176, Y - 30, 1118), (X - 246, Y - 44, 1164), (X - 268, Y - 52, 1262), (X - 292, Y - 56, 1330)], [46, 36, 29, 25, 19, 13]), galho([(X + 10, Y, 1120), (X + 92, Y - 10, 1196), (X + 172, Y - 22, 1210), (X + 226, Y - 30, 1268), (X + 238, Y - 34, 1366), (X + 262, Y - 36, 1440)], [42, 33, 27, 23, 17, 11])]
    ram = [((-262, 1238), (-316, 1284), (-372, 1310), 10), ((-280, 1296), (-330, 1366), (-352, 1436), 10), ((-292, 1328), (-296, 1398), (-276, 1476), 10), ((-268, 1262), (-228, 1318), (-206, 1392), 9), ((-338, 1378), (-372, 1398), (-396, 1392), 5), ((-288, 1430), (-306, 1462), (-316, 1490), 5), ((236, 1350), (286, 1388), (338, 1400), 9), ((250, 1404), (292, 1466), (304, 1530), 9), ((262, 1438), (254, 1506), (228, 1566), 9), ((238, 1376), (204, 1430), (190, 1500), 8), ((290, 1462), (318, 1486), (342, 1488), 5), ((-20, 1590), (-60, 1640), (-70, 1690), 6), ((4, 1440), (44, 1520), (52, 1600), 11), ((40, 1510), (74, 1550), (98, 1566), 5)]
    pec += [galho([(X + a[0], Y - 40, a[1]), (X + b[0], Y - 46, b[1]), (X + c[0], Y - 50, c[1])], [r, r * .66, 2.2], 9) for a, b, c, r in ram]
    pec += [galho([(X - 60, Y - 10, 690), (X - 104, Y - 24, 724), (X - 122, Y - 30, 760)], [20, 13, 7], 9), galho([(X + 60, Y - 10, 470), (X + 98, Y - 20, 492)], [18, 9], 9)]
    pec += [galho([(X + 40 * np.cos(a), Y + 40 * np.sin(a), 66), (X + .55 * L * np.cos(a), Y + .55 * L * np.sin(a), 16), (X + L * np.cos(a + .12), Y + L * np.sin(a + .12), -22)], [46, 27, 9], 12) for a, L in ((-2.9, 235), (-2.2, 190), (-1.45, 205), (-.75, 215), (-.12, 240))]
    return pec


def cabelo_da_moca(escuro, claro, tons, c1, c2):
    """outra cor para o cabelo preso (outra pessoa): fios e couro"""
    import cabelo_pinta as CP, corpo_mulher as CM, cv2
    CP.CORES_FIO['mulher'] = dict(escuro=escuro, claro=claro, tons=tons)
    def couro(vi, borda=(2., 13.), cheio=(8., 19.)):
        k = float(P.sobe(getattr(vi, 'frente', 0.), .40, .85)); b_, q_ = [(a - .5 * k, b - 2 * k) for a, b in ((borda[0], borda[1]), (cheio[0] - 1.5 * k, cheio[1]))]
        def f(c, T, A, sk): s_ = np.asarray(sk) > .5; de = CM.dentro_preso(vi.B) & s_ & (CM.fora_da_orelha(vi) > .5); d = cv2.distanceTransform((de | ~s_).astype(np.uint8), cv2.DIST_L2, 5) * vi.mm * (1 + k * (CM.esticada(vi) - 1)); d = np.where(de, d, 0); w1 = (.36 * P.sobe(d, *b_))[..., None]; w2 = (.94 * P.sobe(d, *q_))[..., None]; c = c * (1 - w1 * (1 - P.hexa(c1))); return c * (1 - w2) + P.hexa(c2) * w2
        return f
    CM.couro_preso = couro


def mao_no_colo(p, l, D, u=.86, folga=15., dentro=20.):
    """mão pousada no alto da coxa, mais perto do joelho (aparece de frente)"""
    s = 1 if l == 'L' else -1; a = (1 - u) * p.junta(f'coxa.{l}') + u * p.junta(f'perna.{l}'); a = topo_em(p, a + D(-s * dentro, 0, 0), 16, (f'coxa.{l}', f'perna.{l}')); return toca(p, l, a, un(D(0, -.10, 1)), un(D(-s * .20, -1, -.16)), un(D(s * .30, .95, -.35)), folga=folga, flex={'indicador': (12, 16, 8), 'medio': (13, 18, 9), 'anelar': (15, 20, 10), 'minimo': (18, 22, 12)}, polegar=(8, 8, 8, -6), abre=0)


def barba_rala(cor='#6F6A66', forca=.30):
    """barba por fazer do homem: sombra pontilhada no maxilar, no queixo e no buço"""
    def f(c, T, A, sk):
        x, y, z = np.abs(A[..., 0]), A[..., 1], A[..., 2]; m = P.sobe(-y, 40, 78) * P.sobe(z, 1440, 1462) * (1 - P.sobe(z, 1500 + .42 * np.maximum(x - 26, 0), 1512 + .42 * np.maximum(x - 26, 0))) + np.exp(-((x / 27) ** 4 + ((z - 1522) / 7.5) ** 4)) * (y < -110); b = np.exp(-((x / 28) ** 2 * .9 + ((z - 1507) / 6.5) ** 2)); m = np.clip(m - 1.1 * b * (x < 31), 0, 1) * sk
        r = P.ruido(*T.shape, 1.6, 2, 5); a = (m * forca * (.55 + .9 * r)).clip(0, 1)[..., None]; return c * (1 - a) + P.hexa(cor) * a
    return f


def s202(q):
    W, H = 620, 760; k = {}; pec = []
    if q == 'a':      # ilusão: o tronco é real, os galhos parecem braços
        p = paciente(NV); susto(p, 1.1); B3.abre(p, 11.); k['mais'] = B3.pinta_mucosa(p); W, H = 660, 740; S = cena_(W, H, (200, 0, 838), 0, 4, 1700); em_pe(p, (-330, 60), (.80, -1), lombar=-6, torax=-6, pescoco=-2, passo=.10); p.dobra('cabeca', ('z', 26)); D = dir_((.80, -1))
        for l, s, br, an in (('L', 1, (.34, -.74, -.72), (.10, -.78, .80)), ('R', -1, (-.30, -.70, -.70), (.30, -.72, .70))): membro(p, l, braco=D(*br), antebraco=D(*an)); mao(p, l, D(-s * .06, -.20, 1), D(0, -1, -.12)); dedos(p, l, {'indicador': (-6, 6, 5), 'medio': (0, 8, 6), 'anelar': (4, 10, 6), 'minimo': (4, 12, 7)}, (2, 4, 4, -14), abre=-5)
        ele(S, p, ('camiseta', 'calca'), oculos=True, olhar=(14, 2), **k); S.objeto('dentes', *B3.dentes(p), 'dente'); X = 640
        pec = arvore(X)
        moveis(S, pec + sapatos(p)); S.pinta(luz=LZ_, amostras=16); chao_som(S, [p], [(X, 40, 190)])
    else:
        W, H = 660, 640; S = cena_(W, H, (0, 0, 645), 0, 6, 1520); f1 = (1, -.62); X = 430
        if q == 'b': p = paciente(NV); z = na_cadeira(p, (-X + 20, 40), f1, incl=9, gira=0, cabeca=2); D = dir_(f1); p.dobra('cabeca', ('z', 16)); B3.abre(p, 7.); k['mais'] = B3.pinta_mucosa(p); braco_(p, 'L', D, (.22, -.42, -1), (-.10, -1, .46), (-.05, -.80, .55), (-.30, -.20, 1), {'indicador': (4, 10, 6), 'medio': (8, 14, 8), 'anelar': (14, 20, 10), 'minimo': (16, 22, 10)}, (4, 6, 6, -10), abre=-3); mao_na_coxa(p, 'R', D); ele(S, p, ('camiseta', 'calca'), oculos=False, olhar=(12, 0), cor_cab='cab_preto', tecido=tec('camisa_az', 'calca_g'), **k); S.objeto('dentes', *B3.dentes(p), 'dente')
        else:
            p = mulher(NV); z = na_cadeira(p, (-X + 20, 40), f1, incl=4, gira=0, cabeca=3); D = dir_(f1); p.dobra('cabeca', ('z', 14), ('y', 7)); qx = p.ponto('cabeca', G([-5, -124, 1424.])); print('queixo', qx.round(), __import__('articula').pousa_bem(p, 'R', qx, un(D(-.35, -.62, -.70)), un(D(.52, -.10, .85)), cone=44, passo=11, ponta=True, folga=4, flex={'indicador': (12, 22, 12), 'medio': (30, 44, 22), 'anelar': (40, 52, 26), 'minimo': (46, 56, 28)}, polegar=(8, 10, 8, -4), abre=4))
            __import__('i_corrige3').na_coxa(p, 'L', ('legging',), .66); ela(S, p, ('camiseta', 'legging'), olhar=(12, 0))
        moveis(S, cadeira(-X + 20, 40, z, frente=(*f1, 0)) + cadeira(X, 40, z, frente=(-1, -.62, 0)) + sapatos(p)); S.pinta(luz=LZ_, amostras=16); chao_som(S, [p], [(x + a, 40 + b, 60) for x in (-X + 20, X) for a in (-180, 180) for b in (-180, 180)])
    S.salva('i202' + q, reduz=int(W * ESC)); anota('i202' + q, rosto=p.ponto('cabeca', G([0, -120, 1540.])), cadeira=G([X, 40, 460.]))


for _q in 'abcd': globals()['s201' + _q] = (lambda q: lambda: s201(q))(_q)
for _q in 'abc': globals()['s202' + _q] = (lambda q: lambda: s202(q))(_q)
if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
