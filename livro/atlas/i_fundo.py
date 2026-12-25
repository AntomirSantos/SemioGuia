"""Fundo de olho direito: papila normal e papiledema (181). uso: i_fundo.py s181a s181b"""
import sys, os
from fatia import *
P.CORES.update({'retina': ['#FBC79A', '#F09D66', '#D97442', '#A64A26', '#6B2A14'], 'arter': ['#F2886E', '#DB5440', '#B2301F', '#771A10', '#420B06'], 'veno': ['#C9696A', '#9E3A40', '#741F28', '#4B1018', '#29060B']})


def ramo(g, p, a, comp, r, tort, onda, abre, nivel, sai):
    """ramo fino que sai de um vaso e vai abrindo; p em mm, a em graus"""
    n = max(8, int(comp / .22)); q = [G(p, float)]; an = np.radians(a); f = g.uniform(0, 6.28); k = np.radians(abre) / n; L = comp / n
    for i in range(n): an += k + g.normal(0, .035); b = an + tort * np.sin(f + i * L * 6.2832 / onda) * min(1, i / 4); q.append(q[-1] + L * G([np.cos(b), np.sin(b)]))
    q = G(q); t = np.linspace(0, 1, len(q)); sai.append((q, r * (1 - .80 * t)))
    if nivel > 0:
        for u in (.28, .55, .76)[:2 + nivel]: i = int(u * (len(q) - 1)); d = q[min(i + 2, len(q) - 1)] - q[max(i - 2, 0)]; b = np.degrees(np.arctan2(d[1], d[0])); s = g.choice([-1, 1]); ramo(g, q[i], b + s * g.uniform(24, 40), comp * (1 - u) * g.uniform(.7, .95), r * (1 - .8 * u) * .66, tort * .9, onda * .8, s * g.uniform(-34, -6), nivel - 1, sai)


def tronco_vaso(g, D, pts, r, tort, onda, esc, sai, lados=(1, -1, 1, -1, 1)):
    """vaso principal por pontos dados (em volta da papila), com ondulação, e seus ramos"""
    from scipy.interpolate import splprep, splev
    q = G(pts, float); tck, _ = splprep(q.T, s=0, k=3); t = np.linspace(0, 1, 150); q = G(splev(t, tck)).T; d = np.gradient(q, axis=0); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); n = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]; f = g.uniform(0, 6.28)
    q = q + n * (tort * np.minimum(1, L / 1.2) * (np.sin(f + L * 6.2832 / onda) + .45 * np.sin(f * 2 + L * 6.2832 / (onda * 1.73))))[:, None]; q = q + D; sai.append((q, r * (1 - .46 * t)))
    for u, s in zip((.26, .40, .55, .70, .84), lados): i = int(u * 149); d_ = q[min(i + 3, 149)] - q[i - 3]; b = np.degrees(np.arctan2(d_[1], d_[0])); ramo(g, q[i], b + s * g.uniform(34, 52), g.uniform(2.0, 3.1) * esc, r * (1 - .46 * u) * .60, tort * 1.6, onda * .7, -s * g.uniform(10, 40), 1, sai)


def s181(mal):
    W, H = 720, 720; s = Fatia(W, H, 13.2, (0, 0), 8); X, Y = s.X, s.Y; T = s.tubo; R = 6.2; r = np.hypot(X, Y); D = G([1.75, .1]); u, v = X - D[0], Y - D[1]; th = np.arctan2(v, u); M_ = G([-2.75, -.3]); rd = np.hypot(u / .93, v)
    a = 1.95 if mal else 1.32; som = .62 if mal else .05; g = np.random.default_rng(11)
    st = s.fibras(u, v, 2.4, 5, .10)
    def cor(C, T_):
        n1, n2 = s.ruido(2.2, 3, 4), s.ruido(.34, 2, 6); C = C * (1 + .06 * n1 + .05 * n2)[..., None]; C = C * (1 - .07 * np.clip(st, -1, 1) * np.exp(-((rd - a) / 1.6) ** 2) * (rd > a))[..., None]
        C = C * (1 - (.16 * P.sobe(r, 3.8, 6.2))[..., None] * G([.4, .8, 1.], np.float32)); m = np.exp(-((X - M_[0]) ** 2 + (Y - M_[1]) ** 2) / (2 * 1.05 ** 2)); C = C * (1 - (.34 * m)[..., None] * G([.55, .95, 1.1], np.float32)); f = np.exp(-((X - M_[0]) ** 2 + (Y - M_[1]) ** 2) / (2 * .10 ** 2)); C = C + (1 - C) * (.42 * f)[..., None]
        q = rd + (.10 * np.sin(5 * th + 1) + .06 * np.sin(11 * th)) * (1 if mal else .12) * (1 + .4 * st * mal)
        if mal:
            h = np.exp(-np.clip(q - a, 0, 9) ** 2 / (2 * .95 ** 2)); C = C * (1 - .50 * h[..., None]) + P.hexa('#F9CDB0') * .50 * h[..., None]; d = 1 - P.sobe(q, a - som, a + som); pap = P.paleta(np.clip(T_ * .92 + .10 * st, 0, 1), 'papila_m'); pap = pap * (1 - .16 * np.exp(-(q / .55) ** 2)[..., None] * G([.2, .9, .9], np.float32))
        else:
            C = C * (1 - .13 * np.exp(-((q - a - .05) / .09) ** 2)[..., None] * G([.7, 1., 1.1], np.float32)); d = 1 - P.sobe(q, a - som, a + som); pap = P.paleta(np.clip(T_, 0, 1), 'papila_n'); ex = 1 - P.sobe(np.hypot((u + .08) / .94, v), .40, .66); pap = pap * (1 - ex[..., None]) + P.hexa('#FFF6E4') * ex[..., None]
        return (C * (1 - d[..., None]) + pap * d[..., None]).astype(np.float32)
    P.CORES.update({'papila_n': ['#FDDCC4', '#F8C5A6', '#EBA283', '#BB7355', '#7D4532'], 'papila_m': ['#FFEBDC', '#FCD3BD', '#F0AE95', '#BE7A64', '#7D4536']})
    rel = (1.1 * np.exp(-(rd / 1.5) ** 2) if mal else -.12 * np.exp(-(rd / .4) ** 2)) + .02 * s.ruido(.5, 2, 3); s.peca('retina', r < R, 1., .7, 3., linha=1.7, rel=rel, cor=cor, nome='retina', tex=False)
    # vasos: arcadas de cima e de baixo, lado do nariz (direita) e lado de fora (esquerda, em volta da mácula)
    tv, onda, gv, ga = (.20, 1.25, .175, .070) if mal else (.028, 2.6, .108, .070); veias, arts = [], []
    VE = [[(.05, 0), (-.25, 1.3), (-1.15, 2.55), (-2.8, 3.55), (-4.8, 3.75), (-8.2, 2.9)], [(.05, 0), (-.25, -1.35), (-1.25, -2.65), (-2.9, -3.65), (-5.0, -3.8), (-8.2, -2.7)], [(.05, 0), (.45, 1.1), (1.5, 2.2), (2.7, 3.1), (4.6, 4.0)], [(.05, 0), (.5, -1.15), (1.6, -2.1), (2.8, -2.9), (4.7, -3.7)]]
    AR = [[(.02, 0), (.02, 1.5), (-.6, 3.0), (-1.9, 4.35), (-3.9, 5.0), (-6.5, 5.0)], [(.02, 0), (.04, -1.5), (-.6, -3.1), (-2.0, -4.5), (-4.0, -5.1), (-6.5, -5.0)], [(.02, 0), (.75, .85), (2.0, 1.45), (3.2, 2.1), (4.8, 2.5)], [(.02, 0), (.75, -.8), (2.0, -1.35), (3.3, -1.8), (4.8, -2.1)]]
    for k, q in enumerate(VE): tronco_vaso(g, D, q, gv, tv, onda, 1., veias, (1, -1, 1, -1, 1) if k in (0, 3) else (-1, 1, -1, 1, -1))
    for k, q in enumerate(AR): tronco_vaso(g, D, q, ga, .02 if not mal else .05, 2.6, .8, arts, (-1, 1, -1, 1, -1) if k in (0, 3) else (1, -1, 1, -1, 1))
    for ang, comp, ab in ((172, 2.6, -14), (194, 2.4, 16)): ramo(g, D + .2 * G([np.cos(np.radians(ang)), np.sin(np.radians(ang))]), ang, comp, ga * .55, .06, 2.4, ab, 0, arts)
    def junta(L, cort=1.):
        m = np.zeros_like(X, bool)
        for q, rr in L:
            k = np.linspace(0, len(q) - 1, min(len(q), 60)).astype(int); m |= T([tuple(p) for p in q[k]], [max(.010, float(x) * cort) for x in rr[k]], n=320)
        return m & (r < R - .10) & ~(np.hypot(X - M_[0], Y - M_[1]) < .75)
    mv, ma = junta(veias), junta(arts); s.peca('veno', mv, 1.9, .10, .08, linha=.55, nome='veias', tex=False); s.peca('arter', ma, 2.0, .06, .05, linha=.35, nome='arterias', tex=False)
    s.pinta(hachura=.16, lapis=.12, escalas=((.5, 1.0), (1.4, 2.0), (4, 5)), forca_oc=.4)
    if mal:
        # véu do edema por cima dos vasos na borda da papila e hemorragias em chama
        ve = np.exp(-((rd - a * .92) / .42) ** 2) * .50 * np.clip(.6 + 1.2 * s.ruido(.8, 2, 9) + .5, 0, 1); s.F.img = (s.F.img * (1 - ve[..., None]) + P.hexa('#F3BD97') * ve[..., None]).astype(np.float32)
        gg = np.random.default_rng(8)
        for ang, d0, c, l in ((28, 1.75, 1.0, .30), (74, 1.95, .85, .26), (138, 1.75, 1.2, .34), (166, 2.0, .8, .22), (-24, 1.9, .9, .26), (-76, 1.85, 1.1, .32), (-140, 1.8, 1.15, .32), (-168, 2.1, .7, .18), (4, 2.15, .75, .20), (112, 2.35, .65, .18)):
            for k in range(9):
                b = np.radians(ang + gg.uniform(-1, 1) * np.degrees(l * .55 / d0)); e = G([np.cos(b), np.sin(b)]); n = G([-e[1], e[0]]); z0 = d0 + gg.uniform(0, .30) * c; cc = c * gg.uniform(.45, .95); x, y = u * e[0] + v * e[1] - z0, u * n[0] + v * n[1]; tt = x / cc; w = .055 * np.sin(np.pi * np.clip(tt, 0, 1)) ** .6 * (1.2 - .7 * tt); m = P.sobe(w - np.abs(y + .02 * np.sin(x * 6 + k)), -.012, .022) * (tt > 0) * (tt < 1) * .88; s.F.img = (s.F.img * (1 - m[..., None]) + P.hexa('#A11D1A' if k % 3 else '#7E1214') * m[..., None]).astype(np.float32)
    s.salva('i181' + ('b' if mal else 'a'), papila=tuple(D), borda=tuple(D + G([-a * .93 * .94, -a * .34]) if not mal else D + G([-a * .93, -a * .30])), centro=tuple(D + G([-.05, 0])), macula=tuple(M_), veia=tuple(veias[0][0][62]), arteria=tuple(arts[0][0][62]), veiab=tuple(veias[[i for i, q in enumerate(veias) if q[1][0] == gv][1]][0][62]), hemo=tuple(D + 2.2 * G([np.cos(np.radians(138)), np.sin(np.radians(138))])), hemo2=tuple(D + 2.3 * G([np.cos(np.radians(-140)), np.sin(np.radians(-140))])))


if __name__ == '__main__':
    for n in sys.argv[1:]: s181(n.endswith('b'))
