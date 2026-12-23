"""Formas do abdome sobre o corpo em repouso (muda p.v0) e o que se pinta nele: plano, globoso, escavado, batráquio, avental, ascite."""
import numpy as np
import pintura as P
G = np.array


def sem_bracos(p):
    """1 no tronco e nas pernas, 0 nos braços (pelo peso dos ossos)"""
    nomes = {p.ix[k] for k in p.ix if k.split('.')[0] in ('braco', 'antebraco', 'mao') or k[:4] in ('pole', 'indi', 'medi', 'anel', 'mini')}; m = np.isin(p.wi, list(nomes)); return 1 - np.clip((p.wp * m).sum(1), 0, 1)


def _cos(x): return np.where(np.abs(x) < 1, .5 + .5 * np.cos(np.pi * np.clip(x, -1, 1)), 0.)


def barriga(p, tipo, A=1., umb=1018., c=1035.):
    """umb: altura do umbigo; c: altura do ponto mais alto da curva"""
    v = p.v0.astype(np.float64).copy(); a = p.a0; x, y, z = a.T; t = sem_bracos(p); fr = P.sobe(-y, -48, 40); lat = np.sqrt(np.clip(1 - (np.abs(x) / 176.) ** 2.2, 0, 1)); sobe_ = np.where(z > c, _cos((z - c) / (1232. - c)), _cos((z - c) / (c - 866.))); f = sobe_ ** .82 * t
    if tipo == 'globoso':
        v[:, 1] -= 118 * A * f * lat * fr; v[:, 0] += np.sign(x) * 30 * A * f * P.sobe(np.abs(x), 30, 130) * P.sobe(-y, -70, 10); u = np.exp(-(x ** 2 + (z - umb) ** 2) / 15. ** 2) * (y < -60); v[:, 1] -= 9 * A * u
    elif tipo == 'plano': v[:, 1] -= 9 * A * f * lat * fr
    elif tipo == 'escavado':
        z0, z1 = 1032., 1. ; g = np.where(z > 1046, _cos((z - 1046) / 122.), _cos((z - 1046) / 142.)) ** .72 * t; v[:, 1] += 62 * A * g * np.clip(lat, 0, 1) ** .6 * fr; v[:, 0] -= np.sign(x) * 24 * A * g * P.sobe(np.abs(x), 40, 120)
        for s in (-1, 1): d = np.exp(-(((x - s * 112) / 26.) ** 2 + ((z - 915) / 30.) ** 2)) * fr * t; v[:, 1] -= 15 * A * d
    elif tipo == 'batraquio':
        v[:, 0] += np.sign(x) * 66 * A * f * P.sobe(np.abs(x), 36, 140) ** .9; v[:, 1] += (26 * f * np.exp(-(x / 88.) ** 2) * fr) * A; v[:, 1] += 20 * A * f * P.sobe(np.abs(x), 90, 150) * P.sobe(-y, 0, 90)
    elif tipo == 'avental':
        la = np.clip(1 - (np.abs(x) / 188.) ** 2.6, 0, 1) ** .55; Z_ = [858, 874, 890, 904, 920, 940, 965, 1000, 1050, 1110, 1180, 1240]; q = np.interp(z, Z_, [0, .04, .20, .46, .74, .93, 1., .96, .80, .50, .17, 0]); d = np.interp(z, Z_, [0, -.04, -.42, -.80, -1.02, -1.08, -1.0, -.84, -.60, -.30, -.07, 0]); w = la * fr * t
        v[:, 1] -= 142 * A * q * w; v[:, 2] += 128 * A * d * w; v[:, 0] += np.sign(x) * 34 * A * q * P.sobe(np.abs(x), 40, 140) * t * P.sobe(-y, -80, 20); v[:, 1] += 10 * A * q * t * P.sobe(y, 20, 70)
    p.v0 = v.astype(np.float32); p.T = None; return p


def arroxeado(campo_, cor='#5E3157', borda='#A98F4A', forca=.62):
    """equimose na pele: campo_(A) dá 0..1; o miolo é roxo e a borda, esverdeada"""
    def f(c, T, A, sk):
        k = np.zeros(T.shape, np.float32); m = sk > .02; k[m] = campo_(A[m]); H, W = T.shape; r = P.ruido(H, W, max(10, W // 11), 3, 5); r2 = P.ruido(H, W, max(6, W // 34), 3, 9); k = np.clip(k + (r - .5) * .42 * P.sobe(k, 0, .2) + (r2 - .5) * .12 * P.sobe(k, 0, .2), 0, 1); a = (P.sobe(k, .22, .95) * (.86 + .28 * r2) * sk * forca)[..., None]; b = (P.sobe(k, .04, .40) * (1 - P.sobe(k, .40, .85)) * sk * forca * .50)[..., None]
        c = c * (1 - b * (1 - P.hexa(borda))); return c * (1 - a * (1 - P.hexa(cor)))
    return f


def esfera(n=4):
    import trimesh; m = trimesh.creation.icosphere(n, 1.); return np.asarray(m.vertices, float), np.asarray(m.faces)
