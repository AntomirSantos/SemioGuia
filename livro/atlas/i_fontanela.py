"""Crânio do recém-nascido visto de cima e a fontanela anterior em corte: plana, deprimida e abaulada (209). uso: i_fontanela.py s209 s209a s209b s209c"""
import sys, os
from fatia import *
P.CORES.update({'osso_rn': ['#FFFCF2', '#FAF0DA', '#EAD9B8', '#B9A17B', '#77634A'], 'memb': ['#E9DDE0', '#CDB9BF', '#A78F98', '#735E68', '#43353D'], 'memb_f': ['#EAF2F7', '#C6D8E4', '#A0B9CA', '#6F8A9C', '#465C6C'], 'pele_rn': ['#FCDCC8', '#F3BFA3', '#DC9878', '#A5674C', '#673B2A'], 'subc': ['#FFEFC9', '#F9DB9C', '#E6BD70', '#B18A45', '#6E5327'], 'cereb_rn': ['#F6D6CC', '#E4B2A5', '#C48A7C', '#8C5A4E', '#55332B'], 'liq_rn': ['#E6F1F6', '#C6DCE7', '#9DBBCB', '#6B8A9B', '#40586A'], 'dura_rn': ['#EFE6E6', '#D8C6C8', '#B39CA1', '#7E696F', '#4C3E44']})


def s209():
    W, H = 760, 960; s = Fatia(W, H, 118, (0, -1), 6); X, Y = s.X, s.Y; T = s.tubo
    fo = [(0, 66), (18, 63.5), (33, 54), (41, 38), (45.5, 18), (48.6, -4), (47, -26), (38, -46), (23, -60), (0, -66.5), (-23, -60), (-38, -46), (-47, -26), (-48.6, -4), (-45.5, 18), (-41, 38), (-33, 54), (-18, 63.5)]; cr = s.poli(fo); s.peca('memb_f', cr, 0., 3., 6., linha=1.4, nome='fundo')
    dom = 17 * np.sqrt(np.clip(1 - (X / 52.) ** 2 - (Y / 72.) ** 2, 0, 1)); o1, o2 = .55 * s.ruido(2.4, 3, 5), .55 * s.ruido(2.4, 3, 9)
    def on(pts, amp, sem):
        """sutura serrilhada de leve"""
        q = s.curva(pts, 120, True); g = np.random.default_rng(sem); d = np.gradient(q, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; w = np.convolve(g.normal(0, 1, 160), np.ones(4) / 4, 'same')[:120] * amp; w[:6] *= np.linspace(0, 1, 6); w[-6:] *= np.linspace(1, 0, 6); return [tuple(v) for v in q + n * w[:, None]]
    fa, fp = [(0, 34.5), (4.6, 27.4), (12.6, 20.4), (5.8, 12.6), (0, 2.6), (-5.8, 12.6), (-12.6, 20.4), (-4.6, 27.4)], [(0, -34.6), (5.6, -42.6), (0, -41.4), (-5.6, -42.6)]
    for q in (-1, 1):
        def osso(nome, pts, tuber, sem):
            m = s.poli([(q * x, y) for x, y in pts], False) & cr; dx, dy = X - q * tuber[0], Y - tuber[1]; r = np.hypot(dx, dy) + 1e-3; st = s.fibras(dx / r, dy / r, 5., sem, .5); s.peca('osso_rn', m, 2.6, 1.5, 1.5, linha=1.1, rel=dom + (.24 * P.sobe(r, 7, 26) + .05) * st + .5 * np.exp(-(r / 11) ** 2), tex=False, nome=nome + str(q))
        met = on([(.7, 34.6), (.8, 45), (.7, 56), (.6, 67)], .10, 3 + q); cor = on([(12.6, 21.6), (22, 18.4), (33, 11.5), (43, 3.5), (52, -3)], .35, 5); osso('frontal', [(1.0, 35.8), *met[1:], (30, 70), (54, 40), (54, -1.4)] + [(x, y + .9) for x, y in cor[::-1]] + [(9.0, 25.2), (4.9, 29.6)], (23, 40), 4)
        sag = on([(1.0, 1.6), (.9, -8), (.9, -20), (1.0, -34.4)], .30, 7); lam = on([(5.6, -41.2), (15, -44.6), (27, -45.8), (40, -44.5)], .35, 8); osso('parietal', [(12.8, 18.8)] + [(x, y - 1.0) for x, y in cor] + [(56, -20), (52, -40)] + [(x, y + .8) for x, y in lam[::-1]] + [(1.2, -35.0)] + sag[::-1] + [(6.4, 11.4)], (31, -11), 6)
    lam2 = [(x, y - 1.0) for x, y in on([(5.6, -42.6), (15, -46), (27, -47.2), (40, -46)], .35, 8)]; m = s.poli([(0, -42.8)] + lam2 + [(44, -70), (-44, -70)] + [(-x, y) for x, y in lam2[::-1]], False) & cr; dx, dy = X, Y + 60; r = np.hypot(dx, dy) + 1e-3; s.peca('osso_rn', m, 2.6, 1.5, 1.5, linha=1.1, rel=dom + .24 * s.fibras(dx / r, dy / r, 5., 12, .5), tex=False, nome='occipital')
    s.pinta(hachura=.20, lapis=.12, ganho=.62); s.salva('i209', frente=(0, 66), atras=(0, -66), anterior=(0, 18.4), posterior=(0, -40), sagital=(0, -16), coronal=(30, 13.6), lambdoide=(-24, -46.8), frontal=(-20, 44), parietal=(-30, -10), occipital=(8, -56), metopica=(0, 50))


def s209c_(tipo):
    """alto da cabeça em corte: pele, osso, membrana, líquor e encéfalo"""
    W, H = 640, 400; s = Fatia(W, H, 72, (0, 3.6), 6); X, Y = s.X, s.Y; T = s.tubo; gap = 11.4; base = lambda x: 13.0 - .0062 * x ** 2; j = np.cos(np.clip(np.abs(X) / (gap + 3.4), 0, 1) * np.pi / 2) ** 2; d = {'a': 0., 'b': -6.8, 'c': 7.6}[tipo] * j; d_ = lambda x: {'a': 0., 'b': -6.8, 'c': 7.6}[tipo] * np.cos(np.clip(abs(x) / (gap + 3.4), 0, 1) * np.pi / 2) ** 2
    topo = base(X) + d; pele = topo - Y
    # encéfalo com giros
    gi = 1.1 * np.abs(np.sin(X * .30 + .5 * np.sin(X * .11))) ** .55; ce = topo - 9.4 - (1.0 if tipo != 'c' else .4) + gi * 1.3 - (1.2 if tipo == 'b' else 0) * j; s.peca('cereb_rn', Y < ce, 0., 2.0, 2.6, linha=1.1, rel=.25 * s.ruido(1.2, 2, 3), nome='encefalo'); s.peca('bran_rn' if 'bran_rn' in P.CORES else 'osso_rn', Y < ce - 4.2 - .8 * np.sin(X * .30), .4, .5, 2., linha=.5, rel=.15 * s.ruido(1.6, 2, 4), nome='branca')
    s.peca('liq_rn', (Y >= ce) & (pele > 7.6), -.6, .3, 2., linha=.6, nome='liquor')
    s.peca('dura_rn', (pele > 6.9) & (pele < 7.9), .6, .3, .4, linha=.8, nome='dura'); s.peca('subc', (pele > 1.7) & (pele < 4.2), .3, .4, 1., linha=.5, rel=.2 * s.ruido(.8, 2, 6), nome='subcutaneo'); s.peca('memb', (pele >= 4.1) & (pele < 7.0) & (np.abs(X) < gap + 3), .5, .5, .8, linha=.7, rel=.25 * s.fibras(np.ones_like(X), np.gradient(topo, axis=1) / s.mm, 5, 7, .4), tex=False, nome='membrana')
    s.peca('osso_rn', (pele >= 4.0) & (pele < 7.0) & (np.abs(X) >= gap + 4), .8, .4, 1., linha=0, rel=.3 * s.ruido(.6, 2, 5), nome='diploe')
    for q in (-1, 1): e = s.poli([(q * gap, base(gap) - 5.6 + .35 * d_(gap)), (q * (gap + 1.1), base(gap + 1) - 4.35), (q * (gap + 5), base(gap + 5) - 4.05), (q * 26, base(26) - 4.0), (q * 40, base(40) - 4.0), (q * 40, base(40) - 7.2), (q * 26, base(26) - 7.1), (q * (gap + 4), base(gap + 4) - 7.0), (q * (gap + .9), base(gap + 1) - 6.7)], True); s.peca('osso_rn', e & (np.abs(X) < 36), 1.2, 1.0, 1.0, linha=1.2, rel=.35 * s.ruido(.6, 2, 5), nome='osso%d' % q)
    s.peca('pele_rn', (pele >= 0) & (pele < 1.9), 1.4, .6, .8, linha=1.3, nome='pele')
    vin = (P.sobe(-np.abs(X), -35.2, -31) * P.sobe(Y, -15.0, -10.5)).astype(np.float32); s.pinta(hachura=.20, lapis=.12, some=vin); g = np.random.default_rng(2)
    for x in np.arange(-31, 31, 2.1): x = x + g.uniform(-.5, .5); y = float(base(x) + d_(x)); a = g.uniform(-.5, .5); s.risco([(x, y - .6), (x + 1.0 * a, y + 1.3), (x + 2.2 * a, y + 2.7 + g.uniform(-.4, .5))], .13, '#6B4632', .55)
    s.salva('i209' + tipo, pele=(-20, float(base(20)) - .8), osso=(-22, float(base(22)) - 5.5), ossod=(22, float(base(22)) - 5.5), membrana=(0, float(base(0) + d_(0)) - 5.4), encefalo=(12, -6), topo=(0, float(base(0) + d_(0))), nivel=(0, float(base(0))), bordae=(-gap - 4, float(base(gap + 4))), bordad=(gap + 4, float(base(gap + 4))), liquor=(-25, float(base(25)) - 8.4))


if __name__ == '__main__':
    for n in sys.argv[1:]: s209() if n == 's209' else s209c_(n[-1])
