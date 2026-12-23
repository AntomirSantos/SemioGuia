"""Posturas, força, reflexos, sensibilidade e marcha."""
import math

from corpo import *  # noqa: F403
from mapas import OURO, VE, ficha, quadro
from membros import relogio, titulo
from tracos import *  # noqa: F403


# ------------------------------------------------- 43: duas posturas
@fig('consciencia-e-estado-mental-1', 680, 412)
def _():
    o = ''
    casos = (('Flexão anormal', 'decorticação', '3', PET, PETCC, ['os antebraços dobram', 'e se fecham sobre', 'o tronco']),
             ('Extensão', 'descerebração', '2', CORALE, CORALC, ['os quatro membros', 'se esticam, duros,', 'ao longo do corpo']))
    for i, (t, n2, r, c, bg, d) in enumerate(casos):
        y = i * 210
        b = pessoa(bracos=False, pernas=False)
        for s in (-1, 1):
            q = perna((13, 182), (14, 246), (13, 306), 90, .92, PELE, ROUPA2, ate=.5)
            q = cone((14, 246), (12, 304), 10.4, 7, PELE) + cam('M4 300 C2 322 6 340 12 341 C18 340 20 322 19 300 Z', None, 0, PELE) + cone((15, 180), (14, 246), 16, 10.8, PELE) + cone((15, 180), (14.6, 214), 17, 14, ROUPA2)
            b += q if s > 0 else f'<g transform="scale(-1 1)">{q}</g>'
        if i == 0:
            a = cone((36, 78), (50, 128), 9.4, 7.6, PELE) + cone((50, 128), (13, 98), 7.6, 6, PELE) + cone((36, 78), (44, 106), 10.6, 9.4, '#BBD3D9') + cir(9, 95, 8.6, PELE, LINHA, 1.4) + cam('M4 92 L13 90 M4 97 L14 95', LINHA, 1.4)
        else:
            a = cone((37, 78), (50, 130), 9.4, 7.6, PELE) + cone((50, 130), (57, 180), 7.6, 5.6, PELE) + cone((37, 78), (44, 106), 10.6, 9.4, '#BBD3D9') + cam('M52 180 C54 190 66 200 74 196 C76 190 66 184 63 178 Z', LINHA, 1.2, PELE)
        b += espelho(a)
        cama = ret(8, y + 18, 430, 164, BRANCO, PETC, 3, r=14) + ret(18, y + 38, 78, 124, bg, None, r=12)
        o += quadro(0, y, 446, 202, ret(0, y, 446, 202, bg, None, r=0) + cama + poe(28, y + 100, 1.16, b, gira=-90))
        o += ret(456, y, 224, 202, CREME, None, r=12) + ret(456, y, 224, 58, c, None, r=12) + ret(456, y + 30, 224, 28, c, None, r=0)
        o += txt(472, y + 27, t, 18.5, BRANCO, 900, 'start') + txt(472, y + 48, n2, 15, '#F4E9E2' if i else '#CFE0E3', 700, 'start')
        o += txt(472, y + 86, d, 15.4, PET, 800, 'start') + ret(472, y + 148, 192, 40, bg, None, r=9) + txt(568, y + 174, f'resposta motora {r}', 16, c, 900)
    return o


# --------------------------------------------- 46: sustentar é outra história
@fig('forca-tonus-e-reflexos-1', 680, 398)
def _():
    k = 1.06
    omb, qua = (92, 150), (92, 262)
    m = ret(0, 0, 334, 330, PETCC, None, r=0)
    m += ret(48, 282, 100, 12, PET2, None, r=5) + ret(58, 290, 9, 50, PET2, None, r=3) + ret(132, 290, 9, 50, PET2, None, r=3)
    longe = braco((98, 148), (164, 144), (226, 142), k, SOMBRA, '#A3C2CA', .5)
    m += de_lado((96, 90, 0), omb, qua, ((178, 266), (182, 344), 0), ((190, 264), (206, 344), 0), k=k)
    m += longe
    m += lin(94, 143, 306, 143, VE, 2.4, '7 6') + braco(omb, (160, 170), (218, 196), k)
    m += seta(262, 152, 262, 202, CORALE, 6, 17) + txt(262, 226, 'desce', 16.5, CORALE, 900) + txt(284, 130, 'fica', 16.5, VE, 900, 'middle')
    m += cir(270, 278, 46, BRANCO, PETC, 2.4) + recorte(224, 232, 92, 92, 46, poe(262, 318, .52, mao(cor='#F6DCCB')))
    m += curva('M296 250 C314 262 316 284 302 298', 299, 301, 135, CORALE, 4.5, 13)
    o = quadro(0, 0, 334, 330, m) + titulo(0, 334, 'Braços à frente', PET)
    # Mingazzini
    qua, omb = (170, 256), (72, 254)
    q = ret(0, 0, 334, 330, CREME, None, r=0) + ret(12, 278, 310, 12, PET2, None, r=5) + ret(34, 288, 10, 44, PET2, None, r=3) + ret(288, 288, 10, 44, PET2, None, r=3) + ret(4, 254, 48, 24, BRANCO, None, r=9)
    k = 1
    q += perna(qua, (182, 172), (264, 168), -84, k, SOMBRA, '#93B7C0')
    q += poe(32, 238, .3, perfil(), gira=-90) + cone(omb, qua, 20.5, 18.5, ROUPA) + braco(omb, (104, 270), (148, 268), k)
    q += perna(qua, (214, 188), (284, 226), -58, k)
    q += lin(178, 168, 322, 168, VE, 2.4, '7 6') + txt(300, 130, 'fica', 16.5, VE, 900) + seta(306, 178, 306, 214, CORALE, 6, 17) + txt(318, 262, 'desce', 16.5, CORALE, 900, 'end')
    o += quadro(346, 0, 334, 330, poe(346, 0, 1, q)) + titulo(346, 334, 'Mingazzini, de costas', PET)
    o += ret(0, 340, 334, 58, PETCC, None, r=10) + txt(167, 364, 'Palmas para cima, olhos fechados.', 15.4, PET, 900) + txt(167, 385, 'Um desce, e a palma vira para dentro.', 14.4, CORALE, 800)
    o += ret(346, 340, 334, 58, CREME, None, r=10) + txt(513, 364, 'Quadris e joelhos dobrados no ar.', 15.4, PET, 900) + txt(513, 385, 'O lado fraco cai antes do outro.', 14.4, CORALE, 800)
    return o


# --------------------------------------------- 46: cada reflexo, um andar
@fig('forca-tonus-e-reflexos-2', 680, 452)
def _():
    s, X, Y = 1.3, 118, 14
    P = lambda x, y: (round(X + s * x, 1), round(Y + s * y, 1))
    m = poe(X, Y, s, pessoa())
    CX = 322
    o = quadro(0, 0, 236, 452, m)
    niveis = [('C5 e C6', AZUL, 64, 44), ('C7', VE, 134, 32), ('L2 a L4', CORALE, 280, 50), ('S1', OURO, 372, 32)]
    o += ret(CX - 24, 14, 48, 424, AREIA, None, r=22)
    o += txt(CX, 40, 'C', 15, CINZA, 900) + txt(CX, 212, ['T', ''], 15, CINZA, 900) + txt(CX, 356, '', 13)
    for n, c, y, h in niveis:
        o += ret(CX - 24, y - h / 2, 48, h, c, None, r=6)
    pts = [('Bicipital', 'o cotovelo dobra', (-43, 136), 0, 40), ('Estilorradial', 'o cotovelo dobra', (-57, 174), 0, 116), ('Tricipital', 'o cotovelo estica', (47, 128), 1, 192), ('Patelar', 'o joelho estica', (17, 262), 2, 290), ('Aquileu', 'o pé empurra', (15, 312), 3, 372)]
    for n, d, (x, y), k, yc in pts:
        c, yn = niveis[k][1], niveis[k][2]
        a, b = P(x, y)
        dy = {'Bicipital': -9, 'Estilorradial': 9}.get(n, 0)
        o += cam(f'M{a} {b} C{a + 60} {b} {CX - 90} {yn + dy} {CX - 24} {yn + dy}', c, 2.6) + cir(a, b, 8, c, BRANCO, 2.6)
    cards = [(0, 8, ['Bicipital', 'Estilorradial'], 'nos dois, o cotovelo dobra'), (1, 114, ['Tricipital'], 'o cotovelo estica'), (2, 246, ['Patelar'], 'o joelho estica'), (3, 344, ['Aquileu'], 'o pé empurra')]
    for k, y, ns, d in cards:
        n, c, yn, h = niveis[k]
        alt = 94 if len(ns) == 2 else 72
        o += lin(CX + 24, yn, 384, y + alt / 2, c, 2.6) + ret(384, y, 296, alt, CREME, None, r=10) + ret(384, y, 8, alt, c, None, r=4)
        o += txt(406, y + 29, ns, 17.5, PET, 900, 'start') + txt(406, y + (74 if len(ns) == 2 else 53), d, 14.8, CINZA, 700, 'start')
        o += ret(588, y + 12, 80, 30, c, None, r=9) + txt(628, y + 33, n, 15.6, BRANCO, 900)
    return o + txt(384, 436, 'Apagou um: a lesão está naquele andar.', 14.8, PET, 900, 'start')


# ------------------------------------------------- 47: três roupas
@fig('sensibilidade-e-coordenacao-1', 680, 452)
def _():
    W, s, o = 218, .92, ''
    base = pessoa(roupa=False, cabelo=False, cor='#E9D5C3', rosto=False, pesc='#E9D5C3')
    cor = lambda **k: pessoa(roupa=False, cabelo=False, cor=CORAL, rosto=False, pesc=CORAL, **k)
    rosto = cir(-7, 27, 1.9, CABELO, None) + cir(7, 27, 1.9, CABELO, None) + cam('M-5 37 L5 37', CABELO, 1.8)
    casos = [('Bota e luva', 'nos nervos compridos', ['a borda é na perna,', 'e o rosto fica de fora'], AZUL, AZULC),
             ('Linha no tronco', 'na medula', ['tudo abaixo da linha', 'some, dos dois lados'], CORALE, CORALC),
             ('Meio corpo', 'no cérebro, do outro lado', ['a borda é no meio,', 'e o rosto entra junto'], VE, '#E8F8EF')]
    for i, (t, l, d, c, bg) in enumerate(casos):
        x = i * (W + 13)
        X, Y = x + W / 2, 52
        m = ret(x, 0, W, 366, bg, None, r=0) + poe(X, Y, s, base)
        if i == 0:
            m += recorte(x, Y + s * 262, W, 80, 0, poe(X, Y, s, cor(bracos=False))) + recorte(x, Y + s * 170, 62, 40, 0, poe(X, Y, s, cor())) + recorte(x + W - 62, Y + s * 170, 62, 40, 0, poe(X, Y, s, cor()))
            m += seta(x + 20, Y + s * 262, X - 32, Y + s * 262, PET, 3.2, 11) + seta(x + W - 20, Y + s * 262, X + 32, Y + s * 262, PET, 3.2, 11)
        elif i == 1:
            m += recorte(x, Y + s * 118, W, 230, 0, poe(X, Y, s, cor(bracos=False)))
            m += lin(X - 40, Y + s * 118, X + 40, Y + s * 118, PET, 3.4) + seta(x + 16, Y + s * 118, X - 44, Y + s * 118, PET, 3.2, 11)
        else:
            m += recorte(X, Y - 10, W, 330, 0, poe(X, Y, s, cor())) + lin(X, Y - 6, X, Y + s * 330, PET, 2.6, '6 5')
        m += poe(X, Y, s, rosto)
        o += quadro(x, 0, W, 366, m) + titulo(x, W, t, c, h=38)
        o += ret(x, 376, W, 76, CREME, None, r=10) + txt(x + W / 2, 398, l, 14.8, c, 900) + txt(x + W / 2, 420, d, 14.2, PET, 700)
    return o


# ------------------------------------------------- 48: quatro marchas
@fig('marcha-e-sinais-meningeos-1', 680, 560)
def _():
    o = ''
    chao = lambda x, y: lin(x + 14, y + 214, x + 176, y + 214, PET2, 4)
    casos = [('Ceifante', ['um lado só'], ['a perna dura', 'dá a volta', 'para ir à frente'], CORALE, CORALC), ('Parkinsoniana', ['os dois lados'], ['passos miúdos,', 'braços parados,', 'corpo curvado'], AZUL, AZULC),
             ('Escarvante', ['o pé que cai'], ['o joelho sobe', 'demais; a ponta', 'cai e bate', 'no chão'], OURO, AMARC), ('Anserina', ['a bacia que cai'], ['cai do lado', 'do pé que está', 'no ar; o tronco', 'balança'], VE, '#E8F8EF')]
    for i, (t, s2, d, c, bg) in enumerate(casos):
        x, y = (i % 2) * 346, (i // 2) * 284
        m = ret(0, 0, 334, 276, bg, None, r=0) + lin(14, 252, 196, 252, PET2, 4)
        if i == 0:
            b = pessoa(bracos=False, pernas=False)
            lg = cone((14, 184), (15, 250), 15, 10.6, PELE) + cone((15, 250), (15, 312), 10.4, 7, PELE) + eli(18, 320, 13, 6.4, PELE, None) + cone((14, 184), (14.6, 212), 16.4, 14.4, ROUPA2)
            ld = cone((-14, 184), (-34, 248), 15, 10.4, PELE) + cone((-34, 248), (-54, 306), 10.2, 7, PELE) + poe(-58, 314, 1, eli(0, 0, 13, 6.4, PELE, None), gira=-14) + cone((-14, 184), (-23, 212), 16.4, 14.4, ROUPA2)
            br = cone((36, 78), (47, 128), 9.4, 7.6, PELE) + cone((47, 128), (55, 176), 7.6, 5.4, PELE) + eli(56, 184, 6, 9, PELE, None) + cone((36, 78), (42, 106), 10.6, 9.4, '#BBD3D9')
            bd = cone((-36, 78), (-50, 124), 9.4, 7.6, PELE) + cone((-50, 124), (-14, 112), 7.6, 6, PELE) + cir(-9, 110, 8, PELE, LINHA, 1.4) + cone((-36, 78), (-44, 104), 10.6, 9.4, '#BBD3D9')
            m += poe(120, 44, .635, ld + lg + b + br + bd) + curva('M70 256 C44 272 18 256 24 232', 25, 226, -80, CORALE, 5, 15)
        elif i == 1:
            m += de_lado((132, 78, 22), (112, 116), (88, 176), ((110, 206), (92, 238), 0), ((104, 206), (112, 238), 0), ((108, 150), (128, 172)), ((114, 150), (136, 168)), k=.7, corpe2=SOMBRA)
            m += ''.join(eli(24 + 17 * j, 262, 7, 3.4, c, None) for j in range(0, 9))
        elif i == 2:
            m += de_lado((112, 66, 0), (106, 104), (104, 170), ((148, 164), (150, 206), 52), ((102, 206), (98, 239), 0), ((92, 134), (104, 160)), ((122, 134), (138, 154)), k=.68)
            m += seta(182, 186, 182, 144, c, 4.5, 14) + curva('M170 226 C176 232 178 236 178 242', 178, 247, 88, CORALE, 4, 12)
        else:
            b = poe(0, 176, 1, poe(0, -176, 1, pessoa(bracos=False, pernas=False, rosto=False)), gira=-9)
            pa = cone((-14, 186), (-13, 250), 15, 10.6, PELE) + cone((-13, 250), (-13, 312), 10.4, 7, PELE) + eli(-15, 320, 13, 6.4, PELE, None) + cone((-14, 186), (-14, 214), 16.4, 14.4, ROUPA2)
            pb = cone((17, 194), (24, 250), 15, 10.6, PELE) + cone((24, 250), (22, 296), 10.4, 7, PELE) + poe(24, 305, 1, eli(0, 0, 12, 6.4, PELE, None), gira=14) + cone((17, 194), (20, 220), 16.4, 14.4, ROUPA2)
            br = cone((36, 72), (52, 120), 9.4, 7.6, PELE) + cone((52, 120), (64, 164), 7.6, 5.4, PELE) + eli(66, 171, 6, 9, PELE, None) + cone((36, 72), (45, 100), 10.6, 9.4, '#BBD3D9')
            bl = cone((-34, 80), (-58, 122), 9.4, 7.6, PELE) + cone((-58, 122), (-70, 166), 7.6, 5.4, PELE) + eli(-72, 173, 6, 9, PELE, None) + cone((-34, 80), (-47, 104), 10.6, 9.4, '#BBD3D9')
            cab_ = poe(-23.5, 26, 1, cam('M-19 0 C-19 -32 19 -32 19 0 C18 14 10 20 0 20 C-10 20 -18 14 -19 0 Z', None, 0, CABELO), gira=-9)
            m += poe(112, 48, .62, pa + pb + bl + br + b + cab_)
            m += lin(76, 158, 148, 172, CORALE, 4) + lin(76, 158, 156, 158, PET, 2.2, '5 5') + seta(166, 154, 166, 184, CORALE, 4.5, 13)
        m += txt(206, 100, d, 15.4, PET, 800, 'start')
        o += quadro(x, y, 334, 276, poe(x, y, 1, m)) + ret(x, y, 334, 38, c, None, r=12) + ret(x, y + 18, 334, 20, c, None, r=0)
        o += num(x + 24, y + 19, i + 1, BRANCO, c, 12.5, 15.5) + txt(x + 46, y + 25.5, t, 17.5, BRANCO, 900, 'start') + txt(x + 320, y + 25, s2, 14.4, BRANCO, 700, 'end')
    return o


# ------------------------------------------- 48: a mesma corda, dois puxões
@fig('marcha-e-sinais-meningeos-2', 680, 372)
def _():
    o = ''
    mesa = ret(8, 246, 318, 12, PET2, None, r=5) + ret(30, 256, 10, 40, PET2, None, r=3) + ret(292, 256, 10, 40, PET2, None, r=3)
    luva = lambda x, y, g, k=1: poe(x, y, k, cam('M-52 6 L-16 2', '#C99A7B', 20) + eli(0, 0, 21, 11, '#C99A7B', '#8F6448', 1.8) + cam('M8 -6 L24 -4 M8 1 L26 2', '#8F6448', 2), gira=g)
    # Brudzinski
    omb, qua = (110, 218), (202, 226)
    m = ret(0, 0, 334, 296, PETCC, None, r=0) + mesa
    m += perna(qua, (234, 158), (276, 218), 8, .96, SOMBRA, '#93B7C0') + poe(72, 168, .3, perfil(), gira=-42) + cone((84, 190), (98, 210), 9, 10, PELE)
    m += cone(omb, qua, 20, 18, ROUPA) + braco(omb, (142, 236), (182, 236), .96) + perna(qua, (222, 152), (262, 224), 8, .96)
    m += cam('M66 196 C82 212 104 226 140 236 C176 242 204 240 214 226', AMAR, 5)
    m += luva(48, 206, -52) + seta(26, 152, 54, 116, CORALE, 6, 17) + txt(16, 74, ['1. você dobra', 'o pescoço'], 15.4, CORALE, 900, 'start')
    m += curva('M262 176 C264 144 252 126 238 118', 233, 115, 212, CORALE, 5, 15) + txt(326, 84, ['2. quadris e joelhos', 'dobram sozinhos'], 15.4, PET, 900, 'end')
    o += quadro(0, 0, 334, 296, m) + titulo(0, 334, 'Brudzinski: por cima', PET)
    # Kernig
    omb, qua = (100, 220), (194, 226)
    q = ret(0, 0, 334, 296, CORALC, None, r=0) + mesa + ret(16, 222, 50, 24, BRANCO, None, r=9)
    q += cone(qua, (264, 230), 16, 11.4, SOMBRA) + cone((264, 230), (320, 234), 11, 7.4, SOMBRA) + cone(qua, (234, 228), 17, 15, '#93B7C0')
    q += poe(58, 206, .3, perfil(), gira=-90) + cone(omb, qua, 20, 18, ROUPA) + braco(omb, (134, 238), (176, 238), .96)
    q += cam('M62 226 C100 244 160 246 198 240 C214 230 214 190 212 162', AMAR, 5)
    q += perna(qua, (198, 142), (262, 104), -122, .96)
    q += cam('M209 226 C214 200 214 176 211 156', AMAR, 5)
    q += lin(198, 142, 198, 62, PET, 2.2, '6 5') + cam('M262 142 C264 142 266 130 264 122', None, 0)
    q += luva(292, 122, 214, .9) + curva('M280 82 C264 62 244 54 222 54', 216, 54, 180, CORALE, 5, 15)
    q += cir(150, 96, 19, BRANCO, CORALE, 4) + lin(140, 86, 160, 106, CORALE, 4.6) + lin(160, 86, 140, 106, CORALE, 4.6) + txt(126, 92, ['não', 'estica'], 15.4, CORALE, 900, 'end')
    q += txt(172, 184, 'coxa a 90°', 15, PET, 900, 'end') + poe(236, 178, 1, cam('M0 0 L10 6 L4 11 L15 18', CORALE, 3.6)) + txt(258, 196, 'dói', 15.4, CORALE, 900, 'start')
    o += quadro(346, 0, 334, 296, poe(346, 0, 1, q)) + titulo(346, 334, 'Kernig: por baixo', CORALE)
    o += ret(0, 306, 680, 66, AMARC, None, r=10) + lin(22, 339, 62, 339, AMAR, 6) + txt(78, 334, 'A corda é a mesma: as meninges e as raízes, da nuca ao ciático.', 16, PET, 900, 'start') + txt(78, 356, 'Inflamada, ela não aceita ser esticada em nenhuma das pontas.', 14.8, PET, 700, 'start')
    return o
