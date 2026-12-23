"""Braços, pernas e juntas: pressão, pulso, vasos e articulações."""
import math

from corpo import *  # noqa: F403
from mapas import OURO, VE, ficha, quadro
from tracos import *  # noqa: F403


def relogio(x, y, r, t, cor=PET):
    """Relógio pequeno com o tempo escrito ao lado."""
    return cir(x, y, r, BRANCO, cor, 2.6) + lin(x, y, x, y - r * .62, cor, 2.4) + lin(x, y, x + r * .5, y, cor, 2.4) + txt(x + r + 8, y + 6, t, 17, cor, 900, 'start')


def titulo(x, w, t, c, y=0, h=40):
    return ret(x, y, w, h, c, None, r=12) + ret(x, y + 18, w, h - 18, c, None, r=0) + txt(x + w / 2, y + h / 2 + 6.5, t, 18, BRANCO, 900)


# --------------------------------------------- 5: a cena certa da medida
@fig('pressao-arterial-1', 680, 400)
def _():
    k = 1.24
    omb, qua = (112, 152), (122, 268)
    cot, mao_ = (196, 220), (292, 216)
    m = ret(78, 128, 12, 180, PET2, None, r=5) + ret(78, 292, 136, 13, PET2, None, r=5) + ret(86, 300, 9, 84, PET2, None, r=3) + ret(196, 300, 9, 84, PET2, None, r=3)
    m += lin(0, 384, 372, 384, PETC, 5)
    m += ret(334, 238, 11, 146, '#B98B63', None, r=3)
    m += de_lado((120, 82, 0), omb, qua, ((232, 270), (236, 362), 0), ((244, 268), (262, 362), 0), k=k)
    m += ret(170, 230, 210, 12, '#C99F78', None, r=4)
    m += braco(omb, cot, mao_, k)
    a, b = entre(omb, cot, .5), entre(omb, cot, .82)
    m += cone(a, b, 15.5, 14.5, PET) + cam(f'M{b[0] + 4:.0f} {b[1] - 14:.0f} C222 160 262 150 286 176', PET, 3.4) + cir(292, 188, 15, BRANCO, PET, 3.4) + lin(292, 188, 300, 180, CORAL, 2.6)
    m += cir(208, 207, 9.5, AMAR, PET, 3) + cam('M212 200 C240 150 250 120 246 74', PET2, 3.6)
    m += lin(14, 191, 358, 191, CORALE, 2.6, '7 6') + cam('M100 188 C92 180 98 170 107 176 C116 170 122 180 114 188 L107 196 Z', None, 0, CORAL)
    m += ret(212, 96 - 60, 150, 30, BRANCO, None, r=8) + txt(287, 56, 'altura do coração', 15, CORALE, 900) + lin(330, 67, 330, 187, CORALE, 2)
    m += cir(284, 239, 16, BRANCO, None) + num(284, 239, 1, PET, BRANCO, 13.5, 16)
    m += cir(150, 222, 16, BRANCO, None) + num(150, 222, 2, PET, BRANCO, 13.5, 16)
    m += cir(236, 192, 16, BRANCO, None) + num(236, 192, 3, PET, BRANCO, 13.5, 16)
    o = quadro(0, 0, 372, 400, m)
    d = [('Braço apoiado', ['palma para cima,', 'sem esforço nenhum']), ('Manguito certo', ['na altura do coração, de 2 a 3 cm', 'acima da dobra do cotovelo']), ('Estetoscópio na dobra', ['sobre a artéria, sem apertar', 'e fora do manguito'])]
    return o + ''.join(ficha(384, i * 135, 296, 130, i + 1, t, s, PET, CREME, 18, 15) for i, (t, s) in enumerate(d))


# --------------------------------------------- 6: dois dedos no trilho
@fig('frequencia-cardiaca-e-pulso-1', 680, 360)
def _():
    y0 = 226
    m = cam(f'M196 {y0 + 40} C190 {y0 + 74} 214 {y0 + 90} 236 {y0 + 74} L262 {y0 + 20} Z', None, 0, '#CFA88C')
    m += poe(262, y0, 1.42, mao(cor=PELEC), gira=90)
    m += cam(f'M-6 {y0 - 60} C80 {y0 - 56} 180 {y0 - 40} 268 {y0 - 35} V{y0 + 35} C180 {y0 + 42} 80 {y0 + 58} -6 {y0 + 62} Z', LINHA, 2.4, PELEC)
    m += ret(236, y0 - 33, 40, 66, PELEC, None, r=0)
    m += cam(f'M-6 {y0 - 34} C90 {y0 - 32} 190 {y0 - 23} 292 {y0 - 24}', CORAL, 8) + cam(f'M-6 {y0 - 4} C100 {y0 - 4} 190 {y0 - 6} 270 {y0 - 6}', '#E8CDB8', 6)
    # dedos do examinador, vistos pelo dorso, chegando de cima
    pele, brd = '#C99A7B', '#8F6448'
    f = [((150, 40), (178, y0 - 46)), ((188, 34), (212, y0 - 47))]
    curtos = [((224, 36), (246, 112)), ((256, 44), (274, 98))]
    for c, d in ((brd, 3.6), (pele, 0)):
        for (a, b) in curtos + f:
            m += lin(a[0], a[1], b[0], b[1], c, 31 + d)
        m += cam('M128 -10 L132 48 C150 74 262 76 278 48 L272 -10 Z', c if d else None, d, c)
    for (a, b) in f:
        m += poe(b[0], b[1] + 3, 1, ret(-9, -13, 18, 21, '#F6DDCF', brd, 1.4, r=8), gira=-9)
    m += cam(f'M204 {y0 + 50} C206 {y0 + 64} 222 {y0 + 68} 230 {y0 + 58}', '#8F6448', 2.4, tr='4 4')
    a = (304, 128)
    m += cir(104, 84, 17, BRANCO, None) + num(104, 84, 1, VE, BRANCO, 14.5, 17) + lin(116, 96, 162, 140, VE, 2.4)
    m += cir(158, y0 + 100, 17, BRANCO, None) + num(158, y0 + 100, 2, CORALE, BRANCO, 14.5, 17) + lin(174, y0 + 94, 206, y0 + 74, CORALE, 2.4)
    m += txt(14, y0 - 72, 'artéria radial', 16, CORALE, 900, 'start') + lin(60, y0 - 66, 66, y0 - 40, CORALE, 2.2)
    o = quadro(0, 0, 396, 360, m)
    o += ret(408, 0, 272, 112, '#E8F8EF', None, r=10) + num(434, 30, 1, VE, BRANCO, 14.5, 17) + txt(458, 36, 'Quem sente', 18, PET, 900, 'start') + txt(424, 66, ['as polpas do indicador', 'e do médio, deitadas na artéria'], 15, PET, 700, 'start')
    o += ret(408, 124, 272, 112, CORALC, None, r=10) + num(434, 154, 2, CORALE, BRANCO, 14.5, 17) + txt(458, 160, 'Quem só apoia', 18, PET, 900, 'start') + txt(424, 190, ['o polegar, atrás do punho:', 'ele tem pulso próprio e engana'], 15, PET, 700, 'start')
    o += ret(408, 248, 272, 112, CREME, None, r=10) + cir(434, 278, 9, CORAL, None) + txt(452, 284, 'Onde procurar', 18, PET, 900, 'start') + txt(424, 314, ['no sulco entre o tendão e o osso,', 'do lado do polegar'], 15, PET, 700, 'start')
    return o


# --------------------------------------------- 29: levantar e pendurar
@fig('insuficiencia-arterial-cronica-1', 680, 384)
def _():
    PAL, RUB = '#FBF3EC', '#A9392F'
    o = ''
    # erguida
    m = ret(12, 262, 310, 12, PET2, None, r=5) + ret(34, 272, 10, 50, PET2, None, r=3) + ret(288, 272, 10, 50, PET2, None, r=3) + ret(18, 238, 50, 24, BRANCO, None, r=9)
    k = .98
    qua, omb = (196, 240), (98, 238)
    m += perna(qua, (224, 160), (240, 82), 176, k, SOMBRA, '#93B7C0')
    m += poe(56, 222, .3, perfil(), gira=-90) + cone(omb, qua, 20, 18, ROUPA) + braco(omb, (128, 256), (172, 254), k)
    m += perna(qua, (198, 156), (200, 76), 180, k, PELE, ROUPA2, corpe=PAL)
    m += cam('M190 87 C191 74 184 66 189 61', None, 0)
    m += lin(196, 240, 322, 240, CORALE, 2.2, '5 5') + cam('M252 240 A56 56 0 0 0 214 187', CORALE, 2.8) + txt(262, 212, '90°', 17, CORALE, 900, 'start')
    m += relogio(262, 74, 14, '1 min') + txt(150, 60, 'branca', 17.5, PET, 900, 'end') + txt(150, 80, 'a outra não', 14.4, CINZA, 700, 'end')
    o += quadro(0, 0, 334, 322, ret(0, 0, 334, 322, PETCC, None, r=0) + m)
    # pendurada
    m = ret(24, 214, 176, 14, PET2, None, r=5) + ret(44, 226, 10, 96, PET2, None, r=3)
    qua, omb = (118, 190), (106, 94)
    m += de_lado((114, 40, 0), omb, qua, ((196, 196), (200, 272), 8), ((214, 194), (228, 270), 8), ((96, 140), (130, 176)), k=.98, corpe=RUB)
    m = poe(-14, 0, 1, m) + txt(322, 216, 'vermelho-', 17.5, CORALE, 900, 'end') + txt(322, 236, 'escura', 17.5, CORALE, 900, 'end') + lin(270, 242, 226, 276, CORALE, 2.2)
    m += seta(132, 236, 132, 300, CORALE, 5, 15)
    o += quadro(346, 0, 334, 322, ret(0 + 346, 0, 334, 322, CORALC, None, r=0) + poe(346, 0, 1, m))
    o += ret(0, 332, 334, 52, PET, None, r=10) + txt(167, 353, 'Erguida: o pouco sangue desce', 16, BRANCO, 900) + txt(167, 373, 'e a planta empalidece', 14.8, '#CFE0E3', 700)
    o += ret(346, 332, 334, 52, CORALE, None, r=10) + txt(513, 353, 'Pendurada: ele volta de uma vez', 16, BRANCO, 900) + txt(513, 373, 'em vasos já dilatados', 14.8, '#FBE0DB', 700)
    return o


# ------------------------------------------------- 29: dois endereços
@fig('insuficiencia-arterial-cronica-2', 680, 402)
def _():
    o = ''
    for i, (t, c, bg) in enumerate((('Arterial: pontas e apoios', CORALE, CORALC), ('Venosa: acima do tornozelo', AZUL, AZULC))):
        x = i * 346
        m = ''
        if i == 0:
            p = pe_lado('#F2DCCB')
            f = lambda a, b, u, v, g=0: poe(a, b, 1, eli(0, 0, u, v, '#C9493C', '#8E2A20', 1.6) + eli(0, 0, u * .62, v * .6, '#33211C', None), gira=g)
            p += f(-32, -6, 9, 12, 14) + f(114, -9, 9, 7, 20) + f(74, 4, 14, 6.5, 6)
            X, Y, e = x + 128, 244, 1.04
            m += poe(X, Y, e, p)
            for n, ax, ay, bx, by, a in (('dedos', 114, -9, 128, -60, 'middle'), ('borda do pé', 74, 7, 92, 42, 'middle'), ('calcanhar', -32, 2, -72, 42, 'middle')):
                U, V = X + e * bx, Y + e * by
                m += lin(X + e * ax, Y + e * ay, U, V, PET, 2.2) + txt(U, V + (17 if by > 0 else -7), n, 16, PET, 900, a)
        else:
            p = pe_lado(PELE) + cam('M-26 -98 C-16 -108 18 -112 30 -100 C27 -84 28 -74 33 -64 C20 -52 -12 -52 -23 -62 C-20 -76 -21 -88 -26 -98 Z', None, 0, '#B07A54', op=.62)
            p += cam('M-13 -92 C-2 -100 16 -96 18 -84 C20 -72 8 -66 -4 -69 C-16 -71 -20 -84 -13 -92 Z', '#9C3A2E', 1.8, '#E8837A') + eli(4, -40, 9, 11, '#E1BB9E', LINHA, 1.8)
            X, Y = x + 96, 250
            m += poe(X, Y, 1.1, p)
            m += lin(X + 14, Y - 92, x + 158, 112, PET, 2.2) + txt(x + 163, 98, ['ferida rasa, acima', 'do tornozelo, do', 'lado de dentro'], 15.6, PET, 900, 'start')
            m += lin(X + 32, Y - 76, x + 158, 168, '#7A4A28', 2.2) + txt(x + 163, 172, 'pele escura em volta', 15.2, '#7A4A28', 900, 'start')
            m += lin(X + 4, Y - 44, X + 34, Y + 34, PET, 2.2) + txt(X + 38, Y + 53, 'osso do tornozelo', 15, PET, 800, 'middle')
        o += quadro(x, 0, 334, 316, ret(x, 0, 334, 316, bg, None, r=0) + m) + titulo(x, 334, t, c)
        d = [('Fundo com tecido morto. Dói muito.', 'Pior deitado, melhor com a perna para baixo.'), ('Rasa e úmida. Dói menos.', 'Melhor deitado, pior com a perna para baixo.')][i]
        o += ret(x, 326, 334, 76, CREME, None, r=10) + txt(x + 167, 356, d[0], 16, c, 900) + txt(x + 167, 382, d[1], 14.6, PET, 700)
    return o


# ------------------------------------------------- 30: a fita nos dois lados
def perna_frente(inchada=False, cor=PELE):
    c, t = (57, 31) if inchada else (44, 22)
    d = f'M46 0 C42 36 38 56 37 80 C42 104 {c} 130 {c - 2} 164 C{c - 5} 208 {t + 4} 250 {t} 290 C{t} 300 {t + 6} 310 {t + 10} 320 C{t + 6} 334 -{t + 6} 334 -{t + 10} 320 C-{t + 6} 310 -{t} 300 -{t} 290 C-{t + 4} 250 -{c - 5} 208 -{c - 2} 164 C-{c} 130 -42 104 -37 80 C-38 56 -42 36 -46 0 Z'
    return cam(d, LINHA, 2.2, cor) + eli(0, 66, 21, 24, '#F0D6C2', LINHA, 1.8) + cir(0, 112, 7, CORAL, PET, 2.4)


@fig('doenca-venosa-cronica-e-trombose-1', 680, 400)
def _():
    s = 1.2
    m = poe(110, -4, s, perna_frente()) + poe(268, -4, s, perna_frente(True, '#EFB9A4'))
    yt = -4 + s * 164
    for x, w, n in ((110, 44, '36 cm'), (268, 57, '39 cm')):
        a = w * s
        m += cam(f'M{x - a:.0f} {yt - 4} Q{x} {yt + 14} {x + a:.0f} {yt - 4}', AMAR, 17) + cam(f'M{x - a:.0f} {yt - 4} Q{x} {yt + 14} {x + a:.0f} {yt - 4}', PET, 1.7, tr='2 7')
        m += ret(x - 36, yt + 26, 72, 32, PET, None, r=9) + txt(x, yt + 48, n, 18, BRANCO, 900)
    yo = -4 + s * 112
    m += lin(118, yo, 189, yo, PET, 2, '4 4') + lin(189, yo, 260, yo, PET, 2, '4 4') + seta(189, yo + 26, 189, yo + 1, PET, 3, 10) + seta(189, yo + 30, 189, yt - 3, PET, 3, 10)
    m += ret(160, yo - 38, 58, 28, BRANCO, None, r=7) + txt(189, yo - 18, '10 cm', 16, CORALE, 900)
    o = quadro(0, 0, 378, 400, m)
    o += ret(390, 0, 290, 92, CREME, None, r=10) + cir(414, 27, 8, CORAL, PET, 2.4) + txt(432, 33, 'Marque o ponto', 17.5, PET, 900, 'start') + txt(406, 60, ['desça 10 cm do osso saltado,', 'na frente do joelho'], 14.8, PET, 700, 'start')
    o += ret(390, 102, 290, 74, AMARC, None, r=10) + txt(406, 132, 'Acima de 1,5 cm', 17.5, OURO, 900, 'start') + txt(406, 157, 'a diferença já é anormal', 14.8, PET, 700, 'start')
    o += ret(390, 186, 290, 92, CORALC, None, r=10) + txt(406, 216, 'A partir de 2 cm', 17.5, CORALE, 900, 'start') + txt(406, 242, ['aumenta um pouco a probabilidade', 'de trombose (RV 2,1)'], 14.8, PET, 700, 'start')
    o += ret(390, 288, 290, 112, PET, None, r=10) + txt(406, 318, 'Escreva os dois números', 17.5, AMAR, 900, 'start') + txt(406, 344, ['36 e 39 cm, por exemplo.', 'Amanhã, só eles dizem', 'se a perna mudou.'], 14.8, BRANCO, 700, 'start')
    return o


# ------------------------------------------- 31: esta perna espera?
@fig('isquemia-aguda-e-aneurismas-1', 680, 420)
def _():
    o = ''
    rede = ''.join(cam(d, '#5B5488', 2.6) for d in ('M-40 -196 C-20 -184 -10 -200 8 -188 C20 -180 30 -190 38 -180', 'M-42 -160 C-26 -150 -14 -166 4 -152 C18 -144 26 -156 38 -146', 'M-20 -196 C-14 -178 -26 -170 -18 -152 C-14 -136 -26 -128 -16 -112', 'M10 -188 C16 -172 4 -166 10 -150 C14 -134 4 -126 12 -108',
                                                    'M-32 -120 C-18 -110 -8 -122 8 -112 C16 -106 22 -112 28 -108', 'M-22 -84 C-8 -76 4 -86 26 -78', 'M-26 -46 C-10 -36 4 -48 20 -40 C34 -34 44 -40 56 -34', 'M-6 -84 C-12 -66 0 -58 -6 -42 C-8 -28 -20 -22 -16 -8', 'M22 -40 C18 -26 30 -20 26 -6', 'M56 -34 C52 -22 62 -14 58 -2', 'M-34 -14 C-12 -8 10 -16 26 -8 C44 -2 66 -12 90 -6'))
    for i, (t, c, bg) in enumerate((('Ainda se salva', OURO, AMARC), ('Não volta', '#4A4478', '#E4E2F1'))):
        x = i * 346
        X, Y, s = x + 122, 262, 1.16
        if i == 0:
            m = poe(X, Y, s, pe_lado('#F1E2D6'))
            m += recorte(X + 70 * s, 180, 160, 120, 0, poe(X, Y, s, pe_lado('#F0A79B', borda='#B5574A')))
            m += lin(X + 70 * s, Y - 52, X + 70 * s, Y + 24, CORALE, 3, '6 5')
            m += curva(f'M{X + 96} {Y - 74} C{X + 118} {Y - 60} {X + 134} {Y - 42} {X + 140} {Y - 26}', X + 141, Y - 20, 78, VE, 5, 15) + ponta(X + 90, Y - 78, 212, VE, 15)
            m += txt(X + 62, Y - 96, 'o tornozelo mexe', 16, VE, 900, 'start') + txt(X + 78 * s, Y + 40, 'não sente aqui', 15.6, CORALE, 900, 'middle')
        else:
            m = poe(X, Y, s, pe_lado('#A9A8CC', borda='#5B5488') + rede + cam('M96 -23 C112 -20 130 -8 121 6 C112 13 100 13 92 12 C98 0 98 -12 96 -23 Z', None, 0, '#3A355F'))
            m += lin(X - 62, Y - 140, X + 62, Y - 140, CORALE, 3, '6 5') + txt(X + 66, Y - 146, 'daqui para baixo,', 15.6, CORALE, 900, 'start') + txt(X + 66, Y - 127, 'não sente nada', 15.6, CORALE, 900, 'start')
            a, b = X + 86, Y - 74
            m += cir(a, b, 19, BRANCO, CORALE, 4) + lin(a - 11, b - 11, a + 11, b + 11, CORALE, 5) + lin(a + 11, b - 11, a - 11, b + 11, CORALE, 5) + txt(a + 26, b + 6, 'não mexe', 16, CORALE, 900, 'start')
        o += quadro(x, 0, 334, 316, ret(x, 0, 334, 316, bg, None, r=0) + m) + titulo(x, 334, t, c)
        d = [('Ameaça imediata', ['a sensibilidade falhou além dos dedos,', 'e a dor não dá trégua']), ('Perdida', ['azul que não some ao apertar,', 'pele de mármore, músculo travado'])][i]
        o += ret(x, 326, 334, 94, CREME, None, r=10) + txt(x + 167, 354, d[0], 17, c, 900) + txt(x + 167, 380, d[1], 15, PET, 700)
    return o


# ------------------------------------------------ 32: dentro ou ao redor
def joelho(cor=PELE):
    """Joelho de frente, com os ossos à vista; centro da junta em (0, 0)."""
    d = 'M-70 -170 C-66 -110 -58 -66 -52 -38 C-49 -14 -50 14 -51 34 C-54 74 -50 120 -46 170 H46 C50 120 54 74 51 34 C50 14 49 -14 52 -38 C58 -66 66 -110 70 -170 Z'
    o = cam(d, LINHA, 2.2, cor)
    o += cam('M-17 -170 C-17 -110 -19 -76 -27 -52 C-40 -38 -42 -16 -34 -7 C-24 2 -10 -2 0 -8 C10 -2 24 2 34 -7 C42 -16 40 -38 27 -52 C19 -76 17 -110 17 -170 Z', LINHA, 1.8, RIB)
    o += cam('M-37 9 C-22 4 22 4 37 9 C40 26 24 42 19 62 C16 100 15 134 15 170 H-13 C-14 134 -14 100 -17 62 C-24 42 -40 26 -37 9 Z', LINHA, 1.8, RIB)
    return o + cam('M29 34 C36 34 38 44 35 56 C32 100 30 134 29 170 H23 C24 130 25 90 25 56 Z', LINHA, 1.6, RIB)


@fig('principios-do-exame-osteoarticular-1', 680, 392)
def _():
    pat = eli(0, -30, 15, 17, '#FFF7EC', LINHA, 1.8)
    dentro = cam('M-33 -70 C-14 -80 14 -80 33 -70 C53 -54 57 -16 55 8 C54 30 38 42 0 43 C-38 42 -54 30 -55 8 C-57 -16 -53 -54 -33 -70 Z', CORALE, 4, CORAL, op=.55) + pat
    fora = ''.join(cam(f'M{48 - a} {-14 - a} C{74 + a} {-20 - a} {86 + a} 20 {82 + a} 58 C{80 + a} {92 + a} {52} {112 + a} {34 - a} {92 + a} C{22 - a} 70 {28 - a} 20 {48 - a} {-14 - a} Z', None, 0, CORAL, op=.24) for a in (20, 11, 2))
    o = ''
    for i, (t, c, bg, inch, d) in enumerate((('Dentro da junta', CORALE, CORALC, dentro, ['A borda é nítida e acompanha a junta', 'em toda a volta.']), ('Ao redor dela', AZUL, AZULC, pat + fora, ['Passa da margem da junta', 'e some aos poucos, de um lado só.']))):
        x = i * 346
        X, Y, s = x + 132, 190, 1.06
        m = ret(x, 0, 334, 316, bg, None, r=0) + poe(X, Y, s, joelho() + inch)
        m += lin(X - 92, Y + 1, X + 74, Y + 1, PET, 2.4, '6 5') + txt(X - 78, Y - 8, 'junta', 14.8, PET, 800, 'middle')
        if i == 0:
            m += seta(X + 128, Y - 74, X + 62, Y - 40, PET, 3.4, 12) + txt(X + 100, Y - 98, ['o dedo', 'segue a borda'], 15.6, PET, 900, 'middle')
            m += seta(X + 128, Y + 58, X + 62, Y + 18, PET, 3.4, 12) + txt(X + 134, Y + 78, 'e ela para aqui', 15.6, PET, 900, 'middle')
        else:
            m += seta(X + 130, Y - 60, X + 88, Y - 10, PET, 3.4, 12) + txt(X + 122, Y - 88, ['começa', 'na junta'], 15.6, PET, 900, 'middle')
            m += seta(X + 134, Y + 112, X + 96, Y + 88, PET, 3.4, 12) + txt(X + 142, Y + 100 - 24, ['e continua', ''], 15.6, PET, 900, 'middle')
        o += quadro(x, 0, 334, 316, m) + titulo(x, 334, t, c) + ret(x, 326, 334, 66, CREME, None, r=10) + txt(x + 167, 354, d, 15.4, PET, 800)
    return o


# -------------------------------------------------- 33: perfil e corcova
@fig('coluna-vertebral-1', 680, 420)
def _():
    # de lado: contorno das costas e da frente, vértebras na curva
    corpo_ = ('M150 96 C140 118 118 134 108 164 C98 196 104 222 118 246 C128 266 128 284 114 302 C96 324 94 352 108 378 L112 430 L214 430 L212 376 C220 340 214 300 206 270 '
              'C208 236 218 206 212 176 C206 146 190 126 186 104 Z')
    m = cam(corpo_, None, 0, PELE) + poe(172, 58, .62, perfil())
    pts = [(154, 86), (160, 100), (160, 114), (153, 128), (143, 143), (134, 159), (128, 176), (126, 193), (128, 210), (134, 227), (143, 243), (151, 259), (155, 275), (152, 291), (144, 306), (134, 320), (126, 335)]
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        g = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 90
        c = AZUL if i < 4 else (OURO if i < 10 else (VE if i < 15 else CINZA))
        m += poe(x, y, 1, ret(-11, -6.2, 22, 12.4, {AZUL: AZULC, OURO: AMAR, VE: '#A9E0C2', CINZA: BRANCO}[c], c, 1.8, r=3.5), gira=round(g, 1))
    m += lin(160, 78, 160, 410, CORALE, 2.2, '7 6')
    for t, d, y, c, x in (('cervical', 'para dentro', 104, AZUL, 208), ('torácica', 'para fora', 188, OURO, 224), ('lombar', 'para dentro', 268, VE, 222)):
        m += txt(x, y, t, 16.4, c, 900, 'start') + txt(x, y + 18, d, 14.4, PET, 700, 'start')
    m += txt(224, 404, 'fio de prumo', 14.6, CORALE, 800, 'start') + lin(220, 399, 166, 390, CORALE, 2)
    o = quadro(0, 0, 334, 420, ret(0, 0, 334, 420, CREME, None, r=0) + m) + txt(14, 27, 'De perfil', 17.5, PET, 900, 'start')
    # inclinado: visto por trás
    q = ret(346, 0, 334, 420, PETCC, None, r=0)
    X = 513
    q += ''.join(cam(f'M{X + k * 16} 250 C{X + k * 14} 320 {X + k * 22} 370 {X + k * 24} 430 L{X + k * 66} 430 C{X + k * 72} 360 {X + k * 78} 300 {X + k * 80} 238 Z', None, 0, PELE) for k in (-1, 1))
    q += cam(f'M{X - 84} 232 C{X - 88} 270 {X - 84} 300 {X - 80} 330 L{X - 14} 330 L{X} 286 L{X + 14} 330 L{X + 80} 330 C{X + 84} 300 {X + 88} 270 {X + 84} 232 Z', None, 0, ROUPA2)
    q += cam(f'M{X - 98} 246 C{X - 108} 196 {X - 86} 166 {X - 40} 160 C{X - 10} 156 {X + 4} 158 {X + 22} 142 C{X + 44} 120 {X + 88} 122 {X + 104} 160 C{X + 114} 192 {X + 108} 224 {X + 98} 246 C{X + 50} 262 {X - 50} 262 {X - 98} 246 Z', LINHA, 2, PELE)
    q += cam(f'M{X + 22} 142 C{X + 44} 120 {X + 88} 122 {X + 104} 160 C{X + 110} 178 {X + 108} 190 {X + 104} 200 C{X + 74} 176 {X + 40} 166 {X + 14} 168 Z', None, 0, CORAL, op=.6)
    q += ''.join(poe(x, y, 1, ret(-6, -8, 12, 15, RIB, LINHA, 1.6, r=3.5), gira=g) for x, y, g in ((X - 2, 236, 4), (X + 3, 219, 9), (X + 7, 202, 12), (X + 9, 185, 6), (X + 6, 169, -8)))
    q += lin(368, 160, 660, 160, PET, 2.4, '7 6') + txt(368, 152, 'nível', 14.6, PET, 800, 'start')
    q += seta(X + 128, 76, X + 82, 122, CORALE, 4.5, 14) + txt(X + 60, 40, ['corcova: o lado', 'da barriga da curva'], 16, CORALE, 900, 'middle')
    q += ret(360, 366, 306, 42, BRANCO, None, r=9) + txt(513, 393, 'Subiu de um lado: a coluna rodou', 16, PET, 900)
    o += quadro(346, 0, 334, 420, q) + txt(360, 27, 'Inclinado', 17.5, PET, 900, 'start')
    return o


# ------------------------------------------------- 34: o meio do arco
@fig('ombro-e-cotovelo-1', 680, 400)
def _():
    T = (126, 108, 1.12)
    P = (T[0] + T[2] * 88, T[1] + T[2] * 66)
    pol = lambda a, r: (round(P[0] + r * math.sin(math.radians(a)), 1), round(P[1] + r * math.cos(math.radians(a)), 1))

    def setor(a1, a2, r, f, op):
        (x1, y1), (x2, y2) = pol(a1, r), pol(a2, r)
        return cam(f'M{P[0]:.1f} {P[1]:.1f} L{x1} {y1} A{r} {r} 0 0 0 {x2} {y2} Z', None, 0, f, op=op)
    R = 132
    m = setor(2, 70, R, VERDE, .24) + setor(70, 100, R, CORAL, .62) + setor(100, 176, R, VERDE, .24)
    m += poe(T[0], 62, .62, cabeca()) + poe(*T, tronco(ossos=False, bracos=False, umbigo=False, mamilos=False, cor=PELE))
    m += poe(*T, cam('M-124 98 C-127 130 -129 160 -128 300 L-101 300 C-101 172 -98 146 -90 118 C-84 98 -78 70 -80 47 C-104 52 -121 68 -124 98 Z', None, 0, SOMBRA))
    for a, op in ((20, .5), (150, .5), (86, 1)):
        c, h = pol(a, 66), pol(a, 112)
        m += f'<g opacity="{op}">' + braco(P, c, h, 1.5, PELE if a != 86 else '#E3BCA0', None) + '</g>'
    m += cir(P[0], P[1], 21, PELE, None)
    for a, t in ((70, '70°'), (100, '100°')):
        x, y = pol(a, R + 4)
        m += lin(P[0], P[1], x, y, CORALE, 2.6, '6 5')
        u, v = pol(a, R + 22)
        m += txt(u, v + (12 if a == 70 else 0), t, 18, CORALE, 900)
    u, v = pol(30, R + 24)
    m += txt(u + 8, v - 2, 'livre', 16.5, VE, 900) + txt(pol(150, R + 20)[0] + 12, pol(150, R + 20)[1] + 4, 'passa', 16.5, VE, 900)
    o = quadro(0, 0, 412, 400, m)
    o += ret(424, 0, 256, 128, CORALC, None, r=10) + txt(440, 32, 'Dói só no meio', 18, CORALE, 900, 'start') + txt(440, 60, ['entre 70° e 100°, a porta', 'espreme o tendão.', 'Mais alto, a dor passa.'], 15, PET, 700, 'start')
    o += ret(424, 138, 256, 128, CREME, None, r=10) + txt(440, 170, 'Começa e só piora', 18, PET, 900, 'start') + txt(440, 198, ['até o alto: conta', 'outra história,', 'e não a do tendão.'], 15, PET, 700, 'start')
    o += ret(424, 276, 256, 124, PET, None, r=10) + txt(440, 308, 'Escreva os ângulos', 18, AMAR, 900, 'start') + txt(440, 336, ['onde a dor começa', 'e onde ela termina,', 'dos dois lados.'], 15, BRANCO, 700, 'start')
    return o


# ------------------------------------------------ 35: a junta do meio
@fig('punho-e-mao-1', 680, 344)
def _():
    o = ''
    casos = (('Pescoço de cisne', AZUL, AZULC, [(-10, 128), (76, 96), (146, 158), (216, 128), (262, 168)], ['O meio afunda.', 'A ponta cai.']),
             ('Botoeira', CORALE, CORALC, [(-10, 176), (76, 160), (146, 104), (212, 164), (268, 138)], ['O meio salta.', 'A ponta empina.']))
    for i, (t, c, bg, p, d) in enumerate(casos):
        x = i * 346
        q = [(x + 24 + a, b + 12) for a, b in p]
        m = ret(x, 0, 334, 260, bg, None, r=0)
        r = [27, 22, 18.5, 15.5, 12.5]
        for w, cor in ((2.2, LINHA), (0, PELE)):
            m += ''.join(cone(q[k], q[k + 1], r[k] + w, r[k + 1] + w, cor) for k in range(4))
        a, b = q[3], q[4]
        g = round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), 1)
        m += poe(*entre(a, b, .82), 1, cam('M-13 -12.4 C-4 -16 12 -14 17 -5 C8 -7 -4 -8 -13 -6 Z', LINHA, 1.4, '#F8E6DB'), gira=g)
        for k, cor in ((1, PET2), (2, CORAL), (3, AMAR)):
            m += cir(q[k][0], q[k][1], 8.5, cor, PET, 2.6)
        a, b = q[2]
        if i == 0:
            m += seta(a, b - 70, a, b - 26, CORALE, 5, 15) + txt(a - 4, b + 46, 'junta do meio', 15.8, PET, 900) + txt(q[3][0] + 14, q[3][1] - 32, 'junta da ponta', 15.4, PET, 900)
        else:
            m += seta(a, b + 72, a, b + 28, CORALE, 5, 15) + txt(a, b - 34, 'junta do meio', 15.8, PET, 900) + txt(q[3][0] + 14, q[3][1] + 44, 'junta da ponta', 15.4, PET, 900)
        m += txt(x + 14, 250, 'dorso da mão para cima', 14, CINZA, 700, 'start')
        o += quadro(x, 0, 334, 260, m) + titulo(x, 334, t, c) + ret(x, 270, 334, 74, CREME, None, r=10) + txt(x + 167, 300, d[0], 18, c, 900) + txt(x + 167, 326, d[1], 16, PET, 800)
    return o


# --------------------------------------------- 36: o mesmo puxão, dois ângulos
@fig('quadril-e-joelho-1', 680, 432)
def _():
    o = ''
    casos = (('Gaveta anterior', '90°', PET, PETCC, (6, 262), (140, 128), (246, 234), 0), ('Lachman', '20°', VE, '#E8F8EF', (-14, 226), (150, 196), (312, 224), 10))
    for i, (t, g, c, bg, qua, joe, tor, ang) in enumerate(casos):
        x = i * 346
        m = ret(0, 0, 334, 308, bg, None, r=0) + ret(0, 286, 334, 26, PET2, None, r=0)
        k = 2.05
        m += perna(qua, joe, tor, ang, k, PELE, ROUPA2, ate=.4)
        # ossos
        m += cone(entre(qua, joe, .45), entre(qua, joe, .92), 8, 10, RIB) + cone(entre(joe, tor, .13), entre(joe, tor, .9), 11, 6, RIB)
        # cruzado anterior rompido
        jx, jy = joe
        m += cir(jx + (3 if i == 0 else 6), jy + (13 if i == 0 else 5), 7, CORAL, CORALE, 2.4)
        # seta do puxao: perpendicular a perna, para a frente
        a, b = entre(joe, tor, .34)
        L = math.hypot(tor[0] - joe[0], tor[1] - joe[1])
        nx, ny = (tor[1] - joe[1]) / L, -(tor[0] - joe[0]) / L
        m += seta(round(a + nx * 26, 1), round(b + ny * 26, 1), round(a + nx * 92, 1), round(b + ny * 92, 1), CORALE, 9, 24)
        # maos do examinador: atras da perna, puxando
        px, py = a - nx * 20, b - ny * 20
        gg = round(math.degrees(math.atan2(ny, nx)), 1)
        m += poe(round(px, 1), round(py, 1), 1, cam('M-58 14 L-22 6', '#C99A7B', 21) + eli(-8, 0, 20, 15, '#C99A7B', '#8F6448', 1.8) + ''.join(cam(f'M2 {yy} L{30} {yy}', '#8F6448', 11) + cam(f'M2 {yy} L{30} {yy}', '#C99A7B', 8.4) for yy in (-10, 0, 10)), gira=gg)
        # ângulo
        if i == 0:
            m += cam('M112 156 A40 40 0 0 0 168 156', c, 3.4)
        else:
            m += cam('M112 203 Q150 226 190 203', c, 3.4)
            m += poe(72, 178, 1, ''.join(cam(f'M{xx} -6 L{xx} 22', '#8F6448', 11) + cam(f'M{xx} -6 L{xx} 22', '#C99A7B', 8.4) for xx in (-14, -4, 6)) + cam('M-6 -8 L-22 -50', '#C99A7B', 21) + eli(-4, -8, 17, 13, '#C99A7B', '#8F6448', 1.8))
        o += quadro(x, 0, 334, 308, poe(x, 0, 1, m)) + titulo(x, 334, t + ': joelho a ' + g, c)
        d = [('Presente: aumenta muito (RV 13,6)', 'Ausente engana: o músculo segura.'), ('Presente: aumenta muito (RV 19,5)', 'Ausente: diminui bastante (RV 0,2)')][i]
        o += ret(x, 318, 334, 72, CREME, None, r=10) + txt(x + 167, 348, d[0], 15.6, CORALE, 900) + txt(x + 167, 374, d[1], 15.6, (PET, VE)[i], 800)
    return o + txt(340, 418, 'Rompeu o cruzado anterior: a perna vem para a frente e não trava.', 16, PET, 900)


# ------------------------------------------------- 37: o vão do pé
def pe_dentro(vao, cor=PELE):
    """Pé visto do lado de dentro, apoiado em y = 0, dedos para a direita; `vao` é a altura do arco."""
    d = (f'M-28 -140 C-30 -110 -26 -88 -30 -66 C-46 -50 -50 -22 -42 -6 C-36 0 -20 0 -8 -1 C8 {-vao * 1.32:.0f} 46 {-vao * 1.32:.0f} 66 -2 C80 0 108 0 116 -4 C124 -12 118 -24 104 -28 '
         'C78 -34 44 -56 32 -76 C26 -92 28 -112 30 -140 Z')
    return cam(d, LINHA, 2.4, cor) + eli(-2, -74, 9, 11, '#F0D6C2', LINHA, 1.8) + cam('M98 -14 C102 -21 111 -21 116 -17', LINHA, 2.2)


@fig('tornozelo-pe-e-padroes-articulares-1', 680, 318)
def _():
    W, o = 218, ''
    for i, (t, v, c, bg, d) in enumerate((('Normal', 21, VE, '#E8F8EF', ['um vão pequeno']), ('Plano', 5, CORALE, CORALC, ['o vão quase some']), ('Cavo', 44, AZUL, AZULC, ['o vão dobra']))):
        x = i * (W + 13)
        X, Y, s = x + 78, 208, 1.12
        m = ret(x, 0, W, 252, bg, None, r=0) + ret(x, Y, W, 60, AREIA, None, r=0)
        m += cam(f'M{X - 9 * s:.0f} {Y} C{X + 8 * s:.0f} {Y - v * 1.32 * s:.0f} {X + 46 * s:.0f} {Y - v * 1.32 * s:.0f} {X + 67 * s:.0f} {Y} Z', None, 0, AMAR)
        m += poe(X, Y, s, pe_dentro(v))
        if v > 10:
            m += seta(X + 28 * s, Y + 2, X + 28 * s, Y - v * s + 1, PET, 3, 10)
        m += seta(X, 60, X, 98, PET, 6, 17)
        m += txt(x + W - 12, 72, 'de pé', 14.6, CINZA, 800, 'end')
        o += quadro(x, 0, W, 252, m) + titulo(x, W, t, c) + txt(x + W / 2, 240, d, 15.8, PET, 900)
    return o + ret(0, 264, 680, 54, PET, None, r=10) + txt(340, 297, 'Só vale com o peso do corpo em cima: deitado, todo arco parece normal.', 16.4, BRANCO, 900)


# ----------------------------------------- 38: quadrantes, aréola e cauda
def quartos(x, y, r, cores):
    o = ''
    for k, f in enumerate(cores):
        a, b = math.radians(90 * k - 180), math.radians(90 * k - 90)
        o += cam(f'M{x} {y} L{x + r * math.cos(a):.1f} {y + r * math.sin(a):.1f} A{r} {r} 0 0 1 {x + r * math.cos(b):.1f} {y + r * math.sin(b):.1f} Z', BRANCO, 3, f)
    return o


QC = ['#F7B8AC', '#FCE3A6', '#BFE9D2', '#C7D7F7']  # superior externo, superior interno, inferior interno, inferior externo


@fig('exame-das-mamas-1', 680, 380)
def _():
    X, Y, R = 236, 226, 112
    m = cam(f'M{X - 104} {Y - 34} C{X - 150} {Y - 82} {X - 184} {Y - 118} {X - 196} {Y - 172} C{X - 176} {Y - 184} {X - 154} {Y - 178} {X - 142} {Y - 160} C{X - 118} {Y - 128} {X - 78} {Y - 108} {X - 36} {Y - 104} Z', PET, 2, '#E9A79A')
    m += quartos(X, Y, R, QC) + cir(X, Y, R, 'none', PET, 2.4) + cir(X, Y, 25, '#D9A48C', PET, 2)
    m += seta(X - 96, Y - 66, X - 166, Y - 146, CORALE, 5, 15, '8 6')
    m += txt(X - 206, Y - 186, 'axila', 17, CORALE, 900, 'start') + txt(402, Y - 90, 'esterno', 15, CINZA, 800, 'end') + lin(X + 160, Y - 78, X + 160, Y + 120, CINZA, 3, '3 8')
    for n, a, b in ((1, -54, -54), (2, 54, -54), (3, 54, 56), (4, -54, 56), (5, 0, 0), (6, -128, -100)):
        m += cir(X + a, Y + b, 18, BRANCO, None) + num(X + a, Y + b, n, CORALE if n == 6 else PET, BRANCO, 15, 18)
    m += txt(16, 364, 'mama direita, vista de frente', 14.6, CINZA, 700, 'start')
    o = quadro(0, 0, 412, 380, m)
    n = [('superior externo', QC[0]), ('superior interno', QC[1]), ('inferior interno', QC[2]), ('inferior externo', QC[3]), ('aréola e papila (mamilo)', '#D9A48C'), ('cauda axilar (de Spence)', '#E9A79A')]
    for i, (t, f) in enumerate(n):
        y = i * 49
        o += ret(424, y, 256, 43, CORALC if i == 5 else CREME, None, r=9) + ret(424, y, 9, 43, f, None, r=4) + num(452, y + 21.5, i + 1, CORALE if i == 5 else PET, BRANCO, 13.5, 16) + txt(474, y + 27, t, 15.4, CORALE if i == 5 else PET, 900, 'start')
    return o + ret(424, 298, 256, 82, PET, None, r=10) + txt(440, 327, 'Externo', 17, AMAR, 900, 'start') + txt(440, 350, ['é sempre o lado da axila,', 'na direita e na esquerda.'], 14.8, BRANCO, 700, 'start')


@fig('nodulo-mamario-e-descarga-papilar-1', 680, 400)
def _():
    o = ret(0, 0, 680, 316, CREME, None, r=12)
    R, X0 = 86, 166
    for i, (X, t) in enumerate(((X0, 'Mama direita'), (680 - X0, 'Mama esquerda'))):
        Y = 164
        cs = QC if i == 0 else [QC[1], QC[0], QC[3], QC[2]]
        o += quartos(X, Y, R, cs) + cir(X, Y, R, 'none', PET, 2.6) + cir(X, Y, 19, '#D9A48C', PET, 2)
        for h in range(1, 13):
            a = math.radians(30 * h - 90)
            r1 = R - (12 if h % 3 == 0 else 7)
            o += lin(round(X + r1 * math.cos(a), 1), round(Y + r1 * math.sin(a), 1), round(X + R * math.cos(a), 1), round(Y + R * math.sin(a), 1), PET, 3 if h % 3 == 0 else 1.8)
        o += txt(X, Y - R - 10, '12', 16, PET, 900) + txt(X, Y + R + 21, '6', 16, PET, 900)
        o += txt(X - R - 14, Y + 6, '9 h', 18, CORALE, 900, 'end') + txt(X + R + 14, Y + 6, '3 h', 16, PET, 900, 'start')
        ext, inte = ('externo', 'interno') if i == 0 else ('interno', 'externo')
        o += txt(X - R - 14, Y + 27, ext, 14.4, CORALE, 800, 'end') + txt(X + R + 14, Y + 27, inte, 14.4, CINZA, 700, 'start')
        o += txt(X, 34, t, 18, PET, 900)
    a = math.radians(30 * 10 - 90)
    nx, ny = X0 + 56 * math.cos(a), 164 + 56 * math.sin(a)
    o += cir(round(nx, 1), round(ny, 1), 11, PET, BRANCO, 3) + lin(X0, 164, round(nx + 9, 1), round(ny + 5, 1), PET, 2.4, '4 3')
    o += txt(340, 304, 'as axilas ficam nas duas pontas do desenho; o esterno, no meio', 14.4, CINZA, 700) + lin(340, 74, 340, 250, CINZA, 3, '3 8') + txt(340, 62, 'esterno', 14.4, CINZA, 800)
    o += ret(0, 326, 334, 74, AMARC, None, r=10) + cir(28, 363, 9, PET, BRANCO, 3) + txt(50, 356, 'Relógio: 10 horas, mama direita', 16, PET, 900, 'start') + txt(50, 380, 'precisa do lado para fazer sentido', 14.6, CINZA, 700, 'start')
    o += ret(346, 326, 334, 74, CORALC, None, r=10) + cir(374, 363, 9, PET, BRANCO, 3) + txt(396, 356, 'Quadrante: superior externo', 16, PET, 900, 'start') + txt(396, 380, 'externo é sempre o lado da axila', 14.6, CINZA, 700, 'start')
    return o
