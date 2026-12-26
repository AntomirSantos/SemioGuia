"""Rótulos do lote B das 214 imagens (47 a 79): cabeça, pescoço e coração."""
from rotulos8 import *
from rotulos8 import _redonda
VD_ = '#1D7F52'


def fluxo(p, g, pts_, cor='#FFFFFF', esp=5.2):
    """seta de fluxo por cima da pintura: miolo claro com borda escura"""
    q = [g(a) for a in pts_]; p.seta(q, PET, esp + 2.6); p.seta(q, cor, esp)


def f71():
    p = Placa(680, 540, 'fig-17-3'); w = 326
    for i, (t, s, ls) in enumerate((('Primeira bulha (B1)', 'Começo da sístole', ('Fecham as valvas de entrada:', 'mitral e tricúspide')), ('Segunda bulha (B2)', 'Começo da diástole', ('Fecham as valvas de saída:', 'aórtica e pulmonar')))):
        x = i * 354; g, y = quadro(p, f'v71-{i + 1}', x, 16, w, t, ls, (0, .02, 1, .985), COR, 17, 15, s)
        for q, n in (((-33, 12), 'AD'), ((-4, 2) if i == 0 else (-10, -26), 'VD'), ((52, 26), 'AE'), ((30, -8) if i == 0 else (32, -22), 'VE')): a = g(q); cartao(p, a[0], a[1] + 5, (n,), None, 'middle', PET, 14.4, 900, folga=(5, 3))
        for q, n, f, d in (((44, -3), 'M', i == 0, (18, -10)), ((-29, -14), 'T', i == 0, (-15, -14)), ((21, 15), 'A', i == 1, (0, -20) if i else (0, 6)), ((-2, 30), 'P', i == 1, (0, -20) if i else (0, 2))): a = g(q); (p.cheio if f else p.disco)((a[0] + d[0], a[1] + d[1]), n, 9, COR if f else CINZA)
    p.texto(0, 508, 'AD e AE: átrios direito e esquerdo. VD e VE: ventrículos direito e esquerdo.', 13.4, NAN, 700); p.texto(0, 527, 'M: mitral. T: tricúspide. A: aórtica. P: pulmonar. Em vermelho, a que fecha e faz o som.', 13.4, NAN, 700); p.salva()


def f73():
    p = Placa(680, 952, 'fig-18-1'); w = 326
    for i, (t, s, ls) in enumerate((('Estenose aórtica', 'Sístole', ('Abre mal: o sangue sai', 'para a aorta por uma fresta')), ('Insuficiência mitral', 'Sístole', ('Fecha mal: o sangue volta', 'para o átrio esquerdo')), ('Insuficiência aórtica', 'Diástole', ('Fecha mal: o sangue volta', 'da aorta para o ventrículo')), ('Estenose mitral', 'Diástole', ('Abre mal: o sangue desce', 'para o ventrículo por uma fresta')))):
        x = (i % 2) * 354; y0 = 16 + (i // 2) * 488; g, y = quadro(p, f'v73-{i + 1}', x, y0, w, t, ls, (0, .02, 1, .97), COR if i in (0, 1) else AZUL, 17, 14.6, s)
        for q, ls_ in (((9, 46), ('Aorta',)), ((53, 34), ('Átrio', 'esquerdo'))): a = g(q); [p.texto(a[0] - (6 if ls_[0] == 'Aorta' else 0), a[1] + 13.5 * j, '~' * (j > 0) + l, 12.4, PET, 800, 'middle') for j, l in enumerate(ls_)]
        a = g((45, -57 if i < 2 else -60)); cartao(p, a[0], a[1], ('Ventrículo', 'esquerdo'), None, 'middle', PET, 12.4, 800, folga=(5, 4))
        q = {0: [(17, 40), (10, 56)], 1: [(50.5, 14), (53.5, 27)], 2: [(27, -12), (32, -25)], 3: [(36, -23), (36.4, -36)]}[i]; p.seta([g(z) for z in q], COR, 4.2)
    p.salva()


def f72():
    p = Placa(680, 372, 'fig-17-4'); w = 326
    for i, (n, t, s, ls) in enumerate((('i72-diaf', 'Diafragma', 'Mão firme', ('Agudos: B1, B2, cliques,', 'estalidos e a maioria dos sopros')), ('i72-sino', 'Campânula', 'Mão leve', ('Graves: B3, B4 e o ruflar', 'da estenose mitral')))):
        x = i * 354; g, y = quadro(p, n, x, 16, w, t, ls, (0, 0, 1, .80), PET, 17, 14.6, s); c = g((0, -14 if i == 0 else -9)); p.texto(c[0], c[1], 'A pele afunda' if i == 0 else 'A pele quase não se mexe', 13.6, NAN, 900, 'middle', halo=True)
        if i == 0: [p.seta([g((q, 33)), g((q, 24))], COR, 4) for q in (0,)]
    p.salva()


def f56():
    p = Placa(680, 566, 'fig-14-1'); g = p.prancha('i56', 0, 52, 680, (0, 0, 1, 1)); L = lambda x, y, ls, q, an='start', c=PET: p.chamada(x, y, ls, g(q), an, c, 14, 800, halo=True)
    L(4, 26, ('Pavilhão auricular',), (-26, 33)); L(196, 22, ('Osso temporal',), (22, 34)); L(330, 22, ('Martelo',), (38, 15)); L(404, 22, ('Bigorna',), (44, 15)); L(480, 22, ('Estribo',), (47, 6.5)); L(676, 22, ('Canais', 'semicirculares'), (75, 24), 'end')
    L(4, 420, ('Conduto auditivo', 'externo'), (14, 1)); L(196, 474, ('Membrana', 'timpânica'), (38.4, -6)); L(330, 502, ('Tuba auditiva',), (72, -26.5)); L(560, 502, ('Cóclea',), (75, -12)); L(676, 100, ('Nervo', 'vestibulococlear'), (102, 11), 'end')
    p.traco([(4, 528), (322, 528)], AZUL, 3); p.texto(4, 550, 'Porta da frente: defeito aqui dá perda condutiva', 13.4, AZUL, 900); p.traco([(362, 528), (676, 528)], ROXO, 3); p.texto(362, 550, 'Dentro da sala: perda neurossensorial', 13.4, ROXO, 900); p.salva()


def cartao(p, x, y, ls, alvo=None, an='start', cor=PET, tam=14.4, peso=900, corl=None, folga=(8, 6)):
    """rótulo sobre cartão claro, para fundo escuro ou cheio de detalhe; alvo: ponto da folha onde o fio termina"""
    from placa import largura
    w = max(largura(l, tam, peso) for l in ls); h = tam * 1.18 * len(ls); x0 = (x if an == 'start' else x - w if an == 'end' else x - w / 2) - folga[0]; y0 = y - tam * .82 - folga[1] / 2; W, H = w + 2 * folga[0], h + folga[1]
    if alvo is not None:
        ax, ay = alvo; bx = min(max(ax, x0), x0 + W); by = min(max(ay, y0), y0 + H); p.traco([(bx, by), alvo], CREME, 3.2, alfa=.85); p.traco([(bx, by), alvo], corl or cor, 1.3); p.livre(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.6" fill="{corl or cor}"/>')
    p.livre(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{W:.1f}" height="{H:.1f}" rx="6" fill="{CREME}" fill-opacity=".94" stroke="{corl or cor}" stroke-opacity=".35" stroke-width="1"/>'); p.linhas(x, y, ls, tam, cor, peso, an)


def _tres(nome, itens, w=218, h=None, corte=(0, 0, 1, 1), tam=15.6, tl=13.2, alt=None, num=False):
    """três quadros lado a lado, com título e nota"""
    p = Placa(680, alt or 400, nome); g = []
    for i, (a, t, ls) in enumerate(itens):
        x = i * 231; c = corte[i] if isinstance(corte, list) else corte
        if num: p.cheio((x + 10, 15), str(i + 1), 10); p.texto(x + 26, 20, t, tam, PET, 900); p.traco([(x, 30), (x + w, 30)], PET, 2)
        else: cab(p, x, w, t, '', PET, 20, tam)
        g.append((p.prancha(a, x, 38, w, c), x, 38 + p.ult[3])); p.linhas(x, 38 + p.ult[3] + 18, ls, tl, NAN, 700)
    return p, g


def f49():
    p = Placa(680, 640, 'fig-12-2'); w = 326
    for i, (n, c, t, ls) in enumerate((('i49a', 'i49-1', 'Boca fechada', ()), ('i49b', 'i49-2', 'Boca aberta', ()))):
        x = i * 354; cab(p, x, w, t, '', PET, 20, 17); g = p.prancha(n, x, 36, w, (0, .02, 1, .885)); a = g(pts(n)['atm']); cx, cy, r = x + 163, 474, 124
        q = p.lente(c, cx, cy, r, (.5, .5), .86, a, 13)
        if i == 0: p.chamada(x + 2, 322, ('Fossa', 'mandibular'), q((0, 11)), 'start', PET, 13.4, 900, halo=True); p.chamada(x + 326, 366, ('Disco',), q((5, 7.6)), 'end', PET, 13.4, 900, halo=True); p.chamada(x + 326, 590, ('Tecido atrás', 'do disco'), q((9, 1)), 'end', PET, 13.4, 900, halo=True); p.chamada(x + 2, 590, ('Cabeça da', 'mandíbula'), q((.4, 1)), 'start', PET, 13.4, 900, halo=True)
        else: p.chamada(x + 2, 322, ('Eminência', 'articular'), q((-14.6, 2.6)), 'start', PET, 13.4, 900, halo=True); p.chamada(x + 326, 366, ('Conduto', 'auditivo'), q((22, 1)), 'end', PET, 13.4, 900, halo=True); p.chamada(x + 2, 576, ('A cabeça', 'desliza para', 'a frente'), q((-14, -9)), 'start', COR, 13.4, 900, halo=True)
    p.texto(0, 632, 'Dois dedos, cerca de 1 cm à frente do trago. Sinta e escute com a boca fechada e com ela aberta.', 13.4, NAN, 700); p.salva()


def f50():
    p = Placa(680, 872, 'fig-13-1')
    for i, (n, t, s, c) in enumerate((('i50a', 'Normal', 'Olhando para a frente', VD_), ('i50b', 'Retração palpebral', 'Sinal de Dalrymple, olhando para a frente', COR), ('i50c', 'Pálpebra que se atrasa (lid lag)', 'Sinal de von Graefe, olhando para baixo', COR))):
        y = 20 + i * 292; cab(p, 0, 680, t, s, c, y, 17); g = p.prancha(n, 0, y + 14, 680, (0, .01, 1, .965)); yf = (.470, .424, .500)[i]
        ls = (('Cobre de 1 a 2 mm', 'da íris'), ('Faixa branca', 'acima da íris'), ('Faixa branca:', 'o olho desceu antes'))[i]; m = g((.5, (.30, .30, .30)[i])); p.linhas(m[0], m[1], ls, 14, c if i else VD_, 900, 'middle', halo=True)
        for u, s_ in ((.232, -1), (.768, 1)): p.traco([(m[0] + s_ * 34, m[1] + 24), g((u - s_ * .012, yf))], c if i else VD_, 1.5); a = g((u - s_ * .012, yf)); p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="2.6" fill="{c if i else VD_}"/>')
    p.salva()


def f51():
    p = Placa(680, 420, 'fig-13-2'); w = 326; g, y = quadro(p, 'i51a', 0, 20, w, 'De frente', ('Branco acima e abaixo da íris:', 'o olhar parece fixo e assustado'), (0, .02, 1, .98), PET, 17, 14); g2, y = quadro(p, 'i51b', 354, 20, w, 'De perfil', ('O olho salta: atrás dele, gordura', 'e músculos inchados ocupam a órbita'), (0, .02, 1, .98), PET, 17, 14); k = pts('i51b'); q = lambda n: g2(k[n])
    p.chamada(356, 60, ('Globo ocular',), q('globo'), 'start', PET, 13.4, 900, halo=True); p.chamada(356, 282, ('Gordura', 'da órbita'), q('gordura'), 'start', PET, 13.4, 900, halo=True); p.chamada(678, 300, ('Nervo óptico',), q('nervo'), 'end', PET, 13.4, 900, halo=True); p.chamada(678, 246, ('Músculo inchado',), q('musculo'), 'end', PET, 13.4, 900, halo=True); p.salva()


def f53():
    p = Placa(680, 356, 'fig-13-4'); w = 326
    for i, (n, t, c, ls) in enumerate((('i53a', 'Vermelho na periferia', PET, ('Perto da íris, a esclera clareia.', 'Só a conjuntiva sofre: conjuntivite')), ('i53b', 'Vermelho em volta da íris', COR, ('Anel arroxeado, pupila menor: ceratite,', 'irite, glaucoma. Especialista hoje')))): quadro(p, n, i * 354, 20, w, t, ls, (0, .02, 1, .98), c, 17, 14)
    p.salva()


def f54():
    p = Placa(680, 676, 'fig-13-5'); g = p.prancha('i54', 50, 0, 580, (0, 0, 1, .985)); k = pts('i54'); h = p.ult[3]; a = g(k['cima']); b = g((-34, -130, 1586))
    p.cheio((a[0] + 62, a[1] - 14), 1, 13, COR); p.cheio((b[0] - 66, b[1] - 14), 2, 13, VERDE)
    p.item(16, h + 36, 1, 'Pálpebras inchadas e vermelhas', ['De um lado só: pense em Chagas aguda'], COR, 15.6, 13.4); p.item(372, h + 36, 2, 'Do outro lado, tudo normal', ['Compare sempre os dois olhos'], VERDE, 15.6, 13.4); p.salva()


def f55():
    p, g = _tres('fig-13-6', (('i55a', 'Puxe os cílios', ('Ele olha para baixo. Puxe', 'para fora e para baixo')), ('i55b', 'Dobre na haste', ('Haste a cerca de 1 cm da', 'borda. Nunca aperte o globo')), ('i55c', 'Olhe por dentro', ('Procure o corpo estranho.', 'Para desfazer, ele olha para cima'))), alt=278, num=True, tl=13)
    a = g[2][0]((.445, .40)); p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="8" fill="none" stroke="{COR}" stroke-width="2"/>'); p.salva()


def f57():
    p, g = _tres('fig-14-2', (('i57a', 'Rinne, no osso', ('O cabo encosta na mastoide', 'por uns dois segundos')), ('i57b', 'Rinne, no ar', ('Pontas à frente do ouvido,', 'sem tocar. Onde soa mais forte?')), ('i57c', 'Weber, na testa', ('Cabo no meio da testa:', 'de que lado soa mais?'))), alt=298, tl=13); p.salva()


def f58():
    p = Placa(680, 470, 'fig-14-3'); w = 326; g, y = quadro(p, 'i58a', 0, 20, w, 'Garganta normal', ('Úvula no centro, os dois lados iguais.', 'O abaixador fica nos dois terços da frente'), (0, 0, 1, 1), VD_, 17, 13.6); L = lambda x, y, ls, q, an: p.chamada(x, y, ls, g(q), an, PET, 13, 900, halo=True)
    L(4, 52, ('Palato mole',), (-6, 15), 'start'); L(322, 52, ('Úvula',), (.6, 3), 'end'); L(2, 300, ('Amígdala',), (-14.8, -1.8), 'start'); L(324, 78, ('Pilar anterior',), (18, 3), 'end'); L(324, 300, ('Pilar posterior',), (11, .5), 'end'); L(2, 333, ('Parede posterior', 'da faringe'), (-4, -5), 'start')
    g, y = quadro(p, 'i58b', 354, 20, w, 'Garganta inflamada', ('Tudo vermelho, amígdalas grandes, com pus.', 'A úvula segue no centro'), (0, 0, 1, 1), COR, 17, 13.6); L(676, 52, ('Amígdala aumentada',), (12, 5), 'end'); L(358, 300, ('Placa de pus',), (-11.5, -4), 'start'); p.salva()


def f59():
    p = Placa(680, 494, 'fig-14-4'); g = p.prancha('i59', 0, 0, 680, (0, .01, 1, .99)); L = lambda x, y, ls, q, an, c=PET: p.chamada(x, y, ls, g(q), an, c, 15, 900, halo=True)
    L(12, 34, ('Terço de trás',), (-33, 6), 'start'); L(12, 424, ('Úlcera na', 'borda lateral'), (-20.6, -6.6), 'start', COR); L(330, 30, ('Dorso da língua',), (14, 11), 'start'); L(330, 440, ('Borda lateral',), (12, -4), 'start'); L(668, 30, ('Gaze na ponta',), (52, 0), 'end')
    p.texto(0, 484, 'Não doer não tranquiliza: úlcera que não cicatriza em 4 a 6 semanas pede biópsia.', 14.4, NAN, 800); p.salva()


def f62():
    p = Placa(680, 440, 'fig-15-2'); g = p.prancha('i62', -40, 0, 470, (0, 0, 1, 1)); k = pts('i62'); a = g(k['istmo']); q = p.lente('i62z', 522, 196, 150, (.52, .47), .62, a, 26); L = lambda x, y, ls, n, an: p.chamada(x, y, ls, q(k[n]), an, PET, 14, 900, halo=True)
    L(676, 30, ('Cartilagem', 'tireóidea'), 'tireoide', 'end'); L(676, 372, ('Istmo',), 'istmo', 'end'); L(388, 30, ('Cartilagem', 'cricoide'), 'cricoide', 'start'); L(400, 372, ('Traqueia',), 'traqueia', 'start'); L(676, 94, ('Lobo',), 'lobo', 'end')
    p.texto(0, 430, 'Pescoço um pouco fletido, para relaxar o músculo da frente. Peça que engula: a glândula sobe sob os dedos.', 13, NAN, 700); p.salva()


def f64():
    p = Placa(680, 604, 'fig-15-4'); w = 300; g, y = quadro(p, 'i64a', 0, 20, w, 'Braços para baixo', ('Rosto de cor normal'), (0, .02, 1, .98), PET, 17, 14) if False else (None, 0); cab(p, 0, 326, 'Braços para baixo', '', PET, 20, 17); cab(p, 354, 326, 'Braços encostados na cabeça', '', COR, 20, 17); g = p.prancha('i64a', 12, 36, w, (0, .03, 1, .985)); h = p.ult[3]; g2 = p.prancha('i64b', 366, 36, w, (0, .03, 1, .985)); k = pts('i64a'); k2 = pts('i64b')
    p.linhas(0, 36 + h + 18, ('Rosto de cor normal.', 'Bócio visível no pescoço'), 14, NAN, 700); p.linhas(354, 36 + h + 18, ('Rosto vermelho e cheio, veias saltadas.', 'Em 1 a 2 minutos, pode ficar azulado'), 14, NAN, 700); p.chamada(4, 250, ('Bócio',), g(k['bocio']), 'start', PET, 15, 900, halo=True); p.chamada(676, 330, ('Veia', 'saltada'), g2(k2['veia']), 'end', PET, 15, 900, halo=True); p.salva()


def f65(): p = Placa(680, 680, 'abertura-04'); p.imagem(PL + 'i65.png', 0, 0, 680); p.salva()


def _trac(p, q, cor=COR, esp=2.6, d='9 6'): p.livre('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in q) + f'" fill="none" stroke="{CREME}" stroke-width="{esp + 2.4}" stroke-opacity=".8" stroke-linecap="round"/><polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in q) + f'" fill="none" stroke="{cor}" stroke-width="{esp}" stroke-dasharray="{d}" stroke-linecap="round"/>')


def f66():
    p = Placa(680, 516, 'fig-16-1'); g = p.prancha('i66', 0, 0, 680, (0, .01, 1, .99)); k = pts('i66'); q = lambda n: g(k[n]); _trac(p, [q(n) for n in ('clav', 'l1', 'l2', 'l3', 'l4')])
    cartao(p, 662, 150, ('Linha', 'hemiclavicular', 'esquerda'), q('l2'), 'end', COR, 15); cartao(p, 20, 150, ('Esterno',), q('esterno'), 'start', PET, 15); cartao(p, 20, 262, ('Ápice do coração,', 'no 5º espaço', 'intercostal'), q('apice'), 'start', PET, 15); cartao(p, 662, 470, ('Uma ou duas polpas', 'digitais é o normal'), None, 'end', NAN, 14.6); p.salva()


def f68():
    p = Placa(680, 516, 'fig-16-3'); g = p.prancha('i68', 0, 0, 680, (0, .01, 1, .99)); k = pts('i68'); q = lambda n: g(k[n])
    cartao(p, 20, 420, ('Ventrículo direito,', 'logo atrás do esterno'), q('vd'), 'start', AZUL, 15); cartao(p, 662, 150, ('Borda da mão na beira', 'esquerda do esterno'), q('borda'), 'end', PET, 15); cartao(p, 20, 150, ('Esterno',), q('esterno'), 'start', PET, 15)
    cartao(p, 662, 470, ('A cada sístole,', 'a mão sobe inteira'), None, 'end', NAN, 14.6); p.salva()


def f70():
    p, g = _tres('fig-17-2', (('i70a', 'Deitado', ('Diafragma em todos os focos,', 'depois a campânula na ponta')), ('i70b', 'De lado, à esquerda', ('Campânula leve na ponta:', 'B3, B4 e estenose mitral')), ('i70c', 'Sentado, à frente', ('Ele solta todo o ar: as lesões', 'aórticas aparecem melhor'))), alt=294, tl=13); p.salva()


def f74():
    p, g = _tres('fig-18-2', (('s74a', 'Estenose aórtica', ('Sobe para o pescoço,', 'pelas carótidas')), ('s74b', 'Insuficiência aórtica', ('Desce pela beira esquerda', 'do esterno, até a ponta')), ('s74c', 'Insuficiência mitral', ('Da ponta vai para a axila', 'e para o dorso'))), alt=346, corte=(0, .03, 1, .97), tam=15.2, tl=13.4); p.salva()


def f75():
    p, g = _tres('fig-18-3', (('i75a', 'Agachar', ('Por 30 segundos: volta', 'mais sangue ao coração')), ('i75b', 'Levantar depressa', ('O sopro aumenta na', 'cardiomiopatia hipertrófica')), ('i75c', 'Apertar as mãos', ('Por um minuto: aumenta', 'na insuficiência mitral'))), alt=420, corte=(.07, .02, 1, .985), tl=13); p.salva()


def f77():
    p = Placa(680, 512, 'fig-19-2'); g = p.prancha('s77', 0, 0, 680, (0, 0, 1, .985)); k = pts('s77'); q = lambda n: g(k[n])
    a = q('topo'); p.linhas(8, 34, ('Topo da coluna: sobe mais', 'de 4 cm e fica no alto'), 15, COR, 900, halo=True); p.traco([(204, 34), (244, 34), (244, a[1] - 8), a[:2]], COR, 1.3); p.livre(f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="2.6" fill="{COR}"/>'); p.chamada(236, 100, ('Veia jugular', 'interna direita'), q('jug'), 'start', PET, 14, 900, halo=True) if False else None; p.chamada(8, 420, ('Átrio direito',), q('atrio'), 'start', PET, 14.4, 900, halo=True); p.chamada(8, 380, ('Veia jugular', 'interna direita'), q('jug'), 'start', PET, 14.4, 900, halo=True); p.chamada(8, 444, ('Veia cava inferior',), q('cava'), 'start', PET, 14.4, 900, halo=True)
    p.chamada(300, 470, ('Palma firme no abdome,', 'por 10 segundos'), q('mao'), 'start', PET, 14.4, 900, halo=True); p.salva()


def f78():
    p = Placa(680, 680, 'fig-19-3'); g = p.prancha('i78', 0, 0, 680, (0, 0, 1, 1)); k = pts('i78'); q = lambda n: g(k[n]); L = lambda x, y, ls, n, an, c=PET: p.chamada(x, y, ls, q(n), an, c, 15, 900, halo=True)
    L(10, 60, ('Veia jugular', 'externa'), 'jext', 'start'); L(10, 210, ('Veia jugular', 'interna'), 'jugi', 'start', AZUL); L(668, 60, ('Artéria carótida',), 'car', 'end', COR); L(668, 130, ('Esterno-', 'cleidomastóideo'), 'ecm', 'end'); L(10, 330, ('Clavícula',), 'clav', 'start'); L(10, 520, ('Átrio direito',), 'atrio', 'start', AZUL)
    t, a = q('topo'), q('angulo'); x = 470; _trac(p, [t, (x + 8, t[1])], COR, 2.2, '5 5'); _trac(p, [a, (x + 8, a[1])], COR, 2.2, '5 5'); p.seta([(x, a[1]), (x, t[1] + 2)], COR, 3.4); p.linhas(x + 14, (t[1] + a[1]) / 2 - 22, ('Altura do topo', 'da coluna'), 15, COR, 900, halo=True); p.linhas(x + 14, (t[1] + a[1]) / 2 + 16, ('Normal: 1 ou 2 cm.', 'Acima de 3 cm: elevada'), 14, NAN, 800, halo=True); p.texto(x + 14, a[1] + 5, 'Ângulo esternal', 15, PET, 900, halo=True); p.salva()


def f47(): p = Placa(680, 680, 'abertura-03'); p.imagem(PL + 'i47.png', 0, 0, 680); p.salva()


def f79():
    p = Placa(680, 520, 'fig-19-4'); w = 326
    for i, (n, z, t, c, ls) in enumerate((('i79a', 'i79az', 'Aperte contra a tíbia', PET, ('Polpa do polegar firme, sobre o osso',)), ('i79b', 'i79bz', 'Solte e olhe', COR, ('Fica um buraco: o cacifo (sinal de Godet)',)))):
        x = i * 354; cab(p, x, w, t, '', c, 20, 17); g = p.prancha(n, x - 28, 38, 316, (0, .01, 1, .985)); a = g(pts(n)['alvo']); p.lente(z, x + 240, 210, 86, (.5, .5), .86, a, 14); p.linhas(x, 486, ls, 14, NAN, 700)
    p.texto(0, 511, 'Gradue de + a ++++. Diga também se é mole ou duro e se volta rápido.', 14, NAN, 700); p.salva()


if __name__ == '__main__': [globals()['f' + a]() for a in sys.argv[1:]]
