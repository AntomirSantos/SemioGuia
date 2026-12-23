"""Mapas da cabeça e do corpo inteiro."""
import math

from corpo import *  # noqa: F403
from esquemas import lanterna, olho
from mapas import OURO, VE, Tronco, ficha, quadro
from tracos import *  # noqa: F403


# ----------------------------------------------- 7: onde pôr o termômetro
@fig('temperatura-e-frequencia-respiratoria-1', 680, 372)
def _():
    T = Tronco(186, 176, 1.28)
    m = T.corpo(tronco(ossos=False, umbigo=False)) + poe(186, 98, 1, cabeca())
    a, b = T.p(-93, 116)
    m += f'<g transform="translate({a} {b}) rotate(58)">' + ret(-52, -6.5, 62, 13, BRANCO, PET, 2.4, r=6.5) + ret(-34, -3, 34, 6, CORAL, None, r=3) + '</g>'
    m += cir(a, b + 2, 19.5, BRANCO, None) + num(a, b + 2, 1, VE, BRANCO, 16, 19)
    m += cir(186, 151, 17, BRANCO, None) + num(186, 151, 2, PET, BRANCO, 14, 17) + cir(253, 106, 17, BRANCO, None) + num(253, 106, 3, PET, BRANCO, 14, 17)
    m += seta(186, 312, 186, 362, PET, 4.5, 15) + cir(186, 300, 17, BRANCO, None) + num(186, 300, 4, PET, BRANCO, 14, 17)
    o = quadro(0, 0, 372, 372, m)
    d = [('Axila', '35,5 a 37 °C', 'o padrão no Brasil; seque antes', VE), ('Boca', '36 a 37,4 °C', 'muda com comida, bebida e cigarro', PET), ('Ouvido', 'próxima da retal', 'rápido, mas é o que mais varia', PET), ('Reto', '36 a 37,5 °C', 'uns 0,5 °C acima da axila', PET)]
    for k, (t, v, s, c) in enumerate(d):
        y = k * 95
        o += ret(384, y, 296, 87, '#E8F8EF' if k == 0 else CREME, None, r=10) + num(410, y + 28, k + 1, c, BRANCO, 14.5, 17)
        o += txt(434, y + 34, t, 18, PET, 900, 'start') + txt(666, y + 34, v, 16, CORALE, 900, 'end') + txt(402, y + 66, s, 14.4, CINZA, 700, 'start')
    return o


# --------------------------------------------- 9: a parede e a fita
def pessoa_lado():
    """Corpo de perfil, voltado para a direita, encostado em x = 0; 330 de altura."""
    o = cam('M8 44 L28 44 L28 64 L6 62 Z', None, 0, SOMBRA)
    o += cam('M6 206 L38 206 C38 236 34 250 33 262 C33 284 28 300 26 316 L12 316 C10 300 2 288 2 268 C2 250 6 236 6 206 Z', None, 0, PELE) + cam('M10 312 L28 312 C36 316 52 318 52 324 L4 324 C2 318 6 314 10 312 Z', None, 0, PELE)
    o += cam('M8 58 C2 66 0 78 1 92 C3 112 8 122 7 142 C3 154 0 164 1 178 C2 196 6 204 6 226 L38 226 C40 206 42 190 40 172 C44 150 46 130 46 112 C46 88 38 66 26 58 Z', None, 0, ROUPA) + cam('M7 158 C2 164 0 170 1 178 C2 196 6 204 5 232 L38 232 C40 206 42 190 40 172 L41 158 Z', None, 0, ROUPA2)
    o += cam('M20 74 C28 100 28 120 26 142 L30 178', ROUPA, 15) + cam('M27 124 L27 142 L31 176', PELE, 11) + eli(32, 183, 6, 9, PELE, None)
    o += cam('M20 72 C27 90 28 106 27 122', '#BBD3D9', 13)
    o += eli(23, 24, 19, 23, PELE, None) + cam('M40 22 L46 31 L40 33 Z', None, 0, PELE)
    o += cam('M38 12 C30 -4 4 -4 3 20 C3 32 6 38 10 42 C14 36 16 30 18 22 C24 18 32 16 38 12 Z', None, 0, CABELO) + cam('M33 24 L38 23', CABELO, 2.2) + cam('M34 37 L40 36', '#B5654F', 1.8)
    return o


@fig('antropometria-e-hidratacao-1', 680, 400)
def _():
    s = 1.06
    m = ret(0, 0, 58, 400, PETC, None, r=0) + lin(0, 386, 330, 386, PET2, 4)
    X, Y = 59, 40
    m += poe(X, Y, s, pessoa_lado())
    m += ret(58, 30, 92, 9, PET, None, r=3)
    pts = [(3, 318, 'calcanhares'), (3, 268, 'panturrilhas'), (1, 176, 'glúteos'), (1, 96, 'escápulas'), (6, 66, 'ombros')]
    for k, (x, y, n) in enumerate(pts, 1):
        gx, gy = X + s * x, Y + s * y
        m += cir(gx, gy, 15, BRANCO, None) + num(gx, gy, k, CORALE, BRANCO, 12.5, 15.5)
        m += lin(gx + 16, gy, 196, gy, CORALE, 2, '3 5') + ret(196, gy - 14, 124, 28, BRANCO, None, r=7) + txt(208, gy + 5.5, n, 15.5, PET, 800, 'start')
    m += txt(160, 40, 'a régua toca a cabeça', 14.5, PET, 800, 'start')
    o = quadro(0, 0, 334, 400, m)
    T = Tronco(513, -268, 1.78)
    q = ret(346, 324, 334, 76, PELE, None, r=0) + T.corpo(tronco(ossos=False, umbigo=False, mamilos=False) + esqueleto(.9) + espelho(cam('M20 326 C26 296 40 280 62 274 C76 270 86 276 91 288', RIB, 10)) + eli(0, 266, 3.6, 5.4, '#C98F78', None))
    ya, yb = 216, 280
    ym = (ya + yb) / 2
    q += cam(f'M{T.p(-83, ym)[0]} {T.p(0, ym)[1]} Q513 {T.p(0, ym)[1] + 18} {T.p(83, ym)[0]} {T.p(0, ym)[1]}', AMAR, 17) + cam(f'M{T.p(-83, ym)[0]} {T.p(0, ym)[1]} Q513 {T.p(0, ym)[1] + 18} {T.p(83, ym)[0]} {T.p(0, ym)[1]}', PET, 1.8, tr='2 8')
    for y, c in ((ya, PET), (yb, PET)):
        q += cir(*T.p(84, y), 8, BRANCO, c, 3)
    q += T.lin(84, ya + 5, 84, ym - 6, CORALE, 3.4) + T.lin(84, ym + 6, 84, yb - 5, CORALE, 3.4)
    o += quadro(346, 0, 334, 400, q)
    o += ret(356, 12, 154, 30, BRANCO, None, r=8) + txt(433, 32, 'última costela', 15.5, PET, 900) + lin(510, 40, T.p(84, ya)[0] - 7, T.p(0, ya)[1] - 6, PET, 2.2)
    o += ret(356, 322, 140, 30, BRANCO, None, r=8) + txt(426, 342, 'crista ilíaca', 15.5, PET, 900) + lin(496, 330, T.p(84, yb)[0] - 8, T.p(0, yb)[1] + 5, PET, 2.2)
    o += ret(356, 100, 108, 48, CORALE, None, r=8) + txt(410, 120, ['no meio,', 'a fita'], 15.5, BRANCO, 900)
    o += txt(T.p(0, 266)[0] + 12, T.p(0, 266)[1] + 6, 'umbigo: não serve', 14.5, PET, 800, 'start')
    return o


# ---------------------------------------------------- 11: os nove postos
def grao(x, y, g=0, c='#5FA64B'):
    return eli(x, y, 6.4, 4.2, c, PET, 1.4, g)


@fig('linfonodos-1', 680, 440)
def _():
    P = lambda x, y: (150 + 1.42 * x, 122 + 1.42 * y)
    m = poe(150, 122, 1.42, cam('M-46 96 C-54 116 -80 124 -110 138 V200 H110 V150 C84 130 40 122 18 98 Z', None, 0, PELE) + cam('M-20 34 C-8 66 14 100 30 130', SOMBRA, 15) + cam('M22 134 C46 126 72 136 108 152', RIB, 8) + perfil(olho=True))
    g = [(-51, 34, 60), (-45, 46, 60), (-29, 4, 80), (-28, 18, 80), (3, 8, 80), (26, 61, 0), (40, 66, 0), (54, 66, 0), (2, 50, 60), (8, 64, 60), (15, 79, 60), (-18, 78, 60), (16, 118, 10), (32, 121, 10)]
    m += ''.join(poe(*P(x, y), 1.42, grao(0, 0, r, CORAL if 115 < y < 122 else '#5FA64B')) for x, y, r in g)
    for n, x, y, c in ((1, -66, 38, PET), (2, -14, -14, PET), (3, 42, 82, PET), (4, -34, 66, PET), (5, 52, 112, CORALE)):
        a, b = P(x, y)
        m += cir(a, b, 17, BRANCO, None) + num(a, b, n, c, BRANCO, 14.5, 17)
    o = quadro(0, 0, 300, 306, m)
    s, X, Y = 1.12, 494, -62
    Q = lambda x, y: (X + s * x, Y + s * y)
    q = poe(X, Y, s, pessoa(rosto=False))
    for x, y, r, c in ((-36, 98, 60, 0), (-34, 108, 60, 0), (36, 98, 120, 0), (34, 108, 120, 0), (-49, 146, 70, 1), (49, 146, 110, 1), (-17, 190, 30, 0), (-9, 196, 30, 0), (17, 190, 150, 0), (9, 196, 150, 0), (-17, 262, 0, 0), (17, 262, 0, 0)):
        q += poe(*Q(x, y), 1.12, grao(0, 0, r, CORAL if c else '#5FA64B'))
    for n, x, y, lx, ly, c in ((6, -36, 98, -92, 92, PET), (7, -49, 146, -104, 146, CORALE), (8, -17, 190, -80, 204, PET), (9, 17, 262, 74, 262, PET)):
        a, b = Q(x, y)
        u, v = Q(lx, ly)
        q += lin(a + (-8 if lx < 0 else 8), b, u, v, c, 2.2) + cir(u, v, 17, BRANCO, None) + num(u, v, n, c, BRANCO, 14.5, 17)
    q += txt(Q(74, 262)[0], Q(0, 262)[1] + 32, 'atrás do joelho', 14, PET, 700)
    o += quadro(312, 0, 368, 306, q)
    nomes = ['occipitais', 'antes e atrás da orelha', 'sob a mandíbula e o queixo', 'cervicais', 'supraclaviculares', 'axilares', 'epitrocleanos', 'inguinais', 'poplíteos']
    for k, n in enumerate(nomes):
        x, y = (0, 250, 488)[k // 3] if k // 3 else 0, 318 + (k % 3) * 42
        w = (240, 228, 192)[k // 3]
        esp = k in (4, 6)
        o += ret(x, y, w, 36, CORALC if esp else CREME, None, r=9) + num(x + 21, y + 18, k + 1, CORALE if esp else PET, BRANCO, 12.5, 15.5) + txt(x + 41, y + 23.5, n, 15, CORALE if esp else PET, 800, 'start')
    return o


# ------------------------------------------------- 28: de cima para baixo
@fig('pulsos-arteriais-perifericos-1', 680, 492)
def _():
    s, X, Y = 1.42, 340, 8
    P = lambda x, y: (round(X + s * x, 1), round(Y + s * y, 1))
    art = '#D9483C'
    lado = cam('M4 74 C10 68 20 68 28 74 C38 84 44 116 48 146 L54 178', art, 3.4) + cam('M48 146 C50 160 53 170 58 180', art, 2.4) + cam('M4 74 C6 64 8 52 9 40', art, 3.2)
    lado += cam('M0 158 C6 168 14 178 17 196 C20 222 20 240 18 260 C17 284 14 300 10 314', art, 3.6) + cam('M18 264 C24 284 22 304 21 318', art, 2.6)
    m = poe(X, Y, s, pessoa() + cam('M0 80 V160', art, 5.4) + espelho(lado))
    o = quadro(200, 0, 280, 492, m, CREME)
    pts = [(9, 46, 'Carotídeo', 'um lado de cada vez', 1), (-46, 134, 'Braquial', 'perto do cotovelo', -1), (0, 128, 'Aorta', 'entre xifoide e umbigo', 1), (-56, 174, 'Radial', 'do lado do polegar', -1), (-51, 181, 'Ulnar', 'do lado do dedo mínimo', -1),
           (17, 194, 'Femoral', 'logo abaixo da virilha', 1), (-18, 262, 'Poplíteo', 'atrás do joelho, o mais difícil', -1), (10, 311, 'Tibial posterior', 'atrás do osso de dentro', 1), (-21, 318, 'Pedioso', 'no dorso; varra o pé inteiro', -1)]
    ys = {'Carotídeo': 52, 'Aorta': 172, 'Femoral': 276, 'Tibial posterior': 420, 'Braquial': 150, 'Radial': 224, 'Ulnar': 292, 'Poplíteo': 366, 'Pedioso': 444}
    for x, y, n, d, l in pts:
        a, b = P(x, y)
        yy = ys[n]
        w = 190
        cx = 490 if l > 0 else 0
        ls = {'Poplíteo': ['atrás do joelho,', 'o mais difícil'], 'Pedioso': ['no dorso; varra', 'o pé inteiro'], 'Ulnar': ['do lado do', 'dedo mínimo'], 'Radial': ['do lado do polegar'], 'Aorta': ['entre o xifoide', 'e o umbigo'], 'Tibial posterior': ['atrás do osso de', 'dentro do tornozelo'], 'Femoral': ['logo abaixo da virilha'], 'Braquial': ['perto do cotovelo'], 'Carotídeo': ['um lado de cada vez']}[n]
        h = 40 + 17 * len(ls)
        o += lin(a + 6 * l, b, cx if l > 0 else cx + w, yy, PET, 2.2) + ret(cx, yy - h / 2, w, h, CREME, None, r=9) + ret(cx + (0 if l > 0 else w - 6), yy - h / 2, 6, h, '#D9483C', None, r=3)
        o += txt(cx + 16, yy - h / 2 + 25, n, 17, PET, 900, 'start') + txt(cx + 16, yy - h / 2 + 45, ls, 14.4, CINZA, 700, 'start')
        o += cir(a, b, 7.5, AMAR, PET, 2.6)
    return o


# ------------------------------------------------------ 8: quatro rostos
@fig('ectoscopia-1', 680, 330)
def _():
    W = 164
    o = ''
    olho_f = ''.join(eli(24 * k, 2, 15, 11, '#A98C78', None) + eli(24 * k, 3, 9, 4.6, BRANCO, None) + cir(24 * k, 3.4, 4, CABELO, None) + cam(f'M{14 * k} -13 Q{24 * k} -17 {36 * k} -10', '#8A7564', 3.4) for k in (-1, 1))
    hipo = cabeca(larg=.9, olhos=False, nariz=False, boca='', cor='#DCC7B3') + olho_f + cam('M1 2 L-4 27 Q0 31 5 28', '#A98C78', 3.2) + cam('M-14 51 H14', '#A46F60', 2.6) + espelho(cam('M46 14 C36 26 34 40 38 52', '#B79C88', 4) + cam('M20 14 Q26 18 32 14', '#A98C78', 2))
    bas = cabeca(larg=.88, olhos=False, boca='reta') + ''.join(eli(23 * k, 0, 13.5, 11.5, BRANCO, LINHA, 1.6) + cir(23 * k, 0, 5.6, CABELO, None) + cam(f'M{10 * k} -23 Q{23 * k} -33 {37 * k} -22', CABELO, 4) for k in (-1, 1))
    cus = cabeca(larg=1.2, olhos=False, boca='', cor=PELE) + ''.join(eli(26 * k, 0, 8.6, 5, BRANCO, None) + cir(26 * k, 0, 4.6, CABELO, None) + cam(f'M{14 * k} -13 Q{26 * k} -19 {39 * k} -13', CABELO, 3.6) + eli(46 * k, 28, 19, 15, '#EE9C8C', None) for k in (-1, 1)) + cam('M-11 50 Q0 54 11 50', '#B5654F', 4) + cam('M-26 70 Q0 82 26 70', LINHA, 2.6)
    casos = [('Atípica', ['nenhum padrão:', 'a maioria de nós'], cabeca(boca='riso'), VE, '#E8F8EF'), ('Hipocrática', ['olhos fundos,', 'nariz afilado,', 'lábios finos'], hipo, CORALE, CORALC), ('Cushingoide', ['rosto redondo,', 'traços apagados'], cus, OURO, AMARC), ('Basedowiana', ['olhos salientes,', 'pálpebras abertas,', 'rosto magro'], bas, PET, PETCC)]
    for k, (n, d, f, c, bg) in enumerate(casos):
        x = k * (W + 8)
        o += quadro(x, 0, W, 330, poe(x + W / 2, 100, .98, f), bg)
        o += ret(x, 206, W, 124, bg, None, r=10) + ret(x + 10, 212, W - 20, 34, c, None, r=9) + txt(x + W / 2, 235, n, 16.5, BRANCO, 900) + txt(x + W / 2, 271, d, 15, PET, 700)
    return o


# ------------------------------------------- 10: um olho, duas perguntas
def olho_puxado(esclera, borda, fundo):
    o = cam('M-92 4 C-70 -78 70 -78 92 4 C80 90 50 112 0 114 C-50 112 -80 90 -92 4 Z', None, 0, PELEC)
    o += cam('M-74 4 Q0 62 74 4 Q66 82 0 88 Q-66 82 -74 4 Z', None, 0, fundo)
    o += cam('M-71 20 Q-56 80 0 84 Q56 80 71 20', borda, 13)
    o += cam('M-78 2 Q0 -66 78 2 Q0 52 -78 2 Z', None, 0, esclera) + cir(0, -4, 25, '#7A5A41', None) + cir(0, -4, 11, '#1E1713', None) + cir(-7, -12, 4.6, BRANCO, None)
    o += cam('M-80 3 Q0 -68 80 3', CABELO, 5) + ''.join(lin(round(80 * t, 1), round(-34 + 34 * t * t * 1.02, 1), round(94 * t, 1), round(-53 + 40 * t * t, 1), CABELO, 2.6) for t in (-.8, -.55, -.28, 0, .28, .55, .8))
    o += cam('M-86 -30 Q0 -96 86 -30', LINHA, 2.6)
    o += cam('M0 100 V150', SOMBRA, 38) + cam('M-11 100 Q0 86 11 100 V110 H-11 Z', None, 0, '#F9E8DD')
    return o


@fig('pele-mucosas-e-faneros-1', 680, 306)
def _():
    W, o = 218, ''
    casos = [('Normal', ['duas cores: a borda é mais', 'vermelha que a parte funda'], BRANCO, '#D8473D', '#F4BDB1', VE, '#E8F8EF'), ('Palidez', ['a borda ficou da cor', 'da parte funda'], BRANCO, '#F4D2C7', '#F6DAD0', CORALE, CORALC), ('Icterícia', ['o branco do olho', 'ficou amarelo'], '#F7DB62', '#D8473D', '#F4BDB1', OURO, AMARC)]
    for k, (n, d, e, b, f, c, bg) in enumerate(casos):
        x = k * (W + 13)
        m = x + W / 2
        o += quadro(x, 0, W, 306, poe(m, 100, 1.02, olho_puxado(e, b, f)), bg)
        o += ret(x, 226, W, 80, bg, None, r=12) + ret(x + 40, 208, W - 80, 36, c, None, r=9) + txt(m, 232, n, 18, BRANCO, 900) + txt(m, 268, d, 15, PET, 700)
        alvos = [(1, -46, -2, -78, -76)] if k == 2 else ([(2, 50, 64, 82, 108)] if k == 1 else [(1, -46, -2, -78, -76), (2, 50, 64, 82, 108), (3, -34, 52, -82, 108)])
        for q, ax, ay, bx, by in alvos:
            A, B, U, V = m + 1.02 * ax, 100 + 1.02 * ay, m + 1.02 * bx, 100 + 1.02 * by
            o += lin(A, B, U, V, PET, 2.4) + cir(A, B, 4, PET, None) + cir(U, V, 17, BRANCO, None) + num(U, V, q, PET, BRANCO, 14.5, 17)
    return o


# --------------------------------------------- 12: quatro pontos do dedo
@fig('cranio-e-face-1', 680, 400)
def _():
    F = lambda x, y: (167 + 1.42 * x, 140 + 1.42 * y)
    seio = cam('M4 -26 C4 -46 34 -50 40 -32 C40 -24 26 -22 4 -26 Z', '#C79A2A', 1.8, AMAR, op=.8) + cam('M14 14 C22 8 42 10 46 20 C46 36 34 42 24 40 C16 36 12 24 14 14 Z', '#C79A2A', 1.8, AMAR, op=.8)
    m = poe(167, 140, 1.42, cabeca() + espelho(seio))
    for x, y0, y1 in ((-22, -8, -23), (30, 56, 41)):
        a, b = F(x, y0)
        m += seta(a, b, a, F(0, y1)[1], CORALE, 6.5, 17)
    for n, x, y in ((1, 22, -36), (2, -30, 26)):
        a, b = F(x, y)
        m += cir(a, b, 17, BRANCO, None) + num(a, b, n, PET, BRANCO, 14.5, 17)
    o = quadro(0, 0, 334, 276, m) + txt(14, 26, 'Seios da face', 17, PET, 900, 'start')
    G = lambda x, y: (506 + 1.42 * x, 140 + 1.42 * y)
    osso = cam('M4 6 C10 4 14 10 12 18 L8 46 C24 54 44 56 58 56 C62 60 60 66 54 66 C34 68 12 66 0 58 C-8 48 -4 22 4 6 Z', LINHA, 1.8, RIB, op=.92)
    q = poe(506, 140, 1.42, perfil() + osso)
    a, b = G(8, 5)
    q += cir(a, b + 1, 17, BRANCO, CORALE, 3.4) + num(a, b + 1, 3, PET, BRANCO, 13, 16)
    a, b = G(-10, 9)
    q += seta(a - 78, b + 18, a - 8, b + 2, CORALE, 5, 15) + cir(a - 92, b + 22, 17, BRANCO, None) + num(a - 92, b + 22, 4, PET, BRANCO, 14.5, 17)
    o += quadro(346, 0, 334, 276, q) + ret(496, 10, 176, 28, BRANCO, None, r=8) + txt(584, 30, 'Junta da mandíbula', 16.4, PET, 900)
    d = [('Frontal', 'aperte sob a sobrancelha, para cima'), ('Maxilar', 'aperte sob a maçã do rosto, para cima'), ('Pela frente', '1 cm à frente do trago'), ('Por dentro', 'dedo na entrada do ouvido')]
    for k, (t, s) in enumerate(d):
        o += ficha((k // 2) * 346, 286 + (k % 2) * 59, 334, 54, k + 1, t, s, PET, CREME, 16.5, 14.4)
    return o


# --------------------------------------------- 13: duas cortinas, um comando
@fig('olhos-1', 680, 384)
def _():
    o = ret(0, 0, 680, 128, '#DCE4E7', None, r=12) + txt(18, 30, 'No escuro', 17.5, PET, 900, 'start') + txt(18, 52, ['sem luz, as duas', 'pupilas abrem'], 14.6, CINZA, 700, 'start')
    o += olho(250, 66, 20, 38) + olho(530, 66, 20, 38)
    o += ret(0, 140, 680, 244, CREME, None, r=12) + txt(18, 170, 'Luz em um olho só', 17.5, PET, 900, 'start')
    o += lanterna(250, 330, (250, 288)) + olho(250, 274, 7.5, 38) + olho(530, 274, 7.5, 38)
    o += ret(312, 156, 156, 48, PET, None, r=10) + txt(390, 177, 'central', 17, BRANCO, 900) + txt(390, 195, 'soma e manda igual', 13.4, '#CFE0E3', 700)
    o += curva('M262 232 C262 198 280 182 304 180', 307, 180, 0, AZUL, 5, 14) + txt(240, 212, 'a luz entra', 15.5, AZUL, 900, 'end')
    o += curva('M352 206 C348 250 330 268 316 272', 313, 273, 170, VE, 5, 14) + curva('M428 206 C432 250 450 268 464 272', 467, 273, 10, VE, 5, 14) + txt(390, 256, ['a ordem', 'sai igual'], 15.5, VE, 900)
    o += ret(22, 316, 200, 54, '#E8F8EF', None, r=9) + num(44, 343, 1, VE, BRANCO, 13, 16) + txt(64, 338, 'direta', 16, VE, 900, 'start') + txt(64, 357, 'esta pupila fecha', 14, PET, 700, 'start')
    o += ret(440, 326, 226, 48, '#E8F8EF', None, r=9) + num(462, 350, 2, VE, BRANCO, 13, 16) + txt(482, 345, 'consensual', 16, VE, 900, 'start') + txt(482, 364, 'a outra fecha junto', 14, PET, 700, 'start')
    return o


# ------------------------------------------------- 14: três toques
@fig('boca-nariz-e-ouvidos-1', 680, 372)
def _():
    m = ret(0, 0, 372, 372, PELEC, None, r=0) + cam('M180 0 H372 V372 H330 C322 300 300 262 296 226 C300 150 262 60 180 30 Z', None, 0, CABELO)
    m += cir(282, 262, 40, 'none', CORAL, 4, '9 7')
    orelha = ('M120 232 C104 214 108 186 122 172 C104 150 100 96 138 66 C178 38 236 56 244 112 C250 158 222 186 210 218 C202 244 200 272 174 278 C148 282 138 258 134 240 Z')
    m += cam(orelha, LINHA, 3, PELE)
    m += cam('M140 92 C166 62 216 74 222 118 C224 154 204 176 194 204 C190 218 186 228 178 236', LINHA, 7) + cam('M158 122 C176 106 196 116 192 142 C188 160 174 168 166 182', LINHA, 6)
    m += eli(146, 190, 17, 21, '#A66C54', None) + cam('M112 176 C130 168 142 180 140 196 C138 210 126 218 112 214 Z', LINHA, 2.4, SOMBRA)
    # setas
    m += seta(226, 66, 268, 26, CORALE, 8, 20) + seta(46, 196, 104, 196, CORALE, 8, 20) + seta(338, 318, 303, 284, CORALE, 8, 20)
    for n, x, y, c in ((1, 288, 24, PET), (2, 28, 196, PET), (3, 350, 334, AMAR)):
        m += cir(x, y, 19, BRANCO, None) + num(x, y, n, c, PET if c == AMAR else BRANCO, 16, 19)
    m += txt(24, 330, 'lóbulo', 14.5, PET, 700, 'start') + lin(70, 324, 150, 272, PET, 2) + txt(24, 158, 'trago', 14.5, PET, 700, 'start') + lin(62, 158, 116, 184, PET, 2)
    o = quadro(0, 0, 372, 372, m)
    o += ret(384, 0, 296, 232, PETCC, None, r=10) + num(410, 30, 1, PET, BRANCO, 14.5, 17) + txt(434, 36, 'Puxe a orelha', 18, PET, 900, 'start') + num(410, 72, 2, PET, BRANCO, 14.5, 17) + txt(434, 78, 'Aperte o trago', 18, PET, 900, 'start')
    o += lin(402, 104, 662, 104, PETC, 2) + txt(402, 134, 'Doeu: é o conduto.', 17, CORALE, 900, 'start') + txt(402, 157, 'Pense em otite externa.', 15, PET, 700, 'start') + txt(402, 190, 'Não doeu:', 16, VE, 900, 'start') + txt(402, 212, 'otite média, ou dor de outro lugar.', 15, PET, 700, 'start')
    o += ret(384, 242, 296, 130, AMARC, None, r=10) + num(410, 272, 3, AMAR, PET, 14.5, 17) + txt(434, 278, 'Palpe o osso de trás', 18, PET, 900, 'start') + lin(402, 298, 662, 298, '#EBD58F', 2) + txt(402, 326, 'Doeu: é a mastoide.', 17, CORALE, 900, 'start') + txt(402, 349, 'Pense em mastoidite.', 15, PET, 700, 'start')
    return o


# ------------------------------------------- 15: quatro degraus no pescoço
@fig('tireoide-e-pescoco-1', 680, 400)
def _():
    m = cam('M0 268 C66 246 98 214 100 170 L92 0 H280 L272 170 C274 214 306 246 372 268 V400 H0 Z', None, 0, PELE) + cam('M70 -10 C80 52 140 74 186 74 C232 74 292 52 302 -10 Z', None, 0, SOMBRA)
    m += ''.join(cam(f'M{186 - k * 78} 60 C{186 - k * 70} 150 {186 - k * 40} 236 {186 - k * 18} 296', SOMBRA, 24) for k in (-1, 1))
    m += ''.join(cam(f'M{186 - k * 16} 312 C{186 - k * 70} 296 {186 - k * 120} 300 {186 - k * 190} 270', RIB, 17) for k in (-1, 1))
    m += ret(171, 210, 30, 92, '#EFF5F6', PET2, 1.6, r=6) + ''.join(cam(f'M173 {y} Q186 {y + 6} 199 {y}', PET2, 3.6) for y in range(250, 300, 12))
    # tireoide
    m += cam('M170 226 C150 236 138 276 126 262 C112 236 124 176 146 158 C158 160 164 190 168 212 L204 212 C208 190 214 160 226 158 C248 176 260 236 246 262 C234 276 222 236 202 226 Z', '#A8372B', 2, '#E2695C')
    # cartilagens
    m += cam('M146 108 L186 122 L226 108 C230 138 218 168 206 178 H166 C154 168 142 138 146 108 Z', PET2, 2, '#D9E8EB') + cam('M186 124 V176', PET2, 2) + ret(162, 186, 48, 17, '#D9E8EB', PET2, 2, r=7)
    m += cam('M142 80 Q186 104 230 80', RIB, 12) + cam('M142 80 Q186 104 230 80', LINHA, 1.2)
    m += cam('M164 322 Q186 342 208 322', PET, 4)
    pts = [(1, 238, 84, 262, 60), (2, 186, 146, 0, 0), (3, 162, 194, 88, 186), (4, 186, 219, 0, 0), (5, 236, 216, 292, 200), (6, 186, 334, 0, 0)]
    for n, x, y, u, v in pts:
        c = CORALE if n in (4, 5) else PET
        if u:
            m += lin(x, y, u, v, c, 2.4)
            x, y = u, v
        m += cir(x, y, 16, BRANCO, None) + num(x, y, n, c, BRANCO, 13.5, 16)
    o = quadro(0, 0, 372, 400, m)
    nomes = [('osso hioide', PET), ('cartilagem tireoide', PET), ('cricoide: o anel', PET), ('istmo, logo abaixo dela', CORALE), ('lobo da tireoide', CORALE), ('fúrcula', PET)]
    for k, (n, c) in enumerate(nomes):
        o += ret(384, k * 33, 296, 29, CREME, None, r=8) + num(402, k * 33 + 14.5, k + 1, c, BRANCO, 11.5, 14.5) + txt(422, k * 33 + 20, n, 15.4, PET, 800, 'start')
    for k, (t, c, bg, d) in enumerate((('reta: normal', VE, '#E8F8EF', 0), ('faz barriga: bócio', CORALE, CORALC, 1))):
        x = 384 + k * 152
        q = cam(f'M{x + 34} 206 L{x + 40} 238 C{x + 44} 250 {x + 78} 246 {x + 82} 252 L{x + 84} 268 ' + (f'L{x + 88} 330 ' if not d else f'C{x + 118} 276 {x + 120} 318 {x + 88} 330 ') + f'C{x + 98} 344 {x + 124} 350 {x + 150} 362 V400 H{x - 10} V206 Z', None, 0, PELE)
        q += lin(x + 84, 268, x + 88, 330, c, 4, None if not d else '6 5') + (cam(f'M{x + 84} 268 C{x + 118} 276 {x + 120} 318 {x + 88} 330', c, 4) if d else '') + cir(x + 84, 268, 6.5, AMAR, PET, 2.4) + cir(x + 88, 330, 6.5, AMAR, PET, 2.4)
        o += quadro(x, 206, 144, 194, q, bg) + ret(x + 6, 364, 132, 30, c, None, r=8) + txt(x + 72, 384, t, 14.6, BRANCO, 900)
    return o


# ------------------------------------------- 45: o rosto em três andares
@fig('pares-cranianos-vii-a-xii-1', 680, 420)
def _():
    o = ''
    ruga = ''.join(cam(f'M10 {y} Q26 {y - 7} 44 {y + 1}', LINHA, 3) for y in (-40, -31, -22))
    fecha = cam('M13 1 Q25 10 38 1', CABELO, 4) + cam('M42 -4 L50 -8 M43 2 L52 2 M42 8 L50 12', LINHA, 2.4) + cam('M12 -9 Q25 -16 39 -9', CABELO, 4)
    aberto = eli(-25, 1, 12, 8, BRANCO, LINHA, 1.6) + cam('M-32 -4 Q-25 -10 -18 -4 Q-25 1 -32 -4 Z', None, 0, CABELO) + cam('M-13 -15 Q-25 -21 -38 -14', CABELO, 4)
    boca = cam('M-19 58 C-6 56 8 52 27 41', '#B5654F', 4.6) + cam('M17 26 Q36 34 33 50', LINHA, 3)
    for k, (t, s, c, bg) in enumerate((('No nervo', 'periférica', CORALE, CORALC), ('No cérebro', 'central', PET, PETCC))):
        x = k * 346
        doente = '<defs><clipPath id="ros"><path d="M-62 -14 C-62 -92 62 -92 62 -14 C62 30 38.4 78 0 78 C-38.4 78 -62 30 -62 -14 Z"/></clipPath></defs>'
        doente += '<g clip-path="url(#ros)">' + ret(-70, -92 if k == 0 else 20, 70, 180, '#C98BA0', None, r=0).replace('/>', ' opacity=".42"/>') + '</g>'
        f = cabeca(olhos=False, boca='') + doente + (ruga if k == 0 else espelho(ruga)) + (fecha + aberto if k == 0 else espelho(fecha)) + boca
        m = poe(x + 124, 182, 1.42, f)
        for y in (-13, 20):
            m += lin(x + 10, 182 + 1.42 * y - (4 if y < 0 else -2), x + 232, 182 + 1.42 * y - (4 if y < 0 else -2), PET, 2.2, '6 6')
        o += quadro(x, 0, 334, 420, m, bg) + ret(x, 0, 334, 44, c, None, r=12) + ret(x, 24, 334, 20, c, None, r=0) + txt(x + 18, 29, t, 19, BRANCO, 900, 'start') + txt(x + 316, 29, s, 16, BRANCO, 700, 'end')
        notas = [('testa', ('lisa', 'enruga'), 122), ('olho', ('não fecha', 'fecha'), 186), ('boca', ('torta', 'torta'), 254)]
        for n, v, y in notas:
            ruim = k == 0 or n == 'boca'
            o += txt(x + 240, y, n, 14.5, CINZA, 800, 'start') + txt(x + 240, y + 20, v[k], 17.5, CORALE if ruim else VE, 900, 'start')
        o += ret(x + 12, 352, 310, 56, BRANCO, None, r=9) + txt(x + 167, 375, ('Os três andares caíram,', 'Só o andar de baixo caiu,')[k], 16, c, 900) + txt(x + 167, 396, ('do mesmo lado da lesão', 'do lado oposto à lesão')[k], 15, PET, 700)
    return o
