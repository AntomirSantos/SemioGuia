"""Peças de corpo dos mapas anatômicos: tronco, cabeça, membros, mãos e pés.

Cada peça é desenhada em volta de (0, 0), na sua medida, e posta no lugar com `poe`.
O lado direito do paciente fica à esquerda da página, como no exame.
"""
import math

from tracos import *  # noqa: F403

SOMBRA, LINHA, RIB = '#D9AF92', '#C4957A', '#F8EADB'
ROUPA, ROUPA2 = '#CFE2E6', '#AECBD2'


def poe(x, y, s, miolo, gira=0, espelha=False):
    """Põe a peça em (x, y), na escala `s`, girada em graus e espelhada se preciso."""
    r = f' rotate({gira})' if gira else ''
    return f'<g transform="translate({x} {y}){r} scale({-s if espelha else s} {s})">{miolo}</g>'


def espelho(d):
    """Caminho e o seu espelho em torno de x = 0."""
    return d + f'<g transform="scale(-1 1)">{d}</g>'


# ------------------------------------------------------------------ tronco
TRONCO = ('M-.6 -6 L24 -6 C24 12 25 24 33 31 C46 40 64 42 82 48 C100 54 104 70 98 92 C92 112 90 128 88 146 '
          'C85 176 80 200 79 222 C78 244 86 268 91 296 C94 314 95 330 95 348 L-.6 348 Z')
BRACO = 'M80 47 C104 52 121 68 124 98 C127 130 129 160 128 204 L101 204 C101 172 98 146 90 118 C84 98 78 70 80 47 Z'

# altura em que cada costela (2 a 7) encosta no esterno, a barriga dela e a ponta de fora
COSTELAS = {2: (75, 6, -10), 3: (89, 8, -2), 4: (102, 12, 4), 5: (114, 18, 10), 6: (125, 27, 19), 7: (134, 38, 32)}
LHC = 48  # linha hemiclavicular


def costela(n, x):
    """Altura da costela `n` a `x` do meio (x entre 9 e 86)."""
    y0, b, f = COSTELAS[n]
    t = (x - 9) / 77
    return y0 + (4 * b - f) * t + (2 * f - 4 * b) * t * t


def espaco(n, x):
    """Altura do espaço intercostal `n`, entre a costela `n` e a seguinte."""
    return (costela(n, x) + costela(n + 1, x)) / 2


def esqueleto(op=1):
    """Clavículas, costelas, esterno e rebordo costal."""
    lado = ''
    for n in COSTELAS:
        lim = 80 if n == 2 else 86
        lado += linha([(x, costela(n, x)) for x in range(9, lim + 1, 4)], RIB, 7)
    lado += cam('M10 146 C22 158 36 170 52 184 C64 194 76 206 84 218', LINHA, 2.4, tr='1 0')
    lado += cam('M8 54 C26 60 40 46 58 45 C68 44 76 49 84 50', RIB, 8)
    est = cam('M-13 52 Q0 58 13 52 L10 76 L-10 76 Z', LINHA, 1.6, RIB) + cam('M-9 78 L9 78 L8 134 Q0 140 -8 134 Z', LINHA, 1.6, RIB) + cam('M-4 139 L4 139 L0 153 Z', LINHA, 1.6, RIB)
    return f'<g opacity="{op}">' + espelho(lado) + est + '</g>'


def tronco(ossos=True, bracos=True, umbigo=True, mamilos=True, cor=PELE):
    o = ''
    if bracos:
        o += espelho(cam(BRACO, None, 0, SOMBRA))
    o += espelho(cam(TRONCO, None, 0, cor))
    if ossos:
        o += esqueleto()
    if mamilos:
        o += espelho(cir(51, espaco(4, 51) + 1, 4.2, '#C98F78', None))
    if umbigo:
        o += eli(0, 246, 3.6, 5.4, '#C98F78', None)
    return o


def costas_ossos(op=1):
    """Costelas de trás, escápulas, coluna e crista ilíaca."""
    lado = ''
    for k in range(9):
        y = 66 + 15.5 * k
        lado += cam(f'M7 {y} C36 {y - 12} 62 {y + 2} {84 - max(0, k - 5) * 1.5:.1f} {y + 18}', RIB, 6.4)
    lado += cam('M26 72 L74 66 C78 72 76 80 70 86 L42 146 C38 148 34 146 33 140 Z', LINHA, 2, '#F1DCC8') + cam('M27 84 L76 68', LINHA, 3.4)
    lado += cam('M12 304 C34 280 62 278 86 292', RIB, 7)
    return f'<g opacity="{op}">' + espelho(lado) + ''.join(ret(-4.6, 17 + 15.5 * k, 9.2, 11, RIB, LINHA, 1.3, r=3) for k in range(19)) + '</g>'


def costas(ossos=True, bracos=True, cor=PELE):
    o = ''
    if bracos:
        o += espelho(cam(BRACO, None, 0, SOMBRA))
    o += espelho(cam(TRONCO, None, 0, cor))
    return o + (costas_ossos() if ossos else '')


# órgãos, na mesma medida do tronco
CORACAO = 'M-14 78 C-27 92 -29 118 -20 135 C0 146 30 150 47 146 C55 140 52 124 42 110 C34 98 28 86 22 76 Z'
CORACAO_G = 'M-14 78 C-28 92 -31 120 -22 138 C0 156 46 170 72 165 C82 156 74 132 56 112 C44 98 34 86 24 76 Z'
FIGADO = 'M-87 160 C-72 141 -42 134 -10 141 C14 143 34 147 45 153 C34 167 10 171 -10 175 C-34 183 -60 200 -84 214 C-88 196 -88 176 -87 160 Z'
PULMAO_D = 'M-12 62 C-14 44 -22 35 -32 35 C-46 38 -62 60 -76 92 C-84 120 -87 150 -86 184 C-72 172 -60 158 -48 152 C-34 146 -22 136 -12 128 Z'
PULMAO_E = 'M12 62 C14 44 22 35 32 35 C46 38 62 60 76 92 C84 120 87 150 86 184 C72 172 60 158 48 152 C40 148 34 146 30 142 C37 130 32 112 14 104 Z'
PULMAO_C = 'M9 58 C12 44 22 36 32 38 C50 46 70 66 80 100 C87 130 88 164 84 196 C60 189 30 188 9 192 Z'


def coracao(grande=False, op=1):
    v = cam('M-7 82 C-11 60 6 52 15 64', '#E08A80', 11) + cam('M10 84 C12 72 20 66 29 67', '#8FA9DC', 10)
    return f'<g opacity="{op}">' + v + cam(CORACAO_G if grande else CORACAO, '#A8372B', 1.6, '#E2695C') + '</g>'


# ------------------------------------------------------------------- cabeça
CABELO = '#5B4636'


def cabeca(cabelo=True, boca='reta', olhos=True, larg=1.0, pescoco=True, sobr=0, cor=PELE, nariz=True):
    """Cabeça de frente: rosto de 124 por 156, centro em (0, 0)."""
    o = ''
    if pescoco:
        o += cam('M-26 56 L-28 104 L28 104 L26 56 Z', None, 0, SOMBRA)
    lado = eli(63 * larg, 6, 9, 17, SOMBRA, None)
    o += espelho(lado)
    w = 62 * larg
    if cabelo:
        o += cam(f'M{-w - 5} -8 C{-w - 10} -96 {w + 10} -96 {w + 5} -8 Z', None, 0, CABELO)
    o += cam(f'M{-w} -14 C{-w} -92 {w} -92 {w} -14 C{w} 30 {w * .62} 78 0 78 C{-w * .62} 78 {-w} 30 {-w} -14 Z', None, 0, cor)
    if cabelo:
        o += cam(f'M{-w - 1} -16 C{-w + 6} -56 {-w * .3} -62 {w * .1} -58 C{w * .6} -54 {w - 4} -40 {w + 1} -16 C{w + 12} -98 {-w - 12} -98 {-w - 1} -16 Z', None, 0, CABELO)
    if olhos:
        for s in (-1, 1):
            o += eli(25 * s * larg, 0, 10.5, 6.6, BRANCO, None) + cir(25 * s * larg, 0, 5.2, CABELO, None)
            o += cam(f'M{13 * s * larg} {-13 - sobr} Q{25 * s * larg} {-20 - sobr} {38 * s * larg} {-13}', CABELO, 4)
    if nariz:
        o += cam('M2 4 L-7 27 Q-1 32 7 28', LINHA, 3)
    o += {'reta': cam('M-15 50 Q0 54 15 50', '#B5654F', 4), 'riso': cam('M-18 47 Q0 62 18 47', '#B5654F', 4), 'triste': cam('M-15 54 Q0 46 15 54', '#B5654F', 4), '': ''}[boca]
    return o


PERFIL = ('M-46 70 C-44 50 -50 40 -58 22 C-72 -14 -62 -74 -6 -80 C38 -84 60 -56 58 -24 C58 -18 60 -12 64 -4 L74 14 C76 19 72 22 66 22 '
          'C68 28 70 31 67 35 C70 39 69 44 65 46 C68 56 62 66 48 66 C38 67 28 66 20 72 L18 104 L-46 104 Z')
CABELO_P = 'M-52 40 C-82 -8 -72 -92 -4 -92 C40 -94 66 -66 60 -34 C46 -52 26 -56 10 -48 C4 -30 -2 -20 -8 -14 C-16 -22 -26 -14 -24 0 C-22 12 -18 18 -20 28 C-28 40 -42 44 -52 40 Z'


def perfil(cabelo=True, cor=PELE, olho=True):
    """Cabeça de lado, voltada para a direita, com a orelha em (-14, 6)."""
    o = cam(PERFIL, None, 0, cor)
    if cabelo:
        o += cam(CABELO_P, None, 0, CABELO)
    o += eli(-13, 6, 10, 16, SOMBRA, None) + cam('M-17 -2 C-10 -8 -5 0 -9 8 C-12 12 -14 14 -13 18', LINHA, 2.4)
    if olho:
        o += cam('M42 -4 Q50 -9 56 -4', CABELO, 3.4) + cam('M40 -15 Q50 -21 58 -15', CABELO, 3.6)
    o += cam('M52 47 L65 46', '#B5654F', 3)
    return o


# --------------------------------------------------------- corpo inteiro
def pessoa(roupa=True, cabelo=True, cor=PELE, rosto=True, c1=ROUPA, c2=ROUPA2, bracos=True, pernas=True, pesc=SOMBRA):
    """Corpo inteiro, de frente, com 100 de largura e 330 de altura; topo da cabeça em 0."""
    lado = ''
    if bracos:
        lado += cam('M20 62 C34 64 43 72 46 88 L56 148 L60 184 L50 186 L42 150 L33 104 Z', None, 0, cor) + eli(56, 192, 6.6, 10, cor, None)
    if pernas:
        lado += cam('M-1 176 L31 176 C32 210 30 236 27 258 C28 280 26 300 23 318 L9 318 C9 296 6 278 7 258 C4 232 2 204 -1 176 Z', None, 0, cor) + eli(18, 321, 13, 6.4, cor, None)
    o = espelho(lado) + cam('M-10 44 H10 V64 H-10 Z', None, 0, pesc)
    o += cam('M-20 61 Q0 68 20 61 C34 63 36 74 34 96 C31 126 28 136 31 172 L31 184 H-31 L-31 172 C-28 136 -31 126 -34 96 C-36 74 -34 63 -20 61 Z', None, 0, c1 if roupa else cor)
    if roupa:
        manga = cam('M20 61 C34 63 43 71 46 88 L49 108 L36 112 L32 96 Z', None, 0, c1) if bracos else ''
        o += espelho(manga + (cam('M-1 168 L31 168 C33 186 32 202 31 216 L3 216 Z', None, 0, c2) if pernas else ''))
    o += eli(0, 26, 19, 24, cor, None)
    if cabelo:
        o += cam('M-20 24 C-24 -10 24 -10 20 24 C17 8 8 5 -2 6 C-10 6 -17 12 -20 24 Z', None, 0, CABELO)
    if rosto:
        o += cir(-7, 27, 1.9, CABELO, None) + cir(7, 27, 1.9, CABELO, None) + cam('M-5 37 Q0 40 5 37', '#B5654F', 1.8)
    return o


# ------------------------------------------------- membros e pessoa de lado
def cone(p, q, r1, r2, cor):
    """Pedaço de membro que afina de `p` (raio r1) até `q` (raio r2)."""
    (x1, y1), (x2, y2) = p, q
    n = math.hypot(x2 - x1, y2 - y1) or 1
    a, b = (y2 - y1) / n, -(x2 - x1) / n
    d = (f'M{x1 + a * r1:.1f} {y1 + b * r1:.1f} L{x2 + a * r2:.1f} {y2 + b * r2:.1f} '
         f'L{x2 - a * r2:.1f} {y2 - b * r2:.1f} L{x1 - a * r1:.1f} {y1 - b * r1:.1f} Z')
    return cam(d, None, 0, cor) + cir(round(x1, 1), round(y1, 1), r1, cor, None) + cir(round(x2, 1), round(y2, 1), r2, cor, None)


def entre(p, q, t):
    return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t


PE = 'M-8.6 -8 C-10 0 -15 8 -10 13 C2 14 20 14 35 13 C41 12 39 5 32 2 C21 -1 13 -5 8.4 -10 Z'


def perna(q, j, t, ang=0, k=1, cor=PELE, short=ROUPA2, corpe=None, ate=.62):
    """Perna de lado: quadril, joelho, tornozelo e o giro do pé."""
    o = cone(j, t, 11.5 * k, 7.6 * k, corpe or cor) + poe(t[0], t[1], k, cam(PE, None, 0, corpe or cor), gira=ang)
    o += cone(q, j, 17 * k, 11.8 * k, cor)
    return o + (cone(q, entre(q, j, ate), 18 * k, 15.6 * k, short) if short else '')


def braco(o_, c, m, k=1, cor=PELE, manga='#BBD3D9', ate=.55):
    """Braço de lado: ombro, cotovelo e punho, com a mão no fim."""
    n = math.hypot(m[0] - c[0], m[1] - c[1]) or 1
    ux, uy = (m[0] - c[0]) / n, (m[1] - c[1]) / n
    ang = round(math.degrees(math.atan2(uy, ux)), 1)
    o = cone(c, m, 7.6 * k, 5.2 * k, cor) + poe(round(m[0] + ux * 9 * k, 1), round(m[1] + uy * 9 * k, 1), k, eli(0, 0, 11, 6.6, cor, None) + cam('M-6 -3 L4 -9', cor, 5), gira=ang)
    o += cone(o_, c, 9.6 * k, 7.8 * k, cor)
    return o + (cone(o_, entre(o_, c, ate), 10.8 * k, 9.6 * k, manga) if manga else '')


def de_lado(cab, omb, qua, p1, p2=None, b1=None, b2=None, k=1, c1=ROUPA, c2=ROUPA2, olho=True, cabelo=True, cor2=None, corpe=None, corpe2=None):
    """Pessoa de lado, voltada para a direita, montada pelas juntas.

    cab = (x, y, giro); p1/p2 = (joelho, tornozelo, giro do pé); b1/b2 = (cotovelo, punho).
    O lado de longe sai mais escuro.
    """
    longe = cor2 or SOMBRA
    o = ''
    if b2:
        o += braco(omb, b2[0], b2[1], k, longe, '#A3C2CA')
    if p2:
        o += perna(qua, p2[0], p2[1], p2[2], k, longe, '#93B7C0', corpe=corpe2)
    o += poe(cab[0], cab[1], round(.3 * k, 3), perfil(cabelo=cabelo, olho=olho), gira=cab[2])
    o += cone(omb, qua, 21 * k, 18.5 * k, c1)
    o += perna(qua, p1[0], p1[1], p1[2], k, PELE, c2, corpe=corpe)
    if b1:
        o += braco(omb, b1[0], b1[1], k)
    return o


def pe_lado(cor=PELE, arco=9, borda=LINHA):
    """Perna e pé de lado, dedos para a direita; sola em y = 12, tornozelo perto de (0, -50)."""
    d = ('M-36 -230 C-50 -190 -46 -140 -27 -96 C-20 -74 -20 -56 -25 -42 C-38 -26 -43 -4 -32 8 C-24 14 -8 13 0 11 '
         f'C16 {11 - arco} 44 {11 - arco} 62 11 C84 14 112 14 122 6 C131 -5 122 -16 108 -20 C84 -28 52 -44 36 -62 C27 -78 27 -96 31 -112 C40 -150 42 -190 37 -230 Z')
    o = cam(d, borda, 2.2, cor)
    return o + cam('M104 -6 C108 -12 116 -13 121 -9', borda, 2)


def mao(cor=PELE, borda=LINHA, unhas=False, polegar=True, dedos=(0, 1, 2, 3)):
    """Mão aberta, dedos para cima, polegar à esquerda, punho em (0, 0)."""
    pts = [((-19, -58), (-27, -114)), ((-6, -62), (-8, -126)), ((8, -61), (13, -118)), ((20, -55), (32, -98))]
    pal = 'M-25 6 C-28 -20 -32 -44 -28 -62 C-14 -72 14 -72 28 -58 C33 -40 28 -18 24 6 Z'
    o = ''
    for c, d in ((borda, 3.4), (cor, 0)):
        for i in dedos:
            (x1, y1), (x2, y2) = pts[i]
            o += lin(x1, y1, x2, y2, c, 14.5 + d)
        if polegar:
            o += lin(-18, -20, -52, -66, c, 16 + d)
        o += cam(pal, c if d else None, d, c)
    if unhas:
        for i in dedos:
            (x1, y1), (x2, y2) = pts[i]
            o += poe(x2, y2 - 1, 1, eli(0, 0, 4.4, 6, '#F8E6DB', borda, 1.2), gira=round(math.degrees(math.atan2(x2 - x1, -(y2 - y1))), 1))
    return o
