"""Corta malhas por um campo (fica onde phi <= 0) e abre janelas no corpo: metade pele, metade anatomia."""
import numpy as np, raios
G = np.array


def recorta(v, f, extra, phi):
    """triângulos cortados exatamente na linha phi = 0; extra: lista de atributos por vértice, interpolados junto"""
    v = np.asarray(v, np.float64); f = np.asarray(f); ex = [np.asarray(e, np.float64) for e in extra]; ph = np.asarray(phi(v), float); d = ph > 0; k = d[f].sum(1)
    fica = f[k == 0]; novo = []; T = [v] + ex; ad = [[] for _ in T]; n = len(v); mapa = {}
    def meio(i, j):
        nonlocal n
        c = (i, j) if i < j else (j, i)
        if c not in mapa:
            t = ph[c[0]] / (ph[c[0]] - ph[c[1]]); [a.append(q[c[0]] * (1 - t) + q[c[1]] * t) for a, q in zip(ad, T)]; mapa[c] = n; n += 1
        return mapa[c]
    for t in f[(k == 1) | (k == 2)]:
        s = d[t]
        if s.sum() == 1: i = int(np.argmax(s)); a, b, c = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; p, q = meio(a, b), meio(a, c); novo += [(p, b, c), (p, c, q)]
        else: i = int(np.argmin(s)); a, b, c = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; novo.append((a, meio(a, b), meio(a, c)))
    F = np.vstack([fica, np.array(novo, f.dtype).reshape(-1, 3)]); T = [np.vstack([q, G(a)]) if a else q for q, a in zip(T, ad)]; u, i = np.unique(F, return_inverse=True)
    return T[0][u].astype(np.float32), i.reshape(F.shape).astype(np.int32), [q[u].astype(np.float32) for q in T[1:]]


class Janela:
    """with Janela(phi): tudo o que for juntado numa Camada sai cortado (fica onde phi <= 0). por_nome: {trecho do nome: outro phi}"""
    def __init__(s, phi, por_nome=None): s.phi, s.por = phi, por_nome or {}
    def __enter__(s):
        s.velho = raios.Camada.junta; j = s.velho; me = s
        def junta(c, nome, v, f, suave=6, attr=None, rumo=None):
            fi = next((q for k, q in me.por.items() if k in nome), me.phi); ex = [v if attr is None else attr] + ([] if rumo is None else [rumo]); w, g, e = recorta(v, f, ex, fi)
            if not len(g): w, g, e = np.asarray(v[:3], np.float32) * 0 + 9e3, G([[0, 1, 2]], np.int32), [np.asarray(q[:3], np.float32) for q in ex]
            return j(c, nome, w, g, 0, e[0], None if rumo is None else e[1])
        raios.Camada.junta = junta; return s
    def __exit__(s, *a): raios.Camada.junta = s.velho


def parede(v, f, x=1., passo=2.2):
    """corte plano da pele em x: malha chapada que fecha a metade que ficou"""
    import trimesh; from scipy.spatial import Delaunay; from skimage.measure import points_in_poly as pip
    s = trimesh.Trimesh(v, f, process=True).section([1, 0, 0], [x, 0, 0]); V, F, o = [], [], 0
    for d in s.discrete:
        q = np.asarray(d)[:, 1:]
        if len(q) < 30: continue
        lo, hi = q.min(0), q.max(0); g = np.stack(np.meshgrid(np.arange(lo[0], hi[0], passo * 2), np.arange(lo[1], hi[1], passo * 2)), -1).reshape(-1, 2); g = g[pip(g, q)]; P = np.vstack([q[:-1], g]); t = Delaunay(P).simplices; t = t[pip(P[t].mean(1), q)]; V.append(np.column_stack([np.full(len(P), x), P])); F.append(t + o); o += len(P)
    return np.vstack(V).astype(np.float32), np.vstack(F).astype(np.int32)


def lamina(a, b, casco, nu=26, nv=40, grosso=5., cede=2., dire=(1., 0, 0), curva=None, pontas=.10, afina=(0., 0.), ventre=0.):
    """músculo em lâmina, da linha de origem 'a' à de inserção 'b' (polilinhas), pousado sobre o casco (v, f). devolve malha e atributo (u, v, altura)"""
    from raios import Vista
    def par(q, n): q = G(q, float); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; return np.stack([np.interp(np.linspace(0, u[-1], n), u, q[:, i]) for i in range(3)], 1)
    A, B = par(a, nu), par(b, nu); t = np.linspace(0, 1, nv)[None, :, None]; X = A[:, None] * (1 - t) + B[:, None] * t; d = G(dire, float); d /= np.linalg.norm(d)
    if curva is not None: X = X + np.sin(np.pi * t) * G(curva, float)
    tt = t[0, :, 0]; larg = 1 - afina[0] * (1 - np.clip(tt / .22, 0, 1)) ** 2 - afina[1] * (1 - np.clip((1 - tt) / .22, 0, 1)) ** 2 + ventre * np.sin(np.pi * tt); Xm = X.mean(0, keepdims=True); X = Xm + (X - Xm) * larg[None, :, None]
    import trimesh; m = trimesh.Trimesh(*casco, process=False); o = X.reshape(-1, 3) + d * 120; from trimesh.ray.ray_pyembree import RayMeshIntersector
    loc, ir, _ = RayMeshIntersector(m).intersects_location(o, np.repeat(-d[None], len(o), 0), multiple_hits=False); h = np.full(len(o), -1e9); h[ir] = (loc - (o[ir] - d * 120)) @ d; h = h.reshape(nu, nv); h = np.maximum(h, 0.); from scipy.ndimage import gaussian_filter as gf; h = gf(h, 1.5, mode='nearest')
    u = np.linspace(-1, 1, nu)[:, None]; w = t[0, :, 0][None]; perfil = np.sqrt(np.clip(1 - np.abs(u) ** 2.6, 0, 1)) * np.clip(np.minimum(w, 1 - w) / pontas, 0, 1) ** .5; alt = h + cede * .2 + grosso * perfil - 1.5 * (1 - perfil); Xc = X + alt[..., None] * d
    j = np.arange(nu * nv).reshape(nu, nv); q = np.stack([j[:-1, :-1], j[1:, :-1], j[1:, 1:], j[:-1, 1:]], -1).reshape(-1, 4); f = np.vstack([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); n = np.cross(Xc[1, nv // 2] - Xc[0, nv // 2], Xc[0, nv // 2 + 1] - Xc[0, nv // 2]); f = f if n @ d > 0 else f[:, ::-1]
    at = np.stack(np.broadcast_arrays((u + 1) / 2, w, perfil), -1).reshape(-1, 3); return Xc.reshape(-1, 3).astype(np.float32), f.astype(np.int32), at.astype(np.float32)


def fibras(n=34, forca=.30, tendao=(.0, .0), cor_t='#EFE6D6', sem=2):
    """cor de músculo em lâmina: fibras ao longo de v, tendão claro nas pontas (fração em cada extremidade)"""
    import pintura as P; from scipy.ndimage import gaussian_filter as gf, map_coordinates
    r = np.random.default_rng(sem); M = gf(r.standard_normal((n * 8, 220)), (1.6, 26)); M /= M.std(); M2 = gf(r.standard_normal((n * 8, 220)), (4.5, 60)); M2 /= M2.std(); M = .65 * M + .55 * M2
    def cor(c, T, A):
        u, v = np.nan_to_num(A[..., 0]), np.nan_to_num(A[..., 1]); q = map_coordinates(M, [np.clip(u, 0, 1) * (n * 8 - 1), np.clip(v, 0, 1) * 219], order=1); c = c * (1 - np.clip(forca * (q - .1), -.18, .62)[..., None] * (1 - P.hexa('#7E241C')))
        for e, k in ((v, tendao[0]), (1 - v, tendao[1])):
            if k: m = (P.sobe(k - e + .03 * q, 0, k * .5) * .86)[..., None]; c = c * (1 - m) + P.hexa(cor_t) * (.62 + .42 * T[..., None]) * m
        return c
    return cor
