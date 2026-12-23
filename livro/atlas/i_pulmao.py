"""Aparelho respiratório: pulmões desenhados à mão sobre a árvore brônquica do atlas."""
import sys, os
from tronco import *
import json
AQ = os.path.dirname(os.path.abspath(__file__)); PLA = os.path.join(AQ, '..', 'pl', ''); IDX = json.load(open(os.path.join(AQ, 'indice.json'))); FI = int(os.environ.get('FINO', 2))
BRO = [k for k, e in IDX.items() if 'bronch' in e['n'].lower() and 'aorta' not in e['n'].lower()]; BE = [k for k in BRO if IDX[k]['a'][0] > 0]; BD = [k for k in BRO if IDX[k]['b'][0] < 6]
P.CORES.update({'corte_p': ['#FCE9E0', '#F3C9BB', '#DD9C8C', '#A8665A', '#6E3E38'], 'cart_c': ['#FBFAF3', '#E4E6E0', '#C2C9C8', '#8E999C', '#58646A'], 'membr_c': ['#F9E6DD', '#ECC6B8', '#CF9A8B', '#96655A', '#5F3E38'], 'bronq': ['#FCFCF6', '#E9ECE3', '#C7CEC5', '#8D9791', '#545F5C']})
LOB_D = dict(todo=[(-45, 1370), (-26, 1354), (-15, 1328), (-12, 1292), (-10, 1255), (-11, 1220), (-14, 1186), (-20, 1160), (-34, 1148), (-52, 1142), (-74, 1134), (-98, 1121), (-118, 1107), (-130, 1101), (-137, 1118), (-137, 1160), (-132, 1200), (-124, 1240), (-111, 1282), (-94, 1322), (-74, 1354), (-59, 1367)],
             horiz=[(-6, 1254), (-40, 1251), (-80, 1246), (-118, 1240), (-140, 1236)], obl=[(-144, 1236), (-122, 1216), (-94, 1186), (-74, 1154), (-62, 1122)])
LOB_E = dict(todo=[(45, 1370), (26, 1354), (15, 1328), (13, 1296), (12, 1268), (17, 1246), (31, 1230), (42, 1210), (43, 1186), (34, 1168), (27, 1150), (32, 1138), (48, 1134), (72, 1128), (98, 1117), (118, 1105), (130, 1099), (138, 1118), (138, 1160), (133, 1200), (125, 1240), (112, 1282), (95, 1322), (75, 1354), (59, 1367)],
             obl=[(146, 1240), (124, 1217), (102, 1190), (84, 1158), (72, 1116)])


def bolhas(H, W, passo, sem):
    """textura de alvéolos: 1 no centro de cada grão, 0 longe"""
    r = np.random.default_rng(sem); g = np.ones((H, W), np.uint8); n = int(H * W / passo ** 2 * 1.1); g[r.integers(0, H, n), r.integers(0, W, n)] = 0; return np.clip(cv2.distanceTransform(g, cv2.DIST_L2, 5) / passo, 0, 1.4).astype(np.float32)


def liso_(pts, n=600, fecha=True):
    from scipy.interpolate import splprep, splev
    q = np.array(pts, float); q = np.vstack([q, q[:1]]) if fecha else q; tck, _ = splprep(q.T, s=0, per=1 if fecha else 0, k=3); return np.stack(splev(np.linspace(0, 1, n), tck), 1)


def _px(t, q): return np.stack([(q[:, 0] - t.xx[0, 0]) / (t.xx[0, 1] - t.xx[0, 0]), (t.zz[0, 0] - q[:, 1]) / t.mm], 1)


def mascara(t, pts): m = np.zeros((t.H, t.W), np.uint8); cv2.fillPoly(m, [np.int32(_px(t, liso_(pts, 900)) * 16)], 1, cv2.LINE_8, 4); return m.astype(bool)


def lado_de(t, pts):
    """separa o plano pela linha: True acima dela"""
    q = liso_(pts, 400, False); q = q[np.argsort(q[:, 0])]; return t.zz > np.interp(t.xx, q[:, 0], q[:, 1])


def perto_de(t, pts): m = np.ones((t.H, t.W), np.uint8); cv2.polylines(m, [np.int32(_px(t, liso_(pts, 900, False)) * 16)], False, 0, 1, cv2.LINE_8, 4); return cv2.distanceTransform(m, cv2.DIST_L2, 5) * t.mm


def relevo(t, todo, lobos_, fiss=(), R=34., H0=30., sulco=5., meia=2.6, amassa=0.):
    """mapas Z, N, I de um órgão desenhado de frente: contorno à mão, volume por inflação, sulcos nas fissuras"""
    d = cv2.distanceTransform(todo.astype(np.uint8), cv2.DIST_L2, 5) * t.mm; d = P.borra(d.astype(np.float32), 2. / t.mm); u = np.clip(d / R, 0, 1); Z = H0 * np.sqrt(np.clip(1 - (1 - u) ** 2, 0, 1))
    for f in fiss: Z = Z - sulco * np.exp(-(perto_de(t, f) / meia) ** 1.3)
    if amassa: Z = Z + amassa * (P.ruido(t.H, t.W, t.W / 7, 4, 12) - .5)
    Z = P.borra(Z.astype(np.float32), .8 / t.mm); gy, gx = np.gradient(Z, t.mm); N = np.dstack([-gx, gy, np.ones_like(Z)]); N /= np.linalg.norm(N, axis=2, keepdims=True); I = np.full((t.H, t.W), -1, int)
    for i, m in enumerate(lobos_): I[m & todo] = i
    return np.where(todo, Z, np.nan).astype(np.float32), N.astype(np.float32), I


def pulmao_d(t, some, cor='pulmao', extra=None):
    m = mascara(t, LOB_D['todo']); ho, ob = lado_de(t, LOB_D['horiz']), lado_de(t, LOB_D['obl']); sup = m & ho; inf = m & ~ob & ~ho; med = m & ~ho & ob; Z, N, I = relevo(t, m, [sup, med, inf], (LOB_D['horiz'], LOB_D['obl']), amassa=3.)
    lin, tomc = lobulos(t.H, t.W, 4.2 / t.mm, 5); lin = P.torto(lin, 2.2 * t.e, 14 * t.e, 90); df = np.minimum(perto_de(t, LOB_D['horiz']), perto_de(t, LOB_D['obl']))
    def cp(c_, T): c_ = c_ * (1 + .035 * tomc[..., None]) * (1 - .13 * lin[..., None] * np.array([.35, .8, .75], np.float32)); k = (1 - P.sobe(df, .3, 2.2))[..., None] * .42; return (c_ * (1 - k) + P.hexa('#8E4B4F') * k).astype(np.float32)
    pinta(t.F, t.vi, Z, N, I, ['lobo_s', 'lobo_m', 'lobo_i'], cor, some=some, hachura=.26, linha=1.05, quina=.6, corfun=cp, lapis=.18, extra=extra); return Z, N, I


def ramos(pecas, m, t, sem=3, niveis=3, r0=1.15, L0=15., longe=4.):
    """continua a árvore além das pontas do atlas, em ramos cada vez mais finos, sempre dentro do pulmão"""
    from poses import tubo_var
    rg = np.random.default_rng(sem); d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) * t.mm; V, F, n0, pont = [], [], 0, []
    dentro = lambda p: (lambda q: d[int(np.clip(q[1], 0, t.H - 1)), int(np.clip(q[0], 0, t.W - 1))])(t.vi.pixel(p))
    for k in pecas:
        v, f = malha(k); c = v.mean(0); cen = np.array([np.sign(c[0]) * 34, -85, 1258.]); i = np.argsort(np.linalg.norm(v - cen, axis=1))[-12:]; a = v[i].mean(0); w = v[np.linalg.norm(v - a, axis=1) < 14]; e = a - w.mean(0)
        if np.linalg.norm(a - cen) > 38 and np.linalg.norm(e) > .5: pont.append((a, e / np.linalg.norm(e)))
    for a, e in pont:
        fila = [(a - e * 1.5, e, r0, L0, 0)]
        while fila:
            p0, e_, r, L, nv = fila.pop(); q = p0 + e_ * L * rg.uniform(.8, 1.15) + rg.normal(0, .8, 3)
            if dentro(q) < longe: q = p0 + (q - p0) * .55
            if dentro(q) < longe * .8: continue
            me = (p0 + q) / 2 + rg.normal(0, .7, 3); v, f = tubo_var([p0, me, q], (r, r * .86, r * .72), 14, 8); V.append(v); F.append(f + n0); n0 += len(v)
            if nv + 1 < niveis:
                for s in (-1, 1): g = np.cross(e_, [0, -1, 0]); g = g / (np.linalg.norm(g) + 1e-6); h = e_ + s * g * rg.uniform(.45, .85) + rg.normal(0, .16, 3); fila.append((q - e_ * .4, h / np.linalg.norm(h), r * .72, L * .74, nv + 1))
    return np.vstack(V), np.vstack(F)


def pulmao_e_corte(t, some):
    """pulmão esquerdo aberto: superfície de corte porosa, com a pleura como borda fina"""
    H, W = t.H, t.W; m = mascara(t, LOB_E['todo']); ob = lado_de(t, LOB_E['obl']); Z, N, I = relevo(t, m, [m & ob, m & ~ob], (LOB_E['obl'],), R=7., H0=5., sulco=3., meia=1.6); d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) * t.mm
    bo, bo2, bo3 = bolhas(H, W, 1.7 / t.mm, 5), P.ruido(H, W, W / 9, 4, 71), bolhas(H, W, 3.6 / t.mm, 8); df = perto_de(t, LOB_E['obl'])
    def cf(c, T): q = P.sobe(np.minimum(d, df), .8, 3.)[..., None]; c = c * (1 - (.20 * np.clip(1.05 - bo * 1.3, 0, 1) + .10 * np.clip(.9 - bo3, 0, 1))[..., None] * q * np.float32([.75, 1., 1.])) * (1 + .09 * (bo2 - .5)[..., None]); a = np.maximum(1 - P.sobe(d, 1.0, 2.6), (1 - P.sobe(df, .5, 1.8)) * m)[..., None]; return (c * (1 - a * .85) + P.hexa('#C9757A') * a * .85).astype(np.float32)
    pinta(t.F, t.vi, Z, N, I, ['lobo_s', 'lobo_i'], 'corte_p', some=some, hachura=.12, linha=1.05, quina=.35, corfun=cf, lapis=.10); return m


def arvore(t, pecas, some, m=None, extras=(), niveis=3):
    c = Camada()
    if m is not None: c.junta('ram', *ramos([k for k in pecas if IDX[k]['v'] < 8], m, t, niveis=niveis), 0)
    for k in list(pecas) + list(extras): c.junta(k, *malha(k), 6)
    c.fecha(); Z, N, I = mapas(t.vi, c); sp = .42 * sombra_projetada(np.where(I >= 0, Z, np.nan), t.mm); pinta(t.F, t.vi, Z, N, I, c.nomes, 'bronq', some=some, hachura=.24, linha=.62, quina=.5, extra=sp.astype(np.float32), lapis=.14, cisco=200, grupo=lambda n: 1); return Z, I


def s80():
    W = H = 1000 * FI; t = Tronco(W, H, (0, -100, 1272), 372); um = np.ones((H, W), np.float32); m = pulmao_e_corte(t, um); so = np.where((t.zz < 1190) & (t.xx > 20), P.sobe(P.borra(cv2.erode(m.astype(np.uint8), np.ones((int(3 / t.mm),) * 2)).astype(np.float32), .4 / t.mm), .3, .7), um).astype(np.float32); arvore(t, BE, so, m, ['FJ2539', 'FJ2541']); pulmao_d(t, um)
    t.orgaos([(['FJ2808', 'FJ2440', 'FJ2772'], 'cart_c')], 1., um, extra=.3); t.fim(PLA + 'i80.png', 1000)


if __name__ == '__main__': globals()[sys.argv[1]]()
