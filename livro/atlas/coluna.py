"""Coluna do BodyParts3D levada para as costas do personagem (repouso), por alinhamento da linha média das costas."""
import numpy as np, cena, pintura as P
from scipy.ndimage import gaussian_filter1d as gf
G = np.array
CERV = ['FJ3176', 'FJ3177', 'FJ3161', 'FJ3164', 'FJ3167', 'FJ3170', 'FJ3172']; TORA = ['FJ3158', 'FJ3160', 'FJ3163', 'FJ3166', 'FJ3169', 'FJ3171', 'FJ3173', 'FJ3174', 'FJ3175', 'FJ3154', 'FJ3155', 'FJ3156']; LOMB = ['FJ3157', 'FJ3159', 'FJ3162', 'FJ3165', 'FJ3168']; DISCOS = [f'FJ{i}' for i in range(3202, 3225)]
P.CORES.update({'n_azul': ['#DCE8FA', '#9FBDEC', '#5C89D3', '#2F62B5', '#1B3E7C'], 'n_verde': ['#D6EFDF', '#93CFAC', '#4BA377', '#1C7A4A', '#0E4A2B'], 'n_cor': ['#FBD9D2', '#EFA094', '#D8604F', '#B93526', '#741C12'], 'n_ocre': ['#F9E9BE', '#EBC970', '#C8982C', '#8A5F00', '#543A00']})
ZA, ZH = [780, 820, 980, 1200, 1435, 1545, 1641], [800, 840, 1060, 1280, 1490, 1610, 1697]     # traços iguais das costas: nádega, lordose, cifose, nuca, nuca alta, topo
_F = {}


def _linha(v, chave):
    if chave not in _F:
        z = np.arange(760, 1660, 6.); y = np.full(len(z), np.nan)
        for i, q in enumerate(z):
            m = (np.abs(v[:, 0]) < 9) & (np.abs(v[:, 2] - q) < 12)
            if m.any(): y[i] = v[m][:, 1].max()
        ok = np.isfinite(y); _F[chave] = (z, gf(np.interp(z, z[ok], y[ok]), 3))
    return _F[chave]


def leva_coluna(p, v, larg=.97, fundo=.93):
    v = np.asarray(v, float); za, ya = _linha(cena.malha('FJ2810')[0], 'atlas'); zh, yh = _linha(p.a0, p.sexo); z = np.interp(v[:, 2], ZA, ZH) + np.where(v[:, 2] < ZA[0], v[:, 2] - ZA[0], 0); return np.stack([v[:, 0] * larg, np.interp(z, zh, yh) - (np.interp(v[:, 2], za, ya) - v[:, 1]) * fundo, z], 1)


def pecas(p, molda=None, sacro=True, discos=True):
    """vértebras, discos e sacro já na pose de p. molda: deformação do corpo em repouso (a mesma aplicada na pele)"""
    r = []
    for grupo, ks in (('n_azul', CERV), ('n_ocre', TORA), ('n_verde', LOMB), ('cartilagem', DISCOS if discos else []), ('osso', ['FJ3393'] if sacro else [])):
        for k in ks:
            v, f = cena.malha(k); u = leva_coluna(p, v); c = u.mean(0); wi, wp = p.perto(G([[0., c[1], c[2]]]) if False else _pele_atras(p, c)); u = molda(u) if molda else u; r.append((grupo, k, p.leva(u, np.repeat(wi, len(u), 0), np.repeat(wp, len(u), 0)), f))
    return r


def _pele_atras(p, c):
    a = p.a0; m = np.nonzero((np.abs(a[:, 0]) < 14) & (a[:, 1] > c[1]))[0]; return a[m[np.argmin(np.abs(a[m, 2] - c[2]))]][None]
