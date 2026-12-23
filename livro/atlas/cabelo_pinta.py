"""Põe o cabelo de fios (render do Blender) sobre a figura pintada, no mesmo traço: cor lavada, lápis seguindo os fios e tinta fina entre as mechas."""
from fios import *; import cv2, tempfile, pintura as P, rende as cy
AQUI_ = os.path.dirname(os.path.abspath(__file__))
CORES_FIO = {'mulher': dict(escuro=(.026, .0112, .0052), claro=(.235, .105, .042), tons=['#C79A72', '#8A5B3C', '#573524', '#341F17', '#1D110D'])}


def renderiza(vi, X, malhas, esp=None, cor='mulher', lado=-1, pelo=0, amostras=40, grosso=None, escala=1., tom_ini=.34, sem=1, rug=.24):
    """RGBA (0..1, alfa reto) do cabelo visto pela câmera vi; as malhas escondem o que fica atrás delas"""
    w, h = int(vi.w * escala), int(vi.h * escala); bpy, s = cy._limpa(); v2 = Vista(vi.c, vi.r, vi.u, vi.mm * vi.w, w, h); cy.camera(bpy, s, v2, w, h); cy.mundo(bpy, s, .30); grosso = max(.115, .27 * vi.mm) if grosso is None else grosso
    for i, (v, f) in enumerate(malhas): cy.malha(bpy, s, f'm{i}', v, f, holdout=True)
    n, m, _ = X.shape; r = np.random.default_rng(sem); t = np.linspace(0, 1, m); tom = np.clip(sobe(t, tom_ini, 1.05)[None] * (r.uniform(.05, .85, n) * (.55 + .9 * (np.sin(X[:, 0, 1] / 7.) * np.sin(X[:, 0, 0] / 9. + 1) > .1)))[:, None] + r.normal(0, .035, n)[:, None], 0, 1); tom[n - pelo:] = 0.; o = np.cross(vi.r, vi.u); c = CORES_FIO[cor]
    cy.fios(bpy, s, 'cab', X, grosso, grosso * .30, cy.mat_fio(bpy, c['escuro'], c['claro'], rug=rug, rad=.34), tom, esp); k = (vi.mm * vi.w / 470) ** 2
    ce = vi.c * G([1, 1, 0]) + G([0, 0, 1480.]) if abs(vi.u[2]) > .7 else vi.c; cy.luz(bpy, s, 'k', ce + o * 520 + lado * vi.r * 430 + vi.u * 760, ce, 260, 30000); cy.luz(bpy, s, 'f', ce + o * 900 - lado * vi.r * 620 + vi.u * 40, ce, 900, 2400); cy.luz(bpy, s, 'r', ce - o * 300 - vi.r * 120 + vi.u * 900, ce, 700, 5200)
    with tempfile.TemporaryDirectory() as d: im = cy.render(bpy, s, os.path.join(d, 'c.png'), amostras)
    if escala != 1.: a = im[..., 3:]; q = cv2.resize(np.concatenate([im[..., :3] * a, a], -1), (vi.w, vi.h), interpolation=cv2.INTER_AREA if escala > 1 else cv2.INTER_CUBIC); im = np.concatenate([q[..., :3] / np.maximum(q[..., 3:], 1e-3), q[..., 3:]], -1)
    return np.clip(im[..., [2, 1, 0, 3]], 0, 1).astype(np.float32)


def rumo_fios(vi, X, cel=5):
    """direção do cabelo na folha, tirada dos fios da frente"""
    P_ = X[:, 1:-1].reshape(-1, 3); d = (X[:, 2:] - X[:, :-2]).reshape(-1, 3); u = (P_ - vi.c) @ vi.r / vi.mm + vi.w / 2; v = vi.h / 2 - (P_ - vi.c) @ vi.u / vi.mm; z = (P_ - vi.c) @ vi.o; w, h = vi.w // cel + 1, vi.h // cel + 1; i, j = (u / cel).astype(int), (v / cel).astype(int); k = (i >= 0) & (i < w) & (j >= 0) & (j < h); c = (j * w + i)[k]; z = z[k]; dx, dy = (d[k] @ vi.r), -(d[k] @ vi.u); topo_ = np.full(w * h, -1e9); np.maximum.at(topo_, c, z); f = z > topo_[c] - 7; c = c[f]; n2 = dx[f] ** 2 + dy[f] ** 2 + 1e-9
    a = np.bincount(c, (dx[f] ** 2 - dy[f] ** 2) / n2, w * h).reshape(h, w); b = np.bincount(c, 2 * dx[f] * dy[f] / n2, w * h).reshape(h, w); a, b = (cv2.resize(cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.1), (w * cel, h * cel), interpolation=cv2.INTER_LINEAR)[:vi.h, :vi.w] for q in (a, b)); an = .5 * np.arctan2(b, a); return np.cos(an).astype(np.float32), np.sin(an).astype(np.float32)


def poe(F, vi, im, some=None, raiz=None, tinta=.62, sombra=.34, cor='mulher', traco=.55, vivo=1., fios=None):
    e = F.w / 1300; mm = vi.mm; a = im[..., 3].copy(); C = im[..., :3]; L = C @ G([.30, .59, .11], np.float32); q = a > .5
    if some is not None: a = a * some
    if q.sum() < 50: return
    # pontos soltos longe do cabelo (ruído do render) saem
    n0, rot, st, _ = cv2.connectedComponentsWithStats((im[..., 3] > .06).astype(np.uint8), connectivity=8); peq = st[:, 4] < max(24, 90 * e * e); peq[0] = False; a = np.where(peq[rot], 0, a); q = a > .5
    # fios isolados no contorno: somem no alto da cabeça, ficam leves no resto
    n8 = (a > .55).astype(np.uint8); kk = max(3, int(round(2.2 * e)) * 2 + 1); ab = cv2.morphologyEx(n8, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk))); perto = P.borra(cv2.dilate(ab, np.ones((5, 5), np.uint8)).astype(np.float32), 1.2 * e); zz = vi.c[2] + (vi.h / 2 - np.arange(vi.h) - .5)[:, None] * vi.mm * vi.u[2]; fundo = P.borra((F.img.min(-1) > .93).astype(np.float32), 1.5 * e); guarda = np.where(zz > 1555, .06, .62) if abs(vi.u[2]) > .7 else .4; liso = sobe(P.borra(ab.astype(np.float32), 3.0 * e), .32, .62); alto_ = fundo * (np.where(zz > 1555, 1., 0.) if abs(vi.u[2]) > .7 else 0.); a = a * (1 - fundo) + fundo * a * np.clip(perto + guarda, 0, 1); a = (a * (1 - alto_) + alto_ * np.minimum(np.maximum(a, liso * .9), liso)).astype(np.float32); q = a > .5
    # tom: estica o contraste do render e leva para a paleta, guardando parte da cor original
    lo, hi = np.percentile(L[q], [3, 98.5]); T = np.clip((L - lo) / (hi - lo + 1e-4), 0, 1) ** .92; T = np.where(q, T, P.borra_m(T, q, 3 * e)); am = P.borra(a.astype(np.float32), 1.1 * e); chei = sobe(am, .35, .92); Tb = P.borra((T * a).astype(np.float32), 2.2 * e) / np.maximum(P.borra(a.astype(np.float32), 2.2 * e), 1e-3); T = np.where(a > .02, T * chei + np.clip(.10 + .55 * Tb, 0, .42) * (1 - chei), T); A = getattr(vi, 'A', None); T = T if A is None else np.where((np.abs(A[..., 0]) < 62) & (A[..., 2] > 1518) & (A[..., 2] < 1566) & (A[..., 1] < -78), np.minimum(T, np.where(A[..., 2] > 1543, .36, .30) + .14 * T), T); T = T if raiz is None else T * (1 - raiz) + np.minimum(T, .20 + .22 * T) * raiz; pal = np.stack([np.interp(T, np.linspace(0, 1, 5), [P.hexa(x)[k] for x in CORES_FIO[cor]['tons'][::-1]]) for k in range(3)], -1); m_ = C.mean(-1, keepdims=True); hue = C / np.maximum(m_, 1e-3); vv = (.45 * vivo * chei)[..., None]; base = pal * (1 - vv) + vv * np.clip(hue * pal.mean(-1, keepdims=True), 0, 1)
    # direção dos fios, tirada do próprio desenho
    g = P.borra(T.astype(np.float32), 1. * e); gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3); A_, B_, D_ = (P.borra_m((u).astype(np.float32), q, 5 * e) for u in (gy * gy, -gx * gy, gx * gx)); an = .5 * np.arctan2(2 * B_, A_ - D_); dx, dy = (np.cos(an).astype(np.float32), np.sin(an).astype(np.float32)) if fios is None else rumo_fios(vi, fios, max(3, int(round(4 * e))))
    S = P.risca(dx, dy, 30 * e, 61, .55 * e); S2 = P.risca(dx, dy, 52 * e, 62, 1.1 * e); S3 = P.risca(dx, dy, 90 * e, 63, 2.6 * e); base = base * (1 + .12 * traco * S + .15 * traco * S2 * (.4 + T) + .16 * traco * S3 * (.25 + T))[..., None]
    # tinta fina onde uma mecha passa por cima da outra
    fino = P.borra(T.astype(np.float32), .9 * e) - P.borra(T.astype(np.float32), 3.2 * e); ln = np.clip(-fino * 9 - .22, 0, 1) * q; base = base * (1 - tinta * ln[..., None]); br = np.clip(fino * 8 - .30, 0, 1) * q; base = base + br[..., None] * G([.16, .12, .08], np.float32) * traco
    fraco = (1 - chei)[..., None] * .75; base = base * (1 - fraco) + P.hexa('#5E3D2B') * fraco
    base = np.clip(base * (1 - .05 * (F.grao[..., None] - .4)), 0, 1)
    # sombra do cabelo na pele e na roupa
    if sombra:
        X_, Y_ = np.meshgrid(np.arange(F.w, dtype=np.float32), np.arange(F.h, dtype=np.float32)); d = 7.5 / mm; s1 = cv2.remap(a, X_ - .55 * d, Y_ - d, cv2.INTER_LINEAR); s1 = P.borra(s1.astype(np.float32), 5.5 / mm) * .6 + P.borra(a.astype(np.float32), 3.2 / mm) * .4; pele = (F.img.min(-1) < .93).astype(np.float32); pele = P.borra(pele, 1.5 * e); F.img = F.img * (1 - (s1 * (1 - a) * sombra * pele)[..., None] * (1 - P.hexa('#8A4F38')))
    a = np.where(a > .85, a, P.borra(a.astype(np.float32), .45 * e)); k = np.clip(a * 1.08, 0, 1)[..., None]; F.img = F.img * (1 - k) + base.astype(np.float32) * k


if __name__ == '__main__':
    pass
