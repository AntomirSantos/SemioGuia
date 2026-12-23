"""Cabelo preso da paciente, em fios: todo penteado para trás, raiz macia na testa e na têmpora, coque alto e redondo na parte de trás da cabeça.
Coque alto: centro do coque a 1/3 da altura da cabeça, 8 cm de altura, 5 cm para fora. python3 cabelos.py preso N"""
from cabelo_mulher import *; import fios as FI_
G = np.array
K0, E3 = G([0., 41., 1574.]), un(G([0., .955, .298])); E1 = G([1., 0, 0]); E2 = np.cross(E3, E1)       # centro do coque no couro cabeludo e a direção para fora


def rolo(n, m, r, raio=28.5, grosso=20., voltas=1.5, torce=.62, alto=33., lado=1, c0=None):
    """um rabo de cabelo torcido e enrolado em caracol: do meio (mais alto) para a borda, com a ponta afinada e enfiada embaixo"""
    c0 = K0 + E3 * 3 if c0 is None else c0; ini = r.uniform(-.16, .46, (n, 1)); fim = np.clip(ini + r.uniform(.50, .95, (n, 1)), 0, 1.12); u = np.clip(ini + (fim - ini) * np.linspace(0, 1, m)[None], 0, 1.12); f = lado * (2 * np.pi * voltas * u + 2.2)
    ro = 2.0 + (raio - 2.0) * np.clip(u, 0, 1) ** .72 - 9 * sobe(u, .90, 1.12); h = alto - (alto - grosso * .98) * np.clip(u, 0, 1) ** 1.8 - 5. * (1 - sobe(u, 0, .16)) - 15 * sobe(u, .86, 1.12); a = grosso * (.80 + .20 * np.clip(u, 0, 1)) * (1 - .72 * sobe(u, .84, 1.12)); d = (E1 * np.cos(f)[..., None] + E2 * np.sin(f)[..., None])
    nm = 5; k = r.integers(0, nm, (n, 1)); al = k * 2 * np.pi / nm + r.normal(0, .42, (n, 1)); rr = np.clip(1.0 - np.abs(r.normal(0, .08, (n, 1))) - .07 * ((al - k * 2 * np.pi / nm) / .6) ** 2, .45, 1.03) * (1 + .025 * np.sin(k * 2.4)); fi = al + torce * 2 * np.pi * u + .16 * np.sin(5 * u * np.pi + k)
    return c0 + d * (ro + a * rr * np.cos(fi))[..., None] + E3 * (h + a * 1.02 * rr * np.sin(fi))[..., None]


def raizes_macias(v, f, a0, n, sem):
    """raízes no couro cabeludo pela distância VERDADEIRA até a linha do cabelo: ralas e finas na borda, cheias para dentro. Devolve ponto, normal, ângulo, distância e coordenada"""
    r = np.random.default_rng(sem); t, ta = v[f], a0[f]; m = ta[..., 2].min(1) > 1405; t, ta = t[m], ta[m]
    ar = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1); k = r.choice(len(t), 420000, p=ar / ar.sum()); u = r.random((len(k), 2)); s = np.sqrt(u[:, :1]); w = np.concatenate([1 - s, s * (1 - u[:, 1:]), s * u[:, 1:]], 1)[..., None]
    P_ = (t[k] * w).sum(1); A = (ta[k] * w).sum(1); c = G([0, -34., 1551.]); N = un(np.cross(t[k][:, 1] - t[k][:, 0], t[k][:, 2] - t[k][:, 0])); q = A - c; N *= np.sign((N * q).sum(1, keepdims=True)); th = np.arctan2(q[:, 0], -q[:, 1])
    de = CM.dentro_preso(A); d = np.where(de, cKDTree(A[~de]).query(A, workers=-1)[0], -cKDTree(A[de]).query(A, workers=-1)[0]); at = np.abs(th)
    larga = np.interp(at, [0, .3, .55, .8, 1.0, 1.3, 1.62, 1.75, 2.0, 3.14], [5.5, 7.5, 13, 15, 12, 8, 8, 11, 11, 11]); pr = np.where(d > 0, .07 + .93 * sobe(d, -.5, larga) ** 1.15, .07 * sobe(d, -6., 0)); ok = r.random(len(k)) < pr; o = np.nonzero(ok)[0][:n]; print('raízes', len(o), 'de', ok.sum()); return P_[o], N[o], th[o], d[o], A[o]


def sem_orelha(v):
    """cabeça com a orelha achatada: o fio corre rente ao crânio e a orelha de verdade fica na frente dele"""
    v = v.astype(np.float64).copy(); x = np.abs(v[:, 0]); e = np.sqrt(((v[:, 1] + 41) / 21.) ** 2 + ((v[:, 2] - 1506.5) / 32.) ** 2); an = (e > 1.12) & (e < 1.5) & (x > 50); M = np.c_[np.ones(an.sum()), v[an, 1], v[an, 2]]; c = np.linalg.lstsq(M, x[an], rcond=None)[0]; pl = c[0] + c[1] * v[:, 1] + c[2] * v[:, 2] - .8; k = (e < 1.12) & (x > 50); v[k, 0] = np.sign(v[k, 0]) * np.minimum(x[k], pl[k]); return v.astype(np.float32)


def preso(p, malhas, n=34000, m=60, sem=5, nb=11000):
    ca = Campo([(sem_orelha(malhas[0][0]), malhas[0][1])] + list(malhas[1:])); v = p.v0.astype(float); P0, N0, th, d, A = raizes_macias(v, p.f, v, n, sem); r = np.random.default_rng(sem + 1); n = len(P0); q = np.abs(th); alt = sobe(A[:, 2], 1490, 1630)
    dr = P0 - K0; dr = un(dr - (dr * E3).sum(1, keepdims=True) * E3); fim = K0 + E3 * r.uniform(5, 15, n)[:, None] + dr * r.uniform(7, 25, n)[:, None] + r.normal(0, 2.5, (n, 3))      # entra pelo lado do coque, sem degrau
    cam = .7 + (10.8 * alt ** .8 + 1.4) * (1 - (1 - np.sqrt(r.random(n))) * .62) * (.05 + .95 * sobe(d, 0, 48))
    pen = (d < .4) | ((d < 9) & (r.random(n) < .40 * (1 - d / 9))); cam[pen] = .5 + .7 * r.random(pen.sum()); nuca = sobe(q, 1.62, 1.85)      # penugem curta na borda
    testa = 1 - sobe(q, .40, .66); temp = sobe(q, .52, .80) * (1 - sobe(q, 1.42, 1.60)) * (1 - sobe(A[:, 2], 1566, 1590)); cost = sobe(q, .92, 1.04) * temp * (1 - sobe(A[:, 2], 1534, 1556)); torto = r.normal(0, 1, (n, 3)) * np.where(pen, .30, .04)[:, None]; curva = r.normal(0, 1, (n, 3)) * np.where(pen, .045, 0)[:, None]
    def pente(x, N, t, s):
        g = fim - x; g = g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-6) + torto + curva * s
        a = (1 - sobe(s, 4, 40)) * testa; g[:, 2] += .16 * a                                                             # testa: sobe pouco e deita para trás
        k = (1 - sobe(s, 10, 58)) * temp; g[:, 2] -= (.66 + .34 * cost) * k; g[:, 1] += .30 * k                                # têmpora e costeleta: descem para trás antes de subir para o coque
        e = np.sqrt(((x[:, 1] + 41) / 16.) ** 2 + ((x[:, 2] - 1505) / 24.) ** 2); w = sobe(1.36 - e, 0, .32) * (np.abs(x[:, 0]) > 56) * (x[:, 1] < -30) * (x[:, 2] > 1500); g[:, 2] += 2.3 * w      # passa por cima da orelha
        return g * 1.2
    L = np.linalg.norm(P0 - K0, axis=1); comp = np.clip(L * 1.6 + 24, 26, 400); comp[pen] = r.uniform(6., 18., pen.sum()); X = penteia(ca, P0, N0, th, pente, comp, cam, ds=4., rig=.27, cola=lambda x, t, s: np.full(len(x), 1.35), lev=.15, ergue=np.where(pen, .08, .16))
    # corta cada fio onde ele chega embaixo do coque
    dk = np.linalg.norm(X - fim[:, None], axis=2); ch = (dk[:, 1:] > dk[:, :-1]) & (dk[:, :-1] < 36); i = np.where(ch.any(1), np.argmax(ch, 1), np.argmin(dk, 1))      # para na primeira vez que chega: não passa do ponto
    comp = np.where(pen, comp, np.clip(i * 4., 5, None)); X = reamostra(X, comp, 4., m); s = np.linspace(0, 1, m)[None, :, None]; w = sobe(s, .82, 1.) * (~pen)[:, None, None]; X = X * (1 - w) + (fim[:, None] + 0 * X) * w; X = amacia(X.astype(np.float32), vezes=4); Lg = ~pen
    fr_ = Lg & (testa > .5); la_ = Lg & ~fr_; X[la_], _ = mechas(X[la_], niveis=((170, .14, .18, 1.), (1900, .44, .14, .85), (9500, .50, .06, .7)), onda=.7, passo=120.); X[fr_], _ = mechas(X[fr_], niveis=((60, .05, .14, 1.), (900, .20, .10, .85), (4200, .26, .05, .7)), onda=.5, passo=140.);      # na testa, mechas mais soltas: de frente o cabelo fica liso
    X = solta_fios(X, voa=.004, longe=2.4, frizz=.20); X = tira_de_dentro(X, ca, folga=.5); esp = np.where(pen, .34, 1.) * (.34 + .66 * sobe(d, 1, 13)); esp = np.where(pen, np.maximum(esp, .22), esp)
    C = rolo(nb, m, r); C = solta_fios(C.astype(np.float32), sem=11, voa=.0025, longe=3.0, frizz=.16); C = tira_de_dentro(C, ca, folga=.6)
    # nuca: poucos fiozinhos finos sobre a pele, para baixo, e dois ou três na frente da orelha
    rr = np.random.default_rng(31); o = np.nonzero((np.abs(d) < 6) & (nuca > .5) & (q < 2.7))[0]; o = rr.choice(o, 150, replace=False); fr = np.nonzero((np.abs(A[:, 1] + 66) < 4) & (np.abs(d) < 5) & (A[:, 2] < 1524))[0]; fr = rr.choice(fr, min(10, len(fr)), replace=False); o = np.concatenate([o, fr]); k = len(o); l = np.concatenate([rr.uniform(5, 15, 150), rr.uniform(8, 14, len(fr))]); t = np.linspace(0, 1, m)[None, :, None]; lado = np.sign(A[o, 0])[:, None, None]
    di = np.stack([0 * l, np.concatenate([rr.normal(.10, .35, 150), rr.normal(.25, .2, len(fr))]), -np.ones(k)], -1); di = un(di - (di * N0[o]).sum(1, keepdims=True) * N0[o]); cu = rr.normal(0, 1, (k, 1, 1)) * np.concatenate([np.full(150, 1.6), np.full(len(fr), 3.)])[:, None, None]; Y = P0[o][:, None] + N0[o][:, None] * .5 + di[:, None] * l[:, None, None] * t + G([0, 1., 0]) * cu * np.sin(np.pi * t * 1.15); Y = tira_de_dentro(Y.astype(np.float32), ca, folga=.35, de=0)
    return np.concatenate([X, C, Y]).astype(np.float32), np.concatenate([esp, np.full(len(C), .95), np.full(k, .20)]).astype(np.float32), ca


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
    np.savez_compressed(f'../rostos/fios_{qual}.npz', X=X, esp=esp, soltos=int((np.abs(esp - .20) < 1e-4).sum())); print(qual, X.shape, X.min((0, 1)).round(), X.max((0, 1)).round(), round(time.time() - t0, 1)); espia(X, '../zz.png')
