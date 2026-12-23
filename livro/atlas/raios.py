"""Visões ortográficas de um modelo anatômico: cada camada vira mapas de profundidade, normal e peça."""
import collections, os, zipfile, io
import numpy as np

RAIZ = os.environ.get('ATLAS_3D', '../3d')
OBJ = os.path.join(RAIZ, 'obj')          # um .obj por peça, extraído do zip


def listas():
    """Nome da estrutura (em inglês, do acervo) -> arquivos de peça."""
    el, ident = collections.defaultdict(list), {}
    for f in ('partof_element_parts.txt', 'isa_element_parts.txt'):
        for i, l in enumerate(open(os.path.join(RAIZ, f), encoding='utf-8')):
            if i == 0: continue
            p = l.rstrip('\n').split('\t')
            if p[2] not in el[p[1]]: el[p[1]].append(p[2])
            ident.setdefault(p[2], set()).add(p[1])
    return el, ident


def le_obj(caminho):
    v, f = [], []
    with open(caminho, encoding='latin-1') as h:
        for l in h:
            if l.startswith('v '): v.append(l.split()[1:4])
            elif l.startswith('f '): f.append([int(t.split('/')[0]) for t in l.split()[1:4]])
    return np.array(v, np.float64), np.array(f, np.int64) - 1


def normais(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    n = np.cross(b - a, c - a); out = np.zeros_like(v)
    for k in range(3): np.add.at(out, f[:, k], n)
    return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)


def alisa(v, f, n=6, lam=.5, mu=-.53):
    """Suaviza sem encolher (Taubin), para tirar os degraus do modelo de origem."""
    from scipy.sparse import coo_matrix, diags
    if n <= 0: return v
    e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.vstack([e, e[:, ::-1]])
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(v), len(v))).tocsr(); A.data[:] = 1
    g = np.asarray(A.sum(1)).ravel(); W = diags(1 / np.maximum(g, 1)) @ A
    for _ in range(n):
        v = v + lam * (W @ v - v); v = v + mu * (W @ v - v)
    return v


class Camada:
    """Várias peças juntas, prontas para lançar raios."""
    def __init__(self): self.v, self.f, self.n, self.p, self.nomes, self.k, self.a, self.b = [], [], [], [], [], 0, [], []
    def junta(self, nome, v, f, suave=6, attr=None, rumo=None):
        self.b.append(np.zeros((len(v), 3), np.float32) if rumo is None else np.asarray(rumo, np.float32))
        self.a.append(np.asarray(v if attr is None else attr, np.float32)); v = alisa(v, f, suave); n = normais(v, f)
        self.v.append(v); self.f.append(f + self.k); self.n.append(n); self.k += len(v)
        self.p.append(np.full(len(f), len(self.nomes), np.int32)); self.nomes.append(nome)
        return self
    def fecha(self):
        self.V, self.F, self.N, self.P = np.vstack(self.v), np.vstack(self.f), np.vstack(self.n), np.concatenate(self.p); self.A = np.vstack(self.a); self.B = np.vstack(self.b)
        return self


class Vista:
    """Câmera ortográfica. 'direita', 'cima' e 'olho' são eixos no espaço do modelo; escala em mm por pixel."""
    def __init__(self, centro, direita, cima, largura_mm, w, h):
        self.c = np.array(centro, float); self.r = np.array(direita, float); self.u = np.array(cima, float)
        self.r /= np.linalg.norm(self.r); self.u /= np.linalg.norm(self.u)
        self.o = np.cross(self.r, self.u)     # aponta para quem olha
        self.w, self.h, self.mm = w, h, largura_mm / w
    def pixel(self, p):
        d = np.asarray(p, float) - self.c
        return np.stack([d @ self.r / self.mm + self.w / 2, -(d @ self.u) / self.mm + self.h / 2], -1)
    def raios(self, cam, longe=2000.):
        """mapas: z (mm, maior = mais perto), n (câmera), id da peça (-1 = vazio)"""
        from embreex import rtcore_scene as rs
        from embreex.mesh_construction import TriangleMesh
        cena = rs.EmbreeScene(); 
        # coordenadas de câmera centradas, em float32
        d = cam.V - self.c
        P = np.stack([d @ self.r, d @ self.u, d @ self.o], -1).astype(np.float32)
        N = np.stack([cam.N @ self.r, cam.N @ self.u, cam.N @ self.o], -1).astype(np.float32)
        TriangleMesh(cena, P[cam.F])
        x = (np.arange(self.w) + .5 - self.w / 2) * self.mm; y = -(np.arange(self.h) + .5 - self.h / 2) * self.mm
        X, Y = np.meshgrid(x, y); org = np.stack([X.ravel(), Y.ravel(), np.full(X.size, longe)], -1).astype(np.float32)
        dr = np.tile(np.array([0, 0, -1], np.float32), (len(org), 1))
        r = cena.run(org, dr, output=1)
        t = r['primID']; ok = t >= 0; tt = t[ok]
        u, v = r['u'][ok], r['v'][ok]; F = cam.F[tt]
        n = N[F[:, 0]] * (1 - u - v)[:, None] + N[F[:, 1]] * u[:, None] + N[F[:, 2]] * v[:, None]
        n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        n[n[:, 2] < -.25] *= -1     # avesso de pano aberto: a normal vira para quem olha
        n[n[:, 2] < 0] *= -1
        at = np.zeros((len(org), 3), np.float32); at[ok] = cam.A[F[:, 0]] * (1 - u - v)[:, None] + cam.A[F[:, 1]] * u[:, None] + cam.A[F[:, 2]] * v[:, None]; self.A = at.reshape(self.h, self.w, 3)
        if np.any(cam.B): bt = np.zeros((len(org), 3), np.float32); bt[ok] = cam.B[F[:, 0]] * (1 - u - v)[:, None] + cam.B[F[:, 1]] * u[:, None] + cam.B[F[:, 2]] * v[:, None]; self.B = bt.reshape(self.h, self.w, 3)
        else: self.B = None
        Z = np.full(len(org), np.nan, np.float32); Z[ok] = longe - r['tfar'][ok]
        Nn = np.zeros((len(org), 3), np.float32); Nn[ok] = n
        I = np.full(len(org), -1, np.int32); I[ok] = cam.P[tt]
        return Z.reshape(self.h, self.w), Nn.reshape(self.h, self.w, 3), I.reshape(self.h, self.w)
