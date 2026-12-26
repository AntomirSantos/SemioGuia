"""Personagem com a roupa solta pelo Blender (panos prontos em rostos/pano_*.npz)."""
from personagens import *
from scipy.spatial import cKDTree
P.CORES.update({'regata': ['#F3F7F1', '#D5E3D8', '#A9C6B8', '#7FA597', '#547D72', '#34564E'], 'legging': ['#B9C6CF', '#8798A5', '#5F7382', '#43566A', '#2F3F50', '#1E2A38'], 'camiseta': ['#F7F8F6', '#DDE7EA', '#B7CDD4', '#8BA9B4', '#5E7F8C', '#3C5864']})


def alisa_borda(v, f, vezes=24):
    """a borda do pano segue os triângulos e fica serrilhada: alisa só a linha da borda e a faixa vizinha"""
    v = v.astype(np.float64).copy(); e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, n = np.unique(e, axis=0, return_counts=True); b = u[n == 1]; ib = np.unique(b); viz = {i: [] for i in ib}
    for i, j in b: viz[i].append(j); viz[j].append(i)
    I = np.array([i for i in ib if len(viz[i]) == 2]); V2 = np.array([viz[i] for i in I])
    for k in range(vezes): m = .5 * (v[V2[:, 0]] + v[V2[:, 1]]); v[I] += (.55 if k % 2 == 0 else -.0) * (m - v[I])
    return v.astype(np.float32)


def panos(p, nomes):
    r = []
    for nm in nomes: d = np.load(os.path.join(AQUI, '..', 'rostos', f'pano_{nm}.npz')); f = d['f']; v, a = d['v'], d['a']; v2 = alisa_borda(v, f); r.append((nm, v2, f, a + (v2 - v), d['wi'], d['wp']))
    return r


def ergue(q, z0, rolo=9.):
    """camiseta levantada: corta o pano na altura z0 e engrossa a beirada, como um rolinho de tecido"""
    from gente import normais
    nm, y, g, a, wi, wp = q; braco = (np.abs(a[:, 0]) > 172) & (a[:, 2] > 1040); k = (a[:, 2] > z0 + 5 * np.sin(a[:, 0] / 23.)) | braco; g = g[k[g].all(1)]; u, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); y, a, wi, wp = y[u].astype(np.float64), a[u], wi[u], wp[u]; d = a[:, 2] - z0; w = np.where(np.abs(a[:, 0]) > 172, 0, np.sqrt(np.clip(1 - ((d - 13) / 14.) ** 2, 0, 1))); y = y + normais(y, g) * (rolo * w)[:, None]; y = alisa_borda(y.astype(np.float32), g, 40); return nm, y, g, a, wi, wp


def por_cima(w, g, L, h, folga=3.6, voltas=3):
    """a blusa fica por fora da calça: onde o pano de baixo passaria à frente, a blusa é empurrada para fora, com transição suave"""
    from gente import normais as nr
    n = nr(np.asarray(L, float), h); u_ = np.unique(h); L, n = np.asarray(L, float)[u_], n[u_]; K = cKDTree(L); w = np.asarray(w, float).copy(); w0 = w.copy(); e = np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]); m = len(w); cont = np.maximum(np.bincount(e.ravel(), minlength=m), 1)[:, None]
    for _ in range(voltas):
        d, j = K.query(w); s_ = ((w - L[j]) * n[j]).sum(1); lat = np.linalg.norm(w - L[j] - s_[:, None] * n[j], axis=1); k = (d < 34) & (lat < 9) & (s_ < folga); u = np.zeros_like(w); u[k] = n[j[k]] * (folga - s_[k])[:, None]
        if not k.any(): break
        for _ in range(4):      # espalha o empurrão para os vizinhos, sem nunca diminuir onde ele é preciso
            t = np.zeros_like(u); np.add.at(t, e[:, 0], u[e[:, 1]]); np.add.at(t, e[:, 1], u[e[:, 0]]); t /= cont; u = np.where(k[:, None], u, t)
        w = w + u
    return w


def veste_pano(p, nomes, so=None, olhos=True):
    c = Camada(); pv, f = p.pele(); tirar = np.zeros(len(pv), bool); pn = panos(p, nomes); pn = [ergue(q, p.erguida) if getattr(p, 'erguida', None) and q[0] in ('camiseta', 'regata') else q for q in pn]
    for nm, y, g, a, wi, wp in pn:
        e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, n = np.unique(e, axis=0, return_counts=True); b = np.unique(u[n == 1]); T = cKDTree(a[b]); d, _ = T.query(a, k=1); d2, _ = cKDTree(a).query(p.a0, k=1); db, _ = T.query(p.a0, k=1); tirar |= (d2 < 7) & (db > np.where((p.a0[:, 2] > 1330) & (np.abs(p.a0[:, 0]) < 95), 36, np.where((nm == 'regata') & (p.a0[:, 2] > 1215), np.where(p.a0[:, 2] > 1290, 200, 30), 13)))      # na gola a folga deixa ver mais fundo
    fica = ~tirar
    if so is not None: fica &= so(p)
    u, g = parte(pv, f, fica); c.junta('pele', pv[u], g, 0, p.a0[u], getattr(p, 'vfoto', p.v0)[u])
    if olhos:
        for l, (v, fo) in p.olhos().items(): c.junta('olho' + l, v, fo, 0, p.olho0[l][0])
    ms = []
    barra = [np.percentile(q[3][np.abs(q[3][:, 0]) < 120, 2], 1) for q in pn if q[0] in ('camiseta', 'regata')]
    for i, q in enumerate(pn):      # a calça some por baixo da blusa logo acima da barra: o cós não marca a blusa
        if barra and q[0] in ('legging', 'calca', 'short', 'calcao'): g = np.asarray(q[2]); pn[i] = tuple(q[:2]) + (g[~(np.asarray(q[3])[g][:, :, 2] > barra[0] + 45).all(1)],) + tuple(q[3:])
    W = [p.leva(y, wi, wp) for _, y, _, _, wi, wp in pn]
    for i, q in enumerate(pn):
        if q[0] in ('camiseta', 'regata'):
            for j, r in enumerate(pn):
                if r[0] in ('legging', 'calca', 'short', 'calcao'): W[i] = por_cima(W[i], q[2], W[j], r[2])
    for (nm, _, g, a, _, _), w in zip(pn, W): c.junta(nm, w, g, 0, a); ms.append((w, g))
    return c.fecha(), [(pv, f)] + ms
