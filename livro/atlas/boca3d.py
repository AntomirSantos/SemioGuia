"""Boca aberta no rosto 3D: gira a mandíbula em volta da articulação, pinta a mucosa por dentro e põe dentes e língua."""
import numpy as np, pintura as P
from pessoa import rot
G = np.array; un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'lingua': ['#F6C3BC', '#E79C96', '#CC7470', '#9F4B4A', '#6A2A2C'], 'lingua_seca': ['#EBC2A8', '#CF9580', '#AC6A5A', '#7F4239', '#522420'], 'lingua_azul': ['#D0C0CF', '#AC98B6', '#846E95', '#5D486D', '#3B2B47'], 'dente': ['#FFFDF6', '#F7F1E2', '#E3D8C0', '#B9A98B', '#7D6D52'], 'goela': ['#C2645C', '#96403C', '#652624', '#3E1413', '#220A0A']})
REST = {'paciente': dict(z=1508.5, xc=28.5, zq=1457., eixo=(-24., 1560.)), 'medico': dict(z=1508.5, xc=28.5, zq=1457., eixo=(-24., 1560.)), 'cria': dict(z=1466.6, xc=21., zq=1424., eixo=(-14., 1512.))}


def frente(p, x0=46., z0=None, passo=.8):
    """mapa da profundidade (y) da frente do rosto em repouso, na grade (x, z) em volta da boca"""
    import trimesh
    R = REST[p.tipo]; z0 = R['z']; xs = np.arange(-x0, x0 + .1, passo); zs = np.arange(z0 - 46, z0 + 46.1, passo); X, Z = np.meshgrid(xs, zs, indexing='ij'); m = trimesh.Trimesh(p.a0, p.pele()[1], process=False); o = np.stack([X.ravel(), np.full(X.size, -400.), Z.ravel()], 1); loc, ir, _ = m.ray.intersects_location(o, np.tile([0, 1., 0], (len(o), 1)), multiple_hits=False); Y = np.full(X.size, np.nan); Y[ir] = loc[:, 1]; return xs, zs, np.nan_to_num(Y.reshape(X.shape), nan=0.)


def fenda(p, xs, zs, Y):
    """linha do encontro dos lábios: o ponto mais recuado entre os dois lábios, para cada x"""
    R = REST[p.tipo]; j = np.abs(zs - R['z']) < 5.5; q = []
    for i, x in enumerate(xs):
        k = np.nonzero(j)[0]; q.append(zs[k[Y[i, k].argmax()]] if abs(x) < R['xc'] - 2 else np.nan)
    q = G(q); ok = ~np.isnan(q); c = np.polyfit(np.abs(xs[ok]), q[ok], 2); return lambda x: np.polyval(c, np.minimum(np.abs(x), R['xc'] + 2)), R


def abre(p, graus=14.):
    """abre a boca. Devolve dict com a linha dos lábios e o teste de 'dentro da boca' para pintar a mucosa"""
    from scipy.ndimage import map_coordinates
    xs, zs, Y = frente(p); zf, R = fenda(p, xs, zs, Y); a = p.a0.astype(float); x, y, z = a.T; s = z - zf(x); ax = np.abs(x); xc = R['xc']; yf = lambda x, z: map_coordinates(Y, [(x - xs[0]) / (xs[1] - xs[0]), (z - zs[0]) / (zs[1] - zs[0])], order=1, mode='nearest'); fundo = y - yf(x, z); perto = (ax < 45) & (np.abs(z - R['z']) < 45)
    k0 = .44; u = np.minimum(ax / xc, 1.) ** 3.2; t = np.maximum(ax - xc, 0); e1 = np.exp(-(s / (12 + .6 * t)) ** 2); e2 = np.exp(-(s / (14 + .6 * t)) ** 2); duro = np.where(s < 0, 1 - (1 - k0) * u * e1, k0 * u * e2); mole = np.where(s < 0, 1 - (1 - k0) * e1, k0 * e2); e = np.where(perto, P.sobe(fundo, 9, 22), 0.); w = (1 - e) * duro + e * mole      # o canto da boca fica no meio do caminho: abertura oval
    w = w * P.sobe(z, R['zq'] - 46, R['zq'] - 2) * P.sobe(-y, R['eixo'][0] * 0 - 6, 34); M = rot((1, 0, 0), graus); c = G([0, *R['eixo']]); v = p.v0.astype(float); vb = (a - c) @ M.T + c - a; k_ = (np.ptp(p.olho0['L'][0][:, 0].mean() * G([1., -1.])) / np.ptp({'cria': 31.2}.get(p.tipo, p.olho0['L'][0][:, 0].mean()) * G([1., -1.]))) if p.tipo == 'cria' else 1.; vb = v + vb * k_; p.v0 = (v + w[:, None] * (vb - v)).astype(np.float32); p.T = None; wf = w[p.f]; k = (np.sign(s[p.f]).max(1) > 0) & (np.sign(s[p.f]).min(1) < 0) & (wf.max(1) - wf.min(1) > .10) & (ax[p.f].max(1) < xc + 1.5) & perto[p.f].all(1) & (fundo[p.f].min(1) < 9); p.f = p.f[~k]      # a pele esticada entre os lábios sai: a boca abre de verdade
    p._boca = dict(zf=zf, yf=yf, R=R, M=M, c=c); return p._boca


def mandibula(p, q):
    """leva pontos presos à mandíbula (repouso) para a boca aberta"""
    b = p._boca; return (G(q, float) - b['c']) @ b['M'].T + b['c']


def pinta_mucosa(p, cor=('#E9A79F', '#B65A55', '#5E211F'), labio=None):
    """função 'mais' do rosto: por dentro da boca, a pele vira mucosa, mais escura no fundo"""
    b = p._boca; R = b['R']; c0, c1, c2 = (P.hexa(k) for k in cor)
    def f(c, T, A, sk):
        x, y, z = A[..., 0], A[..., 1], A[..., 2]; m = sk & (np.abs(x) < 40) & (z - R['z'] < 21) & (z - R['z'] > -27) & (y < (70 if p.tipo == 'cria' else -40))
        if not m.any(): return c
        d = np.zeros(x.shape, np.float32); d[m] = y[m] - b['yf'](x[m], z[m]); w = P.sobe(d, 3.2, 5.2) * m; u = P.sobe(d, 4, 14)[..., None]; v = P.sobe(d, 12, 42)[..., None]; cc = (c0 * (1 - u) + c1 * u) * (1 - v) + c2 * v; return c * (1 - w[..., None]) + cc * (.72 + .42 * T[..., None]) * w[..., None]
    return f


def cabeca_para(p, v): A, b = p._fk(); i = p.ix['cabeca']; return G(v, float) @ A[i].T + b[i]


def lingua(p, fora=1., desvio=0., larg=20.5, grossa=9., ponta_z=None, n=70, m=40):
    """malha da língua: do fundo da boca, por cima do lábio de baixo. fora: 0 dentro, 1 bem para fora; desvio em mm (positivo = esquerda do paciente)"""
    from scipy.interpolate import CubicSpline
    b = p._boca; z0 = b['R']['z']; yl = float(b['yf'](G([0.]), G([z0 - 8]))[0]); L = mandibula(p, [[0, yl, z0 - 6.]])[0]; q = G([[0, yl + 66, L[2] + 6.], [0, yl + 36, L[2] + 17], [0, L[1] + 9, L[2] + 10.5], [0, L[1] - 5., L[2] + 3.0], [0, L[1] - 8.5, L[2] - 11 * fora], [0, L[1] - 5.5, L[2] - 27 * fora]]) if fora > .05 else G([[0, yl + 62, L[2] + 4.], [0, yl + 34, L[2] + 10], [0, yl + 18, L[2] + 8], [0, yl + 9, L[2] + 2.5]])
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; cs = CubicSpline(t, q); s = np.linspace(0, 1, n); s = 1 - (1 - s) ** 1.25; C = cs(s * t[-1]); D = cs(s * t[-1], 1); D /= np.linalg.norm(D, axis=1, keepdims=True); N = np.cross(D, [1., 0, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True); N *= np.sign(N[2, 2]) or 1
    r = (1 - (np.clip((s - .60) / .40, 0, 1)) ** 2.6) ** .5; r = np.maximum(r, .02); W = larg * (.80 + .20 * np.sin(np.pi * np.clip(s / .75, 0, 1))) * r; H = grossa * (.55 + .45 * r) * np.minimum(1, r * 1.6); u = np.linspace(0, 2 * np.pi, m, endpoint=False); cu, su = np.cos(u), np.sin(u); V = []
    for i in range(n):
        x = W[i] * np.sign(cu) * np.abs(cu) ** .82; h = H[i] * .5 * np.where(su > 0, np.abs(su) ** .75, -np.abs(su) ** .9); sulco = 1.7 * np.exp(-(x / 2.6) ** 2) * (su > 0) * min(1, s[i] * 2) * (1 - P.sobe(s[i], .86, .98)); V.append(C[i] + np.outer(x, [1, 0, 0]) + np.outer(h - sulco, N[i]) + np.outer(np.full(m, desvio * P.sobe(s[i], .3, 1.) ** 1.3), [1, 0, 0]))
    V.append(C[0][None]); V.append(C[-1][None] + np.array([[desvio, 0, 0]])); V = np.vstack(V); a = (np.arange(n - 1)[:, None] * m + np.arange(m)).ravel(); bb = (np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); F = np.vstack([np.stack([a, bb, a + m], 1), np.stack([bb, bb + m, a + m], 1)]); k = n * m; F = np.vstack([F, np.stack([np.full(m, k), (np.arange(m) + 1) % m, np.arange(m)], 1), np.stack([np.full(m, k + 1), (n - 1) * m + np.arange(m), (n - 1) * m + (np.arange(m) + 1) % m], 1)]); import trimesh; M = trimesh.Trimesh(V, F, process=False)
    if M.volume < 0: F = F[:, ::-1]
    A = np.zeros((len(V), 3)); A[:k, 0] = np.tile(cu, n); A[:k, 1] = np.repeat(s, m); A[:k, 2] = np.tile(su, n); A[k] = (0, 0, 0); A[k + 1] = (0, 1, 0)
    return cabeca_para(p, V), F, A


def dentes(p, cima=True, n=8, alto=8.6, recuo=5.6):
    """arcada: dentes como blocos arredondados sobre um arco"""
    from gente import bloco
    b = p._boca; z0 = b['R']['z']; L = [8.6, 6.6, 7.6, 7., 7.][: n // 2]; pec = []; xa = 0.; yl = float(b['yf'](G([0.]), G([z0 + 8]))[0]) + recuo + (0 if cima else 2.5); esc = 1. if cima else .78
    for i, l in enumerate(L):
        l = l * esc; xm = xa + l / 2; xa += l + .25
        for sg in (1, -1):
            y = yl + .026 * xm ** 2 + .00001 * xm ** 4; tg = np.degrees(np.arctan(.052 * xm + .00004 * xm ** 3)); R = rot((0, 0, 1), sg * tg); h = alto * (1. if i in (0, 2) else .90); z = (z0 - 3.2 + h / 2) if cima else (z0 - 1.6 - h / 2); v, f = bloco((sg * xm, y, z), (l, 5.0, h), 2.1, R=R, n=6); v = v if cima else mandibula(p, v); pec.append((cabeca_para(p, v), f))
    V, F, o = [], [], 0
    for v, f in pec: V.append(v); F.append(f + o); o += len(v)
    return np.vstack(V), np.vstack(F)


def rachas(nx=260, ny=420, k=150, sem=4, larg=1.6):
    """mapa de rachaduras (0 a 1): bordas de células irregulares"""
    from scipy.spatial import cKDTree
    from scipy.ndimage import gaussian_filter as gf
    R_ = np.random.default_rng(sem); q = R_.uniform((0, 0), (nx, ny), (k, 2)); X, Y = np.meshgrid(np.arange(nx), np.arange(ny), indexing='ij'); j = 7 * gf(R_.standard_normal((2, nx, ny)), (0, 9, 9)) * 9; d, _ = cKDTree(q).query(np.stack([X + j[0], Y + j[1]], -1), k=2); e = d[..., 1] - d[..., 0]; return np.exp(-(e / larg) ** 2) * np.clip(gf(R_.standard_normal((nx, ny)), 14) * 40 + .75, .15, 1)


def pinta_lingua(seca=False, sem=3, molhada=.8, saburra=.18):
    """dorso da língua: papilas finas, sulco do meio, brilho (úmida) ou rachaduras e crosta (seca)"""
    from scipy.ndimage import map_coordinates, gaussian_filter as gf
    R_ = np.random.default_rng(sem); N1 = gf(R_.standard_normal((300, 480)), 1.3); N1 /= N1.std(); N2 = gf(R_.standard_normal((300, 480)), 12); N2 /= N2.std(); Q = rachas(300, 480, 130, sem)
    def f(c, T, A):
        u, s, w = A[..., 0], A[..., 1], A[..., 2]; ok = np.isfinite(u); u, s, w = (np.nan_to_num(q) for q in (u, s, w)); g = lambda M: map_coordinates(M, [(u + 1) * 149, s * 479], order=1, mode='nearest'); cima = P.sobe(w, .05, .35) * ok; n1, n2 = g(N1) * cima, g(N2) * cima; mid = np.exp(-(u / .07) ** 2) * cima * P.sobe(.93 - s, 0, .1)
        c = c * (1 + .045 * n1[..., None]) ; c = c * (1 - (.22 * mid)[..., None] * (1 - P.hexa('#A8443F'))); sb = np.clip(saburra * (1 + .5 * n2) * cima * np.exp(-(u / .62) ** 4) * P.sobe(.94 - s, 0, .16), 0, .8)[..., None]; c = c * (1 - sb) + P.hexa('#F6E6D3' if not seca else '#D9B78C') * sb
        if seca: r = g(Q) * cima * P.sobe(1 - np.abs(u), 0, .12); c = c * (1 - (.72 * r)[..., None] * (1 - P.hexa('#5A2A1E')))
        else: b = sum(k * np.exp(-(((u - a) / la) ** 2 + ((s - z) / lz) ** 2)) for a, z, la, lz, k in ((-.42, .74, .10, .085, .85), (-.36, .60, .07, .04, .6), (.40, .80, .06, .05, .5), (-.2, .90, .10, .018, .6), (.18, .66, .04, .05, .3))) * cima * molhada; c = c + (1 - c) * np.clip(b * (.8 + .25 * n1), 0, 1)[..., None]
        return c.astype(np.float32)
    return f


def racha_labio(p, forca=.7, sem=2, alto=1., passo=3.6, fino=.42, lados=(1, -1), casca=.35):
    """riscos verticais e escamas nos lábios secos (coordenadas de repouso)"""
    R = REST[p.tipo]; R_ = np.random.default_rng(sem); L = [(x + R_.uniform(-1, 1), R_.uniform(.6, 1.0), sg) for sg in lados for x in np.arange(-R['xc'] + 5, R['xc'] - 4, passo)]
    def f(c, T, A, sk):
        x, y, z = A[..., 0], A[..., 1], A[..., 2]; m = sk & (np.abs(x) < R['xc'] + 3) & (np.abs(z - R['z']) < 13) & (y < (-60 if p.tipo == 'cria' else -90))
        if not m.any(): return c
        d = np.zeros(x.shape, np.float32); s = z - R['z']
        for x0, k, sg in L: a, b = (1.2, 7.8 * k * alto) if sg > 0 else (-9.2 * k * alto, -1.2); d = np.maximum(d, np.exp(-((x - x0 - .35 * np.sin(s * 1.3 + x0)) / fino) ** 2) * P.sobe(s, a - .6, a + .8) * P.sobe(b - s, -.6, .8))
        d *= m; esc = m * np.exp(-((np.abs(s) - 5 * alto) / (4 * alto)) ** 2) * (np.sin(x * 2.1 + 3 * np.sin(s * .9)) > .55) * casca; c = c * (1 - (forca * d)[..., None] * (1 - P.hexa('#6A2F26'))); return c * (1 - esc[..., None]) + P.hexa('#F0D6BE') * esc[..., None]
    return f


def brilho_labio(p, forca=.55):
    R = REST[p.tipo]
    def f(c, T, A, sk): x, z = A[..., 0], A[..., 2] - R['z']; b = (np.exp(-(((np.abs(x) - 8) / 5.5) ** 2 + ((z + 5.6) / 1.15) ** 2)) + .6 * np.exp(-(((np.abs(x) - 6) / 3.4) ** 2 + ((z - 5.2) / .8) ** 2))) * sk * (A[..., 1] < (-60 if p.tipo == 'cria' else -100)) * forca; return c + (1 - c) * b[..., None]
    return f
