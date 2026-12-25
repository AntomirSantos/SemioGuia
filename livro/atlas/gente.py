"""Veste e pinta uma Pessoa: pele, olhos, lábios, sobrancelhas, cabelo e roupa, tudo definido no corpo em repouso (serve para qualquer pose)."""
from cena import *; from pessoa import *
from scipy.sparse import coo_matrix, diags
G = np.array  # atalho


def grava_camera(caminho, vi):
    json.dump(dict(c=vi.c.tolist(), r=vi.r.tolist(), u=vi.u.tolist(), mm=vi.mm, w=vi.w, h=vi.h), open(caminho.rsplit('.', 1)[0] + '.json', 'w'))


def parte(v, f, m):
    k = m[f].all(1); u, i = np.unique(f[k], return_inverse=True); return u, i.reshape(-1, 3)


def alisa_l(v, f, n, lam=.55, prende=None):
    e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); e = np.vstack([e, e[:, ::-1]]); A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(v),) * 2).tocsr(); A.data[:] = 1; W = diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
    x = v.astype(np.float64).copy()
    for _ in range(n):
        d = lam * (W @ x - x)
        if prende is not None: d[prende] *= .25
        x += d
    return x


class Rosto:
    """medidas do rosto em repouso, relativas ao meio dos olhos"""
    M = {'male': dict(olho=1574., ox=33., boca=1508.5, bl=30., sup=8.2, inf=10.5, sob=1595., topo=1690., linha=1646.), 'female': dict(olho=1534., ox=33., boca=1465.5, bl=25.5, sup=9.0, inf=11.5, sob=1555., topo=1639., linha=1604.)}
    for _q in ('bebe', 'lactente', 'crianca'): M[_q] = dict(M['female'], bl=23.)


def linha_cabelo(th, sexo):
    """altura da linha do cabelo por ângulo em volta da cabeça (0 = frente, pi = nuca), com recorte irregular"""
    if callable(sexo): return sexo(th)
    if sexo == 'male': a, h = [0, .3, .62, .86, 1.03, 1.17, 1.28, 1.40, 1.62, 1.80, 2.1, 2.6, 3.15], [1650, 1652, 1645, 1624, 1602, 1566, 1562, 1588, 1590, 1566, 1524, 1500, 1496]
    else: a, h = [0, .3, .62, .86, 1.03, 1.17, 1.28, 1.42, 1.62, 1.82, 2.2, 2.7, 3.15], [1607, 1608, 1601, 1584, 1564, 1544, 1541, 1550, 1549, 1522, 1488, 1472, 1470]
    x = np.abs(th); return np.interp(x, a, h) + 1.6 * np.sin(th * 17 + 1) + 1.3 * np.sin(th * 31) + .9 * np.sin(th * 53 + 2)


def cabelo(p, estilo=None, alto=11., baixo=.45, sobe_testa=0., cachos=0., entradas=0.):
    """touca de cabelo: a pele do couro cabeludo afastada para fora"""
    v, f = p.v0.astype(np.float64), p.f; sx = p.sexo; tp = Rosto.M[sx]['topo']; c = G([0, -34., tp - 88]); q = p.a0 - c; th = np.arctan2(q[:, 0], -q[:, 1]); lin = linha_cabelo(th, getattr(p, 'linha', sx)) + sobe_testa * P.sobe(1.0 - np.abs(th), 0, .5) + entradas * np.exp(-((np.abs(th) - .60) / .24) ** 2)
    oz = Rosto.M[sx]['olho'] - 1574; ore = (np.abs(p.a0[:, 0]) > 64) & (((p.a0[:, 1] + 36) / 25.5) ** 2 + ((p.a0[:, 2] - 1557 - oz) / 34.5) ** 2 < 1)
    d = v[:, 2] - lin; m = (v[:, 2] > lin - 11) & ~ore; u, g = parte(v, f, m); x = v[u]; n = normais(alisa_l(x, g, 8), g); t = P.sobe(d[u], -9, 30); lado = 1 - P.sobe(x[:, 2], tp - 78, tp - 14)
    polo = P.sobe(np.hypot(x[:, 0], x[:, 1] + 10), 25, 75); ondas = 1 + polo * (.10 * np.sin(th[u] * 9 + x[:, 2] * .10) + .07 * np.sin(th[u] * 23 - x[:, 2] * .07)); h = (.25 + alto * (1 - baixo * lado) * t) * ondas + cachos * t * (np.sin(x[:, 0] * .62 + 1.3 * np.sin(x[:, 1] * .21)) * np.sin(x[:, 1] * .55 + 1.1 * np.sin(x[:, 2] * .25)) + .6 * np.sin(x[:, 2] * .70 + x[:, 0] * .33)); y = alisa_l(x + n * h[:, None], g, 4 if not cachos else 1)
    pec = [('cabelo', y.astype(np.float32), g, p.a0[u].astype(np.float32), p.wi[u], p.wp[u])]
    if estilo == 'coque':
        th_, ph = np.meshgrid(np.linspace(0, 2 * np.pi, 48), np.linspace(0, np.pi, 24)); r = 33.; ce = G([0, 108., tp - 52]); s = np.stack([np.sin(ph) * np.cos(th_), np.sin(ph) * np.sin(th_), np.cos(ph)], -1).reshape(-1, 3); vv = ce + s * G([r, r * .85, r]); F_ = [[i * 48 + j, i * 48 + (j + 1) % 48, (i + 1) * 48 + j] for i in range(23) for j in range(48)] + [[i * 48 + (j + 1) % 48, (i + 1) * 48 + (j + 1) % 48, (i + 1) * 48 + j] for i in range(23) for j in range(48)]
        k = len(vv); wi = np.zeros((k, p.wi.shape[1]), np.uint8); wi[:, 0] = p.ix['cabeca']; wp = np.zeros((k, p.wi.shape[1]), np.float32); wp[:, 0] = 1; pec.append(('coque', vv.astype(np.float32), G(F_), vv.astype(np.float32), wi, wp))
    return pec


def corta(v, f, s, *at):
    """recorta a malha exatamente na linha s = 0 (fica s > 0), sem serrilhado. at: atributos por vértice (float interpola, inteiro copia)"""
    d = s > 0; k = d[f].sum(1); F0 = f[k == 3]; nv, nf, na, ch, base = [], [], [[] for _ in at], {}, len(v)
    def meio(i, j):  # i dentro, j fora
        q = (i, j)
        if q not in ch: w = s[i] / (s[i] - s[j]); ch[q] = base + len(nv); nv.append(v[i] + w * (v[j] - v[i])); [na[z].append(x[i]) for z, x in enumerate(at)]
        return ch[q]
    for t in f[(k == 1) | (k == 2)]:
        for r in range(3):
            i, j, l = t[r], t[(r + 1) % 3], t[(r + 2) % 3]
            if d[i] and not d[j] and not d[l]: nf.append((i, meio(i, j), meio(i, l))); break
            if d[i] and d[j] and not d[l]: a, b = meio(i, l), meio(j, l); nf += [(i, j, b), (i, b, a)]; break
    V = np.vstack([v, np.array(nv).reshape(-1, 3)]); F_ = np.vstack([F0, np.array(nf, int).reshape(-1, 3)]); u, g = np.unique(F_, return_inverse=True); A = [np.concatenate([x, np.array(y, x.dtype).reshape((-1,) + x.shape[1:])])[u] for x, y in zip(at, na)]; return V[u], g.reshape(-1, 3), A


BARRA = {'camiseta': 905, 'top': 1085, 'pijama': 850}


def borda_lisa(v, f, vezes=16):
    """alisa só a linha da borda do pano já na pose (barra e manga sem serrilhado)"""
    v = v.astype(np.float64).copy(); e = np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, n = np.unique(e, axis=0, return_counts=True); b = u[n == 1]; viz = {}
    for i, j in b: viz.setdefault(i, []).append(j); viz.setdefault(j, []).append(i)
    I = np.array([i for i in viz if len(viz[i]) == 2], int)
    if not len(I): return v.astype(np.float32)
    V2 = np.array([viz[i] for i in I])
    for _ in range(vezes): v[I] += .5 * (.5 * (v[V2[:, 0]] + v[V2[:, 1]]) - v[I])
    return v.astype(np.float32)


def roupa(p, tipo, folga=6., topo=1003.):
    v, f, k = p.a0.astype(np.float64), p.f, p.k; x, y, z = np.abs(v[:, 0]) / k, v[:, 1] / k, v[:, 2] / k; ib = {i: n for i, n in enumerate(p.ossos)}
    mao = np.zeros(len(v)); 
    for i, n in ib.items():
        if n.split('.')[0].rstrip('123') in ('antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'): mao += (p.wp * (p.wi == i)).sum(1)
    bra = mao + sum((p.wp * (p.wi == i)).sum(1) for i, n in ib.items() if n.split('.')[0] == 'braco'); fora = (.25 - mao) * 90; mi = np.minimum.reduce
    if tipo == 'short': hem = np.full(len(z), 655.); ar = getattr(p, 'arregaca', None); hem = hem if ar is None else np.where(v[:, 0] * (1 if ar == 'L' else -1) > 0, np.interp(x, [0, 38, 50, 62, 76, 110, 150, 185], [722, 742, 792, 846, 888, 930, 952, 962]), hem); s = mi([(z - hem) * (1. if ar is None else .8), topo - z, fora, 300 - x]); solto = lambda q: folga + 9 * P.sobe(880 - q[:, 2] / k, 0, 200); n = 26
    elif tipo == 'calca': s = mi([z - 105, topo - z, fora, 300 - x]); solto = lambda q: folga + 10 * P.sobe(850 - q[:, 2] / k, 0, 500); n = 26
    else:
        om = p.cab[p.ix['braco.L']]; co = p.cau[p.ix['braco.L']]; L = np.linalg.norm(co - om); d = (co - om) / L; q = v.copy(); q[:, 0] = np.abs(q[:, 0]); r = (q - om) @ d / L; bz = 42 + (24 if tipo != 'top' else 50) * P.sobe(-y, -30, 45)
        gola = (np.sqrt((x / 71) ** 2 + ((z - 1440) / bz) ** 2) - 1) * 60; gola = np.where(z > 1440, np.minimum(gola, x - 71), gola)
        if tipo == 'pijama': gola = np.minimum(gola, (x - 4 - .60 * (z - 1332)) / 1.17 + 400 * P.sobe(y, -45, 15))
        manga = .52 if tipo in ('camiseta', 'pijama') else -.02; baixo = getattr(p, 'barra', BARRA.get(tipo, 905)); s = mi([z - baixo, 1472 - z, gola, np.where((x > 150) & (bra > .40), (manga - r) * L, 99), np.maximum(230 - x, z - 1050), fora]); solto = lambda q: folga + 7 * P.sobe(1080 - q[:, 2] / k, 0, 170); n = 22
    y_, g, (a0, wi, wp) = corta(p.v0.astype(np.float64), f, s, p.a0, p.wi, p.wp); e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, c_ = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c_ == 1]); y_ = alisa_l(y_, g, n, prende=bd)
    if tipo in ('short', 'calca'):   # tecido solto na frente: sem marcar o corpo
        y2 = alisa_l(y_, g, 90, prende=bd); w = (P.sobe(105 - np.abs(y_[:, 0]) / k, 0, 45) * P.sobe(y_[:, 2] / k, 745, 800) * P.sobe(min(945., topo + 20) - y_[:, 2] / k, 0, 50) * P.sobe(topo - y_[:, 2] / k, 4, 46) * P.sobe(-y_[:, 1] / k, -40, 10))[:, None]; y_ = y_ * (1 - w) + y2 * w; y_[:, 1] -= 5 * w[:, 0]
    nn = normais(y_, g); y_ = y_ + nn * (solto(y_) * (.22 + .78 * P.sobe(topo - y_[:, 2] / k, 0, 26) if topo < 990 else 1.))[:, None]; y_ = alisa_l(y_, g, 4, prende=bd); return [(tipo, y_.astype(np.float32), g, a0.astype(np.float32), wi, wp)]


def monta(p, roupas=('short',), cab='curto', so=None, alto=11., esconde=True, baixo=.45, sobe_testa=0., cachos=0., entradas=0.):
    """Camada pronta da pessoa em sua pose. so: função sobre os pesos/coordenadas para ficar só com um pedaço (mão, perna...)."""
    c = Camada(); pv, f = p.pele(); tirar = np.zeros(len(pv), bool); vest = []
    cima = min([getattr(p, 'barra', BARRA[r]) for r in roupas if r in BARRA and r != 'top'], default=None)   # com blusa solta por fora, o cós fica escondido debaixo dela
    for r in roupas: vest += roupa(p, r, topo=getattr(p, 'cos_', 1003.) if cima is None or r not in ('short', 'calca') else cima + 20.)
    if cab: vest += cabelo(p, None if cab == 'curto' else cab, alto, baixo, sobe_testa, cachos, entradas)
    # a pele por baixo da roupa sai, para não furar o tecido
    if esconde:
        from scipy.spatial import cKDTree
        for nm, y, g, a, wi, wp in vest:
            if nm in ('cabelo', 'coque'): continue
            borda = np.zeros(len(y), int); 
            e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, n = np.unique(e, axis=0, return_counts=True); b = np.unique(u[n == 1]); d, _ = cKDTree(a[b]).query(a, k=1); dent = a[d > getattr(p, 'dentro', 14.)]; dd, _ = cKDTree(dent).query(p.a0, k=1); tirar |= dd < .5
    fica = ~tirar; fica0 = None if so is None else so(p)
    if so is not None: fica &= fica0
    u, g = parte(pv, f, fica); c.junta('pele', pv[u], g, 0, p.a0[u], getattr(p, 'vfoto', p.v0)[u])  # rumo da pele: coordenadas já moldadas
    if so is None or so(p)[p.v0[:, 2] > p.cab[p.ix['cabeca']][2]].any():
        for l, (v, fo) in p.olhos().items(): c.junta('olho' + l, v, fo, 0, p.olho0[l][0])
    for nm, y, g, a, wi, wp in vest:
        if so is not None and nm not in ('cabelo', 'coque'):   # a roupa também é cortada junto com o corpo
            from scipy.spatial import cKDTree
            m = fica0[cKDTree(p.a0).query(a, k=1)[1]]
            if not m.any(): continue
            u, g2 = parte(y, g, m); y, g, a, wi, wp = y[u], g2, a[u], wi[u], wp[u]
        w = p.leva(y, wi, wp); c.junta(nm, borda_lisa(w, g, getattr(p, 'lisa', 16)) if nm in ('short', 'calca', 'camiseta', 'top', 'pijama') else w, g, 0, a)
    return c.fecha()


def campo(A, M, tx, tz, ex=0, ez=2):
    """direção na tela que corresponde ao vetor (tx,tz) do corpo em repouso"""
    a, b = A[..., ex], A[..., ez]; k = 1.2; a, b = P.borra_m(a, M, k), P.borra_m(b, M, k); ax, ay, bx, by = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3), cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3)
    det = ax * by - ay * bx; det = np.where(np.abs(det) < 1e-6, 1e-6, det); dx = (by * tx - ay * tz) / det; dy = (-bx * tx + ax * tz) / det; n = np.sqrt(dx ** 2 + dy ** 2) + 1e-9; return (dx / n).astype(np.float32), (dy / n).astype(np.float32)


PANO_CAI = float(os.environ.get('PANO_CAI', .7))
FIO_A_FIO = .62      # mm por pixel: abaixo disso, desenha cada fio


def _traca(img, X, Y, cor, alfa, esp, luz):
    """desenha as polilinhas (X, Y em pixels, uma por linha) numa camada só e assenta sobre a imagem"""
    H, W = img.shape[:2]
    if not len(X): return img
    m = np.zeros((H, W), np.uint8); q = np.round(np.stack([X, Y], -1) * 16).astype(np.int32); cv2.polylines(m, list(q), False, 255, max(1, int(round(esp))), cv2.LINE_AA, 4); w = (m.astype(np.float32) / 255 * alfa * min(1., max(esp, .45)))[..., None]; return img * (1 - w) + np.clip(P.hexa(cor) * luz, 0, 1) * w


def cachinhos(F, cb, fios, N, mm, g, so, semente=83, passo=1.55, raio=(1.1, 2.5), cores=('#1E1714', '#6E5F55', '#DCD6CE')):
    """cabelo curto e crespo, fio a fio: arcos pequenos deitados na forma da cabeça; g diz quanto de fio branco em cada ponto"""
    H, W = cb.shape; r_ = np.random.default_rng(semente); ys, xs = np.nonzero(cb)
    if len(ys) < 50: return
    d = passo / mm; Y, X = np.mgrid[ys.min():ys.max():d, xs.min():xs.max():d]; Y = (Y + r_.uniform(-.7, .7, Y.shape) * d).ravel(); X = (X + r_.uniform(-.7, .7, X.shape) * d).ravel(); i, j = np.clip(Y, 0, H - 1).astype(int), np.clip(X, 0, W - 1).astype(int); k = cb[i, j] & (r_.random(len(i)) < P.sobe(fios[i, j], .15, .8)); X, Y, i, j = X[k], Y[k], i[k], j[k]; n = len(X)
    a0, va = r_.uniform(0, 2 * np.pi, n), r_.uniform(1.7, 4.4, n) * r_.choice([-1, 1], n); an = a0[:, None] + va[:, None] * np.linspace(0, 1, 10)[None]; rr = (r_.uniform(*raio, n) / mm)[:, None]; a, b = rr * np.cos(an), rr * np.sin(an) * r_.uniform(.6, 1., n)[:, None]; a -= a.mean(1, keepdims=True); b -= b.mean(1, keepdims=True); nn = N[i, j]; q = np.hypot(nn[:, 0], nn[:, 1]) + 1e-6; e1 = np.stack([nn[:, 0] / q, -nn[:, 1] / q], 1); f = np.clip(np.abs(nn[:, 2]), .3, 1)[:, None]
    PX, PY = X[:, None] + a * f * e1[:, :1] - b * e1[:, 1:], Y[:, None] + a * f * e1[:, 1:] + b * e1[:, :1]; br = r_.random(n) < np.clip(g[i, j] * 1.05 - .06, .04, .85); cl = np.where(br, 2, (r_.random(n) < .46).astype(int)); vez = r_.integers(0, 5, n); m = (cb * fios).astype(np.float32); L = P.borra(F.img.mean(-1) * m, 3.5 / mm) / (P.borra(m, 3.5 / mm) + 1e-3); L = np.clip(.80 + .9 * (L - np.median(L[cb])), .55, 1.08)[..., None]; im = F.img.copy(); e = .46 / mm
    for v in range(5):
        for c, al in ((0, .62), (1, .50), (2, .86)): s = (vez == v) & (cl == c); im = _traca(im, PX[s], PY[s], cores[c], al, e, L)
    w = (P.borra(cb.astype(np.float32), .5) * P.sobe(fios, .1, .6) * so)[..., None]; F.img = (F.img * (1 - w) + im * w).astype(np.float32)


def fiozinhos(F, D, fx, fy, mm, g, so, semente=71, passo=1.05, comp=(2.2, 4.4), cores=('#1F1613', '#4A3830', '#DED7CE')):
    """barba curta, fio a fio, na direção (fx, fy) com um pouco de desordem"""
    H, W = D.shape; r_ = np.random.default_rng(semente); ys, xs = np.nonzero(D > .05)
    if len(ys) < 50: return
    d = passo / mm; Y, X = np.mgrid[ys.min():ys.max():d, xs.min():xs.max():d]; Y = (Y + r_.uniform(-.7, .7, Y.shape) * d).ravel(); X = (X + r_.uniform(-.7, .7, X.shape) * d).ravel(); i, j = np.clip(Y, 0, H - 1).astype(int), np.clip(X, 0, W - 1).astype(int); k = r_.random(len(i)) < P.sobe(D[i, j], .08, .95) * .96; X, Y, i, j = X[k], Y[k], i[k], j[k]; n = len(X); an = np.arctan2(fy[i, j], fx[i, j]) + r_.normal(0, .24, n); cu = r_.normal(0, .5, n); u = np.linspace(0, 1, 6)[None]; c = (r_.uniform(*comp, n) / mm)[:, None]; th = an[:, None] + cu[:, None] * u
    PX, PY = X[:, None] + np.cumsum(np.cos(th), 1) * c / 6 - c * .5 * np.cos(an)[:, None], Y[:, None] + np.cumsum(np.sin(th), 1) * c / 6 - c * .5 * np.sin(an)[:, None]; br = r_.random(n) < np.clip(g[i, j] * 1.0 - .04, .03, .8); cl = np.where(br, 2, (r_.random(n) < .30).astype(int)); vez = r_.integers(0, 4, n); im = F.img.copy(); e = .36 / mm; um = np.ones((H, W, 1), np.float32)
    for v in range(4):
        for c_, al in ((0, .80), (1, .60), (2, .80)): s = (vez == v) & (cl == c_); im = _traca(im, PX[s], PY[s], cores[c_], al, e, um)
    F.img = (F.img * (1 - so) + im * so).astype(np.float32) if np.ndim(so) == 0 else (F.img * (1 - so[..., None]) + im * so[..., None]).astype(np.float32)


def pinta_pessoa(F, vi, p, cam, tom_pele='pele', pupila=.40, olhar=(0, 0), iris='iris', some=None, vis=None, corpele=None, extra=None, esclera=None, tecido='tecido', cor_cab='cabelo', cor_labio=.62, bochecha=.12, sobrancelha=1., lapis=.13, linha=.8, hachura=.27, quina=.5, comp=30, escalas=((3, 3), (9, 9), (28, 26)), forca_oc=.74, devolve=False, alfa=None, sombra=.34, mamilo=True, base=0., ganho=1., barba=None, crespo=0., tufo='mecha', grossa=1., degrade=0., grisalho=None, rugas=None, entradas=0., claro=None, cilios=0., dentro=False, rosto_suave=0., raio_iris=28., mat_labio='labio'):
    e = F.w / 1300; Z, N, I = mapas(vi, cam, max(1, int(1.6 * e))); A = vi.A.copy(); M = I >= 0; H, W = M.shape; R = Rosto.M[p.sexo]; k = p.k; nm = {n: i for i, n in enumerate(cam.nomes)}; eh = lambda n: (I == nm[n]) if n in nm else np.zeros((H, W), bool)
    mec = np.isin(I, [i for i, n in enumerate(cam.nomes) if n.startswith(tufo)]); sk = eh('pele'); cb = eh('cabelo') | eh('coque') | mec; Bv = getattr(vi, 'B', None); Bv = None if Bv is None else Bv.copy(); ax, ay, az = A[..., 0], A[..., 1], A[..., 2]; rosto = sk & (az > R['boca'] - 60) & (ay < -40) & (np.abs(ax) < 80); mm = vi.mm
    # olhos: íris e pupila pelo ângulo a partir do olhar
    Rh = p._fk()[0][p.ix['cabeca']]; olho = np.zeros((H, W), bool); ang = np.full((H, W), 180., np.float32)
    for l in 'LR':
        m = eh('olho' + l); olho |= m
        if m.any():
            c = p.olho0[l][0].mean(0); d = A[m] - c; d /= np.linalg.norm(d, axis=1, keepdims=True); g = rot((0, 0, 1), olhar[0] + (olhar[2] if len(olhar) > 2 else 0) * (1 if l == 'L' else -1)) @ rot((1, 0, 0), olhar[1]) @ G([0, -1., 0]); ang[m] = np.degrees(np.arccos(np.clip(d @ g, -1, 1)))
    r_ir, r_pu = raio_iris, raio_iris * pupila
    def mat(n): return 'esclera' if n.startswith('olho') else cor_cab if n in ('cabelo', 'coque') or n.startswith(tufo) else tom_pele if n == 'pele' else (tecido(n) if callable(tecido) else tecido)
    # lábios
    q = np.clip(np.abs(ax) / R['bl'], 0, 1); mz = R['boca'] - 1.6 * q ** 3; cima = mz + R['sup'] * (1 - q ** 1.8) * (1 - .16 * np.exp(-(ax / 3.4) ** 2)); bai = mz - R['inf'] * (1 - q ** 2.6) ** .9
    labio = P.borra((rosto & (az < cima) & (az > bai) & (q < 1)).astype(np.float32), .5 / mm); fr = rosto.astype(np.float32)
    boch = (np.exp(-(((np.abs(ax) - 44) / 19) ** 2 + ((az - R['olho'] + 34) / 17) ** 2)) + .75 * np.exp(-((ax / 13) ** 2 + ((az - R['olho'] + 34) / 12) ** 2))) * fr
    wcab = np.ones((H, W), np.float32); Dbarba = barba(A, sk) if barba is not None and rosto.any() else None
    if cb.any():
        c0 = G([0, -34., R['topo'] - 88]); th_ = np.arctan2(ax, -(ay - c0[1])); dl = az - linha_cabelo(th_, getattr(p, 'linha', p.sexo)) - entradas * np.exp(-((np.abs(th_) - .60) / .24) ** 2); wcab = None
    def corf(c, T):
        if cb.any(): w = np.where(eh('cabelo'), fios, 1.)[..., None]; c = c * w + P.paleta(np.clip(T + .05, 0, 1), tom_pele) * (1 - w)
        if dentro: w = (sk & (np.abs(ax) < R['bl'] + 3) & (np.abs(az - mz) < 17) & (ay > -149.2 + .012 * ax ** 2) & (ay < -60) & (az > R['boca'] - 24))[..., None] * .85; c = c * (1 - w) + P.hexa('#5A2320') * w
        if claro is not None and cb.any(): w = (claro(A) * cb * (.35 + .65 * P.ruido(H, W, 26 * e, 3, 47)))[..., None]; c = c * (1 - w) + P.paleta(np.clip(T + .04, 0, 1), 'cab_claro') * w
        l = (labio * cor_labio)[..., None]; c = c * (1 - l) + P.paleta(np.clip(T, .28, 1), mat_labio) * l; fe = (np.exp(-((az - mz) / .8) ** 2) * P.sobe(R['bl'] + .5 - np.abs(ax), 0, 4) * fr * .62)[..., None]; c = c * (1 - fe * G([.45, .68, .72], np.float32)); c = c * (1 - bochecha * boch[..., None] * G([.03, .55, .5], np.float32))
        if Dbarba is not None: w = (Dbarba * .66)[..., None]; c = c * (1 - w) + (P.paleta(np.clip(T, 0, 1), cor_cab) * .72 + c * .28) * w
        if mamilo and p.sexo == 'male' and 'camiseta' not in nm and 'pijama' not in nm:
            r = np.sqrt((np.abs(ax) / k - 108) ** 2 + (az / k - 1262) ** 2); w = P.sobe(11.5 - r, 0, 2.5) * sk * (ay < 0) * .62; c = c * (1 - w[..., None] * G([.18, .38, .36], np.float32))
        if corpele is not None: c = corpele(c, T, A, sk)
        w = P.sobe(r_ir + 1.2 - ang, 0, 2.4)[..., None]; ir = P.paleta(np.clip(.95 - .45 * P.sobe(ang, r_ir * .55, r_ir) - .25 * P.sobe(r_pu + 6 - ang, 0, 6), 0, 1), iris); c = c * (1 - w) + ir * w
        w = P.sobe(r_pu + .8 - ang, 0, 1.6)[..., None]; c = c * (1 - w) + P.hexa('#1B1513') * w
        if esclera is not None: w = (olho * (1 - P.sobe(r_ir + 1.2 - ang, 0, 2.4)))[..., None]; c = c * (1 - w * (1 - P.hexa(esclera)))
        return c.astype(np.float32)
    # direção do lápis: pele e pano seguem a forma, cabelo segue o penteado
    dx, dy = P.direcao(N, M, 8 * e, padrao=(.17, .985), peso=.03)
    pn = M & ~sk & ~cb & ~olho      # roupa: o traço cai com o pano, sem dar voltas em cada saliência
    if pn.any(): qx, qy = P.direcao(N, M, 26 * e, padrao=(.10, .995), peso=PANO_CAI); dx, dy = np.where(pn, qx, dx).astype(np.float32), np.where(pn, qy, dy).astype(np.float32)
    if cb.any():
        A_, b_ = p._fk(); hc = G([0, 5., R['topo'] - 85]); cr = G([14., 62., R['topo'] - 4]) if 'coque' not in nm else G([0, 118., R['topo'] - 50]); d = A - cr; n = A - hc; n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-6; t = d - (d * n).sum(-1, keepdims=True) * n; t = t @ Rh.T; hx, hy = t @ vi.r, -(t @ vi.u); q_ = np.sqrt(hx ** 2 + hy ** 2) + 1e-6; dx, dy = np.where(cb, hx / q_, dx).astype(np.float32), np.where(cb, hy / q_, dy).astype(np.float32)
        if crespo:
            g_ = (P.ruido(H, W, max(4., 9. / mm), 3, 61) - .5) * np.pi * 2.1 * crespo; co, si = np.cos(g_), np.sin(g_); dx, dy = np.where(cb & ~mec, dx * co - dy * si, dx).astype(np.float32), np.where(cb & ~mec, dx * si + dy * co, dy).astype(np.float32)
        if mec.any() and Bv is not None:
            hx, hy = Bv @ vi.r, -(Bv @ vi.u); q_ = np.sqrt(hx ** 2 + hy ** 2) + 1e-6; dx, dy = np.where(mec, hx / q_, dx).astype(np.float32), np.where(mec, hy / q_, dy).astype(np.float32)
        qs = P.caixa(cb, 14); S = np.zeros((H, W), np.float32); S[qs] = P.risca(dx[qs], dy[qs], (26 if not crespo else 11) * e, 55, .9 * e); fios = (P.sobe(dl + 5 + 2.6 * S, -1.5, 5.5) if not hasattr(p, 'linha') else P.sobe(dl + 2.2 * S, -1., 13)).astype(np.float32); fios = np.where(eh('cabelo'), fios * (1 - degrade * (1 - P.sobe(az, R['topo'] - 108, R['topo'] - 62))), 1).astype(np.float32)
    else: fios = np.ones((H, W), np.float32)
    olho_ = olho | eh('dentes'); pano = M & ~sk & ~cb & ~olho_; lap = np.where(cb, (.40 if not crespo else .22) * fios + .1 * (1 - fios), np.where(olho_, .03, np.where(pano, .10, lapis))).astype(np.float32); hac = np.where(cb, .52 * fios + .2 * (1 - fios), np.where(olho_, .08, np.where(pano, .30, hachura))).astype(np.float32)
    vi.fios = fios
    if rosto_suave: w = 1 - rosto_suave * rosto * (1 - P.sobe(R['boca'] - 34 - az, 0, 20)); lap *= w; hac *= w; d0 = dx, dy; w = 2.4 * P.borra(rosto.astype(np.float32), 6 * e); qx = np.sign(dx * .35 + dy * .94); qx[qx == 0] = 1; dx, dy = dx * qx + w * .35, dy * qx + w * .94; w = np.sqrt(dx ** 2 + dy ** 2) + 1e-6; dx, dy = np.where(cb, d0[0], dx / w), np.where(cb, d0[1], dy / w); dx, dy = dx.astype(np.float32), dy.astype(np.float32)
    if Dbarba is not None: lap *= 1 - .92 * np.clip(Dbarba * 1.6, 0, 1); hac *= 1 - .8 * np.clip(Dbarba * 1.6, 0, 1)
    sp = sombra_projetada(np.where(M, Z, np.nan), mm, alcance=34) * sombra; sp = np.where(olho, np.maximum(sp, .10), sp)
    if extra is not None: sp = np.maximum(sp, extra)
    T = pinta(F, vi, Z, N, I, cam.nomes, mat, vis=vis, alfa=alfa, some=some, hachura=hac, comp=comp, linha=linha, quina=quina, forca_oc=forca_oc, escalas=escalas, suave=8, cisco=46, lapis=lap, fixo=(dx, dy), extra=sp.astype(np.float32), corfun=corf, base=base, ganho=ganho, grupo=lambda n: 0 if n in ('pele', 'cabelo') else 1 + cam.nomes.index(n))
    so = 1. if some is None else some
    # linha dos cílios: escurece a borda de cima do olho, um pouco mais para fora
    if cilios and olho.any():
        o8 = olho.astype(np.uint8); k = max(1, int(round(1.5 / mm))); cimo = np.zeros((H, W), np.float32); cimo[:-k] = o8[k:]; cimo = cimo * (1 - o8) * sk; baixo = np.zeros((H, W), np.float32); j = max(1, int(round(.6 / mm))); baixo[j:] = o8[:-j]; baixo = baixo * (1 - o8) * sk; w = np.clip(P.borra(cimo, .35 / mm) * 1.25 * (.70 + .30 * P.sobe(np.abs(ax), 26, 44)) + .30 * P.borra(baixo, .3 / mm), 0, 1) * cilios * so; F.img = F.img * (1 - w[..., None] * (1 - P.hexa('#2A1A14')))
    # brilho do olho
    for l in 'LR':
        m = eh('olho' + l) & (ang < r_ir)
        if m.sum() > 30:
            ys, xs = np.nonzero(m); r = np.sqrt(m.sum() / np.pi); cv2.circle(F.img, (int(xs.mean() - r * .30), int(ys.mean() - r * .38)), max(1, int(r * .20)), (1., 1., 1.), -1, cv2.LINE_AA)
    if grisalho is not None: print('mm por pixel no médico', round(float(mm), 3))
    perto = mm < FIO_A_FIO and grisalho is not None      # de perto, cabelo e barba do médico são fios de verdade
    if Dbarba is not None and Dbarba.max() > .1 and perto: fx, fy = campo(A, M, .55 * np.clip(ax / 15, -1, 1), np.full_like(ax, -1.)); fiozinhos(F, Dbarba, fx, fy, mm, grisalho(A), so)
    elif Dbarba is not None and Dbarba.max() > .1:
        qs = P.caixa(Dbarba > .02, 20); s = np.sign(ax); fx, fy = campo(A[qs], M[qs], (.55 * np.clip(ax / 15, -1, 1))[qs], np.full_like(ax, -1.)[qs]); d = np.zeros((H, W), np.float32); D = Dbarba[qs]
        for q_, (cp, se) in enumerate(((3.4, 78), (2.4, 79), (2.4, 80))): S = P.risca(fx, fy, cp / mm * .5, se, .62 if mm < .35 else .42); d[qs] = np.maximum(d[qs], P.sobe(S, .30 - .55 * D, 1.5 - .5 * D) * P.sobe(D, .04, .5))
        F.img = F.img * (1 - (d * .80 * so)[..., None] * (1 - P.hexa('#241A15')))
    if grisalho is not None and (cb.any() or Dbarba is not None):
        g_ = grisalho(A)
        if cb.any() and perto and crespo: cachinhos(F, cb & ~mec, fios, N, mm, g_, so)
        elif cb.any():
            qs = P.caixa(cb, 14); S = P.risca(dx[qs], dy[qs], (26 if not crespo else 12) * e, 57, .9 * e); w = np.zeros((H, W), np.float32); w[qs] = P.sobe(S, 1.15 - 1.75 * g_[qs], 2.0 - 1.35 * g_[qs]) * .80; w *= cb * fios * so; F.img = F.img * (1 - w[..., None]) + P.hexa('#D9D2C9') * (F.img * .30 + .72) * w[..., None]
        if Dbarba is not None and Dbarba.max() > .1 and not perto:
            qs = P.caixa(Dbarba > .02, 20); fx, fy = campo(A[qs], M[qs], (.55 * np.clip(ax / 15, -1, 1))[qs], np.full_like(ax, -1.)[qs]); S = P.risca(fx, fy, 3.4 / mm * .5, 83, .62 if mm < .35 else .42); w = np.zeros((H, W), np.float32); w[qs] = P.sobe(S, 1.05 - 1.55 * g_[qs], 1.9 - 1.25 * g_[qs]) * .85; w *= P.sobe(Dbarba, .2, .8) * so; F.img = F.img * (1 - w[..., None]) + P.hexa('#DDD6CD') * (F.img * .30 + .72) * w[..., None]
    if rugas is not None and rosto.any():
        w = P.torto(rugas(A, rosto, mm).astype(np.float32), .5 * e, 40, 93) * so; F.img = F.img * (1 - w[..., None] * (1 - P.hexa('#8C5638')))
    # sobrancelhas: riscos curtos na direção do pelo
    if sobrancelha and rosto.any():
        X = np.abs(ax); t = np.clip((X - 14) / 38, 0, 1); fem = p.sexo == 'female'; zc = R['sob'] + (5.2 if not fem else 6.8) * np.sin(np.pi * (.12 + .80 * t) ** .9) - 4.2 - 2.2 * t ** 2; esp = grossa * np.interp(t, [0, .15, .55, 1], [4.0, 4.8, 3.6, .9] if not fem else [2.6, 3.1, 2.3, .7])
        D = (P.sobe(1.25 - np.abs(az - zc) / esp, 0, .8) * (X > 13) * (X < 53) * P.sobe(X, 13, 18) * rosto).astype(np.float32)
        if D.max() > .2:
            qs = P.caixa(D > .02, 20); s = np.sign(ax); fx, fy = campo(A[qs], M[qs], (s * np.interp(t, [0, .25, .6, 1], [.45, .85, .97, .92]))[qs], np.interp(t, [0, .25, .6, 1], [.89, .52, .10, -.40])[qs]); S = P.risca(fx, fy, 8.5 / mm * .5, 77, .36 / mm * .5 if mm > .3 else .8); d = np.zeros((H, W), np.float32); d[qs] = P.sobe(S, -.55, .75) * D[qs]
            F.img = F.img * (1 - (P.torto(d, .5 * e, 40, 91) * np.minimum(.80 * sobrancelha, .97) * so)[..., None] * (1 - P.hexa('#5B4230')))
    return (Z, N, I, A, T) if devolve else None


# ------------------------------------------------------------ objetos da cena
def bloco(centro, tam, raio=6., R=None, n=5):
    """caixa de cantos arredondados"""
    c, t = G(centro, float), G(tam, float) / 2; r = min(raio, t.min() * .98); u = np.linspace(-np.pi / 2, np.pi / 2, 2 * n); th = np.linspace(0, 2 * np.pi, 8 * n, endpoint=False); U, TH = np.meshgrid(u, th, indexing='ij'); s = np.stack([np.cos(U) * np.cos(TH), np.cos(U) * np.sin(TH), np.sin(U)], -1); sg = np.sign(np.round(s, 6)); sg[..., 2] = np.where(U >= 0, 1, -1)
    # evita cantos degenerados nos eixos
    sg[sg == 0] = 1; v = (s * r + sg * (t - r)).reshape(-1, 3); a, b = len(u), len(th); F_ = []
    for i in range(a - 1):
        for j in range(b): p, q = i * b + j, i * b + (j + 1) % b; F_ += [[p, q, p + b], [q, q + b, p + b]]
    k = len(v); v = np.vstack([v, [0, 0, -t[2]], [0, 0, t[2]]]); F_ += [[k, (j + 1) % b, j] for j in range(b)] + [[k + 1, (a - 1) * b + j, (a - 1) * b + (j + 1) % b] for j in range(b)]
    if R is not None: v = v @ G(R).T
    return v + c, G(F_)


def cano(pts, r, n=80, lados=16):
    return tubo(pts, [r, r], [r, r], n=n, lados=lados)


def anel_membro(p, osso, a, b, folga=5., aperta=.0):
    """faixa em volta de um membro (manguito, fita, garrote): entre as frações a e b do osso"""
    i = p.ix[osso]; h, t = p.cab[i], p.cau[i]; L = np.linalg.norm(t - h); d = (t - h) / L; q = p.v0 - h; s = q @ d / L; r = np.linalg.norm(q - (q @ d)[:, None] * d, axis=1); m = (s > a) & (s < b) & (r < 95 * p.k); m &= sum((p.wp * (p.wi == j)).sum(1) for j, n in enumerate(p.ossos) if n == osso or p.pai[j] == i or j == p.pai[i]) > .5
    u, g = parte(p.v0.astype(np.float64), p.f, m); y = alisa_l(p.v0[u], g, 10); y = y + normais(y, g) * folga; return y.astype(np.float32), g, p.v0[u].astype(np.float32), p.wi[u], p.wp[u]


def veste(c, p, nome, peca): y, g, a, wi, wp = peca; c.junta(nome, p.leva(y, wi, wp), g, 0, a); return c
