"""Pontas de dedo soltas para closes (pinça, toque, compressão): dedo comprido em 3D, com unha, posto por ponta, eixo e dorso."""
from poses import *
from dedo import sup, elipse, altura, unha, pinta_unha, pinta_pele_dedo, UC, HL, HW
un = lambda v: G(v, float) / np.linalg.norm(v)


def dedo_longo(atras=70., n=300, m=130, curva_=0.):
    """dedo de 58 mm mais 'atras' mm de falange para trás (com a segunda dobra). curva_: quanto ele arqueia para o dorso, em mm"""
    u = np.r_[np.linspace(-atras, 0, int(atras * 1.6), endpoint=False), 58 * (1 - (1 - np.linspace(0, 1, n)) ** 1.5)]; th = np.linspace(-np.pi, np.pi, m, endpoint=False); U, T_ = np.meshgrid(u, th, indexing='ij'); x, y, z = sup(np.maximum(U, 0), T_, 'normal'); y = U.copy(); no = np.exp(-((U + 14) / 9.) ** 2); g = 1 + .10 * no + .05 * P.sobe(-U, 0, 60); x, z = x * g, z * g
    e = elipse(x, U); cima = np.cos(T_) > .1; z = z + np.where(cima, -.75 * P.sobe(1.10 - e, 0, .5) + .85 * np.exp(-((e - 1.42) / .30) ** 2) * (.55 + .75 * P.sobe(UC - U, -4, 5)), 0); V = np.stack([x, y, z], -1).reshape(-1, 3); k = len(u)
    a = (np.arange(k - 1)[:, None] * m + np.arange(m)).ravel(); b = (np.arange(k - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); return V, np.vstack([np.stack([a, a + m, b], 1), np.stack([b, a + m, b + m], 1)]), V.copy()


def poe_dedo(ponta, eixo, dorso, esc=1., atras=70., curva_=0., toca='polpa'):
    """devolve [(pele: v, f, attr), (unha: v, f, attr)] com a polpa (ou a ponta) no ponto 'ponta'. eixo: da base para a ponta; dorso: para onde a unha olha"""
    e = un(eixo); d = G(dorso, float); d = un(d - (d @ e) * e); l = np.cross(e, d); R = np.stack([l, e, d], 1); o = G([0, 47., -7.2]) if toca == 'polpa' else G([0, 57., -1.5]); r = []
    for v, f, a in (dedo_longo(atras), unha('normal')): w = v.astype(float).copy(); w[:, 2] += curva_ * ((np.clip(40 - w[:, 1], 0, None)) / 100.) ** 2; r.append(((w - o) @ R.T * esc + G(ponta, float), f, a))
    return r


def poe_na_cena(S, nome, *a, pele='pele_medico', **k):
    d, u = poe_dedo(*a, **k); S.objeto(nome, [(nome, *d)], None, pele, corfun=pinta_pele_dedo('normal')); S.objeto('unha ' + nome, [('unha ' + nome, *u)], None, 'unha', corfun=pinta_unha('normal'))


def pano_pele(T, H, comp, larg=(190., 170.), passo=.7, puxa=30., topo=1., onda=1.2, sem=3):
    """chão de pele (x, y) com uma prega ao longo de y: T espessura, H altura, comp comprimento da crista"""
    x, y = np.arange(-larg[0] / 2, larg[0] / 2, passo), np.arange(-larg[1] / 2, larg[1] / 2, passo); X, Y = np.meshgrid(x, y); R = T / 2; q1 = np.pi * R / 2; s1 = q1 + H - R; xm = np.sign(X) * (np.abs(X) + (s1 - R) * np.exp(-np.abs(X) / (puxa * 3)) * 0)
    # a coordenada do material: perto da crista entra mais pele
    s = np.abs(X); sm = np.where(s < s1, s, s); a = np.where(sm < q1, R * np.sin(sm / R), np.where(sm < s1, R, R + (sm - s1))); z = np.where(sm < q1, H - R + R * np.cos(np.minimum(sm, q1) / R), np.where(sm < s1, H - (sm - q1) - R, 0.)); z = np.maximum(z, 0); b = np.exp(-((sm - s1) / (R * .9)) ** 2); a = a + b * R * .16 * (sm < s1); z = z + b * R * .20
    c_ = np.where(Y > 0, comp * .72, comp); f = 1 - P.sobe(np.abs(Y), c_ * .30, c_ * .95); f = f * f * (3 - 2 * f); X2 = np.sign(X) * (a * f + s * (1 - f)); Z = z * f; Z = Z + onda * np.sin(X / 31. + sem) * np.cos(Y / 37.) * (1 - np.exp(-(X / 40) ** 2)); h, w = X.shape; V = np.stack([X2, Y, Z], -1).reshape(-1, 3); i = (np.arange(h - 1)[:, None] * w + np.arange(w - 1)).ravel(); F = np.vstack([np.stack([i, i + 1, i + w], 1), np.stack([i + 1, i + w + 1, i + w], 1)]); return V, F, np.stack([X, Y, Z], -1).reshape(-1, 3)


def manchas_idade(sem=5, n=16, area=80.):
    R_ = np.random.default_rng(sem); q = [(R_.uniform(-area, area), R_.uniform(-area, area), R_.uniform(1.0, 3.2), R_.uniform(.25, .6)) for _ in range(n)]
    def f(c, T, A):
        x, y = np.nan_to_num(A[..., 0], nan=999.), np.nan_to_num(A[..., 1], nan=999.); m = np.zeros(x.shape, np.float32); nz = P.ruido(*x.shape, 14, 3, 6)
        for a, b, r, k in q: m = np.maximum(m, k * P.sobe(1.15 - np.hypot(x - a, (y - b) * .9) / r + .5 * (nz - .5), 0, .3))
        return c * (1 - .42 * m[..., None] * (1 - P.hexa('#A8683C')))
    return f


def cola_dedos(S, W, H, larg, centro, lista, sombra=True):
    """pinta os dedos numa folha à parte e cola sobre uma fatia (x para a direita, y para cima, z para o leitor)"""
    Q = Palco(W, H, G([centro[0], centro[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), larg)
    for i, k in enumerate(lista): poe_na_cena(Q, f'd{i}', **k)
    Q.pinta(luz=LZ_); m = np.isfinite(Q.Z); a = P.borra(m.astype(np.float32), .6); im = np.clip(Q.F.img, 0, 1).astype(np.float32); 
    if sombra: S.sombra(m, (1.2, -1.6), 2.0, .30)
    S.cola(im, a); return S
