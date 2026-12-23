"""Fatia: corte anatômico montado com peças desenhadas em milímetros (x para a direita, y para cima) e pintado como prancha de atlas: relevo, lápis, aquarela e nanquim.
Também faz blocos de pele em perspectiva de gabinete (a frente é o corte; em cima aparece a superfície)."""
import os, json, time, cv2, numpy as np, cena, pintura as P
from scipy.interpolate import CubicSpline, PchipInterpolator
G = np.array; AT = os.path.dirname(os.path.abspath(__file__)); PL = os.path.join(AT, '..', 'pl'); FINO = float(os.environ.get('FINO', 2)); ESC = float(os.environ.get('ESC', 1.))
P.CORES.update({
    'epiderme': ['#FBE0CB', '#F2C4A6', '#DFA17F', '#B4745A', '#7A4836'], 'cornea': ['#FFF6E8', '#F8E5CC', '#E8CBA8', '#BD9A76', '#836748'],
    'derme': ['#FBE3DA', '#F5CDC1', '#E8AEA1', '#C07F74', '#83504A'], 'derme_f': ['#F9DAD0', '#F0BFB2', '#DF9E91', '#B47167', '#7A4742'],
    'gordura2': ['#FFF3CB', '#FAE3A1', '#EBC975', '#C49A4A', '#87672E'], 'sangue': ['#E88D7F', '#CF5B4E', '#AE3A33', '#7E2623', '#4C1514'], 'sangue_v': ['#B7C2D6', '#8497B7', '#5E7398', '#435674', '#2A374C'],
    'parede_a': ['#F9CFC2', '#EFA898', '#D97C6C', '#A9534A', '#6C322D'], 'parede_v': ['#D9E1EC', '#B4C2D6', '#8A9DB8', '#62748F', '#3E4B60'], 'intima': ['#FDEBE2', '#F8D5C8', '#E9B3A4', '#BD8174', '#80524A'],
    'soro': ['#FFFDEE', '#FBF6D3', '#EFE5AE', '#CDBE7F', '#978A56'], 'pus': ['#FFF6CF', '#F9E69A', '#E8CB63', '#BC9A3B', '#7F6724'], 'crosta': ['#E7BE77', '#C99246', '#9F6A2C', '#70481F', '#452B12'],
    'nervo': ['#FFF6D2', '#F8E6A6', '#E8CC78', '#BFA04E', '#84692F'], 'medula_o': ['#FBE0C6', '#F3C7A4', '#E0A480', '#B47A5B', '#7A4F3A'], 'osso_e': ['#FCF3E0', '#F3E4C5', '#E0CA9F', '#B69A6E', '#7E6745'],
    'ar': ['#FDFEFE', '#EDF5F8', '#D5E5EC', '#A9C2CD', '#74909D'], 'agua': ['#EAF6FB', '#C9E5F0', '#9ACBDE', '#649EB6', '#3C6E84'], 'mucosa': ['#FBD9D0', '#F0AEA2', '#DB8076', '#AC534C', '#702E2A'], 'lumen': ['#E3A79C', '#C47F75', '#96524B', '#65302C', '#3E1A18'],
    'tumor': ['#E9D3C4', '#CFA896', '#AD7C6B', '#7E5348', '#50332D'], 'pano_az': ['#8FB4C0', '#5B8D9C', '#36697A', '#214A58', '#122F3A'], 'verde_l': ['#D8EBC4', '#A9CC8C', '#76A45A', '#4C7438', '#2C4721'], 'cinza_e': ['#EAE3DE', '#D3C7C0', '#B3A39B', '#847570', '#564B48'], 'branca': ['#FFFCF4', '#F7F0E1', '#E5D9C2', '#BBAC92', '#85775F'],
    'cartil': ['#EFF4F6', '#D5E1E6', '#B0C4CC', '#7F969F', '#546871'], 'tendao': ['#FFF8E9', '#F5E7CB', '#E0CBA3', '#B39C73', '#7A6848'], 'trombo': ['#A8655C', '#7E3B36', '#5C2524', '#3E1718', '#240C0E'], 'placa_g': ['#FFF1B8', '#F6DB82', '#DFB950', '#AD8730', '#74581D'],
})


class Mm:
    def __init__(s, mm): s.mm = mm


class Fatia:
    def __init__(s, W, H, larg, centro=(0., 0.), semente=7, fino=None):
        s.k = FINO if fino is None else fino; s.W0, s.H0 = W, H; s.W, s.H = int(round(W * s.k * ESC)), int(round(H * s.k * ESC)); s.mm = larg / s.W; s.e = s.W / 1300; s.c = centro; s.t0 = time.time(); s.F = P.Folha(s.W, s.H, semente); s.sem = semente
        x = centro[0] + (np.arange(s.W, dtype=np.float32) + .5 - s.W / 2) * s.mm; y = centro[1] - (np.arange(s.H, dtype=np.float32) + .5 - s.H / 2) * s.mm; s.X, s.Y = np.meshgrid(x, y); s.limpa()

    def limpa(s):
        """recomeça a pilha de peças (para pintar outra camada por cima)"""
        s.h = np.zeros((s.H, s.W), np.float32); s.I = np.full((s.H, s.W), -1, np.int32); s.pec = []; s.dx = np.zeros((s.H, s.W), np.float32); s.dy = np.zeros((s.H, s.W), np.float32); s.N0 = None; s.zz = np.zeros((s.H, s.W), np.float32); return s
    def px(s, q): q = np.asarray(q, float); return np.stack([(q[..., 0] - s.c[0]) / s.mm + s.W / 2 - .5, -(q[..., 1] - s.c[1]) / s.mm + s.H / 2 - .5], -1)
    def frac(s, q): p = s.px(q); return float((p[0] + .5) / s.W), float((p[1] + .5) / s.H)

    # ---- formas (máscaras)
    def curva(s, pts, n=300, liso=True, fecha=False):
        q = G(pts, float)
        if fecha: q = np.vstack([q, q[:1]])
        t = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(q[:, :2], axis=0), axis=1), 1e-6))]; u = np.linspace(0, t[-1], n)
        if not liso or len(q) < 3: return np.stack([np.interp(u, t, q[:, i]) for i in range(q.shape[1])], 1)
        return CubicSpline(t, q, bc_type='periodic' if fecha else 'not-a-knot' if len(q) > 3 else 'natural')(u)
    def enche(s, q): m = np.zeros((s.H, s.W), np.uint8); cv2.fillPoly(m, [np.round(s.px(q) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m > 127
    def poli(s, pts, liso=True, n=400): return s.enche(s.curva(pts, n, True, True) if liso else G(pts, float))
    def elip(s, c, a, b=None, g=0.): b = a if b is None else b; r = np.radians(g); u, v = s.X - c[0], s.Y - c[1]; return ((u * np.cos(r) + v * np.sin(r)) / a) ** 2 + ((-u * np.sin(r) + v * np.cos(r)) / b) ** 2 <= 1
    def faixa(s, baixo, cima):
        """entre duas curvas y(x): função, número ou lista de pontos"""
        f = lambda q: q(s.X) if callable(q) else np.full_like(s.X, q) if np.ndim(q) == 0 else PchipInterpolator(*G(q, float).T, extrapolate=True)(s.X[0])[None].astype(np.float32) * np.ones((s.H, 1), np.float32)
        return (s.Y >= f(baixo)) & (s.Y <= f(cima))
    def tubo(s, pts, r, n=260, liso=True):
        """linha grossa; r: número ou lista de raios (mm) ao longo do caminho"""
        c = s.curva(pts, n, liso); rr = np.full(n, float(r)) if np.ndim(r) == 0 else np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r); m = np.zeros((s.H, s.W), np.uint8); q = s.px(c)
        for a, b in zip(q, rr): cv2.circle(m, tuple(np.round(a * 16).astype(int).tolist()), max(1, int(round(b / s.mm * 16))), 255, -1, cv2.LINE_AA, 4)
        return m > 127
    def dentro(s, m): return cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) * s.mm
    def fora(s, m): return cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) * s.mm
    def engorda(s, m, r): return s.fora(m) < r
    def encolhe(s, m, r): return s.dentro(m) > r
    def macio(s, m, r): return P.borra(m.astype(np.float32), r / s.mm) > .5
    def guia(s, pts, n=160, liso=True):
        """campo da linha mais próxima: distância com sinal (mm; + à esquerda de quem anda), posição 0 a 1 e direção"""
        from scipy.spatial import cKDTree
        c = s.curva(pts, n, liso); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; k = max(1, int(round(s.W / 500))); q = np.stack([s.X[::k, ::k].ravel(), s.Y[::k, ::k].ravel()], 1); d, i = cKDTree(c).query(q, workers=4); w = q - c[i]; sg = np.sign(T[i, 0] * w[:, 1] - T[i, 1] * w[:, 0]); sh = s.X[::k, ::k].shape; up = lambda z: cv2.resize(z.reshape(sh).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_LINEAR)
        return up(d * sg), up(i / (n - 1.)), up(T[i, 0]), up(T[i, 1])

    # ---- texturas
    def ruido(s, esc, oit=3, sem=3): return P.ruido(s.H, s.W, max(2., esc / s.mm), oit, sem) - .5
    def fibras(s, dx, dy, comp=6., sem=5, grao=None):
        """riscos ao longo de um campo de direção (dy para cima)"""
        return P.risca(np.ascontiguousarray(np.broadcast_to(np.float32(dx), s.X.shape)), np.ascontiguousarray(np.broadcast_to(np.float32(-dy if np.ndim(dy) == 0 else -dy), s.X.shape)), comp / s.mm, sem, (.10 / s.mm if grao is None else grao / s.mm))
    def celulas(s, passo, sem=5):
        """malha de células: (linha 0..1, tom -1..1, abaulado 0..1)"""
        from scipy.spatial import cKDTree
        r = np.random.default_rng(sem); k = max(1, int(round(s.W / 900))); x, y = s.X[::k, ::k], s.Y[::k, ::k]; x0, x1, y0, y1 = x.min(), x.max(), y.min(), y.max(); gx, gy = np.meshgrid(np.arange(x0 - 2 * passo, x1 + 2 * passo, passo), np.arange(y0 - 2 * passo, y1 + 2 * passo, passo * .87)); gx[::2] += passo / 2; pt = np.stack([gx.ravel(), gy.ravel()], 1) + r.uniform(-.34, .34, (gx.size, 2)) * passo
        d, i = cKDTree(pt).query(np.stack([x.ravel(), y.ravel()], 1), k=2, workers=4); up = lambda z: cv2.resize(z.reshape(x.shape).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_LINEAR); e = up((d[:, 1] - d[:, 0]) / passo); return P.sobe(.16 - e, 0, .13), up(r.uniform(-1, 1, len(pt))[i[:, 0]]), P.sobe(e, 0, .75)

    # ---- pilha de peças
    def peca(s, mat, m, base=0., amp=1.5, raio=3., rel=None, cor=None, direc=None, linha=.8, nome=None, tom=0., tex=True):
        """põe uma peça por cima das que já existem. rel: relevo extra (mm). cor: f(C, T) -> C. direc: (dx, dy) do lápis. linha: grossura do contorno (0 = sem)"""
        m = np.asarray(m, bool); i = len(s.pec); d = s.dentro(m); v = base + (amp * (1 - np.exp(-d / raio)) if amp else 0.) + (0. if rel is None else rel); tx = 0.
        if tex and mat in ('gordura', 'gordura2') and m.any(): l, t, b = s.celulas(getattr(s, 'lob', 3.2), 11 + i); tx = .55 * b * getattr(s, 'lob', 3.2) / 3.2; c0 = cor; cor = lambda C, T, l=l, t=t, c0=c0: (lambda C: C if c0 is None else c0(C, T))(C * (1 + .035 * t[..., None]) * (1 - .30 * l[..., None] * G([.35, .62, .95], np.float32)))
        if tex and mat in ('osso', 'osso_e') and m.any(): g = s.ruido(1.3, 2, 9); tx = .5 * g
        if tex and mat in ('derme', 'derme_f') and m.any(): g = s.ruido(9., 2, 15) * 5; f_ = s.fibras(np.cos(g * .5), np.sin(g * .5), 3.2, 17 + i, .16); tx = .10 * f_
        if direc is not None:
            ux, uy = (np.broadcast_to(np.float32(q), s.X.shape) for q in direc); s.dx = np.where(m, ux, s.dx); s.dy = np.where(m, uy, s.dy)
            if mat in ('musculo', 'coracao', 'tendao', 'esfinc', 'parede_a') and tex: f_ = s.fibras(ux, uy, 9., 23 + i, .20); tx = tx + (.22 if mat != 'tendao' else .10) * f_
        else: s.dx = np.where(m, 0, s.dx); s.dy = np.where(m, 0, s.dy)
        s.h = np.where(m, v + tx, s.h).astype(np.float32); s.I[m] = i; s.pec.append(dict(mat=mat, m=m, linha=linha, cor=cor, tom=tom, nome=nome or f'{mat}{i}'))
        if s.N0 is not None: s.N0[m] = np.nan
        return m

    def topo(s, hz, prof, ux, uy, x0, x1, mat='pele', cor=None, lado=True, passos=360, linha=.95):
        """superfície vista por cima (perspectiva de gabinete): ponto (x, p, z) vai para (x + p ux, z + p uy), p de 0 (frente) a prof. hz(x, p) é a altura. Devolve (máscara, x, p)."""
        qx, qp = np.zeros_like(s.X), np.full_like(s.X, -1.)
        for p in np.linspace(prof, 0, passos):
            x = s.X - p * ux; z = hz(x, np.float32(p)) + p * uy; k = (x >= x0) & (x <= x1) & (s.Y <= z) & (s.Y > z - 3.2 * prof / passos - .25); qx = np.where(k, x, qx); qp = np.where(k, p, qp)
        m = qp >= 0; m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3))) > 0; e = .25; gx = (hz(qx + e, qp) - hz(qx - e, qp)) / (2 * e); gp = (hz(qx, qp + e) - hz(qx, qp - e)) / (2 * e); i = len(s.pec); s.I[m] = i; s.h = np.where(m, 0, s.h); s.dx = np.where(m, 0, s.dx); s.dy = np.where(m, 0, s.dy)
        n = np.stack([-gx, .55 - .80 * gp, np.full_like(gx, .84) + .1 * gp], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
        if s.N0 is None: s.N0 = np.full(s.X.shape + (3,), np.nan, np.float32)
        s.N0[m] = n[m]; s.pec.append(dict(mat=mat, m=m, linha=linha, cor=cor, tom=0., nome='topo')); s.tx, s.tp, s.tm = qx, qp, m; return m, qx, qp

    def pinta(s, alfa=None, some=None, hachura=.30, lapis=.14, escalas=((1.0, 1.2), (3.5, 3.5), (10, 8)), forca_oc=.55, comp=22, suave=7, borra=.22, tinta=.92, base=0., ganho=1., vira=1., contorno=1.):
        if os.environ.get('SOPTS'): return
        h = P.borra(s.h, max(.8, borra / s.mm)); gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) / s.mm; gy = -cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) / s.mm; N = np.stack([-gx * vira, -gy * vira, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
        if s.N0 is not None: k = np.isfinite(s.N0[..., 0]); N[k] = s.N0[k]
        M = s.I >= 0; Z = np.where(M, h, np.nan).astype(np.float32); nm = [q['nome'] for q in s.pec]; mt = {q['nome']: q['mat'] for q in s.pec}; tm = G([q['tom'] for q in s.pec] + [0.], np.float32)[s.I]
        dx, dy = P.direcao(N.astype(np.float32), M, suave * s.e, padrao=(.35, .94), peso=.03); k = (s.dx != 0) | (s.dy != 0); dx, dy = np.where(k, s.dx, dx).astype(np.float32), np.where(k, -s.dy, dy).astype(np.float32)
        def cf(C, T):
            for i, q in enumerate(s.pec):
                if q['cor'] is not None: k = s.I == i; C = np.where(k[..., None], q['cor'](C, T), C)
            return np.clip(C, 0, 1).astype(np.float32)
        cena.pinta(s.F, Mm(s.mm), Z, N.astype(np.float32), s.I, nm, lambda n: mt[n], alfa=alfa, some=some, hachura=hachura, lapis=lapis, escalas=escalas, forca_oc=forca_oc, comp=comp, fixo=(dx, dy), corfun=cf, caneta=0., salto=1e6, extra=-tm if np.any(tm) else None, base=base, ganho=ganho)
        # nanquim: contorno de cada peça, do lado de dentro dela
        L = np.zeros(s.X.shape, np.float32); pr = P.ruido(s.H, s.W, 90 * s.e, 3, s.sem + 5); ld = P.borra(np.clip(.5 * N[..., 0] - .6 * N[..., 1], 0, 1).astype(np.float32), 3)
        for i, q in enumerate(s.pec):
            if not q['linha']: continue
            m = q['m'].astype(np.uint8); E = (m - cv2.erode(m, np.ones((3, 3), np.uint8))).astype(bool) & (s.I == i)
            if E.any(): L = np.maximum(L, P.traco(E, q['linha'] * contorno * s.e * (.62 + .55 * pr + .5 * ld)))
        a = 1. if alfa is None else alfa; a = a if some is None else a * some; s.F.caneta((L * a).astype(np.float32), tinta, tremida=.8 * s.e); return s

    # ---- riscos e miudezas por cima da pintura
    def risco(s, pts, esp=1., cor=None, forca=.9, ponta=.35, liso=True, n=60, claro=False):
        """linha a nanquim (esp em mm), mais fina nas pontas"""
        q = s.px(s.curva(pts, n, liso)); k = 2; L = np.zeros((s.H * k, s.W * k), np.uint8)
        for i in range(n - 1): t = i / (n - 1.); g = np.sin(np.pi * np.clip(.06 + .88 * t, 0, 1)) ** .5 * (1 - ponta) + ponta; cv2.line(L, tuple(np.round(q[i] * k * 16).astype(int).tolist()), tuple(np.round(q[i + 1] * k * 16).astype(int).tolist()), 255, max(1, int(round(esp * g / s.mm * k))), cv2.LINE_AA, 4)
        L = cv2.resize(L, (s.W, s.H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        if claro: L = (P.torto(L, .6 * s.e, 38, s.F.s + 41) * forca)[..., None]; s.F.img = (s.F.img * (1 - L) + P.hexa(cor) * L).astype(np.float32); return s
        s.F.caneta(L, forca, **({} if cor is None else dict(cor=P.hexa(cor))), tremida=.6 * s.e); return s
    def sombra(s, m, d=(1.2, -1.6), r=1.6, forca=.25, onde=None, cor='#7A4B38'):
        """sombra de uma peça sobre o que está atrás"""
        a = P.borra(np.roll(np.roll(m.astype(np.float32), int(round(-d[1] / s.mm)), 0), int(round(d[0] / s.mm)), 1), r / s.mm) * (~m) * forca
        if onde is not None: a = a * onde
        s.F.img = (s.F.img * (1 - a[..., None] * (1 - P.hexa(cor)))).astype(np.float32); return s
    def hemacias(s, m, passo=2.1, r=.85, sem=5, cor=('#F2A093', '#C24A40', '#7E2420'), densidade=1., direc=None, folga=.35, achata=(.55, .95), forca=.95):
        """glóbulos vermelhos espalhados dentro da máscara"""
        R = np.random.default_rng(sem); d = s.dentro(m); ys, xs = np.nonzero(m)
        if not len(ys): return s
        x0, x1, y0, y1 = s.X[0, xs.min()], s.X[0, xs.max()], s.Y[ys.max(), 0], s.Y[ys.min(), 0]; gx, gy = np.meshgrid(np.arange(x0, x1, passo), np.arange(y0, y1, passo * .87)); gx[::2] += passo / 2; pt = np.stack([gx.ravel(), gy.ravel()], 1) + R.uniform(-.33, .33, (gx.size, 2)) * passo; R.shuffle(pt); k = 2; im = s.F.img
        for q in pt:
            if R.random() > densidade: continue
            u = s.px(q); i, j = int(round(u[1])), int(round(u[0]))
            if not (0 <= i < s.H and 0 <= j < s.W) or d[i, j] < r * folga + .1: continue
            rr = min(r * R.uniform(.85, 1.1), d[i, j] * .98); a = np.degrees(np.arctan2(-direc[1][i, j], direc[0][i, j])) if direc is not None and np.ndim(direc[0]) else (R.uniform(0, 180) if direc is None else np.degrees(np.arctan2(-direc[1], direc[0]))); a += R.normal(0, 16); b = rr * R.uniform(*achata); w = int(np.ceil(rr / s.mm)) + 3; ya, yb, xa, xb = max(0, i - w), min(s.H, i + w + 1), max(0, j - w), min(s.W, j + w + 1); Y, X = np.mgrid[ya:yb, xa:xb].astype(np.float32); t = np.radians(a); X, Y = X - u[0], Y - u[1]; p, v = (X * np.cos(t) + Y * np.sin(t)) * s.mm / rr, (-X * np.sin(t) + Y * np.cos(t)) * s.mm / b; q_ = np.sqrt(p * p + v * v); o = 1.2 * s.mm / b; c = P.hexa(cor[1]) * (1 - .0) + 0; lz = np.clip(.5 - .35 * p - .45 * v, 0, 1)[..., None]; c = P.hexa(cor[1]) * (1 - .55 * lz) + P.hexa(cor[0]) * .55 * lz; ce = (P.sobe(.62 - q_, 0, .45) * .42)[..., None]; c = c * (1 - ce) + P.hexa(cor[0]) * ce; bd = np.exp(-((q_ - .94) / (.10 + o * .5)) ** 2)[..., None] * .75; c = c * (1 - bd) + P.hexa(cor[2]) * bd; al = (P.sobe(1 + o - q_, 0, 2 * o) * forca)[..., None]; im[ya:yb, xa:xb] = im[ya:yb, xa:xb] * (1 - al) + c * al
        return s
    def gota(s, c, r, forca=1.):
        """gota de água com brilho"""
        u, v = (s.X - c[0]) / r, (s.Y - c[1]) / r; q = np.sqrt(u ** 2 + np.where(v > 0, v * .82, v * 1.0) ** 2); m = P.sobe(1.05 - q, 0, .12) * forca; C = P.hexa('#CFE6EE') * (1 - .30 * P.sobe(q, .3, 1)[..., None]) ; im = s.F.img; im = im * (1 - (.72 * m)[..., None]) + C * (.72 * m)[..., None]; b = np.exp(-((q - 1) / .10) ** 2) * .7 * forca; im = im * (1 - b[..., None] * (1 - P.hexa('#4C7A8C'))); w = np.exp(-(((u + .35) / .22) ** 2 + ((v - .35) / .18) ** 2)) * .95 * forca; s.F.img = (im + (1 - im) * w[..., None]).astype(np.float32); return s
    def cola(s, img, alfa): s.F.img = s.F.img * (1 - alfa[..., None]) + img * alfa[..., None]; return s
    def salva(s, nome, reduz=None, moldura=None, **pts):
        if pts: json.dump({k: [float(v[0]), float(v[1])] for k, v in pts.items()}, open(os.path.join(PL, nome + '-pts.json'), 'w'))
        if os.environ.get('SOPTS'): return
        if moldura: cena.moldura(s.F, lados=moldura, amp=.035)
        c = os.path.join(PL, nome + '.png'); im = cena.acaba(s.F, c, reduz=reduz or int(s.W0 * ESC)); json.dump(dict(fatia=1, cx=s.c[0], cy=s.c[1], mm=s.mm, w=s.W, h=s.H, c=[s.c[0], s.c[1], 0], r=[1, 0, 0], u=[0, 1, 0]), open(c[:-4] + '.json', 'w')); print(nome, im.shape[1], im.shape[0], round(time.time() - s.t0, 1), 's', flush=True); return im
