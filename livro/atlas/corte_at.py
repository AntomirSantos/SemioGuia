"""Contornos das peças do atlas (BodyParts3D, CC BY 4.0) cortadas por um plano, para usar nos cortes pintados (fatia.py).
corte(eixo, valor, palavras|ids) -> {id: (nome, [polígonos em mm])}; eixo 0 = sagital (y, z), 1 = frontal (x, z), 2 = horizontal (x, y)."""
import json, os, pickle, numpy as np, trimesh, cena
IDX = json.load(open('indice.json')) if os.path.exists('indice.json') else {}
ENC = ('gyrus', 'lobe', 'lobule', 'white matter', 'insula', 'thalam', 'callosum', 'ventricle', 'fornix', 'midbrain', 'pons', 'medulla obl', 'cerebell', 'caudate', 'putamen', 'pallid', 'lenti', 'capsule', 'hippocamp', 'amygd', 'nigra', 'claustr', 'nucleus', 'septum', 'optic', 'pituit', 'tentor', 'aqueduct', 'central canal')
FORA = ('artery', 'vein', 'branch', 'nerve', 'liver', 'thymus', 'papillary', 'heart', 'of left ventricle', 'of right ventricle', 'duct', 'tributary')


def encefalo(eixo, val): return [k for k, v in IDX.items() if v['a'][eixo] <= val <= v['b'][eixo] and v['a'][2] > 1455 and any(w in v['n'].lower() for w in ENC) and not any(w in v['n'].lower() for w in FORA)]


def corte(eixo, val, ids=None):
    os.makedirs('../pl/cache', exist_ok=True); ids = encefalo(eixo, val) if ids is None else ids; arq = f'../pl/cache/corte-{eixo}-{val}-{len(ids)}.pkl'
    if os.path.exists(arq): return pickle.load(open(arq, 'rb'))
    o = [i for i in range(3) if i != eixo]; r = {}
    for k in ids:
        v, f = cena.malha(k); m = trimesh.Trimesh(v, f, process=True); n = np.zeros(3); n[eixo] = 1; c = np.zeros(3); c[eixo] = val; s = m.section(plane_origin=c, plane_normal=n)
        if s is not None: r[k] = (IDX[k]['n'], [np.asarray(p, float)[:, o] for p in s.discrete if len(p) > 6])
    pickle.dump(r, open(arq, 'wb')); return r


def mascara(s, polis, leva=lambda q: q):
    """une os polígonos de uma peça; um contorno dentro do outro vira furo"""
    m = None
    for q in polis: a = s.enche(np.asarray(leva(q), float)); m = a if m is None else m ^ a
    return m


if __name__ == '__main__':
    import sys, cv2
    e, val = int(sys.argv[1]), float(sys.argv[2]); r = corte(e, val); im = np.full((760, 760, 3), 255, np.uint8); g = np.random.default_rng(3); T = {0: lambda q: np.stack([(q[:, 0] + 185) * 3.8, (1645 - q[:, 1]) * 3.8], 1), 1: lambda q: np.stack([q[:, 0] * 4 + 380, (1645 - q[:, 1]) * 3.8], 1), 2: lambda q: np.stack([380 - q[:, 0] * 4, (q[:, 1] + 180) * 3.8], 1)}[e]
    A = lambda q: abs(np.sum(q[:, 0] * np.roll(q[:, 1], 1) - q[:, 1] * np.roll(q[:, 0], 1)))
    for k, (n, pl) in sorted(r.items(), key=lambda t: -max(A(q) for q in t[1][1])): q = [np.round(T(p)).astype(np.int32) for p in pl]; cv2.fillPoly(im, q, tuple(int(t) for t in g.integers(95, 235, 3)), cv2.LINE_AA); cv2.polylines(im, q, True, (40, 40, 40), 1, cv2.LINE_AA); a = q[0].mean(0); cv2.putText(im, k[2:], (int(a[0]) - 12, int(a[1])), 0, .34, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.imwrite(sys.argv[3], im)
