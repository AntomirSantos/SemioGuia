"""Rótulos do lote 2: cabeça e pescoço. Textos já revisados do livro."""
from placa import *
import sys, json
PL = '../pl/'
def pts(n): return json.load(open(PL + n + '-pts.json'))
def temperatura():
    p = Placa(680, 404, 'temperatura-e-frequencia-respiratoria-1'); g = p.prancha('temperatura', 0, 0, 364, corte=(.045, .015, .955, .985)); k = pts('temperatura')
    p.cheio((g(k['ponta'])[0] + 22, g(k['ponta'])[1] - 6), 1, 11, COR); f = lambda u, v: (364 * (u - .045) / .91, 364 * (v - .015) * 700 / (640 * .91))
    a = f(.565, .343); p.cheio((a[0] + 42, a[1] + 22), 2, 11, PET); p.traco([(a[0] + 31, a[1] + 16), (a[0] + 4, a[1] + 2)], PET, 1.2)
    a = f(.398, .27); p.cheio((a[0] - 44, a[1] + 14), 3, 11, PET); p.traco([(a[0] - 33, a[1] + 11), (a[0] - 3, a[1] + 1)], PET, 1.2)
    a = f(.52, .80); p.cheio(a, 4, 11, PET); p.seta([(a[0], a[1] + 15), (a[0], a[1] + 44)], PET, 2.2)
    x = 394; y = 40
    for n, t, v, ls, c in ((1, 'Axilar', '35,5 a 37 °C', ('o padrão no Brasil; seque antes',), COR), (2, 'Oral', '36 a 37,4 °C', ('muda com comida, bebida e cigarro',), PET), (3, 'Timpânica', 'próxima da retal', ('rápida, mas é a que mais varia',), PET), (4, 'Retal', '36 a 37,5 °C', ('uns 0,5 °C acima da axila',), PET)):
        p.item(x, y, n, t, ls, c, tl=13); p.texto(678, y, v, 14, c, 900, 'end'); y += 90
        if n < 4: p.traco([(x, y - 38), (678, y - 38)], '#E2D8C6', 1.)
    p.salva()
def linfonodos():
    p = Placa(680, 530, 'linfonodos-1'); g = p.prancha('linfo-cabeca', 0, 0, 342, corte=(.03, .015, .97, .965)); kc = pts('linfo-cabeca')
    def ponta(n, q, t, c): p.traco([q, t], CREME, 3.4, alfa=.85); p.traco([q, t], c, 1.2); p.cheio(t, n, 10.6, c)
    for n, a, d, c in ((1, 'occipital', (-52, -14), PET), (2, 'retroauricular', (-26, -34), PET), (3, 'preauricular', (44, -14), PET), (4, 'submandibular', (40, 46), PET), (5, 'submentoniana', (40, 20), PET), (6, 'cervical_profunda', (55, 33), PET), (7, 'cervical_posterior', (-66, 2), PET), (8, 'supraclavicular', (58, 16), COR)):
        q = g(kc[a]); ponta(n, q, (q[0] + d[0], q[1] + d[1]), c)
    W = 176; X = 420; g = p.prancha('linfo-corpo', X, 0, W, corte=(.02, .012, .98, .985)); k = pts('linfo-corpo-R'); L = pts('linfo-corpo-L')
    for n, a, lado, c, dy in ((9, L['infra'], 1, PET, -10), (10, k['axila'], -1, PET, -12), (11, k['cotovelo'], -1, COR, 0), (12, L['virilha'], 1, PET, 0), (13, L['joelho'], 1, PET, 0)):
        q = g(a); t = (X - 22, q[1] + dy) if lado < 0 else (X + W + 26, q[1] + dy); ponta(n, (q[0] + lado * 7, q[1]), t, c)
    y0 = 414; it = ((1, 'occipital', PET), (2, 'retroauricular', PET), (3, 'pré-auricular', PET), (4, 'submandibular', PET), (5, 'submentoniana', PET), (6, 'cervical profunda', PET), (7, 'cervical posterior', PET), (8, 'supraclavicular', COR), (9, 'infraclavicular', PET), (10, 'axilar', PET), (11, 'epitrocleana', COR), (12, 'inguinal', PET), (13, 'poplítea (atrás do joelho)', PET))
    for i, (n, t, c) in enumerate(it): col, li = (0, i) if i < 5 else (1, i - 5) if i < 9 else (2, i - 9); x = (2, 236, 470)[col]; y = y0 + li * 25; p.cheio((x + 9.4, y - 4.6), n, 9.4, c); p.texto(x + 25, y, t, 13.8, c, 800)
    p.salva()
def tireoide():
    p = Placa(680, 424, 'tireoide-e-pescoco-1'); g = p.prancha('tireo-frente', 0, 0, 404, corte=(.02, .025, .98, .985)); k = pts('tireo-frente')
    for n, a, t, c in ((1, 'hioide', (44, 150), PET), (2, 'tireoide', (362, 178), PET), (3, 'cricoide', (30, 214), COR), (4, 'istmo', (374, 262), PET), (5, 'loboD', (44, 286), PET), (6, 'furcula', (356, 336), PET)):
        q = g(k[a]); p.traco([q, t], CREME, 3.6, alfa=.9); p.traco([q, t], c, 1.3); p.disco(q, None, 2.6, c) if False else None; p.cheio(t, n, 11, c)
    y = 168
    for i, (nome, x, cor, l1, l2) in enumerate((('tireo-perfil-a', 428, VERDE, 'linha reta:', '~normal'), ('tireo-perfil-b', 560, COR, 'abaulada:', '~bócio'))):
        h = p.prancha(nome, x, 0, 124, corte=(.0, .02, .92, .98)); q = pts('tireo-perfil-a'); a, b = h(q['cric']), h(q['furc']); e = lambda u: (a[0] + (b[0] - a[0]) * u + 1.5, a[1] + (b[1] - a[1]) * u); p.traco([e(-.22), e(1.12)], CREME, 5, alfa=.8); p.traco([e(-.22), e(1.12)], cor, 2.6, trac='6 4')
        p.texto(x + 60, 208, l1, 14.4, cor, 800, 'middle'); p.texto(x + 60, 226, l2, 15.4, cor, 900, 'middle')
    y = 262
    for n, t, c in ((1, 'osso hioide', PET), (2, 'cartilagem tireoide', PET), (3, 'cartilagem cricoide', COR), (4, 'istmo da tireoide', PET), (5, 'lobo da tireoide', PET), (6, 'fúrcula esternal', PET)):
        p.cheio((440, y - 4.8), n, 10, c); p.texto(458, y, t, 14.4, c, 800); y += 29
    p.salva()
def cranio():
    p = Placa(680, 484, 'cranio-e-face-1'); ce, ct = (.10, .075, .90, .91), (.0, .075, 1., .91); g = p.prancha('face-seios', 14, 30, 288, corte=ce); h = p.prancha('face-atm', 285, 52, 395, corte=ct); k, q = pts('face-seios'), pts('face-atm')
    p.titulo(0, 14, 316, 'Seios paranasais'); p.titulo(364, 14, 316, 'Articulação temporomandibular (ATM)')
    for a, d in ((k['fro'], 0), (k['maxi'], 0)): u, v = g(a); p.seta([(u, v + 27), (u, v - 3)], CREME, 7.5, cab=12); p.seta([(u, v + 25), (u, v - 1)], COR, 3.6, cab=8.5)
    for n, a, t, m in ((1, k['fro'], (-104, -44), (-8, -22)), (2, k['maxi'], (-92, 34), (-5, 18))): u, v = g(a); t = (max(12, u + t[0]), v + t[1]); m = (u + m[0], v + m[1]); p.traco([t, m], CREME, 3.6, alfa=.9); p.traco([t, m], PET, 1.3); p.cheio(t, n, 11, PET)
    a = h(q['fora']); t = (a[0] + 34, a[1] - 62); p.traco([a, t], CREME, 3.6, alfa=.9); p.traco([a, t], COR, 1.5); p.cheio(t, 3, 11, COR)
    a = h(q['dentro']); t = (a[0] - 66, a[1] + 62); p.seta([(t[0] + 8, t[1] - 8), (a[0] - 4, a[1] + 4)], CREME, 6.5, cab=11); p.seta([(t[0] + 8, t[1] - 8), (a[0] - 3, a[1] + 3)], PET, 3., cab=8); p.cheio(t, 4, 11, PET)
    y = 414
    for x, it in ((0, ((1, 'Seio frontal', 'aperte sob o supercílio, para cima', PET), (2, 'Seio maxilar', 'aperte sob o osso zigomático, para cima', PET))), (364, ((3, 'Pela frente', '1 cm à frente do trago', COR), (4, 'Por dentro', 'dedo na entrada do conduto auditivo', PET)))):
        for i, (n, t, l, c) in enumerate(it): p.item(x, y + 45 * i, n, t, (l,), c, tl=13)
    p.salva()
def olhos():
    p = Placa(680, 500, 'olhos-1'); p.titulo(0, 14, 680, 'No escuro', PET, 'as duas pupilas abrem: midríase'); p.imagem(PL + 'olhos-escuro.png', 0, 26, 680, (0, 0, 1, 1)); y = 206; p.titulo(0, y + 6, 680, 'Luz em um olho só', PET, 'as duas pupilas fecham: miose'); yb = 292; p.imagem(PL + 'olhos-luz.png', 0, yb, 680, (0, 0, 1, 1))
    e, d, t = 178., 502., yb + 34; cy = 252
    p.livre(f'<rect x="252" y="{cy - 24}" width="176" height="48" rx="12" fill="{PET}"/>'); p.texto(340, cy - 3, 'mesencéfalo', 15, '#FFFFFF', 900, 'middle'); p.texto(340, cy + 14, 'soma e manda igual', 12.4, '#E3EEF0', 600, 'middle')
    p.seta([(e - 20, t), (e - 14, cy + 6), (246, cy - 6)], OCRE, 3.2, curva=True); p.seta([(292, cy + 26), (280, cy + 62), (e + 24, t + 6)], VERDE, 3.2, curva=True); p.seta([(388, cy + 26), (400, cy + 62), (d - 24, t + 6)], VERDE, 3.2, curva=True)
    p.texto(150, cy - 6, 'a luz entra', 14, OCRE, 800, 'end'); p.linhas(340, cy + 46, ['a ordem', 'sai igual'], 13.6, VERDE, 800, 'middle', 1.15)
    p.item(212, 474, 1, 'direta', ('esta pupila fecha',), VERDE, tl=13); p.item(436, 474, 2, 'consensual', ('a outra fecha junto',), VERDE, tl=13); p.salva()
def mucosas():
    p = Placa(680, 318, 'pele-mucosas-e-faneros-1'); w, v = 214, 233; W, H, mm = 640, 660, .098; bola = ((25.5, -2.6), (31., -13.3), (28.5, -8.3))   # onde cada pergunta se lê (mm do rosto)
    for i, (n, t, c, ls, quais) in enumerate((('normal', 'Normal', VERDE, ('duas cores: a borda é mais', 'vermelha que a parte funda'), (1, 2, 3)), ('palidez', 'Palidez', COR, ('a borda ficou da cor', 'da parte funda'), (2,)), ('ictericia', 'Icterícia', OCRE, ('a esclera (o branco', 'do olho) ficou amarela'), (1,)))):
        x = i * v; p.titulo(x, 14, w, t, c); g = p.imagem(PL + f'mucosa-{n}.png', x, 28, w); q = lambda a, b: g((((a - 32.5) / mm + W / 2) / W, (-(b + 5.5) / mm + H / 2) / H)); d = {1: (13.5, 5.5), 2: (16.5, -20.5), 3: (11.0, -10.)}
        for k in quais: a, m = q(*d[k]), q(*bola[k - 1]); p.traco([a, m], CREME, 3.4, alfa=.95); p.traco([a, m], c if n != 'normal' else PET, 1.3); p.cheio(a, k, 11, c if n != 'normal' else PET)
        p.linhas(x + w / 2, 274, ls, 13.4, CINZA, 600, 'middle', 1.2)
    p.salva()
def ouvido():
    p = Placa(680, 404, 'boca-nariz-e-ouvidos-1'); w = 414; c = (0, 0, 1, 1); g = p.prancha('ouvido', 0, 2, w, corte=c); q = lambda y, z: g((0, y, z))
    a, b = q(-16.5, 1527.5), q(-3.5, 1543.5); p.seta([a, b], CREME, 11, cab=17); p.seta([a, b], PET, 5.5, cab=13); p.cheio((b[0] + 15, b[1] - 8), 1, 12, PET)
    a, b = q(-79, 1497.5), q(-55.5, 1501.2); p.seta([a, b], CREME, 11, cab=17); p.seta([a, b], PET, 5.5, cab=13); p.cheio((a[0] - 9, a[1]), 2, 12, PET)
    a, b = q(-10.5, 1466.5), q(-24.5, 1482.); p.seta([a, b], CREME, 11, cab=17); p.seta([a, b], COR, 5.5, cab=13); p.cheio((a[0] + 9, a[1] + 9), 3, 12, COR)
    for t, m, d, an in (('trago', (-53.0, 1505.5), (-76, 1514.5), 'middle'), ('lóbulo', (-55.5, 1482.), (-74, 1476), 'middle')):
        u, v = q(*m), q(*d); p.traco([(v[0] + 21, v[1] - 4), u], CREME, 3.2, alfa=.9); p.traco([(v[0] + 21, v[1] - 4), u], CINZA, 1.1); p.texto(v[0], v[1], t, 13.4, NAN, 700, an, halo=CREME)
    x = 430; p.item(x, 44, 1, 'Puxe o pavilhão auricular', (), PET, tl=13); p.item(x, 78, 2, 'Aperte o trago', (), PET, tl=13); y = 112
    p.texto(x + 27, y, 'Doeu: é o conduto auditivo.', 14, COR, 800); p.texto(x + 27, y + 18, 'Pense em otite externa.', 13.2, CINZA, 600); p.texto(x + 27, y + 46, 'Não doeu:', 14, VERDE, 800); p.linhas(x + 27, y + 64, ('otite média, ou dor', 'de outro lugar.'), 13.2, CINZA, 600)
    y = 252; p.item(x, y, 3, 'Palpe a mastoide', (), COR, tl=13); p.texto(x + 27, y + 18, 'É o osso atrás da orelha.', 13.2, CINZA, 600); p.texto(x + 27, y + 46, 'Doeu: pense em mastoidite.', 14, COR, 800); p.salva()
def facial():
    p = Placa(680, 396, 'pares-cranianos-vii-a-xii-1'); w, v = 324, 356; ct = (.02, 0, .98, .985)
    for i, (n, t, sub, c, lb, f1, f2) in enumerate((('periferica', 'Paralisia periférica', 'no nervo', COR, (('testa', 'lisa', COR), ('olho', 'não fecha', COR), ('boca', 'torta', COR)), 'Os três andares caíram,', 'do mesmo lado da lesão'), ('central', 'Paralisia central', 'no cérebro', PET, (('testa', 'enruga', VERDE), ('olho', 'fecha', VERDE), ('boca', 'torta', COR)), 'Só o andar de baixo caiu,', 'do lado oposto à lesão'))):
        x = i * v; p.titulo(x, 14, w, t, c, sub); lw = 250; g = p.prancha('facial-' + n, x, 26, lw, corte=ct); k = pts('facial-' + n); q = lambda X, Z: g((X, -150, Z)); meio = q(0, 1566)[0]
        # metade afetada
        a0, a1 = q(0, 1650 if n == 'periferica' else 1541), q(0, 1466); p.traco([a0, a1], CREME, 3., alfa=.6); p.traco([a0, a1], COR, 1.2, trac='4 3.4')
        for (a, b_, cc), z in zip(lb, (1626, 1578, 1510)): u, y = q(80, z); xr = x + 246; p.texto(xr, y - 4, a, 13, CINZA, 600); p.texto(xr, y + 13, b_, 14.6, cc, 800)
        for z in (1602, 1541): u0, u1 = q(-88, z), q(80, z); p.traco([u0, (x + w, u1[1])], CREME, 3.2, alfa=.75); p.traco([u0, (x + w, u1[1])], PET, 1.1, trac='5 4')
        yb = 26 + lw * 640 * (ct[3] - ct[1]) / (560 * (ct[2] - ct[0])) + 24; p.texto(x + w / 2, yb, f1, 14.4, c, 800, 'middle'); p.texto(x + w / 2, yb + 18, '~' + f2, 13.2, CINZA, 600, 'middle')
    p.salva()
def ectoscopia():
    p = Placa(680, 318, 'ectoscopia-1'); w, v = 158, 174; ct = (.03, 0, .97, .985)
    for i, (n, t, c, ls) in enumerate((('atipica', 'Atípica', VERDE, ('nenhum padrão:', 'a maioria de nós')), ('hipocratica', 'Hipocrática', NAN, ('olhos fundos,', 'nariz afilado,', 'lábios finos')), ('cushingoide', 'Cushingoide', COR, ('rosto em lua cheia,', 'traços apagados')), ('basedowiana', 'Basedowiana', PET, ('exoftalmia: olhos', 'salientes e abertos,', 'rosto magro')))):
        x = i * v; p.titulo(x, 14, w, t, c); p.imagem(PL + f'ecto-{n}.png', x, 25, w, ct); p.linhas(x + w / 2, 268, ls, 13.2, CINZA, 600, 'middle', 1.2)
    p.salva()
for n in sys.argv[1:]: globals()[n]()
