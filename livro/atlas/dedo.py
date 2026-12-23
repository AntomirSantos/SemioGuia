"""Ponta de dedo em 3D, feita por medida (mm), com a unha à parte: normal, vidro de relógio, colher, linhas de Beau e unha descolada."""
from poses import *
P.CORES.update({'unha': ['#FFF6EF', '#FBE3D9', '#EFC3B4', '#C78F7E', '#8A5A4C'], 'unha_o': ['#FFFDF2', '#F8F0D8', '#E8D9B0', '#BFA878', '#84704A']})


def sup(u, th, tipo):
    """superfície do dedo: u (mm) da base cortada (0) até a ponta (58); th = ângulo da secção, 0 no dorso, positivo para um lado. devolve (x lado, y comprimento, z altura)"""
    L = 58.; t = np.clip(u / L, 0, 1); k = np.clip((u - 40) / 18., 0, 1); fim = np.sqrt(np.clip(1 - k ** 2.4, 0, 1)); vr = tipo == 'vidro'; nó = np.exp(-((u - 17) / 7.) ** 2); w = (8.3 + .7 * nó - .5 * t + (2.5 * np.exp(-((u - 45) / 10) ** 2) if vr else 0)) * fim; hd = (6.6 + .7 * nó - 1.0 * t + (2.0 * np.exp(-((u - 41) / 9) ** 2) if vr else 0)) * fim; hp = (7.0 - .3 * nó + .9 * np.exp(-((u - 44) / 9) ** 2) + (1.6 * np.exp(-((u - 46) / 10) ** 2) if vr else 0)) * fim
    s, c = np.sin(th), np.cos(th); e = .86; x = w * np.sign(s) * np.abs(s) ** e; z = np.where(c > 0, hd, hp) * np.sign(c) * np.abs(c) ** e; return x, u, z


UC, HL, HW = 46.4, 7.6, 6.2      # centro, meia altura e meia largura da unha


def elipse(x, u): return np.abs(x / HW) ** 2.6 + np.abs((u - UC) / HL) ** np.where(u < UC, 2.5, 3.6)


def altura(x, u, tipo):
    """altura do dorso no ponto (x, u) por busca do ângulo"""
    th = np.arcsin(np.clip((np.abs(x) / np.maximum(sup(u, np.full_like(u, np.pi / 2), tipo)[0], 1e-3)), 0, .98) ** (1 / .86)); return sup(u, th, tipo)[2]


def dedo(tipo='normal', n=230, m=150):
    u = 58 * (1 - (1 - np.linspace(0, 1, n)) ** 1.5); th = np.linspace(-np.pi, np.pi, m, endpoint=False); U, T_ = np.meshgrid(u, th, indexing='ij'); x, y, z = sup(U, T_, tipo); e = elipse(x, U); cima = np.cos(T_) > .1; vale = np.where(cima, -(.75 if tipo != 'colher' else .95) * P.sobe(1.10 - e, 0, .5), 0); prega = np.where(cima, .85 * np.exp(-((e - 1.42) / .30) ** 2) * (.55 + .75 * P.sobe(UC - U, -4, 5)), 0); z = z + vale + prega
    V = np.stack([x, y, z], -1).reshape(-1, 3); a = (np.arange(n - 1)[:, None] * m + np.arange(m)).ravel(); b = (np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); F = np.vstack([np.stack([a, a + m, b], 1), np.stack([b, a + m, b + m], 1)]); return V, F, V.copy()


def unha(tipo='normal', n=120, m=90):
    """lâmina da unha: grade (largura, comprimento) apoiada no leito"""
    a, b = np.meshgrid(np.linspace(-1, 1, m), np.linspace(-1, 1, n), indexing='xy'); lar = (1 - .10 * np.clip(-b, 0, 1) ** 3 - .30 * np.clip(-b, 0, 1) ** 9); x = a * HW * .985 * lar; q = np.where(b < 0, 1.0 * (1 - .16 * np.abs(a) ** 2.5), 1 - .10 * np.abs(a) ** 3); u = UC + b * HL * q; y = u.copy(); z = altura(x, np.minimum(u, 55.2), tipo) - .15 + .55 * (1 - a ** 4); f = P.sobe(b, .35, 1.)
    if tipo == 'normal' or tipo == 'beau' or tipo == 'solta': z = z + .3 * (1 - b ** 2) + .5 * f; y = y + 1.3 * f * P.sobe(b, .6, 1)
    if tipo == 'vidro': z = z + 2.1 * (1 - .9 * b ** 2) * (1 - .55 * a ** 2) - 1.3 * f; y = y + 1.0 * f
    if tipo == 'colher': z = z + 1.5 * np.abs(a) ** 2.2 * (.5 + .5 * P.sobe(b, -.9, .2)) + 3.0 * P.sobe(b, -.25, 1) ** 1.7 - .7 * (1 - a ** 2) * (1 - b ** 2); y = y + 1.0 * f
    if tipo == 'beau': z = z - .62 * np.exp(-((b + .22 + .10 * a ** 2) / .085) ** 2) - .5 * np.exp(-((b - .30 + .10 * a ** 2) / .075) ** 2)
    if tipo == 'solta': z = z + .9 * P.sobe(b, .15, 1)
    V = np.stack([x, y, z], -1).reshape(-1, 3); i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); F = np.vstack([np.stack([i, i + 1, i + m], 1), np.stack([i + 1, i + m + 1, i + m], 1)]); A = np.stack([a, b, np.zeros_like(a)], -1).reshape(-1, 3); return V, F, A


def pinta_pele_dedo(tipo):
    def f(c, T, A):
        x, u, z = (np.nan_to_num(A[..., i], nan=-99) for i in range(3)); ok = np.isfinite(A[..., 0]); cima = P.sobe(z, .5, 3) * ok; r = np.zeros(x.shape, np.float32)
        for u0, fo in ((13.6, .6), (16.4, 1.), (19.2, .75)): r = np.maximum(r, fo * np.exp(-((u - u0 - .03 * x * x * np.sign(u0 - 16.4)) / .34) ** 2) * P.sobe(6.2 - np.abs(x), 0, 2.5) * cima)
        e = elipse(x, u); r = np.maximum(r, .55 * np.exp(-((e - 1.10) / .055) ** 2) * cima); ros = (.30 * np.exp(-((e - 1.4) / .6) ** 2) * cima + .34 * P.sobe(u, 48, 58) * ok + .24 * np.exp(-((u - 16.5) / 6) ** 2) * cima); c = c * (1 - np.clip(ros, 0, .8)[..., None] * (1 - P.hexa('#F0A48E')) * .8); return (c * (1 - (.62 * r)[..., None] * (1 - P.hexa('#7C4A35')))).astype(np.float32)
    return f


def pinta_unha(tipo):
    from scipy.ndimage import gaussian_filter as gf
    R_ = np.random.default_rng(3); on = gf(R_.standard_normal(240), 9) * 9
    def f(c, T, A):
        a, b = (np.nan_to_num(A[..., i], nan=9.) for i in (0, 1)); ok = np.isfinite(A[..., 0]); lu = P.sobe(-.60 - b + .30 * a * a * -1, -.03, .05) * ok * (0 if tipo in ('vidro',) else 1); c = c * (1 - .62 * lu[..., None]) + P.hexa('#FFF8F1') * .62 * lu[..., None]
        borda = .80 - .10 * (1 - a * a) if tipo != 'solta' else -.02 + .10 * np.interp(a, np.linspace(-1, 1, 240), on) + .20 * a * a; li = P.sobe(b - borda, -.02, .03) * ok; cor = P.hexa('#FFFDF4' if tipo != 'solta' else '#F5EBC4'); k = (.86 if tipo != 'solta' else .90) * li; c = c * (1 - k[..., None]) + cor * k[..., None]
        if tipo == 'solta': r = np.exp(-((b - borda) / .035) ** 2) * ok; c = c * (1 - .42 * r[..., None] * (1 - P.hexa('#B98A3C')))
        if tipo == 'beau':
            for b0 in (-.22, .30): r = np.exp(-((b - b0 + .10 * a * a) / .05) ** 2) * ok; l = np.exp(-((b - b0 - .10 + .10 * a * a) / .04) ** 2) * ok; c = c * (1 - .46 * r[..., None] * (1 - P.hexa('#9A5E4E'))); c = c + (1 - c) * .42 * l[..., None]
        br = (np.exp(-(((a + .36) / .15) ** 2)) * P.sobe(b, -.62, -.4) * P.sobe(.68 - b, 0, .25) * .50 * ok) if tipo not in ('colher', 'beau') else (np.exp(-(((a + .1) / .30) ** 2 + ((b - .05) / .34) ** 2)) * -.0 * ok)
        if tipo == 'colher': fu = np.exp(-(((a - .04) / .42) ** 2 + ((b - .02) / .42) ** 2)) * ok; c = c * (1 - .30 * fu[..., None] * (1 - P.hexa('#B06A5A'))); br = np.exp(-(((a + .66) / .09) ** 2)) * P.sobe(b, -.5, -.2) * P.sobe(.8 - b, 0, .2) * .55 * ok
        c = c + (1 - c) * np.clip(br, 0, 1)[..., None]; lg = .018 * np.sin(a * 34) * ok; return np.clip(c * (1 + lg[..., None]), 0, 1).astype(np.float32)
    return f


def cena_dedo(nome, tipo, vista='cima', W=300, H=420):
    """vista: cima (dorso) ou lado (perfil)"""
    cam = (0, 33, 0); S = Palco(W, H, G([0, 31., 0]), G([1., 0, 0]), G([0, 1., 0]), 44) if vista == 'cima' else Palco(W, H, G([0, 31., 0]), G([0, 0, 1.]), G([0, 1., 0]), 44); S.objeto('pele', [('dedo', *dedo(tipo))], None, 'pele', corfun=pinta_pele_dedo(tipo)); S.objeto('unha', [('unha', *unha(tipo))], None, 'unha', corfun=pinta_unha(tipo)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva(nome, reduz=W)


if __name__ == '__main__':
    for a in sys.argv[1:]: t, v = a.split('-'); cena_dedo(f'd37-{t}-{v}', t, v)
