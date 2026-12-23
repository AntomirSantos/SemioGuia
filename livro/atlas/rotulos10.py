"""Rótulos do lote C das 214 imagens (80 a 113): aparelho respiratório e abdome."""
from rotulos9 import *
from rotulos9 import _tres, _trac, _redonda
G_ = lambda *a: tuple(float(x) for x in a)


def f80(): p = Placa(680, 680, 'abertura-05'); p.imagem(PL + 'i80.png', 0, 0, 680); p.salva()


def secao(p, cx, cy, tipo, w=62., osso=True):
    """tórax cortado de través, com a frente em cima"""
    import numpy as np
    t = np.linspace(0, 2 * np.pi, 181); a = w / 2; b = a * {'normal': .72, 'tonel': .97, 'escavado': .70, 'quilha': .74, 'cifo': .78}[tipo]; x, y = a * np.cos(t), -b * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .92; f = np.exp(-(x / (a * .30)) ** 2); up = y < 0
    if tipo == 'escavado': y = y + up * f * b * .72
    if tipo == 'quilha': y = y - up * np.maximum(0, 1 - np.abs(x) / (a * .62)) * b * .52; x = x * (1 - .06 * up)
    if tipo == 'cifo': y = y + (~up) * np.exp(-((x - a * .42) / (a * .42)) ** 2) * b * .46 - up * np.exp(-((x + a * .4) / (a * .5)) ** 2) * b * .10
    if tipo != 'quilha': y = y + (~up) * np.exp(-(x / (a * .14)) ** 2) * -b * .10
    d = 'M' + ' L'.join(f'{cx + u:.1f},{cy + v:.1f}' for u, v in zip(x, y)) + ' Z'; p.livre(f'<path d="{d}" fill="#F8DCCB" stroke="{NAN}" stroke-width="1.5" stroke-linejoin="round"/>')
    fr = float(y[np.argmin(np.abs(t - np.pi / 2))]); tr = float(y[np.argmin(np.abs(t - 1.5 * np.pi))]); vx = a * .10 if tipo == 'cifo' else 0
    if osso: p.livre(f'<rect x="{cx - w * .07:.1f}" y="{cy + fr + 2.6:.1f}" width="{w * .14:.1f}" height="{w * .055:.1f}" rx="1.4" fill="#F1E2BF" stroke="{NAN}" stroke-width=".9"/><ellipse cx="{cx + vx:.1f}" cy="{cy + tr - w * .115:.1f}" rx="{w * .085:.1f}" ry="{w * .07:.1f}" fill="#F1E2BF" stroke="{NAN}" stroke-width=".9"/>')
    return a, b


def f82():
    p = Placa(680, 762, 'fig-20-2'); w = 212; it = (('normal', 'Normal', '', ('Mais largo', 'que fundo'), VD_), ('tonel', 'Em tonel', '', ('Quase tão fundo', 'quanto largo'), COR), ('escavado', 'Escavado', 'Infundibuliforme', ('Esterno afundado', 'na parte de baixo'), COR), ('quilha', 'Em quilha', 'Cariniforme', ('Esterno para', 'a frente'), COR), ('cifo', 'Cifoescoliótico', 'De costas', ('Coluna curva para', 'trás e para o lado'), COR))
    for i, (n, t, s, ls, c) in enumerate(it):
        x = (i % 3) * 234; y0 = 20 + (i // 3) * 376; cab(p, x, w, t, s, c, y0, 16); p.prancha('i82-' + n, x, y0 + 14, w, (0, .02, 1, .985)); y = y0 + 14 + p.ult[3]; p.linhas(x, y + 24, ls, 13.8, NAN, 700); secao(p, x + w - 36, y + 34, n)
    x, y0 = 468, 396; cab(p, x, w, 'Índice torácico', '', PET, y0, 16); cx, cy = x + 106, y0 + 118; a, b = secao(p, cx, cy, 'normal', 150.)
    p.seta([(cx + a - 6, cy + 4), (cx - a + 6, cy + 4)], COR, 2.4); p.seta([(cx - a + 6, cy + 4), (cx + a - 6, cy + 4)], COR, 2.4); p.seta([(cx + 26, cy + b - 6), (cx + 26, cy - b + 6)], AZUL, 2.4); p.seta([(cx + 26, cy - b + 6), (cx + 26, cy + b - 6)], AZUL, 2.4)
    p.texto(cx, cy - b - 10, 'Frente', 12.6, CINZA, 700, 'middle'); p.texto(cx - 28, cy - 7, 'Largura', 13, COR, 900, 'middle'); p.texto(cx + 40, cy + b + 17, 'Profundidade', 13, AZUL, 900, 'middle')
    p.linhas(x, y0 + 214, ('Profundidade dividida', 'pela largura'), 14, NAN, 700); p.linhas(x, y0 + 258, ('No adulto: 0,70 a 0,75', 'Limite: perto de 0,9'), 14, NAN, 900); p.salva()


def f83():
    p = Placa(680, 520, 'fig-20-3'); g = p.prancha('i83', -34, 0, 420, (.06, 0, .94, 1)); k = pts('i83'); z = pts('i83z'); a = g(k['alvo']); q = p.lente('i83z', 520, 196, 156, (.5, .43), .80, a, 44)
    L = lambda x, y, ls, n, an, c=PET: p.chamada(x, y, ls, q(z[n]), an, c, 14, 900, halo=True)
    L(676, 22, ('Fossa', 'supraclavicular'), 'supra', 'end', COR); L(364, 22, ('Fúrcula', 'esternal'), 'fur', 'start', COR); i_ = z['inter']; z['inter'] = (i_[0] - 62, i_[1] - 62, i_[2] + 34); L(676, 378, ('Espaço', 'intercostal'), 'inter', 'end', COR)
    p.linhas(364, 420, ('Tiragem: a pele afunda', 'a cada inspiração'), 15.4, COR, 900); p.linhas(364, 464, ('Onde afunda é onde o ar não chega.', 'Braços apoiados e músculos', 'do pescoço saltados somam esforço'), 13.8, NAN, 700); p.salva()


def f85():
    p = Placa(680, 440, 'fig-20-5'); w = 326
    for i, (n, t, s, c, ls, nx) in enumerate((('i85a', 'Normal', 'Inspiração', VD_, ('A cúpula desce e o rebordo costal abre:', 'os polegares se afastam'), 40), ('i85b', 'Sinal de Hoover', 'Inspiração', COR, ('O ar preso achata a cúpula e ela puxa', 'as costelas para dentro'), 11.5))):
        x = i * 354; g, y = quadro(p, n, x, 20, w, t, ls, (0, .01, 1, .985), c, 17, 13.8, s)
        for s_ in (-1, 1): a = g((s_ * nx, -130, 1156)); b = (a[0] + (0 if i else 0), a[1] - 8); L_ = 46; q = [(b[0] + s_ * 4, b[1] - 24), (b[0] + s_ * (4 + L_), b[1] - 24)]; q = q if i == 0 else [(b[0] + s_ * 56, b[1] - 30), (b[0] + s_ * 10, b[1] - 30)]; p.seta(q, CREME, 7.4); p.seta(q, c, 4.4)
        a = g((-66, -60, 1206) if i == 0 else (-40, -60, 1150)); cartao(p, x + 8, 62, ('Diafragma em cúpula',) if i == 0 else ('Diafragma achatado',), a, 'start', c, 13.4)
    p.salva()


def f86():
    p = Placa(680, 588, 'fig-20-6')
    for i, (n, t, s, c, ls) in enumerate((('i86a', 'Normal', 'Tórax e abdome sobem juntos', VD_, ''), ('i86b', 'Movimento abdominal paradoxal', 'O tórax sobe e o abdome afunda', COR, ''))):
        y0 = 20 + i * 280; cab(p, 0, 680, t, s, c, y0, 17); y1 = y0 + 18; cy = (0., .05, 1., .97); g = p.imagem(PL + n + '.png', 0, y1 + 14, 680, cy); L = [g(tuple(q)) for q in json.load(open(PL + n + '-linha.json')) if q]
        _trac(p, L, NAN, 1.7, '7 5'); m = lambda x: min(L, key=lambda q: abs(q[0] - x)); u, v = m(306), m(432)
        for q, d in ((u, -1), (v, -1 if i == 0 else 1)): a = [(q[0], q[1] - 6), (q[0], q[1] - 38)] if d < 0 else [(q[0], q[1] - 14), (q[0], q[1] + 30)]; k = VD_ if d < 0 else COR; p.seta(a, CREME, 7.6); p.seta(a, k, 4.6)
    p.texto(0, 578, 'Linha tracejada: o contorno antes da inspiração. Os dois lados do diafragma estão fracos.', 13.6, NAN, 700); p.salva()


def f87():
    p = Placa(680, 454, 'fig-21-1'); w = 326
    for i, (n, t, c, ls, nx) in enumerate((('i87a', 'Ar solto', PET, ('Polegares juntos, na altura da 9ª', 'ou 10ª vértebra torácica'), 9), ('i87b', 'Inspiração profunda', VD_, ('Os dois se afastam por igual.', 'Se um anda menos, aquele lado está doente'), 36))):
        x = i * 354; g, y = quadro(p, n, x, 20, w, t, ls, (0, .01, 1, .985), c, 17, 13.8); a = g((0, 90, 1182)); _trac(p, [(a[0], a[1] - 132), (a[0], a[1] + 70)], PET, 1.6, '6 5')
        if i == 0: cartao(p, x + 8, 62, ('10ª vértebra torácica (T10)',), a, 'start', PET, 13.4)
        else:
            for s_ in (-1, 1): b = g((-s_ * nx, 100, 1190)); q = [(a[0] + s_ * 6, b[1] - 26), (a[0] + s_ * 62, b[1] - 26)]; p.seta(q, CREME, 7.4); p.seta(q, VD_, 4.4)
    p.salva()


def f88():
    import numpy as np
    p = Placa(680, 590, 'fig-21-2'); g = p.prancha('i88', 0, 0, 680, (0, 0, 1, .99)); k = pts('i88'); la, ca, br, pa = (g(k[n]) for n in ('laringe', 'carina', 'bron', 'palma')); q = [la, ((la[0] + ca[0]) / 2 - 2, (la[1] + ca[1]) / 2), ca, br, (pa[0], pa[1] - 24)]
    p.livre('<path d="M' + ' '.join(f'{"C" if i == 1 else "" if i else ""}{a:.1f},{b:.1f}' for i, (a, b) in enumerate(q)) + f'" fill="none" stroke="{COR}" stroke-width="0"/>')
    for j in range(3):          # ondas chegando à palma e saindo da laringe
        r = 26 + 13 * j; p.livre(f'<path d="M{pa[0] - r * .82:.1f},{pa[1] - r * .10:.1f} A{r},{r} 0 0 1 {pa[0] + r * .82:.1f},{pa[1] - r * .10:.1f}" fill="none" stroke="{CREME}" stroke-width="5.4" stroke-linecap="round" stroke-opacity=".8"/><path d="M{pa[0] - r * .82:.1f},{pa[1] - r * .10:.1f} A{r},{r} 0 0 1 {pa[0] + r * .82:.1f},{pa[1] - r * .10:.1f}" fill="none" stroke="{COR}" stroke-width="2.6" stroke-linecap="round"/>')
    bo = g(k['boca']); p.livre(f'<path d="M{bo[0] + 74:.1f},{bo[1] - 34:.1f} h118 a14,14 0 0 1 14,14 v26 a14,14 0 0 1 -14,14 h-118 a14,14 0 0 1 -14,-14 v-4 l-26,4 l26,-18 v-8 a14,14 0 0 1 14,-14 z" fill="#FFFFFF" stroke="{PET}" stroke-width="1.8" stroke-linejoin="round"/>'); p.texto(bo[0] + 133, bo[1] + 1, 'Trinta e três', 16.4, PET, 900, 'middle')
    L = lambda x, y, ls, a, an, c=PET: cartao(p, x, y, ls, a, an, c, 15)
    L(172, 230, ('Laringe',), la, 'end'); L(172, 300, ('Traqueia',), ((la[0] + ca[0]) / 2, (la[1] + ca[1]) / 2), 'end'); L(560, 330, ('Brônquios',), g((-88, 8, 1300)), 'start'); L(560, 430, ('Pulmão',), g((-118, 0, 1240)), 'start'); L(150, 404, ('Palma aberta', 'na pele'), (pa[0] - 14, pa[1] + 12), 'end', COR); p.salva()


def f89():
    p = Placa(680, 860, 'fig-21-3'); w = 300
    for i, (n, t, c, ls, l_) in enumerate((('normal', 'Normal', VD_, ('O pulmão encosta na parede:', 'a voz chega à mão'), ((('Pleura',), (-23.6, 96), (24, 14)), (('Brônquio',), (30, 82), (0, 0)), (('Diafragma',), (24, 45), (0, 0)))), ('consol', 'Consolidação', COR, ('Pulmão cheio, brônquio aberto:', 'o frêmito fica mais forte'), ((('Pulmão denso',), (6, 62), (0, 0)), (('Brônquio aberto',), (26, 76), (0, 0)))), ('derrame', 'Derrame pleural', AZUL, ('O líquido afasta o pulmão da parede:', 'o frêmito some ou enfraquece'), ((('Líquido',), (0, 58), (0, 0)), (('Pulmão para cima',), (20, 120), (0, 0)))), ('pneumo', 'Pneumotórax', AZUL, ('O ar afasta o pulmão da parede:', 'o frêmito some ou enfraquece'), ((('Ar',), (2, 110), (0, 0)), (('Pulmão murcho',), (48, 100), (0, 0)))))):
        x = (i % 2) * 367; y0 = 20 + (i // 2) * 430; cab(p, x, w + 13, t, '', c, y0, 17); g = p.prancha('i89-' + n, x, y0 + 14, w + 13, (0, 0, 1, 1)); h = p.ult[3]; p.linhas(x, y0 + 14 + h + 20, ls, 14, NAN, 700)
        for ls_, q, d in l_: pass
        A = lambda dx, dy, t_, q, an='start', k=PET: cartao(p, x + dx, y0 + 14 + dy, (t_,), g(q), an, k, 13.4)
        if n == 'normal': A(6, 24, 'Costela', (-20.5, 131)); A(306, 214, 'Pulmão', (52, 96), 'end'); A(306, 246, 'Brônquio', (36, 88), 'end'); A(306, 296, 'Diafragma', (52, 44), 'end'); A(306, 168, 'Pleura', (69, 128), 'end')
        if n == 'consol': A(306, 214, 'Brônquio aberto', (33, 85), 'end', c); A(306, 252, 'Pulmão denso', (56, 62), 'end', c)
        if n == 'derrame': A(306, 252, 'Líquido', (50, 66), 'end', c); A(306, 168, 'Pulmão empurrado', (56, 130), 'end')
        if n == 'pneumo': A(6, 24, 'Ar entre a parede e o pulmão', (14, 160), 'start', c); A(306, 252, 'Pulmão murcho', (52, 90), 'end')
    p.salva()


def f92():
    p = Placa(680, 640, 'fig-23-1'); g = p.prancha('i92', 20, 0, 640, (0, .02, 1, .985)); k = pts('i92'); L = lambda x, y, ls, a, an, c=PET: cartao(p, x, y, ls, a, an, c, 15); m = lambda q: (-q[0], q[1], q[2])
    L(12, 236, ('Ponta da', 'escápula'), g(k['ponta']), 'start'); L(668, 236, ('Escápula',), g((-100, 70, 1300)), 'end'); L(668, 420, ('Base do pulmão',), g((-84, 90, 1204)), 'end', COR); L(668, 480, ('10ª vértebra', 'torácica (T10)'), g((0, 90, 1182)), 'end')
    p.texto(0, 632, 'A ponta da escápula é o começo das bases, e não o fim: desça bem abaixo dela.', 14.4, NAN, 800); p.salva()


def f93():
    p = Placa(680, 852, 'fig-23-2'); w = 313
    for i, (n, t, s, c, ls) in enumerate((('fino', 'Estertores finos', 'Crepitantes', PET, ('Vias pequenas coladas se abrem:', 'estalos no fim da inspiração')), ('grosso', 'Estertores grossos', 'Bolhosos', PET, ('O ar borbulha na secreção espessa.', 'A tosse a tira do lugar')), ('sibilo', 'Sibilos', '', COR, ('Espasmo, inchaço ou catarro: o ar', 'canta ao passar pela fresta')), ('atrito', 'Atrito pleural', '', COR, ('As duas folhas inflamadas raspam,', 'como couro novo')))):
        x = (i % 2) * 367; y0 = 20 + (i // 2) * 426; cab(p, x, w, t, s, c, y0, 17); g = p.prancha('i93-' + n, x, y0 + 14, w, (0, 0, 1, 1)); h = p.ult[3]; p.linhas(x, y0 + 14 + h + 18, ls, 14, NAN, 700); A = lambda dx, dy, ls_, q, an='start', k=PET: cartao(p, x + dx, y0 + 14 + dy, ls_, g(q), an, k, 13.4)
        if n == 'fino': A(8, 296, ('Alvéolo colado',), (-12, -33), 'start', COR); A(306, 24, ('Alvéolo aberto',), (28, 27), 'end'); A(306, 296, ('Líquido',), (14, -39), 'end')
        if n == 'grosso': A(8, 24, ('Brônquio',), (-28, 19)); A(306, 296, ('Secreção com bolhas',), (18, -14), 'end', COR)
        if n == 'sibilo': A(8, 24, ('Músculo contraído',), (-19, 19), 'start', COR); A(306, 296, ('Parede inchada',), (12, -13), 'end', COR); A(8, 296, ('Luz estreita',), (-3, -2), 'start', COR)
        if n == 'atrito': A(306, 24, ('Costela',), (27, 24), 'end'); A(8, 200, ('Pulmão',), (-24, -18)) if False else None; A(8, 120, ('Pleura parietal',), (-30, 3.4), 'start', COR); A(306, 238, ('Pleura visceral',), (20, -3.8), 'end', COR); A(8, 296, ('Pulmão',), (-18, -26))
    p.salva()


def f84():
    p = Placa(680, 690, 'fig-20-4'); w = 313; A = lambda x, y, ls, a, an='start', c=PET: cartao(p, x, y, ls, a, an, c, 13.4)
    for i, (n, t, s, c, ls) in enumerate((('perfil-normal', 'Dedo normal', 'De perfil', VD_, ('Há um degrau entre a pele', 'e a raiz da unha')), ('perfil-vidro', 'Baqueteamento digital', 'De perfil', COR, ('Ponta larga e redonda, unha curva:', 'o degrau sumiu')), ('janela-normal', 'Janela presente', '', VD_, ('Dorso com dorso, unha com unha:', 'sobra um losango de luz')), ('janela-vidro', 'Janela ausente', 'Sinal de Schamroth', COR, ('As unhas se tocam por inteiro:', 'peça radiografia de tórax')))):
        x = (i % 2) * 367; y0 = 20 if i < 2 else 304; cab(p, x, w, t, s, c, y0, 17); g = p.prancha('i84-' + n, x, y0 + 14, w, (0, .06, 1, 1) if i < 2 else (0, 0, 1, 1)); h = p.ult[3]; p.linhas(x, y0 + 14 + h + 20, ls, 14, NAN, 700)
        if i == 0: A(x + 8, y0 + 40, ('Degrau na raiz',), g((.2, 6.)), 'start', c)
        if i == 1: A(x + 8, y0 + 40, ('Sem degrau',), g((.2, 11.6)), 'start', c)
        if i == 2: a = g((0, .3)); p.livre(f'<ellipse cx="{a[0]:.1f}" cy="{a[1]:.1f}" rx="21" ry="42" fill="none" stroke="{c}" stroke-width="2.4"/>'); A(x + 305, y0 + 300, ('Janela em losango',), (a[0] + 14, a[1] + 32), 'end', c)
        if i == 3: a = g((0, .3)); A(x + 305, y0 + 300, ('Sem janela',), a, 'end', c)
    p.salva()


def f94():
    p = Placa(680, 420, 'fig-23-3')
    for i, (q, t, s, c, z, al, ls, lr) in enumerate((('a', 'Estridor', 'Na inspiração', COR, 'i94-estridor', 'laringe', ('Um aperto só, no alto: laringe', 'ou traqueia. Soa mais no pescoço'), 'Laringe estreita'), ('b', 'Sibilos', 'Na expiração', PET, 'i93-sibilo', 'fino', ('Muitos brônquios estreitos.', 'Soa mais sobre o tórax'), 'Brônquio estreito'))):
        x = i * 354; w = 326; cab(p, x, w, t, s, c, 20, 17); g = p.prancha('i94' + q, x - 26, 34, 306, (.02, 0, .95, 1)); k = pts('i94' + q); h = p.ult[3]; a = g(k[al]); p.lente(z, x + 252, 110, 72, (.5, .5), .94, a, 15, cor=c); cartao(p, x + 252, 204, (lr,), None, 'middle', c, 13.4); p.linhas(x, 34 + h + 20, ls, 14, NAN, 700)
    p.salva()


def f95(): p = Placa(680, 680, 'abertura-06'); p.imagem(PL + 'i95.png', 0, 0, 680); p.salva()


def f97():
    p = Placa(680, 520, 'fig-24-2'); e = .312; y = 0
    for n, t, c0, c1, ls in (('a', 'Plano', .24, .80, 'Simétrico, levemente abaulado: normal'), ('b', 'Globoso', .03, .80, 'Cresceu todo, para a frente'), ('c', 'Escavado', .32, .80, 'Afundado: emagrecimento acentuado')):
        cab(p, 0, 312, t, 'Deitado, de lado', PET, y + 18, 15.6); p.prancha('i97' + n, 0, y + 30, 312, (0, c0, 1, c1)); h = p.ult[3]; p.texto(0, y + 30 + h + 17, ls, 13.4, NAN, 700); y += 30 + h + 30
    for n, t, s_, x, w, ls in (('d', 'De batráquio', 'De cima', 338, 181, ('Escorre para os', 'flancos e achata', 'no meio: ascite')), ('e', 'Em avental', 'Em pé', 532, 148, ('A dobra pende', 'sobre as coxas:', 'obesidade grave'))):
        cab(p, x, w, t, s_, PET, 18, 15.6); p.prancha('i97' + n, x, 34, w, (0, .02, 1, .98) if n == 'd' else (.02, .02, .97, .98)); p.linhas(x, 34 + p.ult[3] + 22, ls, 13.4, NAN, 700)
    p.salva()


def f98():
    p = Placa(680, 452, 'fig-24-3'); w = 326
    for i, (n, t, s_, ls) in enumerate((('i98a', 'Sinal de Cullen', 'De frente', ('Mancha roxa em volta do umbigo',)), ('i98b', 'Sinal de Grey-Turner', 'De lado', ('Mancha roxa no flanco,', 'entre as costelas e a bacia')))): quadro(p, n, i * 354, 20, w, t, ls, (0, .02, 1, .98), COR, 17, 14, s_)
    p.linhas(0, 416 + 14, ('O sangue de dentro do abdome', 'escorreu até a pele'), 0.1, CREME, 600) if False else None; p.salva()


def f99():
    p, g = _tres('fig-24-4', (('i99a', 'Tipo porta', ('Raios que saem do umbigo:', 'cabeça de medusa')), ('i99b', 'Tipo cava inferior', ('Parte de baixo do abdome', 'e flancos')), ('i99c', 'Tipo cava superior', ('Alto do tórax e braços,', 'com o pescoço inchado'))), alt=392, tam=15.4)
    for (k, x, y), (a, b, t) in zip(g, (((0, -140, 1130), (0, -140, 1222), 'O fluxo sobe'), ((0, -140, 1060), (0, -140, 1190), 'O fluxo sobe'), ((0, -140, 1204), (0, -140, 1090), 'O fluxo desce'))):
        q = [k(a), k(b)]; q = [(v[0] + (0 if t != 'O fluxo sobe' or x else 58), v[1]) for v in q] if False else q; p.seta(q, CREME, 9.4); p.seta(q, COR, 5.6); m = max(q[0][1], q[1][1]); cartao(p, q[0][0], m + 24 if x else 62, (t,), None, 'middle', COR, 13.2)
    p.salva()


def f101():
    p = Placa(680, 520, 'fig-25-2'); w = 326
    for i, (q, im, t, ls) in enumerate((('a', 'i101-costas', 'De costas', ('Flancos com macicez,', 'centro com timpanismo')), ('b', 'i101-lado', 'De lado', ('O flanco de cima vira timpânico,', 'e o de baixo continua maciço')))):
        x = i * 354; cab(p, x, w, t, 'Corte visto dos pés', PET, 20, 17); g = p.prancha('i101p' + q, x, 34, w, (0, .05, 1, 1)); h = p.ult[3]; k = pts('i101p' + q); a, b = g(k['cima']), g(k['baixo']); _trac(p, [(a[0], a[1]), (a[0], b[1])], COR, 2.4)
        W_ = 300 if i == 0 else 268; x1 = x + (w - W_) / 2; y1 = 34 + h + 10; H_ = W_ * (640 / 760 if i == 0 else 1); c = (0, .08, 1, .92) if i == 0 else (.06, .06, .94, .94); f = p.prancha(im, x1, y1 + (24 if i == 0 else 0), W_, c)
        q1, q2, lv = ((0, 80), (-118, -14), 22) if i == 0 else ((-30, 74), (-20, -80), 2); A = f(q1); B = f(q2); cartao(p, A[0], A[1] + 5, ('Timpanismo',), None, 'middle', VD_, 13.4); cartao(p, B[0], B[1] + 5, ('Macicez',), None, 'middle', COR, 13.4)
        cartao(p, f((118, -14))[0], B[1] + 5, ('Macicez',), None, 'middle', COR, 13.4) if i == 0 else None; p.linhas(x, 480, ls, 14, NAN, 700)
    p.salva()


def f102():
    p = Placa(680, 540, 'fig-25-3'); g = p.prancha('i102', 0, 0, 680, (0, .01, 1, .99)); k = pts('i102'); d, e, m = (g(k[n]) for n in ('dir', 'esq', 'meio')); import numpy as np
    for j, f in enumerate((.10, .22, .34)): x = d[0] + (e[0] - d[0]) * f; r = 26 + 9 * j; p.livre(f'<path d="M{x:.1f},{d[1] - r:.1f} Q{x + 13:.1f},{d[1]:.1f} {x:.1f},{d[1] + r:.1f}" fill="none" stroke="{CREME}" stroke-width="6" stroke-linecap="round" stroke-opacity=".85"/><path d="M{x:.1f},{d[1] - r:.1f} Q{x + 13:.1f},{d[1]:.1f} {x:.1f},{d[1] + r:.1f}" fill="none" stroke="{AZUL}" stroke-width="3.2" stroke-linecap="round"/>')
    cartao(p, 14, 462, ('Peteleco no', 'flanco direito'), (d[0] - 16, d[1] + 12), 'start', COR, 14.6); cartao(p, 666, 462, ('Mão aberta', 'sente a onda', 'no outro flanco'), (e[0] + 34, e[1] + 24), 'end', AZUL, 14.6); cartao(p, 440, 500, ('Auxiliar: borda da mão', 'na linha do meio'), (m[0] + 12, m[1] + 30), 'middle', PET, 14.6); p.salva()


def f103():
    p = Placa(680, 420, 'fig-25-4'); w = 326
    for i, (q, t, s_, c, ls) in enumerate((('a', 'Traube livre', 'Som timpânico', VD_, ('A bolha de ar do estômago', 'soa como tambor')), ('b', 'Traube ocupado', 'Som maciço', COR, ('O baço cresceu para a frente', 'e cobriu a bolha')))):
        x = i * 354; g, y = quadro(p, 'i103' + q, x, 20, w, t, ls, (.02, .01, .98, .985), c, 17, 14, s_); k = pts('i103' + q); a = g(k['bolha']); p.livre(f'<ellipse cx="{a[0] + 3:.1f}" cy="{a[1] + 5:.1f}" rx="37" ry="33" fill="none" stroke="{c}" stroke-width="2.6" stroke-dasharray="7 5"/>'); L = lambda X, Y, ls_, A, an='start', c_=PET: cartao(p, x + X, Y, ls_, A, an, c_, 13)
        L(10, 66, ('Espaço de Traube',), (a[0] - 26, a[1] - 20), 'start', c); L(316, 300, ('Baço',) if i == 0 else ('Baço', 'aumentado'), g(k['baco']), 'end', c); L(10, 300, ('Estômago',), g(k['est']), 'start')
    p.salva()


def f105():
    p = Placa(680, 372, 'fig-26-2'); cab(p, 0, 356, 'A posição de Schuster', '', PET, 20, 17); g = p.prancha('i105', 0, 40, 356, (.02, .10, .99, .94)); h = p.ult[3]; k = pts('i105'); N = [(k['braco'], 'Braço esquerdo sobre a cabeça'), (k['coxa'], 'Coxa esquerda dobrada a 90°'), (k['pebx'], 'Perna direita esticada')]
    for i, (a, t) in enumerate(N): a = g(a); p.cheio(a, str(i + 1), 10.5, COR); y = 40 + h + 30 + i * 27; p.cheio((11, y - 5), str(i + 1), 10.5, COR); p.texto(30, y, t, 14.6, NAN, 700)
    cab(p, 380, 300, 'As mãos', '', PET, 20, 17); g = p.prancha('i105z', 380, 34, 300, (0, .01, 1, .985)); h = p.ult[3]; k = pts('i105z'); cartao(p, 384, 34 + h + 26, ('Empurra as', 'costelas para baixo'), g(k['mao']), 'start', PET, 13); cartao(p, 676, 34 + h + 26, ('Palpa sob', 'o rebordo'), g(k['ponta']), 'end', PET, 13); cartao(p, 660, 62, ('Baço aumentado',), g(k['baco']), 'end', COR, 13.4); p.salva()


def f106():
    p = Placa(680, 508, 'fig-26-3'); g = p.prancha('i106', 0, 0, 680, (0, 0, 1, 1)); k = pts('i106'); a, b = g(k['ma']), g(k['mb']); L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 15)
    L(12, 470, ('Dedos em gancho', 'sob o rebordo costal'), (b[0] + 4, b[1] + 8), 'start', COR); L(668, 470, ('Fígado desce na', 'inspiração e toca os dedos'), g((30, -60, 1150)) if False else (a[0] + 46, a[1] - 60), 'end'); L(12, 26, ('Examinador ao lado', 'do ombro direito,', 'voltado para os pés'), None); p.salva()


def f107():
    import json; p = Placa(680, 420, 'fig-26-4'); w = 326
    for i, (q, t, c, ls) in enumerate((('aneu', 'Pulsação expansiva', COR, ('Aneurisma: a cada batida,', 'as mãos se afastam')), ('massa', 'Pulsação transmitida', PET, ('Massa na frente da aorta:', 'as mãos só sobem')))):
        x = i * 354; g, y = quadro(p, 'i107-' + q, x, 20, w, t, ls, (0, .01, 1, .90), c, 17, 14.6); M = json.load(open(PL + f'i107-{q}-maos.json')); s_ = w / 1.; gg = lambda u: (x + u[0] * w, 34 + (u[1] * 640 / 760 - .01 * 640 / 760) * w)
        for j, m in enumerate(M):
            dx, dy = ((13 if j == 0 else -13), 1) if i == 0 else (0, 13); q_ = [(a + dx, b + dy) for a, b in (gg(v) for v in m) if b + dy > 48]; p.livre('<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in q_) + f'" fill="none" stroke="{c}" stroke-width="1.7" stroke-dasharray="4 4" stroke-opacity=".9"/>')
        T = [min((gg(v) for v in m), key=lambda a, j=j: (-a[1] if True else 0) + (0)) for j, m in enumerate(M)]
        for j, m in enumerate(M):
            V = [gg(v) for v in m]; bx = sum(a for a, _ in V) / len(V); cx = x + (96 if j == 0 else w - 96); q_ = [(cx + (12 if j == 0 else -12), 78), (cx + (-22 if j == 0 else 22), 78)] if i == 0 else [(cx, 100), (cx, 62)]; p.seta(q_, CREME, 9.4); p.seta(q_, c, 5.6)
        L = lambda X, Y, ls_, A, an='start', c_=PET: cartao(p, x + X, Y, ls_, A, an, c_, 13); L(163, 262, ('Aorta dilatada',) if i == 0 else ('Aorta normal',), g((6, 14) if i == 0 else (6, -11)), 'middle', COR); L(163, 72, ('Massa sólida',), g((4, 30)), 'middle') if i else None
    p.salva()


def f108():
    p = Placa(680, 452, 'fig-26-5'); g = p.prancha('i108', 20, 0, 628, (0, 0, 1, 1)); k = pts('i108'); L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14.6)
    L(4, 40, ('Fígado',), g((-104, -150, 1150)), 'start'); L(4, 330, ('Vesícula biliar', 'grande e lisa'), g((-66, -150, 1034)), 'start', COR); L(676, 60, ('Ductos hepáticos', 'dilatados'), g((-2, -140, 1118)), 'end'); L(676, 140, ('Ducto colédoco', 'dilatado'), g((-25, -140, 1070)), 'end'); L(676, 262, ('Pâncreas',), g(k['panc']), 'end'); L(676, 340, ('Tumor na cabeça', 'do pâncreas'), g((-20, -150, 1034)), 'end', COR); L(676, 420, ('Duodeno',), g((-10, -140, 996)), 'end'); p.salva()


def f109():
    p = Placa(680, 436, 'fig-27-1'); w = 326
    for i, (q, t, c, ls) in enumerate((('aperta', 'Aperte devagar e fundo', PET, ('O peritônio desce junto com a parede',)), ('solta', 'Solte de uma vez', COR, ('O peritônio volta de repente:', 'a dor piora nessa hora')))):
        x = i * 354; g, y = quadro(p, 'i109-' + q, x, 20, w, t, ls, (0, .02, 1, .985), c, 17, 14.4); L = lambda X, Y, ls_, A, an='start', c_=PET: cartao(p, x + X, Y, ls_, A, an, c_, 13); a = g((-128, 130)); b = g((-128, 40))
        q_ = [g((-104, 96)), g((-104, 40))] if i == 0 else [g((-104, 34)), g((-104, 96))]; p.seta(q_, CREME, 9.4); p.seta(q_, c, 5.6)
        if i == 0:
            for X, yy, n in ((122, -3, 'Pele'), (122, -13, 'Gordura'), (122, -30, 'Músculo')): pass
            L(318, 200, ('Pele, gordura', 'e músculo'), g((116, -14)), 'end'); L(6, 330, ('Peritônio',), g((-52, -52)), 'start', COR); L(318, 340, ('Alça inflamada',), g((22, -102)), 'end', COR)
        else: L(318, 200, ('Mão no ar',), g((52, 74)), 'end'); L(6, 330, ('Peritônio',), g((-34, -41)), 'start', COR); L(318, 340, ('Alça inflamada',), g((24, -74)), 'end', COR)
    p.salva()


def arco_(p, q, c=COR, e=5.6): p.seta(q, CREME, e + 3.8, curva=True); p.seta(q, c, e, curva=True)


def f111():
    p = Placa(680, 800, 'fig-27-3'); w = 680; cab(p, 0, w, 'Sinal do psoas', 'Deitado sobre o lado esquerdo, visto de cima', COR, 20, 17); g = p.prancha('i111a', 0, 34, w); h = p.ult[3]; k = {n: np.array(g(v)) for n, v in pts('i111a').items()}; L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14)
    q, n, f = k['quadril'], k['neutro'], k['pe']; from rotulos9 import _trac; _trac(p, [q + (n - q) * .10, q + (n - q) * .98], COR, 2.2, '9 7'); a = q + (n - q) * .86; b = q + (f - q) * .86; m = (a + b) / 2 + np.array([-17., 3.]); arco_(p, [a, m, b + (a - b) * .24]); L(a[0] + 24, a[1] - 12, ('Em repouso',), None, 'start', PET)
    L(398, 62, ('Psoas maior',), k['musculo'], 'start', COR); L(318, 34 + h - 40, ('Apêndice', 'inflamado'), k['apend'], 'start', COR); p.linhas(0, 34 + h + 20, ('Puxe a perna direita, esticada, para trás. O músculo estica e encosta no apêndice inflamado: dói.',), 14, NAN, 700)
    y = 34 + h + 62; cab(p, 0, w, 'Sinal do obturador', 'Deitado de costas, visto dos pés', COR, y, 17); v = 336; g = p.prancha('i111b', 0, y + 14, v, (0, .015, 1, .99)); h2 = p.ult[3]; k = {n: np.array(g(u)) for n, u in pts('i111b').items()}; n, f = k['neutro'], k['pe']; jo = k['joelho']; _trac(p, [jo + (n - jo) * .15, n], COR, 2.2, '8 6'); a = jo + (n - jo) * .92; b = jo + (f - jo) * .92; m = (a + b) / 2 + (a - jo + b - jo) / np.linalg.norm(a - jo + b - jo) * 9; arco_(p, [a, m, b + (a - b) * .10])
    c = (536, y + 150); r = 116; z = p.lente('i111bz', *c, r, (.5, .5), .92, (k['musculo'] + k['apend']) / 2, 24, cor=COR); kz = pts('i111bz'); za, zm = z(kz['apend']), z(kz['musculo']); L(668, y + 34, ('Apêndice inflamado',), za, 'end', COR); L(668, y + 276, ('Obturador interno',), zm, 'end', COR); p.linhas(372, y + 312, ('Quadril e joelho a 90°.', 'Gire a coxa para dentro: o pé vai para fora.', 'O músculo estica e encosta no apêndice.'), 14, NAN, 700); p.h = y + 14 + h2 + 8; p.salva()


def f112():
    p = Placa(680, 470, 'fig-27-4'); g = p.prancha('i112', 0, 0, 470, (0, .01, 1, .99)); k = pts('i112'); a, v = g(k['ponto']), g(k['ves']); p.lente('i112', 566, 172, 108, (v[0] / 470, .01 + v[1] / p.ult[3] * .98), .30, v, 36, cor=COR); p.texto(566, 312, 'Ponto cístico', 15.4, COR, 900, 'middle'); p.linhas(566, 334, ('Rebordo costal direito com a', 'borda externa do músculo reto'), 13.2, NAN, 700, 'middle'); r = g(k['rosto']); cartao(p, 676, 34, ('A inspiração para', 'no meio, pela dor'), (r[0] + 34, r[1] + 4), 'end', PET, 14.4); p.linhas(566, 392, ('A vesícula inflamada desce', 'e encosta no polegar'), 13.2, NAN, 700, 'middle'); p.salva()


def f113():
    p = Placa(680, 512, 'fig-27-5'); g = p.prancha('i113', 56, 0, 568, (0, .005, 1, .995)); k = pts('i113'); L = lambda x, y, ls, A, an='start', c=PET: cartao(p, x, y, ls, A, an, c, 14.4); a = g(k['ponto'])
    L(676, 286, ('Ângulo entre a última', 'costela e a coluna'), (a[0] + 6, a[1] - 26), 'end', COR); L(676, 470, ('Borda da mão fechada,', 'do lado do dedo mínimo'), (a[0] + 34, a[1] + 40), 'end'); L(4, 420, ('Rim esquerdo',), g(k['rimE']), 'start'); L(4, 480, ('Outra mão', 'apoia o ombro'), None, 'start') if False else None; L(4, 40, ('Outra mão', 'no ombro'), g(k['ombro']), 'start'); L(676, 60, ('Bata de leve e', 'compare os lados'), None, 'end', COR); p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()['f' + n]()
