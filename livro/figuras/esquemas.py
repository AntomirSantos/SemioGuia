"""Esquemas do livro: decisões, comparações e analogias desenhadas."""
import math

from tracos import *  # noqa: F403

VE = '#17724A'


def cartao(x, y, w, h, t, d=None, f=CREME, cor=PET, cd=CINZA, tt=17.5, td=14.3, barra=None, meio=False):
    """Cartão com título e texto curto."""
    a, dx = ('middle', w / 2) if meio else ('start', 16)
    o = ret(x, y, w, h, f, None, r=10)
    if barra:
        o += ret(x, y, 7, h, barra, None, r=3)
    ls = d if isinstance(d, (list, tuple)) else ([d] if d else [])
    alto = 18 + (len(ls) * (td + 3.4) + 4 if ls else 0)
    y0 = y + (h - alto) / 2 + 14
    o += txt(x + dx, round(y0, 1), t, tt, cor, 900, a)
    if ls:
        o += txt(x + dx, round(y0 + td + 8, 1), ls, td, cd, 600, a)
    return o


# ------------------------------------------------ abertura: a régua da RV
@fig('antes-de-comecar-1', 680, 212)
def _():
    o = ''
    X = lambda v: 340 + 300 * math.log10(v) / 1.3
    marcas = [.05, .1, .2, .5, 1, 2, 5, 10, 20]
    cores = ['#234A9E', '#4A70D0', '#B9CCF3', CINZAC, CINZAC, '#FFC9C1', '#FF8C7F', CORALE]
    nomes = [('Diminui', 'muito', BRANCO), ('Diminui', 'bastante', BRANCO), ('Diminui', 'um pouco', PET), None, None, ('Aumenta', 'um pouco', PET), ('Aumenta', 'bastante', PET), ('Aumenta', 'muito', BRANCO)]
    y, h = 62, 62
    for k in range(8):
        a, b = X(marcas[k]), X(marcas[k + 1])
        o += ret(round(a + 1, 1), y, round(b - a - 2, 1), h, cores[k], None, r=9 if k in (0, 7) else 4)
        if nomes[k]:
            n1, n2, c = nomes[k]
            m = (a + b) / 2
            o += txt(m, y + 27, n1, 13.6 if b - a < 72 else 14.6, c, 700) + txt(m, y + 46, '~' + n2, 14 if b - a < 72 else 16, c, 900)
    o += txt(340, y + 27, 'Quase não', 14.6, PET, 700) + txt(340, y + 46, '~muda', 16, PET, 900)
    for v in marcas[1:-1]:
        o += (lin(X(v), y - 6, X(v), y + h + 8, PET, 2.4) if v != 1 else lin(X(v), y - 6, X(v), y + 5, PET, 2.4) + lin(X(v), y + h - 5, X(v), y + h + 8, PET, 2.4)) + txt(X(v), y - 14, str(v).replace('.', ','), 17, PET, 900)
    o += seta(300, 158, 60, 158, AZUL, 4, 14) + seta(380, 158, 620, 158, CORALE, 4, 14)
    o += txt(180, 184, 'o achado afasta a doença', 16, AZUL, 800) + txt(500, 184, 'o achado aproxima a doença', 16, CORALE, 800)
    o += txt(340, 163, 'RV = 1', 15, CINZA, 800)
    o += txt(340, 24, 'razão de verossimilhança', 15, CINZA, 700)
    return o


# --------------------------------------------------- 4: a árvore da família
@fig('antecedentes-e-habitos-1', 680, 350)
def _():
    o, R = '', 21
    par = [((110, 40), (232, 40)), ((424, 40), (546, 40)), ((171, 156), (485, 156))]
    for (x1, y1), (x2, y2) in par:
        o += lin(x1, y1, x2, y2, PET2, 3)
    o += lin(171, 40, 171, 156, PET2, 3) + lin(485, 40, 485, 156, PET2, 3)
    o += lin(328, 156, 328, 226, PET2, 3) + lin(212, 226, 444, 226, PET2, 3) + ''.join(lin(x, 226, x, 262, PET2, 3) for x in (212, 328, 444))

    def alguem(x, y, sexo, cheio, morto, l1, l2, dx=0):
        f = CORAL if cheio else BRANCO
        s = ret(x - R, y - R, 2 * R, 2 * R, f, PET, 3, r=3) if sexo == 'h' else cir(x, y, R + 1, f, PET, 3)
        if morto:
            s += lin(x - R - 9, y + R + 9, x + R + 9, y - R - 9, PET, 3)
        c = CORALE if cheio else PET
        return s + txt(x + dx, y + R + 23, l1, 14.6, c, 800) + txt(x + dx, y + R + 41, l2, 14.6, c, 900 if cheio else 700)

    o += alguem(110, 40, 'h', 1, 1, 'morte súbita', '49 anos', -26) + alguem(232, 40, 'm', 0, 0, 'saudável', '88 anos', 26)
    o += alguem(424, 40, 'h', 0, 1, 'acidente', '60 anos', -26) + alguem(546, 40, 'm', 0, 1, 'AVC', '84 anos', 26)
    o += alguem(171, 156, 'h', 1, 1, 'infarto', '52 anos', -52) + alguem(485, 156, 'm', 0, 0, 'hipertensão', '74 anos', 58)
    o += alguem(212, 283, 'm', 0, 0, 'saudável', '50 anos') + alguem(444, 283, 'h', 0, 0, 'colesterol alto', '43 anos')
    o += alguem(328, 283, 'h', 0, 0, 'seu paciente', '46 anos') + ret(328 - R, 283 - R, 2 * R, 2 * R, AMAR, PET, 3, r=3)
    o += seta(276, 318, 301, 300, PET, 4, 13)
    # as duas perguntas
    o += ret(530, 232, 150, 104, PET, None, r=11) + txt(605, 257, 'Quem já morreu:', 15, BRANCO, 700) + txt(605, 283, 'de quê?', 17, AMAR, 900) + txt(605, 309, 'com que idade?', 17, AMAR, 900)
    # legenda
    o += ret(4, 232, 150, 104, CREME, None, r=11)
    for k, (t, d) in enumerate((('h', 'homem'), ('m', 'mulher'), ('x', 'falecido'), ('c', 'cardiopatia'))):
        y = 252 + 23 * k
        if t == 'm':
            o += cir(25, y, 8, BRANCO, PET, 2.2)
        else:
            o += ret(17, y - 8, 16, 16, CORAL if t == 'c' else BRANCO, PET, 2.2, r=2)
        if t == 'x':
            o += lin(12, y + 12, 38, y - 12, PET, 2.2)
        o += txt(48, y + 5, d, 14.5, PET, 700, 'start')
    return o


# ------------------------------------------- 29: o índice tornozelo-braço
@fig('insuficiencia-arterial-cronica-3', 680, 282)
def _():
    X = lambda v: 24 + v * 395
    o = ret(4, 0, 672, 54, CREME, None, r=10)
    o += txt(22, 34, 'Divida a pressão do tornozelo pela pressão do braço', 17.5, PET, 900, 'start')
    y, h = 124, 46
    for a, b, c in ((0, .5, CORALE), (.5, .8, CORAL), (.8, .9, '#FFB5AC'), (.9, 1.3, VERDE), (1.3, 1.6, AMAR)):
        o += ret(round(X(a) + 1, 1), y, round(X(b) - X(a) - 2, 1), h, c, None, r=6)
    for v in (.5, .8, .9, 1.3):
        o += lin(X(v), y - 5, X(v), y + h + 5, PET, 2.4) + txt(X(v), y - 13, str(v).replace('.', ','), 17, PET, 900)
    o += txt(X(.25), y + 30, 'isquemia ameaçadora', 16.5, BRANCO, 900) + txt(X(.65), y + 30, 'claudicação', 16.5, PET, 900) + txt(X(1.1), y + 30, 'sem sinal de doença', 14.4, BRANCO, 900) + txt(X(1.45), y + 20, ['não', 'compressível'], 14, PET, 900)
    # exemplo
    o += cam(f'M{X(.6) - 11} 88 L{X(.6) + 11} 88 L{X(.6)} 116 Z', None, 0, CORALE) + ret(X(.6) - 76, 62, 152, 28, CORALE, None, r=8) + txt(X(.6), 82, '84 ÷ 140 = 0,6', 16.5, BRANCO, 900)
    # chaves
    o += cam(f'M{X(0) + 2} 182 V192 H{X(.9) - 2} V182', CORALE, 2.6) + txt(X(.45), 214, 'abaixo de 0,9: há doença, mesmo sem queixa', 16, CORALE, 800)
    o += cam(f'M{X(1.3) + 2} 182 V192 H{X(1.6) - 2} V182', '#9A6A00', 2.6)
    o += ret(388, 226, 288, 52, AMARC, None, r=9) + txt(532, 248, ['acima de 1,3 não é saúde:', 'o manguito não fecha a artéria'], 14.6, '#7A5600', 800) + lin(X(1.45), 192, X(1.45), 226, '#9A6A00', 2.6)
    return o


# ------------------------------------------- 44: confrontação e campos
@fig('pares-cranianos-i-a-vi-1', 680, 400)
def _():
    o = ret(0, 0, 680, 186, CREME, None, r=12)
    o += txt(18, 28, 'Vistos de cima: os dois olhos em frente um do outro ficam fechados', 15.5, PET, 900, 'start')

    def cabeca(x, y, s, c):
        """Cabeça vista de cima; `s` = 1 olha para a direita."""
        q = eli(x, y, 32, 38, c, None) + cam(f'M{x + 27 * s} {y - 10} L{x + 45 * s} {y} L{x + 27 * s} {y + 10} Z', None, 0, c)
        q += cir(x + 22 * s, y + 18, 7, BRANCO, PET, 2.4) + cir(x + 24.5 * s, y + 18, 3, PET, None)
        q += lin(x + 14 * s, y - 24, x + 29 * s, y - 12, PET, 4.5)
        return q
    yc = 108
    o += eli(84, yc, 25, 54, PETC, None) + eli(596, yc, 25, 54, PET2, None)
    o += cabeca(98, yc, 1, PELE) + cabeca(582, yc, -1, PELE)
    o += cam('M88 60 Q118 50 132 74', PETC, 13) + eli(127, yc - 21, 11, 14, '#CF9F80', BRANCO, 2, -28)
    o += txt(98, yc + 70, 'paciente', 15.5, PET, 800) + txt(582, yc + 70, 'você', 15.5, PET, 800)
    o += lin(138, yc + 18, 542, yc + 18, PET2, 2.6, '7 6') + txt(340, yc + 40, 'ele olha para o seu olho, e não para a mão', 14.5, CINZA, 700)

    def mao(x, y):
        q = ret(x - 13, y, 26, 22, PETC, None, r=7)
        for k, a in enumerate((-9, -3, 3, 9)):
            q += lin(x + a, y + 4, x + a * 1.35, y - (15 if k in (1, 2) else 11), PETC, 5.4)
        return q
    o += mao(340, 76) + txt(368, 78, 'quantos dedos?', 15, CORALE, 800, 'start')

    # os três retratos do campo
    def campo(x, y, dir_, esq_):
        """Par de campos: dir_ e esq_ dizem o que falta ('tudo', 'E', 'D')."""
        q = ''
        for cx, f in ((x - 37, esq_), (x + 37, dir_)):
            q += cir(cx, y, 31, BRANCO, PET, 3)
            if f == 'tudo':
                q += cir(cx, y, 29.5, PET, None)
            elif f:
                sw = 0 if f == 'E' else 1
                q += cam(f'M{cx} {y - 29.5} A29.5 29.5 0 0 {sw} {cx} {y + 29.5} Z', None, 0, PET)
            q += lin(cx, y - 37, cx, y + 37, CORAL, 2.6, '5 4')
        return q
    y, w = 202, 218
    dados = [('Um olho só', 'a falha cruza a linha', 'Retina ou nervo óptico', '', 'tudo', CORAL), ('As metades de fora', 'nos dois olhos', 'Quiasma: hipófise', 'D', 'E', AMAR), ('A mesma metade', 'nos dois olhos', 'Atrás do quiasma', 'D', 'D', AZUL)]
    for k, (t, d, onde, dd, ee, c) in enumerate(dados):
        x = k * (w + 13)
        o += ret(x, y, w, 198, CREME, None, r=12) + ret(x, y, w, 7, c, None, r=3)
        o += txt(x + w / 2, y + 34, t, 17.5, PET, 900) + txt(x + w / 2, y + 54, d, 14.5, CINZA, 600)
        o += campo(x + w / 2, y + 105, dd, ee)
        o += ret(x + 10, y + 153, w - 20, 34, PET, None, r=8) + txt(x + w / 2, y + 176, onde, 15.5, BRANCO, 800)
    return o


# ----------------------------------------------- 44: a luz que troca de olho
def olho(x, y, pup, r=33, cor=PET2, doente=False):
    q = cam(f'M{x - r * 1.5} {y} Q{x} {y - r * 1.55} {x + r * 1.5} {y} Q{x} {y + r * 1.55} {x - r * 1.5} {y} Z', PET, 3, BRANCO)
    q += cir(x, y, r * .74, cor, None) + cir(x, y, pup, '#12252C', None) + cir(x - pup * .35, y - pup * .35, max(1.6, pup * .22), BRANCO, None)
    if doente:
        q += cam(f'M{x - r * 1.5} {y} Q{x} {y - r * 1.55} {x + r * 1.5} {y} Q{x} {y + r * 1.55} {x - r * 1.5} {y} Z', CORAL, 5, tr='6 6')
    return q


def lanterna(x, y, alvo):
    """Lanterna embaixo, com feixe até `alvo`."""
    ax, ay = alvo
    return cam(f'M{x - 7} {y} L{ax - 19} {ay} L{ax + 19} {ay} L{x + 7} {y} Z', None, 0, AMAR, op=.45) + ret(x - 9, y, 18, 12, AMAR, PET, 2.2, r=3) + ret(x - 6, y + 12, 12, 27, PET, None, r=3)


@fig('pares-cranianos-i-a-vi-2', 680, 384)
def _():
    o = ret(0, 0, 680, 208, CREME, None, r=12)
    o += txt(18, 29, 'O caminho', 17.5, PET, 900, 'start')
    o += lanterna(190, 158, (190, 118)) + olho(190, 104, 8) + olho(490, 104, 8)
    o += ret(262, 24, 156, 48, PET, None, r=10) + txt(340, 45, 'mesencéfalo', 17, BRANCO, 900) + txt(340, 63, 'soma e manda igual', 13.2, '#CFE0E3', 700)
    o += curva('M206 66 C214 44 232 38 254 40', 256, 40, 2, AZUL, 5, 14)
    o += txt(186, 44, 'II entra', 16, AZUL, 900, 'end')
    o += curva('M290 74 C280 100 262 106 246 106', 243, 106, 180, VE, 5, 14) + curva('M390 74 C400 100 418 106 434 106', 437, 106, 0, VE, 5, 14)
    o += txt(340, 118, ['III sai,', 'para os dois'], 16, VE, 900)
    o += txt(490, 160, ['sem luz neste olho,', 'e a pupila fecha igual'], 14.5, CINZA, 700)
    # os dois tempos do teste
    for k, (t, p, c, f, r1, r2) in enumerate((('Luz no olho bom', 7, VE, '#E8F8EF', 'as duas fecham', ''), ('Troca: luz no doente', 16.5, CORALE, CORALC, 'as duas abrem', ''))):
        x = k * 346
        o += ret(x, 222, 334, 162, f, None, r=12) + txt(x + 18, 249, t, 17, c, 900, 'start') + txt(x + 320, 249, 'doente', 14.8, CORALE, 800, 'end')
        ex, dx = x + 102, x + 232
        alvo = ex if k == 0 else dx
        o += lanterna(alvo, 337, (alvo, 306)) + olho(ex, 296, p, 27) + olho(dx, 296, p, 27, doente=True)
        o += txt(dx if k == 0 else ex, 352, r1, 17, c, 900)
    return o


# --------------------------------------------------- 49: o teatro da mente
def ator(x, y, c, braco=0):
    q = lin(x - 7, y - 34, x - 9, y, c, 9) + lin(x + 7, y - 34, x + 9, y, c, 9) + lin(x, y - 62, x, y - 38, c, 25)
    q += lin(x - 12, y - 66, x - 22, y - 40 - braco, c, 7.5) + lin(x + 12, y - 66, x + 22, y - 40 + braco, c, 7.5)
    return q + cir(x, y - 88, 13, c, None)


@fig('fundamentos-do-exame-psiquico-1', 680, 400)
def _():
    o = ret(0, 0, 680, 400, '#123A46', None, r=12)
    o += cam('M60 330 H620 L680 388 Q680 400 668 400 H12 Q0 400 0 388 Z', None, 0, OSSO)
    # cenário ao fundo
    o += ret(76, 96, 528, 234, PETCC, None, r=0)
    o += cam('M430 330 V216 L476 178 L522 216 V330 Z', None, 0, PETC) + ret(462, 268, 28, 62, PET2, None, r=2) + ret(470, 222, 14, 18, AMARC, None, r=2)
    o += cir(560, 158, 24, BRANCO, PETC, 5) + lin(560, 158, 560, 143, PET2, 3.4) + lin(560, 158, 571, 163, PET2, 3.4)
    # luz e holofote
    o += cam('M120 96 L76 330 H604 L560 96 Z', None, 0, AMAR, op=.16)
    o += cam('M334 92 L196 336 Q242 352 288 336 L350 92 Z', None, 0, AMAR, op=.6)
    # cortina
    for a, b in ((0, 1), (680, -1)):
        o += cam(f'M{a} 60 H{a + 84 * b} C{a + 88 * b} 160 {a + 70 * b} 220 {a + 40 * b} 262 C{a + 62 * b} 300 {a + 66 * b} 340 {a + 60 * b} 372 H{a} Z', None, 0, CORALE)
        o += ''.join(cam(f'M{a + d * b} 66 C{a + (d + 2) * b} 160 {a + (d * .8) * b} 220 {a + (d * .55) * b} 262', '#93261A', 3) for d in (24, 46, 66))
    o += cam('M0 12 Q0 0 12 0 H668 Q680 0 680 12 V66 ' + ' '.join(f'Q{680 - 85 * k - 42.5:.1f} 92 {680 - 85 * (k + 1):.0f} 66' for k in range(8)) + ' Z', None, 0, '#A32F21')
    # as três peças deste capítulo
    for x, w, n, a, b in ((26, 200, 1, 'Luz', 'consciência'), (240, 200, 2, 'Holofote', 'atenção'), (454, 200, 3, 'Cenário', 'orientação')):
        o += ret(x, 10, w, 46, BRANCO, None, r=23) + num(x + 25, 33, n, PET, BRANCO, 15, 18)
        o += txt(x + 48, 30, a, 16.5, PET, 900, 'start') + txt(x + 48, 47, b, 14.6, CORALE, 800, 'start')
    # os atores
    nomes = [('memória', ''), ('percepção', ''), ('pensamento', ''), ('humor', '~e afeto'), ('juízo', '~e crítica'), ('vontade', '~e movimento')]
    for k, (a, b) in enumerate(nomes):
        x = (124, 236, 332, 414, 486, 560)[k]
        o += ator(x, 332, CORAL if k == 1 else (PET, PET, PET, PET2, PET, PET2)[k], (0, 26, -6, 10, 0, 18)[k])
        o += txt(x, 362, a, 15.5, PET, 900) + (txt(x, 379, b, 14, PET, 700) if b else '')
    return o


# -------------------------------------- 50: ilusão, alucinação, alucinose
@fig('funcoes-psiquicas-e-seus-disturbios-1', 680, 372)
def _():
    o = ret(190, 0, 300, 46, PET, None, r=23) + txt(340, 29, 'Ela percebeu uma coisa estranha', 16.5, BRANCO, 800)
    o += seta(340, 48, 340, 66, PET, 4, 12)
    o += ret(150, 70, 380, 50, AMARC, None, r=12) + txt(340, 101, '1. Havia mesmo um objeto ali?', 19, PET, 900)
    o += cam('M150 95 H106 V186', PET, 4) + ponta(106, 200, 90, PET, 13) + txt(128, 84, 'sim', 17, VE, 900)
    o += seta(442, 122, 442, 142, PET, 4, 12) + txt(462, 139, 'não', 17, CORALE, 900, 'start')
    o += ret(262, 146, 408, 50, AMARC, None, r=12) + txt(466, 177, '2. Ela sabe que aquilo não é real?', 19, PET, 900)
    o += seta(346, 198, 346, 222, PET, 4, 12) + txt(362, 217, 'não', 17, CORALE, 900, 'start') + seta(574, 198, 574, 222, PET, 4, 12) + txt(590, 217, 'sim', 17, VE, 900, 'start')
    W = 212
    for x, y, h, t, d, c, f, r in ((0, 204, 168, 'Ilusão', ['o objeto existe,', 'e foi deformado'], VE, '#E8F8EF', 'comum em gente sadia'), (240, 226, 146, 'Alucinação', ['nada ali, e ela', 'vive como real'], CORALE, CORALC, 'pesa muito'), (468, 226, 146, 'Alucinose', ['nada ali, e ela', 'estranha o que vê'], AZUL, AZULC, 'procure causa orgânica')):
        o += ret(x, y, W, h, f, None, r=12) + txt(x + W / 2, y + 30, t, 20, c, 900) + txt(x + W / 2, y + 54, d, 15, PET, 700)
        o += ret(x + 10, y + h - 42, W - 20, 32, c, None, r=8) + txt(x + W / 2, y + h - 21, r, 15, BRANCO, 800)
    # o casaco na cadeira
    o += lin(92, 316, 92, 290, PET2, 0.01)
    return o


# ------------------------------------------------- 51: os dois relógios
@fig('escalas-cognitivas-a-beira-do-leito-1', 680, 322)
def _():
    o = ''
    for k, (t, d, c, f) in enumerate((('Normal', 'na ordem, e perto da borda', VE, '#E8F8EF'), ('Anormal', 'os números giram ao contrário', CORALE, CORALC))):
        x = k * 346
        o += ret(x, 0, 334, 322, f, None, r=12) + txt(x + 167, 32, t, 20, c, 900) + txt(x + 167, 53, d, 15, PET, 700)
        cx, cy, R = x + 167, 188, 116
        o += cir(cx, cy, R, BRANCO, PET, 5)
        for n in range(1, 13):
            a = math.radians((n * 30 if k == 0 else -n * 30) - 90)
            r = R - 22 if k == 0 else R - (22, 30, 25, 36, 24, 31, 22, 35, 27, 30, 23, 27)[n - 1]
            o += txt(cx + r * math.cos(a), cy + r * math.sin(a) + 7, str(n), 20, PET if k == 0 else CORALE, 800)
        if k == 0:
            for g, L, e in ((250, 50, 7), (120, 76, 5)):
                a = math.radians(g - 90)
                o += lin(cx, cy, round(cx + L * math.cos(a), 1), round(cy + L * math.sin(a), 1), PET, e)
            o += cir(cx, cy, 7, CORAL, None) + txt(cx, cy - 34, '8h20', 16, CINZA, 800)
        else:
            o += curva('M' + ' L'.join(f'{cx + 44 * math.cos(math.radians(g)):.1f} {cy + 44 * math.sin(math.radians(g)):.1f}' for g in range(-60, -300, -6)), cx + 44 * math.cos(math.radians(-300)), cy + 44 * math.sin(math.radians(-300)), 330, CORAL, 5, 16)
    return o


# ------------------------------------------------ 52: a pressa de cada curva
@fig('delirium-demencia-e-depressao-1', 680, 312)
def _():
    o, W = '', 218
    casos = [('Delirium', 'horas ou dias', 'falha a atenção', CORAL, CORALE, CORALC, lambda t: (1 / (1 + math.exp(-(t - .16) * 48))) * (.70 + .26 * math.sin(t * 25 + 1.2))),
             ('Depressão', 'semanas', 'falha o humor', AZUL, AZUL, AZULC, lambda t: .74 / (1 + math.exp(-(t - .42) * 12))),
             ('Demência', 'meses ou anos', 'falha a memória', PET, PET, PETC, lambda t: .06 + .74 * t ** 1.25)]
    for k, (n, tempo, falha, c, ct, f, g) in enumerate(casos):
        x = k * (W + 13)
        o += ret(x, 0, W, 312, CREME, None, r=12) + txt(x + W / 2, 33, n, 20, ct, 900)
        a, b, base, alt = x + 20, x + W - 18, 214, 150
        p = [(a + (b - a) * i / 240, base - alt * max(0, g(i / 240))) for i in range(241)]
        o += area(p, base, f) + linha(p, c, 4.5) + lin(a, base, b - 6, base, PET, 3) + ponta(b + 4, base, 0, PET, 12)
        o += txt(x + W / 2, base + 26, tempo, 17.5, PET, 900)
        o += ret(x + 12, 258, W - 24, 40, ct, None, r=9) + txt(x + W / 2, 284, falha, 16.5, BRANCO, 900)
    o += txt(116, 60, 'agudo, com curso flutuante', 14, CINZA, 700) + txt(W + 13 + W / 2, 60, 'muitas vezes após uma perda', 14, CINZA, 700) + txt(2 * (W + 13) + W / 2, 60, 'lenta e progressiva', 14, CINZA, 700)
    return o


# ------------------------------------------------- 53: o que o choro estraga
@fig('abordagem-e-anamnese-da-crianca-1', 680, 330)
def _():
    o, W = '', 212
    dados = [('Ainda calma', ['Coração e frequências', 'Abdome e fontanela', 'Pressão arterial'], VE, '#E8F8EF'), ('Começou a chorar', ['pulmão: o choro obriga', 'a respirar fundo;', 'escute nas pausas'], '#7A5600', AMARC), ('Por último', ['ouvido e garganta,', 'e o que incomoda,', 'avisando antes'], CORALE, CORALC)]
    for k, (t, d, c, f) in enumerate(dados):
        x = k * (W + 22)
        o += cam(f'M{x + 10} 0 H{x + W - 8} Q{x + W} 0 {x + W} 10 V148 L{x + W + 17} 165 L{x + W} 182 V320 Q{x + W} 330 {x + W - 8} 330 H{x + 10} Q{x} 330 {x} 320 V10 Q{x} 0 {x + 10} 0 Z', None, 0, f) if k < 2 else ret(x, 0, W, 330, f, None, r=10)
        o += num(x + 28, 30, k + 1, c, BRANCO, 15, 18) + txt(x + 52, 36, t, 17.5, c, 900, 'start')
        cx = x + W / 2
        # o sorvete
        o += cam(f'M{cx - 25} 146 L{cx} 214 L{cx + 25} 146 Z', '#C08A4A', 2.5, '#E8B777') + lin(cx - 15, 150, cx + 9, 190, '#C08A4A', 2) + lin(cx + 15, 150, cx - 9, 190, '#C08A4A', 2)
        if k == 0:
            o += cir(cx, 124, 34, '#FF9C90', None) + cir(cx - 11, 112, 8, '#FFC9C1', None) + cir(cx, 86, 9, CORALE, None)
        elif k == 1:
            o += cam(f'M{cx - 31} 146 Q{cx - 34} 112 {cx} 110 Q{cx + 34} 112 {cx + 31} 146 Q{cx + 27} 166 {cx + 20} 152 Q{cx + 10} 142 {cx + 5} 160 Q{cx - 3} 180 {cx - 9} 156 Q{cx - 18} 144 {cx - 23} 156 Q{cx - 31} 164 {cx - 31} 146 Z', None, 0, '#FF9C90') + eli(cx + 7, 196, 3.6, 5.6, '#FF9C90', None)
        else:
            o += cam(f'M{cx - 25} 146 Q{cx} 138 {cx + 25} 146 Q{cx + 20} 160 {cx + 12} 152 Q{cx + 4} 150 {cx} 166 Q{cx - 8} 154 {cx - 14} 154 Q{cx - 24} 156 {cx - 25} 146 Z', None, 0, '#FF9C90') + eli(cx, 222, 52, 9, '#FF9C90', None)
        o += txt(cx, 262, d, 16, PET, 700)
    return o


# -------------------------------------------- 54: a direção vale mais
@fig('crescimento-sinais-vitais-e-hidratacao-1', 680, 398)
def _():
    X = lambda t: 62 + t * 47
    h = lambda t: 50 + 25 * (1 - math.exp(-1.6 * t)) + 6.3 * t
    dp = lambda t: 2.2 + .5 * t
    Y = lambda t, z: 356 - (h(t) + z * dp(t) - 40) * 2.72
    o = ''
    q = lambda z, a=0, b=10: [(X(a + (b - a) * i / 80), Y(a + (b - a) * i / 80, z(a + (b - a) * i / 80) if callable(z) else z)) for i in range(81)]
    cima, baixo = q(2), q(-2)
    o += cam('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in cima) + ' L' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in reversed(baixo)) + ' Z', None, 0, '#E8F8EF')
    for i in range(0, 11, 2):
        o += lin(X(i), 356, X(i), 350, PET, 2.4) + txt(X(i), 376, str(i), 15, CINZA, 700)
    o += lin(62, 356, 548, 356, PET, 3) + lin(62, 356, 62, 20, PET, 3) + txt(300, 394, 'idade, em anos', 14.5, CINZA, 700)
    o += txt(72, 24, 'estatura', 15, CINZA, 700, 'start')
    o += linha(cima, VERDE, 2.6) + linha(baixo, VERDE, 2.6) + linha(q(0), VERDE, 3.4, tr='9 7')
    for z, s in ((2, 'escore Z: mais 2'), (0, 'escore Z: 0 (média)'), (-2, 'escore Z: menos 2')):
        o += txt(X(10) + 9, Y(10, z) + 5 - (3 if z == -2 else 0), s, 14.2, VE, 800, 'start')
    za = lambda t: 1.35 - 2.5 / (1 + math.exp(-(t - 6.3) * 1.55))
    pa, pb = q(za, .3, 9.6), q(-2.75, .3, 9.6)
    o += linha(pa, CORAL, 5.5) + linha(pb, AZUL, 5.5)
    for t in (1, 2, 3, 4, 5, 6, 7, 8, 9):
        o += cir(X(t), Y(t, za(t)), 5.5, BRANCO, CORAL, 3) + cir(X(t), Y(t, -2.75), 5.5, BRANCO, AZUL, 3)
    o += ret(120, 34, 210, 66, CORALC, None, r=10) + num(143, 57, 'a', CORAL, BRANCO, 14, 18) + txt(166, 63, 'mudou de trilho', 17, CORALE, 900, 'start') + txt(137, 88, 'algo aconteceu: pergunte', 14.5, CORALE, 700, 'start')
    o += lin(330, 78, X(6.1), Y(6.1, za(6.1)) - 12, CORAL, 2.4, '5 5')
    o += ret(392, 266, 252, 66, AZULC, None, r=10) + num(415, 289, 'b', AZUL, BRANCO, 14, 18) + txt(438, 295, 'baixa, e paralela', 17, AZUL, 900, 'start') + txt(409, 320, 'jeito de crescer: observe', 14.5, AZUL, 700, 'start')
    o += lin(420, 264, X(6.6), Y(6.6, -2.75) + 11, AZUL, 2.4, '5 5')
    return o
