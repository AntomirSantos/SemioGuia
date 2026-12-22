"""Desenha as figuras próprias do livro. Uso: python3 livro/figuras/desenhar.py [nome …]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tracos import *  # noqa: E402,F403

FIG = {}


def fig(nome, w, h):
    def deco(f):
        FIG[nome] = (w, h, f)
        return f
    return deco


# ------------------------------------------------ 55: a hora da puberdade
@fig('do-recem-nascido-ao-adolescente-1', 680, 430)
def _():
    X = lambda i: 14 + (i - 6.5) * 60.5
    o = ''
    for i in range(7, 18):
        o += lin(X(i), 58, X(i), 384, CINZAC, 1.2) + txt(X(i), 405, str(i), 16, CINZA, 700)
    o += txt(X(12), 425, 'idade, em anos', 14.5, CINZA, 600)

    def faixa(y, a, b, nome):
        s = ret(X(6.6), y, X(a) - X(6.6) - 2, 38, CORALC, None, r=7) + ret(X(b) + 2, y, X(17.3) - X(b) - 2, 38, CORALC, None, r=7)
        s += ret(X(a), y, X(b) - X(a), 38, VERDE, None, r=7)
        s += txt((X(6.6) + X(a)) / 2, y + 25, 'cedo', 16, CORALE, 800) + txt((X(b) + X(17.3)) / 2, y + 25, 'tarde', 16, CORALE, 800)
        return s + txt(X(a) + 12, y + 25, nome, 16.5, BRANCO, 800, 'start')

    def media(x, y, s, a='middle', dx=0):
        return cir(X(x), y, 7.5, AMAR, PET, 2.5) + txt(X(x) + dx, y + 25, s, 14.5, PET, 700, a)

    o += txt(X(6.6), 40, 'Menina', 21, PET, 900, 'start') + faixa(52, 8, 13, 'broto da mama')
    o += media(9.7, 103, 'média 9,7')
    o += lin(X(9), 168, X(16), 168, PET2, 6) + txt(X(16), 157, 'primeira menstruação: 9 a 16', 15, PET, 700, 'end')
    o += media(12.2, 168, 'média 12,2')
    o += txt(X(6.6), 226, 'Menino', 21, PET, 900, 'start') + faixa(238, 9, 14, 'testículo cresce')
    o += media(10.9, 289, 'média 10,9')
    o += lin(X(11.9), 340, X(14.5), 340, PET2, 3, '2 7')
    o += media(11.9, 340, 'pelos no púbis', 'end', 12) + media(12.9, 340, 'na axila', 'middle', 4) + media(14.5, 340, 'no rosto', 'middle', 4)
    return o


# ---------------------------------------------------- 42: toque retal
@fig('toque-retal-1', 680, 390)
def _():
    o = ''
    # posições, em bonecos
    o += ret(8, 8, 262, 176, CREME, None, r=12) + ret(8, 200, 262, 182, CREME, None, r=12)
    o += txt(139, 34, 'De lado (Sims)', 17.5, PET, 800)
    o += lin(26, 146, 252, 146, PET2, 5)
    o += cir(50, 118, 15, PET, None) + membro([(80, 124), (150, 124)], PET, 26)
    o += membro([(152, 126), (196, 92), (222, 128)], PET2, 15) + membro([(150, 128), (186, 112), (208, 134)], PET, 15)
    o += txt(139, 170, 'sobre o lado esquerdo, coxas dobradas', 13, CINZA, 600)
    o += txt(139, 227, 'De joelhos, peito na maca', 17.5, PET, 800)
    o += lin(26, 344, 252, 344, PET2, 5)
    o += cir(56, 322, 15, PET, None) + membro([(84, 316), (168, 262)], PET, 26)
    o += membro([(170, 266), (164, 332)], PET, 16) + membro([(164, 334), (226, 334)], PET, 13)
    o += membro([(88, 322), (64, 336), (40, 336)], PET2, 9)
    o += txt(139, 368, 'rende mais, e constrange mais', 13, CINZA, 600)
    # corte de lado: frente à esquerda
    o += txt(352, 34, 'frente', 16, PET2, 800) + txt(612, 34, 'costas', 16, PET2, 800)
    o += cam('M452 366 C452 330 440 316 446 286 C454 246 476 236 474 196 C472 150 446 122 458 52 L542 52 C534 112 560 150 560 200 C560 250 520 270 514 300 C510 324 514 340 514 366 Z', CORALE, 2.5, '#F6CFC6')
    o += cam('M470 366 C470 332 462 316 468 290 C476 254 496 240 494 196 C492 152 468 122 478 52 L522 52 C514 112 540 150 540 200 C540 246 502 262 496 296 C492 322 496 340 496 366 Z', None, 0, '#FBE9E4')
    o += eli(410, 252, 44, 33, AMAR, PET, 2.5, -18) + txt(408, 257, 'próstata', 14.5, PET, 800)
    # anel do esfíncter
    o += ret(438, 326, 26, 34, CORALE, None, r=8) + ret(502, 326, 26, 34, CORALE, None, r=8)
    # dedo
    o += cam('M484 384 C482 352 477 334 480 312 C485 288 482 270 467 252', PET, 21) + cam('M481 286 C480 272 476 262 467 252', PETC, 12)
    # réguas
    o += lin(592, 360, 592, 92, PET, 2.5) + lin(584, 360, 600, 360, PET, 2.5) + lin(584, 92, 600, 92, PET, 2.5) + lin(584, 264, 600, 264, PET, 2.5)
    o += txt(611, 97, '10 cm', 15.5, PET, 800, 'start') + txt(611, 113, 'o alcance', 13, CINZA, 600, 'start')
    o += txt(611, 269, '3 a 4 cm', 15.5, PET, 800, 'start') + txt(611, 285, 'a próstata', 13, CINZA, 600, 'start')
    o += txt(611, 365, 'entrada', 14.5, PET, 700, 'start')
    o += txt(334, 340, ['anel', '(esfíncter)'], 14, CORALE, 700) + lin(376, 340, 434, 342, CORALE, 1.8)
    return o


# ------------------------------------------- 40: três hérnias, uma linha
@fig('genitalia-masculina-e-hernias-1', 680, 400)
def _():
    # pele: abdome acima, coxa abaixo da linha
    o = cam('M0 0 H420 V420 H0 Z', None, 0, PELEC) + cam('M0 80 L262 268 C300 300 330 330 330 420 H0 Z', None, 0, '#EFD6C6')
    # vasos da coxa e epigástricos
    o += cam('M206 420 C205 340 203 290 201 240', '#C0504A', 13) + cam('M236 420 C236 350 234 300 232 262', '#5F7FA8', 13)
    o += cam('M201 240 C212 200 226 140 230 0', '#C0504A', 5) + cam('M212 240 C222 200 236 140 240 0', '#5F7FA8', 5)
    # canal inguinal e ligamento
    o += cam('M164 158 L318 262', '#FFFFFF', 32, op=.9) + cam('M164 158 L318 262', PETC, 32, op=.6)
    o += lin(48, 112, 322, 306, '#B98B4E', 11)
    # ossos
    o += cir(46, 110, 17, OSSO, PET, 2.5) + eli(338, 318, 26, 18, OSSO, PET, 2.5, 30)
    # anéis
    o += eli(164, 157, 12, 20, BRANCO, PET, 3, -34) + eli(317, 261, 11, 18, BRANCO, PET, 3, -34)
    # hérnias
    o += curva('M126 104 C142 128 158 150 186 172 L300 249 C330 270 346 296 350 340', 351, 358, 84, PET, 8, 19)
    o += seta(300, 128, 276, 214, VERDE, 8, 19)
    o += cir(262, 312, 16, AMAR, PET, 3)
    # nomes
    o += txt(72, 84, 'osso da bacia', 14, PET, 700, 'start') + txt(371, 306, 'púbis', 14, PET, 700, 'start')
    o += txt(100, 206, 'ligamento', 14, '#7A5722', 800, 'end') + lin(104, 201, 140, 181, '#7A5722', 1.8)
    o += txt(270, 48, ['vasos', 'epigástricos'], 14, CINZA, 700, 'start') + lin(266, 46, 244, 52, CINZA, 1.6)
    o += txt(352, 380, 'bolsa', 14, PET, 700)
    o += txt(196, 380, 'artéria', 13, '#8E3630', 700, 'end') + txt(248, 380, 'veia', 13, '#3F5C82', 700, 'start')
    o = recorte(6, 10, 402, 380, 14, o)
    # legenda
    x = 424
    for y, c, n, l in ((14, PET, 'Indireta', ['Entra por cima, percorre o', 'canal e pode descer à bolsa.', 'Por fora dos vasos.']),
                       (146, VERDE, 'Direta', ['Empurra a parede de trás', 'para a frente.', 'Por dentro dos vasos.']),
                       (278, AMAR, 'Femoral', ['Sai embaixo do ligamento,', 'ao lado da veia da coxa.', 'É a que mais prende.'])):
        o += ret(x, y, 250, 108, CREME, None, r=10) + ret(x, y, 9, 108, c, None, r=4)
        o += txt(x + 24, y + 28, n, 19, PET, 900, 'start') + txt(x + 24, y + 51, l, 15, CINZA, 600, 'start')
    return o


if __name__ == '__main__':
    aqui = os.path.dirname(os.path.abspath(__file__))
    quais = sys.argv[1:] or list(FIG)
    for n in quais:
        w, h, f = FIG[n]
        open(os.path.join(aqui, n + '.svg'), 'w', encoding='utf-8').write(svg(w, h, f()))
    print(len(quais), 'figuras desenhadas')
