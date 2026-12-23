"""Mapas do tronco: tórax, coração, abdome, linfonodos, pulsos e temperatura."""
import math

from corpo import *  # noqa: F403
from tracos import *  # noqa: F403

VE = '#17724A'
OURO = '#7A5600'


def ficha(x, y, w, h, n, t, d, cor=PET, f=CREME, tt=17, td=14.3, ct=PET):
    """Cartão da legenda: número, nome e uma linha ou duas."""
    ls = d if isinstance(d, (list, tuple)) else ([d] if d else [])
    alto = 17 + len(ls) * (td + 3.4) + (3 if ls else 0)
    y0 = y + (h - alto) / 2 + 13.5
    o = ret(x, y, w, h, f, None, r=10)
    if n is not None:
        o += num(x + 25, round(y0 - 6, 1), n, cor, PET if cor == AMAR else BRANCO, 14.5, 17)
    dx = 49 if n is not None else 16
    o += txt(x + dx, round(y0, 1), t, tt, ct, 900, 'start')
    if ls:
        o += txt(x + dx, round(y0 + td + 7, 1), ls, td, CINZA, 600, 'start')
    return o


def quadro(x, y, w, h, miolo, f=CREME):
    """Janela de cantos redondos que recorta o corpo."""
    return ret(x, y, w, h, f, None, r=12) + recorte(x, y, w, h, 12, miolo)


def lados(x, y, w, esc=14):
    return txt(x + 12, y, 'direita do paciente', esc, CINZA, 800, 'start') + txt(x + w - 12, y, 'esquerda', esc, CINZA, 800, 'end')


class Tronco:
    """Tronco posto na página: `p(x, y)` leva a medida do corpo para a da figura."""

    def __init__(self, x, y, s):
        self.x, self.y, self.s = x, y, s

    def p(self, x, y):
        return round(self.x + self.s * x, 1), round(self.y + self.s * y, 1)

    def corpo(self, miolo):
        return poe(self.x, self.y, self.s, miolo)

    def lin(self, x1, y1, x2, y2, cor=PET, e=2.5, tr=None):
        return lin(*self.p(x1, y1), *self.p(x2, y2), cor, e, tr)

    def num(self, x, y, n, cor=PET, r=14.5, t=17):
        a, b = self.p(x, y)
        return cir(a, b, r + 2.5, BRANCO, None) + num(a, b, n, cor, PET if cor == AMAR else BRANCO, r, t)


# ------------------------------------------------------- 17: os cinco focos
@fig('ausculta-cardiaca-1', 680, 372)
def _():
    T = Tronco(186, -34, 1.72)
    m = T.corpo(tronco(ossos=False, umbigo=False) + coracao(op=.55) + esqueleto(.92))
    m += T.lin(LHC, 44, LHC, 240, PET, 2.6, '7 6')
    f = [(-18, espaco(2, 18), CORALE), (18, espaco(2, 18), AZUL), (19, costela(4, 19), CORALE), (13, 143, AMAR), (LHC, espaco(5, LHC), VE)]
    m += ''.join(T.num(x, y, k, c) for k, (x, y, c) in enumerate(f, 1))
    m += txt(T.p(LHC, 0)[0] - 9, 348, ['linha', 'hemiclavicular'], 14.3, PET, 800, 'end')
    o = quadro(0, 0, 372, 372, m)
    d = [('Aórtico', '2º espaço, à direita do esterno'), ('Pulmonar', '2º espaço, à esquerda'), ('Aórtico acessório', '3º a 4º espaço, à esquerda'), ('Tricúspide', 'base do xifoide, à esquerda'), ('Mitral', '5º espaço, em cima do ictus')]
    return o + ''.join(ficha(384, k * 75, 296, 72, k + 1, t, s, f[k][2]) for k, (t, s) in enumerate(d))


# ------------------------------------------------- 16: a ponta que mudou
@fig('inspecao-e-palpacao-do-precordio-1', 680, 382)
def _():
    o = ''
    for k, (t, c, gr, ix, iy, d) in enumerate((('Coração normal', VE, False, LHC, espaco(5, LHC), ['5º espaço,', 'na linha']), ('Ventrículo esquerdo dilatado', CORALE, True, 75, 163, ['desceu e', 'saiu da linha']))):
        x = k * 346
        T = Tronco(x + 160, 4, 1.55)
        m = T.corpo(tronco(ossos=False, umbigo=False, mamilos=False) + coracao(gr) + esqueleto(.62))
        m += T.lin(LHC, 44, LHC, 250, PET, 2.8, '7 6')
        a, b = T.p(ix, iy)
        m += cir(a, b, 21, 'none', c, 3.4) + cir(a, b, 12, c, BRANCO, 3)
        m += txt(x + 12, 368, 'linha hemiclavicular', 14, PET, 800, 'start') + lin(x + 154, 363, T.p(LHC, 0)[0] - 5, 352, PET, 2)
        o += quadro(x, 0, 334, 382, m)
        o += ret(x, 0, 334, 38, c, None, r=12) + ret(x, 20, 334, 18, c, None, r=0) + txt(x + 167, 26, t, 17.5, BRANCO, 900)
        o += ret(x + 220, 282, 104, 50, BRANCO, c, 2.4, r=9) + txt(x + 272, 303, d, 15, c, 900)
        o += lin(a + 4, b + 23, x + 272, 281, c, 2.4)
    return o


# --------------------------------------------------- 20: linhas e pulmões
@fig('inspecao-do-torax-1', 680, 462)
def _():
    o = ''
    pul = lambda d: cam(d, AZUL, 1.8, '#A9C0F2', op=.78)
    for k in (0, 1):
        x = k * 346
        T = Tronco(x + 167, 26, 1.42)
        if k == 0:
            m = T.corpo(tronco(ossos=False, umbigo=False, mamilos=False) + pul(PULMAO_D) + pul(PULMAO_E) + esqueleto(.6))
            m += T.lin(0, 34, 0, 236, PET, 3, '8 6') + T.lin(-LHC, 34, -LHC, 236, PET, 3, '8 6') + T.lin(-82, 84, -82, 236, PET, 3, '8 6')
            m += T.num(0, 222, 1) + T.num(-LHC, 222, 2) + T.num(-82, 222, 3)
            a, b = T.p(33, 37)
            m += seta(a + 34, b - 27, a + 8, b - 4, CORALE, 3.2, 12) + txt(324, 25, ['3 cm acima', 'da clavícula'], 14.6, CORALE, 800, 'end')
            a, b = T.p(48, 153)
            m += seta(a + 34, b + 44, a + 4, b + 7, CORALE, 3.2, 12) + txt(x + 324, b + 60, ['6ª costela'], 14.6, CORALE, 800, 'end')
        else:
            m = T.corpo(costas(ossos=False) + espelho(pul(PULMAO_C)) + costas_ossos(.72))
            m += T.lin(0, 34, 0, 262, PET, 3, '8 6') + T.lin(-39, 60, -39, 262, PET, 3, '8 6')
            m += T.num(0, 248, 4) + T.num(-39, 248, 5)
            m += T.lin(8, 223, 84, 223, AZUL, 2.6, '5 5') + T.lin(8, 193, 88, 193, CORALE, 3)
            a, b = T.p(48, 193)
            m += txt(a + 2, b - 9, '10ª vértebra', 14.6, CORALE, 900) + txt(a + 2, b + 37, 'inspirando', 14, AZUL, 800)
        o += quadro(x, 0, 334, 392, m) + txt(x + 14, 26, ('Frente', 'Costas')[k], 17.5, PET, 900, 'start')
    for k, (t, x, y) in enumerate((('medioesternal', 6, 416), ('hemiclavicular', 170, 416), ('axilar anterior', 6, 446), ('vertebral', 352, 416), ('escapular', 516, 416)), 1):
        o += num(x + 14, y, k, PET, BRANCO, 13, 16) + txt(x + 34, y + 5.5, t, 15.5, PET, 800, 'start')
    return o


# ------------------------------------------------------ 21: a escada
@fig('palpacao-do-torax-1', 680, 372)
def _():
    T = Tronco(186, -32, 1.62)
    m = T.corpo(costas())
    pts = [(-29, 58), (29, 58), (-19, 106), (19, 106), (-42, 168), (42, 168), (-46, 204), (46, 204)]
    for a, b in zip(range(7), range(1, 8)):
        (x1, y1), (x2, y2) = T.p(*pts[a]), T.p(*pts[b])
        c = CORAL if a % 2 == 0 else PET2
        n = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        m += seta(round(x1 + ux * 18, 1), round(y1 + uy * 18, 1), round(x2 - ux * 18, 1), round(y2 - uy * 18, 1), c, 4 if a % 2 == 0 else 2.6, 11, None if a % 2 == 0 else '6 5')
    m += ''.join(T.num(x, y, k, CORALE if k % 2 else PET) for k, (x, y) in enumerate(pts, 1))
    o = quadro(0, 0, 372, 372, m)
    o += ret(384, 0, 296, 118, CORALC, None, r=10) + seta(402, 34, 446, 34, CORAL, 4.5, 13) + txt(458, 40, 'primeiro, compare', 17.5, CORALE, 900, 'start') + txt(402, 68, ['1 com 2, 3 com 4: o mesmo ponto,', 'do outro lado, com a mesma força'], 14.6, PET, 700, 'start')
    o += ret(384, 127, 296, 118, PETCC, None, r=10) + seta(402, 161, 446, 161, PET2, 3, 12, '6 5') + txt(458, 167, 'depois, desça', 17.5, PET, 900, 'start') + txt(402, 195, ['do ápice para as bases,', 'um degrau de cada vez'], 14.6, PET, 700, 'start')
    o += ret(384, 254, 296, 118, CREME, None, r=10) + txt(402, 288, 'A mesma escada', 17.5, PET, 900, 'start') + txt(402, 314, ['serve para o frêmito,', 'a percussão e a ausculta'], 14.6, PET, 700, 'start')
    return o


# ----------------------------------------------- 22: o mapa da percussão
CORAREA = 'M10 98 C30 99 47 116 50 139 C38 148 22 147 10 139 Z'
FIGAREA = 'M-87 160 C-72 142 -42 134 -6 139 L-4 148 C-22 158 -50 184 -84 216 C-88 196 -88 176 -87 160 Z'
TRAUBE = 'M22 156 C40 149 64 150 84 162 C86 182 85 198 84 216 C66 198 44 176 22 156 Z'


@fig('percussao-do-torax-1', 680, 372)
def _():
    T = Tronco(186, -28, 1.62)
    m = T.corpo(tronco(ossos=False, umbigo=False, mamilos=False) + cam(PULMAO_D, VE, 1.6, '#BFE9D2') + cam(PULMAO_E, VE, 1.6, '#BFE9D2')
                + cam(FIGAREA, '#7B3325', 1.6, '#A95B45') + cam(TRAUBE, OURO, 1.6, AMAR) + cam(CORAREA, '#A8372B', 1.6, '#F19A90') + esqueleto(.45))
    m += T.num(-44, 92, 1, VE) + T.num(46, 84, 1, VE) + T.num(29, 124, 2, CORALE) + T.num(-54, 174, 3, '#7B3325') + T.num(66, 180, 4, AMAR)
    o = quadro(0, 0, 372, 372, m) + lados(0, 360, 372)
    d = [('Claro', ['pulmão: dos dois lados,', 'até acima das clavículas'], VE), ('Submaciço', ['coração: à esquerda,', 'da 4ª à 6ª costela'], CORALE), ('Maciço', ['fígado: à direita,', 'do 5º ou 6º espaço para baixo'], '#7B3325'), ('Timpânico', ['estômago: à esquerda,', 'no espaço de Traube'], AMAR)]
    return o + ''.join(ficha(384, k * 94, 296, 90, k + 1, t, s, c) for k, (t, s, c) in enumerate(d))


# ------------------------------------------------- 24: as nove regiões
@fig('inspecao-e-ausculta-do-abdome-1', 680, 430)
def _():
    T = Tronco(340, -224, 1.86)
    m = T.corpo(tronco(ossos=False, mamilos=False, bracos=False))
    cs = [['#F6C6BD', '#FCE3A6', '#C7D7F7'], ['#FBDDD7', '#FFF3CF', '#E0E9FC'], ['#F6C6BD', '#FCE3A6', '#C7D7F7']]
    X, Y = (-96, -38, 38, 96), (146, 212, 286, 346)
    reg = ''.join(ret(X[j], Y[i], X[j + 1] - X[j], Y[i + 1] - Y[i], cs[i][j], None, r=0) for i in range(3) for j in range(3))
    forma = 'M0 146 L6 146 C22 158 36 170 52 184 L88 150 C85 176 80 200 79 222 C78 244 86 268 91 296 C94 314 95 330 95 348 L0 348 Z'
    clip = '<defs><clipPath id="abd"><path d="M0 142 L62 150 L89 146 C85 176 80 200 79 222 C78 244 86 268 91 296 C93 312 60 340 0 344 C-60 340 -93 312 -91 296 C-86 268 -78 244 -79 222 C-80 200 -85 176 -89 146 L-62 150 Z"/></clipPath></defs>'
    m += clip + T.corpo(f'<g clip-path="url(#abd)" opacity=".86">{reg}</g>' + esqueleto(.95) + eli(0, 246, 3.6, 5.4, '#C98F78', None))
    for y in Y[1:3]:
        m += T.lin(-84, y, 84, y, PET, 2.8, '8 6')
    for x in X[1:3]:
        m += T.lin(x, 160 if abs(x) else 150, x, 330, PET, 2.8, '8 6')
    o = quadro(0, 0, 680, 430, m)
    pos = {1: (-62, 194), 2: (0, 184), 3: (62, 194), 4: (-58, 246), 5: (0, 264), 6: (58, 246), 7: (-60, 304), 8: (0, 308), 9: (60, 304)}
    for n, (x, y) in pos.items():
        o += T.num(x, y, n, PET)
    lado = [(1, 'Hipocôndrio direito', ['fígado', 'e vesícula']), (4, 'Flanco direito', ['cólon ascendente', 'e rim']), (7, 'Fossa ilíaca direita', ['ceco e apêndice'])]
    outro = [(3, 'Hipocôndrio esquerdo', ['baço e fundo', 'do estômago']), (6, 'Flanco esquerdo', ['cólon descendente', 'e rim']), (9, 'Fossa ilíaca esquerda', ['sigmoide'])]
    for lista, x, a, b in ((lado, 152, 'end', 160), (outro, 528, 'start', 520)):
        for (n, t, d), y in zip(lista, (112, 226, 340)):
            p1 = t.split(' ')
            linhas = [p1[0], p1[1]] if len(p1) == 2 else [' '.join(p1[:2]), p1[2]]
            o += txt(x, y - 8, linhas, 16.5, PET, 900, a) + txt(x, y + 30, d, 14.4, CINZA, 700, a)
            q = T.p(*pos[n])
            o += lin(b, y, q[0] + (-18 if a == 'end' else 18), q[1], PET2, 2)
    for n, t, y in ((2, 'epigástrio', 203), (5, 'mesogástrio', 283 - 2), (8, 'hipogástrio', 326)):
        o += txt(340, T.p(0, y)[1], t, 15.5, PET, 900)
    o += lados(0, 24, 680, 15)
    return o


# ------------------------------------------------- 25: medir o fígado
@fig('percussao-do-abdome-1', 680, 384)
def _():
    T = Tronco(196, -118, 1.75)
    m = T.corpo(tronco(ossos=False, mamilos=False) + cam(FIGADO, '#7B3325', 1.6, '#B4634C') + esqueleto(.62) + eli(0, 246, 3.6, 5.4, '#C98F78', None))
    m += T.lin(-LHC, 74, -LHC, 280, PET, 2.8, '8 6')
    c, b = 146, 191
    m += cir(*T.p(-LHC, c), 11, AMAR, PET, 3) + cir(*T.p(-LHC, b), 11, CORAL, PET, 3)
    xb = -101
    m += T.lin(xb, c, -LHC - 7, c, PET, 2.2, '4 4') + T.lin(xb, b, -LHC - 7, b, PET, 2.2, '4 4')
    o = quadro(0, 0, 392, 384, m)
    X = T.p(xb, 0)[0]
    o += seta(X, T.p(0, 170)[1], X, T.p(0, c)[1] + 1, PET, 4, 12) + seta(X, T.p(0, 167)[1], X, T.p(0, b)[1] - 1, PET, 4, 12)
    o += ret(404, 0, 276, 118, AMARC, None, r=10) + cir(430, 32, 11, AMAR, PET, 3) + txt(452, 38, 'Em cima: percuta', 17.5, PET, 900, 'start') + txt(420, 68, ['desça pelo tórax até o claro', 'virar surdo: 5º ou 6º espaço'], 14.8, PET, 700, 'start')
    o += ret(404, 128, 276, 118, CORALC, None, r=10) + cir(430, 160, 11, CORAL, PET, 3) + txt(452, 166, 'Embaixo: palpe', 17.5, PET, 900, 'start') + txt(420, 196, ['a borda desce na inspiração', 'e encontra a sua mão'], 14.8, PET, 700, 'start')
    o += ret(404, 256, 276, 128, PET, None, r=10) + txt(420, 288, 'A distância: hepatimetria', 17.5, AMAR, 900, 'start') + txt(420, 318, ['6 a 12 cm, na hemiclavicular', '4 a 8 cm, na linha do esterno'], 15.4, BRANCO, 800, 'start') + txt(420, 366, 'É estimativa, e não prova.', 14.4, '#CFE0E3', 700, 'start')
    o += seta(402, 60, T.p(-LHC, c)[0] + 20, T.p(0, c)[1] - 1, AMAR, 0.01, 0.01) if False else ''
    return o


# --------------------------------------------- 26: de baixo para cima
def mao_plana(cor='#F3D9C6', borda=LINHA):
    """Mão espalmada vista de cima, dedos para cima, na medida do tronco."""
    o = cam('M-11 34 L-11 8 L11 8 L11 34 Z', None, 0, cor)
    for x, h in ((-9, 12), (-3, 7), (3, 6), (9, 10)):
        o += cam(f'M{x} 12 V{h - 14}', borda, 7) + cam(f'M{x} 12 V{h - 14}', cor, 5.2)
    return o + cam('M-11 26 C-20 22 -21 14 -18 8', borda, 7) + cam('M-11 26 C-20 22 -21 14 -18 8', cor, 5.2) + cam('M-11.5 10 V38 H11.5 V10', borda, 1.2, cor)


@fig('palpacao-do-abdome-1', 680, 400)
def _():
    T = Tronco(196, -246, 1.86)
    grande = 'M-87 170 C-60 172 -20 168 34 160 C38 180 10 210 -16 226 C-40 240 -62 262 -78 270 C-80 240 -82 200 -87 170 Z'
    m = T.corpo(tronco(ossos=False, mamilos=False, bracos=False) + cam(grande, CORALE, 2, '#E7A79A', tr='5 4', op=.75) + cam(FIGADO, '#7B3325', 1.6, '#B4634C') + esqueleto(.7) + eli(0, 246, 3.6, 5.4, '#C98F78', None))
    x = -50
    for y in (308, 280, 252, 224):
        m += T.lin(x - 8, y, x + 8, y, PET, 3)
    a, b = T.p(x, 306)
    m += seta(a, b, a, T.p(0, 208)[1], PET, 5.5, 16)
    m += poe(*T.p(-24, 300), 1.25 * 1.86, mao_plana(), gira=-24)
    m += cir(a, b, 9, AMAR, PET, 3)
    o = quadro(0, 0, 392, 400, m)
    px, py = T.p(34, 156)
    o += txt(300, 90, ['fígado', 'normal'], 15.5, '#7B3325', 900, 'start') + lin(296, 88, 256, 70, '#7B3325', 2.2)
    o += txt(300, 168, ['fígado', 'enorme'], 15.5, CORALE, 900, 'start') + lin(296, 166, 214, 150, CORALE, 2.2)
    d = [('Comece bem embaixo', ['na fossa ilíaca direita,', 'e não colado nas costelas'], AMARC), ('Suba 1 a 2 cm', ['a cada respiração.', 'Na expiração, ajuste a mão'], PETCC), ('Espere a borda', ['na inspiração, ela desce.', 'Aprofunde e vá ao encontro'], '#E8F8EF')]
    for k, (t, s, f) in enumerate(d):
        o += ficha(404, k * 101, 276, 93, k + 1, t, s, PET, f)
    o += ret(404, 303, 276, 97, CORALC, None, r=10) + txt(420, 332, 'Por que tão baixo?', 17, CORALE, 900, 'start') + txt(420, 356, ['Quem começa em cima já pode estar', 'sobre o fígado, e nada sente.'], 14.3, PET, 700, 'start')
    return o


# ------------------------------------------ 27: os endereços dos sinais
@fig('abdome-agudo-e-sinais-peritoneais-1', 680, 400)
def _():
    T = Tronco(196, -246, 1.86)
    m = T.corpo(tronco(ossos=False, mamilos=False, bracos=False) + cam(FIGADO, '#7B3325', 1.4, '#D79C89', op=.55) + eli(-40, 183, 7.5, 13, '#7FB46A', None, g=18)
                + cam('M-52 262 C-62 276 -56 296 -44 296 C-36 292 -38 280 -44 278', '#C98F78', 7) + cam('M-46 298 C-46 308 -40 312 -34 310', '#C0504A', 5) + esqueleto(.75) + eli(0, 246, 3.8, 5.6, '#A66C54', None))
    U, E = (0, 246), (-71, 291)
    mc = (E[0] + (U[0] - E[0]) / 3, E[1] + (U[1] - E[1]) / 3)
    m += T.lin(*U, *E, PET, 3, '7 6') + cir(*T.p(*E), 9, OSSO, PET, 3) + cir(*T.p(71, 291), 9, OSSO, PET, 3)
    x1, y1 = T.p(50, 288)
    x2, y2 = T.p(mc[0], mc[1])
    m += curva(f'M{x1} {y1 + 20} C{x1 - 40} {y1 + 62} {x2 + 60} {y1 + 62} {x2 + 9} {y2 + 25}', x2 + 5, y2 + 21, 232, CORAL, 5, 15)
    o = quadro(0, 0, 392, 400, m)
    o += T.num(-42, 184, 1, VE) + T.num(*mc, 2, CORALE) + T.num(50, 288, 3, AZUL)
    o += txt(T.p(0, 246)[0] + 14, T.p(0, 246)[1] - 4, 'umbigo', 14.3, PET, 800, 'start')
    o += txt(196, 392, 'a dor responde do outro lado', 14.4, CORALE, 800)
    d = [('Murphy', ['aperte sob as costelas e peça', 'para inspirar: ele para no meio'], VE, 'vesícula'), ('McBurney', ['um terço da linha, do lado', 'do osso da bacia'], CORALE, 'apêndice'), ('Rovsing', ['aperte a esquerda:', 'dói na direita'], AZUL, 'apêndice')]
    for k, (t, s, c, q) in enumerate(d):
        o += ficha(404, k * 101, 276, 93, k + 1, t, s, c) + txt(668, k * 101 + 27, q, 14.4, c, 900, 'end')
    o += ret(404, 303, 276, 97, PETCC, None, r=10) + cir(428, 330, 9, OSSO, PET, 3) + txt(448, 336, 'Ponta do osso da bacia', 16, PET, 900, 'start') + txt(420, 362, ['é a espinha ilíaca: a linha vai', 'dela até o umbigo'], 14.3, CINZA, 700, 'start')
    return o
