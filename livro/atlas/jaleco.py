"""Jaleco do médico: molde em 3D sobre o corpo em repouso (tronco, saia e mangas numa malha só), caimento na pose pelo Blender,
gola, bolsos e botões, e o estetoscópio no pescoço. Medidas em milímetros."""
import os, sys, time
from palco import *
from instrumentos import peca_esteto, torno, curva
from scipy.spatial import ConvexHull, cKDTree

P.CORES.update({
    'jaleco': ['#FFFFFF', '#F3F6F8', '#D5DDE5', '#A3B0BD', '#6C7B8A'],
    'botao':  ['#FBFBF9', '#E4E6E6', '#BFC5C9', '#8D969D', '#5E676F'],
})
def ARQ(h): return os.path.join(FI, f'pano_jaleco_{int(h)}.npz')
BRACO = ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')
VERSAO = 5                                    # muda quando o caimento muda (refaz os guardados)
BARRA = 560.                                  # barra: um pouco acima do joelho
def frente(z): return np.interp(z, [560, 900, 1100, 1230, 1330, 1400, 1450], [60, 54, 48, 47, 53, 62, 70])   # meia abertura da frente: usado aberto


def _peso(p, nomes):
    w = np.zeros(len(p.v0))
    for i, n in enumerate(p.ossos):
        if n.split('.')[0].rstrip('123') in nomes: w += (p.wp * (p.wi == i)).sum(1)
    return w


def _anel(q, c, th):
    """raio do contorno convexo dos pontos q (no plano), visto do centro c, em cada ângulo"""
    h = q[ConvexHull(q).vertices] - c; h = np.vstack([h, h[:1]]); t = np.linspace(0, 1, 60, endpoint=False)[:, None]; e = np.vstack([a + (b - a) * t for a, b in zip(h[:-1], h[1:])]); a = np.arctan2(e[:, 0], -e[:, 1]); o = np.argsort(a); return np.interp(th, a[o], np.hypot(*e.T)[o], period=2 * np.pi)


def redes(D, org, h):
    """superfície D = 0 em quadrados regulares (surface nets): malha boa para simular tecido"""
    S = D < 0; m = tuple(n - 1 for n in D.shape); C = np.zeros(m); Q = np.zeros(m + (3,)); qs = []
    for ax in range(3):
        s0, s1 = [slice(None)] * 3, [slice(None)] * 3; s0[ax], s1[ax] = slice(0, -1), slice(1, None); a, b = D[tuple(s0)], D[tuple(s1)]; i = np.argwhere(S[tuple(s0)] != S[tuple(s1)]); k = tuple(i.T); t = a[k] / (a[k] - b[k]); x = i.astype(float); x[:, ax] += t; u, w = [q for q in range(3) if q != ax]; cs = []
        for du, dw in ((1, 1), (0, 1), (0, 0), (1, 0)):
            c = i.copy(); c[:, u] -= du; c[:, w] -= dw; ok = ((c >= 0) & (c < np.array(m))).all(1); np.add.at(C, tuple(c[ok].T), 1); np.add.at(Q, tuple(c[ok].T), x[ok]); cs.append((c, ok))
        ok = np.logical_and.reduce([o for _, o in cs]); q = np.stack([np.ravel_multi_index(tuple(c[ok].T), m) for c, _ in cs], 1); vira_ = S[tuple(s0)][k][ok] ^ (ax == 1); qs.append(np.where(vira_[:, None], q, q[:, ::-1]))
    q = np.vstack(qs); u, g = np.unique(q, return_inverse=True); g = g.reshape(-1, 4); V = Q.reshape(-1, 3)[u] / C.reshape(-1)[u][:, None] * h + np.asarray(org, float); alt = (np.arange(len(g)) % 2 == 0)[:, None]
    return V, np.vstack([np.where(alt, g[:, [0, 1, 2]], g[:, [0, 1, 3]]), np.where(alt, g[:, [0, 2, 3]], g[:, [1, 2, 3]])])


def eixo_braco(p, l):
    """linha do meio do braço, do ombro ao punho, e o raio em cada ponto"""
    s = 1 if l == 'L' else -1; v = p.v0.astype(float); b = _peso(p, BRACO) * (v[:, 0] * s > 0) > .6; pts, ra = [], []
    for o, n in (('braco', 9), ('antebraco', 9)):
        i = p.ix[f'{o}.{l}']; h, t = p.cab[i], p.cau[i]; L = np.linalg.norm(t - h); d = (t - h) / L; q = v[b] - h; a = q @ d / L; R = np.linalg.norm(q - (q @ d)[:, None] * d, axis=1)
        for f in np.linspace(.30 if o == 'braco' else .12, .97, n):
            k = (np.abs(a - f) * L < 7) & (R < 90)
            if k.sum() > 8: c = .5 * (v[b][k].min(0) + v[b][k].max(0)); c = c + ((h + d * f * L - c) @ d) * d; pts.append(c); ra.append(np.linalg.norm(v[b][k] - c - ((v[b][k] - c) @ d)[:, None] * d, axis=1).max())
    i = p.ix[f'antebraco.{l}']; d = p.eixo(f'antebraco.{l}'); pts = pts + [pts[-1] + d * 60]; ra = ra + [ra[-1]]; return G(pts), G(ra)


def molde(h=8.):
    """malha do jaleco em repouso"""
    p = medico(2); v = p.v0.astype(float); br = _peso(p, BRACO); tr = v[(br < .5) & (v[:, 2] > 480) & (v[:, 2] < 1500)]; yc = 14.; th = np.linspace(-np.pi, np.pi, 181)[:-1]; zs = np.arange(BARRA - 40, 1486, h); R = np.zeros((len(zs), len(th)))
    for i, z in enumerate(zs):
        if z > 880: R[i] = _anel(tr[np.abs(tr[:, 2] - z) < 7][:, :2], G([0, yc]), th)
    ease = np.interp(zs, [880, 1000, 1120, 1260, 1340, 1420, 1480], [20, 18, 17, 17, 12, 10, 9]); R = R + ease[:, None]
    for i in range(len(zs) - 2, -1, -1):     # do peito para baixo o pano cai reto: só afina de leve na cintura e abre um pouco na barra
        if zs[i] < 1262: R[i] = np.maximum(R[i], R[i + 1] - .10 * h) if zs[i] > 896 else R[i + 1] + .075 * h * (.6 + .4 * np.abs(np.sin(th)))
    k = np.exp(-(np.arange(-4, 5) / 2.) ** 2); k /= k.sum(); R = np.stack([np.convolve(np.r_[r[-4:], r, r[:4]], k, 'valid') for r in R]); R = np.stack([np.convolve(np.r_[[c[0]] * 4, c, [c[-1]] * 4], k, 'valid') for c in R.T], 1)
    xs, ys = np.arange(-468, 469, h), np.arange(-250, 231, h); X, Y, Z = np.meshgrid(xs, ys, zs, indexing='ij'); rho, an = np.hypot(X, Y - yc), np.arctan2(X, -(Y - yc))
    from scipy.interpolate import RegularGridInterpolator
    T_ = RegularGridInterpolator((zs, np.r_[th, np.pi]), np.hstack([R, R[:, :1]])); D = rho - T_(np.stack([Z, np.clip(an, -np.pi, np.pi)], -1).reshape(-1, 3)[:, :2]).reshape(X.shape) if False else rho - T_(np.stack([Z.ravel(), an.ravel()], -1)).reshape(X.shape)
    # ombros e braços: distância verdadeira à pele
    q = np.stack([X, Y, Z], -1).reshape(-1, 3); perto = (q[:, 2] > 850) & ((q[:, 2] > 1250) | (np.abs(q[:, 0]) > 150)); no = normais(v, p.f); d, j = cKDTree(v).query(q[perto], k=1, workers=4, distance_upper_bound=60.); ok = np.isfinite(d); s = np.full(len(d), 60.); w = q[perto][ok] - v[j[ok]]; s[ok] = d[ok] * np.sign((w * no[j[ok]]).sum(1)); B = np.full(len(q), 60.); B[perto] = s; B = B.reshape(X.shape) - np.interp(Z, [860, 1250, 1400, 1470], [9, 11, 11, 8]); M = np.full(X.shape, 400.); cortes = {}
    for l in 'LR':
        e, ra = eixo_braco(p, l); n = len(e); f = np.linspace(0, 1, n); r = np.clip(ra + np.interp(f, [0, .5, .9, 1], [9, 11, 12, 12]), np.interp(f, [0, .5, .9, 1], [60, 55, 45, 44]), np.interp(f, [0, .5, .9, 1], [68, 64, 50, 49])); r = np.convolve(np.r_[r[0], r[0], r, r[-1], r[-1]], np.ones(5) / 5, 'valid'); cortes[l] = (e, r); m = np.full(len(q), 400.); lado = q[:, 0] * (1 if l == 'L' else -1) > 60; Q = q[lado]; best = np.full(len(Q), 400.)
        for a, b, ra_, rb in zip(e[:-1], e[1:], r[:-1], r[1:]): t = np.clip((Q - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); best = np.minimum(best, np.linalg.norm(Q - a - t[:, None] * (b - a), axis=1) - ra_ - t * (rb - ra_))
        m[lado] = best; M = np.minimum(M, m.reshape(X.shape))
    def une(a, b, k): t = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - t) + a * t - k * t * (1 - t)
    D = une(une(D, B, 14.), M, 26.); V, F = redes(D, (xs[0], ys[0], zs[0]), h); V = alisa_l(V, F, 6, lam=.5)
    # aberturas, uma de cada vez para os cantos ficarem retos: barra, punhos, nuca e frente
    def tira(V, F, campo): V, F, _ = corta(V, F, campo(V)); return maior(V, F)
    V, F = tira(V, F, lambda V: V[:, 2] - BARRA)
    for l, sg in (('L', 1), ('R', -1)): i = p.ix[f'antebraco.{l}']; d_ = p.eixo(f'antebraco.{l}'); fim = p.cau[i] - d_ * 2; V, F = tira(V, F, lambda V: np.where((V[:, 0] * sg > 250) & (V[:, 2] < 1040), (fim - V) @ d_, 99.))
    V, F = tira(V, F, lambda V: np.interp(V[:, 1], [-60, 0, 50], [1452, 1450, 1464]) - V[:, 2]); V, F = tira(V, F, lambda V: np.abs(V[:, 0]) - frente(V[:, 2]) + 400 * P.sobe(V[:, 1], -40, 6)); V = alisa_borda(V, F, 10).astype(float)
    # distância até a beira (frente e gola) e até o punho: guiam lapela, costuras e botões
    e = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c == 1]); x, y, z = V.T; B_ = V[bd]; pu = np.abs(B_[:, 0]) > 250; be = (B_[:, 2] > BARRA + 2) & ~pu; dist = np.full(len(V), 999.); dp = cKDTree(B_[pu]).query(V, k=1)[0]
    for sg in (1, -1): k = x * sg >= 0; dist[k] = cKDTree(B_[be & (B_[:, 0] * sg > -12)]).query(V[k], k=1)[0]
    dist = alisa_l(dist[:, None], F, 3)[:, 0]
    # pesos: seguem a pele mais próxima; a saia segue só a bacia
    wd = np.zeros((len(p.v0), len(p.ossos)), np.float32); np.add.at(wd, (np.arange(len(p.v0))[:, None].repeat(p.wi.shape[1], 1), p.wi), p.wp); tb = br > .5; ehb = M_em(V, cortes); W = np.zeros((len(V), len(p.ossos)))
    for k_, alvo in ((ehb, tb), (~ehb, ~tb)): d, j = cKDTree(v[alvo]).query(V[k_], k=8); a = 1 / (d + 4); a /= a.sum(1, keepdims=True); W[k_] = (wd[alvo][j] * a[..., None]).sum(1)
    sa = P.sobe(955 - V[:, 2], 0, 90) * ~ehb; W *= 1 - sa[:, None]; W[:, p.ix['pelve']] += sa; W = alisa_l(W, F, 14, lam=.6); o = np.argsort(-W, 1)[:, :6]; wp = np.take_along_axis(W, o, 1); wp = wp / wp.sum(1, keepdims=True)
    print('jaleco', V.shape, F.shape, V.min(0).round(), V.max(0).round()); np.savez_compressed(ARQ(h), v=V.astype(np.float32), f=F, wi=o.astype(np.uint8), wp=wp.astype(np.float32), d=dist.astype(np.float32), dp=dp.astype(np.float32), manga=ehb); return V, F


def M_em(V, cortes):
    """vértices da manga: mais perto do eixo do braço que do tronco"""
    r = np.zeros(len(V), bool)
    for l, (e, ra) in cortes.items():
        s = 1 if l == 'L' else -1
        for a, b, x, y in zip(e[:-1], e[1:], ra[:-1], ra[1:]): t = np.clip((V - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); r |= (np.linalg.norm(V - a - t[:, None] * (b - a), axis=1) < x + t * (y - x) + 9) & (V[:, 0] * s > 172)
    return r


def maior(v, f):
    from scipy.sparse.csgraph import connected_components
    A = coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v),) * 2); lab = connected_components(A, False)[1]; k = lab == np.argmax(np.bincount(lab)); return parte_v(v, f, k)


def parte_v(v, f, k): u, g = parte(v, f, k); return v[u], g


# ------------------------------------------------------------ pijama azul por baixo: camisa com decote em V e calça reta
def _sdf_corpo(p, xs, ys, zs, perto):
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing='ij'); q = np.stack([X, Y, Z], -1).reshape(-1, 3); m = perto(q); v = p.v0.astype(float); no = normais(v, p.f); d, j = cKDTree(v).query(q[m], k=1, workers=4, distance_upper_bound=60.); ok = np.isfinite(d); s = np.full(len(d), 60.); w = q[m][ok] - v[j[ok]]; s[ok] = d[ok] * np.sign((w * no[j[ok]]).sum(1)); B = np.full(len(q), 60.); B[m] = s; return X, Y, Z, q, B.reshape(X.shape)


def volta(p, y, wi, wp):
    """desfaz a pose: posição em repouso que, levada pelos pesos, cai em y"""
    A, b = p._fk(); M = np.einsum('nj,njab->nab', wp, A[wi]); t = np.einsum('nj,nja->na', wp, b[wi]); return np.linalg.solve(M, (y - t)[..., None])[..., 0]


# ------------------------------------------------------------ dobras de costureiro: onde o pano sempre quebra (cotovelo, axila, punho, joelho)
def _tubo(P_, a, frente_=(0, -1, 0)):
    """coordenadas de quem anda pela manga: u (mm desde o começo da linha do meio) e ang (0 = lado de dentro da dobra)"""
    c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; best = np.full(len(a), 1e9); u = np.zeros(len(a)); ang = np.zeros(len(a))
    for i in range(len(P_) - 1):
        d = P_[i + 1] - P_[i]; L = np.linalg.norm(d); d = d / L; q = a - P_[i]; t = np.clip(q @ d, 0 if i else -1e3, L if i < len(P_) - 2 else 1e3); w = q - t[:, None] * d; R = np.linalg.norm(w, axis=1); k = R < best; r0 = G(frente_, float); r0 = r0 - (r0 @ d) * d; r0 /= np.linalg.norm(r0); r1 = np.cross(d, r0); best[k] = R[k]; u[k] = c[i] + t[k]; ang[k] = np.arctan2(w[k] @ r1, w[k] @ r0)
    return u, ang


def _vinco(x, y, x0, y0, x1, y1, fundo, larg, curva=0., volta_=None):
    """uma dobra de (x0, y0) a (x1, y1): crista de um lado, vale do outro, mais funda no começo"""
    if volta_ is not None: m = .5 * (y0 + y1); y = m + (y - m + .5 * volta_) % volta_ - .5 * volta_
    dx, dy = x1 - x0, y1 - y0; L = np.hypot(dx, dy); t = ((x - x0) * dx + (y - y0) * dy) / L ** 2; tt = np.clip(t, 0, 1); s = ((x - x0) * dy - (y - y0) * dx) / L - curva * np.sin(np.pi * tt); fim = np.exp(-(np.maximum(np.maximum(-t, t - 1), 0) * L / (1.1 * larg)) ** 2)
    pe = (np.sin(np.pi * np.clip(tt * .86 + .10, 0, 1)) ** .7) * (1.15 - .45 * tt) * fim; w = larg * (1.12 - .24 * tt); return fundo * pe * (np.exp(-(s / w) ** 2) - .80 * np.exp(-((s - 1.32 * w) / (.78 * w)) ** 2))


def subdivide(V, F, *at):
    """cada triângulo vira quatro, para a dobra caber no pano"""
    e = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, inv = np.unique(e, axis=0, return_inverse=True); inv = np.ravel(inv); n, m = len(V), len(F); ab, bc, ca = n + inv[:m], n + inv[m:2 * m], n + inv[2 * m:]; g = np.vstack([np.c_[F[:, 0], ab, ca], np.c_[F[:, 1], bc, ab], np.c_[F[:, 2], ca, bc], np.c_[ab, bc, ca]]); meio = lambda x: np.concatenate([x, .5 * (x[u[:, 0]] + x[u[:, 1]])]); return (meio(V), g) + tuple(meio(x) for x in at)


def vincos_jaleco(a, manga, forte=1.):
    """altura das dobras (mm) em cada ponto do jaleco, em repouso"""
    p = medico(2); h = np.zeros(len(a)); x, y, z = a.T; R = 56.; rad = np.pi / 180
    for l, s, seed in (('L', 1, 4), ('R', -1, 9)):
        g = np.random.default_rng(seed); P_, _ = eixo_braco(p, l); k = np.nonzero((x * s > 150) & (z < 1400) & (manga > .02))[0]; u, an = _tubo(P_, a[k]); an = an * s; ce = P_[np.argmin(np.linalg.norm(P_ - p.cau[p.ix[f'braco.{l}']], axis=1))]; ue = _tubo(P_, ce[None])[0][0]; uf = _tubo(P_, p.cau[p.ix[f'antebraco.{l}']][None])[0][0]; j = lambda q: q + g.normal(0, 5)
        D = [(-6, 0, -74, 118, 5.2, 9, 8), (4, -8, -44, -128, 5.0, 9, -8), (12, 6, 26, 136, 5.4, 9, 6), (22, -6, 74, -122, 4.8, 9, 8), (46, 20, 92, 128, 4.2, 9, -8), (66, -60, 112, 70, 4.2, 9, 8), (104, 96, 142, -44, 4.0, 8, -8), (136, -84, 170, 58, 3.6, 8, 6), (168, 110, 192, -20, 3.2, 7, -6), (-128, -138, -70, -18, 4.4, 10, 10), (-108, 150, -36, 52, 4.4, 10, -10), (-176, -150, -120, -40, 4.4, 10, 8), (-24, 176, -12, 84, 3.4, 9, 6)]
        w = P.sobe(manga[k], .15, .75) * P.sobe(u, ue - 215, ue - 165) * (1 - P.sobe(u, uf - 46, uf - 32))
        for u0, a0, u1, a1, f_, lg, cv in D: h[k] += w * _vinco(u, an * R, ue + j(u0), j(a0) * rad * R, ue + j(u1), j(a1) * rad * R, f_, lg, cv, 2 * np.pi * R)
        tr = (np.abs(x) < 215) & (x * s > 0) & (z > 900) & (manga < .5)
        for fr, x0, z0, x1, z1, f_, lg, cv in ([(1, 184, 1158, 112, 1096, 3.4, 10, 8), (1, 182, 1132, 122, 1030, 3.0, 10, 7)] if s > 0 else []) + [q for q in ((1, 186, 1206, 104, 1168, 3.8, 10, 8), (1, 184, 1180, 112, 1108, 3.6, 10, 8), (1, 180, 1150, 128, 1040, 3.0, 10, 6), (-1, 184, 1214, 92, 1196, 4.0, 11, -9), (-1, 186, 1188, 96, 1140, 4.0, 11, -8), (-1, 182, 1156, 112, 1062, 3.2, 11, -8)) if s < 0 or q[0] < 0]:
            m = tr & ((y < 8) if fr > 0 else (y >= 8)); h[m] += (P.sobe(np.abs(y[m] - 8), 0, 30) * (1 - P.sobe(np.abs(x[m]), 176, 204))) * _vinco(x[m] * s, z[m], x0, z0, x1, z1, f_, lg, cv)
    return h * forte


def _guarda_pano(p, nome, V, F, alvo, pose=None, **k):
    """pesos da pele mais próxima, caimento (em repouso ou na pose dada), e guarda"""
    v = p.v0.astype(float); wd = np.zeros((len(v), len(p.ossos)), np.float32); np.add.at(wd, (np.arange(len(v))[:, None].repeat(p.wi.shape[1], 1), p.wi), p.wp); d, j = cKDTree(v[alvo]).query(V, k=8); a = 1 / (d + 4); a /= a.sum(1, keepdims=True); W = alisa_l((wd[alvo][j] * a[..., None]).sum(1), F, 10, lam=.6); o = np.argsort(-W, 1)[:, :6]; wp = np.take_along_axis(W, o, 1); wp /= wp.sum(1, keepdims=True); pose and pose(p); wi, wp_ = o.astype(np.uint8), wp.astype(np.float32); y = alisa_borda(alisa_l(cai(p, p.leva(V, wi, wp_).astype(float), F, V, **k), F, 2, lam=.5), F, 10); y = volta(p, y.astype(float), wi, wp_); np.savez_compressed(os.path.join(FI, f'pano_{nome}.npz'), v=y, a=V.astype(np.float32), f=F, wi=o.astype(np.uint8), wp=wp.astype(np.float32)); print(nome, V.shape)


def molde_calca(h=9.):
    p = medico(2); v = p.v0.astype(float); zs = np.arange(50, 1020, h); xs = np.arange(-300, 301, h); X, Y, Z, q, B = _sdf_corpo(p, xs, np.arange(-190, 200, h), zs, lambda q: q[:, 2] > 690); B = B - 11.; M = np.full(X.shape, 400.)
    for l, sg in (('L', 1), ('R', -1)):
        P_, ra = [], []
        for z in np.arange(60, 880, 20.): k = (np.abs(v[:, 2] - z) < 6) & (v[:, 0] * sg > 2) & (_peso(p, BRACO) < .4); u = v[k]; c = .5 * (u.min(0) + u.max(0)); c[2] = z; P_.append(c); ra.append(np.hypot(*(u - c)[:, :2].T).max())
        P_, ra = G(P_), G(ra); zz = P_[:, 2]; r = np.maximum(np.minimum(ra + 9, 118), np.interp(zz, [60, 300, 520, 800], [74, 82, 92, 104])); r = np.where(zz < 120, np.interp(zz, [60, 120], [74, 76]), r); r = np.convolve(np.r_[[r[0]] * 2, r, [r[-1]] * 2], np.ones(5) / 5, 'valid'); lado = q[:, 0] * sg > -40; Q = q[lado]; b = np.full(len(Q), 400.)
        for a, c, ra_, rb in zip(P_[:-1], P_[1:], r[:-1], r[1:]): t = np.clip((Q - a) @ (c - a) / ((c - a) @ (c - a)), 0, 1); w = Q - a - t[:, None] * (c - a); b = np.minimum(b, np.linalg.norm(w, axis=1) - ra_ - t * (rb - ra_))
        m = np.full(len(q), 400.); m[lado] = b; M = np.minimum(M, m.reshape(X.shape))
    t = np.clip(.5 + .5 * (M - B) / 22., 0, 1); D = M * (1 - t) + B * t - 22. * t * (1 - t); V, F = redes(D, (xs[0], -190, zs[0]), h); V = alisa_l(V, F, 5, lam=.5)
    for c in (lambda V: V[:, 2] - 66, lambda V: 1000 - V[:, 2]): V, F, _ = corta(V, F, c(V)); V, F = maior(V, F)
    from elenco import em_pe
    _guarda_pano(p, 'calca_medico', V, F, (_peso(p, BRACO) < .4) & (v[:, 2] < 1100), pose=lambda p: em_pe(p, (0, 0), (0, -1)), quadros=22, dobra=.8, sobra=P.sobe(700 - V[:, 2], 0, 420), sobra_max=.07, sobra_min=.015, pino=P.sobe(V[:, 2], 930, 985))


def molde_camisa(h=9.):
    p = medico(2); v = p.v0.astype(float); br = _peso(p, BRACO); tr = v[(br < .5) & (v[:, 2] > 780) & (v[:, 2] < 1500)]; yc = 14.; th = np.linspace(-np.pi, np.pi, 181)[:-1]; zs = np.arange(820, 1486, h); R = np.stack([_anel(tr[np.abs(tr[:, 2] - z) < 7][:, :2], G([0, yc]), th) for z in zs]) + np.interp(zs, [820, 1100, 1300, 1480], [14, 12, 9, 7])[:, None]
    for i in range(len(zs) - 2, -1, -1):
        if zs[i] < 1262: R[i] = np.maximum(R[i], R[i + 1] - .07 * h)
    from scipy.interpolate import RegularGridInterpolator
    xs = np.arange(-260, 261, h); X, Y, Z, q, B = _sdf_corpo(p, xs, np.arange(-220, 200, h), zs, lambda q: q[:, 2] > 1230); T_ = RegularGridInterpolator((zs, np.r_[th, np.pi]), np.hstack([R, R[:, :1]])); A_ = np.hypot(X, Y - yc) - T_(np.stack([Z.ravel(), np.arctan2(X, -(Y - yc)).ravel()], -1)).reshape(X.shape); B = B - 7.; t = np.clip(.5 + .5 * (A_ - B) / 14., 0, 1); V, F = redes(A_ * (1 - t) + B * t - 14. * t * (1 - t), (xs[0], -220, zs[0]), h); V = alisa_l(V, F, 5, lam=.5)
    def gola(V): x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; g = (x - 3 - .62 * (z - 1318)) / 1.177 + 400 * P.sobe(y, -42, 0); return np.minimum(g, np.interp(y, [-60, 0, 60], [1446, 1444, 1452]) - z)
    for c in (lambda V: V[:, 2] - 846, gola, lambda V: 176 - np.abs(V[:, 0])): V, F, _ = corta(V, F, c(V)); V, F = maior(V, F)
    _guarda_pano(p, 'camisa_medico', V, F, (br < .4) & (v[:, 2] > 700), quadros=22, dobra=.8, folga=3.5, sobra=np.ones(len(V)), sobra_max=.030, pino=P.sobe(V[:, 2], 1330, 1400))


# ------------------------------------------------------------ na pose
_J = {}
def pano(h=8):
    if h not in _J: d = np.load(ARQ(h)); _J[h] = {k: d[k] for k in d.files}; _J[h]['v'] = _J[h]['v'].astype(float)
    return _J[h]


def manga_tubo(l, de=.0, h=8., n=46):
    """só a manga, para as cenas em que aparece apenas o braço do médico: tubo fechado do braço (fração 'de') ao punho"""
    ch = (l, round(de, 3), h)
    if ch in _J: return _J[ch]
    p = medico(2); v = p.v0.astype(float); P_, ra = eixo_braco(p, l); i, k = p.ix[f'braco.{l}'], p.ix[f'antebraco.{l}']; o, co = p.cab[i], p.cau[i]; e = (co - o) / np.linalg.norm(co - o); L = np.linalg.norm(co - o); f0 = (P_[0] - o) @ e / L
    if de < f0: m = max(2, int((f0 - de) * L / 25)); q = [P_[0] - e * L * (f0 - g) for g in np.linspace(de, f0, m, endpoint=False)]; P_ = np.vstack([q, P_]); ra = np.r_[[max(ra[0], 60.)] * m, ra]
    c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; fim = p.cau[k] - p.eixo(f'antebraco.{l}') * 2; u1 = _tubo(P_, fim[None])[0][0]; fr = (P_ - o) @ e / L; u0 = float(np.interp(de, fr[:int(np.argmax(fr)) + 1], c[:int(np.argmax(fr)) + 1])) if de > fr[0] else 0.; u = np.linspace(u0, u1, max(6, int((u1 - u0) / h))); ker = np.exp(-(np.arange(-6, 7) / 3.) ** 2); ker /= ker.sum()
    suav = lambda x: np.convolve(np.r_[2 * x[0] - x[6:0:-1], x, 2 * x[-1] - x[-2:-8:-1]], ker, 'valid'); C = np.stack([suav(np.interp(u, c, P_[:, j])) for j in range(3)], 1); rr = suav(np.maximum(np.interp(u, c, ra) + 8, np.interp(u1 - u, [0, 60, 130, 260, 420, 560], [41, 45, 51, 57, 63, 72]))); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); a0 = np.cross(T[0], [0, -1., 0]); a0 /= np.linalg.norm(a0); V = []; th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    for j in range(len(u)): a0 = a0 - (a0 @ T[j]) * T[j]; a0 /= np.linalg.norm(a0); b0 = np.cross(T[j], a0); V.append(C[j] + rr[j] * (np.cos(th)[:, None] * a0 + np.sin(th)[:, None] * b0))
    V = np.vstack(V); F = []
    for j in range(len(u) - 1):
        for q in range(n): a, b, d, g = j * n + q, j * n + (q + 1) % n, (j + 1) * n + q, (j + 1) * n + (q + 1) % n; F += [(a, b, g), (a, g, d)] if (j + q) % 2 else [(a, b, d), (b, g, d)]
    F = np.array(F); nv = normais(V, F); F = F if ((V - np.repeat(C, n, 0)) * nv).sum() > 0 else F[:, ::-1]; br = _peso(p, BRACO) * (v[:, 0] * (1 if l == 'L' else -1) > 0) > .5; wd = np.zeros((len(v), len(p.ossos)), np.float32); np.add.at(wd, (np.arange(len(v))[:, None].repeat(p.wi.shape[1], 1), p.wi), p.wp); d, j = cKDTree(v[br]).query(V, k=8); a = 1 / (d + 4); a /= a.sum(1, keepdims=True); W = alisa_l((wd[br][j] * a[..., None]).sum(1), F, 10, lam=.6); o_ = np.argsort(-W, 1)[:, :6]; wp = np.take_along_axis(W, o_, 1); wp /= wp.sum(1, keepdims=True); up = np.repeat(u, n)
    _J[ch] = dict(v=V, f=F, wi=o_.astype(np.uint8), wp=wp.astype(np.float32), d=np.full(len(V), 999.), dp=u1 - up, manga=np.ones(len(V), bool), topo=up - u0); return _J[ch]


def corpo_leve(sexo='male', razao=.13):
    """corpo com menos triângulos, só para o tecido bater nele (feito uma vez e guardado)"""
    arq = os.path.join(FI, f'corpo_leve_{sexo}.npz')
    if not os.path.exists(arq):
        import bpy; p = medico(2) if sexo == 'male' else mulher(2); bpy.ops.wm.read_factory_settings(use_empty=True); m = bpy.data.meshes.new('c'); m.from_pydata((p.v0 / 1000.).tolist(), [], p.f.tolist()); o = bpy.data.objects.new('c', m); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = razao
        e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', v); v = v.reshape(-1, 3) * 1000.; e.calc_loop_triangles(); f = np.empty(len(e.loop_triangles) * 3, np.int32); e.loop_triangles.foreach_get('vertices', f); j = cKDTree(p.v0).query(v, k=1)[1]; np.savez_compressed(arq, v=v, f=f.reshape(-1, 3), wi=p.wi[j], wp=p.wp[j]); print('corpo leve', v.shape)
    return np.load(arq)


def _peso_de(p, q, nomes): return sum((q['wp'] * (q['wi'] == i)).sum(1) for i, n in enumerate(p.ossos) if n.split('.')[0].rstrip('123') in nomes)


def _enxuga(v, f, razao):
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); m = bpy.data.meshes.new('c'); m.from_pydata((v / 1000.).tolist(), [], f.tolist()); o = bpy.data.objects.new('c', m); bpy.context.scene.collection.objects.link(o); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = razao
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', r); e.calc_loop_triangles(); g = np.empty(len(e.loop_triangles) * 3, np.int32); e.loop_triangles.foreach_get('vertices', g); return r.reshape(-1, 3) * 1000., g.reshape(-1, 3)


VERSAO_APOIO = 2
def _v_apoio(arq): d = np.load(arq); return int(d['versao']) if 'versao' in d.files else 1


def apoio_medico():
    """onde o jaleco encosta: corpo leve do quadril para cima, calça do pijama dali para baixo"""
    arq = os.path.join(FI, 'apoio_medico.npz'); c = os.path.join(FI, 'pano_calca_medico.npz')
    if not os.path.exists(arq) or os.path.getmtime(arq) < max(os.path.getmtime(c), os.path.getmtime(__file__) if VERSAO_APOIO > _v_apoio(arq) else 0):
        q = dict(corpo_leve('male')); x_ = q['v'].astype(float); br = _peso_de(medico(2), q, BRACO); q['v'] = x_ + normais(x_, q['f']) * (8. * P.sobe(x_[:, 2], 840, 900) * (1 - P.sobe(x_[:, 2], 1385, 1440)) * (1 - br))[:, None]      # a camisa por baixo também ocupa lugar
        u, g = parte(q['v'].astype(float), q['f'], q['v'][:, 2] > 905); k = np.load(c); v, f = _enxuga(k['v'], k['f'], .22); j = cKDTree(k['v']).query(v, k=1)[1]; n = max(q['wi'].shape[1], k['wi'].shape[1]); ch = lambda x: np.pad(x, ((0, 0), (0, n - x.shape[1]))); np.savez_compressed(arq, v=np.vstack([q['v'][u], v]), f=np.vstack([g, f + len(u)]), wi=np.vstack([ch(q['wi'][u]), ch(k['wi'][j])]), wp=np.vstack([ch(q['wp'][u]), ch(k['wp'][j])]), versao=VERSAO_APOIO); print('apoio', len(u), len(v))
    return np.load(arq)


def cai(p, y, f, a, quadros=26, peso=1., dobra=.55, estica=22., prende=None, folga=7., passos=5, sobra=None, sobra_max=.075, sobra_min=.012, pino=None, apoio=None):
    """solta o tecido na pose: gravidade, atrito e dobras, com o corpo parado como apoio. a: posição em repouso (diz onde prender)"""
    import bpy; t0 = time.time(); q = corpo_leve(p.sexo) if apoio is None else apoio; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.gravity = (0, 0, -9.8 * peso); s.frame_start, s.frame_end = 1, quadros; meio = y.mean(0)
    def poe(nm, v, f): m = bpy.data.meshes.new(nm); m.from_pydata(((v - meio) / 1000.).tolist(), [], f.tolist()); m.update(); o = bpy.data.objects.new(nm, m); s.collection.objects.link(o); return o
    v = p.leva(q['v'], q['wi'], q['wp']); mao_ = sum((q['wp'] * (q['wi'] == i)).sum(1) for i, n in enumerate(p.ossos) if n.split('.')[0].rstrip('123') in ('mao',) + BRACO[3:]); deste = np.ones(len(v), bool) if prende is None else sum((q['wp'] * (q['wi'] == i)).sum(1) for i, n in enumerate(p.ossos) if n in (f'braco.{prende[0]}', f'antebraco.{prende[0]}', f'mao.{prende[0]}')) > .5     # só a manga: o resto do corpo não atrapalha
    u, g = parte(v.astype(float), q['f'], (q['v'][:, 2] > 430) & (q['v'][:, 2] < 1530) & (mao_ < .5) & deste); c = poe('corpo', v[u].astype(float), g); c.modifiers.new('c', 'COLLISION'); k = c.collision; k.thickness_outer = folga / 1000; k.thickness_inner = .02; k.cloth_friction = 14.; k.damping = .5
    o = poe('pano', y, f); m = o.modifiers.new('p', 'CLOTH'); q_ = m.settings; q_.quality = passos; q_.mass = .22; q_.air_damping = 4.; q_.tension_stiffness = q_.compression_stiffness = estica; q_.shear_stiffness = estica * .4; q_.bending_stiffness = dobra; q_.tension_damping = q_.compression_damping = 14.; q_.shear_damping = 8.; q_.bending_damping = 1.; w = m.collision_settings; w.distance_min = .0025; w.collision_quality = 3; m.point_cache.frame_end = quadros
    if True:   # a gola (ou a boca de cima, se for só a manga) fica no lugar
        z, ax = a[:, 2], np.abs(a[:, 0]); vg = o.vertex_groups.new(name='pino')
        if prende is None: gola = np.clip(1 - (np.hypot(ax, (a[:, 1] - 10) * .9) - 78) / 48, 0, 1) * P.sobe(z, 1385, 1425)
        else: l, de = prende; i = p.ix[f'braco.{l}']; h_, e_ = p.cab[i], p.cau[i]; L = np.linalg.norm(e_ - h_); t_ = (a - h_) @ (e_ - h_) / L; gola = np.clip(1 - (t_ - np.percentile(t_, 3)) / 60, 0, 1)
        if pino is not None: gola = pino
        if sobra is not None:
            v2 = o.vertex_groups.new(name='sobra')
            for n in range(1, 11):
                i = np.nonzero(np.round(sobra * 10) == n)[0]
                if len(i): v2.add(i.tolist(), n / 10, 'REPLACE')
            q_.vertex_group_shrink = 'sobra'; q_.shrink_min = -sobra_min; q_.shrink_max = -sobra_max
        for n in range(1, 11):
            i = np.nonzero(np.round(gola * 10) == n)[0]
            if len(i): vg.add(i.tolist(), n / 10, 'REPLACE')
        q_.vertex_group_mass = 'pino'; q_.pin_stiffness = 1.
    for i in range(1, quadros + 1): s.frame_set(i)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', r); print('caimento', len(y), 'pontos', round(time.time() - t0, 1), 's', flush=True); return r.reshape(-1, 3).astype(np.float64) * 1000. + meio


# ------------------------------------------------------------ gola, lapela, bolsos, botões
def _amostra(V, val, y, k=3):
    d, j = cKDTree(V).query(y, k=k); w = 1 / (d + .05); w /= w.sum(1, keepdims=True); return (val[j] * (w if val.ndim == 1 else w[..., None])).sum(1)


def _lapela(a, d):
    """recorte da lapela: abre da altura do primeiro botão até a ponta, com o recorte embaixo da gola"""
    z = a[:, 2]; topo = np.where(d <= 33, 1396 - d, 1363 - .50 * (d - 33)); return np.minimum.reduce([topo - z, np.interp(z, [1196, 1225, 1290, 1343, 1366], [-2, 15, 46, 63, 66]) - d, (40 - a[:, 1])])


def _gola(a, d): return np.minimum(a[:, 2] - np.where(d <= 33, 1396 - d, 1363 + 1.05 * (d - 33)), np.interp(a[:, 1], [-60, 60], [51, 45]) - d)


BOLSOS = ((1, 60, 140, 1172, 1262), (1, 26, 158, 716, 886), (-1, 26, 158, 716, 886))      # lado, distância da beira (de, até), altura (de, até)
def _bolso(a, d, b):
    s, d0, d1, z0, z1 = b; q = np.stack([np.abs(d - .5 * (d0 + d1)) - .5 * (d1 - d0) + 10, np.abs(a[:, 2] - .5 * (z0 + z1)) - .5 * (z1 - z0) + 10], 1); r = np.where(a[:, 2] > .5 * (z0 + z1), 1., 10.)
    f = 10 - (np.hypot(np.maximum(q[:, 0], 0), np.maximum(q[:, 1], 0)) + np.minimum(q.max(1), 0)); f = np.where(a[:, 2] > z1 - 14, np.minimum(-q[:, 0] + 10, z1 - a[:, 2]), f); return np.where((a[:, 0] * s > 0) & (a[:, 1] < 95), f, -50.)


def remendo(V, F, N, a, d, s, sobe, liso=6):
    """pedaço do pano recortado em s > 0, alisado e levantado 'sobe(d)' mm: vira gola, lapela ou bolso por cima do jaleco"""
    y, g, _ = corta(V, F, s); a_, d_, n_ = _amostra(V, a, y), _amostra(V, d, y), _amostra(V, N, y); n_ /= np.linalg.norm(n_, axis=1, keepdims=True); e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c == 1]); liso_ = alisa_l(y, g, liso, prende=bd); dz = ((liso_ - y) * n_).sum(1, keepdims=True); w = y + n_ * (np.maximum(dz, -1.5) + sobe(d_)[:, None]); return alisa_borda(w, g, 6).astype(float), g, a_


def costura(H=1.):
    """pespontos pintados: barra, punho, beira da frente, pala e prega das costas, cava, bainha dos bolsos e casas dos botões"""
    p = medico(2); fim = {s: p.cau[p.ix[f'antebraco.{l}']] - p.eixo(f'antebraco.{l}') * 2 for l, s in (('L', 1), ('R', -1))}; ei = {s: p.eixo(f'antebraco.{l}') for l, s in (('L', 1), ('R', -1))}; om = {s: (p.cab[p.ix[f'braco.{l}']], p.eixo(f'braco.{l}')) for l, s in (('L', 1), ('R', -1))}
    def f(C, T, A, sk, mm=1.):
        X, Y, Z = A[..., 0], A[..., 1], A[..., 2] - 5000; M = A[..., 2] > 3000
        if not M.any(): return C
        m_ = M.astype(np.float32); bl = lambda r: P.borra(T.astype(np.float32) * m_, r / mm) / np.maximum(P.borra(m_, r / mm), 1e-3); g0, g1 = bl(1.6), bl(15.); dt = g0 - g1; T_ = np.clip(.80 + .95 * (g1 - .80) + 2.8 * dt, .30, 1); k_ = m_[..., None]; vale = (P.sobe(-dt, .035, .13) * .42 * m_)[..., None]; C = C * (1 - k_) + P.paleta(T_.astype(np.float32), 'jaleco') * k_; C = C * (1 - vale) + C * P.hexa('#7C92A8') * vale
        if os.environ.get('MOSTRA'): print('tom do jaleco', np.round(np.percentile(T[M], [1, 5, 25, 50, 75, 95, 99]), 2), np.round(np.percentile(T_[M], [1, 5, 25, 50, 75, 95, 99]), 2))
        ax = np.abs(X); s = np.where(X > 0, 1, -1); li = lambda v, e: np.clip(1.25 - np.abs(v) / max(e, .75 * mm), 0, 1); w = np.zeros(X.shape, np.float32); manga = np.zeros(X.shape, bool)
        for q in (1, -1): c = (fim[q][0] - X) * ei[q][0] + (fim[q][1] - Y) * ei[q][1] + (fim[q][2] - Z) * ei[q][2]; m = (X * q > 225) & (Z < 1060); manga |= m; w = np.maximum(w, .55 * li(c - 34, .8) * m)
        w = np.maximum(w, .60 * li(ax - np.interp(Z, [1195, 1250, 1320, 1375, 1420], [176, 163, 161, 168, 182]), .9) * (Z > 1200))
        t = ~manga; fr = (Y < 0) & t; dd = ax - frente(Z); w = np.maximum(w, .50 * li(Z - BARRA - 22, .8) * t); w = np.maximum(w, .45 * li(dd - 7, .7) * fr * (Z < 1196)); cos = (Y > 45) & t & (ax < 175); w = np.maximum(w, .60 * li(Z - 1322 - .0009 * X ** 2, .9) * cos); w = np.maximum(w, np.where(Z < 760, .9, .5) * li(X, np.where(Z < 760, 1.3, .9).max()) * cos * (Z < 1322))
        for q, d0, d1, z0, z1 in BOLSOS: k = (X * q > 0) & (Y < 95) & t & (ax - frente(Z) > d0 - 14); w = np.maximum(w, .50 * li(Z - z1 + 17, .8) * k * (np.abs(Z - .5 * (z0 + z1)) < .5 * (z1 - z0)) * (ax < (200 if z1 < 1000 else 190)))
        for z in BOTOES: w = np.maximum(w, .85 * li(Z - z, .9) * ((X > 0) & fr & (dd > 9) & (dd < 24)))
        w = (w * M * H)[..., None]; return C * (1 - w) + C * P.hexa('#7E90A3') * w
    return f
BOTOES = (1184, 1062, 940, 818)


# ------------------------------------------------------------ estetoscópio
def _sobre(V, N, a, pts, sobe, k=6):
    """leva pontos dados no corpo em repouso (x, y aproximado, z) para cima do pano na pose"""
    d, j = cKDTree(a * G([1, .55, 1])).query(G(pts, float) * G([1, .55, 1]), k=k); w = 1 / (d + 2); w /= w.sum(1, keepdims=True); n = (N[j] * w[..., None]).sum(1); n /= np.linalg.norm(n, axis=1, keepdims=True); return (V[j] * w[..., None]).sum(1) + n * np.broadcast_to(np.asarray(sobe, float), (len(pts),))[:, None], n


def fio(pts, r, n=120, lados=14): return cano(G(pts, float), r, n=n, lados=lados)


def esteto_pescoco(V, F, N, a, grosso=1.):
    """pendurado na nuca, por cima da gola: olivas do lado direito dele, campânula do esquerdo (como nas fotos)"""
    r = 5.6 * grosso; y0 = -150.; caminho = [(86, y0, 1262), (86, y0, 1300), (87, y0, 1345), (88, -90, 1388), (87, -38, 1416), (80, 12, 1430), (52, 62, 1434), (0, 85, 1430), (-52, 62, 1434), (-80, 12, 1430), (-87, -38, 1416), (-88, -90, 1388), (-88, y0, 1350), (-86, y0, 1322)]
    c, _ = _sobre(V, N, a, caminho, r + np.array([7.5] * 3 + [5, 3, 2, 2, 2, 2, 2, 3, 5] + [7.5] * 2), k=24); r_ = [('esteto', fio(c, r, 220))]; b, nb = _sobre(V, N, a, [(-86, y0, 1322), (-86, y0, 1300)], r + 7.5); yk = c[-1]
    for s in (1, -1):
        g_, ng = _sobre(V, N, a, [(-86 + s * u, y0, z) for u, z in ((6, 1306), (13, 1290), (18, 1272), (24, 1245), (28, 1215), (27, 1188), (21, 1166), (12, 1152))], [r + 7.5] * 3 + [10.5] * 5); r_.append(('esteto', fio(np.vstack([yk, g_[:3]]), r * .80, 40))); m = fio(g_[1:], 2.9 * grosso, 90, 12); r_.append(('metal', m)); e = g_[-1] - g_[-2]; e /= np.linalg.norm(e); r_.append(('oliva', torno([(1.5, -2), (5.6 * grosso, 1), (6.6 * grosso, 5), (5.2 * grosso, 9), (1.5, 11)], g_[-1], e)))
    q, nq = _sobre(V, N, a, [(86, y0, 1262), (84, y0, 1246), (83, y0, 1214)], [r + 7.5, 11., 9.]); r_.append(('metal', fio([q[0], q[1], .35 * q[1] + .65 * q[2] + nq[2] * 3], 3.7 * grosso, 30))); n = nq[2]; R = grosso
    r_.append(('metal', torno([(21.5 * R, -7), (22.5 * R, -5), (22.5 * R, -1), (17 * R, 1.5), (9 * R, 3), (7.5 * R, 6), (9 * R, 9), (13 * R, 12), (14 * R, 14.5), (12.5 * R, 15.5)], q[2], n))); r_.append(('oliva', torno([(12.4 * R, 14.6), (11.5 * R, 15.9)], q[2], n))); return r_


# ------------------------------------------------------------ vestir
def _chave(p, h, quadros, peso, mang):
    import hashlib
    A, _ = p._fk(); return hashlib.md5(np.round(A, 3).tobytes() + f'{VERSAO}{"d" if mang else ""}{h}{quadros}{peso}{mang}{os.path.getmtime(ARQ(h))}'.encode()).hexdigest()[:14]


def _tapado(p, a, folga=80):
    """o que o jaleco esconde (em repouso): sai para nada furar o pano"""
    folga = getattr(p, 'folga', folga); x, y, z = a.T; ax = np.abs(x); return (z > BARRA + 80) & ~((y < 5) & (ax < frente(z) + np.interp(z, [1000, 1180, 1300, 1380, 1420], [folga, 58, 46, 26, 14])))


def _pele_a_vista(p, a):
    """pele que aparece com jaleco, camisa e calça: cabeça, pescoço, decote, mãos e tornozelos"""
    x, y, z = a.T; ax = np.abs(x); m = (z > 1398) & (ax < 120) | (z > 1296) & (ax < 100) & (y < 20) | (z < 110)
    for l, s in (('L', 1), ('R', -1)): i = p.ix[f'antebraco.{l}']; h, e = p.cab[i], p.cau[i]; m |= (x * s > 250) & ((a - h) @ (e - h) / ((e - h) @ (e - h)) > .84)
    return m


def jaleco(p, h=8, quadros=24, peso=1., mang=None, guarda=True):
    """o pano na pose, já caído. mang=(lado, desde): só a manga, a partir da fração 'desde' do braço. Devolve V, F, N, a, d"""
    J = pano(h) if mang is None else manga_tubo(*mang, h); v, f, wi, wp, a, d = J['v'], J['f'], J['wi'], J['wp'], J['v'], J['d']
    y = p.leva(v, wi, wp).astype(float); arq = os.path.join(PL, 'cache', 'jal_' + _chave(p, h, quadros, peso, mang) + '.npy'); os.makedirs(os.path.dirname(arq), exist_ok=True); o = p.junta('torax')
    if guarda and os.path.exists(arq): V = np.load(arq) + o
    else:
        sb = J['manga'] * P.sobe(np.abs(a[:, 0]), 185, 235) if mang is None else .15 + .85 * P.sobe(J['dp'], 25, 90); V = cai(p, y, f, a, quadros, peso, prende=mang, sobra=sb, apoio=apoio_medico() if mang is None else None, pino=None if mang is None else np.clip(1 - J['topo'] / 45., 0, 1)) if quadros else y
        if guarda and quadros: np.save(arq, V - o)
    liso = lambda x, n, m: alisa_borda(alisa_l(x, f, n, lam=.5), f, m).astype(float)      # o repouso alisa junto, para a costura não serrilhar
    V, a = liso(V, 2, 14), liso(a, 2, 14); mg = alisa_l(J['manga'].astype(float)[:, None], f, 4)[:, 0]; V, f, a, d, mg = subdivide(V, f, a, d, mg); V, a = liso(V, 5, 12), liso(a, 5, 12); V = V + normais(V, f) * (vincos_jaleco(a, mg) * P.sobe(np.minimum(d, 60), 0, 26))[:, None]; return V, f, normais(V, f), a, d


def por_baixo(q, a, g, V, N, aV, dV, folga=5., alcance=75., lado=13., voltas=4, ate=None):
    """roupa de baixo que furaria o jaleco nesta pose: cada ponto coberto pelo pano volta para 'folga' mm abaixo dele. q, a, g: roupa na pose, em repouso e faces; V, N, aV, dV: jaleco (dV = distância até a borda do pano)"""
    from scipy.spatial import cKDTree
    c = dV > 4; V, N, aV = V[c], N[c], aV[c]; t = cKDTree(V); q = q.astype(float).copy(); a = np.asarray(a, float); i = np.arange(len(q)); peso_ = 1. if ate is None else P.sobe(q[:, 2], ate - 130, ate - 20)[:, None]   # abaixo da barra à vista o pano não empurra a calça
    for n in range(voltas):
        d, j = t.query(q, k=16, distance_upper_bound=alcance); ok = np.isfinite(d); j = np.where(ok, j, 0); w = q[:, None] - V[j]; h = (w * N[j]).sum(-1); lat = np.linalg.norm(w - h[..., None] * N[j], axis=-1)
        bom = ok & (lat < lado) & (np.linalg.norm(a[:, None] - aV[j], axis=-1) < 95) & (h > -folga); k = np.where(bom, np.abs(h) + lat, 1e9).argmin(1); D = -N[j[i, k]] * np.where(bom.any(1), h[i, k] + folga, 0.)[:, None] * peso_
        q += alisa_l(D, g, 3, lam=.5) if n < voltas - 1 else D
    for _ in range(3): s = alisa_l(q, g, 8); m = np.linalg.norm(q - s, axis=1) > 9; q[m] = s[m]   # nenhum ponto solto vira espeto
    return q


def veste_medico(p, so=None, esteto=True, h=8, quadros=24, roupas=('pijama', 'calca'), manga=None, peso=1., grosso=1., barra=None, corte=None, **k):
    """corte: altura (no corpo em repouso) em que o jaleco termina quando ele está sentado; a calça aparece inteira. camada pronta do médico: corpo, pijama, jaleco com gola, bolsos e botões, e o estetoscópio no pescoço (se pedido). barra: altura em que o jaleco some (atrás da maca)"""
    c = veste_personagem(p, (), so=so, **k); V, F, N, a, d = jaleco(p, h, quadros, peso, manga); n = Camada(); Vc, Fc, ac = V, F, a
    if corte is not None: Vc, Fc, (ac,) = corta(V, F, a[:, 2] - corte, a); Vc = alisa_borda(Vc, Fc, 10).astype(float)
    esconde = lambda q: _tapado(p, q) & (q[:, 2] > ((barra or 0) + 100 if corte is None else corte + 45)); A5 = lambda q: q + G([0, 0, 5000.])
    for i, nm in enumerate(c.nomes):
        o = sum(len(x) for x in c.v[:i]); v_, f_, a_, b_ = c.v[i], c.f[i] - o, c.a[i], c.b[i]
        if nm == 'pele':
            u, f_ = parte(v_, f_, _pele_a_vista(p, a_.astype(float))); v_, a_, b_ = v_[u], a_[u], b_[u]
        n.junta(nm, v_, f_, 0, a_, b_)
    if manga is None:
        for nm, arq in (('pijama', 'camisa_medico'), ('calca', 'calca_medico')):
            if nm in roupas: q = np.load(os.path.join(FI, f'pano_{arq}.npz')); a_ = q['a'].astype(float); u, g = parte(q['v'], q['f'], ~esconde(a_) & ((nm != 'calca') | (a_[:, 2] < (849 if corte is None else 1001)))); y_ = p.leva(q['v'][u], q['wi'][u], q['wp'][u]); y_ = por_baixo(y_, q['a'][u], g, V, N, a, d, ate=barra if corte is None else None) if not os.environ.get('SEM_AJUSTE') else y_; n.junta(nm, y_, g, 0, q['a'][u])
    n.junta('jaleco', Vc, Fc if barra is None or corte is not None else F[(V[F][:, :, 2] > barra).all(1)], 0, A5(ac))
    if manga is None:
        rolo = lambda e0, e1, b: (lambda q: e0 + (e1 - e0) * np.exp(-((q - b) / 9.) ** 2)); extra = []
        for nm, s, f_, li in [('lapela', _lapela(a, d), rolo(4., 7.5, 7), 8), ('gola', _gola(a, d), rolo(5., 10., 9), 8)] + [(f'bolso{i}', _bolso(a, d, b), rolo(2.4, 2.4, 0), 2) for i, b in enumerate(BOLSOS) if corte is None or b[3] > corte + 20]: y, g, a_ = remendo(V, F, N, a, d, s, f_, li); n.junta(nm, y, g, 0, A5(a_)); extra.append((nm, y, g, a_))
        bt, nb = _sobre(V, N, a, [(-frente(z) - 14, -150, z) for z in BOTOES if corte is None or z > corte + 20], .6)
        for i, (q, m) in enumerate(zip(bt, nb)): v_, f_ = torno([(8.2, 0), (8.6, 1.2), (8.0, 2.6), (6.2, 2.9), (5.4, 2.1), (1.5, 2.1)], q, m, 26); n.junta(f'botao{i}', v_, f_, 0)
        q, m = _sobre(V, N, a, [(142, -150, 1246), (142, -150, 1262), (142.5, -150, 1283)], [3., 3.6, 5.2]); e = q[2] - q[0]; e /= np.linalg.norm(e); v_, f_ = fio([q[0], q[1], q[2]], 4.1, 24, 14); n.junta('caneta0', v_, f_, 0); v_, f_ = torno([(4.1, 0), (3.4, 2.2), (1.2, 3.)], q[2], e); n.junta('caneta1', v_, f_, 0); v_, f_ = fio([q[2] + m[2] * 5.2 - e * 1., q[1] + m[1] * 5.6, q[0] + m[0] * 5.4 + e * 2.], 1.5, 24, 8); n.junta('metal_clipe', v_, f_, 0)
        if esteto:
            W = np.vstack([V] + [e[1] for e in extra[:2]]); Aw = np.vstack([a] + [e[3] for e in extra[:2]]); Nw = np.vstack([N] + [normais(e[1], e[2]) for e in extra[:2]]); g_ = Aw[:, 2] > 1120; pc = esteto_pescoco(W[g_], F, Nw[g_], Aw[g_], grosso)
            for i, (nm, (v_, f_)) in enumerate(pc): n.junta(f'{nm}{i}', v_, f_, 0)
    return n.fecha()


def tecido_medico(n):
    for q, r in (('jaleco', 'jaleco'), ('lapela', 'jaleco'), ('gola', 'jaleco'), ('bolso', 'jaleco'), ('botao', 'botao'), ('esteto', 'esteto'), ('metal', 'metal'), ('oliva', 'preto'), ('caneta', 'preto')):
        if n.startswith(q): return r
    return None


if __name__ == '__main__':
    if len(sys.argv) < 2:
        for h in (8., 11.): t = time.time(); V, F = molde(h); print(h, round(time.time() - t, 1), 's')
    elif sys.argv[1] == 'calca': molde_calca()
    else: molde_camisa()
