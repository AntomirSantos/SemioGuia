"""Focos de ausculta: tórax de frente com janela para as costelas, os pulmões e o coração."""
import time; t0 = time.time()
from cena import *
W = H = int(os.environ.get('PX', 1300)); LARG = 516.; CENTRO = (0, -100, 1160)
vi = Vista(CENTRO, (1, 0, 0), (0, 0, 1), LARG, W, H); mm = vi.mm; esc = W / 1300
zz = CENTRO[2] - (np.arange(H) + .5 - H / 2)[:, None] * mm * np.ones((1, W)); xx = (np.arange(W) + .5 - W / 2)[None] * mm * np.ones((H, 1))
F = P.Folha(W, H, 7); r1, r2 = (P.ruido(H, W, W / k, 5, s) for k, s in ((26, 3), (18, 4))); ch = .3 * cerdas(H, W, 7 * esc, 16, 31) + .7 * cerdas(H, W, 26 * esc, 5, 32)
# pele
v, f = casca_externa(); v, f = recorta(v, f, lambda q: (q[:, 2] > 900) & (q[:, 2] < 1425)); braco = solta(v, f, 1212, lambda c: np.abs(c[:, 0]) > 150)
pele = Camada().junta('pele', v, f[~((braco & (v[:, 2] < 1168))[f].any(1))], 3).fecha(); Zp, Np, Ip = mapas(vi, pele, int(5 * esc), int(6000 * esc ** 2))
some = np.where(np.abs(xx) > 152, P.sobe(zz - 1176 - 9 * ch, 0, 5), 1.) * P.sobe(zz - 916 - 10 * ch, 0, 5) * P.sobe(1406 - zz - 9 * ch, 0, 5)
# ossos
esterno = ['FJ3178'] + ach('manubrium') + ach('xiphoid'); clav = ach('clavicle'); oss = Camada()
for (l, n), k in COSTELA.items():
    if n <= 10: oss.junta(k, *malha(k), 4)
for k in list(NOME_CART) + esterno + clav: oss.junta(k, *malha(k), 4)
oss.fecha(); Zo, No, Io = mapas(vi, oss, 3); ido = lambda ks: [oss.nomes.index(k) for k in ks]
# vísceras
pul = np.load(os.path.join(AQUI, 'pulmoes.npz')); org = Camada().junta('PE', pul['ve'], pul['fe'], 14).junta('PD', pul['vd'], pul['fd'], 14).junta('dia', *malha('FJ3131'), 10).fecha()
cor_f = EL['heart'] + ['FJ2428']; coron = [x for x in cor_f if any(q in IND[x]['n'].lower() for q in ('arter', 'branch', 'trunk of', 'vein'))]
veias = ['FJ3645', 'FJ3482', 'FJ3583', 'FJ2966', 'FJ3485', 'FJ3585', 'FJ3486', 'FJ3587']; arts = ['FJ3413', 'FJ3411', 'FJ3417', 'FJ3483', 'FJ3479', 'FJ3564', 'FJ3579']
cora = Camada()
for x in dict.fromkeys([q for q in cor_f if q not in coron] + veias + arts + ['FJ2541']): cora.junta(x, *malha(x), 6)
for x in coron: cora.junta(x, *malha(x), 1)
cora.fecha(); Zc, Nc, Ic = mapas(vi, cora); Zv, Nv, Iv = mapas(vi, org)
def mv(x): return 'pulmao' if x in ('PE', 'PD') else 'musculo' if x == 'dia' else 'veia' if x in veias else 'arteria' if x in arts or x in coron else 'traqueia' if x == 'FJ2541' else 'coracao'
tipo = np.array([mv(n) for n in org.nomes] + [''])[Iv]; tipoc = np.array([mv(n) for n in cora.nomes] + [''])[Ic]
# janela
frente = (Io >= 0) & (Zo > -2) & ~np.isin(Io, ido(clav)); fr = cv2.morphologyEx(frente.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))); ys = np.arange(H)[:, None]
cima = np.where(fr.any(0), fr.argmax(0), H); baixo = np.where(fr.any(0), H - 1 - fr[::-1].argmax(0), -1); jan = ((ys >= cima) & (ys <= baixo)).astype(np.uint8)
jan |= ((tipo == 'pulmao') & (zz > 1290)).astype(np.uint8); k = int(9 / mm) | 1; jan = cv2.morphologyEx(jan, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); J = P.sobe(P.borra(jan.astype(np.float32), 1.2 / mm) + (r1 - .5) * .08, .38, .62)
print('preparo', round(time.time() - t0, 1))
pinta(F, vi, Zp, Np, Ip, pele.nomes, 'pele', some=some.astype(np.float32), hachura=.34, comp=34, corte=.85, linha=.95, quina=.55, forca_oc=.72, escalas=((6, 5), (20, 14), (55, 40)), suave=9, cisco=120, lapis=.15, peso=.05)
# parede da janela: músculos intercostais com fibra oblíqua
dx = np.where(xx > 0, -.35, .35).astype(np.float32); Sf = P.risca(dx, np.full_like(dx, .937), 30 * esc, 77, .5 * esc); Tj = np.clip(.52 + .14 * (r2 - .5), 0, 1); F.tinta(P.paleta(Tj, 'musculo'), jan > 0, (J * .96).astype(np.float32), borda=.03, fibra=.42 * Sf); F.lapis(Sf, Tj.astype(np.float32) * .8, (jan * J).astype(np.float32), .4, corte=.8)
# sombras projetadas pelos ossos e pelo coração
alt = np.where(Io >= 0, Zo, -1e3); base = np.maximum(np.where(Iv >= 0, Zv, -1e3), np.where(Ic >= 0, Zc, -1e3)); tudo = np.maximum(base, alt); sp = sombra_projetada(np.where(tudo > -900, tudo, np.nan), mm)
lin, tomc = lobulos(H, W, 4.2 / mm, 5); lin = P.torto(lin, 2.2 * esc, 14 * esc, 90)
arv = Camada()
for x in [q for l in ('left lung', 'right lung') for q in EL[l] if 'bronch' not in IND[q]['n'].lower()]: arv.junta(x, *malha(x), 0)
Za, Na, Ia = vi.raios(arv.fecha()); veia = np.array([('vein' in IND[n]['n'].lower()) for n in arv.nomes] + [False])[Ia]; bd = cv2.Laplacian((Ia >= 0).astype(np.float32), cv2.CV_32F); am = P.borra((Ia >= 0).astype(np.float32), .5 * esc)
def cor_visc(c, T):
    q = (tipo == 'pulmao')[..., None]; c = np.where(q, c * (1 + .035 * tomc[..., None]) * (1 - .13 * lin[..., None] * np.array([.35, .8, .75], np.float32)), c)
    return np.where(q, c * (1 - .10 * am[..., None] * np.array([.75, .50, .25], np.float32)), c).astype(np.float32)
pinta(F, vi, Zv, Nv, Iv, org.nomes, mv, some=(J * np.where(tipo == 'musculo', P.sobe(zz - 1020 - 30 * r1, 0, 30), 1)).astype(np.float32), hachura=.26, linha=.7, quina=.6, extra=(.46 * sp).astype(np.float32), corfun=cor_visc, ganho=1.05, lapis=.18)
# coração, com gordura nos sulcos das coronárias
dc = cv2.distanceTransform((~np.isin(Ic, [cora.nomes.index(k) for k in coron])).astype(np.uint8), cv2.DIST_L2, 5) * mm
def cor_cor(c, T):
    w = (P.sobe(4.6 - dc + 3.4 * (r1 - .5), 0, 4.2) * (tipoc == 'coracao') * .74)[..., None]; return (c * (1 - w) + P.paleta(np.clip(T + .06, 0, 1), 'gordura') * w).astype(np.float32)
cim = P.sobe(1384 - zz - 26 * ch, 0, 6) * P.sobe(78 - np.abs(xx) - 14 * r2, 0, 8); fora = np.where(zz > 1318, np.maximum(cim, J), J)
pinta(F, vi, Zc, Nc, Ic, cora.nomes, mv, some=fora.astype(np.float32), hachura=.30, linha=.72, quina=.5, extra=(.28 * sp).astype(np.float32), base=.04, corfun=cor_cor, comp=20, lapis=.22,
      grupo=lambda n: 1 if mv(n) == 'coracao' else 2 if n in arts else 3 if n in ('FJ3645', 'FJ3482', 'FJ3583') else 10 + cora.nomes.index(n), ganho=1.05, cisco=48)
# ossos da frente, um pouco transparentes sobre o coração
clv = np.isin(Io, ido(clav)); vis = (Io >= 0) & (Zo > np.where(Iv >= 0, Zv, -1e4) - 1.0); longe = np.clip((40 - Zo) / 150, 0, .5)
raio = int(10 / mm) | 1; cm = P.borra(cv2.dilate((Ic >= 0).astype(np.uint8) * (np.abs(xx) < 85).astype(np.uint8) * (zz < 1300).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (raio, raio))).astype(np.float32), 9 / mm)
alfa = 1 - .46 * cm * np.isin(Io, ido(NOME_CART)) - .34 * cm * np.isin(Io, ido(esterno)); alfa = np.where(Zo < -2, .85, alfa) * np.where((zz > 1322) & ~clv, P.sobe(1352 - zz, 0, 16), 1)
arco = {CARTIL[l, i]: 500 + (l == 'left') for l in ('left', 'right') for i in (7, 8, 9, 10)}
pinta(F, vi, Zo, No, Io, oss.nomes, lambda x: 'cartilagem' if x in NOME_CART else 'osso', vis=vis & ((jan > 0) | clv | (Zo > -2)), alfa=alfa.astype(np.float32), hachura=.34, comp=34, linha=.85, extra=np.nan_to_num(longe).astype(np.float32), forca_oc=.45, quina=.6, ao_longo=True, lapis=.26,
      grupo=lambda n: arco.get(n, oss.nomes.index(n)))
acaba(F, '../torax.png', reduz=int(os.environ.get('SAI', W))); np.savez_compressed('torax_mapas.npz', Io=Io, Zo=Zo, nomes=np.array(oss.nomes)); print('total', round(time.time() - t0, 1), 's')
