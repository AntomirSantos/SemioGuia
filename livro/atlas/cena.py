"""Peças prontas e o desenho de uma camada (cor + lápis + nanquim)."""
import sys, json, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from raios import *
import pintura as P
AQUI = os.path.dirname(os.path.abspath(__file__))
IND = json.load(open(os.path.join(AQUI, 'indice.json'))); EL, _ = listas()
def ach(*ks, sem=()): return [k for k, v in IND.items() if all(q in v['n'].lower() for q in ks) and not any(q in v['n'].lower() for q in sem)]
def um(nome): return [k for k, v in IND.items() if v['n'].lower() == nome.lower()][0]
_c = {}
def malha(f):
    if f not in _c: _c[f] = le_obj(f'{OBJ}/{f}.obj')
    return _c[f]
ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth']
COSTELA = {(l, i + 1): um(f'{l} {o} rib') for l in ('left', 'right') for i, o in enumerate(ORD)}
CARTIL = {(l, i + 1): um(f'{l} {o} costal cartilage') for l in ('left', 'right') for i, o in enumerate(ORD[:7])}


def recorta(v, f, fica):
    """mantém só as faces cujos três vértices passam no teste"""
    k = fica(v)[f].all(1); f = f[k]; u, inv = np.unique(f, return_inverse=True); return v[u], inv.reshape(-1, 3)


def tapa(Z, N, I, r=2, furo=0, vista=None):
    """fecha rachaduras finas entre peças do modelo e furos menores que 'furo' pixels"""
    M = I >= 0; k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)); F = cv2.morphologyEx(M.astype(np.uint8), cv2.MORPH_CLOSE, k).astype(bool) & ~M
    if furo:
        q, lab, st, _ = cv2.connectedComponentsWithStats((~M).astype(np.uint8), connectivity=4); pq = st[:, 4] < furo; pq[0] = False; F |= pq[lab] & ~M
    if F.any():
        idx = cv2.distanceTransformWithLabels((~M).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)[1]
        ys, xs = np.nonzero(M); lab = idx[ys, xs]; tab = np.zeros(idx.max() + 1, np.int64); tab[lab] = ys * M.shape[1] + xs; q = tab[idx[F]]
        Z, N, I = Z.copy(), N.copy(), I.copy(); Z[F] = Z.ravel()[q]; N[F] = N.reshape(-1, 3)[q]; I[F] = I.ravel()[q]
        if vista is not None: vista.A = vista.A.copy(); vista.A[F] = vista.A.reshape(-1, 3)[q]
    return Z, N, I


def camada(folha, vista, cam, mat, alfa=1., some=None, cruz=False, hachura=.5, comp=14, linha=1.35, fio=.62, salto=2.2, quina=.35, une=None,
           forca_oc=.62, sombra=None, tomx=1., pegar=False, tremida=2.2, tinta=True, grao=.9, luz=(-.42, .52, .74), escuro=0., corte=1.):
    """Pinta uma camada. mat: peça -> material. some: máscara 0..1 que esfuma as bordas cortadas. sombra: mapa que escurece."""
    Z, N, I = tapa(*vista.raios(cam)); M = I >= 0
    if not M.any(): return (Z, N, I) if pegar else None
    s = folha.s + len(cam.nomes); oc = P.oclusao(Z, M, vista.mm); T = P.tom(N, oc, luz, forca_oc) * tomx - escuro
    if sombra is not None: T = T * (1 - sombra)
    T = np.clip(T, 0, 1); cor = np.zeros(M.shape + (3,), np.float32); mats = [mat(n) if callable(mat) else mat for n in cam.nomes]
    for m in set(mats):
        k = np.isin(I, [i for i, x in enumerate(mats) if x == m]); cor[k] = P.paleta(T[k], m)
    a = alfa if some is None else alfa * some
    if tinta: folha.tinta(cor, M, a, tremida=tremida)
    dx, dy = P.direcao(N, M, 5.5, cruz)
    S = P.risca(dx, dy, comp, s, grao); folha.lapis(S, T, M * (1 if some is None else some), hachura, corte=corte)
    grupos = I if une is None else np.where(M, np.array([une(n) for n in cam.nomes] + [0])[I], -1)
    fo, fi = P.linhas(Z, N, grupos, vista.mm, salto, quina)
    press = P.ruido(*M.shape, 90, 3, s + 5); lado = P.borra(np.clip(-(N[..., 0] * -.5 + N[..., 1] * .6), 0, 1).astype(np.float32), 3)
    L1 = P.traco(fo, linha * (.62 + .6 * press + .5 * lado)); L2 = P.traco(fi, fio * (.5 + .8 * press), .6) * .62
    L = np.maximum(L1, L2) * (1 if some is None else np.clip(some * 1.15 - .15, 0, 1)); folha.caneta(L.astype(np.float32), .88 * (alfa if np.ndim(alfa) == 0 else 1))
    return (Z, N, I) if pegar else None


# ------------------------------------------------------------ peças que faltam no acervo
def tubo(pts, a, b, eixo=(0., -100.), n=60, lados=20):
    """Tubo elíptico ao longo de pontos. a: meia-altura; b: meia-espessura (listas interpoladas)."""
    from scipy.interpolate import CubicSpline
    pts = np.array(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; cs = CubicSpline(s, pts); u = np.linspace(0, s[-1], n)
    c, t = cs(u), cs(u, 1); t /= np.linalg.norm(t, axis=1, keepdims=True)
    o = np.stack([c[:, 0] - eixo[0], c[:, 1] - eixo[1], 0 * u], 1); o -= (o * t).sum(1, keepdims=True) * t; o /= np.linalg.norm(o, axis=1, keepdims=True); k = np.cross(t, o)
    A, B = np.interp(u, np.linspace(0, s[-1], len(a)), a), np.interp(u, np.linspace(0, s[-1], len(b)), b); th = np.linspace(0, 2 * np.pi, lados, endpoint=False)
    V = (c[:, None] + k[:, None] * (A[:, None] * np.cos(th))[..., None] + o[:, None] * (B[:, None] * np.sin(th))[..., None]).reshape(-1, 3); F = []
    for i in range(n - 1):
        for j in range(lados):
            p, q = i * lados + j, i * lados + (j + 1) % lados; F += [[p, q, p + lados], [q, q + lados, p + lados]]
    V = np.vstack([V, c[0], c[-1]]); m = n * lados
    for j in range(lados): F += [[m, (j + 1) % lados, j], [m + 1, (n - 1) * lados + j, (n - 1) * lados + (j + 1) % lados]]
    return V, np.array(F)


# 8ª a 10ª cartilagem: seguem a direção da ponta da costela, curvam para cima e entram na cartilagem de cima
_fim = {8: [(92, -191, 1087), (74, -201, 1100), (60, -206, 1118)], 9: [(103, -170, 1058), (92, -183, 1070), (82, -194, 1089)], 10: [(108, -148, 1031), (101, -162, 1042), (93, -178, 1062)]}
_raio = {8: ([8.5, 8.5, 8, 7, 6], [5, 5, 4.5, 4]), 9: ([7.5, 7.5, 7, 6, 5], [4.5, 4.5, 4, 3.5]), 10: ([6.5, 6.5, 6, 5, 4.5], [4, 4, 3.5, 3])}
for _n in _fim:
    for _l, _s in (('left', 1), ('right', -1)):
        _v, _f = malha(COSTELA[_l, _n]); _p = _v[_v[:, 1].argsort()]; _y = _p[0, 1]; _q0 = _p[(_p[:, 1] < _y + 5)].mean(0); _q1 = _p[(_p[:, 1] > _y + 16) & (_p[:, 1] < _y + 24)].mean(0); _d = _q0 - _q1; _d /= np.linalg.norm(_d)
        _pts = [_q0 - 3 * _d, _q0 + 9 * _d + np.array([0, 0, -1.5])] + [np.array([_s * x, y, z], float) for x, y, z in _fim[_n]]
        _k = f'cart{_n}{_l}'; V_, F_ = tubo(_pts, *_raio[_n]); _c[_k] = (V_, F_); CARTIL[(_l, _n)] = _k
NOME_CART = set(CARTIL.values())


def casca_externa(f='FJ2810'):
    """a pele do acervo tem duas cascas (fora e dentro): fica só a de fora"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    v, t = malha(f); A = coo_matrix((np.ones(len(t) * 3), (np.r_[t[:, 0], t[:, 1], t[:, 2]], np.r_[t[:, 1], t[:, 2], t[:, 0]])), shape=(len(v),) * 2); lab = connected_components(A, False)[1]
    m = lab == np.argmax(np.bincount(lab)); k = m[t].all(1); u, i = np.unique(t[k], return_inverse=True); return v[u], i.reshape(-1, 3)


def solta(v, t, corte_z, teste):
    """tira as partes que, abaixo do corte, ficam soltas do tronco e passam no teste do centro (braços)"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    g = t[(v[:, 2] < corte_z)[t].all(1)]; A = coo_matrix((np.ones(len(g) * 3), (np.r_[g[:, 0], g[:, 1], g[:, 2]], np.r_[g[:, 1], g[:, 2], g[:, 0]])), shape=(len(v),) * 2); lab = connected_components(A, False)[1]
    n = np.bincount(lab); cx = np.stack([np.bincount(lab, v[:, i]) / n for i in range(3)], 1); return teste(cx)[lab] & (v[:, 2] < corte_z)


# ------------------------------------------------------------ luz e texturas de imagem
def sombra_projetada(Z, mm, luz=(-.42, .52, .74), alcance=46, passos=16, macio=5.):
    """0..1: quanto cada ponto é escondido da luz por algo mais perto de quem olha"""
    z = np.where(np.isfinite(Z), Z, -1e3).astype(np.float32); out = np.zeros(z.shape, np.float32); lx, ly, lz = luz
    for i in range(1, passos + 1):
        t = alcance * (i / passos) ** 1.3; dx, dy = lx / lz * t / mm, -ly / lz * t / mm
        q = cv2.warpAffine(z, np.float32([[1, 0, -dx], [0, 1, -dy]]), (z.shape[1], z.shape[0]), flags=cv2.INTER_LINEAR, borderValue=-1e3); out = np.maximum(out, np.clip((q - z - t) / macio, 0, 1))
    return P.borra(out, 1.1 / mm) * np.isfinite(Z)


def lobulos(h, w, passo, semente=5):
    """malha irregular de lóbulos (células de Voronoi): devolve (linha 0..1, tom -1..1)"""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(semente); gy, gx = np.mgrid[-1:h / passo + 2, -1:w / passo + 2]; pts = np.stack([gy.ravel(), gx.ravel()], 1) + r.random((gy.size, 2)) * .95; pts *= passo
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); d, i = cKDTree(pts).query(np.stack([yy.ravel(), xx.ravel()], 1), k=2, workers=4)
    return P.sobe(passo * .16 - (d[:, 1] - d[:, 0]), 0, passo * .14).reshape(h, w).astype(np.float32), (r.random(len(pts)) * 2 - 1)[i[:, 0]].reshape(h, w).astype(np.float32)


def limpa(m, area):
    """apaga traços minúsculos soltos"""
    k, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8); return (st[:, 4] >= area)[lab] & m


def cerdas(h, w, passo, alonga, semente, horizontal=False):
    """ruído esticado, como marcas de cerda de pincel"""
    a = P.ruido(int(h / alonga) + 2 if not horizontal else h, w if not horizontal else int(w / alonga) + 2, passo, 3, semente, .7); return cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC)


def moldura(F, folga=.006, amp=.042, macio=.016, grao=(6, 18), lados='cbed', s=31):
    """a tinta termina em marcas de pincel nos lados pedidos (c cima, b baixo, e esquerda, d direita)"""
    h, w = F.h, F.w; g1, g2 = grao; ch = .4 * cerdas(h, w, g1, 15, s) + .6 * cerdas(h, w, g2, 5, s + 1); cv_ = .4 * cerdas(h, w, g1, 15, s + 10, True) + .6 * cerdas(h, w, g2, 5, s + 11, True); u, v = np.linspace(0, 1, h)[:, None], np.linspace(0, 1, w)[None]; k = h / w
    f = lambda t, c, q: P.sobe(t * q - folga - amp * c, 0, macio); um_ = np.ones((h, w), np.float32); a = (f(u, ch, k) if 'c' in lados else um_) * (f(1 - u, ch, k) if 'b' in lados else um_) * (f(v, cv_, 1) if 'e' in lados else um_) * (f(1 - v, cv_, 1) if 'd' in lados else um_)
    F.img = P.Folha(w, h, F.s).img * (1 - a[..., None]) + F.img * a[..., None]; return F


def mapas(vista, cam, r=2, furo=0): return tapa(*vista.raios(cam), r, furo, vista)


TOM = {}   # luz pronta, calculada no Blender (ver luz.py); vazio = luz simples daqui


def pinta(folha, vista, Z, N, I, nomes, mat, vis=None, alfa=None, some=None, hachura=.42, comp=30, corte=1., linha=.78, fio=.42, salto=2.2, quina=.35, grupo=None, ao_longo=False,
          forca_oc=.62, escalas=((3, 5), (9, 14), (24, 34)), extra=None, corfun=None, luz=(-.42, .52, .74), suave=6., caneta=.92, ganho=1., base=0., cisco=26, lapis=.20, fixo=None, padrao=(.17, .985), peso=.012):
    """Pinta um conjunto já projetado. vis: onde aparece. alfa: mapa de transparência. some: esfuma bordas cortadas. extra: escurece o tom.
    ao_longo: lápis corre ao longo da peça (ossos, vasos); senão acompanha a forma. fixo: campo de direção pronto. lapis: força do lápis de cor."""
    e = folha.w / 1300; M = I >= 0
    if vis is not None: M &= vis
    s = folha.s + len(nomes); oc = P.oclusao(Z, I >= 0, vista.mm, escalas); T = P.tom(N, oc, (luz[0] * -TOM.get('lado', -1), luz[1], luz[2]), forca_oc); T = (T if TOM.get('T') is None else T + (TOM['T'] - T) * TOM.get('peso', .5)) * ganho + base
    if extra is not None: T = T * (1 - extra)
    T = np.clip(T, 0, 1); mats = np.array([mat(n) if callable(mat) else mat for n in nomes]); cor = np.zeros(M.shape + (3,), np.float32)
    for m in set(mats.tolist()):
        k = np.isin(I, np.nonzero(mats == m)[0]) & M; cor[k] = P.paleta(T[k], m)
    if corfun is not None: cor = corfun(cor, T)
    a = np.ones(M.shape, np.float32) if alfa is None else np.asarray(alfa, np.float32)
    if some is not None: a = a * some
    g = np.array([grupo(n) if grupo else i for i, n in enumerate(nomes)] + [0]); fo, fi = P.linhas(Z, N, np.where(I >= 0, g[I], -1), vista.mm, salto, quina); pj = .5 + .5 * P.linhas.peso
    fo, fi = limpa(fo, int(cisco * e)), limpa(fi, int(.8 * cisco * e)); qs = P.caixa(I >= 0)
    if fixo is not None: dx, dy = fixo
    elif ao_longo: dx, dy = P.dir_borda(fo | fi, I >= 0, suave * e)
    else: dx, dy = P.direcao(N, I >= 0, suave * e, padrao=padrao, peso=peso)
    S = np.zeros(M.shape, np.float32); S[qs] = P.risca(dx[qs], dy[qs], comp * e, s, .42 * e); S2 = np.zeros(M.shape, np.float32); S2[qs] = P.risca(dx[qs], dy[qs], .8 * comp * e, s + 1, .62 * e)
    folha.tinta(cor, M, a.astype(np.float32), fibra=(lapis * S * (.45 + 1.1 * (1 - T))).astype(np.float32), tremida=1.1 * e); folha.lapis(S2, T, (M * a).astype(np.float32), hachura, corte=corte, tremida=.8 * e)
    fo &= M | cv2.dilate(M.astype(np.uint8), np.ones((3, 3))).astype(bool); fi &= M
    press = P.ruido(*M.shape, 90 * e, 3, s + 5); lado = P.borra(np.clip(.5 * N[..., 0] - .6 * N[..., 1], 0, 1).astype(np.float32), 3)
    L = np.maximum(P.traco(fo, linha * e * pj * (.6 + .55 * press + .5 * lado)), P.traco(fi, fio * e * (.5 + .8 * press), .6) * .7)
    folha.caneta((L * np.clip(a * 1.2 - .1, 0, 1)).astype(np.float32), caneta, tremida=.8 * e); return T


def acaba(folha, caminho, contraste=.06, cor=1.05, reduz=None):
    x = np.clip(folha.img, 0, 1); lum = x.mean(-1, keepdims=True); x = np.clip(lum + (x - lum) * cor, 0, 1); x = np.where(x < .97, x - contraste * (x * (1 - x)) * 1.6, x); im = (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    if reduz: im = cv2.resize(im, (reduz, int(round(im.shape[0] * reduz / im.shape[1]))), interpolation=cv2.INTER_AREA)
    if caminho: cv2.imwrite(caminho, im)
    return im
