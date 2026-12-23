"""84: baqueteamento de perfil e a janela de Schamroth, desenhados pelo contorno. uso: i_dedos84.py perfil-normal perfil-vidro janela-normal janela-vidro"""
import sys
from fatia import *
P.CORES.update({'unha': ['#FFF3EC', '#FBDDD1', '#EFBFAF', '#C48A79', '#87574A'], 'unha_l': ['#FFFFFB', '#FCF6E8', '#EFE3C6', '#C6B48C', '#8D7C58'], 'pele_d': P.CORES['pele']})
FORMA = {  # comprimento a (mm, 0 na raiz da unha, ponta para a frente), altura h
    'normal': dict(dorso=[(-40, 7.6), (-31, 7.9), (-24, 8.4), (-18.5, 8.7), (-13, 8.3), (-7, 7.7), (-2.6, 7.1), (-.4, 6.2), (.7, 5.0)], ponta=[(4, 5.2), (10, 5.4), (15.5, 4.8), (18.4, 2.6), (19.3, -.6), (18., -4.4), (13.6, -7.7), (6., -9.), (-3, -8.6), (-12, -8.), (-19, -7.7), (-28, -8.4), (-40, -8.2)],
                   unha=[(.3, 5.3), (2.4, 6.1), (6., 6.9), (10.4, 7.1), (14.6, 6.5), (17.6, 5.3), (17.3, 4.4), (14, 4.2), (9.6, 4.2), (5, 3.9), (1.6, 3.7), (.5, 4.3)], corte=15.1, lun=3.6, fold=[(.2, 6.), (.9, 4.6), (1.7, 3.6), (5, 3.8), (9.6, 4.1), (14, 4.1), (17.4, 4.3)]),
    'vidro': dict(dorso=[(-40, 7.6), (-31, 7.8), (-24, 8.), (-19, 8.2), (-12, 9.2), (-6, 10.3), (-1.5, 11.2), (.6, 11.6)], ponta=[(6, 10.6), (11, 8.8), (15.6, 5.2), (18.8, .8), (19.8, -3.2), (18.4, -7.6), (13.6, -11.), (6, -12.), (-3, -11.), (-12, -9.), (-19, -8.), (-28, -8.4), (-40, -8.2)],
                  unha=[(.2, 11.5), (3.2, 12.1), (6.6, 12.), (10.4, 10.9), (14.2, 8.4), (17.4, 4.8), (19.6, .4), (18.7, -.1), (16.2, 3.), (12.8, 5.9), (8.6, 7.9), (4.2, 8.8), (1., 8.8), (.0, 10.)], corte=17.6, lun=0., fold=[(-.2, 11.6), (.0, 10.), (1., 8.7), (4.2, 8.7), (8.6, 7.8), (12.8, 5.8), (16.2, 2.9), (18.7, -.2)])}


def dedo2d(S, tipo, T):
    """um dedo de perfil; T leva (a, h) para a folha"""
    d = FORMA[tipo]; t = lambda q: [tuple(T(*x)) for x in q]; lim = np.ones_like(S.X, bool) if len(S.Ts) == 1 else (S.X < -.07 if T is S.Ts[0] else S.X > .07); m = S.poli(t(d['dorso'] + d['ponta'])) & lim; a, h = S.inv(T); ros = P.sobe(a, 4, 18) * .55 + .30 * np.exp(-((a + 18) / 5.) ** 2) + (.28 * np.exp(-(((a - 2) / 9.) ** 2 + ((h - 8) / 6.) ** 2)) if tipo == 'vidro' else 0)
    S.peca('pele_d', m, 1., 5.2, 6.2, linha=1.15, cor=lambda C, T_: C * (1 - (.34 * np.clip(ros, 0, 1))[..., None] * (1 - P.hexa('#E98F78')))); u = S.poli(t(d['unha'])) & lim; br = P.sobe(a, d['corte'] - .3, d['corte'] + .3); lu = (P.sobe(d['lun'] - a - .22 * (h - 5), -.3, .3) if d['lun'] else 0 * a)
    S.peca('unha', u, 4.2, 1.7, 1.7, linha=1., cor=lambda C, T_: C * (1 - (.85 * np.maximum(br, .62 * lu))[..., None]) + P.hexa('#FFFBEE') * (.85 * np.maximum(br, .62 * lu))[..., None])
    return m, u, t, d


def riscos(S, t, d, tipo):
    S.risco(t(d['fold']), .26, '#8A4A38', .85, .5)
    for x0, dx, f, k in ((-21.6, -.7, .42, 4.0), (-18.6, .15, .50, 3.2), (-15.8, .8, .42, 4.0)): S.risco(t([(x0, 8.3), (x0 + dx * .15 + .16, 6.8), (x0 + dx * .5 + .10, 5.2), (x0 + dx, k)]), .24, '#94523F', f, .1)
    for x0 in (-20.1, -17.3): S.risco(t([(x0, 7.9), (x0 + .14, 6.8), (x0 + .05, 5.9)]), .18, '#94523F', .34, .1)
    q = [(3., 6.0), (8., 6.45), (13., 6.0)] if tipo == 'normal' else [(3.4, 11.1), (8.4, 10.6), (13., 7.9), (16., 4.6)]; S.risco(t(q), .55, '#FFFFFF', .75, .2, claro=True)


def cena84(nome):
    q, tipo = nome.split('-')
    if q == 'perfil': S = Fatia(640, 420, 61., (-9., -.4), 7); Ts = [lambda a, h: (a, h)]; S.inv = lambda T: (S.X, S.Y)
    else:
        S = Fatia(640, 640, 61., (0, -9.), 7); p1, p2 = ((-18.5, 8.7), (10.4, 7.1)) if tipo == 'normal' else ((-19, 8.2), (5., 12.15)); an = np.arctan2(p2[1] - p1[1], p2[0] - p1[0]); c, s = np.cos(an), np.sin(an); D = -s * p1[0] + c * p1[1]; g = .10
        rot = lambda a, h: (c * a + s * h, -s * a + c * h); Ts = [lambda a, h: (rot(a, h)[1] - D - g, rot(a, h)[0]), lambda a, h: (D + g - rot(a, h)[1], rot(a, h)[0])]
        def inv(T): sg = 1 if T is Ts[0] else -1; r = sg * S.X + D + g; w = S.Y; return c * w - s * r, s * w + c * r
        S.inv = inv
    S.Ts = Ts; R = [(dedo2d(S, tipo, T)) for T in Ts]; S.pinta(hachura=.26, lapis=.13, some=(P.sobe(S.X, -39.2, -37.4) if q == 'perfil' else P.sobe(S.Y, -38.6, -36.6)).astype(np.float32)); [riscos(S, r[2], r[3], tipo) for r in R]; S.salva('i84-' + nome, reduz=640, moldura='e' if q == 'perfil' else 'b')


for a in sys.argv[1:]: cena84(a)
