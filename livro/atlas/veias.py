"""Veias que saltam debaixo da pele: relevo na malha e tom azulado ao longo do caminho (jugular cheia, varizes, circulação colateral)."""
import numpy as np
import pintura as P
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
G = np.array


def caminho(a0, pts, passo=1.2, tort=0., onda=26., sem=1, raio=26., liso=5):
    """linha sobre a pele, em repouso, que passa perto dos pontos dados; tort: serpentear em mm"""
    q = G(pts, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; n = max(4, int(u[-1] / passo)); w = np.linspace(0, u[-1], n); c = CubicSpline(u, q, bc_type='natural')(w) if len(q) > 2 else np.stack([np.interp(w, u, q[:, i]) for i in range(3)], 1)
    t = cKDTree(a0); d, j = t.query(c, k=6); s = a0[j].mean(1)
    if tort:
        r = np.random.default_rng(sem); tg = np.gradient(s, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None] + 1e-9; from gente import normais
        fora = s - s.mean(0); fora = fora - (fora * tg).sum(1)[:, None] * tg; lado = np.cross(tg, fora); lado /= np.linalg.norm(lado, axis=1)[:, None] + 1e-9; f = r.uniform(0, 6.28, 3); a = (np.sin(2 * np.pi * w / onda + f[0]) + .55 * np.sin(2 * np.pi * w / (onda * .57) + f[1]) + .4 * np.sin(2 * np.pi * w / (onda * 1.9) + f[2])) * tort * np.sin(np.pi * np.clip(w / u[-1], 0, 1)) ** .3
        s = s + lado * a[:, None]; d, j = t.query(s, k=6); s = a0[j].mean(1)
    h = liso // 2; k = np.hanning(2 * h + 3)[1:-1] if liso > 5 else np.ones(2 * h + 1); k = k / k.sum(); m = np.stack([np.convolve(np.pad(s[:, i], h, mode='edge'), k, 'valid') for i in range(3)], 1); return m


def salta(p, linhas, alto=2.2, meia=3.4, cor='#6D88AC', forca=.5, tort=0., onda=26., sem=1, some=True, borda=None, liso=5):
    """linhas: [pontos em repouso] ou [(pontos, fator de grossura)]. Muda p.v0 e devolve a função de cor para somar em 'mais'"""
    from gente import normais
    a0, C, K = p.a0, [], []
    for i, l in enumerate(linhas):
        pts, k = l if isinstance(l, tuple) and np.ndim(l[1]) == 0 and not np.isscalar(l[0][0]) else (l, 1.); c = caminho(a0, pts, tort=tort * k, onda=onda, sem=sem + i, liso=liso); e = np.linspace(0, 1, len(c)); g = k * (np.minimum(1, np.minimum(e, 1 - e) / .10 + .25) if some else np.ones(len(c))) * (1 + .16 * np.sin(e * len(c) / 9. + i)); C.append(c); K.append(g)
    C, K = np.vstack(C), np.concatenate(K); t = cKDTree(C); v = p.v0; d, j = t.query(v, distance_upper_bound=meia * 4); ok = np.isfinite(d); n = normais(v, p.f); h = np.zeros(len(v)); h[ok] = alto * K[j[ok]] * np.exp(-(d[ok] / (meia * np.clip(K[j[ok]], .4, 2))) ** 2); p.v0 = (v + n * h[:, None]).astype(np.float32); p.T = None
    lo, hi = C.min(0) - meia * 4, C.max(0) + meia * 4

    def cf(c, T, A, sk):
        m = (sk > .02) & np.all((A > lo) & (A < hi), -1); w = np.zeros(T.shape, np.float32)
        if m.any(): dd, jj = t.query(A[m], distance_upper_bound=meia * 4); o = np.isfinite(dd); q = np.zeros(len(dd), np.float32); kk = np.clip(K[np.minimum(jj, len(K) - 1)], .3, 2.); q[o] = np.exp(-(dd[o] / (meia * .92 * kk[o])) ** 2.4) * np.minimum(1, kk[o] + .15); w[m] = q
        w = (w * sk * forca)[..., None]; return c * (1 - w * (1 - P.hexa(cor)))
    return cf
