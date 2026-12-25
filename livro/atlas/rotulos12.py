"""Rótulos do lote E das 214 imagens (162 a 214): mamas, geniturinário, nervoso, psíquico, criança e roteiro."""
from rotulos11 import *
from rotulos11 import _dois, _tres, _trac, _redonda
A_ = lambda x, y: np.array([x, y], float)


def K_(p, tam=13.4): return lambda x, y, ls, alvo, an='start', c=PET, t=tam: cartao(p, x, y, (ls,) if isinstance(ls, str) else ls, alvo, an, c, t)


def pontos_(g, nome): return {k: np.array(g(v)) for k, v in pts(nome).items()}


def f162():
    p = Placa(680, 680, 'abertura-09'); p.imagem(PL + 'i162.png', 0, 0, 680); p.salva()


def f163():
    p, r = _dois('fig-38-1', (('i163a', 'Normal', ('Ligamentos longos e soltos:', 'a pele fica lisa'), (0, .0, 1, 1)), ('i163b', 'Com tumor', ('O tumor encurta o ligamento,', 'e a pele afunda naquele ponto'), (0, .0, 1, 1)))); L = K_(p)
    g, x, yf, k = r[0]; h = yf - 35; q = lambda u, v, x=0: A_(x + 326 * u, 35 + h * v)
    L(10, 66, ('Ligamento', 'de Cooper'), q(.49, .335)); L(10, 128, 'Lóbulo', q(.50, .43)); L(10, yf - 80, 'Ducto', q(.27, .60)); L(10, yf - 34, 'Gordura', q(.52, .79)); L(316, yf - 12, ('Músculo peitoral',), q(.84, .86), 'end')
    L(364, 66, 'Covinha', q(.415, .345, 354), c=COR); L(364, 112, ('Ligamento', 'encurtado'), q(.455, .365, 354), c=COR) if False else None; L(364, yf - 34, 'Tumor', q(.50, .455, 354), c=COR); L(670, 66, ('Ligamento', 'encurtado'), q(.72, .335, 354), 'end', COR); p.salva()


def f164():
    p, r = _dois('fig-38-2', (('i164a', 'Pele normal', ('A linfa escoa, e a pele', 'fica fina e lisa'), (0, .12, 1, .97)), ('i164b', 'Casca de laranja', ('Linfa parada: a pele incha, e só os poros', 'ficam presos no fundo'), (0, .0, 1, .97))), alt=460); L = K_(p)
    for i, (g, x, yf, k) in enumerate(r):
        L(x + 10, 60 if i else 56, 'Poro' if i == 0 else 'Poro no fundo', k['poro'], c=COR if i else PET); L(x + 316, 60 if i else 56, ('Vaso linfático',) if i == 0 else ('Linfático entupido',), k['linf'] + (A_(0, 0) if i == 0 else A_(6, 30)), 'end', COR if i else PET); L(x + 10, yf - 14, 'Derme' if i == 0 else 'Derme inchada', k['derme'] + A_(-22, 12), c=COR if i else PET)
    p.salva()


def f165():
    p, r = _dois('fig-39-1', (('i165a', 'Nódulo que tranquiliza', ('Liso e elástico.', 'Escapa dos dedos'), (0, .16, 1, .96)), ('i165b', 'Nódulo que preocupa', ('Duro como pedra e irregular.', 'Quase nunca dói'), (0, .16, 1, .96))), alt=440); L = K_(p)
    g, x, yf, k = r[0]; c = k['nodulo']; L(10, 60, 'Borda nítida', k['borda'] + A_(4, -4)); _trac(p, [c + A_(58 + 40 * np.cos(t), 26 * np.sin(t)) for t in np.linspace(-1.35, 1.35, 24)], AZUL, 1.8, '5 4'); seta2(p, [c + A_(10, 0), c + A_(66, 0)], AZUL, 4.6); seta2(p, [c + A_(-10, 0), c + A_(-56, 0)], AZUL, 4.6) if False else None; L(316, 60, ('Móvel',), c + A_(62, -6), 'end', AZUL)
    g, x, yf, k = r[1]; L(364, 60, 'Pele repuxada', k['covinha'], c=COR); L(670, 60, 'Preso à pele', k['preso'], 'end', COR); L(364, yf - 12, 'Borda irregular', k['borda'] + A_(8, 6), c=COR); L(670, yf - 12, 'Preso ao músculo', k['presom'] + A_(4, 2), 'end', COR); p.salva()


def f166():
    p, r = _dois('fig-39-2', (('i166a', 'Um ducto só: investigue', ('De um lado, por um furo, sozinho:', 'com sangue ou claro como água'), (0, .04, 1, .96)), ('i166b', 'Vários ductos: tranquiliza', ('Dos dois lados, por vários furos,', 'só quando aperta'), (0, .04, 1, .96))), alt=460); L = K_(p)
    g, x, yf, k = r[0]; L(10, 62, 'Gota com sangue', k['gota0'] + A_(-8, 2), c=COR); L(316, 116, 'Papiloma', k['papiloma'] + A_(4, -4), 'end', COR); g, x, yf, k = r[1]; L(364, 62, 'Líquido verde', k['gota0'], c=VERDE); L(670, 116, ('Ductos', 'dilatados'), k['d3'] + A_(-4, -20), 'end', VERDE); p.salva()


def f168():
    p = Placa(680, 900, 'fig-40-2'); w = 218; C = (0, .03, 1, .97)
    for i, (q, t, ls, c) in enumerate((('normal', 'Normal', ('Ovo liso e elástico. O epidídimo', 'fica atrás e acima'), PET), ('hidro', 'Hidrocele', ('Água em volta. A lanterna', 'acende em vermelho'), AZUL), ('varico', 'Varicocele', ('Veias tortas: “saco de', 'minhocas”. Some na maca'), AZUL), ('tumor', 'Tumor', ('Nódulo duro dentro do testículo,', 'que em geral não dói'), COR), ('torcao', 'Torção', ('O cordão gira. Testículo alto', 'e deitado, muita dor: corra'), COR))):
        x = (i % 3) * 231 + (115 if i > 2 else 0); y = 20 + (i // 3) * 372; g, yf = quadro(p, 'i168' + q, x, y, w, t, ls, C, c, 16, 13.2); k = pontos_(g, 'i168' + q); L = K_(p, 12.6)
        if i == 0: L(x + 10, y + 44, 'Cordão', k['cordao'] + A_(-6, 0)); L(x + 10, y + 100, 'Epidídimo', k['cabeca']); L(x + 208, yf - 12, 'Testículo', k['testiculo'] + A_(4, 10), 'end')
        if i == 1: L(x + 10, y + 60, 'Líquido', k['liquido'] + A_(-2, -40), c=AZUL)
        if i == 2: L(x + 10, y + 60, ('Veias', 'dilatadas'), k['veia'] + A_(-6, 0), c=AZUL)
        if i == 3: L(x + 10, y + 60, 'Nódulo', k['tumor'] + A_(-6, -8), c=COR)
        if i == 4: L(x + 10, y + 60, 'Cordão torcido', k['giro'], c=COR)
    p.h = y + 15 + 218 * 560 / 420 * .94 + 44; p.salva()


def f169():
    p = Placa(680, 653, 'fig-41-1'); g = p.prancha('i169', 0, 0, 680); k = pontos_(g, 'i169'); L = K_(p, 13.8)
    L(12, 60, 'Alça de intestino', k['alca'] + A_(-20, -20)); L(12, 186, 'Útero', k['utero'] + A_(-30, 0), c=COR); L(12, 300, 'Bexiga', k['bexiga'] + A_(-30, 0)); L(12, 420, ('Sínfise', 'púbica'), k['pubis'] + A_(-14, 6)); L(12, 560, 'Uretra', k['uretra']); L(178, 636, 'Vagina', k['vagina'] + A_(4, 14)); L(668, 60, 'Sacro', k['sacro'], 'end'); L(668, 300, 'Reto', k['reto'] + A_(6, 0), 'end'); L(668, 440, 'Cóccix', k['coccix'], 'end'); L(668, 380, ('Fundo de saco', 'de Douglas'), k['douglas'], 'end', COR); L(668, 500, 'Colo do útero', k['colo'], 'end', COR); L(668, 620, 'Ânus', k['anus'], 'end'); p.salva()


def f170():
    p = Placa(680, 453, 'fig-41-2'); g = p.prancha('i170', 0, 0, 680); k = pontos_(g, 'i170'); L = K_(p, 13.6)
    L(340, 26, 'Fundo do útero', k['fundo'], 'middle'); L(12, 40, 'Trompa', k['tubad']); L(12, 330, ('Fímbrias',), k['fimbd']); L(668, 40, 'Trompa', k['tubae'], 'end'); L(668, 330, ('Ovário',), k['ovarioe'] + A_(6, 6), 'end', COR); L(668, 390, ('Endométrio',), k['endometrio'] + A_(84, 0), 'end') if False else None; L(12, 392, 'Miométrio', k['miometrio']); L(200, 440, 'Colo do útero', k['colo'], 'middle', COR); L(668, 392, 'Endométrio', A_(680 * .555, 453 * .37), 'end'); L(490, 440, 'Vagina', k['vagina'] + A_(6, 0), 'middle'); p.salva()


def f172():
    p = Placa(680, 780, 'fig-42-2'); w = 326; C = (0, .10, 1, .93)
    for i, (q, t, ls, c) in enumerate((('normal', 'Normal', ('Do tamanho de uma castanha, com sulco', 'no meio. Lisa e elástica, só incomoda'), PET), ('hiper', 'Hiperplasia benigna', ('Grande e redonda, o sulco quase some.', 'Lisa e elástica, dói pouco'), OCRE), ('aguda', 'Prostatite aguda', ('Grande, mole e quente. A dor é extrema:', 'não massageie'), COR), ('cancer', 'Câncer', ('Torta, com o sulco apagado.', 'Dura, com nós'), COR))):
        x = (i % 2) * 354; y = 20 + (i // 2) * 396; g, yf = quadro(p, 'i172' + q, x, y, w, t, ls, C, c, 16.4, 13.6); k = pontos_(g, 'i172' + q); L = K_(p, 13)
        if i == 0: L(x + 10, y + 42, ('Vesícula', 'seminal'), k['vesicula']); L(x + 316, y + 42, ('Ducto', 'deferente'), A_(2 * (x + 163) - k['defer'][0], k['defer'][1]), 'end'); L(x + 10, yf - 14, 'Sulco mediano', k['sulco']); L(x + 316, yf - 14, 'Uretra', k['uretra'], 'end')
        if i == 3: L(x + 316, y + 42, 'Nódulo duro', k['nodulo'], 'end', COR)
    p.h = 20 + 396 + 15 + 326 * 480 / 420 * .83 + 17 + 13.6 * 2.7; p.salva()


def suave_(pts_, n=60):
    from scipy.interpolate import CubicSpline
    q = np.array([tuple(a) for a in pts_], float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1) ** .5)]; return [tuple(a) for a in CubicSpline(t, q)(np.linspace(0, t[-1], n))]


def fibra(p, pts_, c, e=5., borda=5.):      # nervo com seta na ponta, sobre faixa clara
    q = suave_(pts_); p.seta(q, CREME, e + borda); p.seta(q, c, e)


def f173(): p = Placa(680, 680, 'abertura-10'); p.imagem(PL + 'i173.png', 0, 0, 680); p.salva()


def f200(): p = Placa(680, 680, 'abertura-11'); p.imagem(PL + 'i200.png', 0, 0, 680); p.salva()


def f177():
    p = Placa(680, 600, 'fig-44-2'); g, yf = quadro(p, 'i177a', 0, 20, 372, 'Visto de cima', (), (0, .0, 1, 1), PET, 16.4); k = pontos_(g, 'i177a'); L = K_(p, 13.6)
    L(12, 62, ('Olho', 'esquerdo'), k['olho'] + A_(-20, -10)); L(360, 62, ('Olho', 'direito'), A_(372 - k['olho'][0], k['olho'][1]) + A_(16, -10), 'end'); L(12, 236, 'Nervo óptico', k['nervo']); L(360, 252, 'Quiasma óptico', k['quiasma'] + A_(4, 0), 'end', COR); L(12, 312, 'Trato óptico', k['trato']); L(360, 330, ('Corpo', 'geniculado'), A_(372 - k['genic'][0], k['genic'][1]), 'end'); L(12, 470, ('Radiação', 'óptica'), k['radiacao']); L(12, 574, 'Córtex occipital', k['cortex'] + A_(-6, 4))
    g, y2 = quadro(p, 'i177b', 398, 20, 282, 'De lado, no centro da cabeça', (), (0, .06, 1, .98), PET, 16.4); k = pontos_(g, 'i177b'); L(410, 62, 'Quiasma óptico', k['quiasma'] + A_(-16, 2), 'start', COR); L(670, y2 - 60, 'Hipófise', k['hipofise'] + A_(10, 0), 'end', OCRE); L(410, y2 - 14, 'Sela turca', k['sela'] + A_(0, 6))
    y = y2 + 30
    for t, ls, c in (('No quiasma, metade cruza', ('Só as fibras de dentro da retina, que', 'enxergam o lado de fora do campo.'), PET), ('Tumor da hipófise', ('Aperta o quiasma por baixo. Somem as duas', 'metades de fora: hemianopsia bitemporal.'), COR), ('Lesão atrás do quiasma', ('Some a mesma metade nos dois olhos,', 'do lado oposto à lesão: hemianopsia', 'homônima.'), AZUL)): p.texto(398, y, t, 14, c, 900); p.linhas(398, y + 18, ls, 13.4, NAN, 700); y += 34 + 18 * len(ls)
    p.h = yf + 6; p.salva()


def f180():
    p, r = _dois('fig-44-5', (('i180a', 'Olho direito, visto de fora', ('III: quase todos. VI: só o reto lateral.',), (0, .04, 1, 1)), ('i180b', 'Olho direito, visto de cima', ('IV: só o oblíquo superior, que passa pela', 'tróclea, uma polia do lado do nariz.'), (0, .02, 1, .87)))); L = K_(p, 13)
    g, x, yf, k = r[0]; L(10, 60, 'Reto superior', k['rs'] + A_(-40, 2)); L(316, 56, ('Levantador da', 'pálpebra'), k['lev'] + A_(-14, -6), 'end') if False else None; L(10, 150, 'Reto lateral', k['rl'] + A_(-40, 0), c=AZUL); L(10, yf - 10, 'Reto inferior', k['ri'] + A_(-20, 0)); L(316, yf - 10, 'Oblíquo inferior', k['oi'], 'end')
    g, x, yf, k = r[1]; L(364, 56, 'Tróclea', k['tr'], c=COR); L(364, yf - 60, ('Oblíquo', 'superior'), k['os'] + A_(-12, 46), c=COR); L(364, 150, ('Reto', 'medial'), k['rm']); L(670, 56, 'Reto superior', k['rs'] + A_(4, 0), 'end'); L(670, yf - 60, ('Reto', 'lateral'), k['rl'] + A_(-4, 26), 'end', AZUL); p.salva()


def f181():
    p, r = _dois('fig-44-6', (('i181a', 'Papila normal', ('Rosada, com a borda nítida', 'em toda a volta'), (0, 0, 1, 1)), ('i181b', 'Papiledema', ('Pressão alta dentro do crânio: a borda some,', 'as veias incham e depois sangra'), (0, 0, 1, 1)))); L = K_(p, 13.2)
    g, x, yf, k = r[0]; L(316, 56, 'Papila', k['papila'] + A_(8, -8), 'end'); L(10, 56, 'Veia', k['veia']); L(10, yf - 8, 'Mácula', k['macula']); L(316, yf - 8, 'Borda nítida', k['borda'] + A_(4, 14), 'end')
    g, x, yf, k = r[1]; L(364, 56, ('Veia inchada', 'e torta'), k['veia'] + A_(-8, -4), c=COR); L(670, yf - 8, 'Borda borrada', k['borda'] + A_(46, 38), 'end', COR); L(364, yf - 8, ('Sangramento', 'em chama') if False else ('Sangramento',), k['hemo2'] + A_(-4, 4), c=COR); p.salva()


def f191():
    p = Placa(680, 700, 'fig-46-5'); g = p.prancha('i191', 0, 0, 466); k = pontos_(g, 'i191'); L = K_(p, 14.4)
    L(12, 34, 'Córtex motor', k['cortex'] + A_(2, 0), c=COR); L(12, 262, ('Cápsula', 'interna'), k['capsula']); L(454, 300, ('Ponte',), k['tronco'], 'end'); L(12, 396, ('Cruza no bulbo,', 'na parte de baixo'), k['cruza'] + A_(0, -4), c=COR); L(454, 440, 'Medula', k['via1'] + A_(-4, -6), 'end'); L(454, 474, 'Músculo', k['musculo'] + A_(0, -6), 'end') if False else None
    p.lente('i191', 98, 566, 78, (.465, .812), .17, tuple(k['seccao'] + A_(20, 4)), 26., cor=PET); p.texto(98, 668, 'Medula em corte', 13.4, PET, 900, 'middle')
    x = 484; p.titulo(x, 60, 196, 'Primeiro neurônio', COR, 'central') if False else None
    for y, t, c, ls in ((52, 'Primeiro neurônio', COR, ('Do córtex até a medula.', 'É o central.', 'Sem ele: duro, vivo,', 'dedão para cima.')), (218, 'O cruzamento', PET, ('Lesão no cérebro aparece', 'do outro lado do corpo.')), (386, 'Segundo neurônio', OCRE, ('Da medula até o músculo.', 'É o periférico.', 'Sem ele: mole, mudo,', 'murcho.'))): p.traco([(x, y + 8), (680, y + 8)], c, 2); p.texto(x, y, t, 16, c, 900); p.linhas(x, y + 28, ls, 14, NAN, 700)
    p.salva()


def f193():
    p = Placa(680, 520, 'fig-47-2'); g = p.prancha('i193', 0, 20, 680, (0, .06, 1, .98)); k = pontos_(g, 'i193'); L = K_(p, 14)
    p.texto(340, 20, 'Trás', 14.6, CINZA, 900, 'middle'); L(12, 46, ('Cordão posterior:', 'vibração e posição'), k['post'] + A_(-2, 6), c=AZUL); L(668, 46, ('Trato corticoespinhal:', 'movimento'), k['corticod'] + A_(4, -8), 'end', COR); L(668, 420, ('Trato espinotalâmico:', 'dor e temperatura'), k['espinod'] + A_(6, 6), 'end', OCRE); L(12, 420, ('Substância', 'cinzenta'), k['cinzenta'])
    L(12, 250, ('Raiz de trás:', 'entra a', 'sensibilidade'), k['raizp'] + A_(-46, 26)) if False else None; L(12, 300, ('Raiz posterior', 'e gânglio'), k['ganglio'] + A_(0, 10)); L(668, 300, ('Raiz anterior',), k['raizad'], 'end'); p.texto(340, p.ult[3] + 20 + 20, 'Frente', 14.6, CINZA, 900, 'middle') if False else p.texto(340, 470, 'Frente', 14.6, CINZA, 900, 'middle'); p.h = 484; p.salva()


def f209():
    p = Placa(680, 700, 'fig-54-3'); g = p.prancha('i209', 0, 0, 330); k = pontos_(g, 'i209'); L = K_(p, 13.8)
    x = 356
    for y, t, c, ls, a in ((66, 'Fontanela anterior', COR, ('A maior, em losango. É a “moleira”', 'que você palpa.'), k['anterior'] + A_(14, 0)), (232, 'Fontanela posterior', COR, ('Menor, em triângulo.',), k['posterior'] + A_(4, 0)), (330, 'Suturas', PET, ('Abertas no recém-nascido: os ossos', 'ainda não se soldaram.'), k['coronal'])):
        p.texto(x, y, t, 16, c, 900); p.linhas(x, y + 21, ls, 13.8, NAN, 700); guia(p, (x - 6, y - 5), a, c) if t != 'Suturas' else guia(p, (x - 6, y - 5), k['lambdoide'] * A_(-1, 1) + A_(330, 0), c)
    p.texto(165, 16, 'Frente', 13.4, CINZA, 900, 'middle') if False else None; y = 446
    for i, (q, t, ls, c) in enumerate((('a', 'Plana', ('Normal, com o bebê sentado', 'e calmo'), VERDE), ('b', 'Funda', ('Falta água: desidratação',), OCRE), ('c', 'Cheia demais', ('Pressão alta dentro do crânio',), COR))): X = i * 231; g, yf = quadro(p, 'i209' + q, X, y, 218, t, ls, (0, 0, 1, 1), c, 15.6, 13.2); k = pontos_(g, 'i209' + q); K_(p, 12)(X + 109, yf - 6, 'Fontanela', k['membrana'], 'middle', c) if i == 0 else None
    p.h = yf + 17 + 13.2 * 2.4; p.salva()


def f211():
    p = Placa(680, 558, 'fig-55-2'); g = p.prancha('i211', 0, 0, 680); k = pontos_(g, 'i211'); L = K_(p, 15)
    L(12, 34, ('Uma veia:', 'grande, parede fina'), k['veia'] + A_(-40, -10), c=AZUL); L(668, 34, 'Geleia de Wharton', k['gelatina'] * A_(-1, 1) + A_(680, 0), 'end'); L(340, 536, ('Duas artérias: pequenas, parede grossa',), k['art1'] + A_(10, 14), 'middle', COR); guia(p, (430, 518), tuple(k['art2'] + A_(-10, 14)), COR); p.salva()


def f187():
    import json; p = Placa(680, 470, 'fig-46-1'); g = p.prancha('i187', 30, 44, 400); k = pontos_(g, 'i187'); H = p.ult[3]; c = p.prancha('i187c', 410, 150, 270); m = pontos_(c, 'i187c'); L = K_(p, 13.6)
    q = [(A_(30 + x * 400, 44 + y * H), f) for x, y, f in json.load(open(PL + 'i187-chute.json'))]; run = []
    for a, f in q + [(None, 0)]:
        if f: run.append(tuple(a)); continue
        if len(run) > 3: p.livre('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="5 4"/>' % (' '.join('%.1f,%.1f' % v for v in run), CINZA))
        run = []
    fibra(p, [k['quad'] + A_(4, -6), A_(292, 44), A_(364, 28), A_(424, 74), m['ganglio'] + A_(-3, -5)], AZUL, 4.4); fibra(p, [m['raiza'] + A_(-8, 0), A_(426, 282), A_(372, 196), k['quadc'] + A_(-2, 4)], COR, 4.4)
    p.traco([tuple(m['raizp']), tuple(m['cinzenta'])], AZUL, 2.6) if False else None
    cartao(p, 12, 34, ('Martelo no ligamento patelar',), tuple(k['lig'] + A_(-2, 0)), 'start', PET, 13.6); L(12, 250, ('Quadríceps', 'estica'), k['quad'] + A_(-40, 14)) if False else None
    p.cheio((330, 33), 1, 11, AZUL); p.cheio((394, 236), 2, 11, COR); p.texto(545, 140, 'Medula em corte', 15, PET, 900, 'middle')
    y = 368; x = 424
    p.cheio((x + 9, y - 5), 1, 9, AZUL); p.linhas(x + 26, y, ('O músculo estica e avisa. O aviso', 'entra por trás: raiz posterior.'), 13.4, NAN, 700); p.cheio((x + 9, y + 43), 2, 9, COR); p.linhas(x + 26, y + 48, ('A ordem sai pela frente: raiz', 'anterior. A perna chuta.'), 13.4, NAN, 700); p.salva()


def f189():
    p = Placa(680, 520, 'fig-46-3'); L = K_(p, 13.6); r = []
    for n, x, w, t, ls, cor, corte in (('i189a', 0, 290, 'Como riscar', ('Objeto rombo, devagar, por 5 ou 6', 'segundos. Suba pela borda de fora e', 'curve para dentro na frente do pé.'), PET, (0, .06, 1, .94)), ('i189b', 312, 174, 'Resposta normal', ('O hálux desce:', 'flexão plantar.'), VERDE, (.14, .10, 1, .92)), ('i189c', 506, 174, 'Sinal de Babinski', ('O hálux sobe: extensão.', 'O leque dos outros dedos', 'não conta.'), COR, (.14, .10, 1, .92))): g, yf = quadro(p, n, x, 20, w, t, (), corte, cor, 15.6); r.append((g, x, yf, pontos_(g, n))); r[-1] += (ls,)
    base = max(q[2] for q in r) + 22
    for q in r: p.linhas(q[1], base, q[4], 13.6, NAN, 700)
    k = r[0][3]; v = [tuple(k['v%d' % i]) for i in range(8)]; w = suave_(v, 80); p.seta(w, CREME, 7.); p.seta(w, COR, 3.6)
    k = r[1][3]; seta2(p, [tuple(k['halux'] + A_(8, -44)), tuple(k['halux'] + A_(8, -12))], VERDE, 5.) if False else None
    p.h = base + 13.6 * 3.2 + 6; p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()['f' + n]()
