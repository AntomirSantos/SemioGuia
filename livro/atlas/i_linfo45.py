"""45: linfonodo que tranquiliza (pequeno, macio, solto) e linfonodo que preocupa (grande, duro, preso). uso: i_linfo45.py bom|mau"""
from fatia import *
from ganglios import *
import sys
P.CORES.update({'linfo': ['#F6D9C6', '#E7B094', '#C98367', '#96553F', '#5F3226'], 'linfo_mau': ['#EFD2C6', '#D79C8A', '#B06656', '#7C3B32', '#4E211C'], 'folga': ['#FFFDF6', '#FBF3DC', '#F0E0B4', '#C9AE76', '#8C7443'], 'faixa_f': ['#FFFFFF', '#F1ECE6', '#D9CFC6', '#A89B90', '#6E6259']})
q = sys.argv[1]; bom = q == 'bom'; W, H = 620, 560; S = Fatia(W, H, 96., (0, 4), 5); X, Y = S.X, S.Y
topo = lambda x: 21. + .8 * np.sin(x / 19.) - (3.6 * np.exp(-((x + 19) / 7.5) ** 2) + 3.6 * np.exp(-((x - 19) / 7.5) ** 2)) + (0 if bom else -1.8 * np.exp(-(x / 7.) ** 2)); t = topo(X)
fundo = -24. + .7 * np.sin(X / 14.); corpo = (Y < t) & (Y > -40)
S.peca('musculo', corpo & (Y < fundo - 1.6), 0., 2., 4., direc=(np.ones_like(X), .04 * np.ones_like(X)), nome='musculo'); S.peca('faixa_f', corpo & (np.abs(Y - fundo + .6) < 1.1), .4, .6, .7, linha=.7, nome='fascia')
S.peca('gordura2', corpo & (Y > fundo + .4) & (Y < t - 4.6), .2, 1.4, 3., nome='gordura', cor=None if not hasattr(S, 'nada') else None); S.peca('derme', corpo & (Y >= t - 4.8), .5, 1.2, 1.4, nome='derme'); S.peca('epiderme', corpo & (Y >= t - 1.3), .9, .7, .6, nome='epiderme')
if bom:
    c, a, b = (0, -3.), 8.2, 5.2; S.peca('folga', S.elip(c, a + 3.6, b + 3.0, 4), .8, -1.2, 1.6, linha=.5, nome='folga'); S.peca('linfo', S.elip(c, a, b, 4), 2., 3.4, 3.2, nome='no')
else:
    an = np.arctan2(Y + 7, X + 3); r = 1 + .085 * np.sin(5 * an + .6) + .06 * np.sin(9 * an + 2.) + .04 * np.sin(14 * an); m1 = np.hypot((X + 4) / 18.5, (Y + 9) / 15.4) < r; an2 = np.arctan2(Y + 10, X - 20); r2 = 1 + .09 * np.sin(4 * an2) + .06 * np.sin(8 * an2 + 1); m2 = np.hypot((X - 19) / 12.5, (Y + 14) / 10.2) < r2; uni = m1 | m2; uni = S.macio(uni, 2.2) if hasattr(S, 'macio') else uni; uni = uni > .5 if uni.dtype != bool else uni
    S.peca('linfo_mau', uni, 2., 4.2, 4.2, nome='no')
S.pinta(hachura=.24, lapis=.12)
if not bom:                            # fibras que prendem a massa ao plano fundo, à pele e ao tecido em volta
    R_ = np.random.default_rng(4)
    for x0 in np.linspace(-24, 32, 30): x1 = x0 + R_.uniform(-1, 1) + (x0 - 4) * .22; S.risco([(x0, -20 + R_.uniform(-2, 2)), (.5 * (x0 + x1) + R_.uniform(-.6, .6), -23), (x1, -27.5 + R_.uniform(-1, .5))], .62, '#F3E3DA', .95, .3, claro=True); S.risco([(x0 + .5, -20), (x1 + .5, -27)], .22, '#8A4A40', .55, .3)
    for x0 in np.linspace(-13, 6, 10): x1 = x0 * .62 + R_.uniform(-.8, .8) - 1; S.risco([(x0, 3.2 + R_.uniform(-1, 1)), (x1, 14.6)], .60, '#F6EAE2', .95, .3, claro=True); S.risco([(x0 + .5, 4), (x1 + .5, 14.2)], .20, '#8A4A40', .50, .3)
from ponta import cola_dedos, G
cola_dedos(S, W, H, 96., (0, 4), [dict(ponta=(s_ * 19., float(topo(s_ * 19.)) + .2, 2.), eixo=(-s_ * .30, -.94, -.12), dorso=(s_ * .86, .1, .52), esc=1.0 if s_ < 0 else 1.08, atras=70., curva_=9.) for s_ in (-1, 1)])
S.salva('i45-' + q, moldura='cbed')
