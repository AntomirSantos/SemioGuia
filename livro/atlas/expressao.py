"""Expressões e alterações do rosto: fechar o olho, entortar a boca, mover regiões. Tudo muda p.v0 antes de vestir a pessoa;
as cores seguem, porque usam as coordenadas de repouso."""
import numpy as np, cv2, pintura as P
from raios import Camada, Vista
from scipy.ndimage import gaussian_filter1d as gf
G = np.array


def margens(p, l):
    """altura das bordas das pálpebras (z) ao longo do olho: xs, cima, baixo"""
    c = p.olho0[l][0].mean(0); k = Camada().junta('pele', p.v0, p.f, 0).junta('olho', *p.olho0[l], 0).fecha(); n = 420; vi = Vista((c[0], c[1], c[2]), (1, 0, 0), (0, 0, 1), 46, n, n); I = vi.raios(k)[2] == 1; cs = np.nonzero(I.sum(0) >= 2)[0]; xs = c[0] + (cs + .5 - n / 2) * vi.mm; cima = c[2] - (np.argmax(I[:, cs], 0) - n / 2) * vi.mm; baixo = c[2] - (n - np.argmax(I[::-1][:, cs], 0) - n / 2) * vi.mm
    return xs, gf(cima, 5), gf(baixo, 5)


def palpebra(p, l, fecha=1., sobe=.14, dobra=11.5, bolsa=8., cai=0., abre=0.):
    """fecha: quanto a pálpebra de cima desce (1 = encosta). sobe: parte do caminho feita pela de baixo. cai: a de baixo despenca (mm). abre: a de cima se retrai (mm). Devolve a linha do encontro (x, y, z)."""
    c = p.olho0[l][0].mean(0).astype(float); xs, zu, zl = margens(p, l); t = np.linspace(0, 1, len(xs)); ponta = P.sobe(np.minimum(t, 1 - t), 0, .10); zm = .5 * (zu + zl); zu, zl = zm + (zu - zm) * ponta, zm + (zl - zm) * ponta; v = p.v0.astype(np.float64); q = v - c; m = (np.abs(q[:, 0]) < 24) & (q[:, 1] < 3) & (np.abs(q[:, 2]) < 26) & (np.linalg.norm(q, axis=1) < 32); i = np.nonzero(m)[0]; xi, qi = v[i, 0], q[i]; dx = qi[:, 0]
    U, L = np.interp(xi, xs, zu) - c[2], np.interp(xi, xs, zl) - c[2]; dentro = np.minimum(P.sobe(xi, xs.min() - 4, xs.min() + 2), P.sobe(-xi, -xs.max() - 4, -xs.max() + 2)); alvo = L + sobe * (U - L); mei = .5 * (U + L); z = qi[:, 2]; r = np.hypot(qi[:, 1], z); cima = z > mei
    w = np.where(cima, 1 - P.sobe(z, U, U + dobra), 1 - P.sobe(-z, -L, -L + bolsa)) * dentro; d = np.where(cima, -(U - alvo) * fecha + abre * np.sin(np.pi * np.clip((xi - xs.min()) / np.ptp(xs), 0, 1)) ** .7, (alvo - L) * fecha - cai * np.sin(np.pi * np.clip((xi - xs.min()) / np.ptp(xs), 0, 1)) ** .8) * w; z2 = z + d
    perto = (1 - P.sobe(np.abs(dx), 9.5, 13.)) * (1 - P.sobe(r, 14.5, 19.)); y = qi[:, 1]; ye = -np.sqrt(np.maximum(r ** 2 - z2 ** 2, 0)); y2 = y + (ye - y) * perto * (r > np.abs(z2)); Rm = np.sqrt(np.maximum(12.75 ** 2 - dx ** 2, 0)); r2 = np.hypot(y2, z2); k = np.where((r2 < Rm) & (r > Rm - 2.4) & (w > 0), 1 + (Rm / np.maximum(r2, 1e-3) - 1) * P.sobe(w, 0, .25), 1.); v[i, 1] = c[1] + y2 * k; v[i, 2] = c[2] + z2 * k; p.v0 = v.astype(np.float32); e = zl + sobe * (zu - zl) - c[2]; R = np.sqrt(np.maximum(13.2 ** 2 - (xs - c[0]) ** 2 - e ** 2, 4.)); return np.stack([xs, c[1] - R, c[2] + e], 1)


def move(p, centro, raio, desl, frente=-60.):
    """empurra uma região do rosto, com queda suave. centro (x, z), raio (rx, rz), desl (dx, dy, dz) em mm; coordenadas de repouso"""
    p.mexido = True; _move(p, centro, raio, desl, frente)      # a cena pediu uma expressão: o rosto sereno não entra por cima


def _move(p, centro, raio, desl, frente=-60.):
    a = p.a0; w = np.exp(-(((a[:, 0] - centro[0]) / raio[0]) ** 2 + ((a[:, 2] - centro[1]) / raio[1]) ** 2)) * (a[:, 1] < frente); p.v0 = (p.v0 + w[:, None] * G(desl, np.float32)).astype(np.float32)


NIVELA = float(__import__('os').environ.get('NIVELA', .65))      # 0 desliga


def nivela(p, S, k=None):
    """rosto neutro visto de cima ou de baixo. A boca e a testa são curvas: de cima, os cantos da boca parecem subir (sorriso) e a ponta de dentro da sobrancelha parece descer (bravo).
    Mede de que altura o leitor vê o rosto e desfaz esse engano, sem mudar a expressão da cena. Uma vez por pessoa"""
    k = NIVELA if k is None else k
    if not k or getattr(p, 'nivelado', False) or getattr(p, 'sexo', '') not in ('male', 'female') or hasattr(p, 'esc'): return 0.
    R = np.asarray(p._fk()[0][p.ix['cabeca']], float); o = R.T @ np.asarray(S.vi.o, float); o = o / np.linalg.norm(o); e = np.degrees(np.arctan2(o[2], np.hypot(o[0], o[1])))
    if -o[1] < .10 or abs(e) < 8: return 0.
    t = float(np.tan(np.radians(np.clip(e, -42, 42)))) * k; F = p.sexo == 'female'; zb, xb, zs = (1465.5, 24., 1555.) if F else (1508.5, 28., 1596.); a = p.a0
    def fundo(x, z): m = (np.abs(np.abs(a[:, 0]) - x) < 4) & (np.abs(a[:, 2] - z) < 4) & (a[:, 1] < -50); return float(np.percentile(p.v0[m, 1], 12)) if m.sum() > 3 else np.nan
    cb = np.nan_to_num(fundo(xb, zb) - fundo(0, zb), nan=10.); cs = np.nan_to_num(fundo(44., zs) - fundo(13., zs), nan=14.); db, ds = float(np.clip((.45 if F else .85) * cb * t, -9, 9)), float(np.clip(.40 * cs * t, -6, 6))
    for s in (1, -1): _move(p, (s * xb, zb), (12, 9), (0, 0, -db)); _move(p, (s * 13, zs), (11, 8), (0, 0, ds)); _move(p, (s * 44, zs + 2), (15, 9), (0, 0, -ds))
    p.nivelado = True; p.T = None; return e


SERENA = float(__import__('os').environ.get('SERENA', .8))      # 0 desliga


def serena(p, k=None):
    """o rosto aprovado da paciente, mais solto: canto da boca um pouco para cima e parte de dentro da sobrancelha sem franzir. Uma vez por pessoa"""
    k = SERENA if k is None else k
    if not k or getattr(p, 'serena_', False) or getattr(p, 'mexido', False) or getattr(p, 'sexo', '') != 'female' or hasattr(p, 'esc'): return
    for s in (1, -1): _move(p, (s * 23.5, 1466), (9, 6), (s * k, .6 * k, 2.6 * k)); _move(p, (s * 13, 1554), (10, 7), (s * .5 * k, 0, 3.4 * k)); _move(p, (s * 38, 1557), (14, 8), (0, 0, -k))
    p.serena_ = True; p.T = None


def rugas(linhas, esp=.8, cor='#9C5C42', forca=.62, luz=.16):
    """pregas pintadas na pele: cada linha é uma lista de pontos (x, z) em repouso (frente do rosto), com força que some nas pontas"""
    from scipy.interpolate import CubicSpline
    L = []
    for q in linhas: q = G(q, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q[:, :2], axis=0), axis=1))]; L.append(CubicSpline(t, q)(np.linspace(0, t[-1], 46)))
    def f(c, T, A, sk):
        x, z = A[..., 0], A[..., 2]; m = sk & (A[..., 1] < -60); s = np.zeros(x.shape, np.float32); b = np.zeros(x.shape, np.float32)
        for q in L:
            cx = (x > q[:, 0].min() - 5) & (x < q[:, 0].max() + 5) & (z > q[:, 1].min() - 5) & (z < q[:, 1].max() + 5) & m
            if not cx.any(): continue
            P_ = np.stack([x[cx], z[cx]], 1); d = np.full(len(P_), 1e3); u = np.zeros(len(P_)); lado = np.zeros(len(P_))
            for i in range(len(q) - 1): e = q[i + 1, :2] - q[i, :2]; t = np.clip(((P_ - q[i, :2]) @ e) / (e @ e), 0, 1); w = P_ - q[i, :2] - t[:, None] * e; h = np.hypot(w[:, 0], w[:, 1]); k = h < d; d[k] = h[k]; u[k] = (i + t[k]) / (len(q) - 1); lado[k] = w[k, 1]
            g = np.sin(np.pi * np.clip(u, 0, 1)) ** .6; s[cx] = np.maximum(s[cx], g * np.exp(-(d / (esp * (.45 + .75 * g))) ** 2)); b[cx] = np.maximum(b[cx], g * np.exp(-((d - 2.1) / 1.3) ** 2) * (lado < 0))
        c = c * (1 - (forca * s)[..., None] * (1 - P.hexa(cor))); return c + (1 - c) * (luz * b)[..., None]
    return f


def traco3d(S, pts, esp=1.1, forca=.9, cor=None, ponta=.35):
    """linha a nanquim que segue pontos no espaço (já na pose)"""
    q = S.vi.pixel(G(pts)); k = 4 if S.H * S.W < 2.2e6 else 2; L = np.zeros((S.H * k, S.W * k), np.uint8); n = len(q)
    for i in range(n - 1): t = i / (n - 1); g = np.sin(np.pi * np.clip(.06 + .88 * t, 0, 1)) ** .5 * (1 - ponta) + ponta; cv2.line(L, tuple(np.round(q[i] * k * 16).astype(int).tolist()), tuple(np.round(q[i + 1] * k * 16).astype(int).tolist()), 255, max(1, int(round(esp * g * k / S.vi.mm * .5))), cv2.LINE_AA, 4)
    S.F.caneta(cv2.resize(L, (S.W, S.H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, forca, **({} if cor is None else dict(cor=P.hexa(cor))))


def olho_fechado(S, p, l, q, forca=1., cilios=True, prega=True):
    """acabamento do olho fechado: pálpebra lisa e arredondada, linha do encontro, cílios para baixo. q: linha devolvida por palpebra()"""
    from palco import leva_osso
    q = leva_osso(p, G(q)); u = S.vi.pixel(q); mm = S.vi.mm; F = S.F; H, W = S.H, S.W; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); s = 1 if u[-1, 0] > u[0, 0] else -1; o = np.argsort(u[:, 0]); lin = np.interp(xx[0], u[o, 0], u[o, 1])[None]; cx = u[:, 0].mean(); X = (xx - cx) * mm; larg = np.ptp(u[:, 0]) * mm / 2; Y = (lin - yy) * mm - .035 * np.clip(np.abs(X) - larg, 0, 9) ** 2 * 0
    e = np.sqrt((X / (larg + 1.5)) ** 2 + (np.where(Y > 0, (Y - 1.) / 10.5, (Y - 1.) / 5.2)) ** 2); m = (1 - P.sobe(e, .80, 1.12)).astype(np.float32); fora = e > 1.02; base = P.borra_m(F.img, fora & (e < 2.2), 7 / mm) if (fora & (e < 2.2)).any() else F.img
    r = np.sqrt((X / (larg + 2)) ** 2 + ((Y - 3.4) / 8.) ** 2); luz = .045 * np.exp(-((r - .12) / .55) ** 2) - .13 * P.sobe(r, .62, 1.05) + .035 * np.exp(-(((X + 3) / 5) ** 2 + ((Y - 5.) / 2.2) ** 2)); c = np.clip(base * (1 + luz[..., None] * G([.8, 1.1, 1.2])), 0, 1); c = c * (1 - .035 * (F.grao[..., None] - .4)); F.img = F.img * (1 - m[..., None]) + c.astype(np.float32) * m[..., None]
    if prega: som = np.exp(-((Y - 8.6 + .030 * X ** 2) / .55) ** 2) * (1 - P.sobe(np.abs(X), larg - 3, larg + 2)) * .42; F.img = F.img * (1 - som[..., None] * (1 - P.hexa('#A5614A')))
    b = np.exp(-(Y / .9) ** 2) * (np.abs(X) < larg) * .35; F.img = F.img * (1 - b[..., None] * (1 - P.hexa('#A05A45'))); traco3d(S, q, 1.35 * forca, .95)
    if cilios:
        R = np.random.default_rng(5); fora_ = 1 if u[:, 0].mean() > S.vi.pixel(leva_osso(p, G([[0, -140, 1580]])))[0, 0] else -1; k = 4; L = np.zeros((H * k, W * k), np.uint8)
        for t in np.linspace(.10, .97, 26):
            t = t if fora_ > 0 else 1 - t; a = G([np.interp(t, np.linspace(0, 1, len(o)), u[o, 0]), np.interp(t, np.linspace(0, 1, len(o)), u[o, 1])]); f = (t if fora_ > 0 else 1 - t); ang = np.radians(np.interp(f, [0, .5, 1], [100, 78, 38]) + R.normal(0, 5)); d = G([fora_ * np.cos(ang), np.sin(ang)]); n = (2.2 + 2.0 * f) * R.uniform(.8, 1.1) / mm; w = np.linspace(0, 1, 6)[:, None]; pt = a + d * n * w + G([fora_ * .9 / mm, -.5 / mm]) * w ** 2
            for i in range(5): cv2.line(L, tuple(np.round(pt[i] * k * 16).astype(int).tolist()), tuple(np.round(pt[i + 1] * k * 16).astype(int).tolist()), 255, max(1, int(round((1 - .16 * i) * .26 * k / mm))), cv2.LINE_AA, 4)
        F.caneta(cv2.resize(L, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, .8)
