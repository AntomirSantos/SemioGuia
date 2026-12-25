"""Rótulos do lote A das 214 imagens (1 a 46). Cada função grava livro/figuras/<id>.svg."""
from placa import *
import sys, json
PL = '../pl/'; G = np.array; ROXO = '#6B4A8E'
def pts(n): return json.load(open(PL + n + '-pts.json'))
def guia(p, a, b, cor=PET, esp=1.3): p.traco([a, b], CREME, 3.8, alfa=.9); p.traco([a, b], cor, esp)
def cab(p, x, w, t, sub='', c=PET, y=15, tam=15.6): p.texto(x, y, t, tam, c, 900); p.texto(x + w, y, sub, 13, CINZA, 700, 'end') if sub else None; p.traco([(x, y + 9), (x + w, y + 9)], c, 2)


def f13():
    p = Placa(680, 424, 'fig-05-2'); w = 184; x0 = 106; h = w * 640 / 430
    for i, (n, t, c, ls) in enumerate((('cheio', 'Manguito cheio', COR, ('Artéria fechada: abaixo', 'dele não passa sangue.', 'Silêncio.')), ('meio', 'Esvaziando', OCRE, ('Artéria estreita: o sangue', 'passa em jato e turbilhona.', 'Sons de Korotkoff.')), ('vazio', 'Quase vazio', VERDE, ('Artéria aberta: o fluxo', 'volta a correr em linhas.', 'O som some.')))):
        x = x0 + i * 195; cab(p, x, w, t, '', c); p.prancha('i13-' + n, x, 32, w); p.linhas(x, 32 + h + 20, ls, 14., NAN, 700)
    for t, fx, fy, y in ((('Pele',), .13, .085, .085), (('Tecido', '~subcutâneo'), .17, .175, .165), (('Músculo',), .25, .27, .27), (('Manguito',), .12, .49, .49), (('Úmero',), .39, .76, .76), (('Artéria', '~braquial'), .625, .88, .87)): p.chamada(x0 - 12, 32 + y * h + 4 - (7 if len(t) > 1 else 0), t, (x0 + fx * w, 32 + fy * h), 'end', PET, 13.6, 800)
    p.salva()


def quadro(p, nome, x, y, w, t, ls=(), corte=(0, 0, 1, 1), c=PET, tam=16, tl=13.4, sub=''):
    """cabeçalho, imagem e nota embaixo; devolve (função ponto -> folha, y do fim da imagem)"""
    cab(p, x, w, t, sub, c, y, tam); g = p.prancha(nome, x, y + 15, w, corte); h = p.ult[3]; p.linhas(x, y + 15 + h + 17, ls, tl, NAN, 700); return g, y + 15 + h


def f1(): p = Placa(680, 1020, 'capa'); p.imagem(PL + 'i1.png', 0, 0, 680); p.salva()
def f4(): p = Placa(680, 680, 'abertura-01'); p.imagem(PL + 'm4.png', 0, 0, 680); p.salva()
def f11(): p = Placa(680, 680, 'abertura-02'); p.imagem(PL + 'm11.png', 0, 0, 680); p.salva()


def f2():
    p = Placa(680, 726, 'fig-00-1'); w, dx, dy = 330, 350, 366; ct = (0, .02, 1, .94)
    quadro(p, 'i2a', 0, 16, w, '1. Inspeção', ('Olhar com calma, antes de tocar',), ct); quadro(p, 'i2b', dx, 16, w, '2. Palpação', ('Sentir com as mãos',), ct)
    g, _ = quadro(p, 'i2c', 0, 16 + dy, w, '3. Percussão', ('Um dedo na pele, o outro bate',), ct); m = g(pts('i2c')['maos']); p.lente('i2z', 158, 16 + dy + 15 + 238, 70, (.5, .53), .86, m, 17)
    quadro(p, 'i2d', dx, 16 + dy, w, '4. Ausculta', ('Ouvir com o estetoscópio na pele',), ct); p.salva()


def f3():
    """cada objeto é recortado da mesa e posto na sua casa, com folga para o nome"""
    N = (('Estetoscópio', (76, 84, 226, 344)), ('Esfigmomanômetro', (379, 85, 625, 326)), ('Termômetro', (785, 74, 880, 254)), ('Lanterna', (1103, 110, 1192, 278)), ('Abaixador de língua', (102, 406, 221, 600)), ('Fita métrica', (416, 434, 597, 543)), ('Martelo de reflexos', (759, 334, 901, 624)), ('Diapasão', (1086, 356, 1213, 613)), ('Otoscópio', (112, 642, 284, 897)), ('Oftalmoscópio', (436, 617, 550, 898)), ('Algodão', (763, 740, 885, 848)), ('Luvas', (1039, 707, 1276, 927)))
    p = Placa(680, 580, 'fig-00-2'); W, H, m, k = 1320, 1050, 9, .575
    for q, (n, (x0, y0, x1, y1)) in enumerate(N):
        i, j = divmod(q, 4); cx, base = 85 + 170 * j, 172 + 190 * i; w, h = (x1 - x0 + 2 * m) * k, (y1 - y0 + 2 * m) * k; p.prancha('m3', cx - w / 2, base - 84 - h / 2, w, ((x0 - m) / W, (y0 - m) / H, (x1 + m) / W, (y1 + m) / H)); p.texto(cx, base + 13, n, 14.6, PET, 800, 'middle')
    p.salva()


def f5():
    p = Placa(680, 470, 'fig-01-1'); g = p.prancha('i5', 0, 12, 680); q = pts('i5'); a, b = g(q['olho_p']), g(q['olho_d']); y = .5 * (a[1] + b[1]); p.traco([(a[0] + 22, y), (b[0] - 22, y)], CREME, 5); p.traco([(a[0] + 22, y), (b[0] - 22, y)], VERDE, 2.4, '7 5'); p.texto(.5 * (a[0] + b[0]), y - 14, 'Olhos na mesma altura', 17, VERDE, 900, 'middle')
    p.texto(150, 462, 'Paciente', 15, PET, 900, 'middle'); p.texto(500, 462, 'Médico', 15, PET, 900, 'middle'); p.salva()


def f6():
    p = Placa(680, 470, 'fig-01-2'); g = p.prancha('i6', 0, 12, 680); q = pts('i6'); a, b = g(q['cab_p']), g(q['cab_d']); p.linhas(8, 34, ('O olhar fica na tela,', 'e a conversa para'), 17, COR, 900)
    p.texto(160, 462, 'Paciente', 15, PET, 900, 'middle'); p.texto(500, 462, 'Médico', 15, PET, 900, 'middle'); p.salva()


def f7():
    p = Placa(680, 540, 'fig-02-1'); w = 142
    for i, (n, t, c, ls) in enumerate((('a', 'Localizada', PET, ('Fica parada no', 'lugar da lesão')), ('b', 'Irradiada', COR, ('Desce pelo trajeto', 'de um nervo')), ('c', 'Referida', ROXO, ('Aparece longe', 'da origem')))):
        x = i * 231; cab(p, x, 208, t, '', c, 18, 17); g = p.prancha('i7' + n, x, 33, w, (.14, .02, .86, 1)); h = p.ult[3]; y = 33 + h; p.linhas(x, y + 18, ls, 15, NAN, 700); q = pts('i7' + n); xr = x + w + 1
        if n == 'a': j = g(q['joelhoc']); p.chamada(xr, j[1] - 30, ('Dor no', 'joelho'), (j[0] + 20, j[1] - 2), 'start', COR, 14.4, 900)
        if n == 'b': j = g(q['coxa']); p.chamada(xr, j[1] - 26, ('Nervo', 'isquiático'), (j[0] + 5, j[1]), 'start', PET, 14.4, 900)
        if n == 'c': j = g(q['quadril']); p.chamada(xr, j[1] - 44, ('Doença', 'no quadril'), (j[0] + 6, j[1]), 'start', PET, 13.8, 900); j = g(q['joelhoc']); p.chamada(xr, j[1] - 30, ('Dor', 'no joelho'), (j[0] + 9, j[1] - 3), 'start', COR, 13.8, 900)
    p.salva()


def f8():
    p = Placa(680, 356, 'fig-02-2'); w = 196; w3 = 268
    quadro(p, 'i8a', 0, 18, w, '1. Subia sem parar', (), (0, .02, 1, 1), VERDE, 16); quadro(p, 'i8b', w + 10, 18, w, '2. Para no meio', (), (0, .02, 1, 1), OCRE, 16)
    x = 2 * w + 20; cab(p, x, w3 - 8, '3. Dorme recostada', '', COR, 18, 16); p.prancha('i8c', x, 33 + 50, w3 - 8); y = 33 + w * .98 * 800 / 640 + 18
    p.linhas(0, y, ('A falta de ar só vinha', 'com muito esforço'), 14, NAN, 700); p.linhas(w + 10, y, ('Agora basta', 'um lance de escada'), 14, NAN, 700); p.linhas(x, y, ('Ortopneia: a falta de ar obriga', 'a pessoa a se sentar'), 14, NAN, 700); p.salva()


def f16():
    p = Placa(680, 540, 'fig-05-5'); w1, w2 = 428, 226; x2 = 680 - w2; g1, y1 = quadro(p, 'i16a', 0, 18, w1, 'Deitado', ('O sangue se espalha por igual',), c=PET, tam=17, tl=15); g2, y2 = quadro(p, 'i16b', x2, 18, w2, 'Em pé', ('O sangue desce para as pernas', 'e menos volta ao coração'), c=COR, tam=17, tl=15); q1, q2 = pts('i16a'), pts('i16b')
    j = g2(q2['perna']); p.chamada(x2 - 14, j[1] - 6, ('Veias das', 'pernas cheias'), (j[0] - 6 if 0 else g2(q2['perna'])[0], j[1]), 'end', COR, 14.4, 900); j = g2(q2['coracao']); p.chamada(x2 - 4, j[1] + 128, ('Menos sangue volta', 'ao coração'), (j[0] - 8, j[1] + 6), 'end', PET, 14.4, 900) if 0 else None
    p.cx.append((0, 330, 300, 470, 'caixa')); p.livre(f'<rect x="1" y="330" width="296" height="96" rx="10" fill="#F6F1E7" stroke="{PET}" stroke-width="1.4"/>'); p.cx.pop(); p.texto(14, 354, 'Hipotensão ortostática', 16, PET, 900); p.linhas(14, 376, ('Depois de 3 minutos em pé, a sistólica cai', 'mais de 20 mmHg ou a diastólica cai mais', 'de 10 mmHg em relação à medida deitada'), 13.6, NAN, 700); p.salva()


def f18():
    p = Placa(680, 548, 'fig-06-2'); g = p.prancha('i18', 0, 0, 680); q = pts('i18'); a, w = g(q['apice']), g(q['pulso']); p.chamada(468, 70, ('No peito:', 'batimentos do coração'), (a[0] + 8, a[1] - 8), 'start', COR, 15.4, 900); p.lente('i18z', 96, 98, 86, (.47, .56), .92, (w[0], w[1]), 24); p.linhas(8, 208, ('No punho:', 'pulsações'), 15.4, PET, 900)
    p.linhas(0, 512, ('Déficit de pulso: no mesmo minuto, você conta mais batimentos', 'no coração do que pulsações na artéria radial'), 15, NAN, 700); p.salva()


def f21():
    p = Placa(680, 548, 'fig-07-2'); g = p.prancha('i21', 0, 0, 680); q = pts('i21'); C = [G(q[f'c{i}'], float) for i in range(9)]; N = [G(q[f'n{i}'], float) for i in range(9)]
    for mm_, c in ((26, PET), (64, COR)):
        L = [g(a + (b - a) * mm_ / 100) for a, b in zip(C, N)][1:8]; d = 'M' + ' L'.join('%.1f %.1f' % tuple(z[:2]) for z in L); p.livre(f'<path d="{d}" fill="none" stroke="{CREME}" stroke-width="5" stroke-linejoin="round" stroke-opacity=".85"/><path d="{d}" fill="none" stroke="{c}" stroke-width="2.4" stroke-dasharray="7 5" stroke-linecap="round" stroke-linejoin="round"/>')
    for y, t, l, c in ((26, 'Inspiração', 'O tórax sobe', COR), (74, 'Expiração', 'O tórax desce', PET)): p.traco([(530, y - 5), (556, y - 5)], c, 2.4, '7 5'); p.texto(563, y, t, 16, c, 900); p.texto(563, y + 18, l, 14, NAN, 700)
    w = g(q['pulso']); p.chamada(2, 96, ('Dedos no punho,', 'como se contasse', 'o pulso'), (w[0] - 8, w[1] - 2), 'start', PET, 15, 900); p.linhas(0, 514, ('Olhe o tórax subir e descer e conte por 60 segundos completos.', 'Sem avisar: a respiração muda quando a pessoa sabe'), 15, NAN, 700); p.salva()


def f31():
    p = Placa(680, 462, 'fig-09-4'); x0 = 680 - 340; g = p.prancha('i31', x0, 0, 340); q = pts('i31'); f = g(q['fita']); p.lente('i31z', 136, 140, 132, (.46, .53), .92, (f[0], f[1]), 15)
    p.texto(4, 306, 'Panturrilha esquerda', 16.4, PET, 900); p.linhas(4, 329, ('Sentado, joelho em ângulo reto', 'Na parte mais larga da perna', 'Corte: 33 cm no homem e 34 cm na mulher', 'De 31 a 34 cm: alerta', 'Abaixo de 31 cm: continue a investigação'), 14.6, NAN, 700); p.salva()


def f42():
    p = Placa(680, 470, 'fig-11-3'); g = p.prancha('i42', 0, 0, 400, (.12, .02, .92, 1)); q = pts('i42'); p.lente('i42z', 540, 146, 130, (.45, .55), .80, None)
    p.texto(400, 306, 'Atrás do paciente sentado', 16, PET, 900); p.linhas(400, 328, ('Pescoço levemente fletido', 'Polpas dos dedos, em pequenos', 'círculos', 'Os dois lados ao mesmo tempo'), 14.4, NAN, 700); p.salva()


def f43():
    p = Placa(680, 470, 'fig-11-4'); g = p.prancha('i43', 0, 0, 440); q = pts('i43'); a = g(q['apice']); p.lente('i43z', 552, 128, 126, (.46, .47), .84, (a[0], a[1]), 24, fio=False)
    p.texto(0, 424, 'De frente para o paciente', 16, PET, 900); p.linhas(0, 446, ('Uma mão sustenta o braço, a outra examina em garra',), 14.4, NAN, 700); p.salva()


def f90():
    p = Placa(680, 517, 'fig-22-1'); g = p.prancha('i90', 0, 0, 680); q = pts('i90'); a, b, c = g(q['plex']), g(q['alvo']), g(q['plexor'])
    p.texto(24, 330, 'Plexímetro', 19, PET, 900); p.linhas(24, 353, ('Só este dedo', 'toca a pele,', 'bem firme'), 15.6, NAN, 700); p.traco([(130, 326), (a[0] - 6, a[1] - 12)], PET, 1.6); p.disco((a[0] - 6, a[1] - 12), '', 3, PET)
    p.texto(500, 330, 'Plexor', 19, COR, 900); p.linhas(500, 353, ('Bate com a ponta,', 'dois golpes', 'secos e iguais'), 15.6, NAN, 700); p.traco([(494, 324), (c[0] + 10, c[1])], COR, 1.6); p.disco((c[0] + 10, c[1]), '', 3, COR); p.salva()


def f26():
    p = Placa(680, 756, 'fig-08-4'); w, dx, dy = 330, 350, 382
    for i, (n, t, ls, ct) in enumerate((('a', 'Ortopneica', ('Sentada, pés no chão, mãos apoiadas:', 'falta de ar deitada'), (0, .06, 1, .98)), ('b', 'Genupeitoral', ('De joelhos, tronco dobrado sobre as', 'coxas: derrame pericárdico'), (0, .06, 1, .98)), ('c', 'De cócoras', ('A criança se agacha no meio do esforço:', 'cardiopatia que causa cianose'), (0, .02, 1, .94)), ('d', 'Opistótono', ('Apoio só na cabeça e nos calcanhares:', 'tétano ou meningite'), None))):
        x, y = (i % 2) * dx, 18 + (i // 2) * dy
        if n == 'd': cab(p, x, w, t, '', PET, y, 17); p.prancha('i26d', x, y + 15 + 66, w); p.linhas(x, y + 15 + 304 + 17, ls, 14, NAN, 700)
        else: quadro(p, 'i26' + n, x, y, w, t, ls, ct, PET, 17, 14)
    p.salva()


def f27():
    p = Placa(680, 520, 'fig-08-5'); w = 212
    for i, (n, t, ls) in enumerate((('a', 'Brevilíneo', ('Pescoço curto, tórax largo:', 'coração mais deitado')), ('b', 'Mediolíneo', ('O equilíbrio', 'entre os dois')), ('c', 'Longilíneo', ('Pescoço longo, tórax estreito:', 'coração mais em pé')))): quadro(p, 'i27' + n, i * 234, 18, w, t, ls, (0, .0, 1, 1), (COR, PET, AZUL)[i], 17, 14)
    p.salva()


def _grade(nome, itens, alt=452, corte=(0, .10, 1, .90), w=222, passo=229):
    p = Placa(680, alt, nome); h = w * (corte[3] - corte[1]) * 360 / 430
    for i, (a, t, ls) in enumerate(itens):
        x, y = (i % 3) * passo, (i // 3) * (h + 71); g = p.prancha(a, x, y + 20, w, corte); p.texto(x + 12, y + 15, t, 16, PET, 900); p.linhas(x + 12, y + 20 + h + 13, ls, 13.2, NAN, 700)
    return p


def f32(): _grade('fig-10-1', (('i32-1', 'Mancha', ('Só muda a cor:', 'mesmo plano, mesma superfície')), ('i32-2', 'Pápula', ('Elevação firme, até 1 cm:', 'o dedo sente a borda')), ('i32-3', 'Nódulo', ('Mais fundo, na hipoderme:', 'sente-se melhor do que se vê')), ('i32-4', 'Vesícula', ('Líquido claro, até 1 cm',)), ('i32-5', 'Bolha', ('Líquido claro, acima de 1 cm',)), ('i32-6', 'Pústula', ('Pus, na superfície',))), 430).salva()
def f33(): _grade('fig-10-2', (('i33-1', 'Erosão', ('Só a epiderme:', 'cura sem cicatriz')), ('i33-2', 'Úlcera', ('Chega à derme:', 'deixa cicatriz')), ('i33-3', 'Fissura', ('Perda linear,', 'estreita e funda')), ('i33-4', 'Escama', ('Pele seca que solta',)), ('i33-5', 'Crosta', ('Secreção que secou',)), ('i33-6', 'Queloide', ('Cicatriz que cresce saliente,', 'firme e rósea'))), 442).salva()


def _rostos(nome, itens, alt, cols=2, wi=236, corte=(0, .02, 1, .90), tl=14.2, tt=17, linhas_=2):
    p = Placa(680, alt, nome); w = 330 if cols == 2 else 214; dx = 680 - w if cols == 2 else 233; hi = wi * (corte[3] - corte[1]) * 580 / 420; ch = 26 + hi + 18 + (tl + 4) * linhas_ + 14
    for q, (a, t, sub, ls) in enumerate(itens): i, j = divmod(q, cols); x, y = dx * j, ch * i; cab(p, x, w, t, sub, PET, y + 16, tt); p.prancha(a, x + (w - wi) / 2, y + 27, wi, corte); p.linhas(x, y + 27 + hi + 19, ls, tl, NAN, 700)
    p.salva()


def f23(): _rostos('fig-08-1', (('ecto-hipocratica', 'Hipocrática', 'Doença grave avançada', ('Olhos fundos e parados,', 'nariz afilado, lábios finos')), ('ecto-renal', 'Renal', 'Doença do rim', ('Inchaço ao redor dos olhos,', 'com palidez, pior pela manhã')), ('ecto-basedowiana', 'Basedowiana', 'Hipertireoidismo', ('Olhos salientes, pálpebras muito', 'abertas, rosto magro')), ('ecto-mixedematosa', 'Mixedematosa', 'Hipotireoidismo', ('Rosto arredondado, nariz e lábios', 'grossos, pálpebras infiltradas'))), 760)
def f24(): _rostos('fig-08-2', (('ecto-cushingoide', 'Cushingoide', 'Excesso de cortisol', ('Lua cheia: traços apagados,', 'bochechas vermelhas')), ('ecto-acromegalica', 'Acromegálica', 'Hormônio do crescimento', ('Sobrancelhas salientes, maçãs do rosto,', 'queixo, nariz e orelhas grandes')), ('ecto-parkinsoniana', 'Parkinsoniana', 'Doença de Parkinson', ('Cabeça para a frente, olhar fixo,', 'testa enrugada, sem expressão')), ('ecto-esclerodermica', 'Esclerodérmica', 'Esclerose sistêmica', ('Pele dura e colada, lábios', 'repuxados, nariz fino'))), 760)
def f25(): _rostos('fig-08-3', (('ecto-leonina', 'Leonina', '', ('Pele espessa, com nódulos', 'que confluem. Sobrancelhas', 'que caem, nariz alargado')), ('ecto-adenoidiana', 'Adenoidiana', '', ('Nariz pequeno e afilado,', 'boca sempre entreaberta')), ('ecto-depressao', 'De depressão', '', ('Cabeça baixa, cantos da boca', 'caídos, olhar sem brilho'))), 400, 3, 214, linhas_=3)


def f30():
    p = Placa(680, 452, 'fig-09-3'); w = 330; d = 350; ct = (0, .10, 1, .97)
    for i, (n, t, c) in enumerate((('b30a', 'Hidratado', VERDE), ('b30b', 'Desidratado', COR))): quadro(p, n, i * d, 16, w, t, (), ct, c, 17); h = p.ult[3]
    y0 = 31; f = lambda i, fx, fy: (i * d + fx * w, y0 + (fy - .10) / .87 * h)
    p.linhas(0, y0 + h + 20, ('Olhos sem sombra, lábios lisos,', 'língua rósea e úmida'), 14.6, NAN, 700); p.linhas(d, y0 + h + 20, ('Olhos encovados, lábios rachados,', 'língua seca e áspera'), 14.6, NAN, 700); p.salva()


def f36():
    p = Placa(680, 640, 'fig-10-5'); w = 330; d = 350
    for i, (a, b, t, c, l1, l2) in enumerate((('b36a', 'h36a', 'Central', AZUL, ('Língua e lábios azulados',), ('Unhas azuladas também',)), ('b36b', 'h36b', 'Periférica', PET, ('Língua e lábios rosados',), ('Só as pontas dos dedos azuladas',)))):
        quadro(p, a, i * d, 16, w, t, l1, (0, .06, 1, .95), c, 17, 14.6); y = 31 + p.ult[3] + 34; p.prancha(b, i * d + 42, y, 246, (0, .08, 1, .98)); p.linhas(i * d, y + p.ult[3] + 14, l2, 14.6, NAN, 700)
    p.salva()


def f37():
    p = Placa(680, 372, 'fig-10-6'); w = 128; d = 138
    for i, (n, t, ls) in enumerate((('normal', 'Normal', ('Lâmina lisa,', 'levemente curva')), ('vidro', 'Vidro de relógio', ('Curva nos dois', 'sentidos')), ('colher', 'Colher', ('Côncava, com as', 'bordas erguidas')), ('beau', 'Linhas de Beau', ('Sulcos', 'transversais')), ('solta', 'Descolada', ('Solta do leito', 'na ponta')))):
        x = i * d; cab(p, x, w, t, '', PET, 15, 14.2); p.prancha(f'd37-{n}-cima', x + 9, 28, 110, (.10, 0, .90, .88)); p.prancha(f'd37-{n}-lado', x + 24, 196, 80, (.16, 0, .84, .72)); p.linhas(x, 336, ls, 13.4, NAN, 700)
    p.salva()


def f38():
    p = Placa(680, 420, 'fig-10-7'); w = 330; d = 350; quadro(p, 'l38a', 0, 16, w, 'A cor some', ('Sangue ainda dentro do vaso:', 'eritema'), (0, 0, 1, 1), VERDE, 17, 14.6); quadro(p, 'l38b', d, 16, w, 'A cor fica', ('Sangue fora do vaso:', 'petéquias e púrpuras'), (0, 0, 1, 1), COR, 17, 14.6); p.salva()


def f39():
    p = Placa(680, 312, 'fig-10-8'); w = 216; d = 232
    for i, (n, t, ls) in enumerate((('l39a', 'Petéquias', ('Pontos de até 1 cm',)), ('l39b', 'Víbices', ('Marcas em linha',)), ('l39c', 'Equimose', ('Placa acima de 1 cm',)))): g, y = quadro(p, n, i * d, 16, w, t, ls, (0, 0, 1, 1), PET, 17, 14.8)
    cm = 216 / 6.; p.traco([(8, y + 40), (8 + cm, y + 40)], NAN, 2.4); p.texto(8 + cm + 8, y + 45, '1 cm', 14, NAN, 800); p.texto(232, y + 45, 'Nenhuma desaparece quando você aperta', 14.6, COR, 800); p.salva()


def f35():
    p = Placa(680, 312, 'fig-10-4'); w = 216; d = 232
    for i, (n, t, ls) in enumerate((('b35a', 'Esclera', ('Toda amarela,', 'até os cantos')), ('b35b', 'Freio da língua', ('Levante a ponta da língua:', 'freio e assoalho amarelos')), ('b35c', 'Palato', ('Visto de baixo, com a', 'cabeça para trás')))): quadro(p, n, i * d, 16, w, t, ls, (0, 0, 1, 1), PET, 17, 14.4)
    p.salva()


def f10():
    p = Placa(680, 540, 'fig-04-1'); p.prancha('m10', 0, 26, 680, (0, .02, 1, .97)); f = lambda x, y: (x / 1200 * 680, 26 + (y / 800 - .02) * 453.3)
    p.texto(0, 18, 'Traga tudo o que você toma', 18, PET, 900)
    for n, (x, y) in enumerate(((284, 330), (586, 372), (737, 300), (706, 486), (905, 520), (985, 330)), 1): p.disco(f(x, y), str(n), 11, PET)
    for n, t in enumerate(('Caixas', 'Cartelas pela metade', 'Conta-gotas', 'Colírio', 'Bombinha', 'Folhas secas para chá'), 1): i, j = divmod(n - 1, 3); x, y = (0, 180, 440)[j] + 12, 488 + 30 * i; p.disco((x, y - 5), str(n), 11, PET); p.texto(x + 19, y, t, 15, NAN, 800)
    p.salva()


if __name__ == '__main__': [globals()['f' + a]() for a in sys.argv[1:]]
