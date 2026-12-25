"""Crianças: recém-nascido, lactente e escolar (malha do MakeHuman, CC0) no mesmo palco e no mesmo traço dos adultos."""
from elenco import *
from gente import alisa_l, parte, normais, corta, borda_lisa
P.CORES.update({'pele_bebe': ['#FFE9DC', '#FBD6C2', '#F0B99F', '#CB8B72', '#8E5A48'], 'fralda': ['#FFFFFF', '#F6F5F1', '#E3E0D8', '#BDB8AC', '#8B8578'], 'body': ['#EAF4F1', '#CFE6DF', '#A3C9BE', '#6E9A8E', '#456A60'], 'cab_bebe': ['#D9B48C', '#BC926A', '#96704E', '#6B4D35', '#3F2C1F'], 'cab_crianca': ['#8A6242', '#66462E', '#48301F', '#2E1E14', '#1A110B'], 'manta': ['#E4EEF1', '#C3D8DE', '#97B5BE', '#688993', '#435E67']})


def cria(nome='bebe', nivel=2):
    p = Pessoa(nome, nivel); p.tipo = 'cria'; p.nivel = nivel; p.esc = float(p.v0[:, 2].max() / p.a0[:, 2].max()); return p


def linha_cria(th, nome):
    """altura da linha do cabelo nas coordenadas do rosto"""
    x = np.abs(th); a = [0, .35, .75, 1.05, 1.30, 1.50, 1.62, 1.75, 1.95, 2.15, 2.4, 2.8, 3.15]; h = {'bebe': [1612, 1611, 1606, 1592, 1576, 1560, 1553, 1556, 1552, 1530, 1505, 1492, 1490]}.get(nome, [1602, 1601, 1596, 1582, 1566, 1550, 1543, 1548, 1546, 1520, 1488, 1474, 1472]); return np.interp(x, a, h) + 1.2 * np.sin(th * 17 + 1) + 1. * np.sin(th * 31)


def cabelo_cria(p, alto=2.):
    """touca fina de cabelo (alto em mm reais)"""
    c = G([0, -20., 1551.]); q = p.a0 - c; th = np.arctan2(q[:, 0], -q[:, 1]); d = p.a0[:, 2] - linha_cria(th, p.sexo); ore = (np.abs(p.a0[:, 0]) > 66) & (((p.a0[:, 1] - 12) / 30) ** 2 + ((p.a0[:, 2] - 1511) / 38) ** 2 < 1); v = p.v0.astype(np.float64); u, g = parte(v, p.f, (d > -8) & ~ore); x = v[u]; n = normais(alisa_l(x, g, 8), g); t = P.sobe(d[u], -4, 26); y = x + n * (.15 + alto * t * (1 + .10 * np.sin(th[u] * 9 + p.a0[u, 2] * .10)))[:, None]; p.linha = lambda t_: linha_cria(t_, p.sexo); return [('cabelo', alisa_l(y, g, 3).astype(np.float32), g, p.a0[u].astype(np.float32), p.wi[u], p.wp[u])]


def _pano(p, s, folga, n=14, solto=0.):
    """pano que segue o corpo: fica onde s > 0"""
    y, g, (a0, wi, wp) = corta(p.v0.astype(np.float64), p.f, s, p.a0, p.wi, p.wp); e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c == 1]); y = alisa_l(y, g, n, prende=bd); y = y + normais(y, g) * folga; return alisa_l(y, g, 4, prende=bd).astype(np.float32), g, a0.astype(np.float32), wi, wp


def pesos(p, *nomes): return sum((p.wp * (p.wi == i)).sum(1) for i, n in enumerate(p.ossos) if n.split('.')[0].rstrip('123') in nomes)


def fralda(p, folga=None):
    """fralda alta e fofa: da cintura à virilha"""
    a = p.v0; e = p.esc; ip = p.ix['pelve']; zc, zv = p.cab[p.ix['lombar']][2], p.cab[p.ix['coxa.L']][2]; x = np.abs(a[:, 0]); L = zc - zv; s = np.minimum(zc + .10 * L - a[:, 2], a[:, 2] - (zv - .95 * L + 1.15 * L * P.sobe(x, .30 * p.cab[p.ix['coxa.L']][0], 2.6 * p.cab[p.ix['coxa.L']][0]))); s = np.minimum(s, (.5 - pesos(p, 'braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')) * 60); return [('fralda', *_pano(p, s, (13. * e if folga is None else folga), 40))]


def roupinha(p, tipo='body', manga=.55, folga=None, perna=-9., gola=None):
    """camiseta ou body simples; manga = fração do braço coberta; perna: até onde desce na coxa (fração; -9 = só até o quadril)"""
    a = p.v0; e = p.esc; co, cc = p.cab[p.ix['braco.L']], p.cau[p.ix['braco.L']]; q = a.astype(float).copy(); q[:, 0] = np.abs(q[:, 0]); d = (cc - co) / np.linalg.norm(cc - co); r = (q - co) @ d / np.linalg.norm(cc - co); br = pesos(p, 'braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'); an = pesos(p, 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'); L = np.linalg.norm(cc - co); s = np.where(br > .4, (manga - r) * L, 99.); s = np.minimum(s, (.4 - an) * 60 if manga < 1.05 else (.4 - pesos(p, 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')) * 60); pe = p.cab[p.ix['pescoco']]; s = np.minimum(s, pe[2] + 6 * e + .62 * np.minimum(a[:, 1] - pe[1], 40 * e) - a[:, 2]); base = p.cab[p.ix['lombar']][2] - 1.0 * (p.cab[p.ix['lombar']][2] - p.cab[p.ix['coxa.L']][2]); s = np.minimum(s, a[:, 2] - base)
    if gola is not None:      # botões de cima abertos: um V na frente (meia largura no alto e fundo, em mm)
        u = pe[2] - a[:, 2]; hw = gola[0] * np.clip(1 - u / gola[1], 0, 2.); s = np.minimum(s, np.where(a[:, 1] < p.cab[p.ix['torax2']][1], (np.abs(a[:, 0]) - hw) + 60 * (u > gola[1] + 2), 99.))
    return [(tipo, *_pano(p, s, (7. * e if folga is None else folga), 26))]


def shorts(p, ate=.62, cor='short', folga=None):
    """bermuda: da cintura até uma fração da coxa"""
    a = p.v0; zc = p.cab[p.ix['lombar']][2]; co, cc = p.cab[p.ix['coxa.L']], p.cau[p.ix['coxa.L']]; z = co[2] + ate * (cc[2] - co[2]); s = np.minimum(zc + .1 * (zc - co[2]) - a[:, 2], a[:, 2] - z); s = np.minimum(s, (.5 - pesos(p, 'braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')) * 60); return [(cor, *_pano(p, s, (9. * p.esc if folga is None else folga), 26))]


def veste_cria(p, pecas=(), cab=2., so=None):
    c = Camada(); pv, f = p.pele(); fica = np.ones(len(pv), bool) if so is None else so(p); tira = np.zeros(len(pv), bool); vest = list(pecas) + (cabelo_cria(p, cab) if cab else [])
    for nm, y, g, a, wi, wp in vest:
        if nm == 'cabelo': continue
        if wi is None: continue
        e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, n = np.unique(e, axis=0, return_counts=True); b = np.unique(u[n == 1]); zb = getattr(p, 'barra', None); b = b if zb is None or nm != 'camiseta' else b[y[b][:, 2] > zb + 3]; d, _ = cKDTree(a[b]).query(a, k=1); dd, j = cKDTree(a[d > 30.]).query(p.a0, k=1); tira |= dd < .5
    u, g = parte(pv, f, fica & ~tira); c.junta('pele', pv[u], g, 0, p.a0[u], p.v0[u]); cab_ = so is None or fica[p.a0[:, 2] > 1470].any()
    if cab_:
        for l, (v, fo) in p.olhos().items(): c.junta('olho' + l, v, fo, 0, p.olho0[l][0])
    for nm, y, g, a, wi, wp in vest:
        if wi is None: c.junta(nm, y, g, 0, a); continue
        if so is not None and nm != 'cabelo':
            m = fica[cKDTree(p.a0).query(a, k=1)[1]]
            if not m.any(): continue
            u, g2 = parte(y, g, m); y, g, a, wi, wp = y[u], g2, a[u], wi[u], wp[u]
        if nm == 'cabelo' and not cab_: continue
        w = p.leva(y, wi, wp); c.junta(nm, w if nm == 'cabelo' else borda_lisa(w, g, 12), g, 0, a)
    return c.fecha()


def pinta(F, vi, p, cam, tecido=None, corpele=None, **k):
    from gente import pinta_pessoa
    beb = p.sexo != 'crianca'; o = dict(tom_pele='pele_bebe' if beb else 'pele', cor_cab='cab_bebe' if beb else 'cab_crianca', sobrancelha=.45 if beb else .8, bochecha=.30 if beb else .14, cilios=.45, raio_iris=36. if beb else 32., pupila=.46, cor_labio=.72, sombra=.22, forca_oc=.62, rosto_suave=.6, base=.02, mamilo=False); o.update(k); pt = {'fralda': 'fralda', 'body': 'body', 'camiseta': 'camisa_ele', 'short': 'calca_ele', 'manta': 'manta'}
    def tec(n): r = tecido(n) if callable(tecido) else tecido; return r or pt.get(n, 'tecido')
    return pinta_pessoa(F, vi, p, cam, tecido=tec, corpele=corpele, **o)


def poe_cria(S, p, pecas=(), cab=2., so=None, **k): return S.pessoa(p, veste_cria(p, pecas, cab, so), **k)


def juntas0(p):
    """as juntas nas coordenadas de p.a0 (as da pintura): sem isto, unhas e pregas da mão cairiam no lugar errado"""
    K = cKDTree(p.v0); a, b = np.zeros_like(p.cab, float), np.zeros_like(p.cau, float)
    for i in range(len(p.ossos)):
        w = (p.wp * (p.wi == i)).sum(1) > .5; q = np.nonzero(w)[0]
        if len(q) < 60: q = K.query(.5 * (p.cab[i] + p.cau[i]), 400)[1]
        q = q[::max(1, len(q) // 4000)]; X = np.concatenate([p.v0[q], np.ones((len(q), 1))], 1); M = np.linalg.lstsq(X, p.a0[q], rcond=None)[0]; a[i], b[i] = np.append(p.cab[i], 1) @ M, np.append(p.cau[i], 1) @ M
    p.cab0, p.cau0 = a, b; return p


def penugem(p, cor='#8F6A42', forca=.66, sem=3):
    """cabelo ralo de bebê, pintado na pele: some aos poucos na testa, sem borda de touca. Usar com cab=0 e mais=penugem(p)"""
    g = np.random.default_rng(sem); R1, R2 = g.random(720).astype(np.float32), g.random(1600).astype(np.float32); K = P.hexa(cor); nome = p.sexo
    def val(t, R): n = len(R); t = t * n; i = np.floor(t).astype(int); f = t - i; f = f * f * (3 - 2 * f); return R[i % n] * (1 - f) + R[(i + 1) % n] * f
    def f(c, T, A, sk):
        m = sk & (A[..., 2] > 1470)
        if not m.any(): return c
        a = A[m]; q = a - G([0, -20., 1551.]); th = np.arctan2(q[:, 0], -q[:, 1]); d = a[:, 2] - linha_cria(th, nome); ore = (np.abs(a[:, 0]) > 64) & (((a[:, 1] - 12) / 34) ** 2 + ((a[:, 2] - 1511) / 42) ** 2 < 1)
        k = a - G([0, 34., 1630.]); fi = np.arctan2(k[:, 0], -k[:, 1]) / (2 * np.pi) + .5; ro = np.sqrt(k[:, 0] ** 2 + k[:, 1] ** 2 + .6 * k[:, 2] ** 2); fi = fi + .010 * np.sin(ro / 17.) + .006 * np.sin(ro / 7. + 2); fio = .55 * val(fi, R1) + .45 * val(fi * 1.0 + .3, R2)
        al = P.sobe(d + 16 * (fio - .5), -10, 40) * (.40 + .60 * P.sobe(fio, .22, .72)) * ~ore; al = al * (1 - .25 * P.sobe(ro, 0, 22) * 0); r = c.copy(); r[m] = c[m] * (1 - (forca * al)[:, None] * (1 - K)); return r.astype(np.float32)
    return f


def por_fora(p, peca, z):
    """corta a barra da camiseta na altura z (medida real), para ela sumir dentro da fralda"""
    p.barra = z; nm, y, g, a, wi, wp = peca; y = np.asarray(y, np.float64); y, g, (a, wi, wp) = corta(y, g, y[:, 2] - z, a, wi, wp); return nm, y.astype(np.float32), g, a.astype(np.float32), wi, wp


def cintura(p): zc, zv = p.cab[p.ix['lombar']][2], p.cab[p.ix['coxa.L']][2]; return zc - .10 * (zc - zv)


def fralda_fofa(p, grossa=8.5, passo=1.7):
    """fralda completa, já na pose: cobre da cintura às virilhas, por baixo e atrás, sem vão entre as pernas. É um volume macio em volta do corpo (usar depois de posar o bebê)"""
    from scipy.ndimage import distance_transform_edt, gaussian_filter
    from skimage.measure import marching_cubes
    a = p.v0; e = p.esc / .308; zc, zv, xc = p.cab[p.ix['lombar']][2], p.cab[p.ix['coxa.L']][2], abs(p.cab[p.ix['coxa.L']][0]); x = np.abs(a[:, 0]); meio = (x < 2.5 * e) & (a[:, 2] < zv + 10) & (np.abs(a[:, 1] - p.cab[p.ix['coxa.L']][1]) < 24 * e); zcr = float(a[meio][:, 2].min())
    dentro = zcr - 15 * e; fora = zv + 2 * e; rim = dentro + (fora - dentro) * P.sobe(x, .30 * xc, 2.1 * xc) - 7 * e * P.sobe(a[:, 1] - p.cab[p.ix['coxa.L']][1], 0, 26 * e); m = (a[:, 2] < zc + .10 * (zc - zv)) & (a[:, 2] > rim) & (pesos(p, 'braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo') < .3)
    v = np.asarray(p.pele()[0], float); q = v[m]; lo, hi = q.min(0) - 26 * e, q.max(0) + 26 * e; h = passo * e; n = np.ceil((hi - lo) / h).astype(int); g = [lo[i] + h * np.arange(n[i]) for i in range(3)]; X = np.stack(np.meshgrid(*g, indexing='ij'), -1).reshape(-1, 3); d = cKDTree(q).query(X, distance_upper_bound=24 * e)[0]; d = np.where(np.isfinite(d), d, 24 * e).reshape(n)
    s = d < grossa * e; r = 15 * e / h; gordo = distance_transform_edt(~s) < r; s = distance_transform_edt(gordo) > r; f = gaussian_filter(s.astype(np.float32), 2.2); V, F, _, _ = marching_cubes(f, .5, spacing=(h, h, h)); V = V + lo; F = F[:, ::-1]
    N = normais(V, F); c = q.mean(0); F = F if ((V - c) * N).sum(1).mean() > 0 else F[:, ::-1]; k = cKDTree(q).query(V)[1]; A = p.a0[np.nonzero(m)[0][k]]; return [('fralda', alisa_l(V, F, 6).astype(np.float32), F, A.astype(np.float32), None, None)]
