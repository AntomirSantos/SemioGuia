"""Pessoa deitada POR CIMA da cama: nada do corpo entra no colchão nem no travesseiro. O travesseiro afunda sob a cabeça e os ombros, e o cabelo solto pousa nele.

Plano(o, u, n): face de cima do colchão (o = um ponto dela, u = rumo da cabeça, n = para fora). Coordenadas: s = ao longo de u, y = de lado, h = altura sobre o colchão (mm).
sobe(p, pl)             empurra o corpo (na direção d) até o tronco só encostar no colchão
altura(pl, pts)         mapa da face de trás do corpo: quanto cada ponto dista do colchão, com beira macia
afunda(pec, pl, mapa)   abaixa a face de cima do travesseiro até ficar atrás do corpo
cabelo(S, sup)          levanta os fios que entrariam no travesseiro ou no colchão"""
import numpy as np
from scipy.ndimage import grey_erosion, gaussian_filter, map_coordinates
G = np.asarray


class Plano:
    def __init__(s, o, u, n): s.o, s.u, s.n = G(o, float), G(u, float) / np.linalg.norm(u), G(n, float) / np.linalg.norm(n); s.y = np.cross(s.n, s.u)
    def vai(s, P): q = G(P, float) - s.o; return q @ s.u, q @ s.y, q @ s.n
    def volta(s, a, b, h): return s.o + G(a)[..., None] * s.u + G(b)[..., None] * s.y + G(h)[..., None] * s.n


class Mapa:
    """altura numa grade (s, y): m(s, y) devolve a altura"""
    def __init__(s, a0, b0, passo, H): s.a0, s.b0, s.passo, s.H = a0, b0, passo, H
    def __call__(s, a, b): return map_coordinates(s.H, [(G(a) - s.a0) / s.passo, (G(b) - s.b0) / s.passo], order=1, mode='nearest')


def denso(v, f):
    """vértices, meios das arestas e centros das faces"""
    t = v[f]; return np.concatenate([v, t.mean(1), .5 * (t[:, 0] + t[:, 1]), .5 * (t[:, 1] + t[:, 2]), .5 * (t[:, 2] + t[:, 0])])


def sobe(p, pl, dirc=None, quem=None, entra=3.):
    """leva o corpo na direção dirc (padrão: para fora do colchão) até a parte 'quem' (máscara; padrão: tronco) entrar só 'entra' mm"""
    v, _ = p.pele(); a = p.a0; q = (np.abs(a[:, 0]) < 150) & (a[:, 2] > 1050) & (a[:, 2] < 1330) if quem is None else quem; d = pl.n if dirc is None else G(dirc, float) / np.linalg.norm(dirc)
    falta = -(pl.vai(v[q])[2].min() + entra); p.base = (p.base[0], p.base[1] + d * falta / (d @ pl.n)); p.T = None; return falta


def altura(pl, pts, lim, passo=7., rampa=.55, macio=1.2, teto=400.):
    """lim = (s0, s1, y0, y1). Mais baixo ponto do corpo em cada casa; ao redor, a superfície volta a subir com a inclinação 'rampa'"""
    a, b, h = pl.vai(pts); a0, a1, b0, b1 = lim; n, m = int((a1 - a0) / passo) + 1, int((b1 - b0) / passo) + 1; H = np.full((n, m), teto); i, j = np.round((a - a0) / passo).astype(int), np.round((b - b0) / passo).astype(int); k = (i >= 0) & (i < n) & (j >= 0) & (j < m) & (h < teto); np.minimum.at(H, (i[k], j[k]), h[k])
    r = int(150 / passo); x, y = np.meshgrid(np.arange(-r, r + 1), np.arange(-r, r + 1)); H = grey_erosion(H, structure=-rampa * passo * np.hypot(x, y), mode='nearest'); return Mapa(a0, b0, passo, np.minimum(gaussian_filter(H, macio), H + 1.))


def refina(v, f, lado=14.):
    """divide os triângulos grandes, para o travesseiro poder afundar"""
    import trimesh; v, f = trimesh.remesh.subdivide_to_size(v, f, lado, max_iter=12); m = trimesh.Trimesh(v, f, process=False); m.merge_vertices(); return G(m.vertices, float), G(m.faces)


def afunda(v, f, pl, mapa, folga=1.5, minimo=6., lado=14.):
    v, f = refina(v, f, lado); a, b, h = pl.vai(v); meio = .5 * (h.min() + h.max()); alvo = np.maximum(mapa(a, b) - folga, minimo); h2 = np.where(h > alvo, alvo, h); h2 = np.maximum(h2, np.where(h < meio, .4, 0)); return pl.volta(a, b, h2), f


def topo(pl, lim, *pecas, passo=7.):
    """face de cima de tudo que está na cama (colchão = 0)"""
    a0, a1, b0, b1 = lim; n, m = int((a1 - a0) / passo) + 1, int((b1 - b0) / passo) + 1; H = np.zeros((n, m))
    for v, f in pecas: a, b, h = pl.vai(denso(G(v, float), f)); i, j = np.round((a - a0) / passo).astype(int), np.round((b - b0) / passo).astype(int); k = (i >= 0) & (i < n) & (j >= 0) & (j < m); np.maximum.at(H, (i[k], j[k]), h[k])
    return Mapa(a0, b0, passo, np.maximum(gaussian_filter(H, .8), H))


def cabelo(S, pl, sup, lim, folga=3., monte=7., k=-1, sem=5):
    """os fios que entrariam na cama pousam nela, com um pouco de volume"""
    i, (X, esp, pelo), cor = S.fios[k]; X = G(X, float).copy(); q = X.reshape(-1, 3); a, b, h = pl.vai(q); n = X.shape[0]; g = np.random.default_rng(sem).random(n) ** 1.6 * monte; g = np.repeat(g, q.shape[0] // n); dentro = (a > lim[0]) & (a < lim[1]) & (b > lim[2]) & (b < lim[3]); alvo = np.where(dentro, sup(a, b) + folga + g, -1e9); d = alvo - h; w = 6.; h2 = h + np.where(d > -w, np.where(d > w, d, (d + w) ** 2 / (4 * w)), 0); X = pl.volta(a, b, h2).reshape(X.shape).astype(np.float32); S.fios[k] = (i, (X, esp, pelo), cor); return float(np.maximum(h2 - h, 0).max())
