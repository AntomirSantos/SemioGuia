"""Cabelo de fios, na ordem dos tutoriais do Blender: fios-guia penteados e soltos na gravidade, preenchimento entre os guias,
mechas grandes feitas de mechas menores, ondas, e por fim poucos fios soltos. Tudo no corpo em repouso (mm)."""
import os, sys, time
import numpy as np
from scipy.ndimage import distance_transform_edt, map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
from raios import Camada, Vista
G = np.array


def sobe(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def un(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)


class Campo:
    """distância com sinal até o corpo (fora > 0), em grade; o corpo é tudo o que está entre a face da frente e a de trás"""
    def __init__(self, malhas, x=(-270, 270), y=(-260, 240), z=(1060, 1730), d=3.5):
        c = Camada()
        for i, (v, f) in enumerate(malhas): c.junta(f'm{i}', v.astype(np.float32), f, 0)
        c.fecha(); self.d = d; nx, ny, nz = [int((b - a) / d) + 1 for a, b in (x, y, z)]; self.o = G([x[0], y[0], z[0]], float); X, Z = self.o[0] + np.arange(nx) * d, self.o[2] + np.arange(nz) * d; cx, cz = X.mean(), Z.mean(); L = nx * d
        fr = Vista((cx, 0, cz), (1, 0, 0), (0, 0, 1), L, nx, nz); Zf = fr.raios(c)[0]; ba = Vista((cx, 0, cz), (-1, 0, 0), (0, 0, 1), L, nx, nz); Zb = ba.raios(c)[0]
        # altura da vista = distância ao longo do olhar; frente olha para +y, costas para -y
        yf = self._y(fr, Zf)[::-1].T; yb = self._y(ba, Zb)[::-1, ::-1].T; Y = self.o[1] + np.arange(ny) * d; dentro = (Y[None, :, None] > np.where(np.isfinite(yf), yf, 1e9)[:, None, :]) & (Y[None, :, None] < np.where(np.isfinite(yb), yb, -1e9)[:, None, :])
        self.s = (distance_transform_edt(~dentro) - distance_transform_edt(dentro)).astype(np.float32) * d; self.s = gaussian_filter(self.s, .8); self.g = [np.gradient(self.s, d, axis=k).astype(np.float32) for k in range(3)]
    def _y(self, vi, Z):
        return np.where(np.isfinite(Z), vi.c[1] + vi.o[1] * Z, np.nan)  # Z cresce para quem olha
    def __call__(self, p):
        q = (p.reshape(-1, 3) - self.o).T / self.d; return map_coordinates(self.s, q, order=1, mode='nearest').reshape(p.shape[:-1])
    def grad(self, p):
        q = (p.reshape(-1, 3) - self.o).T / self.d; g = np.stack([map_coordinates(k, q, order=1, mode='nearest') for k in self.g], -1); return un(g).reshape(p.shape)


def raizes(v, f, a0, linha, topo, n, semente=5, macio=7., orelha=None):
    """sorteia raízes no couro cabeludo, mais ralas na borda. linha: altura da linha do cabelo por ângulo"""
    r = np.random.default_rng(semente); c = G([0, -34., topo - 88]); t = v[f]; ta = a0[f]; m = ta[..., 2].min(1) > linha(np.arctan2(ta[..., 0], -(ta[..., 1] - c[1])).mean(1)) - 14
    if orelha is not None: m &= ~orelha(ta.mean(1))
    t, ta = t[m], ta[m]; ar = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1); k = r.choice(len(t), int(n * 1.5), p=ar / ar.sum()); u = r.random((len(k), 2)); s = np.sqrt(u[:, :1]); w = np.concatenate([1 - s, s * (1 - u[:, 1:]), s * u[:, 1:]], 1)[..., None]
    P_ = (t[k] * w).sum(1); A = (ta[k] * w).sum(1); N = un(np.cross(t[k][:, 1] - t[k][:, 0], t[k][:, 2] - t[k][:, 0])); q = A - c; N *= np.sign((N * (P_ - c)).sum(1, keepdims=True)); th = np.arctan2(q[:, 0], -q[:, 1]); d = A[:, 2] - linha(th); ok = r.random(len(k)) < sobe(d, -1.2, macio); o = np.nonzero(ok)[0][:n]; return P_[o], N[o], th[o], d[o], A[o]


def penteia(campo, R0, N0, th, comb, comp, camada, ds=6., rig=.22, sem=3, cola=None, lev=.45, ergue=.55):
    """solta cada fio a partir da raiz: sai para fora, segue o pente (comb) e a gravidade, e escorrega sobre a pele e a roupa"""
    n = len(R0); m = int(np.max(comp) / ds) + 1; X = np.empty((n, m, 3), np.float32); X[:, 0] = R0; t = un(comb(R0, N0, th, 0.) + np.reshape(ergue, (-1, 1)) * N0); p = R0.copy()
    for j in range(1, m):
        s = j * ds; g = comb(p, N0, th, s)
        if cola is not None: fo = campo(p) - np.minimum(camada, .8 + s * lev); g = g - campo.grad(p) * (cola(p, th, s) * np.clip(fo / 7., 0, 1.6))[:, None]
        t = un(t + rig * g * (1 + .9 * sobe(s, 40, 260))); p = p + t * ds; h = np.minimum(camada, .8 + s * lev); d = campo(p); k = d < h
        if k.any():
            gr = campo.grad(p[k]); p[k] += gr * np.minimum(h[k] - d[k], 5.)[:, None]; tk = t[k]; q = (tk * gr).sum(1, keepdims=True); t[k] = un(tk - np.minimum(q, 0) * gr * .96)
        X[:, j] = p
    return X


def reamostra(X, comp, ds, m):
    """corta cada fio no seu comprimento e redistribui m pontos"""
    n, k, _ = X.shape; s = np.linspace(0, 1, m)[None] * (comp / ds)[:, None]; i = np.clip(s.astype(int), 0, k - 2); f = (s - i)[..., None]; a = np.take_along_axis(X, i[..., None].repeat(3, 2), 1); b = np.take_along_axis(X, i[..., None].repeat(3, 2) + 1, 1); return (a * (1 - f) + b * f).astype(np.float32)


def amacia(X, k=2, vezes=1):
    for _ in range(vezes): X[:, 1:-1] = X[:, 1:-1] * .5 + .25 * (X[:, :-2] + X[:, 2:])
    return X


def mechas(X, niveis=((95, .62, .30, 1.), (900, .66, .14, .85), (7000, .55, .06, .7)), sem=9, onda=7.5, passo=128., cresce=(.30, .85), comp=None):
    """hierarquia de mechas: cada fio se junta à mecha fina, a fina à média, a média à grande; depois, ondas que cada mecha faz a seu modo"""
    r = np.random.default_rng(sem); n, m, _ = X.shape; q = np.concatenate([X[:, 0] * .55, X[:, int(m * .42)], X[:, int(m * .75)] * .9], 1); s = np.linspace(0, 1, m); cen, dono = [], []
    sel = np.arange(n)
    for K, *_ in niveis[::-1]:  # do mais fino ao mais grosso; o centro de cada nível é um fio de verdade
        c = sel[r.permutation(len(sel))[:K]]; _, i = cKDTree(q[c]).query(q[sel], workers=-1); cen.append(c); dono.append((sel, i)); sel = c
    cen, dono = cen[::-1], dono[::-1]; Y = X.copy(); T = un(np.gradient(X[cen[0]], axis=1)); c1 = X[cen[0]]
    # nível 0: a mecha grande ganha a onda
    L = np.linalg.norm(np.diff(c1, axis=1), axis=2).sum(1); fase = r.uniform(0, 2 * np.pi, len(c1)) * .55 + np.sin(c1[:, 0, 1] / 40.) * 1.2; amp = onda * r.uniform(.65, 1.35, len(c1)); lam = passo * r.uniform(.85, 1.2, len(c1)); ref = un(c1[:, :, :] * G([1, 1, 0]) - G([0, -20, 0])); N = un(ref - (ref * T).sum(-1, keepdims=True) * T); B = np.cross(T, N)
    f = 2 * np.pi * s[None] * (L / lam)[:, None] + fase[:, None]; W = (B * np.sin(f)[..., None] + .75 * N * np.cos(f)[..., None]) * (amp[:, None] * sobe(s, *cresce)[None])[..., None]; novo = {0: c1 + W}
    for z, (K, forca, ini, _) in enumerate(niveis):
        sel, i = dono[z]; ac = novo[z]; antes = X[cen[z]]; fz = (forca * sobe(s, ini, .95))[None, :, None]; Z_ = ac[i] + (X[sel] - antes[i]) * (1 - fz); novo[z + 1] = Z_
    return novo[len(niveis)].astype(np.float32), dono


def solta_fios(X, sem=4, frizz=.35, voa=.012, longe=9.):
    """poucos fios fogem da mecha: ruído leve em todos, mais forte em quase nenhum"""
    r = np.random.default_rng(sem); n, m, _ = X.shape; s = np.linspace(0, 1, m); K = 7; k = r.normal(0, 1, (n, K, 3)); u = s * (K - 1); i = np.minimum(u.astype(int), K - 2); f = (u - i); f = (f * f * (3 - 2 * f))[None, :, None]; R = k[:, i] * (1 - f) + k[:, i + 1] * f; a = np.where(r.random(n) < voa, longe * r.uniform(.4, 1.1, n), frizz)[:, None, None]; return X + (R * a * sobe(s, .04, .6)[None, :, None]).astype(np.float32)


def tira_de_dentro(X, campo, folga=.9, de=1):
    d = campo(X[:, de:]); k = d < folga; Y = X[:, de:]; q = Y[k]; q = q + campo.grad(q) * (folga - d[k])[:, None]; Y[k] = q; X[:, de:] = Y; return X


def aperta(X, campo, lim=18.5, z0=1540., sobra=.25):
    """no alto da cabeça nenhum fio fica muito longe do couro: o contorno sai liso, sem fios em pé. O limite cresce aos poucos a partir da borda da testa"""
    k = X[..., 2] > z0; q = X[k]; d = campo(q); L = np.interp(q[:, 1], [-125, -108, -70, 10, 80], [.50, .70, 1., 1.05, 1.05]) * lim; e = np.clip(d - L, 0, None) * (1 - sobra) * sobe(q[:, 2], z0, z0 + 36); X[k] = q - campo.grad(q) * e[:, None]; return X
