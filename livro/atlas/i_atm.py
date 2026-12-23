"""Articulação temporomandibular em corte (figura 49): boca fechada e boca aberta. Frente à esquerda. uso: i_atm.py c49a | c49b"""
import sys; from fatia import *
P.CORES.update({'ar_e': ['#8E7468', '#6B5148', '#4A342E', '#2E1E1A', '#1A100E'], 'disco': ['#F6F3E2', '#E4DDB8', '#C5B981', '#8F8250', '#584E2C'], 'retro': ['#F6C2B8', '#E08F86', '#BE625E', '#863C3E', '#522226'], 'fundo': ['#F9DCCB', '#EFC2AC', '#DBA088', '#A9705C', '#6D4437']})


def junta(nome, aberta=False):
    s = Fatia(640, 640, 58, (-1, -4), 5); X, Y = s.X, s.Y; fm = s.fibras(np.ones_like(X), .18 * np.ones_like(X), 9, 3, .6)
    s.peca('fundo', np.ones(X.shape, bool), 0, 0, 1, rel=.5 * fm + .5 * s.ruido(6, 2, 5), linha=0)
    # osso temporal: eminência articular (frente, à esquerda) e fossa mandibular
    borda = [(-34, 9.0), (-27, 7.4), (-21, 3.4), (-16.5, .4), (-12.6, .2), (-9.6, 2.6), (-7, 6.6), (-3, 10.0), (1.5, 11.0), (6, 9.8), (9.4, 6.0), (11.4, .8), (12.8, -4.6), (15, -8.0)]
    osso = s.poli(borda + [(18.4, -8.6), (19.6, -2), (21, 6), (26, 11), (34, 12.6), (34, 34), (-34, 34)], liso=True); meato = s.elip((23.6, .6), 5.6, 7.0, -8); fora = s.poli([(12.8, -4.6), (15, -8.0), (18.4, -8.6), (34, -9.4), (34, 14), (19, 14), (13, 4)]); mast = s.poli([(30, 14), (30.4, 2), (30, -8), (34, -14), (40, -14), (40, 20)])
    furo = P.sobe(s.ruido(1.25, 2, 31), .02, .22) * P.sobe(s.guia(borda)[0] * 0 + np.minimum(1, 1), .5, .9)
    def esponja(m, k=1.4): return P.borra(s.encolhe(m, k).astype(np.float32), .5 / s.mm)
    tm = (osso | fora | mast) & ~s.engorda(meato, 1.2); es = esponja(tm); s.peca('osso_e', tm, 2, 2.2, 2.0, rel=-1.1 * furo * es, linha=1., cor=lambda C, T: C * (1 - (.34 * furo * es)[..., None] * (1 - P.hexa('#B5674C'))))
    s.peca('mucosa', s.engorda(meato, 1.3) & ~meato, 2.4, .8, 1., linha=.6); s.peca('ar_e', meato, -3, -2.2, 4, linha=.9)
    # côndilo e colo: roda e desliza para a frente e para baixo quando a boca abre
    an, cx, cy = (np.radians(27), -14.6, -9.3) if aberta else (0., .6, 2.8); R = G([[np.cos(an), -np.sin(an)], [np.sin(an), np.cos(an)]]); leva = lambda q: [tuple(R @ (G(a, float)) + G([cx, cy])) for a in q]
    cab = [(-6.6, -1.6), (-5.8, 2.0), (-2.6, 4.4), (1.2, 4.6), (4.6, 2.6), (6.0, -1.2), (5.0, -5.0), (4.2, -9.0), (4.8, -16), (6.6, -26), (9.0, -40), (-7.6, -44), (-5.6, -30), (-3.6, -18), (-3.4, -9.6), (-5.4, -5.4)]
    # tecido atrás do disco, cápsula, músculo pterigóideo lateral
    if aberta: ret = s.poli([(-8.0, -3.4), (-6.4, 3.4), (-2.6, 8.2), (1.5, 9.6), (6, 8.4), (9.0, 5.0), (10.8, 0), (12.0, -5.6), (8.0, -10.6), (1.0, -12.0), (-6, -10.0)])
    else: ret = s.poli([(4.0, 7.6), (7.4, 7.6), (9.6, 4.6), (11.0, .2), (12.2, -5.4), (9.8, -9.6), (6.6, -8.4), (6.6, -2), (6.2, 3.6)])
    s.peca('retro', ret, .2, 1.4, 3, rel=.55 * s.fibras(np.ones_like(X), .5 * np.ones_like(X), 7, 12, .7), linha=.6)
    a0, d0 = leva([(-4.8, -6.4)])[0], leva([(-6.8, 1.6)])[0]; mu = s.poli([(-36, a0[1] - 6.5), (a0[0] - 9, a0[1] - 2.6), (a0[0] + 1.2, a0[1] - 1.0), (d0[0] + .6, d0[1] + .6), (d0[0] - 8, d0[1] + 1.4), (-36, d0[1] + 1.0)]); s.peca('musculo', mu & ~s.engorda(osso, .6), .6, 2.6, 4, rel=.9 * s.fibras(np.ones_like(X), .06 * np.ones_like(X), 11, 8, .7), linha=.7)
    cd = s.poli(leva(cab)); ec = esponja(cd, 1.3); s.peca('osso_e', cd, 2.6, 3.4, 3.2, rel=-1.0 * furo * ec, linha=1., cor=lambda C, T: C * (1 - (.30 * furo * ec)[..., None] * (1 - P.hexa('#B5674C'))))
    # cartilagem fina nas duas superfícies e disco no meio
    s.peca('cartil', s.tubo(borda[1:11], .75) & ~s.encolhe(osso, 1.6), 3.4, .6, .7, linha=.5); s.peca('cartil', s.tubo(leva([(-6.2, .4), (-4.9, 3.0), (-1.6, 4.6), (1.8, 4.4), (4.6, 2.4)]), .7), 4.4, .6, .7, linha=.5)
    if aberta: di = s.tubo([(-24.6, -7.2), (-21.6, -4.0), (-17.4, -2.2), (-13.6, -2.2), (-9.8, -3.4), (-7.0, -5.0)], [1.5, 2.1, 1.35, 1.25, 1.9, 1.6])
    else: di = s.tubo([(-8.8, 1.8), (-7.0, 5.0), (-3.6, 7.9), (.6, 9.2), (4.0, 8.3), (6.2, 5.6)], [1.4, 2.0, 1.25, 1.25, 2.0, 1.4])
    s.peca('disco', di, 5.0, 1.5, 1.4, rel=.35 * s.fibras(np.ones_like(X), .1 * np.ones_like(X), 5, 21, .6), linha=1.)
    s.pinta(hachura=.20, lapis=.12, escalas=((.6, .7), (2., 2.), (5, 5)), suave=6, borra=.14); s.salva(nome, moldura=None)


if __name__ == '__main__':
    q = sys.argv[1]; junta('i49-1' if q == 'c49a' else 'i49-2', q == 'c49b')
