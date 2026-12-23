"""Rótulos das imagens novas, segunda leva: 9, 14, 15, 19, 22, 29, 44, 45, 46 e as da cabeça em diante."""
from rotulos7 import *


def lados(p, itens, xe=0, xd=680, tam=14.6):
    """rótulos nas duas margens: (lado 'e'|'d', y, nome, linhas, alvo)"""
    for l, y, nome, ls, a in itens:
        e = l == 'e'; x = xe if e else xd; an = 'start' if e else 'end'; p.chamada(x, y, (nome,), a, an, PET, tam, 900); p.linhas(x, y + 16, ls, 12.6, NAN, 600, an) if ls else None


def f9():
    p = Placa(680, 962, 'fig-03-1'); g = p.prancha('i9', 104, 0, 472, (0, .012, 1, .988)); k = pts('i9'); q = lambda n: g(k[n])
    lados(p, (('d', 70, 'Encéfalo', ('Nervoso', 'e psíquico'), q('encefalo')), ('e', 84, 'Olhos', (), (g((-31, -165, 1518)))), ('d', 142, 'Laringe', ('Nariz, boca', 'e garganta'), q('laringe')), ('e', 142, 'Tireoide', ('Endócrino',), g((-20, -110, 1382))), ('e', 222, 'Pulmões', ('Respiratório',), q('pulmao')), ('d', 222, 'Coração', ('Cardiovascular',), q('coracao')),
              ('e', 300, 'Fígado', ('Digestivo',), q('figado')), ('d', 300, 'Estômago', ('Digestivo',), q('estomago')), ('d', 382, 'Intestinos', ('Digestivo',), q('intestino')), ('e', 382, 'Rins', ('Urinário',), q('rim')), ('d', 556, 'Bexiga', ('Urinário', 'e genital'), q('bexiga')), ('e', 640, 'Ossos e articulações', ('Do ombro ao pé',), q('joelho')), ('d', 700, 'Músculos', ('Da coxa', 'e da perna'), g((130, -60, 520))), ('e', 780, 'Pele e fâneros', ('Pele, unhas', 'e pelos'), g((-118, -60, 260)))))
    p.salva()


def f14():
    p = Placa(680, 432, 'fig-05-3'); w = 214
    for i, (n, t, s, ls, c) in enumerate((('c14-1', 'Estreito', 'Braço grosso', ('A pressão sai', 'alta demais'), COR), ('c14-2', 'Adequado', 'Mesmo braço', ('Bolsa com 40% de largura e', '80% de comprimento, contra', 'a circunferência do braço'), VERDE if False else '#1D7F52'), ('c14-3', 'Largo demais', 'Braço fino', ('A pressão sai baixa,', 'mas o erro é menor'), COR))):
        x = i * 233; quadro(p, n, x, 16, w, t, ls, (0, .03, 1, 1), c, 17, 13.6, s)
    p.salva()


def f15():
    p = Placa(680, 540, 'fig-05-4'); g = p.prancha('i15', 0, 0, 680); k = pts('i15'); q = lambda n: g(k[n])
    p.chamada(520, 40, ('Artéria braquial',), g(k['sup']), 'middle', PET, 14.6, 900, halo=True); a = q('cuff'); p.texto(a[0], a[1] + 6, 'Manguito', 15, '#FFFFFF', 900, 'middle'); r = q('rad'); p.chamada(r[0] + 96, r[1] - 62, ('Artéria radial',), r, 'middle', PET, 14.6, 900, halo=True)
    for i, t in enumerate(('Sinta o pulso radial', 'Insufle até ele sumir', 'Solte devagar e anote onde ele volta')): x = (0, 188, 384)[i]; p.cheio((x + 11, 486), str(i + 1)); p.texto(x + 28, 491, t, 14.4, NAN, 800)
    p.texto(0, 524, 'Só depois apoie o estetoscópio', 14.4, PET, 900); p.salva()


def f19():
    p = Placa(680, 520, 'fig-06-3'); h = 172
    for i, (t, dx) in enumerate((('A onda sai do coração', 0), ('Corre pela parede da artéria', 0), ('Chega ao punho', 0))):
        y = i * h; p.cheio((11, y + 13), str(i + 1)); p.texto(30, y + 18, t, 16, PET, 900); p.imagem(PL + 'mao19.png', 486, y + 40, 194, (.0, .14, 1, .98)); p.imagem(PL + f'i19-{i + 1}.png', 124, y + 44, 400, (.165, .22, .925, .80)); p.imagem(PL + 'cor19.png', 0, y + 30, 132)
    p.salva()


def f22():
    p = Placa(680, 420, 'fig-07-3'); w = 326
    for i, (n, t, its) in enumerate((('i22-1', 'A febre sobe', ('Vasos finos: menos calor sai pela pele', 'Pelo em pé: o músculo eretor contraiu', 'Glândula parada: pele seca')), ('i22-2', 'A febre cede', ('Vasos largos: o calor sai pela pele', 'Pelo deitado', 'Glândula ativa: suor na superfície')))):
        x = i * 354; c = (PET, COR)[i]; cab(p, x, w, t, '', c, 15, 17); g = p.imagem(PL + n + '.png', x, 28, w, (0, .12, 1, .93)); 
        P_ = ((.665, .50), (.265, .515), (.50, .73)) if i == 0 else ((.665, .50), (.265, .60), (.50, .73))
        for j, t_ in enumerate(its): p.disco(g(((.713, .535), (.335, .50), (.585, .735))[j] if i == 0 else ((.713, .535), (.13, .345), (.585, .735))[j]), str(j + 1), 9.6, c); p.disco((x + 10, 336 + 26 * j - 5), str(j + 1), 9.6, c); p.texto(x + 27, 336 + 26 * j, t_, 13.8, NAN, 700)
    p.salva()


def f29():
    p = Placa(680, 452, 'fig-09-2'); g = p.prancha('i29z', 0, 0, 296, (0, .03, 1, 1)); a = g(pts('i29z')['prega']); p.disco(a, '', 17, COR, 0)
    for i, (n, t, ls) in enumerate((('p29a', '1. Pinçar', ('Uma prega que inclua', 'a gordura sob a pele')), ('p29b', '2. Soltar', ('Ela continua de pé:', '3 segundos ou mais')))): x = 398 + i * 190; p.lente(n, x, 150, 88, (.5, .47), .80, None, 0) if False else _redonda(p, n, x, 150, 90, (.5, .50), .66); p.texto(x, 268, t, 17, (PET, COR)[i], 900, 'middle'); [p.texto(x, 290 + 18 * j, l, 13.8, NAN, 700, 'middle') for j, l in enumerate(ls)]
    p.linhas(308, 380, ('Pince logo abaixo da clavícula.', 'O antebraço engana, sobretudo no idoso.'), 14.6, PET, 800); p.salva()


def _redonda(p, nome, cx, cy, r, centro, larg):
    """recorte redondo de uma prancha, com anel, sem fio"""
    im = cv2.imread(PL + nome + '.png'); H, W = im.shape[:2]; m = larg * W / 2; x0, y0 = centro[0] * W - m, centro[1] * H - m; M = np.float32([[1, 0, -x0], [0, 1, -y0]]); q = cv2.warpAffine(im, M, (int(2 * m), int(2 * m)), borderMode=cv2.BORDER_REPLICATE); lado = int(2 * r * 2.9); q = cv2.resize(q, (lado, lado), interpolation=cv2.INTER_AREA); j = cv2.imencode('.jpg', q, [cv2.IMWRITE_JPEG_QUALITY, 88])[1]; d = base64.b64encode(j.tobytes()).decode(); p.kb += len(j) // 1024; i = f'r{len(p.b)}'
    p.b.append(f'<clipPath id="{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><image x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#{i})" href="data:image/jpeg;base64,{d}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PET}" stroke-width="2.2"/>'); return lambda u, v: (cx - r + (u * W - x0) / (2 * m) * 2 * r, cy - r + (v * H - y0) / (2 * m) * 2 * r)


def f44():
    p = Placa(680, 680, 'fig-11-5'); g = p.prancha('i44', 0, 0, 680, (0, .02, 1, .98)); k = pts('i44'); q = lambda n: g(k[n])
    p.chamada(668, 208, ('Nódulo', 'de Virchow'), q('virchow'), 'end', COR, 16, 900, halo=True); p.chamada(12, 250, ('Veia jugular', 'interna'), q('jugd'), 'start', PET, 14.4, 800, halo=True); p.chamada(668, 420, ('Veia subclávia', 'esquerda'), q('sub'), 'end', PET, 14.4, 800, halo=True); p.chamada(12, 420, ('Clavícula',), q('clavd'), 'start', PET, 14.4, 800, halo=True)
    p.chamada(146, 560, ('Ducto torácico: traz a linfa', 'do abdome e da pelve'), q('ducto'), 'start', '#7A5A10', 15, 900, halo=True) if False else p.chamada(16, 556, ('Ducto torácico:', 'traz a linfa do', 'abdome e da pelve'), q('ducto'), 'start', '#7A5A10', 15, 900, halo=True); p.salva()


def f45():
    p = Placa(680, 392, 'fig-11-6'); w = 330
    for i, (n, t, ls) in enumerate((('i45-bom', 'Tranquiliza', ('Pequeno, macio e liso', 'Desliza entre os dedos')), ('i45-mau', 'Preocupa', ('Grande, duro e irregular', 'Preso ao plano profundo: não se move')))):
        x = i * 350; g, y = quadro(p, n, x, 16, w, t, ls, (0, 0, 1, 1), ('#1D7F52', COR)[i], 17, 14.4); c = ('#1D7F52', COR)[i]
        if i == 0: a, b = g((-15, -14.5)), g((15, -14.5)); m = .5 * (a[0] + b[0]); p.seta([(m, a[1]), a], c, 3); p.seta([(m, b[1]), b], c, 3)
    p.salva()


def f46():
    p = Placa(680, 446, 'fig-11-7'); w = 322
    for i, (n, z, t, s, ls) in enumerate((('i46a', 'p46a', 'Normal', 'Stemmer negativo', ('A pele do dorso do segundo dedo', 'sobe em uma prega')), ('i46b', 'p46b', 'Linfedema', 'Stemmer positivo', ('A pele não se deixa pinçar.', 'Dorso em corcova, dedos quadrados')))):
        x = i * 358; c = ('#1D7F52', COR)[i]; g, y = quadro(p, n, x, 16, w, t, ls, (0, 0, 1, 1), c, 17, 14.4, s); _redonda(p, z, x + 172, 104, 70, (.47, .46), .80)
    p.salva()


if __name__ == '__main__': [globals()['f' + a]() for a in sys.argv[1:]]
