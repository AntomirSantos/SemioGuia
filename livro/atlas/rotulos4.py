"""Rótulos do lote 3: pessoas em posição de exame. Textos já revisados do livro."""
from placa import *
import sys, json
PL = '../pl/'
def pts(n): return json.load(open(PL + n + '-pts.json'))
def pressao():
    w = 356; p = Placa(680, 446, 'pressao-arterial-1'); g = p.prancha('pa', 0, 0, w, corte=(0, 0, 1, 1)); k = pts('pa')
    a, b = g(k['linhaA']), g(k['linhaB']); y = g(k['cuff'])[1] + 2; p.traco([(84, y), (g(k['cuff'])[0] - 22, y)], CREME, 4, alfa=.8); p.traco([(84, y), (g(k['cuff'])[0] - 22, y)], COR, 1.8, trac='6 4'); p.linhas(6, y - 4, ('altura', 'do coração'), 13.4, COR, 800)
    def marca(alvo, t, n, c=PET): p.traco([alvo, t], CREME, 3.6, alfa=.9); p.traco([alvo, t], c, 1.3); p.cheio(t, n, 11, c)
    q = g(k['mao']); marca((q[0] - 10, q[1] + 2), (q[0] - 62, q[1] + 10), 1); q = g(k['cuff']); marca((q[0] + 20, q[1] - 20), (q[0] + 46, q[1] - 62), 2); q = g(k['fossa']); marca((q[0] + 8, q[1] + 8), (q[0] + 74, q[1] + 52), 3)
    x = 384
    for i, (n, t, ls) in enumerate(((1, 'Braço apoiado', ('palma para cima,', 'sem esforço nenhum')), (2, 'Manguito certo', ('na altura do coração, de 2 a 3 cm', 'acima da fossa cubital (a dobra)')), (3, 'Estetoscópio na fossa cubital', ('sobre a artéria braquial, sem', 'apertar e fora do manguito')))): p.item(x, 118 + i * 92, n, t, ls, PET, tl=14.4)
    p.salva()
def consciencia():
    w = 432; h = w * 460 / 1000 * .90; p = Placa(680, 2 * h + 34, 'consciencia-e-estado-mental-1')
    for i, (n, t, sub, ls, r, c) in enumerate((('consc-flexao', 'Flexão anormal', 'decorticação', ('os antebraços dobram', 'e se fecham sobre', 'o tronco'), 'resposta motora 3', PET), ('consc-extensao', 'Extensão', 'descerebração', ('os quatro membros', 'se esticam, duros,', 'ao longo do corpo'), 'resposta motora 2', COR))):
        y = 6 + i * (h + 22); p.prancha(n, 0, y, w, corte=(0, .05, 1, .95)); x = 456
        p.texto(x, y + 32, t, 18, c, 900); p.texto(x, y + 51, sub, 14, CINZA, 700); p.linhas(x, y + 78, ls, 14, NAN, 600); p.texto(x, y + 146, r, 14.4, c, 900)
    p.salva()
def forca1():
    p = Placa(680, 408, 'forca-tonus-e-reflexos-1'); w1, w2 = 318, 338; X = 342
    p.titulo(0, 15, w1, 'Braços estendidos', PET, 'desvio em pronação'); p.titulo(X, 15, 338, 'Manobra de Mingazzini', PET, 'em decúbito dorsal')
    g = p.prancha('forca-bracos', 0, 30, w1, corte=(0, .01, 1, .99)); k = pts('forca-bracos'); a, b = g(k['maoL']), g(k['maoR']); s = g(k['ombL']); y = a[1] - 26
    p.traco([(s[0] + 48, y), (a[0] + 4, y)], VERDE, 1.8, trac='6 4'); p.texto(a[0] + 4, y - 9, 'fica', 15, VERDE, 900, 'end')
    p.seta([(b[0] + 14, a[1] + 26), (b[0] + 14, b[1] - 12)], COR, 4, cab=12); p.texto(b[0] + 26, (a[1] + b[1]) / 2 + 12, 'desce', 15, COR, 900)
    p.linhas(w1 / 2, 354, ('Palmas para cima, olhos fechados.',), 14, NAN, 700, 'middle'); p.linhas(w1 / 2, 374, ('Um desce e prona: a palma', 'vira para dentro.'), 14, COR, 800, 'middle')
    g = p.prancha('forca-mingazzini', X, 74, w2, corte=(0, 0, 1, .985)); k = pts('forca-mingazzini'); a, b = g(k['torL']), g(k['torR']); j = g(k['joeL']); y = j[1] - 13
    p.traco([(j[0] - 28, y), (a[0] - 14, y)], VERDE, 1.8, trac='6 4'); p.texto(j[0] + 8, y - 9, 'fica', 15, VERDE, 900); u = g(k['pontaL']); v = g(k['pontaR']); p.seta([(v[0] + 8, v[1] - 38), (v[0] + 8, v[1] + 16)], COR, 4, cab=12); p.texto(679, v[1] - 46, 'desce', 15, COR, 900, 'end')
    p.linhas(X + w2 / 2, 354, ('Quadris e joelhos fletidos no ar.',), 14, NAN, 700, 'middle'); p.linhas(X + w2 / 2, 374, ('O lado fraco cai', 'antes do outro.'), 14, COR, 800, 'middle'); p.salva()
def forca2():
    h = 412; p = Placa(680, 452, 'forca-tonus-e-reflexos-2'); f = p.prancha('reflexos-corpo', -14, 0, h * 480 / 1040, corte=(0, 0, 1, 1)); X = 226; w = h * 260 / 1040; g = p.prancha('reflexos-coluna', X, 0, w, corte=(0, 0, 1, 1)); k, c = pts('reflexos-corpo'), pts('reflexos-coluna'); m = X + w / 2
    y = {n: g(q)[1] for n, q in c.items()}; e, r, t, j, a = f(k['bicR']), f(k['rad']), f(k['triL']), f(k['joeL']), f(k['calL'])
    def lin(q, cor, esp=2.2): p.traco(q, CREME, esp + 2.6, curva=True, alfa=.85); p.traco(q, cor, esp, curva=True)
    P_ = lambda q, cor: (p.disco(q, None, 6.6, CREME) if False else None, p.livre(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="6.4" fill="{cor}" stroke="{CREME}" stroke-width="2"/>'))
    bi, pu, tr, pa, aq = (t[0] - 6, t[1] + 3), (f(k['bicR'])[0] * 0 + f((lambda q: (-q[0], q[1], q[2]))(k['rad']))[0] - 3, r[1] - 4), (t[0] + 9, t[1] - 6), (j[0], j[1] + 9), (a[0] + 6, a[1] + 14)
    b56 = (y['C5'] + y['C6']) / 2
    p.bezier(pu, (pu[0] + 1, pu[1] - 20), (bi[0] + 5, bi[1] + 20), bi, AZUL); p.bezier(bi, (bi[0] - 6, bi[1] - 74), (m - 96, b56), (m - 21, b56), AZUL); p.bezier(tr, (tr[0] + 26, tr[1] - 44), (m - 84, y['C7'] + 4), (m - 22, y['C7']), VERDE)
    b24 = y['L3']; p.bezier(pa, (pa[0] + 60, pa[1]), (m - 90, b24), (m - 26, b24), COR); p.bezier(aq, (aq[0] + 60, aq[1] - 4), (m - 96, y['S1'] + 6), (m - 34, y['S1']), OCRE)
    for q, cor in ((bi, AZUL), (pu, AZUL), (tr, VERDE), (pa, COR), (aq, OCRE)): P_(q, cor)
    x = 372
    for yy, yc, dx, cor, ls, raiz, sub in ((38, b56, 20, AZUL, ('Bicipital', 'Estilorradial'), 'C5 e C6', 'flexão do cotovelo, nos dois'), (148, y['C7'], 22, VERDE, ('Tricipital',), 'C7', 'extensão do cotovelo'), (y['L3'] + 2, y['L3'], 26, COR, ('Patelar',), 'L2 a L4', 'extensão do joelho'), (y['S1'] + 34, y['S1'], 34, OCRE, ('Aquileu',), 'S1', 'flexão plantar do pé')):
        n = len(ls); u = (x - 10 - m - dx) * .55; p.bezier((m + dx, yc), (m + dx + u, yc), (x - 10 - u, yy - 2), (x - 10, yy - 2), cor, 1.8); p.linhas(x, yy + 3 - (n - 1) * 9, ls, 16, cor, 900); p.texto(628, yy + 3 - (n - 1) * 9, raiz, 16, cor, 900, 'end'); p.texto(x, yy + 3 + (n - 1) * 10 + 19, sub, 14, CINZA, 600)
    for n, yy, dx in (('C', g((0, 0, 1431))[1], 30), ('T', y['T6'], 34), ('L', g((0, 0, 930))[1], 40), ('S', g((0, 0, 840))[1], 40)): p.texto(m + dx, yy + 5, n, 14, CINZA, 800, 'middle')
    p.texto(340, 446, 'Apagou um: a lesão está naquele andar.', 15.4, PET, 900, 'middle'); p.salva()
def sensibilidade():
    w = 214; h = w * 900 / 520; p = Placa(680, h + 112, 'sensibilidade-e-coordenacao-1'); k = pts('sens')
    for i, (n, t, sub, c, ls) in enumerate((('bota', 'Em bota e luva', 'polineuropatia', AZUL, ('nos nervos compridos: a borda é', 'na perna, e o rosto fica de fora')), ('linha', 'Nível sensitivo', 'lesão da medula', COR, ('tudo abaixo do nível', 'some, dos dois lados')), ('meio', 'Hemicorpo', 'lesão do cérebro', VERDE, ('do lado oposto: a borda é no', 'meio, e o rosto entra junto')))):
        x = i * 233; p.titulo(x, 15, w, t, c); g = p.prancha('sens-' + n, x, 28, w, corte=(0, 0, 1, 1)); m = x + w / 2; y = h + 28
        if n == 'bota':
            yy = g(k['bota'])[1]
            for s in (-1, 1): p.seta([(m + s * 92, yy), (m + s * 40, yy)], c, 3, cab=11)
        if n == 'linha': yy = g(k['linha'])[1]; p.traco([(m - 50, yy), (m + 50, yy)], c, 1.8, trac='6 4'); p.seta([(m - 104, yy), (m - 72, yy)], c, 3, cab=11)
        if n == 'meio': p.traco([(m, 30), (m, y - 2)], c, 1.8, trac='6 4')
        p.texto(m, y + 22, sub, 14.6, c, 900, 'middle'); p.linhas(m, y + 42, ls, 14, CINZA, 600, 'middle')
    p.salva()
def marcha1():
    w, W, Hc = 196, 332, 322; h = w * 760 / 560; p = Placa(680, 2 * Hc - 20, 'marcha-e-sinais-meningeos-1')
    for i, (n, t, sub, c, ls) in enumerate((('ceifante', 'Ceifante', 'um lado só', COR, ('a perna dura', 'dá a volta', 'para ir', 'à frente')), ('parkinson', 'Parkinsoniana', 'os dois lados', AZUL, ('passos miúdos,', 'braços parados,', 'corpo curvado')), ('escarvante', 'Escarvante', 'pé caído', OCRE, ('o joelho sobe', 'demais; a ponta', 'cai e bate', 'no chão')), ('anserina', 'Anserina', 'queda da pelve', VERDE, ('a pelve cai do', 'lado do pé que', 'está no ar; o', 'tronco balança')))):
        x, y = (i % 2) * 348, (i // 2) * Hc; p.cheio((x + 10.4, y + 10), i + 1, 10.4, c); p.texto(x + 28, y + 15, t, 15.6, c, 900); p.texto(x + W - 1, y + 15, sub, 13, CINZA, 700, 'end'); p.traco([(x, y + 25), (x + W, y + 25)], c, 2)
        g = p.prancha('marcha-' + n, x + 2, y + 31, w, corte=(0, 0, 1, 1)); k = pts('marcha-' + n); p.linhas(x + 206, y + 96, ls, 14.6, NAN, 700)
        if n == 'ceifante': a = g(k['pontaR']); p.bezier((a[0] + 4, a[1] - 26), (a[0] - 34, a[1] - 24), (a[0] - 36, a[1] + 1), (a[0] - 14, a[1] + 6), c, 3); p.seta([(a[0] - 16, a[1] + 5.4), (a[0] - 2, a[1] + 8)], c, 3, cab=11)
        if n == 'parkinson':
            a = g(k['pontaL']); b = g(k['pontaR'])
            for j in range(9): u = b[0] - 62 + j * 13.5; p.livre(f'<ellipse cx="{u:.1f}" cy="{y + 31 + h - 3 + (3.4 if j % 2 else -3.4):.1f}" rx="6.4" ry="2.3" fill="{c}"/>')
        if n == 'escarvante': a = g(k['joeR']); b = g(k['pontaR']); p.seta([(a[0] + 22, a[1] + 44), (a[0] + 22, a[1] - 14)], c, 3.4, cab=12); p.seta([(b[0] + 12, b[1] - 24), (b[0] + 10, b[1] + 20)], COR, 3.4, cab=12)
        if n == 'anserina':
            a, b = g(k['quaL']), g(k['quaR']); d = ((b[0] - a[0]), (b[1] - a[1])); m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 7); q = d[1] / d[0]; e = 40; p.traco([(m[0] - e, m[1] - q * e), (m[0] + e + 8, m[1] - q * e)], c, 1.8, trac='5 3.6'); p.traco([(m[0] - e, m[1] - q * e), (m[0] + e, m[1] + q * e)], CREME, 5.4); p.traco([(m[0] - e, m[1] - q * e), (m[0] + e, m[1] + q * e)], COR, 3); p.seta([(m[0] + e + 16, m[1] - q * e), (m[0] + e + 16, m[1] - q * e + 34)], COR, 3.4, cab=12)
    p.salva()
def marcha2():
    p = Placa(680, 372, 'marcha-e-sinais-meningeos-2'); w, X = 332, 348; hb, hk = w * 470 / 900, w * 640 / 900; base = 292
    p.titulo(0, 15, w, 'Brudzinski: por cima', PET); p.titulo(X, 15, w, 'Kernig: por baixo', COR)
    g = p.prancha('mening-brudzinski', 0, base - hb, w, corte=(0, 0, 1, 1)); k = pts('mening-brudzinski'); a = g(k['cabeca']); j = g(k['joe'])
    p.linhas(2, 66, ('1. você flete', 'o pescoço'), 14.6, COR, 900); p.bezier((a[0] - 40, a[1] - 12), (a[0] - 34, a[1] - 42), (a[0] - 14, a[1] - 52), (a[0] + 8, a[1] - 50), COR, 3.2); p.seta([(a[0] + 4, a[1] - 50.4), (a[0] + 22, a[1] - 46)], COR, 3.2, cab=12)
    p.linhas(w - 2, 66, ('2. quadris e joelhos', 'fletem sozinhos'), 14.6, PET, 900, 'end'); p.seta([(j[0] + 6, j[1] - 8), (j[0] + 6, j[1] - 42)], PET, 3.2, cab=12)
    g = p.prancha('mening-kernig', X, base - hk + 2, w, corte=(0, 0, 1, 1)); k = pts('mening-kernig'); q, j, t, c = g(k['qua']), g(k['joe']), g(k['tor']), g(k['coxa'])
    p.traco([(q[0] + 2, j[1] - 20), (q[0] + 2, j[1] - 100)], PET, 1.8, trac='5 4'); p.texto(q[0] - 30, j[1] + 26, 'coxa a 90°', 14.6, PET, 900, 'end')
    import math
    R = math.hypot(t[0] - j[0], t[1] - j[1]) + 58; a0 = math.degrees(math.atan2(j[1] - t[1], t[0] - j[0])); arco = [(j[0] + R * math.cos(math.radians(u)), j[1] - R * math.sin(math.radians(u))) for u in [a0 + 14 + i * (82 - a0 - 14) / 10 for i in range(11)]]; p.traco(arco[:-1], COR, 3.2); p.seta(arco[-3:], COR, 3.2, cab=12); p.texto(q[0] - 10, j[1] - 66, 'não estende', 14.6, COR, 900, 'end')
    p.texto(c[0] + 20, c[1] - 12, 'dói', 16.5, COR, 900)
    p.traco([(2, 330), (34, 330)], '#E2A81C', 6); p.texto(46, 328, 'A corda é a mesma: as meninges e as raízes, da nuca ao ciático.', 14.4, NAN, 900); p.texto(46, 348, 'Inflamada, ela não aceita ser esticada em nenhuma das pontas.', 14, CINZA, 600); p.salva()
def pulsos():
    h = 490; w = h * 600 / 1080; X = 204; p = Placa(680, 494, 'pulsos-arteriais-perifericos-1'); g = p.prancha('pulsos', X, 2, w, corte=(0, 0, 1, 1)); k = pts('pulsos')
    E = ((176, 'braquial', 'Braquial', ('na fossa cubital',)), (236, 'radial', 'Radial', ('punho, lado do polegar',)), (296, 'ulnar', 'Ulnar', ('punho, lado do', 'dedo mínimo')), (372, 'popliteo', 'Poplíteo', ('na fossa poplítea,', 'atrás do joelho')), (446, 'pedioso', 'Pedioso', ('no dorso do pé;', 'varra o pé inteiro')))
    D = ((58, 'carotida', 'Carotídeo', ('um lado de cada vez',)), (166, 'aorta', 'Aorta', ('entre o xifoide', 'e o umbigo')), (252, 'femoral', 'Femoral', ('logo abaixo do', 'ligamento inguinal')), (430, 'tibial', 'Tibial posterior', ('atrás do maléolo', 'medial, no tornozelo')))
    for lado, L in ((-1, E), (1, D)):
        for y, n, t, ls in L:
            a = g(k[n]); x = 164 if lado < 0 else 512; anc = 'end' if lado < 0 else 'start'; b = (x + 8 if lado < 0 else x - 8, y - 5); p.traco([a, b], CREME, 3.8, alfa=.9); p.traco([a, b], PET, 1.4)
            p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="5.4" fill="#FFD75E" stroke="{PET}" stroke-width="1.8"/>'); p.texto(x, y, t, 16, PET, 900, anc); p.linhas(x, y + 18, ls, 13.6, CINZA, 600, anc)
    p.salva()
def toque():
    p = Placa(680, 420, 'toque-retal-1'); w1, X, w2 = 300, 322, 268
    for i, (n, t, s1) in enumerate((('lado', 'Posição de Sims', ('de lado, sobre o esquerdo,', 'coxas fletidas')), ('joelhos', 'Posição genupeitoral', ('peito na maca:', 'rende mais, constrange mais')))):
        y = i * 206; p.titulo(0, y + 15, w1, t, PET); p.prancha('toque-' + n, 0, y + 24, w1, corte=(0, .14, 1, .95)); p.texto(w1 / 2, y + 24 + w1 * 520 / 900 * .81 + 18, ' '.join(s1), 13.6, CINZA, 600, 'middle')
    h = w2 * 900 / 720; g = p.prancha('toque-corte', X, 40, w2, corte=(0, 0, 1, 1)); k = pts('toque-corte'); p.texto(X + 40, 26, 'anterior', 14.4, CINZA, 800, 'middle'); p.texto(X + 214, 26, 'posterior', 14.4, CINZA, 800, 'middle')
    xr = X + w2 + 10; e, q, a = g(k['entrada'])[1], g(k['prostata'])[1], g(k['alcance'])[1]; p.traco([(xr, e), (xr, a)], PET, 2)
    for y, t, s_, c in ((a, '10 cm', ('o alcance',), PET), (q, '3 a 4 cm', ('a próstata',), OCRE), (e, 'margem', ('~anal',), PET)): p.traco([(xr - 6, y), (xr + 6, y)], c, 2.4); p.texto(xr + 12, y + 5, t, 14.4, c, 900); p.linhas(xr + 12, y + 21, s_, 13, CINZA, 600)
    b = g(k['pro']); p.texto(b[0] - 2, b[1] + 5, 'próstata', 14, NAN, 900, 'middle', halo='#FBE3B0'); b = g(k['anel']); t = (X + 20, 344); p.traco([(b[0] - 4, b[1] + 5), (t[0] + 8, t[1] - 16)], CREME, 3.8, alfa=.9); p.traco([(b[0] - 4, b[1] + 5), (t[0] + 8, t[1] - 16)], COR, 1.4); p.linhas(t[0], t[1], ('esfíncter', 'anal'), 14, COR, 800, 'middle'); p.salva()
def completo():
    p = Placa(680, 556, 'o-exame-completo-1'); T = ((1, 'Da porta', ('aparência, andar', 'e fala, peso e altura')), (2, 'De frente', ('mãos, pulso, pressão,', 'rosto, olhos e boca,', 'pescoço, braços')), (3, 'De costas', ('pele e coluna, pulmão,', 'rins e sacro')), (4, 'Tronco inclinado', ('base do coração,', 'depois de soltar o ar')), (5, 'Cabeceira erguida', ('jugular: ajuste a altura', 'até ver o topo')), (6, 'Decúbito dorsal', ('coração, mamas, abdome,', 'virilhas, pernas, pés,', 'reflexos')), (7, 'Decúbito lateral', ('virado para a esquerda:', 'ictus, com a campânula', 'bem leve')), (8, 'De pé', ('veias, virilha, coluna,', 'equilíbrio e marcha,', 'pressão aos 3 minutos')))
    w = 163; dx = (680 - 4 * w) / 3 + w
    for i, (n, t, ls) in enumerate(T):
        x, y = (i % 4) * dx, (i // 4) * 240; g = p.prancha(f'exame-{n}', x, y - (4 if i < 4 else 8), w); yt = y + 172; p.cheio((x + 14, yt), n, 10.5, PET); p.texto(x + 31, yt + 5, t, 15, PET, 900); p.linhas(x + 31, yt + 22, ls, 12.6, CINZA, 600)
        if n == 5: k = pts('exame-5'); a, o = np.array(g(k['pe5'])[:2]), np.array(g(k['dob5'])[:2]); r = np.hypot(*(a - o)) * 1.17; th = np.degrees(np.arctan2(a[1] - o[1], a[0] - o[0])); p.seta([tuple(o + r * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))])) for q in np.linspace(th - 17, th + 17, 9)], COR, 2.2, duas=True)
    p.traco([(0, 492), (680, 492)], COR, 1.4); p.texto(0, 516, 'Por último, e só com motivo e nova licença:', 15, COR, 900); p.texto(0, 537, 'genital, exame ginecológico, toque retal.', 14, NAN, 700); p.salva()
for n in sys.argv[1:]: globals()[n]()
