"""Crânio e face: a paciente de frente com os seios da face por transparência, e de perfil com a mandíbula e a junta na frente da orelha."""
from elenco import *
import cena, cv2
from skimage.measure import marching_cubes
P.CORES.update({'seio': ['#FBD9CB', '#F0AC95', '#D8826A', '#A65742', '#63291C']})
qual = sys.argv[1]


def bolhas(esf, k=2.2, passo=.8, off=1.6):
    e = np.array([list(c) + [r] for c, r in esf], np.float32); lo, hi = (e[:, :3] - e[:, 3:] - 6).min(0), (e[:, :3] + e[:, 3:] + 6).max(0); g = [np.arange(a, b, passo) for a, b in zip(lo, hi)]; X = np.stack(np.meshgrid(*g, indexing='ij'), -1).astype(np.float32); ac = np.zeros(X.shape[:3], np.float32)
    for c in e: ac += np.exp(-(np.linalg.norm(X - c[:3], axis=-1) - c[3]) / k)
    v, t, _, _ = marching_cubes(-k * np.log(ac + 1e-9) + off, 0.); return (v * passo + lo).astype(np.float32), t.astype(np.int32)


def fade(S, baixo=.975, cima=None):
    H, W = S.H, S.W; ch = .3 * cena.cerdas(H, W, 7 * S.e, 16, 31) + .7 * cena.cerdas(H, W, 26 * S.e, 5, 32); u = np.linspace(0, 1, H)[:, None] * np.ones((1, W)); return P.sobe(baixo - u - .035 * ch, 0, .02).astype(np.float32)


if qual == 'seios':
    p = mulher(3); de_pe(p, .14); S = cena_(600, 720, (0, -60, 1530), 0, 0, 236); ela(S, p, ('camiseta',), 'preso'); S.pinta(luz=LZ_, amostras=16, some=fade(S, .905)); F, vi, H, W = S.F, S.vi, S.H, S.W
    r = np.random.default_rng(2); c = cena.Camada(); E = []
    for s in (1, -1):
        mx = [((s * (18 + 25 * a + r.normal(0, .8)), -104 + 8 * a, 1517 - 5 * a - (27 - 13 * a) * b + r.normal(0, .8)), 5.6 - 1.2 * a) for a in np.linspace(0, 1, 5) for b in np.linspace(0, 1, 5)]; fr = [((s * (4.5 + 19 * a), -112 + 5 * a, 1549 + h), 4.2) for a, hh in ((0, 21), (.28, 24 if s > 0 else 19), (.55, 18), (.82, 11), (1.05, 4)) for h in np.linspace(0, hh, 5)]
        for n, e in (('max', mx), ('fro', fr)): v, f = bolhas(e); c.junta(n + str(s), v, f, 2)
    c.fecha(); Z, N, I = cena.mapas(vi, c); m = I >= 0
    cena.pinta(F, vi, Z, N, I, c.nomes, lambda n: 'seio', alfa=np.full((H, W), .70, np.float32), hachura=.16, linha=.9, quina=.3); S.salva('face-seios', reduz=int(600 * ESC)); anota('face-seios', fro=G([-19, -127, 1546]), maxi=G([-36, -118, 1488]), froE=G([14, -120, 1562]), maxE=G([33, -112, 1503]))
if qual == 'atm':
    import pickle; GU = '../pl/_atm.pkl'; C = (0, -18, 1530)
    p = mulher(3); de_pe(p, .14); S = cena_(760, 720, C, -90, 0, 299)
    if '-g' in sys.argv: S.F.img = pickle.load(open(GU, 'rb'))
    else:
        import orelha; ela(S, p, ('camiseta',), 'preso'); c = S.cam[0]; CO = (-47.5, 1503.); c['cam'], X_, F_ = orelha.encaixa(p, c['cam'], 'R', centro=CO, esc=.94); c['k']['mais'] = orelha.cor(CO, esc=.94); c['k']['couro_onde'] = lambda A: (P.sobe(np.sqrt(((A[..., 1] + 36) / 25.) ** 2 + ((A[..., 2] - 1506) / 36.) ** 2), 1.02, 1.5) * np.maximum(P.sobe(A[..., 1], -52, -36), P.sobe(A[..., 2], 1546, 1562))).astype(np.float32); S.pinta(luz=LZ_, amostras=16, some=fade(S, .905)); pickle.dump(S.F.img, open(GU, 'wb'))
    F, vi, H, W = S.F, S.vi, S.H, S.W; xx = (np.arange(W) + .5 - W / 2)[None] * vi.mm * np.ones((H, 1)); yy = C[1] - xx; zz = C[2] - (np.arange(H) + .5 - H / 2)[:, None] * vi.mm * np.ones((1, W))
    from corpo_mulher import rosto_novo; leva = lambda v: rosto_novo(v * G([.93, .922, .983]) + G([0, 25.2, 27.6])).astype(np.float32); lum = P.borra(F.img.mean(2), 5 * S.e); pele = P.sobe(lum, .50, .66); ore = 1 - P.sobe(np.sqrt(((yy + 30) / 24.) ** 2 + ((zz - 1514) / 35.) ** 2), .92, 1.06); c = cena.Camada()
    for k in ('FJ3289', 'FJ3386', 'FJ3392'): v, f = cena.malha(k); c.junta(k, leva(v), f, 5)
    c.fecha(); Z, N, I = cena.mapas(vi, c); longe = P.sobe(yy + 142, 0, 26); al = (.62 * pele * (1 - .97 * ore) * np.where(I == 0, 1, .62) * np.where(I == 1, P.sobe(zz, 1497, 1503), 1) * (.35 + .65 * longe)).astype(np.float32); al = P.borra(al, 2 * S.e); Zd = np.where(np.isfinite(Z) & (Z > -12), Z, np.nan); I = np.where(np.isfinite(Zd), I, -1)
    cena.pinta(F, vi, Zd, N, I, c.nomes, lambda n: 'osso', alfa=al, hachura=.22, linha=.95, quina=.5); q = np.sqrt((yy + 61) ** 2 + (zz - 1508) ** 2); g = (np.exp(-(q / 7.) ** 2) * .55)[..., None]; F.img = F.img * (1 - g * (1 - P.hexa('#F0705E')))
    S.salva('face-atm', reduz=int(760 * ESC)); anota('face-atm', fora=G([-60, -61, 1508]), dentro=G([-66, -44, 1506]))
