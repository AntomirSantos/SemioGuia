"""Corte transversal do abdome com ascite (101) e base para outros cortes do tronco. uso: i_ascite.py costas | lado"""
import sys
from fatia import *
P.CORES.update({'asc': ['#FFF6CF', '#FCEBA6', '#F2D678', '#C9A948', '#8C7430'], 'alca': ['#FFE3D6', '#F7BDAA', '#E2917D', '#AE5B4C', '#74352C'], 'gas': ['#FFFFFF', '#F6FAF9', '#E1ECEC', '#A9C0C2', '#6F8A8E'], 'per': ['#FFD9CE', '#F4A595', '#D9705F', '#9C4036', '#66241E'], 'musc': P.CORES['musculo'], 'vaso_a': ['#FFB3A6', '#EB6F5E', '#C93A2E', '#8E2019', '#57100D'], 'vaso_v': ['#C9DCEB', '#8FB3D3', '#5C89B4', '#34597E', '#1D3854']})
a_ = np.linspace(0, 2 * np.pi, 121)[:-1]


def forma(rx, ry, ex=2.35, topo=0., gordo=0.):
    """contorno do tronco em corte: umbigo em +y, coluna em -y"""
    c, s = np.cos(a_), np.sin(a_); x = np.sign(c) * np.abs(c) ** (2 / ex) * rx; y = np.sign(s) * np.abs(s) ** (2 / ex) * ry; y = np.where(y < 0, y * .92 + 9 * np.exp(-(x / 26.) ** 2), y + topo * np.exp(-(x / (rx * .62)) ** 2)); return np.stack([x * (1 + gordo * np.exp(-((y + ry * .2) / (ry * .6)) ** 2)), y], 1)


def corte(q):
    S = Fatia(760, 640 if q == 'costas' else 760, 392. if q == 'costas' else 392., (0, 6), 9); X, Y = S.X, S.Y; g = np.radians(90. if q == 'lado' else 0.); c, s = np.cos(g), np.sin(g); T = lambda p: [(c * x - s * y, s * x + c * y) for x, y in p]; xb, yb = c * X + s * Y, -s * X + c * Y
    ba = forma(168, 106, 2.3, 16, .05); inn = lambda k, dy=0.: [(x * (1 - k / 168.), (y - dy) * (1 - k / 110.) + dy) for x, y in ba]
    pele = S.poli(T(ba)); gord = S.poli(T(inn(3.2))); mus = S.poli(T(inn(17))); cav = S.poli(T([(x, max(y, -62 + 46 * np.exp(-(x / 40.) ** 2)) if abs(x) < 118 else y) for x, y in inn(30)]))
    S.peca('derme', pele, 0., 1.6, 3., linha=1.2, tex=False); S.peca('gordura2', gord, .6, 2.2, 5., linha=.7); fx = -(yb / 100.); fy = xb / 160.; nn = np.hypot(fx, fy) + 1e-6; dx, dy = fx / nn, fy / nn; S.peca('musc', mus, 1.2, 2.6, 5., linha=.9, direc=((c * dx - s * dy).astype(np.float32), (s * dx + c * dy).astype(np.float32)))
    # retos do abdome, linha alba, coluna e músculos das costas
    for sg in (-1, 1): S.peca('gordura2', S.elip(T([(sg * 62, inn(17)[30][1] - 8)])[0], 2.2, 7, np.degrees(g)), 1.6, .8, 2., linha=.5)
    S.peca('gordura2', S.elip(T([(0, 101)])[0], 2.4, 9, np.degrees(g)), 1.6, .8, 2., linha=.5)
    for sg in (-1, 1):
        S.peca('musc', S.elip(T([(sg * 39, -71)])[0], 31, 19, np.degrees(g)), 2.2, 4., 9., linha=.9); S.peca('musc', S.elip(T([(sg * 39, -36)])[0], 17, 21, np.degrees(g)), 2.4, 4., 8., linha=.9)
    S.peca('osso_e', S.elip(T([(0, -40)])[0], 25, 18.5, np.degrees(g)) | S.tubo(T([(0, -58), (0, -88)]), [6, 4]) | S.tubo(T([(-32, -62), (0, -58), (32, -62)]), [3.4, 6, 3.4]), 3.4, 3., 6., linha=1.); S.peca('nervo', S.elip(T([(0, -63)])[0], 8., 5.6, np.degrees(g)), 4., -1., 3., linha=.8)
    # peritônio e cavidade
    cav &= ~S.elip(T([(0, -40)])[0], 31, 25, np.degrees(g)); S.peca('per', S.engorda(cav, 1.8), 2.6, .8, 1.6, linha=.9, tex=False); S.peca('gas', cav, 1.2, 0., 3., linha=.7, tex=False)
    nivel = 22. if q == 'costas' else 2.; yy = Y; lq = cav & (yy < nivel); S.peca('asc', lq, 1.6, .5, 3., linha=0., tex=False)
    for (x, y, r), m_ in (((-9, -13, 8.2), 'vaso_v'), ((12, -13, 7.4), 'vaso_a')): e = T([(x, y)])[0]; S.peca('parede_a' if m_ == 'vaso_a' else 'parede_v', S.elip(e, r, r), 4.4, 1.6, 3., linha=1.); S.peca(m_, S.elip(e, r - 2.1, r - 2.1), 4.8, -1., 3., linha=.6)
    # alças: boiam no alto, com o gás dentro
    if q == 'costas': al = [((-72, 47), 27, 20, 12), ((-26, 58), 25, 21, -4), ((22, 60), 26, 20, 6), ((70, 48), 27, 20, -14), ((-48, 22), 24, 17, -8), ((2, 28), 25, 17, 4), ((48, 24), 24, 17, 10)]
    else: al = [((-58, 92), 23, 26, 14), ((-24, 112), 25, 22, -10), ((14, 100), 21, 25, 8), ((-66, 48), 20, 25, -6), ((-28, 66), 23, 23, 4), ((12, 56), 21, 23, -8), ((-46, 18), 24, 19, 12), ((-2, 16), 22, 18, -6)]
    for i, (e, a, b, gr) in enumerate(al): th = np.radians(gr); u, w = (X - e[0]) * np.cos(th) + (Y - e[1]) * np.sin(th), -(X - e[0]) * np.sin(th) + (Y - e[1]) * np.cos(th); f = np.arctan2(w / b, u / a); r = np.hypot(u / a, w / b); m = (r < 1 + .035 * np.sin(5 * f + i)) & cav; S.peca('alca', m, 5. + .2 * i, 2.6, 4., linha=1., nome=f'alca{i}'); S.peca('gas', (r < .76 + .045 * np.sin(9 * f + 2 * i)) & cav, 6.4 + .2 * i, -1.4, 4., linha=.7, tex=False, nome=f'gas{i}')
    S.pinta(hachura=.22, lapis=.12); x0 = [x for x in np.linspace(-190, 190, 761) if cav[int(np.clip(S.px((x, nivel))[1], 0, S.H - 1)), int(np.clip(S.px((x, nivel))[0], 0, S.W - 1))]]
    livre = [x for x in x0 if not any(((x - e[0]) / a) ** 2 + ((nivel - e[1]) / b) ** 2 < 1.05 for e, a, b, _ in al)]; ini = None
    for i, x in enumerate(livre):
        if ini is None: ini = x
        if i == len(livre) - 1 or livre[i + 1] - x > .8:
            if x - ini > 1.5: S.risco([(ini, nivel), (.5 * (ini + x), nivel), (x, nivel)], .9, '#A07E1E', .8, 0.); S.risco([(ini, nivel - 1.5), (.5 * (ini + x), nivel - 1.5), (x, nivel - 1.5)], 1.2, '#FFFFFF', .75, 0., claro=True)
            ini = None
    S.salva('i101-' + q, reduz=760)


if __name__ == '__main__': [corte(a) for a in sys.argv[1:]]
