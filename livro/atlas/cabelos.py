"""Cabelo preso da paciente, em fios: risca no meio, por trás da orelha, coque baixo enrolado rente à nuca.
Estudado em fotos e no guia do MetaHuman (coque de torção). python3 cabelos.py preso N"""
from cabelo_mulher import *; import fios as FI_
G = np.array
K0, E3 = G([0., 40., 1512.]), un(G([0., .938, -.347])); E1 = G([1., 0, 0]); E2 = np.cross(E3, E1)       # centro do coque no couro cabeludo e a direção para fora


def rolo(n, m, r, raio=32., grosso=16., voltas=1.45, torce=1.55, alto=24., lado=1, c0=None):
    """um rabo de cabelo torcido e enrolado em caracol: do meio (mais alto) para a borda, com a ponta afinada e enfiada embaixo"""
    c0 = K0 + E3 * 2 if c0 is None else c0; ini = r.uniform(-.16, .46, (n, 1)); fim = np.clip(ini + r.uniform(.50, .95, (n, 1)), 0, 1.12); u = np.clip(ini + (fim - ini) * np.linspace(0, 1, m)[None], 0, 1.12); f = lado * (2 * np.pi * voltas * u + 2.2)
    ro = 2.5 + (raio - 2.5) * np.clip(u, 0, 1) ** .80 - 9 * sobe(u, .90, 1.12); h = alto - (alto - grosso * .80) * np.clip(u, 0, 1) ** 1.5 - 7. * (1 - sobe(u, 0, .16)) - 15 * sobe(u, .86, 1.12); a = grosso * (.70 + .30 * np.clip(u, 0, 1)) * (1 - .72 * sobe(u, .84, 1.12)); d = (E1 * np.cos(f)[..., None] + E2 * np.sin(f)[..., None])
    nm = 6; k = r.integers(0, nm, (n, 1)); al = k * 2 * np.pi / nm + r.normal(0, .30, (n, 1)); rr = np.clip(1.0 - np.abs(r.normal(0, .10, (n, 1))) - .15 * ((al - k * 2 * np.pi / nm) / .5) ** 2, .45, 1.03) * (1 + .05 * np.sin(k * 2.4)); fi = al + torce * 2 * np.pi * u + .16 * np.sin(5 * u * np.pi + k)
    return c0 + d * (ro + a * rr * np.cos(fi))[..., None] + E3 * (h + a * 1.04 * rr * np.sin(fi))[..., None]


def preso(p, malhas, n=34000, m=60, sem=5, nb=11000):
    ca = Campo(malhas); R = PG.Rosto.M['female']; v = p.v0.astype(float); ore = lambda q: (np.abs(q[..., 0]) > 62) & (((q[..., 1] + 38) / 20) ** 2 + ((q[..., 2] - 1511) / 30.) ** 2 < 1)
    P0, N0, th, d, A = raizes(v, p.f, v, lambda t: CM.linha_fem(t) - 9 * np.exp(-((np.abs(t) - 1.80) / .16) ** 2), R['topo'], n, sem, macio=6., orelha=ore); r = np.random.default_rng(sem + 1); n = len(P0); q = np.abs(th); alt = sobe(A[:, 2], 1490, 1630); db = cKDTree(P0[np.abs(d) < 2.5]).query(P0)[0]
    dr = P0 - K0; dr = un(dr - (dr * E3).sum(1, keepdims=True) * E3); fim = K0 + E3 * r.uniform(5, 13, n)[:, None] + dr * r.uniform(8, 24, n)[:, None] + r.normal(0, 3.5, (n, 3))      # entra pelo lado do coque, sem degrau
    cam = 1.6 + (10.5 * alt ** .8 + 1.8) * (1 - (1 - np.sqrt(r.random(n))) * .60) * (.30 + .70 * sobe(db, 0, 38)); pen = (d < 3.0) & (q < 1.35) & (r.random(n) < .30); cost = (q > .60) & (q < 1.32) & (A[:, 2] < 1550); pen = pen | cost; cam[pen] = .8 + r.random(pen.sum())      # costeleta: só penugem curta, como no cabelo solto
    risca = 4.
    def pente(x, N, t, s):
        X_, Y_, Z_ = x.T; g = fim - x; dist = np.linalg.norm(g, axis=1); g = g / (dist[:, None] + 1e-6); lado = np.tanh((X_ - risca) / 1.6); alto = sobe(Z_, 1562, 1626); fr = 1 - sobe(Y_, -44, 2)
        w = (alto * fr)[:, None]; g = g * (1 - .30 * w); g[:, 0] += lado * (.95 * sobe(Z_, 1584, 1628) + .30 * alto) * fr; g[:, 2] -= .30 * alto * fr                 # do lado da risca, desce em arco para trás da orelha
        nu = sobe(-Z_, -1500, -1484); g = g * (1 - .0 * nu[:, None])
        so = sobe(Y_, -72, -34) * (1 - sobe(Y_, -20, 0)) * (1 - sobe(Z_, 1550, 1564)) * (np.abs(X_) > 54) * (Z_ > 1470) * (np.abs(t) < 1.62); g[:, 2] += 1.5 * so; g[:, 1] += .5 * so
        g[:, 2] -= .50 * sobe(Y_, -24, -4) * (1 - sobe(Y_, 20, 40)) * sobe(Z_, 1538, 1556) * (np.abs(t) < 2.0); return np.where(cost[:, None], cai, g * 1.2)                                 # passou da orelha, assenta atrás dela
    L = np.linalg.norm(P0 - K0, axis=1); comp = np.clip(L * 1.45 + 10, 26, 380); comp[pen] = r.uniform(9, 26, pen.sum()); comp[cost] = r.uniform(6, 21, cost.sum()) * sobe(A[cost, 2], 1492, 1536) + 5; cai = cost[:, None] * G([0, .80, -1.0]); X = penteia(ca, P0, N0, th, pente, comp, cam, ds=5., rig=.24 + .5 * sobe(-A[:, 2], -1512, -1496)[:, None], cola=lambda x, t, s: np.full(len(x), 1.25), lev=.40, ergue=.45 - .38 * sobe(-A[:, 2], -1512, -1496))
    # corta cada fio onde ele chega embaixo do coque
    dk = np.linalg.norm(X - fim[:, None], axis=2); ch = (dk[:, 1:] > dk[:, :-1]) & (dk[:, :-1] < 36); i = np.where(ch.any(1), np.argmax(ch, 1), np.argmin(dk, 1));     # para na primeira vez que chega: não passa do ponto
    comp = np.where(pen, comp, np.clip(i * 5., 5, None)); X = reamostra(X, comp, 5., m); s = np.linspace(0, 1, m)[None, :, None]; w = sobe(s, .78, 1.) * (~pen)[:, None, None]; X = X * (1 - w) + (fim[:, None] + 0 * X) * w; X = amacia(X.astype(np.float32), vezes=5); Lg = ~pen
    X[Lg], _ = mechas(X[Lg], niveis=((110, .34, .10, 1.), (1000, .58, .08, .85), (8000, .52, .04, .7)), onda=1.8, passo=110.); X = solta_fios(X, voa=.008, longe=4., frizz=.28); X = tira_de_dentro(X, ca, folga=.9); esp = np.where(pen, .42, 1.) * (.55 + .45 * sobe(d, 0, 9)); esp = np.where(cost & (r.random(n) > (.02 + .40 * sobe(A[:, 2], 1506, 1550)) * (1 - .93 * sobe(-A[:, 1], 64, 84) * (1 - sobe(A[:, 2], 1538, 1551)))), 0., esp); esp = np.where(cost & ((np.abs(X[:, ::6, 0]) > 64) & (((X[:, ::6, 1] + 35) / 25) ** 2 + ((X[:, ::6, 2] - 1517) / 35.) ** 2 < 1)).any(1), 0., esp)
    C = rolo(nb, m, r); C = solta_fios(C.astype(np.float32), sem=11, voa=.0025, longe=3.2, frizz=.16); C = tira_de_dentro(C, ca, folga=.6)
    # fios soltos: nuca e têmpora
    def fiapos(qa, qb, k, per, ca_, cb, vira, sem_):
        rr = np.random.default_rng(sem_); o = np.nonzero((q > qa) & (q < qb) & (d < 5) & (d > -1))[0]; S = []
        for c in rr.choice(o, min(k, len(o)), replace=False):
            j = o[np.argsort(((A[o] - A[c]) ** 2).sum(1))[:per]]; l = rr.uniform(ca_, cb); t = np.linspace(0, 1, m)[None, :, None]; sd = np.sign(A[c, 0] + 1e-3); f1, f2 = rr.uniform(.5, 1.4), rr.uniform(0, 6.28); cur = G([sd * vira[0], vira[1], -1.]); cur = cur / np.linalg.norm(cur); on = np.sin(t[..., 0] * 3.6 * f1 + f2) - np.sin(f2); Y = P0[j][:, None] + N0[j][:, None] * (3. * np.sqrt(t)) + cur * l * t * rr.uniform(.72, 1., (len(j), 1, 1)) + (G([0, 1., 0]) * on[..., None] * 3.2 + G([sd, 0, 0]) * (np.cos(t[..., 0] * 3. * f1 + f2) - np.cos(f2))[..., None] * 2.); Y = P0[j][:, None] + (Y - P0[j][:, None]) * (1 - .35 * t) + ((Y - P0[j][:, None]).mean(0, keepdims=True)) * .35 * t; S.append(Y)
        return np.concatenate(S)
    F = fiapos(2.35, 3.2, 6, 6, 15, 34, (.22, .16), 21).astype(np.float32); F = tira_de_dentro(F, ca, folga=1.0)
    return np.concatenate([X, C, F]).astype(np.float32), np.concatenate([esp, np.full(len(C), .95), np.full(len(F), .5)]).astype(np.float32), ca


def espia(X, saida, zc=1535, W=460, mm=.62):
    import cv2; ims = []
    for (rx, ry) in ((1, 0), (.8, -.6), (0, -1), (-.8, -.6), (-1, 0)):
        q = X[::3]; h = q[..., 0] * rx + q[..., 1] * ry; im = np.full((W, W, 3), 250, np.uint8); a = np.stack([(h / mm + W / 2), (zc - q[..., 2]) / mm + W / 2], -1); pr = np.argsort((q @ np.cross([rx, ry, 0], [0, 0, 1])).mean(1)); cs = np.random.default_rng(0).integers(40, 150, len(q))
        for i in pr: cv2.polylines(im, [np.round(a[i] * 8).astype(np.int32)], False, (int(cs[i] * .6), int(cs[i] * .75), int(cs[i])), 1, cv2.LINE_AA, 3)
        ims.append(im)
    cv2.imwrite(saida, np.hstack(ims))


if __name__ == '__main__':
    qual, n = sys.argv[1], int(sys.argv[2]); t0 = time.time()
    if qual == 'preso': p = PG.mulher(2); k = p.a0[:, 2] > 1300; u, g = PG.parte(p.v0, p.f, k); X, esp, ca = preso(p, [(p.v0[u], g)], n, nb=int(n * .33))
    np.savez_compressed(f'../rostos/fios_{qual}.npz', X=X, esp=esp); print(qual, X.shape, X.min((0, 1)).round(), X.max((0, 1)).round(), round(time.time() - t0, 1)); espia(X, '../zz.png')
