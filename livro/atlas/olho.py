"""Olho em close, pintado: relevo das pálpebras em mm, íris com fibras, cílios, sobrancelha. Serve para pupilas e mucosas.
Eixos de cada olho: X para o lado de fora do rosto, Y para cima, zero no centro da pupila."""
import numpy as np, cv2, sys, os
import pintura as P, cena
from scipy.interpolate import PchipInterpolator as Pch
from scipy.ndimage import map_coordinates
G = np.array
P.CORES.update({'pele_olho': ['#FCE9DA', '#F6D6BF', '#E6B494', '#B87F60', '#7A4B36'], 'conj': ['#FBD5CC', '#F0A79B', '#DB7A6D', '#A84A40', '#6A2520'], 'esclera2': ['#FFFDF8', '#F3EFE8', '#D9D3CD', '#A79F9C', '#6F6664']})
CIMA = ([-15.2, -13.6, -10, -4, 2, 7, 11.5, 15.4], [-2.2, -.9, 2.1, 4.25, 4.45, 3.45, 1.65, -.6])
BAIXO = ([-15.2, -13.4, -10, -4, 1, 6, 11, 15.4], [-2.2, -2.9, -4.0, -5.25, -5.55, -4.9, -3.2, -.6])
SOB = ([-15.5, -10, 0, 9, 18, 26], [18.0, 20.2, 22.6, 24.2, 22.0, 17.2], [2.6, 3.1, 3.0, 2.5, 1.6, .5])   # eixo e meia espessura


class V:
    def __init__(s, mm): s.mm = mm


class Olhos:
    def __init__(s, W, H, mm, centro=(0, 0), semente=7):
        """centro: ponto do rosto (x a partir do meio, y a partir da pupila) no centro da folha"""
        s.W, s.H, s.mm = W, H, mm; s.F = P.Folha(W, H, semente); s.x = ((np.arange(W) + .5 - W / 2) * mm + centro[0])[None] * np.ones((H, 1), np.float32); s.y = (-(np.arange(H) + .5 - H / 2) * mm + centro[1])[:, None] * np.ones((1, W), np.float32); s.c = centro; s.r = np.random.default_rng(semente); s.h = np.zeros((H, W), np.float32); s.bocas = []
    def px(s, x, y): return (np.asarray(x) - s.c[0]) / s.mm + s.W / 2 - .5, -(np.asarray(y) - s.c[1]) / s.mm + s.H / 2 - .5
    def rosto(s, dist=32.):
        """relevo do rosto em volta dos olhos: ponte do nariz, órbita, maçã"""
        x, y = np.abs(s.x), s.y; naso = np.interp(y, [-30, -12, 4, 14, 26], [17, 13, 8.6, 7.2, 6.]); larg = np.interp(y, [-30, -10, 6, 20], [12.5, 8.8, 7.6, 11.]); s.h += naso * np.exp(-(x / larg) ** 2 * .9); s.h += -((x - 8) / 30.) ** 2 * 6. * (x > 8); s.h += 6.5 * P.sobe(-y, 9, 34) * np.exp(-((x - 40) / 26) ** 2); s.h += 5.2 * P.sobe(y, 9, 21) * (1 - .35 * P.sobe(y, 24, 40)) * np.exp(-((x - 30) / 34.) ** 2)
    def olho(s, cx, lado, rp=2.4, abre=0., cor_esclera=None, conj=None, cima=CIMA, baixo=BAIXO, dy=0., sob=True, desce=0., conj_cor=None, olha=None, extra=None, nvasos=17, gcima=None, cil=1, prega=None):
        """lado: +1 olho esquerdo do paciente (à direita da folha), -1 o direito. desce: pálpebra de baixo puxada, (mm no meio)"""
        X = (s.x - cx) * lado; Y = s.y - dy; up = Pch(*cima, extrapolate=True)(np.clip(X, -15.2, 15.4)); lo = Pch(*baixo, extrapolate=True)(np.clip(X, -15.2, 15.4)); glo = lo.copy()
        if desce: vir = np.cos(np.clip((X - .3) / 14.6, -1, 1) * np.pi / 2) ** .72; glo = lo - 1.7 * vir; lo = lo - desce * vir
        s.bocas.append(dict(glo=glo, conj_cor=conj_cor, X=X, Y=Y, up=up, lo=lo, cx=cx, lado=lado, rp=rp, dy=dy, cor=cor_esclera, conj=conj, sob=sob, cima=cima, baixo=baixo, desce=desce, olha=olha, extra=extra, nvasos=nvasos, cil=cil, gup=None if gcima is None else Pch(*gcima, extrapolate=True)(np.clip(X, -15.2, 15.4)))); b = s.bocas[-1]
        fora = P.sobe(np.abs(X), 15.2, 24.); w = 3.6 + .5 * np.clip(X, -14, 14) / 14; w = w if prega is None else w + Pch(*prega, extrapolate=True)(np.clip(X, -15.2, 15.4)) - up; dob = Y - (up + w) - 1.2 * P.sobe(np.abs(X), 12.5, 19); b['w'] = w
        bulbo = np.sqrt(np.clip(13.6 ** 2 - (X * .93) ** 2 - (Y * 1.02) ** 2, 0, None)); bulbo = np.maximum(bulbo - 5.2, 0) * .78; s.h = np.maximum(s.h * .0 + s.h, 0) * 1.; s.h += P.borra(bulbo.astype(np.float32), .7 / s.mm)
        m = (1 - P.sobe(np.abs(X), 11.5, 18)); s.h += (1.25 * P.sobe(dob, -.25, .55) * (1 - .9 * P.sobe(dob, 1., 9.)) - .75 * np.exp(-(dob / .42) ** 2)) * m                                                      # dobra da pálpebra de cima
        bx = lo - Y; s.h += (.30 * np.exp(-((bx - 2.6) / 1.7) ** 2) - .12 * np.exp(-((bx - 6.6 - .02 * X) / 2.0) ** 2)) * m; q = Y - (-7.5 - .42 * (X + 13)); s.h -= .95 * np.exp(-(q / 2.1) ** 2) * P.sobe(X, -17, -11) * (1 - P.sobe(X, -4, 6))   # bolsa e sulco
        return b
    def pinta_pele(s, tom='pele_olho', rubor=.10, lapis=.10, hachura=.13):
        M = np.ones((s.H, s.W), bool); H_, W_ = s.H, s.W; vm = np.zeros((H_, W_), np.float32); marg = np.zeros((H_, W_), np.float32); prega = np.zeros((H_, W_), np.float32)
        for b in s.bocas:
            X, Y, up, lo = b['X'], b['Y'], b['up'], b['lo']; ab = (Y < up) & (Y > lo) & (np.abs(X) < 15.4); M &= ~ab; b['ab'] = ab; b['agl'] = ab & (Y > b['glo']) & ((Y < b['gup']) if b['gup'] is not None else True); d = cv2.distanceTransform((~ab).astype(np.uint8), cv2.DIST_L2, 5) * s.mm; vm = np.maximum(vm, np.exp(-(d / 5.5) ** 1.3)); b['d'] = d; dob = Y - (up + b['w']) - 1.2 * P.sobe(np.abs(X), 12.5, 19); prega = np.maximum(prega, np.exp(-(dob / .34) ** 2) * (1 - P.sobe(np.abs(X - .6), 9.5, 14.6)))
        h = P.borra(s.h, .35 / s.mm); gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) / s.mm; gy = -cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) / s.mm; N = np.stack([-gx, -gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); I = np.where(M, 0, -1); Z = np.where(M, h, np.nan); poros = P.ruido(s.H, s.W, .55 / s.mm, 2, 5) - .5
        def cf(c, T):
            c = c * (1 - (.30 * vm)[..., None] * (1 - P.hexa('#D9896F'))); c = c * (1 - (prega * .80)[..., None] * (1 - P.hexa('#8A4B38'))); return (c * (1 + .035 * poros[..., None])).astype(np.float32)
        cena.pinta(s.F, V(s.mm), Z.astype(np.float32), N.astype(np.float32), I, ['p'], tom, corfun=cf, hachura=hachura, lapis=lapis, linha=.0, fio=.0, escalas=((1.2, 1.2), (4, 4), (12, 10)), forca_oc=.80, base=.0, ganho=1.0, comp=22, suave=10, padrao=(.6, .8)); s.N, s.M = N, M
    def pinta_globo(s, b, iris=('#2C1B12', '#59391F', '#8E6233', '#BD8C52'), ri=5.95, brilho=True):
        X, Y, up, lo, ab, mm, lado = b['X'], b['Y'], b['up'], b['glo'], b['agl'], s.mm, b['lado']; ix, iy = b.get('olha') or (-.2, .1); R = 12.; z = np.sqrt(np.clip(R * R - X ** 2 - Y ** 2, 1, None)); N = np.stack([X * lado / R, Y / R, z / R], -1).astype(np.float32); N /= np.linalg.norm(N, axis=-1, keepdims=True); cob = cv2.dilate(ab.astype(np.uint8), np.ones((3, 3))) > 0; I = np.where(cob, 0, -1); rho = np.sqrt((X - ix) ** 2 + (Y - iy) ** 2); th = np.arctan2(Y - iy, X - ix); rp = b['rp']; semb = np.exp(-np.clip(up - Y, 0, None) / 1.35) * .62 + .16 * np.exp(-np.clip(Y - lo, 0, None) / .9)
        nt, nr = 900, 90; n1 = np.random.default_rng(3).random((nr, nt)).astype(np.float32); fib = cv2.GaussianBlur(np.hstack([n1, n1[:, :40]]), (0, 0), 1.3, None, 9.)[:, :nt]; fib = (fib - fib.mean()) / fib.std(); n2 = cv2.GaussianBlur(np.random.default_rng(4).random((nr, nt)).astype(np.float32), (0, 0), 3.4, None, 16.); n2 = (n2 - n2.mean()) / n2.std(); t = np.clip((rho - rp) / (ri - rp), 0, 1); co = [t * (nr - 1), (th + np.pi) / (2 * np.pi) * (nt - 1)]; F1, F2 = map_coordinates(fib, co, order=1), map_coordinates(n2, co, order=1)
        esc = P.paleta(np.clip(.93 - .30 * P.sobe(np.abs(X), 6.5, 15.) - .10 * P.sobe(-Y, 1, 6), 0, 1), 'esclera2'); esc = esc * (1 - (.34 * P.sobe(np.abs(X), 9.5, 14.6))[..., None] * (1 - P.hexa('#E88F80')))
        if b['cor'] is not None: esc = esc * (1 - .0) * P.hexa(b['cor']) / P.hexa('#FFFFFF')
        k = [P.hexa(c) for c in iris]; tt = t + .05 * F2; ci = np.stack([np.interp(tt, [0, .10, .30, .62, .86, 1.], [k[1][j], k[3][j], k[2][j], k[1][j] * 1.06, k[0][j] * 1.15, k[0][j] * .8]) for j in range(3)], -1); ci = ci * (1 + .15 * F1[..., None] * (1 - .5 * t[..., None])); ci = np.clip(ci, 0, 1); lim = P.sobe(rho, ri - .55, ri + .35)[..., None]; c = ci * (1 - lim) + esc * lim; c = c * (1 - (np.exp(-((rho - ri) / .42) ** 2) * .55)[..., None] * (1 - P.hexa('#3B2A24'))); pu = (1 - P.sobe(rho + .018 * F1, rp - .13, rp + .17))[..., None]; c = c * (1 - pu) + P.hexa('#100C0B') * pu
        baixo_ = (np.exp(-(((X * lado - 2.0) / 3.1) ** 2 + ((Y + 2.8) / 1.7) ** 2)) * (rho < ri) * (rho > rp) * .30)[..., None]; c = c + (1 - c) * baixo_ * P.hexa('#FFD9A0')
        if b.get('extra'): c = b['extra'](s, b, c, X, Y, rho, ri)
        # vasinhos
        vz = np.zeros((s.H, s.W), np.uint8); r = np.random.default_rng(11 + int(lado))
        for _ in range(b.get('nvasos', 17)):
            la = r.choice([-1, 1]); q = G([la * r.uniform(12.5, 14.6), r.uniform(-3.4, 2.4)]); d = G([-la, r.uniform(-.3, .3)]); pts = [q]
            for _ in range(int(r.uniform(10, 24))): d = d + r.normal(0, .30, 2) + G([-la * .12, 0]); d /= np.linalg.norm(d); q = q + d * .34; pts.append(q)
            pts = G(pts); u, v = s.px(pts[:, 0] * lado + b['cx'], pts[:, 1] + b['dy']); cv2.polylines(vz, [np.round(np.stack([u, v], 1) * 16).astype(np.int32)], False, int(r.uniform(90, 190)), 1, cv2.LINE_AA, 4)
        vz = P.borra(vz.astype(np.float32) / 255, .5) * (rho > ri + 1.2); c = c * (1 - (.55 * vz)[..., None] * (1 - P.hexa('#C9564A')))
        # carúncula
        q = np.sqrt(((X + 13.3) / 2.1) ** 2 + ((Y + 1.75) / 1.25) ** 2); w = P.sobe(1.15 - q, 0, .35)[..., None]; hh = np.sqrt(np.clip(1.2 - q ** 2, 0, 1)); cc = P.paleta(np.clip(.38 + .5 * hh, 0, 1), 'conj'); c = c * (1 - w) + cc * w; pl = (np.exp(-((X + 11.2 - .10 * (Y + 1) ** 2) / .55) ** 2) * .30)[..., None]; c = c * (1 - pl * (1 - P.hexa('#D98476')))
        c = c * (1 - semb[..., None] * (1 - P.hexa('#7B625C'))); m = P.borra(ab.astype(np.float32), .45)[..., None]; Fi = s.F; gr = 1 - .05 * (Fi.grao[..., None] - .4); Fi.img = Fi.img * (1 - m) + (c * gr).astype(np.float32) * m
        if brilho:
            bx, by = -2.1 + (ix + .2) * lado, 2.0 + (iy - .1) * .9; qx = np.abs((X * lado - bx) / .82) ** 3.2 + np.abs((Y - by + .16 * (X * lado - bx)) / 1.0) ** 3.2; A = P.sobe(1.25 - qx, 0, .55) * m[..., 0]; B = np.exp(-(((X * lado - 2.4) / .42) ** 2 + ((Y + 2.3) / .34) ** 2)) * .45 * m[..., 0]; a = np.clip(A * .95 + B, 0, 1)[..., None]; Fi.img = Fi.img * (1 - a) + a * P.hexa('#FFFDF8')
        if b['conj_cor'] or np.any(b['glo'] > b['lo'] + .5): s.conjuntiva(b)
        if b['gup'] is not None: s.tarso(b)
        # linha úmida e borda da pálpebra de baixo
        bl = b['lo'] - Y; tr = (np.exp(-((bl + .16) / .16) ** 2) * .55 * (np.abs(X) < 13.2))[..., None]; Fi.img = Fi.img + (1 - Fi.img) * tr; mg = (P.sobe(bl, -.05, .18) * (1 - P.sobe(bl, 1.0, 1.55)) * (1 - P.sobe(np.abs(X), 12.6, 15.2)))[..., None]; Fi.img = Fi.img * (1 - mg * .50) + mg * .50 * P.hexa('#F3BBAA'); ri_ = (np.exp(-((bl - 1.35) / .28) ** 2) * .22 * (1 - P.sobe(np.abs(X), 12.6, 15.2)))[..., None]; Fi.img = Fi.img * (1 - ri_ * (1 - P.hexa('#9C5140')))
    def _risca(s, curvas, larg, cor, forca=.95, ponta=.12, k=3):
        """traços com ponta fina: curvas (n,m,2) em px; larg em px no começo"""
        L = np.zeros((s.H * k, s.W * k), np.uint8)
        for c, w in zip(curvas, larg):
            q = np.round((c + .5) * k * 16).astype(np.int32); n = len(q)
            for i in range(n - 1): t = i / (n - 1); e = max(1, int(round(w * k * (1 - (1 - ponta) * t ** 1.4)))); cv2.line(L, tuple(q[i].tolist()), tuple(q[i + 1].tolist()), 255, e, cv2.LINE_AA, 4)
        a = cv2.resize(L, (s.W, s.H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * forca; a = a * (1 - .18 * s.F.grao); s.F.img = s.F.img * (1 - a[..., None]) + P.hexa(cor) * a[..., None]
    def conjuntiva(s, b):
        """a faixa que aparece quando a pálpebra de baixo é virada: funda (mais clara) junto do globo, borda (mais vermelha) junto dos cílios"""
        X, Y, glo, lo, mm = b['X'], b['Y'], b['glo'], b['lo'], s.mm; fundo, bordo, vaso = [P.hexa(c) for c in (b['conj_cor'] or ('#F3B7A8', '#CC4A40', '#A8332C'))]; d = np.maximum(glo - lo, .3); t = (glo - Y) / d; dentro = (Y <= glo + .15) & (Y > lo - .1) & (np.abs(X) < 15.0); n1 = P.ruido(s.H, s.W, 2.2 / mm, 3, 81) - .5; tt = t + .16 * n1
        k = P.sobe(tt, .40, .74)[..., None]; c = fundo * (1 - k) + bordo * k; h = .95 * np.sin(np.clip(t, 0, 1) * np.pi) ** .8 + .30 * np.exp(-((t - .50) / .07) ** 2) + .16 * P.borra(P.ruido(s.H, s.W, .8 / mm, 2, 82), 1); gx = cv2.Sobel(h.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) / mm; gy = -cv2.Sobel(h.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) / mm; luz = np.clip(.5 + .62 * (.42 * gx - .62 * gy), 0, 1)
        c = c * (.66 + .50 * luz)[..., None]; vz = np.zeros((s.H, s.W), np.uint8); r = np.random.default_rng(60 + int(b['lado']))
        for _ in range(62):
            x = r.uniform(-12.5, 13.0); a = r.uniform(.80, .96); q = r.uniform(.12, .62); ts = np.linspace(a, q, 12); xx = x + np.cumsum(r.normal(0, .10, 12)) + (ts[0] - ts) * r.uniform(-1.6, 1.6); g = np.interp(xx, X[0] if b['lado'] > 0 else X[0][::-1], glo[0] if b['lado'] > 0 else glo[0][::-1]); l = np.interp(xx, X[0] if b['lado'] > 0 else X[0][::-1], lo[0] if b['lado'] > 0 else lo[0][::-1]); u, v = s.px(xx * b['lado'] + b['cx'], g - ts * (g - l) + b['dy']); cv2.polylines(vz, [np.round(np.stack([u, v], 1) * 16).astype(np.int32)], False, int(r.uniform(110, 235)), 1, cv2.LINE_AA, 4)
        vz = P.borra(vz.astype(np.float32) / 255, .45); c = c * (1 - .62 * vz[..., None]) + vaso * .62 * vz[..., None]
        pr = np.exp(-((Y - glo) / .42) ** 2)[..., None] * .62; c = c * (1 - pr * (1 - P.hexa('#7E3A33'))); br = (np.exp(-((t - .30) / .055) ** 2) * .55 + np.exp(-((t - .66) / .045) ** 2) * .75) * P.sobe(P.ruido(s.H, s.W, 1.7 / mm, 2, 83), .46, .66) * P.sobe(d, 3.5, 7); c = c + (1 - c) * (np.clip(br, 0, 1) * .85)[..., None]
        m = P.borra(dentro.astype(np.float32), .5)[..., None]; s.F.img = s.F.img * (1 - m) + np.clip(c, 0, 1).astype(np.float32) * (1 - .05 * (s.F.grao[..., None] - .4)) * m
    def tarso(s, b, cores=('#F5B7AA', '#E27C6F', '#B23B33')):
        """face de dentro da pálpebra de cima virada para fora, entre o globo e a borda com os cílios"""
        X, Y, g, up, mm = b['X'], b['Y'], b['gup'], b['up'], s.mm; claro, forte, vaso = [P.hexa(c) for c in cores]; d = np.maximum(up - g, .3); t = (Y - g) / d; dentro = (Y >= g - .15) & (Y < up + .1) & (np.abs(X) < 15.45); n1 = P.ruido(s.H, s.W, 2.2 / mm, 3, 81) - .5; q = np.clip(np.abs(X) / 15., 0, 1); h = 2.1 * np.sin(np.clip(t, 0, 1) * np.pi * .86 + .30) ** .8 * (1 - q ** 4) + .10 * P.borra(P.ruido(s.H, s.W, .7 / mm, 2, 82), 1)
        gx = cv2.Sobel(h.astype(np.float32), cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) / mm; gy = -cv2.Sobel(h.astype(np.float32), cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) / mm; luz = np.clip(.60 + .62 * (.30 * gx - .72 * gy), 0, 1); k = P.sobe(np.abs(t - .55) + .22 * n1 + .18 * q ** 2, .20, .60)[..., None]; c = claro * (1 - k) + forte * k; c = c * (.70 + .46 * luz)[..., None]
        vz = np.zeros((s.H, s.W), np.uint8); r = np.random.default_rng(64); xs = X[0] if b['lado'] > 0 else X[0][::-1]; G1, U1 = (g[0], up[0]) if b['lado'] > 0 else (g[0][::-1], up[0][::-1])
        for _ in range(84):
            x = r.uniform(-13, 13); a, z = r.uniform(.84, .98), r.uniform(.10, .55); ts = np.linspace(a, z, 16); xx = x + np.cumsum(r.normal(0, .10, 16)); gg, uu = np.interp(xx, xs, G1), np.interp(xx, xs, U1); u, v = s.px(xx * b['lado'] + b['cx'], gg + ts * (uu - gg) + b['dy']); cv2.polylines(vz, [np.round(np.stack([u, v], 1) * 16).astype(np.int32)], False, int(r.uniform(90, 210)), 1, cv2.LINE_AA, 4)
        vz = P.borra(vz.astype(np.float32) / 255, .5); c = c * (1 - .55 * vz[..., None]) + vaso * .55 * vz[..., None]; pr = np.exp(-((Y - g) / .42) ** 2)[..., None] * .66; c = c * (1 - pr * (1 - P.hexa('#7E3A33'))); br = (np.exp(-((t - .62) / .06) ** 2) * .75) * P.sobe(P.ruido(s.H, s.W, 1.9 / mm, 2, 83), .46, .66) * (1 - q ** 3); c = c + (1 - c) * (np.clip(br, 0, 1) * .8)[..., None]
        if b.get('grao'): gx_, gy_, gr = b['grao']; e = np.hypot(X - gx_, (Y - gy_) * 1.15) + .5 * n1; w = P.sobe(gr - e, 0, .3)[..., None]; hh = np.sqrt(np.clip(1 - (e / gr) ** 2, 0, 1)); so = (np.exp(-(np.hypot(X - gx_ - .5, Y - gy_ + .5) / (gr * 1.3)) ** 2) * .55)[..., None]; c = c * (1 - so * (1 - P.hexa('#6A2520'))); c = c * (1 - w) + w * (P.hexa('#3A332F') * (.55 + .8 * hh[..., None]))
        m = P.borra(dentro.astype(np.float32), .5)[..., None]; s.F.img = s.F.img * (1 - m) + np.clip(c, 0, 1).astype(np.float32) * (1 - .05 * (s.F.grao[..., None] - .4)) * m
    def cilios(s, b, n=120, nb=54, cor='#2A1B14', baixos=True):
        r = np.random.default_rng(21 + int(b['lado'])); up = Pch(*b['cima']); lo = Pch(*b['baixo']); C, L = [], []; t = np.linspace(0, 1, 9)
        def poe(X, Y): u, v = s.px(X * b['lado'] + b['cx'], Y + b['dy']); C.append(np.stack([u, v], 1))
        xs = np.sort(r.uniform(-11.6, 14.9, n)); gr = np.round(xs / 1.15) * 1.15
        for x, g in zip(xs, gr):
            f = (x + 12) / 27; l = (4.3 + 2.0 * np.sin(np.clip(f, 0, 1) * np.pi * .86) + 1.5 * f) * r.uniform(.62, 1.08); a = np.radians(np.interp(x, [-12, -4, 4, 15], [122, 100, 70, 24]) + r.normal(0, 6)); ju = (g - x) * .6; d = G([np.cos(a), np.sin(a)]); y0 = up(x) - .10; vira = np.interp(x, [-12, 0, 15], [-.9, .5, 2.2]) * r.uniform(.6, 1.3); X = x + d[0] * l * t + ju * t + vira * t * (1 - t) * 1.6; Y = y0 - 1.0 * np.sin(t * np.pi) * (1 - t) + d[1] * l * t ** 1.7; poe(X, Y); L.append(r.uniform(.105, .165) / s.mm)
        if baixos:
            desce = 0.
            for x in np.sort(r.uniform(-7.5, 14.2, nb)):
                l = r.uniform(2.3, 4.0) * (.75 + .3 * (x + 8) / 22); a = np.radians(np.interp(x, [-8, 2, 14], [-104, -84, -46]) + r.normal(0, 7)); d = G([np.cos(a), np.sin(a)]); y0 = float(np.interp(x, *((b['X'][0], b['lo'][0]) if b['lado'] > 0 else (b['X'][0][::-1], b['lo'][0][::-1])))) - 1.35; X = x + d[0] * l * t + .5 * (t ** 2) * np.sign(x + 1) * .6; Y = y0 + d[1] * l * (t - .22 * t ** 2); poe(X, Y); L.append(r.uniform(.07, .11) / s.mm)
        if b.get('cil', 1) < 0:      # olhando para baixo: os cílios de cima descem
            C = [c for c, i in zip(C, range(len(C))) if i >= n]; L = L[-len(C):] if C else []; tf = b.get('junta')
            for x in np.sort(r.uniform(-11.6, 14.6, n)):
                f = (x + 12) / 27; l = (5.2 + 2.2 * np.sin(np.clip(f, 0, 1) * np.pi * .86)) * r.uniform(.7, 1.08); a = np.radians(np.interp(x, [-12, -4, 4, 15], [-112, -98, -80, -46]) + r.normal(0, 5)); q0 = G([x, float(up(x)) + .1]); d = G([np.cos(a), np.sin(a)])
                if tf is not None and abs(x - tf[0]) < 8.5: d = G(tf) + r.normal(0, .8, 2) - q0; l = max(2., np.linalg.norm(d)); d = d / np.linalg.norm(d)
                poe(q0[0] + d[0] * l * t + 1.0 * np.sign(x) * t * (1 - t), q0[1] + d[1] * l * t); L.append(r.uniform(.16, .24) / s.mm)
        s._risca(C, L, cor, .88); X, Y, upm = b['X'], b['Y'], b['up']; li = (np.exp(-((Y - upm - .10) / .30) ** 2) * (np.abs(X) < 15.2) * (.55 + .4 * P.sobe(X, -13, -4)))[..., None]; s.F.img = s.F.img * (1 - li * (1 - P.hexa('#3A241B')))
    def sobrancelha(s, b, n=760, cor='#3B261C'):
        r = np.random.default_rng(31 + int(b['lado'])); ei, me = Pch(SOB[0], SOB[1]), Pch(SOB[0], SOB[2]); X, Y = b['X'], b['Y']; xx = np.clip(X, SOB[0][0], SOB[0][-1]); u = (Y - ei(xx)) / me(xx); dens = np.exp(-np.abs(u) ** 2.6 * .9) * P.sobe(X, -18, -10) * (1 - P.sobe(X, 20, 28)); v = (P.borra(dens.astype(np.float32), .8 / s.mm) * .30)[..., None]; s.F.img = s.F.img * (1 - v * (1 - P.hexa('#8A5F48'))); C, L = [], []; t = np.linspace(0, 1, 7)
        for _ in range(n):
            x = r.uniform(-15.8, 25.) if r.random() < .86 else r.uniform(-13, 10); q = np.clip(r.normal(0, .55), -1.1, 1.1); y = ei(x) + me(x) * q; tg = np.degrees(np.arctan2(float(ei(min(x + 1, 26)) - ei(x)), 1.)); a = np.radians(tg + np.interp(x, [-16, -11, -4, 6, 26], [70, 48, 26, 12, 2]) * (1 - .55 * (q + 1) / 2) - 16 * max(q, 0)); a += r.normal(0, .10); l = np.interp(x, [-16, 0, 26], [5.2, 6.8, 5.0]) * r.uniform(.7, 1.1); dx, dy_ = np.cos(a), np.sin(a); Xc = x + dx * l * t; Yc = y - .3 + dy_ * l * t - 1.0 * t ** 2 * max(np.sin(a), 0); uu, vv = s.px(Xc * b['lado'] + b['cx'], Yc + b['dy']); C.append(np.stack([uu, vv], 1)); L.append(r.uniform(.075, .135) / s.mm)
        s._risca(C, L, cor, .80)
    def tudo(s, **k):
        s.pinta_pele(**k)
        for b in s.bocas: s.pinta_globo(b); s.cilios(b); (s.sobrancelha(b) if b['sob'] else None)
        return s
    def salva(s, nome, reduz=None): return cena.acaba(s.F, nome if nome.startswith('/') else '../pl/' + nome + '.png', reduz=reduz)


if __name__ == '__main__':
    W = 1300; mm = 136 / W; H = int(60 / mm); o = Olhos(W, H, mm, (0, 3)); o.rosto(); rp = float(sys.argv[1]) if len(sys.argv) > 1 else 3.6
    for l in (-1, 1): o.olho(l * 32.5, l, rp=rp)
    o.tudo(); o.salva('../zz.png', 1300)
