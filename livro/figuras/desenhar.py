"""Desenha as figuras próprias do livro. Uso: python3 livro/figuras/desenhar.py [nome …]"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tracos import *  # noqa: E402,F403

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
        s += txt((X(6.6) + X(a)) / 2, y + 25, 'precoce', 16, CORALE, 800) + txt((X(b) + X(17.3)) / 2, y + 25, 'atraso', 16, CORALE, 800)
        return s + txt(X(a) + 12, y + 25, nome, 16.5, BRANCO, 800, 'start')

    def media(x, y, s, a='middle', dx=0):
        return cir(X(x), y, 7.5, AMAR, PET, 2.5) + txt(X(x) + dx, y + 25, s, 14.5, PET, 700, a)

    o += txt(X(6.6), 40, 'Menina', 21, PET, 900, 'start') + faixa(52, 8, 13, 'telarca: broto da mama')
    o += media(9.7, 103, 'média 9,7')
    o += lin(X(9), 168, X(16), 168, PET2, 6) + txt(X(16), 157, 'menarca (primeira menstruação): 9 a 16', 15, PET, 700, 'end')
    o += media(12.2, 168, 'média 12,2')
    o += txt(X(6.6), 226, 'Menino', 21, PET, 900, 'start') + faixa(238, 9, 14, 'aumento do testículo')
    o += media(10.9, 289, 'média 10,9')
    o += lin(X(11.9), 340, X(14.5), 340, PET2, 3, '2 7')
    o += media(11.9, 340, 'pelos pubianos', 'end', 12) + media(12.9, 340, 'axilares', 'middle', 4) + media(14.5, 340, 'faciais', 'middle', 4)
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


# ------------------------------------------- 56: as oito posições do exame
@fig('o-exame-completo-1', 680, 556)
def _():
    W, H, G = 164, 244, 8
    o = ''
    leito = lambda x1, x2, y=128: lin(x1, y, x2, y, PET2, 6)

    def medico(x, y, mx, my, op=.95):
        """Examinador em segundo plano, com um braço até (mx, my)."""
        return (f'<g opacity="{op}">' + cir(x, y - 74, 11, PETC, None) + membro([(x, y - 50), (x, y - 24)], PETC, 20)
                + membro([(x, y - 22), (x, y - 2)], PETC, 14) + membro([(x, y - 54), ((x + mx) / 2, max(y - 40, (y - 54 + my) / 2 + 6)), (mx, my)], PETC, 8) + '</g>')

    def porta():
        d = ret(24, 26, 46, 104, PETCC, PETC, 2.5, 3) + cir(62, 82, 2.5, PET2, None) + leito(14, 150, 132)
        d += cir(102, 38, 12, PET, None) + membro([(101, 60), (99, 88)], PET, 21)
        d += membro([(98, 92), (88, 110), (78, 128)], PET, 11) + membro([(100, 92), (110, 110), (118, 128)], PET, 11)
        d += membro([(100, 58), (86, 78)], PET2, 7) + membro([(102, 58), (118, 76)], PET2, 7)
        return d

    def sentado(x, inc=0):
        """Paciente de perfil, sentado, voltado para a direita; `inc` inclina o tronco."""
        import math as m
        a = m.radians(inc); tx, ty = x + 34 * m.sin(a), 92 - 34 * m.cos(a); hx, hy = x + 58 * m.sin(a) + 2, 92 - 58 * m.cos(a) - 2
        d = cir(round(hx, 1), round(hy, 1), 12, PET, None) + membro([(x, 88), (round(tx, 1), round(ty, 1))], PET, 21)
        d += membro([(x + 2, 95), (x + 32, 95), (x + 33, 122)], PET, 12) + membro([(x + 33, 125), (x + 42, 125)], PET, 8)
        return d

    banco = lambda x1, x2: lin(x1, 106, x2, 106, PET2, 6) + lin(x1 + 8, 108, x1 + 8, 132, PET2, 4) + lin(14, 134, 150, 134, PETC, 3)

    def frente():
        return medico(134, 132, 92, 78) + banco(24, 82) + sentado(56) + membro([(58, 62), (74, 78), (90, 76)], PET2, 7)

    def costas():
        return medico(30, 132, 66, 66) + banco(56, 116) + sentado(88) + membro([(90, 62), (102, 80), (114, 84)], PET2, 7)

    def curva_():
        return medico(134, 132, 92, 74) + banco(20, 78) + sentado(48, 32) + membro([(66, 66), (70, 84), (80, 90)], PET2, 7)

    def cabeceira():
        d = lin(24, 62, 74, 120, PET2, 6) + lin(74, 120, 152, 120, PET2, 6) + lin(74, 122, 74, 134, PET2, 4) + lin(144, 122, 144, 134, PET2, 4)
        d += cir(35, 48, 12, PET, None) + membro([(50, 68), (78, 100)], PET, 21) + membro([(82, 107), (146, 107)], PET, 12)
        d += curva('M96 114 C96 98 90 86 78 78', 76, 77, 212, CORAL, 3, 9)
        return d

    def deitado():
        d = medico(98, 104, 92, 90) + leito(14, 152, 120) + lin(24, 122, 24, 134, PET2, 4) + lin(142, 122, 142, 134, PET2, 4)
        d += cir(28, 100, 12, PET, None) + membro([(52, 105), (88, 105)], PET, 21) + membro([(92, 108), (146, 108)], PET, 12)
        return d

    def lado():
        d = leito(14, 152, 120) + lin(24, 122, 24, 134, PET2, 4) + lin(142, 122, 142, 134, PET2, 4)
        d += cir(30, 96, 12, PET, None) + membro([(54, 102), (88, 102)], PET, 22) + membro([(56, 106), (72, 112)], PET2, 8)
        d += membro([(92, 104), (118, 88), (134, 110)], PET2, 12) + membro([(92, 106), (112, 100), (126, 112)], PET, 12)
        d += curva('M62 74 C76 56 104 56 116 72', 118, 75, 58, CORAL, 3.4, 10)
        return d

    def pe():
        d = leito(30, 134, 134) + cir(82, 34, 12, PET, None) + membro([(82, 58), (82, 82)], PET, 25)
        d += membro([(68, 54), (60, 84)], PET2, 8) + membro([(96, 54), (104, 84)], PET2, 8)
        d += membro([(76, 88), (74, 128)], PET, 11) + membro([(88, 88), (90, 128)], PET, 11)
        return d

    cel = [('Da porta', porta, ['aparência', 'andar e fala', 'peso e altura']),
           ('De frente', frente, ['mãos, pulso, pressão', 'rosto, olhos e boca', 'pescoço, braços']),
           ('De costas', costas, ['pele e coluna', 'pulmão', 'rins e sacro']),
           ('Inclinado', curva_, ['base do coração,', 'depois de soltar o ar']),
           ('Cabeceira', cabeceira, ['jugular: ajuste a altura', 'até ver o topo']),
           ('Deitado', deitado, ['coração, mamas, barriga', 'virilhas, pernas, pés', 'reflexos']),
           ('De lado', lado, ['virado para a esquerda:', 'ponta do coração, com', 'a campânula leve']),
           ('De pé', pe, ['veias, virilha, coluna', 'equilíbrio e marcha', 'pressão aos 3 minutos'])]
    for i, (t, f, its) in enumerate(cel):
        x, y = (i % 4) * (W + G), (i // 4) * (H + G)
        g = ret(0, 0, W, H, CREME, None, r=12) + f'<g transform="translate(0,34)">{f()}</g>'
        g += num(20, 21, i + 1) + txt(39, 27, t, 16.5, PET, 900, 'start')
        g += txt(W / 2, 192, its, 14, CINZA, 700)
        o += f'<g transform="translate({x},{y})">{g}</g>'
    y = 2 * (H + G)
    o += ret(0, y, 680, 44, CORALC, None, r=12) + txt(340, y + 28, 'Por último, e só com motivo e nova licença: genital, exame ginecológico, toque retal', 15.5, CORALE, 800)
    return o


# ---------------------------------------- 57: a queixa que mora longe da doença
@fig('da-queixa-ao-exame-1', 680, 546)
def _():
    o, corpo = '', '#D5E6E9'
    # corpo, de frente
    o += membro([(306, 176), (282, 250), (270, 318)], corpo, 24) + membro([(374, 176), (398, 250), (410, 318)], corpo, 24)
    o += membro([(322, 340), (318, 430), (314, 520)], corpo, 32) + membro([(358, 340), (362, 430), (366, 520)], corpo, 32)
    o += cam('M300 158 Q340 142 380 158 L376 250 Q372 300 378 344 L302 344 Q308 300 304 250 Z', corpo, 14, corpo)
    o += ret(327, 104, 26, 46, corpo, None, r=8) + eli(340, 72, 33, 40, corpo, None)
    # onde dói (coral) e onde mora (petróleo)
    pontos = [(309, 78), (384, 172), (340, 232), (301, 268), (340, 316), (362, 432), (315, 478)]
    fichas = [(0, 34, 'Ouvido normal que dói', ['Dentes, mandíbula', 'e garganta']),
              (450, 100, 'Ombro que se move bem', ['Coração', 'e barriga']),
              (450, 214, 'Boca do estômago', ['Coração: faça', 'o eletrocardiograma']),
              (0, 178, 'Costas', ['Rim, pâncreas', 'e aorta']),
              (0, 306, 'Barriga do menino', ['Testículo: examine', 'a bolsa também']),
              (450, 380, 'Joelho que parece bom', ['Quadril: gire', 'antes de pedir exame']),
              (0, 434, 'Panturrilha ao andar', ['Artéria da perna', 'ou coluna'])]
    for k, ((px, py), (x, y, t, d)) in enumerate(zip(pontos, fichas), 1):
        esq = x < 200
        cx = x + 230 if esq else x
        o += lin(px + (-9 if esq else 9), py, cx, y + 45, CORAL, 1.8)
        o += ret(x, y, 230, 90, CREME, None, r=10)
        o += cir(x + 20, y + 21, 11, CORALE, None) + txt(x + 20, y + 26.5, str(k), 15, BRANCO, 900)
        o += txt(x + 38, y + 27, t, 15, CORALE, 900, 'start')
        o += txt(x + 38, y + 50, d, 15, PET, 700, 'start')
    for k, (px, py) in enumerate(pontos, 1):
        o += cir(px, py, 11, CORALE, BRANCO, 2) + txt(px, py + 5.5, str(k), 14.5, BRANCO, 900)
    return o


import esquemas  # noqa: E402,F401
import graficos  # noqa: E402,F401
import mapas  # noqa: E402,F401
import rostos  # noqa: E402,F401
import membros  # noqa: E402,F401
import posturas  # noqa: E402,F401

if __name__ == '__main__':
    aqui = os.path.dirname(os.path.abspath(__file__))
    quais = sys.argv[1:] or list(FIG)
    # figura que já virou prancha pintada (tem imagem dentro) não é trocada pelo desenho antigo, a menos que seja pedida pelo nome
    pintada = lambda n: os.path.exists(os.path.join(aqui, n + '.svg')) and 'data:image/' in open(os.path.join(aqui, n + '.svg'), encoding='utf-8').read()
    if not sys.argv[1:]:
        quais = [n for n in quais if not pintada(n)]
    for n in quais:
        w, h, f = FIG[n]
        open(os.path.join(aqui, n + '.svg'), 'w', encoding='utf-8').write(svg(w, h, f()))
    print(len(quais), 'figuras desenhadas')
