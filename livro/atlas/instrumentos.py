"""Instrumentos do exame em 3D: estetoscópio, manômetro, pera, martelo de reflexos, diapasão, fita, abaixador. Medidas em milímetros."""
import numpy as np, cv2, pintura as P
from gente import cano, tubo, bloco
G = np.array
P.CORES.update({'mostrador': ['#FFFFFF', '#F4F2EC', '#DAD6CC', '#A8A399', '#6C675F'], 'preto': ['#8D9095', '#55595F', '#34383D', '#202327', '#0F1113'], 'tubo_pa': ['#6E7F86', '#46565D', '#2F3C42', '#1E282C', '#0F1517']})


def base_de(n, cima=(0, 0, 1)):
    n = G(n, float); n /= np.linalg.norm(n); u = G(cima, float) - (G(cima, float) @ n) * n
    if np.linalg.norm(u) < 1e-3: u = G([0, 1, 0.]) - n[1] * n
    u /= np.linalg.norm(u); return np.cross(u, n), u, n


def torno(perfil, c, n, k=44):
    """gira um perfil [(raio, altura)...] em volta do eixo n, a partir de c"""
    a, b, n = base_de(n); q = G(perfil, float); t = np.linspace(0, 2 * np.pi, k, endpoint=False); V = (G(c, float) + (q[:, 0, None, None] * (np.cos(t)[None, :, None] * a + np.sin(t)[None, :, None] * b)) + q[:, 1, None, None] * n).reshape(-1, 3); m = len(q); F = []
    for i in range(m - 1):
        for j in range(k): p, r = i * k + j, i * k + (j + 1) % k; F += [[p, r, p + k], [r, r + k, p + k]]
    o = len(V); V = np.vstack([V, G(c, float) + q[0, 1] * n, G(c, float) + q[-1, 1] * n]); F += [[o, (j + 1) % k, j] for j in range(k)] + [[o + 1, (m - 1) * k + j, (m - 1) * k + (j + 1) % k] for j in range(k)]; return V, G(F)


def curva(pts, r, n=90, lados=14): return cano(G(pts, float), r, n=n, lados=lados)


def peca_esteto(c, n):
    """peça do estetoscópio encostada na pele em c; n aponta para fora da pele"""
    return [('metal', torno([(21.5, 0), (22.5, 1.2), (22.5, 3.2), (19, 5.2), (9, 6.4), (7.5, 8.5), (7.5, 13), (9, 14.5), (12.5, 17.5), (13.5, 19.5), (12.5, 20.5)], c, n)), ('esteto', torno([(20.6, -.6), (21.4, .4), (21.4, .9)], c, n))]


def manometro(c, n, cima, r=33.):
    return [('metal', torno([(r - 2, -13), (r, -11), (r, 0), (r + 1.5, 1.5), (r + 1.5, 4), (r - 1, 5.2)], c, n)), ('mostrador', torno([(r - 1.6, 4.2), (r - 2.2, 4.9)], c, n))]


def pera(c, d, comp=78., r=22.):
    t = np.linspace(0, 1, 16); return [('preto', torno([(max(1.5, r * np.sin(np.pi * np.clip(.06 + .90 * x, 0, 1)) ** .62 * (1 - .22 * x)), x * comp) for x in t], c, d)), ('metal', torno([(5.5, 0), (6.5, 4), (6.5, 14), (4, 18), (4, 24)], G(c, float) + G(d, float) / np.linalg.norm(d) * (comp - 3), d))]


def risca3d(S, linhas, esp=1.2, cor='#2A2420', forca=.95, k=3):
    """linhas finas no espaço (marcas do mostrador, ponteiro); linhas: [(pontos, espessura relativa)]"""
    L = np.zeros((S.H * k, S.W * k), np.uint8)
    for q, w in linhas: u = np.round((S.vi.pixel(G(q, float)) + .5) * k * 16).astype(np.int32); cv2.polylines(L, [u], False, 255, max(1, int(round(esp * w * k))), cv2.LINE_AA, 4)
    a = (cv2.resize(L, (S.W, S.H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * forca)[..., None]; S.F.img = S.F.img * (1 - a) + P.hexa(cor) * a


def marca_manometro(S, c, n, cima, r=33., valor=130):
    a, b, n = base_de(n, cima); o = G(c, float) + n * 5.2; pt = lambda v, q: o + q * (np.sin(np.radians(v)) * a + np.cos(np.radians(v)) * b); g = lambda mm: -140 + 280 * mm / 300.
    risca3d(S, [([pt(g(m), r - 4), pt(g(m), r - (9 if m % 20 else 11.5))], .8 if m % 20 else 1.2) for m in range(0, 301, 10)], .9); risca3d(S, [([pt(g(valor) + 180, 6), pt(g(valor), r - 8)], 1.)], 1.8, '#B93526'); risca3d(S, [([pt(x, 2) for x in range(0, 361, 40)], 1.)], 2.4)
