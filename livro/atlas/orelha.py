"""Orelha detalhada (hélice, anti-hélice, concha, trago, antitrago, lóbulo, entrada do conduto), esculpida como superfície implícita
e encaixada na cabeça da pessoa no lugar da orelha simples do modelo. Tudo em milímetros, nas coordenadas do corpo em repouso."""
import numpy as np
from raios import Camada, normais
from scipy.interpolate import RBFInterpolator, CubicSpline
from skimage.measure import marching_cubes
G = np.array
# eixos locais: a = para trás, b = para cima, w = para fora; zero na entrada do conduto
HELICE = G([(10.5, 2.6, -8.2, 1.1), (5.6, 3.9, -4.6, 1.9), (.6, 6.0, -.4, 2.3), (-3.6, 10.0, 2.0, 2.45), (-5.6, 16, 3.4, 2.55), (-4.2, 24, 5.0, 2.75), (1.6, 31, 7.0, 2.9), (9.5, 34.2, 9.0, 3.0), (17.5, 32.6, 10.8, 3.0), (23.8, 26.4, 12.4, 2.9), (27.0, 17.5, 13.6, 2.7), (27.3, 8, 13.8, 2.4), (25.2, -1.5, 12.6, 2.1), (21.4, -9.8, 10.6, 1.9), (16.6, -16.6, 8.4, 1.8)])
ANTI = G([(9.4, -9.6, 5.6, 2.3), (14.8, -7.6, 7.8, 2.6), (18.6, -1.6, 9.6, 2.9), (19.9, 6, 10.6, 3.1), (18.8, 13.2, 10.4, 3.3), (15.8, 20, 9.2, 3.0), (13.0, 26.5, 8.0, 2.2)])
CRURA = G([(18.2, 14.4, 9.9, 2.9), (12.4, 17.6, 7.4, 2.5), (5.6, 18.4, 4.8, 2.1), (-.5, 18.2, 3.0, 1.5)])
FUNDO = G([(23.4, 10, 6.9), (22.6, 18, 6.2), (18.6, 26, 4.8), (22.6, 1, 6.6), (18.4, -8.6, 6.0), (9.6, 23.6, 1.8), (4.4, 23.4, .9), (1, 24.5, .8), (13, 14, -3.0), (8, 13.0, -6.2), (3, 13.4, -4.2), (15.2, 7, -4.2), (14.4, 0, -5.4), (10.4, 7.6, -7.4), (9.6, -1.0, -10.4), (6, -2.6, -11.4), (2, 0, -12.0), (11.4, -5.4, -5.4), (5.2, -7.0, -6.4), (3.4, -9.6, -2.6), (2.4, -12.2, 1.6), (2.0, -4.5, -10.5)])
LOBO = G([(16.6, -16.6, 7.6), (13.8, -22.4, 6.4), (8, -25.8, 5.0), (2, -25.2, 3.6), (-2.6, -21, 2.0), (-5.2, -15, .6), (9, -19, 6.2), (4, -19, 4.6), (12, -14, 6.2), (3, -14.6, 3.2), (-3, -11, .4), (-6.5, -6, 0), (-8, 0, 0), (-8, 8, .4)])
CONTORNO = G([(-5.6, 16), (-4.2, 24), (1.6, 31), (9.5, 34.2), (17.5, 32.6), (23.8, 26.4), (27.0, 17.5), (27.3, 8), (25.2, -1.5), (21.4, -9.8), (16.6, -16.6), (13.8, -22.4), (8, -25.8), (2, -25.2), (-2.6, -21), (-5.2, -15), (-6.5, -6), (-7.5, 0), (-7, 8)])


def _fino(c, n):
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c[:, :3], axis=0), axis=1))]; return CubicSpline(t, c)(np.linspace(0, t[-1], n))


def _uniao(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def _tubo(Q, c, n=34):
    """distância com sinal a um tubo de raio variável"""
    p = _fino(c, n); d = np.full(Q.shape[1:], 1e3, np.float32)
    for i in range(n - 1):
        u, v = p[i, :3], p[i + 1, :3]; e = v - u; L = float(e @ e); t = np.clip(((Q[0] - u[0]) * e[0] + (Q[1] - u[1]) * e[1] + (Q[2] - u[2]) * e[2]) / L, 0, 1); q = np.sqrt((Q[0] - u[0] - t * e[0]) ** 2 + (Q[1] - u[1] - t * e[1]) ** 2 + (Q[2] - u[2] - t * e[2]) ** 2) - (p[i, 3] * (1 - t) + p[i + 1, 3] * t); d = np.minimum(d, q)
    return d


def _elips(Q, c, r, R=np.eye(3)):
    q = [sum(R[j, k] * (Q[j] - c[j]) for j in range(3)) / r[k] for k in range(3)]; k0 = np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2); return (k0 - 1) * min(r)


def _dist2(poli, a, b):
    """distância com sinal (negativa dentro) a um polígono no plano da orelha"""
    d = np.full(a.shape, 1e3, np.float32); n = len(poli)
    for i in range(n):
        u, v = poli[i], poli[(i + 1) % n]; e = v - u; t = np.clip(((a - u[0]) * e[0] + (b - u[1]) * e[1]) / (e @ e), 0, 1); d = np.minimum(d, np.hypot(a - u[0] - t * e[0], b - u[1] - t * e[1]))
    den = np.zeros(a.shape, bool); j = n - 1
    for i in range(n):
        (x1, y1), (x2, y2) = poli[i], poli[j]; den ^= ((y1 > b) != (y2 > b)) & (a < (x2 - x1) * (b - y1) / (y2 - y1 + 1e-12) + x1); j = i
    return np.where(den, -d, d)


def esculpe(cabeca, centro, gira=14., esc=1., passo=.45, caixa=(-21, 43, -38, 47, -19, 22), puxa=(0, 0, 0)):
    """cabeca(y, z) -> x da pele sem orelha. centro: (y, z) da entrada do conduto. Devolve vértices e faces do lado esquerdo (x positivo)."""
    a = np.arange(caixa[0], caixa[1], passo, np.float32); b = np.arange(caixa[2], caixa[3], passo, np.float32); w = np.arange(caixa[4], caixa[5], passo, np.float32); aa, bb = np.meshgrid(a, b, indexing='ij'); co, se = np.cos(np.radians(gira)), np.sin(np.radians(gira))
    y = centro[0] + esc * (aa * co + bb * se); z = centro[1] + esc * (bb * co - aa * se); x0 = float(cabeca(G([centro[0]]), G([centro[1]]))[0]); hc = ((cabeca(y.ravel(), z.ravel()) - x0) / esc).reshape(aa.shape).astype(np.float32)
    he, an, cr = _fino(HELICE, 60), _fino(ANTI, 30), _fino(CRURA, 16); pts = np.vstack([np.c_[he[12:, :2], he[12:, 2] - .75 * he[12:, 3]], np.c_[an[:, :2], an[:, 2] - .55 * an[:, 3]], np.c_[cr[4:, :2], cr[4:, 2] - .55 * cr[4:, 3]], FUNDO, LOBO]); placa = RBFInterpolator(pts[:, :2], pts[:, 2], kernel='thin_plate_spline', smoothing=.35)(np.stack([aa.ravel(), bb.ravel()], 1)).reshape(aa.shape).astype(np.float32)
    ct = CubicSpline(np.arange(len(CONTORNO) + 1), np.vstack([CONTORNO, CONTORNO[:1]]), bc_type='periodic')(np.linspace(0, len(CONTORNO), 180, endpoint=False)); d2 = _dist2(ct, aa, bb); ga, gb = np.gradient(placa, passo); incl = np.sqrt(1 + ga ** 2 + gb ** 2)
    W = w[None, None]; Q = np.broadcast_arrays(aa[..., None], bb[..., None], W); Q = np.stack(Q).astype(np.float32); casca = (np.abs(W - (placa - 1.7)[..., None]) - 1.7) / incl[..., None]; casca = np.maximum(casca, d2[..., None])
    f = _uniao(casca, _tubo(Q, ANTI), 3.2); f = _uniao(f, _tubo(Q, CRURA, 18), 3.0); f = _uniao(f, _tubo(Q, HELICE, 50), 1.1)
    lob = G([(16.2, -16.9, 8.0, 1.7), (13.4, -21.8, 6.6, 1.9), (8, -24.6, 5.0, 2.1), (2.4, -23.6, 3.4, 2.1), (-1.8, -19.6, 1.6, 1.9)]); f = _uniao(f, _tubo(Q, lob, 18), 2.2); f = _uniao(f, _elips(Q, (6.6, -19.0, 4.2), (7.6, 6.4, 3.4)), 3.0)
    cab = (W - hc[..., None]) * .96; f = _uniao(f, cab, 2.6)                                                                     # cabeça
    t = np.radians(-24); Rt = G([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]]); f = _uniao(f, _elips(Q, (-3.0, -1.6, 2.0), (4.9, 5.0, 2.2), Rt), 2.4); f = _uniao(f, _elips(Q, (-3.8, 2.8, 1.8), (4.0, 3.6, 2.0), Rt), 2.2); f = _uniao(f, _elips(Q, (9.2, -9.8, 5.0), (3.4, 2.6, 2.6)), 2.0)   # trago e antitrago
    con = _tubo(Q, G([(4.6, -1.6, -8.0, 3.5), (1.0, -.8, -11.5, 3.6), (-3.5, 0., -18., 3.2)]), 10); f = -_uniao(-f, con, 1.0)                                                      # conduto
    v, fc, _, _ = marching_cubes(f, 0., spacing=(passo,) * 3); v += [caixa[0], caixa[2], caixa[4]]; return v, fc, x0, (co, se), d2


def encaixa(p, cam, lado='L', centro=None, gira=14., esc=1., passo=.45, raio=1.0):
    """troca a orelha do modelo pela esculpida. cam: Camada pronta da pessoa (peça 'pele'). Devolve outra Camada."""
    s = 1 if lado == 'L' else -1; v0 = p.v0.copy(); v0[:, 0] *= s; cy, cz = centro; co, se = np.cos(np.radians(gira)), np.sin(np.radians(gira)); loc = lambda y, z: (((y - cy) * co - (z - cz) * se) / esc, ((y - cy) * se + (z - cz) * co) / esc)
    a, b = loc(v0[:, 1], v0[:, 2]); perto = (v0[:, 0] > 35) & (np.abs(a) < 60) & (np.abs(b) < 70); e = np.sqrt(((a - 10.0) / 22.) ** 2 + ((b - 4.) / 34.) ** 2); an = perto & (e > 1.04) & (e < 1.50); idx = np.nonzero(an)[0]
    if len(idx) > 900: idx = idx[np.random.default_rng(3).permutation(len(idx))[:900]]
    rb = RBFInterpolator(v0[idx][:, 1:], v0[idx][:, 0], kernel='thin_plate_spline', smoothing=.6, neighbors=None); cab = lambda y, z: rb(np.stack([y, z], 1)); V, F, x0, _, d2 = esculpe(cab, centro, gira, esc, passo)
    y = cy + esc * (V[:, 0] * co + V[:, 1] * se); z = cz + esc * (V[:, 1] * co - V[:, 0] * se); X = np.stack([s * (x0 + esc * V[:, 2]), y, z], 1); ee = np.sqrt(((V[:, 0] - 10.0) / 22.) ** 2 + ((V[:, 1] - 4.) / 34.) ** 2); F = F[(ee[F] < 1.26).all(1)]
    if s < 0: F = F[:, ::-1]
    N = normais(X, F); fora = (N[np.unique(F)][:, 0] * s).mean(); F = F if fora > 0 else F[:, ::-1]
    A, t = p._fk(); i = p.ix['cabeca']; Xp = X @ A[i].T + t[i]; novo = Camada()
    for j, nm in enumerate(cam.nomes):
        k0 = sum(len(q) for q in cam.v[:j]); vj, fj, aj, bj = cam.v[j], cam.f[j] - k0, cam.a[j], cam.b[j]
        if nm == 'pele':
            q0 = (vj - t[i]) @ A[i]; aa, bb = loc(q0[:, 1], q0[:, 2]); fica = ~((q0[:, 0] * s > 35) & (np.sqrt(((aa - 10.0) / 22.) ** 2 + ((bb - 4.) / 34.) ** 2) < 1.10)); fk = fj[fica[fj].any(1)]; n = len(vj); vj, fj, aj, bj = np.vstack([vj, Xp]), np.vstack([fk, F + n]), np.vstack([aj, X]), np.vstack([bj, np.zeros((len(X), 3), np.float32)])
        novo.junta(nm, vj, fj, 0, aj, bj)
    novo.fecha(); return novo, X, F


def cor(centro, gira=14., esc=1., forca=1.):
    """tons da orelha: borda e lóbulo rosados, concha mais escura e quente. Para somar ao corpele."""
    import pintura as P; co, se = np.cos(np.radians(gira)), np.sin(np.radians(gira)); ct = CubicSpline(np.arange(len(CONTORNO) + 1), np.vstack([CONTORNO, CONTORNO[:1]]), bc_type='periodic')(np.linspace(0, len(CONTORNO), 90, endpoint=False)); bacia = G([(-1, 7), (3, 13), (9, 15.5), (14.5, 14), (17, 7), (15.5, -1), (11, -7), (5, -9.5), (1, -8), (1.2, -2)])
    def f(c, T, A, sk):
        y, z = A[..., 1], A[..., 2]; a = ((y - centro[0]) * co - (z - centro[1]) * se) / esc; b = ((y - centro[0]) * se + (z - centro[1]) * co) / esc; perto = (np.abs(a - 10) < 34) & (np.abs(b - 4) < 46) & (np.abs(A[..., 0]) > 30) & sk
        if not perto.any(): return c
        d = _dist2(ct, a, b); den = P.sobe(-d, -1.5, 2.) * perto; ro = den * (.16 + .20 * np.exp(-((d + 1.5) / 4.5) ** 2)) * forca; c = c * (1 - ro[..., None] * (1 - P.hexa('#E98E78'))); e = _dist2(bacia, a, b); fu = P.sobe(-e, -2.5, 3.5) * perto * .52 * forca; c = c * (1 - fu[..., None] * (1 - P.hexa('#B7674C'))); q = np.sqrt(((a - 2.6) / 3.4) ** 2 + ((b + 1.4) / 3.7) ** 2); ca = P.sobe(1.25 - q, 0, .7) * perto * .62 * (a > .2); return c * (1 - ca[..., None] * (1 - P.hexa('#5E2A1E')))
    return f
