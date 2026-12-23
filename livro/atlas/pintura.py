"""Acabamento de atlas: nanquim marrom, hachura de lápis que segue a forma e aquarela sobre papel creme."""
import numpy as np, cv2

PAPEL = np.array([255, 251, 247], np.float32) / 255
NANQUIM = np.array([92, 60, 42], np.float32) / 255
LAPIS = np.array([104, 66, 44], np.float32) / 255

# do claro (luz) ao escuro (sombra)
CORES = {
    'osso':       ['#FAEFDC', '#EFDCBC', '#DCC097', '#AF8D66', '#745640'],
    'cartilagem': ['#ECE9E5', '#D6D3D1', '#B8B6B8', '#8A898F', '#5B5A61'],
    'pulmao':     ['#F6D9D3', '#E8B8B1', '#D09290', '#A5686A', '#6F4145'],
    'coracao':    ['#F5C3B1', '#E0917E', '#C76B5B', '#9A483E', '#642C27'],
    'arteria':    ['#F2AC9A', '#DA7562', '#BE5243', '#8D352B', '#5A1F1B'],
    'veia':       ['#D9DEE4', '#B5BFCB', '#8D99AA', '#626E80', '#3F4856'],
    'gordura':    ['#FBECC0', '#F1D995', '#DEBB6C', '#B18E48', '#79602F'],
    'pele':       ['#FDEEE1', '#F7DCC7', '#EBC2A3', '#CB9775', '#935F43'],
    'musculo':    ['#F1B9A8', '#DD8F7E', '#C46D5E', '#96463D', '#602A25'],
    'figado':     ['#E9B49E', '#CB8068', '#A85A45', '#7C3B2C', '#4F231A'],
    'viscera':    ['#F9DDCB', '#EFBFA6', '#DC9A80', '#B36F58', '#7B4636'],
    'intestino':  ['#F3D3C0', '#E3AF99', '#CB8A76', '#9D6152', '#69403A'],
    'delgado':    ['#FBE3D6', '#F3C9B8', '#E3A797', '#B87A6C', '#7F4F47'],
    'vesicula':   ['#D9E3B4', '#B5C67E', '#8FA455', '#65773A', '#434F27'],
    'traqueia':   ['#F1F1EA', '#D9DCD3', '#B7BDB4', '#879087', '#57605A'],
    'cabelo':     ['#A88B70', '#7D6149', '#5B4432', '#3F2E21', '#2A1E15'],
    'esclera':    ['#FFFFFF', '#F7F3EF', '#E4DDD8', '#BDB1AB', '#8B7F7A'],
    'iris':       ['#9A7350', '#7A5638', '#5A3D27', '#3E2A1B', '#2A1C12'],
    'pupila':     ['#2B2320', '#221B19', '#1A1513', '#13100E', '#0D0B0A'],
    'labio':      ['#F3C3B4', '#E5A294', '#CF8276', '#A65E55', '#74403A'],
    'dente':      ['#FFFDF8', '#F6EFE2', '#E3D8C6', '#BBAC96', '#8A7B67'],
    'madeira':    ['#F0D9BC', '#DDBB93', '#C39A6E', '#93704A', '#5F452C'],
    'metal':      ['#F3F5F6', '#D3DADD', '#A6B1B6', '#727E84', '#454F54'],
    'lencol':     ['#FFFFFF', '#F0F3F3', '#D9E0E1', '#B0BBBE', '#7D898D'],
    'manguito':   ['#7FA3AE', '#4F7F8D', '#2F6170', '#1C4551', '#0F2C35'],
    'borracha':   ['#8C9296', '#5F666B', '#40474C', '#2B3135', '#1A1E21'],
    'pele2':      ['#F6DDC6', '#E8BF9F', '#D29F7B', '#A97552', '#74492F'],
    'pele3':      ['#D9AE8C', '#BC8A66', '#9A6B4A', '#6F4930', '#48301F'],
    'avental':    ['#FFFFFF', '#F4F6F6', '#DFE5E6', '#B4BFC2', '#7F8B8F'],
    'tecido':     ['#F6F7F8', '#DCE4E8', '#B9C8CF', '#8AA0AB', '#5B717D'],
}


def hexa(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def ruido(h, w, escala, oitavas=4, semente=0, ganho=.5):
    r = np.random.default_rng(semente); out = np.zeros((h, w), np.float32); a = 1.; s = float(escala); tot = 0
    for _ in range(oitavas):
        gh, gw = int(np.ceil(h / s)) + 3, int(np.ceil(w / s)) + 3
        g = r.random((gh, gw), np.float32)
        big = cv2.resize(g, (int(gw * s) + 1, int(gh * s) + 1), interpolation=cv2.INTER_CUBIC)
        out += a * big[int(s):int(s) + h, int(s):int(s) + w]; tot += a; a *= ganho; s /= 2
        if s < 1.2: break
    out /= tot; lo, hi = (float(q) for q in np.percentile(out[::3, ::3], [1, 99])); return np.clip((out - lo) / (hi - lo), 0, 1).astype(np.float32)


def sobe(x, a, b):
    t = np.clip((x - a) / (b - a + 1e-9), 0, 1); return t * t * (3 - 2 * t)


def borra(x, s): return cv2.GaussianBlur(x, (0, 0), float(s)) if s > 0 else x


def borra_m(x, m, s):
    """Desfoque que ignora o vazio."""
    d = borra(m.astype(np.float32), s); y = borra(np.where(m if x.ndim == 2 else m[..., None], x, 0).astype(np.float32), s)
    return y / np.maximum(d if x.ndim == 2 else d[..., None], 1e-4)


def torto(img, amp, escala, semente):
    """Pequena tremida de mão."""
    h, w = img.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    dx = (ruido(h, w, escala, 3, semente) - .5) * 2 * amp; dy = (ruido(h, w, escala, 3, semente + 1) - .5) * 2 * amp
    return cv2.remap(np.asarray(img, np.float32), (X + dx).astype(np.float32), (Y + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def direcao(N, M, suave, cruzada=False, eixo=None, padrao=(.17, .985), peso=.012):
    """Campo de direção do traço: ao longo da forma (ou cruzando), alisado pelo tensor de estrutura."""
    gx, gy = N[..., 0], -N[..., 1]; tx, ty = (gx, gy) if cruzada else (-gy, gx)
    if eixo is not None: tx, ty = eixo
    a, b, c = tx * tx, tx * ty, ty * ty
    a, b, c = (borra_m(q.astype(np.float32), M, suave) for q in (a, b, c))
    # onde a forma é quase plana, o lápis segue uma direção padrão
    a, b, c = a + peso * padrao[0] ** 2, b + peso * padrao[0] * padrao[1], c + peso * padrao[1] ** 2
    ang = .5 * np.arctan2(2 * b, a - c); return np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32)


def risca(dx, dy, comprimento, semente=0, grao=1.0):
    """Convolução de ruído ao longo do campo: vira risco de lápis."""
    h, w = dx.shape; r = np.random.default_rng(semente)
    n = r.random((h, w), np.float32)
    if grao > 0: n = borra(n, grao)
    n = ((n - n.mean()) / n.std()).astype(np.float32)
    X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); acc = n.copy(); peso = 1.
    passo = 1.6; k = max(2, int(comprimento / passo))
    for sg in (1, -1):
        px, py, vx, vy = X.copy(), Y.copy(), dx.copy(), dy.copy()
        for i in range(k):
            px += sg * vx * passo; py += sg * vy * passo
            nx = cv2.remap(dx, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ny = cv2.remap(dy, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            s = np.where(nx * vx + ny * vy < 0, -1, 1).astype(np.float32); vx, vy = nx * s, ny * s
            q = .5 + .5 * np.cos(np.pi * (i + 1) / (k + 1)); acc += q * cv2.remap(n, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); peso += q
    acc /= peso; return (acc - acc.mean()) / (acc.std() + 1e-6)


def oclusao(Z, M, mm, escalas=((3, 5), (9, 14), (24, 34))):
    """Sombra de vizinhança a partir da profundidade: (raio mm, desnível mm)."""
    o = np.zeros(Z.shape, np.float32); z = np.where(M, np.nan_to_num(Z), 0).astype(np.float32)
    for r, d in escalas:
        media = borra_m(z, M, r / mm); o += np.clip((media - z) / d, 0, 1) / len(escalas)
    return np.where(M, o, 0)


def linhas(Z, N, I, mm, salto=2.2, quina=.35, pecas=True):
    """Bordas de silhueta e de quina: devolve (forte, fina) como máscaras de 1 px."""
    M = I >= 0; z = np.where(M, np.nan_to_num(Z), -1e4).astype(np.float32)
    forte = np.zeros(M.shape, bool); fina = np.zeros(M.shape, bool); peso = np.zeros(M.shape, np.float32)
    nz = np.clip(N[..., 2], .12, 1); tol = salto + 1.6 * mm * np.sqrt(1 - nz ** 2) / nz
    for dy, dx in ((0, 1), (1, 0)):
        a = (slice(0, M.shape[0] - dy), slice(0, M.shape[1] - dx)); b = (slice(dy, None), slice(dx, None))
        dz = z[a] - z[b]; lim = np.minimum(tol[a], tol[b])
        e = (np.abs(dz) > lim) & (M[a] | M[b])
        # a linha fica do lado que está na frente
        forte[a] |= e & (dz > 0); forte[b] |= e & (dz < 0)
        q = np.where(M[a] & M[b], sobe(np.abs(dz), lim, lim + 14), 1.).astype(np.float32) * e; peso[a] = np.maximum(peso[a], q); peso[b] = np.maximum(peso[b], q)
        if pecas: fina[a] |= (I[a] != I[b]) & M[a] & M[b] & ~e
        dn = (N[a] * N[b]).sum(-1); fina[a] |= (dn < 1 - quina) & M[a] & M[b] & ~e
    linhas.peso = np.clip(borra(peso, 2.) / np.maximum(borra((peso > 0).astype(np.float32), 2.), 1e-3), 0, 1); return forte, fina


def traco(mascara, raio, suave=.75):
    """Traço com espessura variável e borda macia a partir de uma máscara de 1 px."""
    if not mascara.any(): return np.zeros(mascara.shape, np.float32)
    d = cv2.distanceTransform((~mascara).astype(np.uint8), cv2.DIST_L2, 5); return np.clip((raio + suave - d) / (2 * suave), 0, 1).astype(np.float32)


def tom(N, oc, luz=(-.42, .52, .74), forca_oc=.62):
    L = np.array(luz, np.float32); L /= np.linalg.norm(L)
    d = np.clip(N @ L, -1, 1); meia = np.clip(.5 + .5 * d, 0, 1) ** 1.35; borda = np.clip(N[..., 2], 0, 1) ** .75
    return np.clip((.62 * meia + .42 * borda) * (1 - forca_oc * oc), 0, 1)


def paleta(T, nome):
    c = np.stack([hexa(x) for x in CORES[nome]][::-1]); p = np.linspace(0, 1, len(c)); return np.stack([np.interp(T, p, c[:, k]) for k in range(3)], -1).astype(np.float32)


class Folha:
    def __init__(self, w, h, semente=7):
        self.w, self.h, self.s = w, h, semente
        self.grao = ruido(h, w, 5, 3, semente + 11, .7); self.mancha = ruido(h, w, w / 9, 4, semente + 13)
        self.img = np.ones((h, w, 3), np.float32) * PAPEL * (1 - .022 * (self.grao[..., None] - .4))

    def tinta(self, cor, M, alfa=1., borda=.10, gran=.13, manch=.16, tremida=1.2, luz_papel=None, fibra=None):
        """Aquarela: a cor entra como pigmento sobre o papel, com granulação, mancha e borda molhada."""
        m = M.astype(np.float32); c = cor.astype(np.float32)
        # estende a cor para fora da máscara, para a tremida não puxar branco
        c = np.where(M[..., None], c, borra_m(c, M, 4))
        c, m = torto(c, tremida, 60, self.s + 21), torto(borra(m, .7), tremida, 60, self.s + 21)
        d_in = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)
        dens = 1 + gran * (self.grao - .5) * 2 + manch * (self.mancha - .5) * 2 + borda * np.exp(-(d_in / 3.2) ** 2)
        if fibra is not None: dens = np.clip(dens + fibra, .25, 3)
        tr = np.clip(c / PAPEL, .02, 1) ** dens[..., None]
        a = (m * alfa)[..., None] if np.ndim(alfa) == 0 else (m * torto(alfa.astype(np.float32), tremida, 60, self.s + 21))[..., None]
        base = PAPEL if luz_papel is None else luz_papel
        self.img = self.img * (1 - a) + (base * tr * (1 - .02 * (self.grao[..., None] - .4))) * a
        return self

    def vela(self, cor, alfa):
        """Véu transparente (glacis): multiplica por cima do que já está pintado."""
        tr = np.clip(cor / PAPEL, .02, 1); self.img = self.img * (1 - alfa[..., None] * (1 - tr)); return self

    def lapis(self, S, T, M, forca=.5, cor=LAPIS, corte=1.0, tremida=1.2):
        """Hachura: quanto mais escuro o tom, mais riscos aparecem."""
        esc = np.clip(1 - T, 0, 1); c = sobe(S + 3.0 * (esc - .42), corte - .55, corte + 1.0) * (.25 + .75 * esc) * M
        c = torto(c.astype(np.float32), tremida, 45, self.s + 31) * (1 - .35 * self.grao)
        self.img = self.img * (1 - (c * forca)[..., None] * (1 - cor)); return self

    def caneta(self, L, forca=.9, cor=NANQUIM, tremida=1.1):
        L = np.clip(borra(np.asarray(L, np.float32), self.w / 3200) * 1.25, 0, 1); l = torto(L, tremida, 38, self.s + 41) * (1 - .28 * self.grao); self.img = self.img * (1 - (l * forca)[..., None] * (1 - cor)); return self

    def salva(self, caminho, q=92):
        x = (np.clip(self.img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
        cv2.imwrite(caminho, x, [cv2.IMWRITE_JPEG_QUALITY, q] if caminho.endswith('.jpg') else [])


def dir_borda(corte, M, suave):
    """Direção paralela às bordas da peça (corre ao longo da costela, do vaso, do osso longo)."""
    d = cv2.distanceTransform((M & ~corte).astype(np.uint8), cv2.DIST_L2, 5); d = borra(d, 1.5)
    gx, gy = cv2.Sobel(d, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(d, cv2.CV_32F, 0, 1, ksize=3); a, b, c = gy * gy, -gx * gy, gx * gx
    a, b, c = (borra_m(q.astype(np.float32), M, suave) for q in (a, b, c)); ang = .5 * np.arctan2(2 * b, a - c); return np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32)


def caixa(M, folga=12):
    if not M.any(): return slice(0, 40), slice(0, 40)          # nada desta peça aparece no quadro
    ys, xs = np.nonzero(M.any(1))[0], np.nonzero(M.any(0))[0]; return slice(max(ys[0] - folga, 0), ys[-1] + folga), slice(max(xs[0] - folga, 0), xs[-1] + folga)
