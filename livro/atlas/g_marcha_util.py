"""sombra macia no chão, embaixo de cada ponto de apoio (usada nas marchas)"""
import numpy as np, pintura as P
G = np.array


def sombra(S, pts, rx=95, ry=17, forca=.34):
    m = np.zeros((S.H, S.W), np.float32)
    for q in pts: u = S.vi.pixel(G([q[0], q[1], 0.])[None])[0]; m = np.maximum(m, np.exp(-(((np.arange(S.W)[None] - u[0]) * S.vi.mm / rx) ** 2 + ((np.arange(S.H)[:, None] - u[1]) * S.vi.mm / ry) ** 2)))
    v = (S.Z < -1e8) if S.Z.min() < -1e8 else ~np.isfinite(S.Z); a = (forca * m * v * (1 - .25 * P.ruido(S.H, S.W, 30 * S.e, 9)))[..., None]; S.F.img = S.F.img * (1 - a) + P.hexa('#6B5A48') * a
