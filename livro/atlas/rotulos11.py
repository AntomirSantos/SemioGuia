"""Rótulos do lote D das 214 imagens (114 a 161): vascular periférico e osteoarticular."""
from rotulos10 import *
from rotulos9 import _tres, _trac, _redonda


def seta2(p, q, c=COR, e=5.6): p.seta(q, CREME, e + 3.8); p.seta(q, c, e)


def f114(): p = Placa(680, 680, 'abertura-07'); p.imagem(PL + 'i114.png', 0, 0, 680); p.salva()


def f116():
    p = Placa(680, 752, 'fig-28-2'); w = 326
    for i, (q, t, ls, c, f) in enumerate((('a', 'Femoral', ('No meio do caminho entre o púbis', 'e a ponta do osso da bacia'), (0, .08, 1, .92), 'eias'), ('b', 'Poplíteo', ('Visto por trás, joelho meio dobrado: as', 'duas mãos abraçam, os dedos vão ao fundo'), (0, .08, 1, .92), ''), ('c', 'Tibial posterior', ('Atrás do maléolo medial, no meio', 'do caminho até o tendão calcâneo'), (0, .08, 1, .92), ''), ('d', 'Pedioso', ('No dorso do pé. Ele muda de lugar:', 'varra o dorso inteiro'), (0, .02, 1, .86), ''))):
        x = (i % 2) * 354; y = 20 + (i // 2) * 376; g, yf = quadro(p, 'i116' + q, x, y, w, t, ls, c, PET, 17, 14); k = pts('i116' + q); L = lambda X, Y, ls_, A, an='start', c_=PET: cartao(p, x + X, y + Y, ls_, A, an, c_, 12.8)
        if q == 'a': L(10, 40, ('Espinha ilíaca', 'anterossuperior'), g(k['eias']), 'start'); L(316, 40, ('Púbis',), g(k['pubis']), 'end'); L(316, 262, ('Artéria femoral',), g(k['art']), 'end', COR) if False else None
        if q == 'b': L(10, 36, ('Artéria poplítea',), (g(k['fossa'])[0] - 13, g(k['fossa'])[1] - 54), 'start', COR)
        if q == 'c': L(10, 40, ('Artéria tibial', 'posterior'), g(k['art']), 'start', COR); L(10, 176, ('Maléolo', 'medial'), g(k['mal']), 'start'); L(316, 40, ('Tendão', 'calcâneo'), g(k['calc']), 'end')
        if q == 'd': L(316, 60, ('Artéria dorsal', 'do pé (pediosa)'), g(k['art']), 'end', COR)
    p.salva()


def f117():
    p, g = _tres('fig-28-3', (('i117a', 'Mão fechada', ('A mão empalidece. O examinador', 'aperta a artéria radial')), ('i117b', 'Resposta normal', ('Abriu, e a cor volta logo,', 'pela artéria ulnar')), ('i117c', 'Resposta alterada', ('A cor demora e volta em', 'manchas: a ulnar não dá conta'))), corte=(0, .10, 1, .99), alt=356, tl=13)
    for i, ((k, x, y), q) in enumerate(zip(g, 'abc')):
        P_ = pts('i117' + q); L = lambda X, Y, ls, A, an='start', c=PET: cartao(p, x + X, Y, ls, A, an, c, 12.4)
        L(10, y - 44, ('Artéria', 'ulnar'), k(P_['ul']), 'start', COR if i < 2 else CINZA); L(208, y - 128 if i else y - 134, ('Artéria', 'radial'), k(P_['pol']), 'end', COR) if i == 0 else None
        if i == 1: a = k(P_['palma']); L(10, 62, ('Arco', 'palmar'), (a[0] - 3, a[1] + 12), 'start', COR)
        if i == 2: a = k(P_['ul']); L(10, 62, ('Fechada',), (a[0] + 4, a[1] - 62), 'start', CINZA)
    p.salva()


def f120():
    p, g = _tres('fig-29-3', (('i120-livre', 'Artéria aberta', ('O sangue passa com folga', 'e o músculo está bem nutrido')), ('i120-placa', 'Placa', ('Falta sangue no esforço:', 'claudicação intermitente')), ('i120-fechada', 'Placa e coágulo', ('A artéria fechou. O sangue', 'só chega pelos desvios'))), alt=420, tl=13.4)
    k, x, y = g[0]; L = lambda X, Y, ls, A, an='start', c=PET: cartao(p, X, Y, ls, A, an, c, 13)
    L(208, 80, ('Músculo',), None, 'end', COR); L(112, y - 14, ('Sangue',), None, 'end', COR) if False else None
    k, x, y = g[1]; L(x + 208, 80, ('Placa de', 'gordura'), (x + 76, 194), 'end', OCRE); L(x + 208, y - 30, ('Músculo', 'mais pálido'), None, 'end')
    k, x, y = g[2]; L(x + 208, 80, ('Coágulo',), (x + 64, 128), 'end', COR); L(x + 208, y - 30, ('Circulação', 'colateral'), (x + 137, 236), 'end', COR); p.salva()


def f121():
    p, g = _tres('fig-29-4', (('i121a', '1. Branco', ('O vaso fechou,', 'com o frio ou a emoção')), ('i121b', '2. Azul', ('O sangue ficou parado',)), ('i121c', '3. Vermelho', ('O sangue voltou',))), alt=352, tl=14, tam=16.4, corte=(0, .01, 1, .99))
    for i in (0, 1): seta2(p, [(231 * i + 206, 92), (231 * i + 246, 92)], PET, 4.6)
    p.salva()


def f122():
    p = Placa(680, 396, 'fig-29-5'); w = 326
    for i, (q, t, ls, c) in enumerate((('a', 'Gangrena seca', ('Pele preta, dura, mumificada,', 'com limite nítido'), PET), ('b', 'Gangrena úmida', ('Inchaço, secreção e limite borrado:', 'emergência hoje'), COR))):
        x = i * 354; g, y = quadro(p, 'i122' + q, x, 20, w, t, ls, (.06, 0, .94, .97), c, 17, 14.6); k = pts('i122' + q); a = g(k['dedo']); L = lambda X, Y, ls_, A, an='start', c_=c: cartao(p, x + X, Y, ls_, A, an, c_, 13.4)
        if i == 0: L(10, 210, ('Sulco', 'nítido'), (a[0] + 1, a[1] - 12), 'start')
        else: L(316, 120, ('Vermelhidão', 'que sobe'), g(k['dorso']), 'end'); L(10, 290, ('Bolhas',), (x + 158, 284), 'start')
    p.salva()


def f123():
    p = Placa(680, 492, 'fig-29-6'); w = 326
    g, y = quadro(p, 'i123a', 0, 20, w, 'Livedo reticular', ('Rede arroxeada com centros pálidos,', 'como mármore'), (0, .02, 1, .985), PET, 17, 14.4); h = y - 35
    x = 354; cab(p, x, w, 'Acrocianose', '', PET, 20, 17); g = p.prancha('i123b', x, 35, w, (0, .06, 1, .985)); h2 = p.ult[3]; a = g(pts('i123bL')['punho']) if False else (x + 246, 35 + h2 * .74); p.linhas(x, 35 + h2 + 22, ('Mãos azuladas, frias e suadas o tempo todo.', 'A cor para nos punhos, e os pulsos', 'são normais'), 14.4, NAN, 700); p.salva()


def f124():
    p, g = _tres('fig-30-1', (('i124-bomba1', 'Músculo contraído', ('Aperta a veia: o sangue sobe', 'e a válvula de baixo o segura')), ('i124-bomba2', 'Músculo relaxado', ('As válvulas fecham,', 'e o sangue não desce')), ('i124-bomba3', 'Veia doente', ('Larga e torta: as abas não', 'se encostam, e o sangue cai'))), alt=420, tl=13.4)
    m = lambda x, X, Y: (x + X, Y); k, x, y = g[0]; seta2(p, [(110, 190), (110, 108)]); [seta2(p, q, PET, 4.6) for q in ([(36, 196), (76, 196)], [(188, 196), (146, 196)])]; L = lambda X, Y, ls, A, an='start', c=PET: cartao(p, X, Y, ls, A, an, c, 12.8)
    L(10, 64, ('Válvula', 'aberta'), (87, 126), 'start'); L(208, 320, ('Válvula', 'fechada'), (120, 266), 'end')
    k, x, y = g[1]; L(x + 208, 64, ('As abas', 'se tocam'), (x + 109, 92), 'end'); L(x + 10, 330, ('Músculo da', 'panturrilha'), None, 'start')
    k, x, y = g[2]; seta2(p, [(x + 116, 140), (x + 122, 222)]); L(x + 208, 64, ('Sobra um', 'espaço'), (x + 116, 104), 'end', COR); p.salva()


def f125():
    p = Placa(680, 398, 'fig-30-2'); w = 128; it = (('a', 'Vasinhos', ('Linhas finas,', 'vermelhas', 'ou azuis')), ('b', 'Varizes', ('Veias grossas', 'e tortas, que', 'saltam na pele')), ('c', 'Edema', ('Inchaço, pior', 'no fim da tarde')), ('d', 'Pele castanha', ('Dermatite ocre,', 'e a perna afina', 'em gargalo')), ('e', 'Úlcera venosa', ('Rasa, acima', 'do maléolo', 'medial')))
    for i, (q, t, ls) in enumerate(it): x = i * 138; cab(p, x, w, t, '', PET if i < 2 else COR, 20, 14.6); p.prancha('i125' + q, x, 36, w, (0, 0, 1, .99)); p.linhas(x, 36 + p.ult[3] + 24, ls, 13.4, NAN, 700)
    import json; y = 36 + p.ult[3] + 80; seta2(p, [(4, y), (676, y)], PET, 3.4); p.texto(340, y + 24, 'Do mais leve ao mais grave', 14.4, PET, 900, 'middle'); p.h = y + 34; p.salva()


def f127():
    p = Placa(680, 506, 'fig-30-4'); g = p.prancha('i127', 0, 0, 314, (0, 0, 1, 1)); k = pts('i127'); c = g(k['coag']); L = lambda X, Y, ls, A, an='start', cc=PET: cartao(p, X, Y, ls, A, an, cc, 13.6)
    L(10, 60, ('Veia', 'poplítea'), g(k['pop']), 'start'); L(10, 330, ('Veias profundas', 'da perna'), g(k['sup']) if False else (c[0] - 10, c[1] + 96), 'start'); L(10, 170, ('Coágulo',), c, 'start', COR)
    x = 350; w = 330; cab(p, x, w, 'A veia aberta', 'Vista de perto', COR, 20, 17); p.prancha('i127-trombo', x, 34, w, (0, .01, 1, .99)); h = p.ult[3]; L(x + 320, 78, ('Ponta solta,', 'que balança'), (x + 172, 92), 'end', COR); L(x + 320, 300, ('Coágulo preso', 'à parede'), (x + 176, 262), 'end', COR); p.linhas(x, 34 + h + 24, ('Um pedaço que se solta', 'pode parar no pulmão'), 14.6, NAN, 700); p.salva()


def f128():
    p = Placa(680, 740, 'fig-30-5'); w = 326
    for i, (q, t, ls, c) in enumerate((('a', 'Sinal de Homans', ('Joelho esticado: puxe o pé para cima.', 'Não muda a probabilidade'), (0, .10, 1, 1)), ('b', 'Sinal da bandeira', ('Joelho dobrado: balance a panturrilha.', 'Doente, ela não balança'), (0, .04, 1, .94)), ('c', 'Manobra de Olow', ('Aperte a panturrilha', 'contra o osso'), (0, .08, 1, .98)), ('d', 'Manobra de Denecke-Payr', ('Aperte a planta do pé', 'com o polegar'), (0, .06, 1, .96)))):
        x = (i % 2) * 354; y = 20 + (i // 2) * 370; g, yf = quadro(p, 'i128' + q, x, y, w, t, ls, c, PET, 16.6, 14); k = pts('i128' + q)
        if q == 'a': a = g(k['dedos']); seta2(p, [(a[0] + 40, a[1] - 30), (a[0] - 34, a[1] - 34)])
        if q == 'b': a = g(k['pant']); seta2(p, [(a[0] + 40, a[1] - 34), (a[0] - 30, a[1] - 34)]) if False else None; [seta2(p, s) for s in ([(x + 262, y + 118), (x + 306, y + 118)], [(x + 262, y + 118), (x + 218, y + 118)])]
        if q == 'c': a = g(k['pant']); seta2(p, [(a[0] + 44, a[1] + 58), (a[0] + 26, a[1] + 14)])
        if q == 'd': a = g(k['alvo']); p.livre(f'<circle cx="{a[0] - 4:.1f}" cy="{a[1] - 2:.1f}" r="15" fill="none" stroke="{COR}" stroke-width="2.6" stroke-dasharray="6 4"/>')
    p.salva()


def f129():
    p = Placa(680, 560, 'fig-30-6'); w = 270
    for i, (q, t, ls, c) in enumerate((('a', 'Phlegmasia alba dolens', ('Branca e quente, inchada', 'desde a raiz da coxa'), PET), ('b', 'Phlegmasia cerulea dolens', ('Azul, fria, com bolhas:', 'ameaça a perna e a vida'), COR))): x = 30 + i * 350; quadro(p, 'i129' + q, x, 20, w, t, ls, (0, 0, 1, .995), c, 17, 14.8)
    p.salva()


def f131():
    p = Placa(680, 520, 'fig-31-2'); w = 326
    for i, (q, t, s_, ls, c) in enumerate((('embolia', 'Embolia', 'O coágulo veio de longe', ('Parou na bifurcação de uma', 'artéria lisa e saudável'), PET), ('trombose', 'Trombose', 'O coágulo se formou ali', ('Cresceu sobre a placa de', 'uma artéria já doente'), COR))):
        x = i * 354; cab(p, x, w, t, s_, c, 20, 17); p.prancha('i131-' + q, x, 34, w, (0, .01, 1, .99)); h = p.ult[3]; p.linhas(x, 34 + h + 20, ls, 14.6, NAN, 700); L = lambda X, Y, ls_, A, an='start', cc=PET: cartao(p, x + X, Y, ls_, A, an, cc, 13.4); f = lambda a, b: (x + a * w, 34 + (b - .01) * w * 760 / 560)
        if i == 0: L(316, 74, ('Parede lisa',), f(.655, .22), 'end'); L(10, 250, ('Coágulo na', 'bifurcação'), f(.46, .56), 'start', COR)
        else: L(316, 74, ('Placas de', 'gordura'), f(.60, .40), 'end', OCRE); L(10, 250, ('Coágulo sobre', 'a placa'), f(.50, .31), 'start', COR)
    p.salva()


def f132():
    p = Placa(680, 560, 'fig-31-3'); g = p.prancha('i132', 0, 0, 386, (0, 0, 1, .99)); k = pts('i132'); a = g(k['aneu']); L = lambda X, Y, ls, A, an='start', c=PET: cartao(p, X, Y, ls, A, an, c, 14)
    p.lente('i132-aneurisma', 540, 156, 124, (.5, .5), .96, a, 22, cor=COR); p.texto(540, 308, 'Aneurisma da artéria poplítea', 15, COR, 900, 'middle'); p.linhas(540, 330, ('O coágulo se forma na parede', 'da artéria larga'), 13.8, NAN, 700, 'middle'); f = g(k['frag']); L(330, 400, ('Fragmentos', 'descem com o sangue'), f, 'start', COR); d = g(k['dedo']); L(10, 400, ('Um só dedo', 'azul'), (d[0], d[1] - 8), 'start', COR)
    L(330, 480, ('Dedo azul de repente:', 'procure rio acima,', 'no joelho e na aorta'), None, 'start'); p.salva()


def arco3(p, a, m, b, c=COR, e=5.2): p.seta([a, m, b], CREME, e + 3.6, curva=True); p.seta([a, m, b], c, e, curva=True)


def _dois(nome, itens, alt=600, tam=16.4, tl=13.8, y=20):
    """dois quadros lado a lado: (imagem, título, linhas, corte)"""
    p = Placa(680, alt, nome); r = []
    for i, (a, t, ls, c) in enumerate(itens): g, yf = quadro(p, a, i * 354, y, 326, t, ls, c, PET, tam, tl); r.append((lambda q, g=g: np.array(g(q)), i * 354, yf, {k: np.array(g(v)) for k, v in pts(a).items()} if os.path.exists(PL + a + '-pts.json') else {}))
    p.h = max(r[i][2] + 17 + tl * 1.3 * len(itens[i][2]) for i in range(len(itens))); return p, r


def f133(): p = Placa(680, 680, 'abertura-08'); p.imagem(PL + 'i133.png', 0, 0, 680); p.salva()


def f135():
    p = Placa(680, 520, 'fig-32-2'); g = p.prancha('i135', 0, 0, 680, (0, .02, 1, .96)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i135').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 15)
    L(336, 60, ('Joelho direito: quente e vermelho',), k['kR'] + np.array([24, -60]), 'middle', COR); L(12, h - 24, ('Dorso da mão',), (196, h * .665), 'start'); L(668, h - 24, ('O outro joelho', 'serve de comparação'), (530, h * .60), 'end'); p.h = h + 30; p.linhas(340, h + 21, ('Comece longe da articulação, passe por ela e compare com a do outro lado',), 14.4, NAN, 700, 'middle'); p.salva()


def f137():
    p, r = _dois('fig-33-2', (('i137a', 'Elevação da perna estendida', ('Joelho esticado. A dor desce pela perna', 'antes de 60°: raiz nervosa comprimida'), (0, .02, 1, .98)), ('i137b', 'Manobra de Bragard', ('Abaixe só até a dor sumir. Ali, dobre o pé', 'para cima. A dor voltou: é raiz'), (0, .02, 1, .98))))
    g, x, yf, k = r[0]; q = k['quadril']; R = 150
    for a, rai in ((30, R), (60, 92)): e = q + rai * np.array([-np.cos(np.radians(a)), -np.sin(np.radians(a))]); _trac(p, [q, e], COR, 1.7, '6 5'); cartao(p, e[0] + (2 if a == 60 else 4), e[1] - 8, (f'{a}°',), None, 'middle' if a == 60 else 'start', COR, 13)
    cartao(p, 316, 66, ('Nervo ciático',), k['joelho'] * .45 + k['quadril'] * .55 + np.array([2, 8]), 'end', '#7A5A10', 13.4)
    g, x, yf, k = r[1]; t, d = k['tor'], k['dedos']; u = (d - t) / np.linalg.norm(d - t); n = np.array([u[1], -u[0]]); n = n if n[0] > 0 else -n; a = d + u * 14 - n * 30; b = d + u * 6 + n * 26; arco3(p, a, (a + b) / 2 + u * 14, b); cartao(p, 670, 66, ('Dobre o pé', 'para cima'), b + np.array([4, 0]), 'end', COR, 13.4); p.salva()


def f138():
    p, r = _dois('fig-33-3', (('i138a', 'Cortado de lado', ('O núcleo do disco escapa para trás', 'e aperta a raiz do nervo'), (0, .02, 1, .98)), ('i138b', 'Visto de cima', ('A hérnia aperta um lado só.', 'Do outro, a raiz passa livre'), (0, .02, 1, .98))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); g, x, yf, k = r[0]; L(10, 62, ('Vértebra',), k['corpo'], 'start'); L(10, yf - 14, ('Disco normal',), k['disco'], 'start'); L(316, 62, ('Canal vertebral',), k['saco'], 'end'); L(316, yf - 14, ('Raiz comprimida',), k['raiz'], 'end', '#7A5A10'); L(10, yf * .5 + 72, ('Hérnia', 'de disco'), k['her'], 'start', COR) if False else None; h_ = k['her']; L(10, h_[1] + 4, ('Hérnia',), h_, 'start', COR)
    g, x, yf, k = r[1]; L(364, 62, ('Disco',), k['anel'], 'start'); L(670, 62, ('Núcleo',), k['nucleo'], 'end'); L(364, yf - 14, ('Raiz livre',), k['livre'], 'start', '#7A5A10'); L(670, yf - 14, ('Raiz comprimida',), k['presa'], 'end', '#7A5A10'); L(670, k['escapa'][1] - 20, ('Hérnia',), k['escapa'], 'end', COR); p.salva()


def f139():
    p = Placa(680, 500, 'fig-33-4'); w = 400; g = p.prancha('i139', 0, 0, w, (0, 0, 1, .99)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i139').items()}; t = k['topo']; u = k['topo'] - k['pesc']; u = u / np.linalg.norm(u); seta2(p, [t + u * 74, t + u * 40]); L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14)
    c = (546, 190); z = p.lente('i139z', *c, 122, (.5, .52), .84, k['raiz'], 30, cor=COR); kz = pts('i139z'); L(668, 52, ('Raiz comprimida',), z(kz['raiz']), 'end', COR); p.linhas(546, 336, ('Aperte o topo da cabeça para baixo,', 'inclinada para o lado que dói.'), 14, NAN, 700, 'middle'); p.linhas(546, 380, ('O forame, janela por onde a raiz sai,', 'fecha, e a dor corre para o braço.'), 14, NAN, 700, 'middle'); p.linhas(546, 424, ('Não faça depois de um trauma.',), 14, COR, 900, 'middle'); p.h = h; p.salva()


def f140():
    p = Placa(680, 600, 'fig-33-5'); g = p.prancha('i140', 0, 0, 680, (0, .02, 1, .90)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i140').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14.4); j = k['joelho']; L(12, 40, ('Segure a espinha ilíaca', 'anterossuperior oposta'), k['bacia'], 'start'); L(12, h - 50, ('Empurre o joelho dobrado', 'para baixo'), j, 'start', COR); L(668, 40, ('Articulação sacroilíaca',), k['sacro'], 'end'); L(668, h - 26, ('Articulação do quadril',), k['quadril'], 'end'); p.linhas(340, h + 22, ('Dor atrás, do lado oposto ao joelho dobrado: articulação sacroilíaca.', 'Dor na frente, do mesmo lado: quadril.'), 14.4, NAN, 700, 'middle'); p.h = h + 48; p.salva()


def f141():
    p, r = _dois('fig-34-1', (('i141a', 'Ombro direito, vista posterior', ('Os três se prendem juntos', 'no tubérculo maior do úmero'), (0, .02, 1, .99)), ('i141b', 'Vista anterior', ('O subescapular cobre a frente da escápula', 'e se prende no tubérculo menor'), (0, .02, 1, .99))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); g, x, yf, k = r[0]; w, h = 326, yf - 35; F = lambda u, v: np.array([x + u * w, 35 + v * h]); L(10, 128, ('Supraespinal',), F(.36, .19), 'start', COR) if False else None; L(316, 62, ('Acrômio',), F(.655, .14), 'end'); L(10, yf - 14, ('Infraespinal',), F(.34, .52), 'start', COR); L(150, yf - 66, ('Redondo menor',), F(.50, .55), 'start', COR); L(150, 62, ('Supraespinal',), F(.44, .205), 'end', COR); L(316, yf - 14, ('Úmero',), F(.83, .72), 'end')
    g, x, yf, k = r[1]; F = lambda u, v: np.array([x + u * w, 35 + v * h]); L(670, yf - 14, ('Subescapular',), F(.74, .50), 'end', COR); L(364, 62, ('Acrômio',), F(.37, .125), 'start'); L(670, 62, ('Clavícula',), F(.80, .20), 'end'); L(364, yf - 14, ('Úmero',), F(.17, .72), 'start'); p.salva()


def f143():
    p, r = _dois('fig-34-3', (('i143a', 'Teste de Neer', ('Segure a escápula e suba o braço esticado,', 'depressa, para a frente'), (0, 0, 1, .985)), ('i143b', 'Teste de Hawkins-Kennedy', ('Braço à frente a 90°, cotovelo dobrado:', 'gire a mão para baixo, depressa'), (0, .06, 1, .985))))
    g, x, yf, k = r[0]; a, b = k['cot'], k['punho']; o = np.array([44., 0]); arco3(p, a + o + np.array([18, 62]), a + o + np.array([18, 10]), b + o + np.array([-2, 6])); cartao(p, 316, 330, ('O tendão bate', 'no acrômio'), k['ombro'], 'end', COR, 13.4)
    g, x, yf, k = r[1]; b = k['punho']; c = k['cot']; arco3(p, b + np.array([58, -64]), b + np.array([70, -10]), b + np.array([44, 34])); cartao(p, 364, 66, ('Ombro',), k['ombro'], 'start', COR, 13.4); p.salva()


def f144():
    p = Placa(680, 760, 'fig-34-4'); cab(p, 0, 680, 'Teste de Jobe (lata vazia)', 'Supraespinal', PET, 20, 16.4); g = p.prancha('i144a', 0, 35, 470, (0, .10, 1, .985)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i144a').items()}
    for q in ('punhoR', 'punhoL'): a = k[q]; seta2(p, [a + np.array([0, -58]), a + np.array([0, -22])])
    p.linhas(490, 110, ('Braços à frente e um', 'pouco abertos, a 90°,', 'polegares para baixo.'), 14.4, NAN, 700); p.linhas(490, 182, ('Empurre para baixo', 'e peça que segure.'), 14.4, COR, 900); p.linhas(490, 236, ('Não segura, ou dói:', 'supraespinal.'), 14.4, NAN, 700); y = 35 + h + 34
    for x, q, a, b, ls in ((0, 'b', 'Teste de Patte', 'Infraespinal', ('Braço aberto e cotovelo dobrado, os dois a', '90°. Peça que gire a mão para trás, e segure')), (354, 'c', 'Teste de Gerber', 'Subescapular', ('Mão nas costas, na altura da cintura.', 'Peça que afaste a mão, e segure'))): g, yf = quadro(p, 'i144' + q, x, y, 326, a, ls, (0, .03, 1, .985), PET, 16.4, 13.8, b)
    p.h = yf + 17 + 36; p.salva()


def f145():
    p = Placa(680, 830, 'fig-34-5')
    for i, (q, t, ls) in enumerate((('a', 'Sinal de Yergason', ('Cotovelo a 90°: ele vira a palma para', 'cima, e você segura')), ('b', 'Teste de Speed', ('Braço esticado, palma para cima:', 'ele sobe, e você segura')), ('c', 'Adução cruzada (cachecol)', ('Cruze o braço sobre o peito: dói na', 'articulação acromioclavicular')), ('d', 'Teste do braço caído', ('Ele desce o braço devagar. Perto de', '100°, o braço treme e cai')))):
        x = (i % 2) * 354; y = 20 + (i // 2) * 412; g, yf = quadro(p, 'i145' + q, x, y, 326, t, ls, (0, .04, 1, .985), PET, 16.4, 13.8); k = {n: np.array(g(v)) for n, v in pts('i145' + q).items()}
        if q in 'abc': cartao(p, x + (10 if q != 'c' else 158), y + 40, ('Dói aqui',), k['ombro'], 'start' if q != 'c' else 'middle', COR, 13.4)
        if q == 'd': a, b = k['punho_alto'], k['punho']; arco3(p, a + np.array([-4, 14]), a * .5 + b * .5 + np.array([-26, 0]), b + np.array([-14, -16]))
    p.h = yf + 17 + 13.8 * 1.3 * 2; p.salva()


def f146():
    p = Placa(680, 420, 'fig-34-6'); g = p.prancha('i146', 0, 0, 680, (0, 0, 1, .74)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i146').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14.4); L(12, 40, ('Epicôndilo lateral: dói aqui',), k['epi'], 'start', COR); L(12, h - 26, ('Músculos extensores', 'do punho'), k['musc'], 'start'); p.linhas(340, h + 22, ('Cotovelo a 90° e palma para baixo. Ele levanta o punho, e você segura.',), 14.4, NAN, 700, 'middle'); p.h = h + 32; p.salva()


def f148():
    p, r = _dois('fig-35-2', (('i148a', 'Osteoartrite', ('Caroços duros, que não doem, na ponta', 'e no meio dos dedos'), (0, .01, 1, .99)), ('i148b', 'Artrite reumatoide', ('Nós dos dedos e punhos inchados, dos dois', 'lados. A ponta dos dedos escapa'), (0, .01, 1, .99))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); g, x, yf, k = r[0]; L(316, 62, ('Nódulo de', 'Heberden'), k['indicador3'], 'end', COR) if False else None; L(10, 62, ('Nódulos de', 'Heberden'), k['indicador3'], 'start', COR); L(10, 170, ('Nódulos de', 'Bouchard'), k['indicador2'], 'start', COR)
    g, x, yf, k = r[1]; L(670, 62, ('Desvio ulnar',), k['minimo2'], 'end', COR); L(364, 62, ('Metacarpofalangianas',), k['indicador1'], 'start', COR); L(670, yf - 60, ('Punho',), k['punho'], 'end', COR); p.salva()


def f149():
    p = Placa(680, 600, 'fig-35-3'); g, yf = quadro(p, 'i149a', 0, 20, 390, 'Corte do punho direito', (), (0, .01, 1, .99), PET, 16.4, 13.8); k = {n: np.array(g(v)) for n, v in pts('i149a').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); L(380, 62, ('Nervo mediano',), k['nervo'], 'end', '#7A5A10'); L(10, 62, ('Ligamento transverso', 'do carpo'), k['lig'], 'start'); L(10, yf - 14, ('Ossos do carpo',), k['osso'], 'start'); L(380, yf - 14, ('Tendões flexores',), k['tend'], 'end')
    p.linhas(0, yf + 24, ('O túnel tem paredes de osso e teto de ligamento.', 'Por ele passam os tendões que dobram os dedos', 'e o nervo mediano. Se algo incha ali, o nervo é', 'o primeiro a reclamar.'), 14, NAN, 700)
    g, y2 = quadro(p, 'i149b', 418, 20, 262, 'Área do nervo mediano', ('Polegar, indicador, médio e', 'metade do anular'), (0, .01, 1, .99), PET, 16.4, 13.8); k = {n: np.array(g(v)) for n, v in pts('i149b').items()}; L(428, 62, ('Mínimo: nervo ulnar',), k['minimo'], 'start'); p.h = max(yf + 90, y2 + 42); p.salva()


def f150():
    p, r = _dois('fig-35-4', (('i150a', 'Sinal de Phalen', ('Dorso contra dorso, punhos dobrados', 'ao máximo, por 60 segundos'), (.03, .06, .97, .98)), ('i150b', 'Sinal de Tinel', ('Bata de leve na prega do punho: formiga', 'nos dedos do nervo mediano'), (0, .0, 1, .84))))
    g, x, yf, k = r[1]; cartao(p, 670, 66, ('Nervo mediano',), k['nervo'], 'end', '#7A5A10', 13.4); p.linhas(354, yf + 74, ('Os dois mudam pouco a probabilidade.', 'Quem decide é o mapa dos dedos.'), 14.4, COR, 900); p.salva()


def f151():
    p = Placa(680, 480, 'fig-35-5'); g = p.prancha('i151', 0, 0, 680, (0, .02, 1, .98)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i151').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14.4); L(12, 40, ('Dói aqui: tendões do polegar',), k['tend'], 'start', COR); L(12, h - 40, ('Polegar dentro', 'da mão fechada'), k['pol'], 'start'); q = np.array([680 * .235, h * .50]); arco3(p, q + np.array([12, -58]), q + np.array([-26, -14]), q + np.array([-14, 44])); p.linhas(340, h + 22, ('Ele fecha a mão sobre o polegar. Incline o punho para o lado do dedo mínimo.',), 14.4, NAN, 700, 'middle'); p.h = h + 32; p.salva()


def f152():
    p, r = _dois('fig-35-6', (('i152a', 'Contratura de Dupuytren', ('Um cordão duro na palma puxa o anular.', 'O dedo não estica mais. Não dói'), (0, .01, 1, .99)), ('i152b', 'Dedo em gatilho', ('O caroço do tendão não passa pelo anel:', 'o dedo trava na volta e estala'), (0, .01, 1, .99))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); g, x, yf, k = r[0]; L(316, 62, ('Anular preso',), k['dedo'], 'end') if False else None; L(10, yf - 60, ('Cordão', 'fibroso'), k['cordao'], 'start', COR); g, x, yf, k = r[1]; L(670, 62, ('Anel (polia)',), k['polia'], 'end'); L(670, yf - 60, ('Nódulo do', 'tendão'), k['nodulo'], 'end', COR); p.salva()


def f153():
    p = Placa(680, 600, 'fig-36-1'); g = p.prancha('i153', 60, 0, 560, (0, .0, 1, 1)); k = {n: np.array(g(v)) for n, v in pts('i153').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14); L(12, 40, ('Cartilagem',), k['cond_l'] + np.array([0, -60]), 'start'); L(668, 40, ('Fêmur',), (338, 22), 'end'); L(12, 150, ('Ligamento cruzado', 'anterior'), k['lca'], 'start', COR); L(668, 120, ('Ligamento cruzado', 'posterior'), k['lcp'], 'end', '#3E6B45'); L(12, 262, ('Menisco lateral',), k['ml'], 'start', '#7A5A10'); L(668, 240, ('Menisco medial',), k['mm'], 'end', '#7A5A10'); L(12, 206, ('Ligamento', 'colateral lateral'), k['lcl'], 'start'); L(668, 320, ('Ligamento', 'colateral medial'), k['lcm'], 'end'); L(12, 400, ('Fíbula',), k['fibula'], 'start'); L(668, 430, ('Tíbia',), (348, 396), 'end'); L(668, 560, ('Patela rebatida',), k['patela'], 'end'); L(12, 520, ('Ligamento patelar',), k['lp'], 'start'); p.salva()


def f155():
    p, r = _dois('fig-36-3', (('i155a', 'Empurre', ('A patela afunda no líquido', 'e bate no fêmur'), (0, .0, 1, .985)), ('i155b', 'Solte', ('Ela volta, como uma tecla: há muito', 'líquido na articulação'), (0, .0, 1, .985))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4)
    for i, (g, x, yf, k) in enumerate(r): L(x + 316, 96 if i == 0 else 128, ('Patela',), k['patela'] + np.array([10, 0]), 'end'); L(x + 10, yf - 10, ('Líquido',), k['liquido'] if i == 0 else k['toque'], 'start', AZUL); L(x + 164, yf - 10, ('Fêmur',), k['femur'], 'middle'); L(x + 316, yf - 10, ('Tíbia',), k['tibia'], 'end')
    a = r[0][3]['patela']; seta2(p, [a + np.array([58, -74]), a + np.array([58, -34])]); a = r[1][3]['patela']; seta2(p, [a + np.array([-40, -26]), a + np.array([-40, -64])]); p.salva()


def f156():
    p = Placa(680, 700, 'fig-36-4')
    for i, (q, t, ls) in enumerate((('a', 'Teste de McMurray', ('Dobre o joelho todo, gire o pé e estique', 'devagar, com o dedo na linha articular')), ('b', 'Teste de Appley', ('De bruços, joelho a 90°: aperte o pé', 'contra a mesa e gire')), ('c', 'Teste de Steinmann', ()))):
        x = 354 * (i % 2); y = 20 + (i // 2) * 330; g, yf = quadro(p, 'i156' + q, x, y, 326, t, ls, (0, .0, 1, .985), PET, 16.4, 13.8); k = {n: np.array(g(v)) for n, v in pts('i156' + q).items()}
        if q == 'c': a = k['pe']; arco3(p, a + np.array([-46, -40]), a + np.array([4, -18]), a + np.array([54, -40]))
    p.titulo(354, 350, 326, 'O que cada giro testa', PET, None, 16.4) if False else cab(p, 354, 326, 'O que cada giro testa', '', PET, 350, 16.4); p.linhas(354, 384, ('Sentado, pernas soltas a 90°. Gire o pé para', 'fora e para dentro.'), 13.8, NAN, 700); p.linhas(354, 436, ('Pé para fora: menisco medial.', 'Pé para dentro: menisco lateral.'), 14.4, COR, 900); p.linhas(354, 488, ('Dor na linha articular, ou um ressalto sob o', 'dedo, fala a favor de lesão do menisco.'), 13.8, NAN, 700); p.linhas(354, 540, ('No Appley, repita puxando o pé: se a dor', 'alivia, é menisco. Se continua, é outra', 'estrutura do joelho.'), 13.8, NAN, 700); p.h = yf + 8; p.salva()


def f157():
    p, r = _dois('fig-36-5', (('i157a', 'Normal', ('A nádega do lado suspenso sobe um pouco:', 'o glúteo médio direito segura a pelve'), (0, .0, 1, .995)), ('i157b', 'Trendelenburg positivo', ('A nádega do lado suspenso cai. O lado', 'doente é o que sustenta o peso'), (0, .0, 1, .995))))
    for i, (g, x, yf, k) in enumerate(r): a, b = k['crE'], k['crD']; u = (b - a) / np.linalg.norm(b - a); _trac(p, [a - u * 46, b + u * 46], COR, 2.4, '8 6'); cartao(p, x + 316, 150 if i == 0 else 150, ('Glúteo médio' if i == 0 else 'Glúteo médio fraco',), k['gluteo'], 'end', COR, 13.4)
    p.salva()


def f159():
    p = Placa(680, 640, 'fig-37-2'); w = 452
    for i, (q, t, c, ls) in enumerate((('a', 'Tendão íntegro', VERDE, ('Aperte o meio da', 'panturrilha.', 'O músculo puxa o tendão,', 'e o pé desce sozinho.')), ('b', 'Tendão rompido', COR, ('O músculo puxa, mas a', 'força não chega ao', 'calcanhar: o pé não', 'se mexe.')))):
        y = 20 + i * 316; cab(p, 0, 680, t, '', c, y, 17); g = p.prancha('i159' + q, 0, y + 14, w, (0, .0, 1, .985)); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i159' + q).items()}; p.linhas(476, y + 160, ls, 14.4, NAN, 700); t_, n_, d_ = k['tor'], k['repouso'], k['dedos']; _trac(p, [t_ + (n_ - t_) * .22, t_ + (n_ - t_) * 1.1], PET, 2.2, '7 6')
        if q == 'a': a = t_ + (n_ - t_) * 1.02; b = t_ + (d_ - t_) * 1.12; m = (a + b) / 2 + (a - t_ + b - t_) * .10; arco3(p, a + (b - a) * .12, m, b + (a - b) * .06); cartao(p, 476, y + 50, ('Tendão calcâneo',), k['tendao'], 'start', PET, 14)
        else: cartao(p, 476, y + 50, ('Falha 2 a 6 cm', 'acima do calcanhar'), k['falha'], 'start', COR, 14)
    p.h = y + 14 + h + 4; p.salva()


def f160():
    p, r = _dois('fig-37-3', (('i160a', 'Vista lateral (de fora)', ('Aperte a borda posterior e a ponta do', 'maléolo, nos últimos 6 cm da fíbula'), (0, .0, 1, .99)), ('i160b', 'Vista medial (de dentro)', ('Aperte a borda posterior e a ponta do', 'maléolo, nos últimos 6 cm da tíbia'), (0, .0, 1, .99))))
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 13.4); g, x, yf, k = r[0]; L(316, 66, ('Maléolo', 'lateral'), k['fibula'], 'end', COR); L(316, 150, ('Base do 5º', 'metatarso'), k['mt5'], 'end', COR); a, b = k['fibula_cima'], k['fibula_ponta']; X = 76; p.traco([(X + 8, a[1]), (X, a[1]), (X, b[1]), (X + 8, b[1])], PET, 1.8); cartao(p, X - 8, (a[1] + b[1]) / 2 + 4, ('6 cm',), None, 'end', PET, 13)
    g, x, yf, k = r[1]; L(364, 66, ('Maléolo', 'medial'), k['tibia'], 'start', COR); L(364, 150, ('Navicular',), k['navicular'], 'start', COR); a, b = k['tibia_cima'], k['tibia_ponta']; X = 636; p.traco([(X - 8, a[1]), (X, a[1]), (X, b[1]), (X - 8, b[1])], PET, 1.8); cartao(p, X - 2, a[1] - 14, ('6 cm',), None, 'middle', PET, 13); p.salva()


def f161():
    p, g = _tres('fig-37-4', (('i161a', 'Normal', ('Cartilagem lisa, espaço', 'preservado, sinóvia fina')), ('i161b', 'Osteoartrite', ('Cartilagem gasta, espaço', 'estreito e osteófitos')), ('i161c', 'Artrite reumatoide', ('Sinóvia grossa e inflamada', 'invade cartilagem e osso'))), corte=(0, .0, 1, 1), alt=430)
    L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 12.8)
    for i, ((f, x, yf), q) in enumerate(zip(g, 'abc')):
        k = {n: np.array(f(v)) for n, v in pts('i161' + q).items()}
        if i == 0: L(10, 64, ('Osso',), k['osso'], 'start'); L(10, yf - 60, ('Sinóvia',), k['sino'], 'start'); L(208, yf - 60, ('Cápsula',), k['capsula'], 'end'); L(208, 64, ('Cartilagem',), k['cart'], 'end')
        if i == 1: L(x + 208, 64, ('Osteófito',), k['bico'], 'end', COR); L(x + 10, yf - 60, ('Cartilagem', 'gasta'), k['cart'], 'start', COR)
        if i == 2: L(x + 208, 64, ('Sinóvia', 'inflamada'), k['pano'], 'end', COR)
    p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()['f' + n]()
