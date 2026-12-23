"""Peça do estetoscópio na pele, em corte: diafragma firme e campânula leve (figura 72)."""
import sys
from fatia import *
from ponta import cola_dedos
P.CORES.update({'metal_e': ['#F4F6F7', '#D4DADD', '#A9B3B8', '#737E84', '#40494E'], 'metal_f': ['#DDE3E6', '#B5BFC4', '#87939A', '#59646B', '#333C41'], 'tubo_e': ['#F08A7C', '#D9523F', '#B4352A', '#7E211B', '#4B120F'], 'aro_e': ['#5E676D', '#444C52', '#2F363B', '#1E2326', '#101314'], 'membr': ['#FFFFFF', '#F2F1EC', '#DAD8CF', '#A9A698', '#6F6C60'], 'ar_e': ['#FDFEFE', '#F0F5F7', '#DCE8ED', '#B5C8D1', '#7F98A4']})


def cena72(nome, sino):
    W, H = 620, 560; s = Fatia(W, H, 104., (0., 6.)); s.lob = 3.4
    r = np.abs(s.X[0]); lisa = lambda q, a, b: P.sobe(q, a, b) ** 2 * (3 - 2 * P.sobe(q, a, b))
    if sino: hz = lambda x: 1.1 * (1 - lisa(np.abs(x), 3, 12.6)) - .9 * np.exp(-((np.abs(x) - 13.6) / 2.2) ** 2) + .15 * np.sin(x / 9)
    else: hz = lambda x: -6.2 * (1 - lisa(np.abs(x), 21.6, 41)) + 1.3 * np.exp(-((np.abs(x) - 39) / 7.) ** 2)
    Z = np.broadcast_to(hz(s.X[0])[None], s.X.shape); ond = .35 * np.sin(s.X / 1.35) * np.abs(np.sin(s.X / 3.1))
    # camadas da pele: gordura, derme, epiderme
    s.peca('gordura2', s.Y < np.minimum(Z - 3.4, Z * .92 - 3.6), 0, 2.6, 3.); s.peca('derme', (s.Y < Z - 1.1) & (s.Y > Z * .92 - 5.4 + .7 * np.sin(s.X / 6.)), .6, 1.4, 2); s.peca('epiderme', (s.Y < Z) & (s.Y > Z - 1.25 + ond), 1, 1, 1, linha=.8)
    for x0 in (-42, -31, -8, 6, 27, 40): z0 = float(hz(G([x0]))[0]); s.peca('sangue', s.tubo([(x0, z0 * .95 - 5.2), (x0 + 1.4, z0 - 3.2), (x0 + .4, z0 - 1.9)], [.7, .5, .3]), 1.5, .8, .5, linha=.4)
    b = -6.2 if not sino else 0.
    # tubo de borracha e haste
    y0 = b + (12.2 if not sino else 14.); s.peca('tubo_e', s.tubo([(-20, y0), (-32, y0 + .6), (-46, y0 + 6), (-62, y0 + 18)], 4.6), 2, 4, 3.2, linha=1.1); s.peca('metal_e', s.poli([(-24, y0 - 2.7), (-5, y0 - 2.7), (-5, y0 + 2.7), (-24, y0 + 2.7)], False), 2.4, 2.6, 2, linha=1.); s.peca('aro_e', s.poli([(-25, y0 - 4.6), (-20.6, y0 - 4.6), (-20.6, y0 + 4.6), (-25, y0 + 4.6)], False), 3, 2.6, 2, linha=1.)
    if not sino:
        s.peca('metal_e', s.poli([(-7.4, b + 5), (7.4, b + 5), (7.0, b + 9), (6.4, b + 13), (7.6, b + 16), (-7.6, b + 16), (-6.4, b + 13), (-7.0, b + 9)], False), 3, 4, 4, linha=1.1)
        s.peca('metal_e', s.poli([(-7.4, b + 15.4), (7.4, b + 15.4), (11.6, b + 19), (14.2, b + 24.4), (-14.2, b + 24.4), (-11.6, b + 19)], False), 3.4, 5, 5, linha=1.1); s.peca('aro_e', s.poli([(-14.9, b + 23.6), (14.9, b + 23.6), (14.9, b + 25.9), (-14.9, b + 25.9)], False), 4, 1.6, 1, linha=.9)
        s.peca('metal_e', s.poli([(-21.6, b + 2.4), (21.6, b + 2.4), (20.8, b + 4.6), (15, b + 6.4), (7, b + 7.2), (-7, b + 7.2), (-15, b + 6.4), (-20.8, b + 4.6)], False), 3.6, 4, 4, linha=1.1); s.peca('aro_e', s.poli([(-22.6, b + .4), (22.6, b + .4), (22.6, b + 2.9), (-22.6, b + 2.9)], False), 4, 1.8, 1, linha=.9); s.peca('membr', s.poli([(-20.6, b - .1), (20.6, b - .1), (20.6, b + .8), (-20.6, b + .8)], False), 4.2, .6, .5, linha=.7)
    else:
        # sino em corte: parede de metal e o ar dentro
        s.peca('metal_e', s.poli([(-14.2, .4), (14.2, .4), (11.8, 6), (7.6, 9.8), (6.6, 12), (7.4, 16.6), (-7.4, 16.6), (-6.6, 12), (-7.6, 9.8), (-11.8, 6)], False), 3, 4, 4, linha=1.1)
        ar = s.poli([(-12.4, -.4), (-10.2, 5.2), (-5.6, 8.6), (-1.5, 10.2), (-1.3, 13), (1.3, 13), (1.5, 10.2), (5.6, 8.6), (10.2, 5.2), (12.4, -.4)], False) & (s.Y > Z); s.peca('ar_e', ar | (s.poli([(-6, 12.8), (-20, 12.8), (-20, 15.2), (1.3, 15.2), (1.3, 12.8)], False) & (s.X > -5.4)), 3, -2.4, 3, linha=.7); s.peca('aro_e', s.elip((-13.6, .9), 1.5, 1.25) | s.elip((13.6, .9), 1.5, 1.25), 4, 1.4, .8, linha=.8)
        s.peca('metal_e', s.poli([(-7, 16.4), (7, 16.4), (15, 17.2), (20.8, 19), (21.6, 21.2), (-21.6, 21.2), (-20.8, 19), (-15, 17.2)], False), 3.6, 4, 4, linha=1.1); s.peca('aro_e', s.poli([(-22.6, 20.8), (22.6, 20.8), (22.6, 23.4), (-22.6, 23.4)], False), 4, 1.8, 1, linha=.9)
    some = P.sobe(s.Y + 20.5 + 3 * s.ruido(9, 3, 4), 0, 7) * P.sobe(50.5 + 3 * s.ruido(9, 3, 5) - np.abs(s.X), 0, 5); s.pinta(hachura=.24, lapis=.12, some=some.astype(np.float32))
    if not sino: L = [dict(ponta=(-17.4, b + 6.2, 12), eixo=(.30, -.95, -.10), dorso=(-.45, -.1, .9), esc=.98, atras=70, curva_=10., toca='ponta'), dict(ponta=(18.6, b + 6.2, 12), eixo=(-.30, -.95, -.10), dorso=(.45, -.1, .9), esc=.98, atras=70, curva_=10., toca='ponta')]
    else: L = [dict(ponta=(23.2, 21.6, 6), eixo=(-.72, -.68, -.1), dorso=(.6, .35, .72), esc=.98, atras=70, curva_=8.), dict(ponta=(-21.6, 23.8, 6), eixo=(.55, -.82, -.1), dorso=(-.6, .35, .72), esc=.98, atras=70, curva_=8.)]
    cola_dedos(s, s.W, s.H, 104., (0., 6.), L); s.salva(nome)


if __name__ == '__main__':
    for n in sys.argv[1:]: cena72(n, n.endswith('sino'))
