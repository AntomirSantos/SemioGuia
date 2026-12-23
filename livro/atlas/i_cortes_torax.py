"""Cortes pintados do tórax: 89 (normal, consolidação, derrame, pneumotórax) e 93 (de onde vem cada ruído). uso: i_cortes_torax.py normal|consol|derrame|pneumo|fino|grosso|sibilo|atrito"""
import sys
from fatia import *
P.CORES.update({'pulm_c': ['#FCE6DF', '#F3C7BD', '#DE9C90', '#AC6A61', '#71413C'], 'hepat': ['#DDB0A4', '#C07F74', '#9A5550', '#6F3838', '#472324'], 'liq': ['#FFF9DC', '#FAEFB4', '#EBD98A', '#C2AC5C', '#8C7A3C'], 'vaz': ['#FFFFFF', '#F4F8FA', '#E3ECF0', '#B9CAD2', '#7F959F'], 'figado': P.CORES['figado'], 'medias': ['#FBE3D3', '#F1C6AE', '#D9A084', '#A8705A', '#6E4638'],
                 'muco': ['#FBF8D0', '#EFE79A', '#D7C95F', '#A5973A', '#6D6424'], 'lum': ['#FFFDF8', '#F8F1E8', '#E9DCCF', '#C4B1A2', '#8E7C70'], 'parede_i': ['#F6B7A8', '#E48A7C', '#C6605A', '#923F40', '#5F2829']})


def _b(p, q, n=2): return [tuple(np.array(p) + (np.array(q) - np.array(p)) * t) for t in np.linspace(0, 1, n)]


def hemi(caso):
    """meio tórax em corte frontal: traqueia à direita da folha, parede à esquerda"""
    S = Fatia(660, 660, 214., (22, 108), 7); X, Y = S.X, S.Y; S.lob = 4.2
    cav = S.poli([(48, 212), (28, 202), (6, 176), (-12, 142), (-22, 102), (-26, 62), (-27, 30), (-23, 14), (-14, 20), (2, 36), (26, 46), (48, 45), (62, 34), (68, 40), (69, 70), (69, 110), (68, 150), (66, 184), (60, 206)]); bx = S.poli([(-27, 34), (-24, 10), (-14, 19), (2, 35), (26, 45), (48, 44), (62, 33), (72, 26), (200, 26), (200, -60), (-30, -60), (-29, 0)], False)
    cheio = cav | bx; fora = S.fora(cheio); lad = X < 60 + 0 * Y; corpo = (fora < 21) & lad & ~cheio
    S.peca('pele', corpo & (fora > 0), 1.2, .8, 1.2, linha=1.1); S.peca('gordura2', (fora < 19.2) & lad & ~cheio, .8, .6, 2., linha=.5); mus = (fora < 13.4) & lad & ~cheio; gy, gx = np.gradient(P.borra(fora.astype(np.float32), 2 / S.mm)); S.peca('musculo', mus, .9, 1.4, 5., linha=.7, direc=(-gy, -gx) if False else (np.zeros_like(X), np.ones_like(X)))
    # costelas cortadas, acompanhando a parede
    bo = S.curva([(24, 200), (4, 174), (-13, 142), (-23, 102), (-27, 62), (-28, 28), (-29, -12)], 400)
    for t in (.09, .235, .38, .525, .67, .815, .955):
        i = int(t * 399); c = bo[i]; d = bo[min(i + 3, 399)] - bo[max(i - 3, 0)]; d /= np.linalg.norm(d); n = np.array([-d[1], d[0]]) * -1; n = n if n[0] < 0 or n[1] > .9 else -n; g = np.degrees(np.arctan2(d[1], d[0])); q = c + n * 6.6; S.peca('osso', S.elip(q, 7.6, 4.3, g), 2.2, 1.6, 1.6, linha=1.); S.peca('osso_e', S.elip(q, 5.7, 2.6, g), 1.6, -.6, 1.2, linha=.4)
    # abdome: diafragma e fígado
    ab = bx; S.peca('figado', ab, .8, 3.4, 10., linha=.6, cor=lambda C, T: C * (1 - .10 * S.celulas(2.6, 9)[0][..., None])); dia = ab & ((S.fora(cav) < 4.4) & (X < 74) | (X >= 66) & (Y > 21.6)); S.peca('musculo', dia, 2., 1.2, 1.6, linha=.9, direc=(np.ones_like(X), np.zeros_like(X)))
    # mediastino
    med = (~cheio) & (X >= 58) & (Y > 20); med |= (X >= 66) & (Y > 26) & ~cav; med &= ~bx; S.peca('medias', med, .6, 1.6, 8., linha=.7)
    S.peca('parede_a', cav & (S.dentro(cav) < 1.5), 1.6, .4, .8, linha=.8, tex=False)      # pleura parietal
    den = S.encolhe(cav, 1.5); cel = S.celulas(3.0, 5); mi = S.celulas(1.5, 8)
    por = lambda k=.17: (lambda C, T: C * (1 - k * cel[0][..., None] * G([.4, .85, .85], np.float32)) * (1 + .05 * cel[1][..., None]) * (1 - .45 * k * mi[0][..., None]))
    if caso == 'normal': pul = S.encolhe(cav, 2.6)
    if caso == 'consol': pul = S.encolhe(cav, 2.6)
    ld = 1.9 * np.sin(X * .35)
    if caso == 'derrame':
        men = 84 + 34 * np.exp(-np.clip(X + 25, 0, None) / 9.) + 3 * np.exp(-np.clip(67 - X, 0, None) / 7.); S.peca('liq', den, .2, 1.2, 8., linha=.5); pul = S.encolhe(cav, 2.6) & (Y > men + 1.4 + 6.5 * np.exp(-((X - 30) / 24.) ** 2) * 0); pul = S.macio(pul, 3.)
    if caso == 'pneumo': S.peca('vaz', den, .1, -.8, 6., linha=.5); pul = S.poli([(70, 152), (56, 158), (42, 150), (33, 132), (30, 108), (34, 86), (46, 76), (60, 78), (70, 90)])
    S.peca('pulm_c', pul, 1.2, 2.6, 7., linha=1., cor=por(.17 if caso != 'pneumo' else .26), tom=0. if caso != 'pneumo' else -.05)
    cons = None
    if caso == 'consol': cons = pul & (Y < 92 + 5 * np.sin(X * .11 + .6) + 2.4 * S.ruido(16, 3, 4) * 4) ; cons = S.macio(cons, 1.6); S.peca('hepat', cons, 1.9, 2.0, 7., linha=.7, cor=lambda C, T: C * (1 - .20 * mi[0][..., None]) * (1 + .10 * S.ruido(5, 3, 21)[..., None]))
    # traqueia e brônquios
    f = 1. if caso != 'pneumo' else .0
    TR = [(86, 232), (86, 190), (85, 150)]; BP = [(85, 156), (78, 143), (66, 130), (54, 119)]; BE_ = [(87, 156), (98, 143), (114, 134), (136, 126)]
    if caso == 'pneumo': R = [([(58, 122), (52, 108), (49, 92)], (3.0, 2.0)), ([(60, 124), (50, 128), (43, 138)], (2.6, 1.7)), ([(53, 110), (44, 106), (38, 102)], (1.9, 1.2))]
    elif caso == 'derrame': R = [([(58, 122), (44, 112), (26, 104)], (3.6, 1.8)), ([(60, 124), (46, 134), (32, 152), (24, 170)], (3.2, 1.5)), ([(40, 142), (44, 162), (42, 182)], (1.9, 1.1)), ([(50, 117), (48, 108), (46, 101)], (2.2, 1.5)), ([(34, 148), (16, 146), (4, 142)], (1.8, 1.0)), ([(40, 110), (20, 118), (2, 122)], (1.8, 1.0))]
    else: R = [([(58, 122), (46, 104), (32, 82), (18, 62), (6, 48)], (3.8, 1.7)), ([(60, 124), (46, 134), (32, 152), (24, 170)], (3.2, 1.5)), ([(40, 142), (44, 162), (42, 182)], (1.9, 1.1)), ([(38, 92), (42, 74), (44, 58)], (2.2, 1.2)), ([(34, 148), (14, 146), (-2, 140)], (1.8, 1.0)), ([(42, 98), (18, 102), (-4, 100)], (2.1, 1.1)), ([(24, 70), (4, 74), (-13, 72)], (1.8, 1.0)), ([(16, 60), (18, 52), (22, 50)], (1.2, .9))]
    tubos = [(TR, 8.2), (BE_, (6.2, 5.4)), (BP, (6.6, 5.4))] + [(p, r) for p, r in R]; ext = np.zeros_like(cav); lum = np.zeros_like(cav)
    for p, r in tubos: r2 = r if np.ndim(r) else (r, r); ext |= S.tubo(p, [r2[0] + 1.5, r2[1] + 1.1]); lum |= S.tubo(p, [r2[0], r2[1]])
    S.peca('cartil', ext, 3.4, 1.4, 1.5, linha=.9); S.peca('lum', lum, 2.2, -1.6, 2.4, linha=.6)
    S.pinta(hachura=.24, lapis=.12)
    for y in np.arange(160, 224, 7.): S.risco([(78.6, y), (86, y - 1.5), (93.4, y)], .55, '#7F969F', .55, .5)
    S.salva('i89-' + caso, reduz=660, moldura='cbed')


def fino():
    """alvéolos com um pouco de líquido: uns colados, outros abrindo"""
    S = Fatia(660, 660, 104., (0, 0), 7); X, Y = S.X, S.Y; S.peca('pulm_c', S.elip((0, -4), 49, 47), 0., 1.2, 8., linha=0, cor=lambda C, T: C * .5 + .5 * P.hexa('#FBEDE6'))
    ab = [(-25, 24, 12.5), (25, 23, 12.), (-37, 2, 11.5), (37, 0, 11.5), (-15, -9, 11.), (13, -31, 13.), (-33, -25, 10.5)]; fe = [(8.5, -9, 6.), (34, -21, 6.2), (-12, -33, 6.4), (-9, 12, 0)]
    duto = S.tubo([(0, 60), (0, 40), (0, 20)], [7.4, 5.6]) | S.tubo([(0, 22), (-10, 8), (-22, -2), (-26, -18)], [4.6, 3.]) | S.tubo([(0, 22), (10, 8), (22, -4), (20, -22)], [4.6, 3.]); eixo = [(-10, 14), (10, 14), (-21, 0), (22, -2), (-15, 2), (18, -20), (-25, -16)]
    lum = duto.copy()
    for (x, y, r), e in zip(ab, eixo): lum |= S.elip((x, y), r, r * .95) | S.tubo([e, (x, y)], [2.6, 3.2])
    par = S.engorda(lum, 1.7); S.peca('parede_i', par, 2., 1.2, 1.2, linha=.9, cor=lambda C, T: C * .55 + .45 * P.hexa('#F6CFC2')); S.peca('lum', lum, .8, -1.4, 4., linha=.6)
    agua = np.zeros_like(lum)
    for x, y, r in ab: agua |= S.elip((x, y), r, r * .95) & (Y < y - r * .42 + .10 * r * ((X - x) / r) ** 2 * 3) & lum
    S.peca('agua', agua, 1.2, 1.0, 2., linha=.6)
    for i, (x, y, r) in enumerate(fe[:3]):      # colabados: parede enrugada, quase sem luz
        t = np.linspace(0, 2 * np.pi, 73)[:-1]; k = r * (1 + .10 * np.sin(5 * t + i) + .05 * np.sin(9 * t)); S.peca('parede_i', S.poli(np.stack([x + k * np.cos(t), y + k * np.sin(t)], 1)), 2.4, 1.4, 1.6, linha=.95); k = r * .52 * (.62 + .38 * np.cos(3 * t + i)); S.peca('agua', S.poli(np.stack([x + k * np.cos(t), y + k * np.sin(t)], 1)), 1.6, -.6, 1., linha=.6)
    S.pinta(some=np.maximum(P.sobe(1.2 - S.fora(par), 0, .6), 1 - P.sobe(np.hypot(X, (Y + 4) * 1.04), 42, 48)).astype(np.float32), hachura=.22, lapis=.12); S.hemacias(par & ~lum & (S.fora(lum) > .5), 3.4, .72, 5, densidade=.45, forca=.75)
    S.salva('i93-fino', reduz=660, moldura='c')


def bolha(S, c, r):
    """bolha de ar dentro da secreção: clara, com contorno fino e brilho"""
    u, v = (S.X - c[0]) / r, (S.Y - c[1]) / r; q = np.hypot(u, v); im = S.F.img; m = P.sobe(1.03 - q, 0, .08)[..., None]; C = P.hexa('#FFFDF0') * (1 - .16 * P.sobe(q, .45, 1)[..., None]); im = im * (1 - .80 * m) + C * .80 * m; b = (np.exp(-((q - 1) / (.35 / r)) ** 2) * .85)[..., None]; im = im * (1 - b) + P.hexa('#7C7438') * b; w = (np.exp(-(((u + .38) / .20) ** 2 + ((v - .40) / .16) ** 2)) + .6 * np.exp(-((q - .74) / .07) ** 2) * (u > .1) * (v < -.1))[..., None]; S.F.img = (im + (1 - im) * np.clip(w, 0, 1)).astype(np.float32)


def grosso():
    """brônquio maior ao comprido, com secreção espessa e bolhas de ar"""
    S = Fatia(660, 660, 104., (0, 0), 7); X, Y = S.X, S.Y; c = lambda x: 5 * np.sin(x * .035 + .3); h = lambda x: 24 + 1.6 * np.sin(x * .09 + 1); d = np.abs(Y - c(X)); H_ = h(X); um = np.ones_like(X); ze = np.zeros_like(X)
    S.peca('pulm_c', um > 0, 0., 0, 1, linha=0, cor=lambda C, T: C * (1 - .16 * S.celulas(4.4, 5)[0][..., None])); S.peca('medias', d < H_ + 14, 1., 1., 3., linha=.9)
    for sg, xs in ((1, (-40, -6, 30)), (-1, (-24, 12, 44))):
        for x in xs: S.peca('cartil', S.tubo([(x - 11, c(x - 11) + sg * (h(x) + 9)), (x, c(x) + sg * (h(x) + 9.6)), (x + 11, c(x + 11) + sg * (h(x) + 9))], [3.2, 3.2]), 2., 1.6, 1.6, linha=.9)
    S.peca('musculo', d < H_ + 4.6, 1.6, .8, 1.6, linha=.7, direc=(um, ze)); S.peca('parede_i', d < H_ + 2.6, 1.8, .8, 1.4, linha=.7); lum = d < H_; S.peca('lum', lum, .4, -1.8, 9., linha=.8)
    topo = c(X) - 3 + 3.4 * np.sin(X * .12) + 1.8 * np.sin(X * .27 + 1) + 13 * np.exp(-((X - 27) / 9.) ** 2) - 3 * np.exp(-((X + 22) / 8.) ** 2); mu = lum & (Y < topo); mu |= S.tubo([(8, 27), (9, 14), (12, 0)], [1.6, 4.]) & lum; S.peca('muco', mu, 1.4, 2.4, 5., linha=.9)
    S.pinta(some=(1 - P.sobe(np.hypot(X, Y), 45, 51)).astype(np.float32), hachura=.22, lapis=.12)
    for x, y, r in ((-34, -13, 4.6), (-22, -17, 2.6), (-14, -9.5, 5.2), (-3, -16, 3.2), (6, -8, 4.), (18, -14, 5.4), (30, -5, 4.2), (27, 5, 2.8), (39, -14, 3.), (-42, -8, 2.4), (-5.5, -5, 2.), (11, -18.5, 2.2), (-27, -7, 2.), (34, 3.5, 1.8)): bolha(S, (x, y), r)
    S.salva('i93-grosso', reduz=660)


def sibilo():
    """brônquio em corte: parede inchada, músculo contraído, luz fina"""
    S = Fatia(660, 660, 104., (0, 0), 7); X, Y = S.X, S.Y; R = np.hypot(X, Y); T_ = np.arctan2(Y, X); S.peca('pulm_c', R < 60, 0., 0, 1, linha=0, cor=lambda C, T: C * (1 - .16 * S.celulas(4.4, 5)[0][..., None])); S.peca('medias', R < 42 + .8 * np.sin(5 * T_), 1., 1.2, 3., linha=.95)
    for a in (20, 92, 165, 236, 306): t = np.radians(np.linspace(a - 23, a + 23, 9)); S.peca('cartil', S.tubo(np.stack([37 * np.cos(t), 37 * np.sin(t)], 1), [2.2, 3., 2.2]), 2.2, 1.6, 1.6, linha=.9)
    S.peca('musculo', R < 31.5 + .5 * np.sin(7 * T_), 2., 2.2, 4., linha=.95, direc=(-Y / (R + 1e-3), X / (R + 1e-3))); S.peca('parede_i', R < 22.5 + .5 * np.sin(9 * T_), 2., 2., 6., linha=.8, cor=lambda C, T: C * .72 + .28 * P.hexa('#FAD9CE')); lz = 7.4 + 3.3 * np.cos(7 * T_ + .5) + .8 * np.cos(4 * T_); S.peca('mucosa', R < lz + 3.4, 2.2, 1.2, 1.2, linha=.8); lu = R < lz; S.peca('lum', lu, .4, -1.4, 3., linha=.8); S.peca('muco', S.elip((1.6, -3.6), 3.6, 2.4, 12) & lu, 1.4, 1., 1.4, linha=.6)
    S.pinta(some=(1 - P.sobe(R, 45, 51)).astype(np.float32), hachura=.22, lapis=.12); an = (R > 24) & (R < 21); g = np.random.default_rng(5)
    for i in range(16): t = 2 * np.pi * (i + g.uniform(-.2, .2)) / 16; q = S.elip((17.6 * np.cos(t), 17.6 * np.sin(t)), 1.5, 1.1, np.degrees(t)); S.hemacias(q, 1.2, .7, 5 + i)
    S.salva('i93-sibilo', reduz=660)


def atrito():
    """as duas folhas da pleura, ásperas e vermelhas, raspando"""
    S = Fatia(660, 660, 104., (0, 0), 7); X, Y = S.X, S.Y; um = np.ones_like(X); ze = np.zeros_like(X); asp = lambda k, s: (.8 * np.sin(X * .33 + k) + .55 * np.sin(X * .84 + 2 * k) + .35 * np.sin(X * 1.9 + k) + 2.2 * S.ruido(3.6, 2, s)[S.H // 2][None]); a1, a2 = .9 + asp(.3, 4), -.9 + asp(.42, 9); a1 = np.maximum(a1, a2 + .5)
    S.peca('pulm_c', Y < a2, .6, 1.2, 4., linha=0, cor=lambda C, T: C * (1 - .20 * S.celulas(5.2, 5)[0][..., None]) * (1 + .05 * S.celulas(5.2, 5)[1][..., None])); S.peca('pele', Y > 47, 1., .8, 2., linha=.9); S.peca('gordura2', (Y > 36) & (Y < 46), .9, .8, 2., linha=.7); S.peca('musculo', (Y > a1) & (Y < 36), 1., 1.6, 5., linha=.8, direc=(um * .5, um * .86))
    for x in (-34, 25): S.peca('osso', S.elip((x, 21.5), 15, 9, 4), 2.6, 2., 2.4, linha=1.); S.peca('osso_e', S.elip((x, 21.5), 12, 6.2, 4), 2., -.6, 1.6, linha=.45)
    S.peca('parede_i', (Y > a1) & (Y < a1 + 4.4), 2.6, 1.8, 1.8, linha=1.); S.peca('parede_i', (Y < a2) & (Y > a2 - 4.4), 2.6, 1.8, 1.8, linha=1.); S.peca('muco', (Y <= a1) & (Y >= a2), .4, .2, 1., linha=.5, cor=lambda C, T: C * .4 + .6 * P.hexa('#F8E7BE'))
    S.pinta(some=(1 - P.sobe(np.hypot(X, Y), 45, 51)).astype(np.float32), hachura=.22, lapis=.12); g = np.random.default_rng(8)
    for x in np.arange(-44, 45, 1.7):      # aspereza: pontinhos vermelhos e fiapos curtos nas duas folhas
        j = min(max(int(round(S.px((x, 0))[0])), 0), S.W - 1); e1, e2 = float(a1[0, j]), float(a2[0, j]); k = g.uniform(.6, 2.6); S.risco([(x, e1 + k + 1.), (x + g.uniform(-.7, .7), e1 + .2)], .42, '#9E332E', .75, .4); k = g.uniform(.6, 2.6); S.risco([(x + .8, e2 - k - 1.), (x + .8 + g.uniform(-.7, .7), e2 - .2)], .42, '#9E332E', .75, .4)
    S.salva('i93-atrito', reduz=660)


def estridor():
    """laringe aberta de frente: o inchaço dos dois lados deixa só uma fresta"""
    S = Fatia(660, 660, 104., (0, 0), 7); X, Y = S.X, S.Y; c = np.exp(-((Y - 4) / 13.) ** 2); lar = 16.5 + 3 * P.sobe(Y, 22, 46) - 14.2 * c + .5 * np.sin(Y * .5); par = 22. + 3 * P.sobe(Y, 22, 46); um = np.ones_like(X); ze = np.zeros_like(X); ax = np.abs(X); c2 = (np.exp(-((Y - 4) / 17.) ** 2) * P.sobe(24 - ax, 0, 5))[..., None]
    S.peca('medias', ax < 60, 0., 0, 1, linha=0); S.peca('musculo', (ax > par + 9) & (ax < par + 17), 1., 1.6, 4., linha=.8, direc=(ze, um)); S.peca('mucosa', ax < par + 2.6, 1.6, 1.2, 2., linha=.9, cor=lambda C, T: C * (1 - .72 * c2) + P.hexa('#D9675C') * (.55 + .45 * T[..., None] if np.ndim(T) == 2 else 1.) * .72 * c2)
    for y, h, r in ((26, 15, 3.4), (-4, 7, 3.8), (-21, 3.6, 2.8), (-32, 3.6, 2.8), (-43, 3.6, 2.8)):
        for s_ in (-1, 1): x = s_ * (22. + 3 * float(P.sobe(np.array(float(y)), 22, 46)) + 5.4); S.peca('cartil', S.tubo([(x + s_ * 1.2 * (h > 10), y + h - r), (x, y - h + r)], [r, r]) if h > r else S.elip((x, y), r, h), 2.4, 1.6, 1.6, linha=.9)
    lum = ax < lar; S.peca('lum', lum, .2, -1.8, 7., linha=1.1)
    S.pinta(some=(1 - P.sobe(np.hypot(X, Y), 45, 51)).astype(np.float32), hachura=.22, lapis=.12); g = np.random.default_rng(4)
    for i in range(22): y = 4 + g.normal(0, 10); s_ = g.choice([-1, 1]); w = 22 - float(np.interp(y, Y[::-1, 0], lar[::-1, 0])); x = s_ * (22 - g.uniform(.25, .8) * w); S.hemacias(S.elip((x, y), 1.4, 1.1), 1.2, .7, 5 + i) if w > 5 else None
    S.salva('i94-estridor', reduz=660)


q = sys.argv[1]
if q == 'estridor': estridor()
if q in ('fino', 'grosso', 'sibilo', 'atrito'): globals()[q]()
if q in ('normal', 'consol', 'derrame', 'pneumo'): hemi(q)
