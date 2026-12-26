"""Romberg (195) e mais cinco marchas (198). uso: i_anda.py s195a | s195b | s195c | s195d | s198a..e"""
import os, sys
from poses import *
from elenco import *
import cena, maos, pe, expressao as EX
QK = {} if os.environ.get('Q', '') == '' else dict(quadros=0); NV = int(os.environ.get('NV', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'pegada': ['#EADFCD', '#DCCBB2', '#C4AE8E', '#998264', '#64533F']})


def tomba(p, g):      # inclina o corpo inteiro em volta dos pés: positivo = para a direita da imagem
    a = np.radians(g); R = G([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); p.base = (R @ p.base[0], R @ p.base[1]); p.T = None; p.base = (p.base[0], p.base[1] - G([0, 0, float(p.pele()[0][:, 2].min())])); p.T = None


def pegadas(S, marcas, cor='#8A7050', alfa=.70):
    """marcas de pé pintadas no chão, em perspectiva. marcas: (x, y, rumo em graus (0 = para a câmera, -y), lado 'L' | 'R')"""
    import cv2; from scipy.interpolate import splprep, splev; k = 4; m = np.zeros((S.H * k, S.W * k), np.uint8)
    sola = G([(-122, 2), (-112, 24), (-84, 31), (-40, 29), (2, 32), (38, 40), (66, 37), (82, 18), (86, -8), (80, -32), (60, -45), (34, -42), (10, -27), (-24, -6), (-60, -12), (-92, -25), (-114, -19)], float); tk, _ = splprep(np.vstack([sola, sola[:1]]).T, s=0, per=True); sola = np.stack(splev(np.linspace(0, 1, 90), tk), 1); th = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    for x, y, ang, lado in marcas:
        s = 1 if lado == 'L' else -1; a = np.radians(ang); f = G([np.sin(a), -np.cos(a)]); l = G([-f[1], f[0]])
        for q in [sola] + [G([u + ru * np.cos(th), w + rw * np.sin(th)]).T for u, w, ru, rw in ((112, -27, 17, 13.5), (117, -3, 11, 8.5), (110, 13, 10, 8), (100, 27, 9.5, 7.5), (86, 40, 9, 7.5))]:
            c = G([x, y]) + q[:, :1] * f + q[:, 1:] * s * l; cv2.fillPoly(m, [np.round(S.vi.pixel(np.c_[c, np.zeros(len(c))]) * k * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    m = cv2.resize(m, (S.W, S.H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; v = (S.Z < -1e8) if S.Z.min() < -1e8 else ~np.isfinite(S.Z); a = (m * v * alfa * (.80 + .35 * P.ruido(S.H, S.W, 14 * S.e, 3)))[..., None].clip(0, 1); S.F.img = S.F.img * (1 - a) + P.hexa(cor) * a


def pes_juntos(p):
    de_pe(p, .13)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(-s * .070, -.02, -1), perna=(-s * .052, .055, -1), pe=(s * .06, -1, -.42))
    chao(p)


def romberg(g, fecha=False):
    """de pé, pés juntos e apoiados no chão; g: graus de inclinação para a esquerda dele, a partir dos tornozelos"""
    p = paciente(NV); lin = {l: EX.palpebra(p, l, fecha=1., sobe=.34, dobra=9.) for l in 'LR'} if fecha else {}; pes_juntos(p)
    if g:
        tomba(p, g); sola = {l: (p.a0[:, 2] < p.a0[:, 2].min() + 9) & (p.a0[:, 0] * (1 if l == 'L' else -1) > 0) for l in 'LR'}
        def torto(l): v = p.pele()[0][sola[l]]; A = np.c_[v[:, :2], np.ones(len(v))]; return np.linalg.lstsq(A, v[:, 2], rcond=None)[0][0]
        for l in 'LR':      # o pé volta a ficar plano no chão: gira no tornozelo até a sola não pender para nenhum lado
            for _ in range(5): e = np.degrees(np.arctan(torto(l))); p.dobra('pe.' + l, ('y', 1.)); p.T = None; e1 = np.degrees(np.arctan(torto(l))); k = e1 - e; p.dobra('pe.' + l, ('y', -1. - e / k)); p.T = None
        p.dobra('torax', ('y', 2.)); p.dobra('pescoco', ('y', -g * .5)); p.dobra('cabeca', ('y', -g * .3)); membro(p, 'L', braco=(.075, .05, -1), antebraco=(.05, -.17, -1)); mao(p, 'L', (.02, -.12, -1), (-.92, .30, 0)); p.base = (p.base[0], p.base[1] - G([0, 0, float(p.pele()[0][:, 2].min())])); p.T = None; print('sola', [round(float(np.degrees(np.arctan(torto(l)))), 2) for l in 'LR'], 'alto', [round(float(p.pele()[0][sola[l]][:, 2].min()), 1) for l in 'LR'])
    return p, lin


def s195(q):
    W, H = 880, 1090; b = q == 'b'; p, lin = romberg(6. if b else 0., b); d = medico(NV); dx = 900; em_pe(d, (dx, 60), (-1, -.62), lombar=5, torax=2, pescoco=-3, cabeca=2, gira=-10, passo=.07); S = cena_(W, H, (408, 0, 858), 0, 4, 1500)
    for l, w, ex, pa in (('L', (dx - 352, -250, 1105), (-.60, .12, .79), (-.62, .66, -.42)), ('R', (dx - 342, 225, 1255), (-.60, -.12, .79), (-.62, -.66, -.42))): print(l, alcanca(d, l, G(w, float), (.30, -.25 if l == 'L' else .25, -1))); mao(d, l, un(ex), un(pa)); dedos(d, l, {'indicador': (0, 6, 5), 'medio': (2, 8, 6), 'anelar': (4, 10, 6), 'minimo': (6, 12, 8)}, (4, 4, 4, -12), abre=-2)
    ele(S, p, ('camiseta', 'short')); dr(S, d, grosso=1.4, **QK); moveis(S, sapatos(d)); S.pinta(luz=LZ_, amostras=16); [EX.olho_fechado(S, p, l, v) for l, v in lin.items()]; chao_som(S, [p, d]); S.salva('i195' + q, reduz=int(W * ESC)); anota('i195' + q, cab=p.junta('cabeca', True), rosto=p.ponto('cabeca', G([0, -130, 1560.])), pes=p.junta('pe.L') * .5 + p.junta('pe.R') * .5, ombro=p.junta('braco.R'))


def rosto195(q):
    fe = q == 'd'; p, lin = romberg(0., fe); S = cena_(420, 420, (0, -60, 1575), 0, 0, 250); ele(S, p, ('camiseta',)); S.pinta(luz=LZ_, amostras=16); [EX.olho_fechado(S, p, l, v) for l, v in lin.items()]; S.salva('i195' + q, reduz=int(420 * ESC))


def dor(p, forca=1.):
    """rosto de dor da paciente: sobrancelhas juntas, olhos apertados, canto da boca tenso"""
    k = forca
    for x0 in (-1, 1): EX.move(p, (x0 * 13, 1553), (15, 11), (-x0 * 3.6 * k, -1. * k, -5.2 * k)); EX.move(p, (x0 * 40, 1557), (18, 9), (0, 0, -2.4 * k)); EX.move(p, (x0 * 25, 1465), (12, 9), (x0 * 3.4 * k, 1. * k, 1.6 * k)); EX.move(p, (x0 * 36, 1512), (14, 12), (0, -1.6 * k, 2.6 * k))
    return EX.rugas([[(-5.5, 1540, .4), (-6.5, 1552, 1), (-4.5, 1566, .3)], [(5.5, 1540, .4), (6.5, 1552, 1), (4.5, 1566, .3)], [(-22, 1494, .2), (-32, 1478, 1), (-34, 1462, .2)], [(22, 1494, .2), (32, 1478, 1), (34, 1462, .2)]], esp=1.)


def s198(q):
    from g_marcha_util import sombra
    W, H = 560, 760; lin = {}; k = {}; marcas = []
    if q == 'a':      # cerebelar, de frente
        p = paciente(NV); de_pe(p, .2); p.dobra('lombar', ('y', 7)); p.dobra('torax', ('y', 6), ('z', -6)); p.dobra('pescoco', ('y', -7)); p.dobra('cabeca', ('y', -4))
        membro(p, 'L', coxa=(.34, -.42, -1), perna=(.20, .02, -1), pe=(.42, -1, -.40)); membro(p, 'R', coxa=(-.30, .20, -1), perna=(-.26, .50, -1), pe=(-.42, -1, -.62)); membro(p, 'L', braco=(.66, -.22, -.80), antebraco=(.62, -.62, -.22)); membro(p, 'R', braco=(-.80, .02, -.62), antebraco=(-.52, -.70, .30))
        for l, s in (('L', 1), ('R', -1)): e = un(p.junta('mao.' + l) - p.junta('antebraco.' + l)); mao(p, l, e, un((0, -.15, -1))); dedos(p, l, {'indicador': (2, 8, 6), 'medio': (4, 10, 6), 'anelar': (6, 12, 6), 'minimo': (4, 10, 6)}, (2, 4, 4, -10), abre=-6)
        chao(p); marcas = [(-300, 420, 14, 'R'), (250, 560, -20, 'L'), (-120, 900, 24, 'R'), (395, 1130, -8, 'L'), (-395, 1330, -14, 'R')]; S = cena_(W, H, (10, 0, 790), 0, 17, 1420); ele(S, p, ('camiseta', 'short'), oculos=True)
    elif q == 'b':      # talonante, de lado
        p = mulher(NV); de_pe(p, .16); p.dobra('lombar', ('x', 5)); p.dobra('torax', ('x', 7)); p.dobra('pescoco', ('x', 22)); p.dobra('cabeca', ('x', 20)); membro(p, 'L', coxa=(.10, .12, -1), perna=(.05, .20, -1), pe=(.14, -1, -.40)); membro(p, 'R', coxa=(-.12, -.66, -1), perna=(-.10, -.56, -1), pe=(-.14, -1, .16))
        membro(p, 'L', braco=(.30, -.34, -1), antebraco=(.12, -.72, -1)); membro(p, 'R', braco=(-.34, .34, -1), antebraco=(-.20, .02, -1)); [(mao(p, l, (0, -.25 if l == 'R' else -.75, -1), (-s * .92, .30, 0)), dedos(p, l, {'indicador': (-4, 6, 4), 'medio': (0, 10, 6), 'anelar': (4, 14, 8), 'minimo': (8, 18, 10)}, (2, 3, 5, 0), abre=3)) for l, s in (('L', 1), ('R', -1))]; chao(p); S = cena_(W, H, (0, -170, 800), -74, 6, 1420); ela(S, p, ('regata', 'legging'))
    elif q == 'c':      # em tesoura, de frente
        p = paciente(NV); de_pe(p, .2); p.dobra('lombar', ('x', 6), ('y', -4)); p.dobra('torax', ('x', 5), ('y', -3)); p.dobra('pescoco', ('y', 5)); membro(p, 'L', coxa=(-.24, -.36, -1), perna=(-.25, .22, -1), pe=(-.34, -.86, -.80)); membro(p, 'R', coxa=(.20, -.02, -1), perna=(.24, .30, -1), pe=(.30, -.86, -.86))
        for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .46, -.04, -1), antebraco=(s * .42, -.62, -.86)); mao(p, l, (s * .34, -.62, -.72), (-s * .70, .20, -.60)); dedos(p, l, {'indicador': (10, 16, 8), 'medio': (14, 20, 10), 'anelar': (18, 24, 12), 'minimo': (20, 26, 12)}, (8, 8, 8, -4), abre=-2)
        chao(p); S = cena_(W, H, (0, 0, 800), 0, 8, 1420); ele(S, p, ('camiseta', 'short'), oculos=True)
    elif q == 'd':      # antálgica, de lado e um pouco de frente: a mão no quadril que dói
        p = mulher(NV); k['mais'] = dor(p, .85); [EX.palpebra(p, l, fecha=.38, sobe=.4, dobra=11) for l in 'LR']; de_pe(p, .16); p.dobra('lombar', ('x', 6), ('y', -7)); p.dobra('torax', ('x', 4), ('y', -4)); p.dobra('pescoco', ('x', 6), ('y', 6)); p.dobra('cabeca', ('x', 5))
        membro(p, 'R', coxa=(-.02, .07, -1), perna=(.0, .17, -1), pe=(-.12, -1, -.40)); membro(p, 'L', coxa=(.0, -.30, -1), perna=(.02, .10, -1), pe=(.14, -1, -.30)); membro(p, 'L', braco=(.34, -.10, -1), antebraco=(.16, -.56, -1)); mao(p, 'L', (.02, -.50, -1), (-.95, .12, 0)); dedos(p, 'L', {'indicador': (0, 8, 5), 'medio': (3, 12, 7), 'anelar': (7, 16, 9), 'minimo': (11, 20, 11)}, (2, 3, 5, 0), abre=3); chao(p); h = p.junta('coxa.R'); a, n = pele_perto(p, 'pelve', p.a0[np.argmin(np.linalg.norm(p.a0 - G([-168, 6, 905.]), axis=1))].astype(float), (-1, -.1, .1)); print('quadril', a.round(), n.round(2), 'falta', toca(p, 'R', a, un((-1, -.05, .25)), un((.10, -.86, -.50)), un((-.72, .62, .10)), folga=15, flex=(14, 18, 10), polegar=(6, 8, 6, -10), abre=2)); S = cena_(W, H, (0, -60, 800), -48, 6, 1420); ela(S, p, ('regata', 'legging'), **k)
    else:      # vestibular, vista de cima: a estrela de passos
        W, H = 760, 760; p = paciente(NV); lin = {l: EX.palpebra(p, l, fecha=1., sobe=.34, dobra=9.) for l in 'LR'}; de_pe(p, .16); fr = un((.42, -.9, 0)); em_pe(p, (330, -560), (fr[0], fr[1]), passo=.10)
        for l, s in (('L', 1), ('R', -1)): D = dir_((fr[0], fr[1])); braco_(p, l, D, (s * .34, -.16, -1), (s * .20, -.62, -1), (s * .10, -.62, -1), (-s * .92, .1, .1), 14, (6, 8, 8, 0))
        chao(p); S = cena_(W, H, (0, 0, 130), 0, 62, 2700); T0 = np.degrees(np.arctan2(fr[0], -fr[1]))
        for i in range(5):
            a = T0 + 36 * i; ra = np.radians(a); f = G([np.sin(ra), -np.cos(ra)]); lt = G([-f[1], f[0]])
            for j, t in enumerate(np.linspace(-1010, 1010, 8)):
                c = f * t + lt * (62 if j % 2 else -62)
                if np.hypot(*c) < 250 or np.hypot(*(c - G([330, -560]))) < 260: continue
                marcas.append((c[0], c[1], a, 'L' if j % 2 else 'R'))
        ele(S, p, ('camiseta', 'calca'), oculos=False)
    S.pinta(luz=LZ_, amostras=16); [EX.olho_fechado(S, p, l, v) for l, v in lin.items()]
    if q == 'e': chao_som(S, [p], forca=.16)
    else: sombra(S, [(p.junta('pe.' + l) + p.junta('artelhos.' + l, True)) / 2 for l in 'LR' if p.junta('artelhos.' + l, True)[2] < 60])
    if marcas: pegadas(S, marcas)
    S.salva('i198' + q, reduz=int(W * ESC)); anota('i198' + q, calc=p.junta('pe.R') + G([0, 0, -60]), olho=p.ponto('cabeca', G([0, -130, 1560.])), quadril=p.junta('coxa.R'), pes=p.junta('pe.L') * .5 + p.junta('pe.R') * .5)


for _q in 'ab': globals()['s195' + _q] = (lambda q: lambda: s195(q))(_q)
for _q in 'cd': globals()['s195' + _q] = (lambda q: lambda: rosto195(q))(_q)
for _q in 'abcde': globals()['s198' + _q] = (lambda q: lambda: s198(q))(_q)
if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
