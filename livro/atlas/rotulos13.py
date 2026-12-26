"""Rótulos do lote E, segunda parte: 58 (refeita), 175, 179, 182, 184 a 186, 194 a 196, 198, 201 a 208, 210, 212 e 213."""
import json
from rotulos12 import *
from rotulos12 import _dois, _tres, _trac, _redonda, suave_
un = lambda v: np.asarray(v, float) / np.linalg.norm(v)


def f58():
    p = Placa(680, 440, 'fig-14-3'); c = (.085, .03, .915, .93); w = 268; g, y = quadro(p, 'i58a', 136, 20, w, 'Garganta normal', (), c, VD_, 17, 13.6); k = pontos_(g, 'i58a'); L = K_(p, 13.2)
    for yy, t, a in ((50, 'Rafe do palato', k['rafe']), (80, 'Palato duro', k['duro']), (110, 'Palato mole', k['veu']), (140, 'Úvula', k['uvula'] + A_(-3, -2)), (170, ('Arco palatoglosso', '(pilar anterior)'), k['glossoe']), (214, ('Tonsila palatina', '(amígdala)'), k['tonse']), (258, ('Arco palatofaríngeo', '(pilar posterior)'), k['faringe'] + A_(-1, 6)), (302, ('Parede posterior', 'da faringe'), k['parede'])): L(2, yy, t, a)
    g2, y2 = quadro(p, 'i58b', 412, 20, w, 'Garganta inflamada', (), c, COR, 17, 13.6); m = pontos_(g2, 'i58b'); yb = max(y, y2)
    cartao(p, 676, 62, ('Vermelho vivo',), tuple(m['veu'] + A_(34, 2)), 'end', COR, 13.2); cartao(p, 676, yb - 14, ('Tonsila aumentada,', 'com placas de pus'), tuple(m['tonsd'] + A_(2, 8)), 'end', COR, 13.2)
    p.linhas(136, yb + 24, ('Úvula no centro, os dois lados iguais.', 'O abaixador fica na frente da língua.'), 13.6, NAN, 700); p.linhas(412, yb + 24, ('As tonsilas passam dos arcos.', 'A úvula segue no centro.'), 13.6, NAN, 700); p.h = yb + 54; p.salva()


def f179():
    p = Placa(680, 560, 'fig-44-4'); w = 446; h = w * 500 / 1240.; f = lambda y, px, py: (px / 1240. * w, y + py / 500. * h)
    for i, (n, t, c, ls) in enumerate((('i179a', 'Síndrome de Horner', AZUL, ('Ptose discreta: a pálpebra', 'cai só um pouco. O olho', 'continua no lugar.')), ('i179b', 'Terceiro par', COR, ('Ptose acentuada: a pálpebra', 'quase tapa o olho.')), ('i179c', 'Pálpebra erguida', COR, ('No mesmo doente, o olho', 'está desviado para fora', 'e para baixo.')))):
        y = 6 + i * (h + 8); p.imagem(PL + n + '.png', 0, y, w); p.traco([(460, y + 40), (680, y + 40)], c, 2); p.texto(460, y + 32, t, 16.4, c, 900); p.linhas(460, y + 62, ls, 14, NAN, 700)
        if i == 0: cartao(p, 172, y + 44, ('Miose:', 'pupila pequena'), f(y, 292, 300), 'start', AZUL, 13.2)
        if i == 2: cartao(p, 172, y + 44, ('Midríase:', 'pupila grande'), f(y, 236, 306), 'start', COR, 13.2)
        if i == 1: cartao(p, 172, y + 44, ('Pálpebra', 'caída'), f(y, 330, 235), 'start', COR, 13.2)
    p.h = 6 + 3 * (h + 8); p.salva()


def f182():
    p, r = _dois('fig-44-7', (('i182a', 'De frente', (), (0, 0, 1, 1)), ('i182b', 'De perfil', (), (0, 0, 1, 1)))); g, x, yf, k = r[0]; g2, x2, yf2, m = r[1]; yb = max(yf, yf2)
    for q, c, n in ((k['v1'] + A_(0, -22), AZUL, 1), (k['v2'] + A_(4, 6), OCRE, 2), (k['v3'] + A_(-20, -2), COR, 3), (m['v1'] + A_(2, -8), AZUL, 1), (m['v2'] + A_(12, 0), OCRE, 2), (m['v3'] + A_(12, 6), COR, 3)): p.cheio(tuple(q), n, 11, c)
    cartao(p, 676, yb - 30, ('Ângulo da mandíbula:', 'não é do trigêmeo'), tuple(m['angulo'] + A_(-2, -2)), 'end', PET, 13.2); y = yb + 26
    for x, n, c, t, ls in ((0, 1, AZUL, 'V1: ramo oftálmico', ('Testa, pálpebra de cima', 'e dorso do nariz')), (232, 2, OCRE, 'V2: ramo maxilar', ('Bochecha, lado do nariz', 'e lábio de cima')), (456, 3, COR, 'V3: ramo mandibular', ('Queixo, lábio de baixo e a', 'faixa à frente da orelha'))): p.cheio((x + 12, y - 5), n, 11, c); p.texto(x + 30, y, t, 15.2, c, 900); p.linhas(x + 30, y + 21, ls, 13.4, NAN, 700)
    p.h = y + 50; p.salva()


def f184():
    p, r = _dois('fig-45-2', (('i184a', 'Úvula: vai para o lado bom', ('É a corda do cabo de guerra: o lado', 'forte puxa a úvula para ele.'), (.06, .02, .94, .94)), ('i184b', 'Língua: vai para o lado fraco', ('É o armário: o lado forte empurra,', 'e a ponta cai para o lado fraco.'), (0, .0, 1, 1))), tam=15.4); L = K_(p, 13.2)
    g, x, yf, k = r[0]; L(6, 56, ('Arco caído,', 'lado fraco'), k['faringe'] + A_(6, -16), c=COR); L(320, 56, ('Arco sobe,', 'lado bom'), k['arcod'] + A_(6, 2), 'end', VERDE); L(6, yf - 10, 'Úvula desviada', k['uvula'] + A_(-3, 2)); g, x, yf, k = r[1]; L(360, yf - 86, ('Metade fina', 'e enrugada'), k['fina'] + A_(-6, 12), c=COR); L(674, yf - 86, 'Metade boa', k['boa'] + A_(10, 0), 'end', VERDE); L(360, yf - 12, 'Ponta desviada', k['ponta'] + A_(-2, -4), c=COR); p.salva()


def f185():
    p, r = _dois('fig-45-3', (('i185a', 'Ombros contra as mãos', ('Ele levanta os ombros, e você', 'empurra para baixo.'), (.06, .05, .94, 1.)), ('i185b', 'Cabeça contra a mão', ('Ele vira contra a sua mão. Salta o', 'músculo do lado oposto ao giro.'), (.06, .04, .94, 1.)))); L = K_(p, 13.4); g, x, yf, k = r[0]
    L(8, yf - 12, 'Trapézio', min(k['trapd'], k['trape'], key=lambda v: v[0]), c=COR)
    for q in (k['ombroe'], k['ombrod']):
        s = 1 if q[0] > 163 else -1
        for a, b, c in ((A_(s * 40, 74), A_(s * 40, 26), VERDE), (A_(s * 40, -76), A_(s * 40, -30), COR)): p.seta([tuple(q + a), tuple(q + b)], CREME, 9.); p.seta([tuple(q + a), tuple(q + b)], c, 5.4)
    g, x, yf, k = r[1]; L(362, yf - 30, ('Esternocleido-', 'mastóideo'), k['ecm'], c=COR); p.salva()


def f186():
    p, r = _tres('fig-45-4', (('i186a', '1. Começo', ()), ('i186b', '2. Resposta normal', ()), ('i186c', '3. Resposta alterada', ())), corte=(.06, .06, .94, .82), alt=420); yb = max(q[2] for q in r)
    for (g, x, yf), n, c, ls, cor in zip(r, ('i186a', 'i186b', 'i186c'), ((.31, .355, .69, .445), (.45, .355, .83, .445), (.45, .355, .83, .445)), (('Ele olha para o seu nariz.',), ('A cabeça virou, e os olhos', 'ficaram no alvo: o labirinto', 'funciona.'), ('Os olhos foram junto com a', 'cabeça e perderam o alvo:', 'o labirinto falhou.')), (PET, VERDE, COR)):
        h = p.prancha(n, x, yb + 10, 218, corte=c) and p.ult[3]; p.livre('<rect x="%.1f" y="%.1f" width="218" height="%.1f" rx="5" fill="none" stroke="%s" stroke-width="2.4"/>' % (x, yb + 10, h, cor)); p.linhas(x, yb + 10 + h + 22, ls, 13.4, NAN, 700)
    for (g, x, yf), n in list(zip(r, ('i186a', 'i186b', 'i186c')))[1:]: arco3(p, (x + 72, 52), (x + 112, 40), (x + 150, 52), PET, 4.6)
    p.h = yb + 10 + h + 22 + 13.4 * 3.4; p.salva()


def f194():
    p, r = _dois('fig-47-3', (('i194a', 'Normal', ('O dedo vai em linha reta', 'até a ponta do nariz.'), (0, 0, 1, 1)), ('i194b', 'Dismetria', ('O dedo passa do ponto e bate no rosto.', 'O tremor cresce ao chegar perto.'), (0, 0, 1, 1)))); L = K_(p, 13.4)
    g, x, yf, k = r[0]; a = k['dedo']; _trac(p, [A_(x + 8, a[1] - 44), a + A_(-14, -9)], VERDE, 2.6, '7 5'); g, x, yf, k = r[1]; a = k['dedo']; b = A_(x + 8, a[1] - 2); t = np.linspace(0, 1, 90); e = a + A_(-12, -8); q = [b + (e - b) * u + A_(0, -1) * (2 + 24 * u ** 1.6) * np.sin(u * 5.5 * 2 * np.pi) - A_(0, 26) * np.sin(np.pi * u) ** .8 for u in t]; _trac(p, q, COR, 2.4, '6 4'); p.salva()


def f196():
    p, r = _dois('fig-47-5', (('i196a', 'Vibração', ('Diapasão de 128 Hz, vibrando, com a', 'base apoiada no osso.'), (.0, .0, 1, .84)), ('i196b', 'Posição', ('Segure pelos lados e mova de leve.', 'Ele diz, de olhos fechados: subiu ou desceu?'), (0, .06, 1, .90)))); L = K_(p, 13.4); g, x, yf, k = r[0]; h = k['hastes']
    for i, d in enumerate((15, 23, 31)):
        for s in (-1, 1): u = A_(.52, -.86); n = A_(.86, .52) * s; c = h + n * (d + (4 if s > 0 else 0)); m = 22 - 3 * i; p.traco([tuple(c - u * m), tuple(c + n * 5), tuple(c + u * m)], AZUL, 2.2 - .4 * i) if False else p.livre('<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" opacity="%.2f"/>' % (*(c - u * m), *(c + n * 7), *(c + u * m), AZUL, 2.4 - .4 * i, .9 - .2 * i))
    L(8, 60, ('Diapasão', 'de 128 Hz'), h + A_(-16, 30)); L(8, yf - 12, ('Osso do hálux',), k['osso'] + A_(-2, 0)); g, x, yf, k = r[1]; q = [(A_(x + X * 326, 35 + (Y - .06) / .84 * (yf - 35)), f) for X, Y, f in json.load(open(PL + 'i196-baixo.json'))]; run = []
    for a, f in q + [(None, 0)]:
        if f: run.append(tuple(a)); continue
        if len(run) > 6: _trac(p, run[::3], COR, 2., '5 4')
        run = []
    L(362, yf - 12, 'Dedos nas laterais', k['med'] + A_(0, 0)); c = k['med'] + A_(-46, -2); p.seta([tuple(c + A_(0, 4)), tuple(c + A_(6, -34))], VERDE, 4.6); p.seta([tuple(c + A_(0, 12)), tuple(c + A_(4, 48))], COR, 4.6); p.salva()


def f212():
    p = Placa(680, 500, 'fig-55-3'); base = 322; cor = COR
    for n, x, w, t, ls in (('i212a', 0, 168, 'Recém-nascido', ('3º espaço,', 'para fora da linha')), ('i212b', 184, 212, 'Lactente', ('4º espaço,', 'em cima da linha')), ('i212c', 412, 268, 'De 2 anos em diante', ('5º espaço,', 'para dentro da linha'))):
        h = w * 820 / 760.; g = p.prancha(n, x, base - h, w); k = pontos_(g, n); _trac(p, [k['linha0'] + A_(0, -4), k['linha1'] + A_(0, 6)], PET, 2., '6 4'); r_ = w * .043; p.livre('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity=".45" stroke="%s" stroke-width="2.2"/>' % (*k['ictus'], r_, COR, COR)); p.texto(x + w / 2, base + 26, t, 16, PET, 900, 'middle'); p.linhas(x + w / 2, base + 48, ls, 14.4, NAN, 700, 'middle')
        if n == 'i212a': cartao(p, 4, 40, ('Linha hemiclavicular', 'esquerda'), tuple(k['linha0'] + A_(0, 4)), 'start', PET, 13.4); cartao(p, 4, 92, ('Ictus cordis',), tuple(k['ictus'] + A_(-5, -4)), 'start', COR, 13.4)
    p.h = base + 72; p.salva()


def _painel(p, img, x, y, w, t, ls, corte=(0, 0, 1, 1), tam=16, tl=13.2, sub='', n=None):
    """um quadro com título, número opcional, imagem e nota; devolve (y do fim, função 3D -> folha, pontos)"""
    if n: p.cheio((x + 11, y - 5), n, 11, PET); p.texto(x + 28, y, t, tam, PET, 900); p.traco([(x, y + 10), (x + w, y + 10)], PET, 2)
    else: cab(p, x, w, t, sub, PET, y, tam)
    g = p.prancha(img, x, y + 16, w, corte); yf = y + 16 + p.ult[3]; p.linhas(x, yf + 17, ls, tl, NAN, 700); k = {a: np.array(g(v)) for a, v in pts(img).items()} if os.path.exists(PL + img + '-pts.json') else {}; return yf, g, k


def f175():
    p = Placa(680, 830, 'fig-43-2'); c = (.045, .10, 1, .985)
    a = _painel(p, 'i175a', 0, 20, 326, 'Observe e fale', ('Olhe antes de tocar.', 'Depois, fale em tom normal.'), c, n=1)[0]; _painel(p, 'i175b', 354, 20, 326, 'Chame alto, pelo nome', ('Sem resposta à voz normal,', 'chame mais alto.'), c, n=2)
    y = a + 66; b = _painel(p, 'i175c', 0, y, 326, 'Toque e sacuda o ombro', ('Só depois da voz alta.',), c, n=3)[0]; _, g, k = _painel(p, 'i175d', 354, y, 326, 'Dor, só se precisar', ('Aperte o leito da unha com uma caneta.',), (0, .06, 1, .985), n=4)
    p.h = b + 34; L = K_(p, 13.2); L(670, y + 44, 'Leito da unha', k['unha'] + A_(-3, 3), 'end'); p.salva()


def f195():
    p, r = _dois('fig-47-4', (('i195a', 'Olhos abertos', ('Descalço, pés juntos:', 'de olhos abertos, ele fica firme.'), (0, 0, 1, 1)), ('i195b', 'Olhos fechados', ('Sem a visão, ele balança e cai:', 'Romberg positivo. Fique perto dele.'), (0, 0, 1, 1))))
    for i, (g, x, yf, k) in enumerate(r):
        c = A_(x + (156, 188)[i], 82); f = k['rosto']; u = un(c - f); p.traco([tuple(f + u * 13), tuple(c - u * 37)], PET, 1.4); _redonda(p, 'i195' + 'cd'[i], c[0], c[1], 37, (.5, .44), .74)
    g, x, yf, k = r[1]; h, q = k['cab'], k['pes']; e = un(h - q); n = A_(-e[1], e[0]); m = q + e * np.linalg.norm(h - q) * 1.045
    p.seta(suave_([tuple(m - n * 30 - e * 6), tuple(m), tuple(m + n * 30 - e * 6)]), COR, 3., duas=True); L = K_(p, 13.2); g0, x0, y0, k0 = r[0]; L(x0 + 326, y0 - 12, 'Pés juntos', k0['pes'] + A_(16, 6), 'end') if False else None; p.salva()


def f198():
    p = Placa(680, 780, 'fig-48-2'); c = (.02, .02, .98, .96); y = 20
    for i, (a, t, s_, ls) in enumerate((('i198a', 'Cerebelar', 'Ebriosa', ('Pés afastados, um passo longo', 'e outro curto, para todo lado.')), ('i198b', 'Talonante', 'Atáxica sensitiva', ('Olhos no chão, atira o pé,', 'e o calcanhar bate forte.')), ('i198c', 'Em tesoura', '', ('Pernas duras: os joelhos se', 'cruzam e os pés arrastam.')))): yf, g, k = _painel(p, a, i * 231, y, 218, t, ls, c, 15.6, 13.2, s_)
    y = yf + 68; yf, g, k = _painel(p, 'i198d', 58, y, 218, 'Antálgica', ('Sai depressa da perna que dói:', 'o passo da perna boa é curto.'), c, 15.6, 13.2, 'Claudicante'); _painel(p, 'i198e', 330, y, 292, 'Vestibular', ('Indo e voltando de olhos fechados,', 'puxa sempre para o mesmo lado.'), (0, .035, 1, .985), 15.6, 13.2, 'Em estrela'); p.h = yf + 52; p.salva()


def f201():
    p = Placa(680, 420, 'fig-49-1')
    for i, (a, t, ls) in enumerate((('i201a', 'Relaxada', ('Olhar de frente,', 'mãos soltas no colo.')), ('i201b', 'Desconfiada', ('De lado, braços', 'cruzados, olhar', 'de canto.')), ('i201c', 'Abatida', ('Ombros caídos,', 'olhar no chão.')), ('i201d', 'Acelerada', ('Mãos no ar, fala', 'muito, cores fortes', 'e adornos.')))): yf, g, k = _painel(p, a, i * 174.6, 20, 156, t, ls, (0, .02, 1, .985), 15.6, 13.4)
    p.h = yf + 68; p.salva()


def f202():
    p = Placa(680, 360, 'fig-50-1'); r = []
    for a, x, w, t, ls in (('i202a', 0, 197, 'Ilusão', ('Há um objeto, e ele é visto', 'deformado. Ao olhar de novo,', 'a pessoa percebe.')), ('i202b', 214, 226, 'Alucinação', ('Não há objeto. Para a', 'pessoa, é real.')), ('i202c', 454, 226, 'Alucinose', ('Não há objeto, e a pessoa', 'sabe que não é real. Procure', 'a causa no corpo.'))): r.append(_painel(p, a, x, 20, w, t, ls, (0, 0, 1, 1), 16, 13.2)[0])
    p.h = max(r) + 68; p.salva()


def f203():
    p = Placa(680, 440, 'fig-51-1'); g = p.prancha('i203', 0, 4, 680, (0, .06, 1, .99)); yf = 4 + p.ult[3]; k = pontos_(g, 'i203'); L = K_(p, 14.4)
    L(340, 30, ('Lápis parado no ar:', 'ela hesita'), k['lapis'] + A_(0, -30), 'middle'); L(340, yf - 38, ('Círculo vazio: sem números', 'e sem ponteiros'), k['circulo'] + A_(-10, 14), 'middle'); L(12, 30, ('O examinador só', 'espera, sem ajudar'), k['medico'] + A_(-30, 22)); p.h = yf + 6; p.salva()


def f204():
    p, r = _dois('fig-52-1', (('i204a', 'Hiperativo', ('Agitado, puxa o lençol', 'e tenta sair da cama.'), (0, .02, 1, .97)), ('i204b', 'Hipoativo', ('Quieta, não chama e não reclama:', 'é a mais perdida dos dois.'), (0, .02, 1, .97)))); L = K_(p, 13.2)
    for i, (g, x, yf, k) in enumerate(r):
        c = A_(x + (264, 232)[i], 96); f = k['rosto']; u = un(c - f); p.traco([tuple(f + u * 17), tuple(c - u * 56)], PET, 1.4); _redonda(p, 'i204' + 'cd'[i], c[0], c[1], 56, ((.5, .47), (.47, .45))[i], (.80, .86)[i])
    g, x, yf, k = r[1]; L(x + 316, yf - 12, 'Comida intocada', k['prato'] + A_(6, 10), 'end'); p.salva()


def _so_imagem(nome, img, w=680): p = Placa(w, w, nome); p.imagem(PL + img + '.png', 0, 0, w); p.salva()


def f205(): _so_imagem('abertura-12', 'i205')


def f213(): _so_imagem('abertura-13', 'i213')


def f206():
    p = Placa(680, 480, 'fig-53-1'); y0 = 48; g = p.prancha('i206', 0, y0, 680, (0, .045, 1, .985)); yf = y0 + p.ult[3]; k = pontos_(g, 'i206')
    p.texto(176, 34, 'No colo de quem cuida', 15, PET, 900, 'middle'); p.texto(470, 34, 'Médico sentado, na mesma altura', 15, PET, 900, 'middle'); c = tuple(k['peito'] + A_(8, -8)); p.traco([(346, 150), c], CREME, 3.4, alfa=.85); p.traco([(346, 150), c], COR, 1.4); p.livre('<circle cx="%.1f" cy="%.1f" r="2.8" fill="%s"/>' % (*c, COR)); cartao(p, 346, 130, ('Coração primeiro,', 'antes do choro'), None, 'middle', COR, 14.4); p.h = yf + 6; p.salva()


def f207():
    p = Placa(680, 500, 'fig-54-1'); ya, g, k = _painel(p, 'i207a', 0, 20, 424, 'Comprimento: deitado, até os 2 anos', ('Cabeça encostada na base fixa, joelhos esticados', 'e o cursor nas plantas dos pés.'), (0, .02, 1, .985), 16, 13.4); L = K_(p, 13.2)
    yb, h, q = _painel(p, 'i207b', 452, 20, 228, 'Perímetro cefálico', ('Fita que não estica, acima', 'das sobrancelhas e na parte', 'mais saliente de trás.'), (.02, .10, .98, .985), 16, 13.4)
    p.h = max(ya + 50, yb + 66); p.salva()


def f208():
    p, r = _dois('fig-54-2', (('i208a', 'Hidratado', ('Olhos vivos, lábios úmidos e', 'fontanela plana.'), (0, .06, 1, .985)), ('i208b', 'Desidratado', ('Olhos fundos, lábios secos e', 'fontanela funda.'), (0, .06, 1, .985)))); L = K_(p, 13.4)
    for i, (g, x, yf, k) in enumerate(r):
        c = (VERDE, COR)[i]; L(x + 6, 58, 'Fontanela ' + ('plana', 'funda')[i], k['font'] + A_(-4, 2), 'start', c); L(x + 320, yf - 74, ('Olhos', ('vivos', 'fundos')[i]), k['olho'] + A_(3, -13), 'end', c); L(x + 6, yf - 60, ('Lábios', ('úmidos', 'secos')[i]), k['labio'] + A_(-13, 0), 'start', c)
    p.salva()


def f210():
    p, r = _tres('fig-55-1', (('i210a', 'Reflexo de Moro', ('A cabeça cai um pouco:', 'os braços abrem e fecham.', 'Some aos 5 a 6 meses.')), ('i210b', 'Preensão palmar', ('O dedo na palma:', 'o bebê agarra.')), ('i210c', 'Marcha reflexa', ('Ou passada: em pé, com o', 'apoio do examinador,', 'ele anda.'))), alt=400); p.salva()


def f199():
    """Brudzinski e Kernig: a mesma corda, puxada por uma ponta ou pela outra"""
    import math
    p = Placa(680, 372, 'marcha-e-sinais-meningeos-2'); w, X = 332, 348; p.titulo(0, 15, w, 'Brudzinski: por cima', PET); p.titulo(X, 15, w, 'Kernig: por baixo', COR); y0 = 88
    p.linhas(2, 52, ('1. Você flete o pescoço',), 14.6, COR, 900); p.linhas(2, 71, ('2. Quadris e joelhos fletem sozinhos',), 14.6, PET, 900)
    p.linhas(X + 2, 52, ('1. Coxa dobrada a 90°',), 14.6, PET, 900); p.linhas(X + 2, 71, ('2. Você estica o joelho: trava, com dor',), 14.6, COR, 900)
    g = p.prancha('i199a', 0, y0, w, (0, 0, 1, .985)); k = {a: np.array(g(v)) for a, v in pts('i199a').items()}; c, j = k['cabeca'], k['joe']
    a = [(c[0] + 31 * math.cos(math.radians(u)), c[1] + 2 - 33 * math.sin(math.radians(u))) for u in range(2, 112, 9)]; p.traco(a[:-1], COR, 3.2); p.seta(a[-3:], COR, 3.2, cab=11); p.disco((c[0] + 44, c[1] - 26), 1, 9)
    p.seta([(j[0] + 2, j[1] - 16), (j[0] + 2, j[1] - 52)], PET, 3.2, cab=12); p.disco((j[0] - 16, j[1] - 38), 2, 9)
    g = p.prancha('i199b', X, y0, w, (0, 0, 1, .985)); k = {a: np.array(g(v)) for a, v in pts('i199b').items()}; q, j, t = k['qua'], k['joe'], k['pe']; R = math.hypot(*(t - j)) + 9; a0 = math.degrees(math.atan2(j[1] - t[1], t[0] - j[0]))
    a = [(j[0] + R * math.cos(math.radians(u)), j[1] - R * math.sin(math.radians(u))) for u in np.linspace(a0 - 10, 88, 12)]; p.traco(a[:-1], COR, 3.2, trac='5 4'); p.seta(a[-2:], COR, 3.2, cab=11); u = math.radians(.5 * (a0 + 86)); p.disco((j[0] + (R - 20) * math.cos(u), j[1] - (R - 20) * math.sin(u)), 2, 9)
    p.disco((q[0] - 32, .5 * (q[1] + j[1]) + 4), 1, 9)
    yb = y0 + p.ult[3] + 26; p.traco([(2, yb - 5), (34, yb - 5)], '#E2A81C', 6); p.texto(46, yb, 'A corda é a mesma: as meninges e as raízes, da nuca ao ciático.', 14.4, NAN, 900); p.texto(46, yb + 20, 'Inflamada, ela não aceita ser esticada em nenhuma das pontas.', 14, CINZA, 600); p.h = yb + 32; p.salva()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()['f' + n]()
