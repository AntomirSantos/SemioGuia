"""Rótulos do lote 4: membros. Textos já revisados do livro."""
from placa import *
import sys, json
PL = '../pl/'; G = np.array
def pts(n): return json.load(open(PL + n + '-pts.json'))
def guia(p, a, b, cor=PET, esp=1.3): p.traco([a, b], CREME, 3.8, alfa=.9); p.traco([a, b], cor, esp)


def pulso():
    p = Placa(680, 452, 'frequencia-cardiaca-e-pulso-1'); w = 440; g = p.prancha('i17', 0, 0, w); k = pts('i17'); X = 456
    q = g(k['ind']); guia(p, (q[0] + 4, q[1] + 6), (398, 296), VERDE); p.cheio((406, 300), 1, 11, VERDE)
    import json; po = json.load(open(PL + 'i17-pol.json')); q = g(tuple(po)); guia(p, (q[0] - 24, q[1] - 3), (178, 138), COR); p.cheio((172, 130), 2, 11, COR)
    q = g(k['sulco']); guia(p, (q[0] + 1, q[1]), (398, 238), OCRE); p.cheio((406, 238), 3, 11, OCRE)
    a = g(k['artesq']); p.chamada(12, 404, ('Artéria', 'radial'), (a[0], a[1]), 'start', COR, 15, 900, halo=True); t = g(k['tendao']); p.chamada(330, 416, ('Tendão do flexor', 'radial do carpo'), (t[0], t[1]), 'middle', PET, 15, 900, halo=True)
    p.item(X, 70, 1, 'Quem sente', ('As polpas do indicador e do', 'médio, deitadas na artéria'), VERDE, 16.4, 14); p.item(X, 164, 2, 'Quem só apoia', ('O polegar, atrás do punho:', 'ele tem pulso próprio', 'e engana'), COR, 16.4, 14); p.item(X, 276, 3, 'Onde procurar', ('No sulco entre o tendão', 'do flexor radial do carpo', 'e o rádio'), OCRE, 16.4, 14); p.salva()


def _cab(p, x, w, t, sub, c, y=15): p.texto(x, y, t, 15.6, c, 900); p.texto(x + w, y, sub, 13, CINZA, 700, 'end') if sub else None; p.traco([(x, y + 10), (x + w, y + 10)], c, 2)


def arterial1():
    p = Placa(680, 402, 'insuficiencia-arterial-cronica-1'); w = 332; h = w * 780 / 860; X = 348; _cab(p, 0, w, 'Palidez à elevação', 'a 90°, por 1 min', AZUL); _cab(p, X, w, 'Rubor pendente', 'sentado na maca', COR)
    g = p.prancha('elev-erguida', 0, 30, w); k = pts('elev-erguida'); a = g(k['quadril']); n = 26; r = 62; cx, cy = a[0] + 2, a[1] - 4
    arc = [(cx + r * np.cos(t), cy - r * np.sin(t)) for t in np.linspace(.10, 1.30, n)]; p.seta(arc, AZUL, 2.6, curva=False, cab=10); p.texto(cx + r + 6, cy - 34, '90°', 17, AZUL, 900)
    t = g(k['tor']); p.chamada(t[0] - 40, t[1] - 4, ('branca,', 'a outra não'), (t[0] - 6, t[1] + 14), 'end', cor=PET, tam=14.4, peso=800, corl=PET, halo=True)
    p.linhas(0, 30 + h + 20, ('O pouco sangue desce,', 'e a planta empalidece.'), 14.6, NAN, 700)
    g = p.prancha('elev-pendurada', X, 30, w); k = pts('elev-pendurada'); t = g(k['tor']); p.chamada(X + 181, t[1] - 14, ('vermelho-', 'escura'), (t[0] - 5, t[1] - 4), 'end', cor=COR, tam=13.4, peso=800, corl=COR, halo=True)
    q = g(k['quadril']); b = (t[0] - 26, t[1] - 78); p.linhas(X, 30 + h + 20, ('Ele volta de uma vez,', 'em vasos já dilatados.'), 14.6, NAN, 700); p.salva()


def arterial2():
    p = Placa(680, 418, 'insuficiencia-arterial-cronica-2'); w = 332; h = w * 700 / 780; X = 348; _cab(p, 0, w, 'Úlcera arterial', 'pontas e apoios', COR); _cab(p, X, w, 'Úlcera venosa', 'acima do maléolo', AZUL)
    g = p.prancha('ulcera-arterial', 0, 30, w); k = pts('ulcera-arterial')
    for n, t, d, anc in (('dedos', 'dedos', (6, -62), 'middle'), ('borda', 'borda lateral', (6, -96), 'start'), ('calcanhar', 'calcanhar', (52, -16), 'start')):
        q = g(k[n]); e = (q[0] + d[0], q[1] + d[1]); p.traco([(q[0], q[1]), e], CREME, 3.8, alfa=.9); p.traco([(q[0], q[1]), e], COR, 1.3); p.texto(e[0] + (3 if anc == 'start' else 0), e[1] - 5, t, 14.4, COR, 800, anc, halo=True)
    p.linhas(0, 30 + h + 22, ('Fundo com necrose. Dói muito.', 'Pior deitado, melhor com a perna', 'para baixo.'), 14.4, NAN, 700)
    g = p.prancha('ulcera-venosa', X, 30, w); k = pts('ulcera-venosa')
    for n, ls, x, y, c in (('ferida', ('úlcera rasa,', 'acima do', 'maléolo medial'), 4, 64, AZUL), ('escura', ('dermatite ocre:', 'pele escura'), 4, 148, OCRE), ('osso', ('maléolo', 'medial'), 4, 210, PET)):
        q = g(k[n]); p.chamada(X + x + max(largura(t, 14.2, 800) for t in ls), y, ls, (q[0], q[1]), 'end', cor=c, tam=14.2, peso=800, corl=c, halo=True)
    p.linhas(X, 30 + h + 22, ('Rasa e úmida. Dói menos.', 'Melhor deitado, pior com a perna', 'para baixo.'), 14.4, NAN, 700); p.salva()


def venosa():
    p = Placa(680, 412, 'doenca-venosa-cronica-e-trombose-1'); w = 442; g = p.prancha('fita', 0, 0, w); k = pts('fita'); a, b = g(k['tubR']), g(k['fitaR']); e = g(k['dirR'])[0] - 22
    for q in (a, b): p.traco([(e - 5, q[1]), (q[0] if q is a else e + 14, q[1])], PET, 1.1, trac='4 3' if q is a else None)
    p.seta([(e, a[1] + 1), (e, b[1] - 1)], PET, 2., duas=True, cab=8); p.texto(e - 9, (a[1] + b[1]) / 2 + 5, '10 cm', 15.4, PET, 900, 'end'); p.cheio(a, 1, 9.4, VERDE); p.disco(g(k['tubL']), '', 5, VERDE)
    q = g(k['dirR']); p.texto(q[0] - 12, q[1] + 26, '36 cm', 17, PET, 900, 'end'); q = g(k['estL']); p.texto(q[0] + 3, q[1] - 30, '39 cm', 17, COR, 900); q = g(k['panLL']); p.chamada(q[0] + 30, q[1] + 34, ('inchada', 'e quente'), (q[0] - 8, q[1] + 6), cor=COR, tam=13.6, peso=800, corl=COR) if False else None
    X = 462; p.item(X, 30, 1, 'Marque o ponto', ('10 cm abaixo da tuberosidade', 'da tíbia (o osso saltado)'), VERDE, 15.6, 13.2); p.item(X, 102, 2, 'Escreva os dois números', ('36 e 39 cm, por exemplo.', 'Amanhã, só eles dizem', 'se a perna mudou.'), PET, 15.6, 13.2); y = 206
    p.traco([(X, y - 16), (680, y - 16)], '#D9CDB8', 1.2); p.texto(X, y + 6, 'O que a diferença diz', 13.4, CINZA, 800)
    for y0, t, ls, c in ((y + 36, 'Acima de 1,5 cm', ('já é anormal',), OCRE), (y + 90, 'A partir de 2 cm', ('aumenta um pouco a', 'probabilidade de trombose', '(RV 2,1)'), COR)): p.livre(f'<rect x="{X}" y="{y0 - 13:.1f}" width="4.6" height="{19 + 15.6 * len(ls):.1f}" rx="2.3" fill="{c}"/>'); p.texto(X + 14, y0, t, 15.6, c, 900); p.linhas(X + 14, y0 + 17, ls, 13.2)
    p.salva()


def isquemia():
    w = 332; X = 348; ct = (0, .045, 1, 1); h = w * 860 / 780 * .955; p = Placa(680, round(30 + h + 46), 'isquemia-aguda-e-aneurismas-1'); _cab(p, 0, w, 'Ameaça imediata', 'ainda se salva', AZUL); _cab(p, X, w, 'Irreversível', 'perna perdida', COR)
    g = p.prancha('isq-salva', 0, 28, w, corte=ct); k = pts('isq-salva'); t, q = np.array(g(k['tor'])), np.array(g(k['ponta'])); r = np.linalg.norm(q - t) + 26; a0 = np.arctan2(*(q - t)[::-1]); p.seta([tuple(t + r * np.array([np.cos(a), np.sin(a)])) for a in np.linspace(a0 - .42, a0 + .36, 20)], VERDE, 2.8, duas=True, cab=10)
    p.linhas(246, t[1] - 62, ('o tornozelo', 'mexe'), 15, VERDE, 900); d = g(k['dorso']); p.chamada(4, t[1] + 78, ('não sente', 'aqui'), (d[0] + 6, d[1] + 12), cor=AZUL, tam=15, peso=900, corl=AZUL, halo=True)
    p.linhas(0, 28 + h + 20, ('A sensibilidade falhou além dos dedos,', 'e a dor não dá trégua.'), 14.6, NAN, 700)
    g = p.prancha('isq-perdida', X, 28, w, corte=ct); k = pts('isq-perdida'); a = g(k['anel']); x = X + 2; p.linhas(x, a[1] - 14, ('daqui para', 'baixo, não', 'sente nada'), 15, COR, 900); e = X + 128; p.traco([(x + 86, a[1] - 3), (e, a[1] - 3)], COR, .9) if False else None; p.seta([(X + 100, a[1] - 16), (X + 100, a[1] + 26)], COR, 2.8, cab=10)
    t = g(k['tor']); p.chamada(x, t[1] + 2, ('não', 'mexe'), (t[0] - 4, t[1] + 2), cor=COR, tam=15, peso=900, corl=COR, halo=True); p.linhas(X, 28 + h + 20, ('Cianose fixa, que não some ao apertar,', 'pele de mármore, músculo rígido.'), 14.6, NAN, 700); p.salva()


def osteo():
    w = 332; X = 348; h = w * 740 / 780; p = Placa(680, round(30 + h + 64), 'principios-do-exame-osteoarticular-1'); _cab(p, 0, w, 'Intra-articular', 'dentro da junta', COR); _cab(p, X, w, 'Periarticular', 'ao redor da junta', OCRE)
    for i, (n, x, c, l1, l2) in enumerate((('dentro', 0, COR, ('o dedo segue', 'a borda, e ela', 'para aqui'), ('A borda é nítida e acompanha a', 'articulação em toda a volta.')), ('volta', X, OCRE, ('começa na', 'articulação', 'e continua'), ('Passa da margem da articulação', 'e some aos poucos, de um lado só.')))):
        g = p.prancha('osteo-' + n, x, 30, w); k = pts('osteo-' + n); a = g(k['juntaE']); p.texto(x + 4, a[1] + (62 if i == 0 else 5), 'interlinha', 15, PET, 900); p.traco([(x + 8 + largura('interlinha', 15, 900), a[1] + (56 if i == 0 else 0)), (a[0] - 5, a[1] + 1)], PET, 1.1)
        if i == 0: d = g(k['dedo']); p.linhas(4, d[1] - 58, l1, 15, c, 900, halo=True); t = g(k['topo']); m = g(k['borda']); p.bezier((d[0] + 10, d[1] - 13), (d[0] + 26, t[1] - 13), (m[0] - 26, t[1] - 13), (m[0] + 1, m[1] - 14), PET, 2.4); p.seta([(m[0] - 5, m[1] - 18), (m[0] + 7, m[1] - 8)], PET, 2.4, cab=9)
        else: t, m = g(k['topo']), g(k['borda']); p.linhas(x + 4, a[1] + 34, l1, 15, c, 900, halo=True); b = g(k['junta']); p.seta([(m[0] + 38, b[1] + 6), (m[0] + 24, m[1] + 12)], c, 2.8, cab=11)
        p.linhas(x, 30 + h + 20, l2, 14.6, NAN, 700)
    p.salva()


def coluna():
    w1, w2 = 262, 390; h = w1 * 900 / 640; X = 680 - w2; p = Placa(680, round(30 + h + 40), 'coluna-vertebral-1'); _cab(p, 0, 274, 'De perfil', 'as três curvas', PET); _cab(p, X + 2, w2 - 2, 'Teste de Adams', 'tronco inclinado, visto de trás', COR)
    g = p.prancha('coluna-perfil', -30, 30, w1, corte=(0, 0, 1, 1)); k = pts('coluna-perfil'); o = g(k['orelha']); p.traco([(o[0], o[1] + 6), (o[0], 30 + h - 8)], CREME, 4.6, alfa=.8); p.traco([(o[0], o[1] + 6), (o[0], 30 + h - 8)], COR, 1.8, trac='6 4')
    for n, t, s_, c, dy in (('cerv', 'lordose cervical', 'para dentro', AZUL, 4), ('tora', 'cifose torácica', 'para fora', OCRE, -8), ('lomb', 'lordose lombar', 'para dentro', VERDE, -6)): q = g(k[n]); x = 171; y = q[1] + dy + (18 if n == 'cerv' else 0); p.traco([(q[0] + 9, q[1]), (x - 5, y - 5)], CREME, 3.4, alfa=.85); p.traco([(q[0] + 9, q[1]), (x - 5, y - 5)], c, 1.2); p.texto(x, y, t, 14, c, 900, halo=True); p.texto(x, y + 16., s_, 13.2, NAN, 700, halo=True)
    p.chamada(176, 30 + h - 34, ('fio de', 'prumo'), (o[0] + 1, 30 + h - 30), cor=COR, tam=14.2, peso=800, corl=COR, halo=True)
    h2 = w2 * 760 / 900; ct = 1; y0 = 30 + h - h2 * ct; g = p.prancha('coluna-inclinado', X, y0, w2, corte=(0, 0, 1, ct)); k = pts('coluna-inclinado'); b = g(k['corcova']); sl = json.load(open(PL + 'coluna-sil.json')); y, yd = y0 + sl['esq'] * h2 - 1, y0 + sl['dir'] * h2
    p.traco([(X + 20, y), (X + w2 - 4, y)], CREME, 4.4, alfa=.8); p.traco([(X + 20, y), (X + w2 - 4, y)], PET, 1.8, trac='6 4'); p.texto(X + 20, y - 8, 'nível', 15, PET, 900)
    p.linhas(X + w2 - 2, 60, ('gibosidade: do lado', 'convexo da curva'), 15.4, COR, 900, 'end'); p.seta([(X + w2 - 74, 86), (b[0] + 24, yd + 1)], COR, 3.2, cab=12)
    p.texto(0, 30 + h + 30, 'Curvas normais: uma compensa a outra.', 14.6, NAN, 700) if False else None; p.texto(X + 2, 30 + h + 30, 'Subiu de um lado: a coluna rodou.', 14.8, NAN, 800); p.salva()


def ombro():
    w = 404; h = w * 900 / 940; p = Placa(680, round(h) + 4, 'ombro-e-cotovelo-1'); g = p.prancha('ombro', 0, 0, w); k = pts('ombro'); o = np.array(g(k['omb'])); R_ = 640 / 1128 * w
    P_ = lambda a, r: (o[0] - r * np.sin(np.radians(a)), o[1] + r * np.cos(np.radians(a)))
    for a, b, c in ((43, 66, VERDE), (104, 164, VERDE)): q = [P_(x, R_ * .80) for x in np.linspace(a, b, 24)]; p.traco(q, CREME, 6, alfa=.8); p.seta(q, c, 3, cab=11)
    for a in (70, 100): p.traco([P_(a, 26), P_(a, R_ * .97)], COR, 1.5, trac='5 3.6'); q = P_(a, R_ * 1.0); p.texto(q[0] - 2, q[1] + (15 if a == 70 else -3), f'{a}°', 17, COR, 900, 'end' if a == 70 else 'middle')
    q = P_(56, R_ * .87); p.texto(q[0] - 4, q[1] + 6, 'livre', 15.4, VERDE, 900, 'end'); q = P_(134, R_ * .86); p.texto(q[0] - 2, q[1] - 2, 'passa', 15.4, VERDE, 900, 'end')
    # lupa
    r = 78; cx, cy = 590, r + 4; im = cv2.imread(PL + 'ombro-zoom.png'); H_, W_ = im.shape[:2]; m = np.zeros((H_, W_), np.float32); cv2.circle(m, (W_ // 2, H_ // 2), W_ // 2 - 3, 1., -1, cv2.LINE_AA); f_ = np.array([247, 251, 255.]); im = (im * m[..., None] + f_ * (1 - m[..., None])).astype(np.uint8)
    a = (o[0] - 8, o[1] - 6); yl = cy + 14; p.livre(f'<path d="M{a[0]:.1f} {a[1] - 8:.1f} V{yl + 8:.1f} Q{a[0]:.1f} {yl:.1f} {a[0] + 8:.1f} {yl:.1f} H{cx - r + 1:.1f}" fill="none" stroke="{PET}" stroke-width="1.3"/>'); p.disco(a, '', 8, PET, 0); p.imagem(im, cx - r, cy - r, 2 * r); p.livre(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PET}" stroke-width="2"/>'); z = pts('ombro-zoom'); c = json.load(open(PL + 'ombro-zoom.json')); d = G(z['tendao']) - G(c['c']); t_ = (cx - r + 2 * r * (d @ G(c['r']) / c['mm'] / c['w'] + .5), cy - r + 2 * r * (.5 - (d @ G(c['u'])) / c['mm'] / c['h'])); p.linhas(cx - r + 7, 22, ('tendão do', 'supraespinal'), 13.4, COR, 900, 'end'); p.traco([(cx - r + 12, 25), t_], CREME, 3., alfa=.8); p.traco([(cx - r + 12, 25), t_], COR, 1.2)
    X = 424; y = 2 * r + 34; p.livre(f'<rect x="{X}" y="{y - 13:.1f}" width="4.6" height="51" rx="2.3" fill="{COR}"/>'); p.texto(X + 14, y, 'Arco doloroso: dói só no meio', 15.6, COR, 900); p.linhas(X + 14, y + 17, ('entre 70° e 100°, o acrômio espreme', 'o tendão. Mais alto, a dor passa.'), 13.2); y += 74 - 10
    p.livre(f'<rect x="{X}" y="{y - 13:.1f}" width="4.6" height="52" rx="2.3" fill="{OCRE}"/>'); p.texto(X + 14, y, 'Começa e só piora até o alto', 15.6, OCRE, 900); p.linhas(X + 14, y + 17, ('conta outra história,', 'e não a do tendão.'), 13.2); y += 64
    p.livre(f'<rect x="{X}" y="{y - 13:.1f}" width="4.6" height="52" rx="2.3" fill="{PET}"/>'); p.texto(X + 14, y, 'Escreva os ângulos', 15.6, PET, 900); p.linhas(X + 14, y + 17, ('onde a dor começa e onde ela', 'termina, dos dois lados'), 13.2); p.salva()


def dedos():
    w = 332; X = 348; h = w * 600 / 900; p = Placa(680, round(30 + h + 50), 'punho-e-mao-1'); _cab(p, 0, w, 'Pescoço de cisne', None, COR); _cab(p, X, w, 'Botoeira', None, AZUL)
    for n, x, c, l in (('cisne', 0, COR, ('IFP em hiperextensão, IFD em flexão.',)), ('botoeira', X, AZUL, ('IFP em flexão, IFD em hiperextensão.',))):
        g = p.prancha('dedos-' + n, x, 34, w); k = pts('dedos-' + n); m, d, t = g(k['ifp']), g(k['ifd']), g(k['ponta']); a = g(k['dorso'])
        if n == 'cisne':
            p.seta([(m[0], m[1] - 50), (m[0], m[1] - 17)], c, 3.2, cab=11); p.seta([(t[0] + 17, t[1] - 22), (t[0] + 17, t[1] + 14)], c, 3.2, cab=11); p.linhas(m[0] + 14, m[1] - 78, ('interfalangiana', 'proximal (IFP)'), 14.6, PET, 900, 'middle', halo=True); p.linhas(t[0] + 6, t[1] + 32, ('interfalangiana', 'distal (IFD)'), 14.6, PET, 900, 'middle')
        else:
            p.seta([(m[0] - 4, m[1] + 48), (m[0] - 4, m[1] + 15)], c, 3.2, cab=11); p.linhas(m[0] + 1, m[1] + 64, ('interfalangiana', 'proximal (IFP)'), 14.6, PET, 900, 'middle', halo=True); p.seta([(t[0] + 8, t[1] - 14), (t[0] + 8, 73)], c, 3.2, cab=11); p.linhas(622, 44, ('interfalangiana', 'distal (IFD)'), 14.6, PET, 900, 'middle', halo=True)
        if n == 'cisne': p.chamada(x + 4, 52, ('dorso da mão para cima',), (a[0] - 8, a[1] - 15), saida=(x + 60, 57), cor=NAN, tam=13.6, peso=700, corl=NAN)
        p.linhas(x, 34 + h + 26, l, 15, NAN, 800)
    p.salva()


def joelho():
    w = 332; X = 348; h = w * 640 / 860; p = Placa(680, round(30 + h + 96), 'quadril-e-joelho-1'); _cab(p, 0, w, 'Gaveta anterior', 'joelho a 90°', OCRE); _cab(p, X, w, 'Lachman', 'joelho a 20°', VERDE); y = 30 + h
    for n, x, c in (('gaveta', 0, OCRE), ('lachman', X, VERDE)):
        g = p.prancha('joelho-' + n, x, 30, w); k = pts('joelho-' + n); a, b = np.array(g(k['tub'])), np.array(g(k['frente'])); u = (b - a) / np.linalg.norm(b - a); a = a + u * 5; p.traco([tuple(a), tuple(a + u * 34)], CREME, 8, alfa=.9); p.seta([tuple(a), tuple(a + u * 38)], COR, 4.2, cab=14)
        if n == 'gaveta': p.linhas(a[0] + 34, a[1] - 29, ('a tíbia', 'vem para', 'a frente'), 14.6, COR, 900)
        else: p.linhas(a[0] - 7, a[1] - 60, ('a tíbia', 'vem para', 'a frente'), 14.6, COR, 900, 'end')
    for x, c, t, ls in ((0, OCRE, 'Presente: aumenta muito (RV 13,6)', ('Ausente engana: o músculo segura.',)), (X, VERDE, 'Presente: aumenta muito (RV 19,5)', ('Ausente: diminui bastante (RV 0,2)',))): p.texto(x, y + 22, t, 15, COR, 800); p.linhas(x, y + 41, ls, 14.4, NAN, 700)
    p.livre(f'<rect x="0" y="{y + 60:.1f}" width="4.6" height="24" rx="2.3" fill="{COR}"/>'); p.texto(14, y + 77, 'Ruptura do ligamento cruzado anterior: a tíbia avança e não trava.', 15.4, NAN, 800); p.salva()


def pes():
    w, V = 214, 233; h = w * 352 / 640; p = Placa(680, round(30 + h + 74), 'tornozelo-pe-e-padroes-articulares-1')
    for i, (n, t, l, c) in enumerate((('normal', 'Pé normal', 'arco plantar: vão pequeno', VERDE), ('plano', 'Pé plano', 'o arco quase some', COR), ('cavo', 'Pé cavo', 'o arco dobra', AZUL))):
        x = i * V; _cab(p, x, w, t, 'de pé', c); g = p.prancha('pe-' + n, x, 32, w); k = pts('pe-' + n); q = [g(a) for a in k['arco']]; ch = g(k['ponta'])[1]; pol = q + [(q[-1][0], ch), (q[0][0], ch)]
        p.livre('<path d="M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pol) + f' Z" fill="{c}" fill-opacity=".30" stroke="none"/>'); p.traco(q, c, 2., trac='5 3.4', curva=False); m = min(q, key=lambda a: a[1])
        if n != 'plano': p.seta([(m[0], m[1] + 1), (m[0], ch - 1)], c, 2.4, duas=True, cab=7)
        p.texto(x + w / 2, 32 + h + 18, l, 15.4, c, 900, 'middle')
    p.livre(f'<rect x="0" y="{32 + h + 35:.1f}" width="4.6" height="24" rx="2.3" fill="{PET}"/>'); p.texto(14, 32 + h + 52, 'Só vale com o peso do corpo em cima: deitado, todo arco parece normal.', 15.2, NAN, 800); p.salva()


def hernia():
    from scipy.interpolate import CubicSpline
    w = 356; h = w * 1000 / 850; p = Placa(680, round(h) + 4, 'genitalia-masculina-e-hernias-1'); g = p.prancha('hernia', 0, 0, w); k = pts('hernia'); AM = '#B07A00'
    c = np.array([g(a) for a in k['cam']]); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; c = [tuple(a) for a in CubicSpline(t, c)(np.linspace(0, t[-1], 60))]; p.seta(c, CREME, 6.6, cab=14); p.seta(c, PET, 3.6, cab=12)
    d = g(k['dir']); p.seta([(d[0] - 8, d[1] + 8), (d[0] + 11, d[1] - 11)], CREME, 6.4, cab=13); p.seta([(d[0] - 8, d[1] + 8), (d[0] + 12, d[1] - 12)], VERDE, 3.6, cab=11); f = g(k['fem']); p.livre(f'<ellipse cx="{f[0]:.1f}" cy="{f[1]:.1f}" rx="17" ry="20.5" fill="none" stroke="#FFC93C" stroke-width="3.6"/>')
    q = g(k['lig']); p.texto(q[0] - 14, q[1] + 30, 'ligamento inguinal', 14.6, NAN, 900, 'middle', halo=True)
    q = g(k['epig']); p.chamada(w - 88, 30, ('vasos', 'epigástricos', 'inferiores'), (q[0] + 3, q[1]), saida=(w - 92, 32), cor=NAN, tam=14, peso=800, corl=NAN, halo=True)
    q = g(k['art']); p.texto(q[0] - 14, q[1] + 6, 'artéria femoral', 14, '#A32B20', 900, 'end', halo=True); q = g(k['vei']); p.texto(q[0] + 1, q[1] + 47, 'veia femoral', 14, '#2F5583', 900, 'middle', halo=True)
    q = g(k['osso']); p.chamada(0, 78, ('osso', 'ilíaco'), q, saida=(22, 64), cor=NAN, tam=14, peso=800, corl=NAN, halo=True); q = g(k['pubis']); p.chamada(w - 34, q[1] + 58, ('púbis',), q, saida=(w - 18, q[1] + 45), cor=NAN, tam=14, peso=800, corl=NAN, halo=True); q = g(k['bolsa']); p.chamada(w - 30, q[1] + 14, ('bolsa', 'escrotal'), (q[0] - 4, q[1] + 6), saida=(w - 33, q[1] + 10), cor=NAN, tam=14, peso=800, corl=NAN, halo=True)
    X = 392; its = (('Hérnia indireta', PET, ('Entra pelo anel profundo, percorre', 'o canal e pode descer à bolsa.'), 'Lateral aos vasos epigástricos.'), ('Hérnia direta', VERDE, ('Empurra a parede posterior', 'do canal para a frente.'), 'Medial aos vasos epigástricos.'), ('Hérnia femoral', AM, ('Sai abaixo do ligamento inguinal,', 'medial à veia femoral.'), 'É a que mais encarcera.')); y = 52
    for t, co, ls, u in its: p.livre(f'<rect x="{X}" y="{y - 16:.1f}" width="5" height="82" rx="2.5" fill="{co}"/>'); p.texto(X + 16, y, t, 18, co, 900); p.linhas(X + 16, y + 21, ls, 14.6, NAN, 600); p.texto(X + 16, y + 60, u, 14.6, NAN, 900); y += 120
    p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
