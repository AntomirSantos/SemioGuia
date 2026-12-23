"""Pranchas do tronco: pele, janela, ossos e órgãos do modelo anatômico, de frente ou de costas."""
import time
from gente import *
FIG = [x for x in EL['heart'] if x] + ['FJ2428']
CORON = [x for x in FIG if any(q in IND[x]['n'].lower() for q in ('arter', 'branch', 'trunk of', 'vein'))]
CORACAO = [x for x in FIG if x not in CORON]
VEIAS = ['FJ3645', 'FJ3482', 'FJ3583', 'FJ2966', 'FJ3485', 'FJ3585', 'FJ3486', 'FJ3587']; ARTS = ['FJ3413', 'FJ3411', 'FJ3417', 'FJ3483', 'FJ3479', 'FJ3564', 'FJ3579']
FIGADO = ['FJ2824', 'FJ2823', 'FJ1858', 'FJ2409', 'FJ2820', 'FJ2822', 'FJ2821', 'FJ2818', 'FJ2819', 'FJ2816']
ESTOMAGO, BACO, VESICULA, APENDICE = ['FJ2564'], ['FJ2561'], ['FJ2817'], ['FJ2565']
COLON = ['FJ2567', 'FJ2566', 'FJ2572']; RETO = ['FJ2571']; DELGADO = [k for k, v in IND.items() if 'jejunum' in v['n'].lower() or 'ileum' in v['n'].lower() and 'part' in v['n'].lower()]
RINS = ['FJ3147', 'FJ3145']; BEXIGA = ['FJ3149']; PANCREAS = ['FJ1895']
ESTERNO = ['FJ3178'] + ach('manubrium') + ach('xiphoid'); CLAV = ach('clavicle'); ESCAP = ['FJ3279', 'FJ3384']; UMERO = ['FJ3262', 'FJ3368']
VERT = [k for k, v in IND.items() if 'vertebra' in v['n'].lower() and v['v'] > 3]; DISCO = [k for k in VERT if 'disk' in IND[k]['n'].lower()]; PELVE = ['FJ3152', 'FJ3288', 'FJ3393']; FEMUR = ['FJ3259', 'FJ3365']
NC = set(CARTIL.values())
def costelas(ate=10, de=1): return [k for (l, n), k in COSTELA.items() if de <= n <= ate]
def cart(ate=10): return [k for (l, n), k in CARTIL.items() if n <= ate]
def ponto_osso(k, chave):
    v = malha(k)[0]; return v[np.argmin(chave(v))]
ASIS = {}
for _l, _k in (('L', 'FJ3288'), ('R', 'FJ3152')):
    _v = malha(_k)[0]; _w = _v[(_v[:, 2] > _v[:, 2].max() - 95) & (_v[:, 2] < _v[:, 2].max() - 25)]; ASIS[_l] = _w[np.argmin(_w[:, 1])]
CRISTA = max(malha(k)[0][:, 2].max() for k in PELVE[:2]); UMBIGO = np.array([0, -200., 960.])


import cena
cena._c['FIG1'] = tuple(np.load(os.path.join(AQUI, 'figado.npz'))[k] for k in 'vf') if os.path.exists(os.path.join(AQUI, 'figado.npz')) else None
if cena._c['FIG1']: FIGADO = ['FIG1']


class Tronco:
    def __init__(self, W, H, centro, larg, costas=False, semente=7):
        self.W, self.H = W, H; self.vi = Vista(centro, (-1, 0, 0) if costas else (1, 0, 0), (0, 0, 1), larg, W, H); self.F = P.Folha(W, H, semente); self.mm = self.vi.mm; self.e = W / 1300; self.costas = costas
        self.zz = centro[2] - (np.arange(H) + .5 - H / 2)[:, None] * self.mm * np.ones((1, W)); self.xx = ((np.arange(W) + .5 - W / 2)[None] * self.mm * (-1 if costas else 1) + centro[0]) * np.ones((H, 1))
        self.r1, self.r2 = P.ruido(H, W, W / 26, 5, 3), P.ruido(H, W, W / 18, 4, 4); self.ch = .3 * cerdas(H, W, 7 * self.e, 16, 31) + .7 * cerdas(H, W, 26 * self.e, 5, 32); self.t0 = time.time()
    def px(self, p): return self.vi.pixel(p)
    def frac(self, p): q = self.vi.pixel(np.asarray(p, float)); return float(q[0] / self.W), float(q[1] / self.H)
    def camada(self, nomes, suave=4):
        c = Camada()
        for n in nomes: c.junta(n, *malha(n), suave if not isinstance(suave, dict) else suave.get(n, 4))
        return c.fecha()
    # ---- pele
    def pele(self, z0=916, z1=1406, corte_braco=1176, tom='pele', corfun=None, extra=None, so_mapa=False, bracos=True, lapis=.15):
        v, f = casca_externa(); v, f = recorta(v, f, lambda q: (q[:, 2] > z0 - 30) & (q[:, 2] < z1 + 25)); br = solta(v, f, 1212, lambda c: np.abs(c[:, 0]) > 150); k = (~((br & (v[:, 2] < corte_braco - 8))[f].any(1))) if bracos else ~(br[f].any(1)); c = Camada().junta('pele', v, f[k], 3).fecha()
        self.Zp, self.Np, self.Ip = mapas(self.vi, c, max(1, int(5 * self.e)), int(6000 * self.e ** 2)); zz, xx, ch = self.zz, self.xx, self.ch
        some = np.where(np.abs(xx) > 152, P.sobe(zz - corte_braco - 9 * ch, 0, 5), 1.) * P.sobe(zz - z0 - 10 * ch, 0, 5) * P.sobe(z1 - zz - 9 * ch, 0, 5); self.somep = some.astype(np.float32)
        if so_mapa: return
        pinta(self.F, self.vi, self.Zp, self.Np, self.Ip, ['pele'], tom, some=self.somep, hachura=.34, comp=34, corte=.85, linha=.95, quina=.55, forca_oc=.72, escalas=((6, 5), (20, 14), (55, 40)), suave=9, cisco=120, lapis=lapis, peso=.05, corfun=corfun, extra=extra)
    # ---- janela aberta na parede
    def janela(self, J, dirx=.35):
        from scipy.ndimage import binary_fill_holes
        F, W, H = self.F, self.W, self.H; ch = binary_fill_holes(J > .5) & (J <= .5); J[ch] = 1; self.J = J.astype(np.float32); dx = np.where(self.xx > 0, -dirx, dirx).astype(np.float32); S = P.risca(dx, np.full_like(dx, .937), 30 * self.e, 77, .5 * self.e); T = np.clip(.52 + .14 * (self.r2 - .5), 0, 1); F.tinta(P.paleta(T, 'musculo'), self.J > .01, self.J * .96, borda=.03, fibra=.42 * S); F.lapis(S, T.astype(np.float32) * .8, self.J, .4, corte=.8)
    def janela_costal(self, extra_cima=1290, ate=10, bordas=(.38, .62)):
        """máscara da grade costal (0..1), com borda macia"""
        c = self.camada(costelas(ate) + cart(ate) + ESTERNO if not self.costas else costelas(12) + VERT[:0]); Z, N, I = self.vi.raios(c); fr = ((I >= 0) & (Z > -2) if not self.costas else (I >= 0)).astype(np.uint8); fr = cv2.morphologyEx(fr, cv2.MORPH_CLOSE, np.ones((9, 9))); H = self.H; ys = np.arange(H)[:, None]
        cima = np.where(fr.any(0), fr.argmax(0), H); baixo = np.where(fr.any(0), H - 1 - fr[::-1].argmax(0), -1); j = ((ys >= cima) & (ys <= baixo)).astype(np.uint8); L = np.load(os.path.join(AQUI, 'pulmoes.npz')); lu = Camada().junta('E', L['ve'], L['fe'], 0).junta('D', L['vd'], L['fd'], 0).fecha(); _, _, Iu = self.vi.raios(lu); j |= ((Iu >= 0) & (self.zz > extra_cima)).astype(np.uint8)
        k = int(9 / self.mm) | 1; j = cv2.morphologyEx(j, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); return P.sobe(P.borra(j.astype(np.float32), 1.2 / self.mm) + (self.r1 - .5) * .08, *bordas).astype(np.float32)
    # ---- órgãos
    def orgaos(self, itens, alfa=1., some=None, extra=None, ganho=1.05, lapis=.18, linha=.72, hachura=.28, quina=.55, lobos=True, deforma=None, corfun=None, base=.02, grupo=None, comp=24, devolve=False, vis=None, cisco=40):
        """itens: lista (peças, material). Junta tudo num só conjunto com profundidade correta. 'pulmao' usa os pulmões construídos."""
        c = Camada(); mt = {}
        for ks, m in itens:
            if ks == 'pulmao':
                L = np.load(os.path.join(AQUI, 'pulmoes.npz'))
                for n, a, b in (('PE', 've', 'fe'), ('PD', 'vd', 'fd')): c.junta(n, L[a], L[b], 14); mt[n] = m
                continue
            for k in ks:
                v, f = malha(k); v = v if deforma is None else deforma(k, v); c.junta(k, v, f, 1 if k in CORON else 6); mt[k] = m
        c.fecha(); Z, N, I = mapas(self.vi, c); tipo = np.array([mt[n] for n in c.nomes] + [''])[I]; H, W = self.H, self.W; va = np.isin(tipo, ('arteria', 'veia'))
        if va.any():
            r = int(5 / self.mm) | 1; z = np.where(I >= 0, np.nan_to_num(Z), -300).astype(np.float32); zc = cv2.morphologyEx(z, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))); po = cv2.dilate(((zc - z > 2.2) & va & (I >= 0)).astype(np.uint8), np.ones((3, 3))).astype(bool) & va; po = limpa(po, 6)
            if po.any(): Z2 = np.where(po, np.nan, Z); I2 = np.where(po, -1, I); Z, N, I = tapa(Z2, N, I2, r, 0); tipo = np.array([mt[n] for n in c.nomes] + [''])[I]
        some = np.ones((H, W), np.float32) if some is None else some
        lin, tomc = lobulos(H, W, 4.2 / self.mm, 5) if lobos and (tipo == 'pulmao').any() else (None, None)
        if lin is not None: lin = P.torto(lin, 2.2 * self.e, 14 * self.e, 90)
        def cf(cc, T):
            if lin is not None: q = (tipo == 'pulmao')[..., None]; cc = np.where(q, cc * (1 + .035 * tomc[..., None]) * (1 - .13 * lin[..., None] * np.array([.35, .8, .75], np.float32)), cc)
            if corfun is not None: cc = corfun(cc, T, tipo, c, I)
            return cc.astype(np.float32)
        gr = grupo or (lambda n: 1 if n in CORACAO else 2 if n in ARTS else 3 if n in ('FJ3645', 'FJ3482', 'FJ3583') else 4 if n in FIGADO else 10 + c.nomes.index(n)); sp = (.26 if extra is None else extra) * sombra_projetada(np.where(I >= 0, Z, np.nan), self.mm)
        pinta(self.F, self.vi, Z, N, I, c.nomes, lambda n: mt[n], vis=vis, alfa=np.full((H, W), alfa, np.float32) if np.ndim(alfa) == 0 else alfa.astype(np.float32), some=some.astype(np.float32), hachura=hachura, linha=linha, quina=quina, extra=sp.astype(np.float32), corfun=cf, ganho=ganho, base=base, lapis=lapis, grupo=gr, comp=comp, cisco=cisco); self.Zo_, self.Io_ = Z, I
        return (Z, N, I, c.nomes) if devolve else None
    def coracao(self, some=None, deforma=None, alfa=1., vasos=True, extra=.28, cisco=40):
        def cf(cc, T, tipo, c, I):
            ix = [c.nomes.index(k) for k in CORON if k in c.nomes]; d = cv2.distanceTransform((~np.isin(I, ix)).astype(np.uint8), cv2.DIST_L2, 5) * self.mm; w = (P.sobe(4.6 - d + 3.4 * (self.r1 - .5), 0, 4.2) * (tipo == 'coracao') * .74)[..., None]; return cc * (1 - w) + P.paleta(np.clip(T + .06, 0, 1), 'gordura') * w
        it = [(CORACAO, 'coracao'), (CORON, 'arteria')] + ([(VEIAS, 'veia'), (ARTS, 'arteria'), (['FJ2541'], 'traqueia')] if vasos else [(['FJ2966', 'FJ3645'], 'veia'), (['FJ3413', 'FJ3411'], 'arteria')]); return self.orgaos(it, alfa, some, deforma=deforma, corfun=cf, base=.04, comp=20, lapis=.22, extra=extra, devolve=True, cisco=cisco)
    # ---- ossos
    def ossos(self, nomes, alfa=1., some=None, vis=None, extra=None, linha=.85, longe=True, suave=4, devolve=False, clarear=0., atras=None, lapis=.26, hachura=.34):
        c = self.camada(nomes, suave); Z, N, I = mapas(self.vi, c, max(1, int(3 * self.e))); H, W = self.H, self.W; ex = np.clip((40 - Z) / 150, 0, .5) if longe and not self.costas else np.zeros((H, W)); ex = np.nan_to_num(ex) if extra is None else np.maximum(np.nan_to_num(ex), extra); arco = {CARTIL[l, i]: 5000 + (l == 'left') for l in ('left', 'right') for i in (7, 8, 9, 10)}
        if atras is not None: q = (I >= 0) & (Z > np.where(np.isfinite(atras), atras, -1e4) - 1); vis = q if vis is None else vis & q
        a = np.full((H, W), alfa, np.float32) if np.ndim(alfa) == 0 else np.asarray(alfa, np.float32)
        pinta(self.F, self.vi, Z, N, I, c.nomes, lambda x: 'cartilagem' if x in NC or x in DISCO else 'osso', vis=vis, alfa=a, some=None if some is None else some.astype(np.float32), hachura=hachura, comp=34, linha=linha, extra=ex.astype(np.float32), forca_oc=.45, quina=.6, ao_longo=True, lapis=lapis, base=clarear, grupo=lambda n: arco.get(n, c.nomes.index(n))); self.Zb, self.Ib, self.nb = Z, I, c.nomes
        return (Z, N, I, c.nomes) if devolve else None
    def transparencia(self, I_org, forca=.46, limite=1300, largo=85):
        """alfa das cartilagens e do esterno sobre o coração"""
        r = int(10 / self.mm) | 1; cm = P.borra(cv2.dilate((I_org >= 0).astype(np.uint8) * (np.abs(self.xx) < largo).astype(np.uint8) * (self.zz < limite).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))).astype(np.float32), 9 / self.mm); return cm * forca
    def fim(self, caminho=None, reduz=None):
        if caminho: grava_camera(caminho, self.vi)
        im = acaba(self.F, caminho, reduz=reduz); print(os.path.basename(caminho or ''), im.shape, round(time.time() - self.t0, 1), 's'); return im
