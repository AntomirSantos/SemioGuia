"""Objetos da consulta e do exame, em milímetros: cada função devolve [(material, (v, f)), ...] para poses.moveis."""
from poses import *
from skimage.measure import marching_cubes
P.CORES.update({'plastico': ['#FFFFFF', '#F7F8F7', '#DFE4E4', '#B5BEC0', '#7E898C'], 'borr_lar': ['#F3B08A', '#DD7F52', '#B85A32', '#813B1D', '#4D210E'], 'ambar': ['#E0A565', '#BC7A3A', '#8E5423', '#5E3515', '#381E0B'], 'visor': ['#DCE7DF', '#C2D3C8', '#9FB5A8', '#74897D', '#4F6057'], 'luva_az': ['#CFE4F0', '#A4CADF', '#74A6C2', '#4B7A96', '#2D5167'],
    'cx1': ['#CFE3E4', '#9FC6C8', '#6FA3A6', '#487678', '#2B4D4F'], 'cx2': ['#F6E3BF', '#EACB91', '#CFA562', '#997540', '#634A26'], 'cx3': ['#EFC9BC', '#DE9F8C', '#C07661', '#8B5040', '#593126'], 'folha': ['#C9CFA0', '#A3AD72', '#7B874D', '#545F33', '#333B1E'], 'pano_cru': ['#F3E8D2', '#E2D2B2', '#C4AF88', '#927F5D', '#5F523B'], 'comp1': ['#FBE9E4', '#F2C5B8', '#D99583', '#A36554', '#6A3E32'], 'aluminio': ['#F4F6F7', '#DCE1E4', '#B7C0C5', '#87929A', '#5A656D'], 'algodao': ['#FFFFFF', '#FCFBF8', '#EFECE5', '#D2CDC2', '#A39D90'], 'aro_pr': ['#7D848A', '#4B5157', '#2C3035', '#181B1F', '#0B0C0E'], 'lente': ['#F2F8F8', '#E3EEEF', '#CADADC', '#A2B7BA', '#748B8F'], 'azul_c': ['#4F7E8C', '#2D5F6F', '#1A4452', '#0F2F3A', '#071C24']})
un = lambda v: G(v, float) / np.linalg.norm(v)


def quadro(d, n=(0, 0, 1)):
    """base com a coluna 0 na direção d (deitada no plano de normal n) e a coluna 2 = n"""
    n = un(n); d = G(d, float); d = un(d - (d @ n) * n); return np.stack([d, np.cross(n, d), n], 1)


def barra_(c, d, n, tam, r=2., mat='metal', k=5): return (mat, bloco(G(c, float), tam, r, R=quadro(d, n), n=k))
def cilindro(a, d, L, r, mat, r2=None, k=36): r2 = r if r2 is None else r2; b = min(r, r2) * .18; return (mat, torno([(r - b, 0), (r, b), (r2, L - b), (r2 - b, L)], a, d, k))


def escala(pec, c, k): c = G(c, float); return [(m, ((v - c) * k + c, f)) for m, (v, f) in pec]


def corda(pts, passo=6.):
    """pontos igualmente espaçados ao longo da linha (para o tubo não dar laço)"""
    q = G(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; t = np.linspace(0, s[-1], max(4, int(s[-1] / passo))); return np.stack([np.interp(t, s, q[:, i]) for i in range(3)], 1)


def martelo(c, d=(0, 1, 0), n=(0, 0, 1)):
    """martelo de reflexos: cabeça triangular de borracha, cabo de metal"""
    R = quadro(d, n); c = G(c, float); a = c + R[:, 2] * 9; h = 15.; tri = G([[22, 0], [-14, 36], [-14, -36]], float); q = []
    for i in range(3):
        for t in np.linspace(0, 1, 9)[:-1]: q.append(tri[i] * (1 - t) + tri[(i + 1) % 3] * t)
    q = G(q); m = q.mean(0); q = m + (q - m) * (1 - .10 * np.exp(-((np.linalg.norm(q - m, axis=1) - 36) / 6) ** 2))[:, None]; V, F_ = [], []; niv = [(-h / 2, .90), (-h / 2 + 2, 1.), (h / 2 - 2, 1.), (h / 2, .90)]
    for z, s in niv: V += [a + R @ G([115 + (m[0] + (x - m[0]) * s), m[1] + (y - m[1]) * s, z]) for x, y in q]
    k = len(q)
    for i in range(3):
        for j in range(k): p, r = i * k + j, i * k + (j + 1) % k; F_ += [[p, r, p + k], [r, r + k, p + k]]
    V += [a + R @ G([115 + m[0], m[1], -h / 2]), a + R @ G([115 + m[0], m[1], h / 2])]; o = 4 * k; F_ += [[o, (j + 1) % k, j] for j in range(k)] + [[o + 1, 3 * k + j, 3 * k + (j + 1) % k] for j in range(k)]
    return [('borr_lar', (G(V), G(F_))), cilindro(a - R[:, 0] * 95, R[:, 0], 200, 4.2, 'metal'), cilindro(a - R[:, 0] * 98, R[:, 0], 62, 6.2, 'metal'), barra_(a + R[:, 0] * 110, R[:, 0], n, (34, 15, 17.5), 3)]


def diapasao(c, d=(0, 1, 0), n=(0, 0, 1), pesos=True):
    R = quadro(d, n); c = G(c, float); a = c + R[:, 2] * 7; t = np.linspace(0, np.pi, 18); u = [a + R @ G([112, 13, 0])] + [a + R @ G([-22 - 13 * np.sin(x), 13 * np.cos(x), 0]) for x in t] + [a + R @ G([112, -13, 0])]
    r = [('metal', cano(corda(u), 4.0, n=160, lados=12)), cilindro(a - R[:, 0] * 33, -R[:, 0], 52, 3.6, 'metal'), cilindro(a - R[:, 0] * 84, -R[:, 0], 7, 8.5, 'metal')]
    return r + ([barra_(a + R @ G([92, s * 13, 0]), d, n, (26, 14, 14), 2.5) for s in (-1, 1)] if pesos else [])


def termometro(c, d=(0, 1, 0), n=(0, 0, 1)):
    R = quadro(d, n); c = G(c, float) + R[:, 2] * 5.5; return [barra_(c, d, n, (96, 19, 11), 5, 'plastico', 7), barra_(c + R @ G([66, 0, 0]), d, n, (46, 9, 7), 3.4, 'plastico'), cilindro(c + R @ G([86, 0, 0]), R[:, 0], 14, 2.6, 'metal'), barra_(c + R @ G([4, 0, 5.4]), d, n, (34, 11, 1.4), .6, 'visor'), barra_(c + R @ G([-32, 0, 5.4]), d, n, (11, 9, 2.2), 1., 'cx1')]


def lanterna(c, d=(0, 1, 0), n=(0, 0, 1)):
    R = quadro(d, n); c = G(c, float) + R[:, 2] * 7; u = R[:, 0]; return [cilindro(c - u * 62, u, 104, 6.4, 'metal'), cilindro(c + u * 42, u, 16, 6.4, 'metal', 8.4), cilindro(c + u * 58, u, 6, 8.4, 'metal', 8.0), cilindro(c + u * 63, u, 3, 6.6, 'lente'), cilindro(c - u * 70, u, 9, 4.2, 'preto'), barra_(c - u * 30 + R[:, 2] * 8.6, d, n, (54, 4.6, 1.8), .8)]


def abaixador(c, d=(0, 1, 0), n=(0, 0, 1), L=150., w=18.): return [('madeira', (lambda v, f: ((v * G([1, 1, 1.])) @ quadro(d, n).T + G(c, float) + G(n, float) * 1.6, f))(*_estadio(L, w, 2.6)))]


def _estadio(L, w, h, k=22):
    t = np.r_[np.linspace(-np.pi / 2, np.pi / 2, k), np.linspace(np.pi / 2, 3 * np.pi / 2, k)]; x = np.where(np.arange(2 * k) < k, L / 2 - w / 2, -L / 2 + w / 2); q = np.stack([x + w / 2 * np.cos(t), w / 2 * np.sin(t)], 1); V, F_ = [], []; m = len(q)
    for z, s in ((-h / 2, .97), (-h / 2 + .4, 1), (h / 2 - .4, 1), (h / 2, .97)): V += [[a * s, b * s, z] for a, b in q]
    for i in range(3):
        for j in range(m): p, r = i * m + j, i * m + (j + 1) % m; F_ += [[p, r, p + m], [r, r + m, p + m]]
    V += [[0, 0, -h / 2], [0, 0, h / 2]]; o = 4 * m; F_ += [[o, (j + 1) % m, j] for j in range(m)] + [[o + 1, 3 * m + j, 3 * m + (j + 1) % m] for j in range(m)]; return G(V, float), G(F_)


def fita_rolo(c, d=(1, 0, 0), voltas=5, larg=15., raio=26., solta=110.):
    """fita métrica enrolada, com a ponta solta: lâmina de pé sobre a mesa"""
    R = quadro(d); c = G(c, float); t = np.linspace(0, voltas * 2 * np.pi, 300); r = raio - (voltas * 2 * np.pi - t) * .42; P2 = np.stack([r * np.sin(t), -r * np.cos(t)], 1); fim = P2[-1]; s = np.linspace(0, 1, 50)[1:, None]; cauda = fim + np.hstack([s * solta, 16 * np.sin(s * 2.6) * s]); P2 = np.vstack([P2, cauda]); T = np.gradient(P2, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([-T[:, 1], T[:, 0]], 1); V = []; tor = np.r_[np.zeros(300), np.linspace(0, 1, 49) ** 1.5]
    for z, e in ((0, .6), (larg, .6), (larg, -.6), (0, -.6)): V.append(np.stack([P2[:, 0] + N[:, 0] * e + (z - larg / 2) * tor * N[:, 0] * .8, P2[:, 1] + N[:, 1] * e + (z - larg / 2) * tor * N[:, 1] * .8, (z - larg / 2) * (1 - .62 * tor) + larg / 2], 1))
    m = len(P2); V = np.vstack(V) @ R.T + c; F_ = []
    for a in range(4):
        b = (a + 1) % 4; i = np.arange(m - 1); F_ += np.stack([a * m + i, a * m + i + 1, b * m + i], 1).tolist() + np.stack([a * m + i + 1, b * m + i + 1, b * m + i], 1).tolist()
    return [('fita', (V, G(F_)))]


def _cabo(c, u): return [cilindro(c, u, 96, 13.5, 'preto'), cilindro(c + u * 94, u, 16, 14.2, 'metal'), cilindro(c - u * 7, u, 9, 13., 'metal')]


def otoscopio(c, d=(0, 1, 0), lado=(1, 0, 0)):
    u, l = un(d), un(lado); c = G(c, float) + G([0, 0, 15]); h = c + u * 128; return _cabo(c - u * 62, u) + [cilindro(h - u * 82, u, 60, 11, 'metal', 9)] + [cilindro(h - u * 14 - l * 15, l, 34, 14.5, 'preto'), cilindro(h - u * 14 + l * 19, l, 13, 12, 'preto', 9), cilindro(h - u * 14 + l * 32, l, 34, 8.4, 'aro_pr', 3.2), cilindro(h - u * 14 - l * 18, l, 4, 13.5, 'lente')]


def oftalmoscopio(c, d=(0, 1, 0), n=(0, 0, 1)):
    R = quadro(d, n); u = R[:, 0]; c = G(c, float) + R[:, 2] * 15; h = c + u * 84; pl = lambda L, w, e, x, z, m: (m, (lambda v, f: (v @ R.T + h + u * x + R[:, 2] * z, f))(*_estadio(L, w, e))); return _cabo(c - u * 62, u) + [cilindro(c + u * 46, u, 24, 9, 'metal', 8), pl(74, 34, 17, 28, 0, 'preto'), ('metal', torno([(6.5, 0), (8, .8), (8, 2.4), (6.6, 3)], h + u * 40 + R[:, 2] * 8.6, R[:, 2])), ('lente', torno([(5.8, 0), (5.6, .5)], h + u * 40 + R[:, 2] * 11.2, R[:, 2])), ('metal', torno([(9, 0), (9.6, .5), (9.6, 2), (9, 2.6)], h + u * 14 + R[:, 2] * 8.4, R[:, 2])), ('plastico', torno([(3, 0), (3, .5)], h + u * 14 + R[:, 2] * 11, R[:, 2]))]


def _nuvem(r, sem=1, amp=.075, n=46):
    x = np.linspace(-1.5, 1.5, n); X = np.stack(np.meshgrid(x, x, x, indexing='ij'), -1); R = np.random.default_rng(sem); f = np.linalg.norm(X, axis=-1) - 1
    for lam in (1.1, .6, .33):
        for _ in range(7): d = un(R.normal(0, 1, 3)); f = f + amp * lam * np.sin(X @ d * 2 * np.pi / lam + R.uniform(0, 6.3))
    v, t, _, _ = marching_cubes(f, 0.); return (v / (n - 1) * 3 - 1.5) * r, t


def algodao(c, k=3):
    r = []
    for i in range(k): a = 2.1 * i + .6; v, f = _nuvem(19 - 1.5 * i, i + 2); r.append(('algodao', (v * G([1, 1, .82]) + G(c, float) + G([24 * np.cos(a), 22 * np.sin(a), 15]), f)))
    return r


def luva(c, ang=0., l='R', mat='luva_az', chato=.55):
    """luva deitada: a mão do modelo, sem o antebraço, achatada"""
    p = paciente(2); D = dir_((0, -1)); membro(p, l, braco=(0, 0, -1), antebraco=(0, -1, 0)); mao(p, l, (0, -1, 0), (0, 0, -1)); dedos(p, l, 4, (4, 4, 4, 0), abre=5); v, f = p.pele(); w = sum((p.wp * (p.wi == i)).sum(1) for i, n in enumerate(p.ossos) if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo', 'antebraco')); m = p.junta(f'mao.{l}'); k = (w > .6) & (v[:, 1] < m[1] + 42); u, g = parte(v.astype(float), f, k); q = u and None if False else v[u].astype(float); q = q - q.mean(0); q[:, 2] *= chato; t = (q[:, 1] - q[:, 1].max() + 60) / 60; q[:, 0] *= 1 + .16 * P.sobe(t, .2, 1); q = q * 1.05; q = q @ rot((0, 0, 1), ang).T; q[:, 2] -= q[:, 2].min(); return [(mat, (q + G(c, float), g))]


def esteto_enrolado(c, ang=0., raio=62., grosso=1.2, voltas=1.35):
    """estetoscópio deitado sobre a mesa, com o tubo em volta"""
    R = rot((0, 0, 1), ang); c = G(c, float); z = 6 * grosso; t = np.linspace(-.5 * np.pi, -.5 * np.pi - voltas * 2 * np.pi, 60); rr = raio * np.linspace(.62, 1.06, 60); esp = np.stack([rr * np.cos(t), rr * np.sin(t) * .92, z + np.linspace(6 * grosso * 1.6, 0, 60) * (np.abs(np.linspace(0, 1, 60)) < .5)], 1); q0 = G([0, -raio * .25, z + 8]); pts = np.vstack([[q0 + G([16, 4, 0])], esp[4:]]); ult = esp[-1]; tg = un(esp[-1] - esp[-4]); y = ult + tg * 62 + G([0, 0, 0]); pts = np.vstack([pts, [ult + tg * 30, y]]); L = lambda q: G(q) @ R.T + c; r = [('esteto', cano(L(pts), 4.6 * grosso, n=260, lados=14))]; n2 = np.cross([0, 0, 1.], tg)
    for s in (-1, 1): a = y + tg * 34 + n2 * s * 24; b = y + tg * 92 + n2 * s * 40; e = y + tg * 128 + n2 * s * 22; r += [('esteto', cano(L([y - tg * 4, y + tg * 16 + n2 * s * 12, a]), 4. * grosso, n=30)), ('metal', cano(L([a, a + tg * 28 + n2 * s * 8, b, e]), 2.6 * grosso, n=50)), ('esteto', torno([(1.5, 0), (4.8 * grosso, 2), (5.4 * grosso, 7), (3 * grosso, 12)], L([e])[0], R @ (tg * .5 - n2 * s)))]
    pc = peca_esteto(L([q0 * G([1, 1, 0]) + G([-6, 2, 3])])[0], (0, 0, 1)); return r + pc


def aparelho_pa(c, ang=0., esc=1.):
    """manguito fechado, pera e manômetro sobre a mesa"""
    R = rot((0, 0, 1), ang); c = G(c, float); L = lambda *q: R @ (G(q, float) * esc) + c; d = R @ G([1., 0, 0]); r = [('manguito', bloco(L(0, 0, 15), (150 * esc, 118 * esc, 30 * esc), 13, R=R, n=8)), ('azul_c', bloco(L(58, 0, 17), (44 * esc, 112 * esc, 31 * esc), 12, R=R, n=8))]; g = L(118, -84, 14); r += manometro(g, (0, 0, 1), R @ G([0, 1., 0]), 30 * esc); pb = L(-20, -128, 22); r += pera(pb, R @ G([.86, -.5, 0]), 76 * esc, 21 * esc)
    r += [('tubo_pa', cano(G([L(40, -52, 14), L(66, -92, 6), L(92, -100, 6), L(104, -90, 6)]), 4., n=60)), ('tubo_pa', cano(G([L(6, -52, 14), L(4, -84, 6), L(-18, -98, 6), L(-34, -112, 12), L(-22, -126, 20)]), 4., n=70))]; return r, g


def relogio(c, ang=0.):
    R = rot((0, 0, 1), ang); c = G(c, float); t = np.linspace(-1, 1, 41); q = np.stack([0 * t, t * 98, 5 + 0 * t], 1); w = np.interp(np.abs(t), [0, .2, 1], [11, 10.5, 8.5]); V = np.vstack([np.stack([q[:, 0] + s * w, q[:, 1], q[:, 2] + z], 1) for s, z in ((-1, 0), (1, 0), (1, 2.6), (-1, 2.6))]) @ R.T + c; m = 41; F_ = []
    for a in range(4): b = (a + 1) % 4; i = np.arange(m - 1); F_ += np.stack([a * m + i, a * m + i + 1, b * m + i], 1).tolist() + np.stack([a * m + i + 1, b * m + i + 1, b * m + i], 1).tolist()
    k = c + G([0, 0, 6]); return [('couro_r', (V, G(F_))), ('metal', torno([(19, 0), (20.5, 1), (20.5, 6), (18.6, 8)], k, (0, 0, 1))), ('mostrador', torno([(18.4, 7.4), (18, 7.8)], k, (0, 0, 1))), cilindro(k + R @ G([20, 0, 3.4]), R @ G([1., 0, 0]), 4, 2.4, 'metal'), barra_(k + R @ G([3.2, 2.6, 8.8]), R @ G([.78, .62, 0]), (0, 0, 1), (10, 1.5, .8), .3, 'preto', 3), barra_(k + R @ G([-1.6, 6, 9.4]), R @ G([-.26, .96, 0]), (0, 0, 1), (14, 1.2, .8), .3, 'preto', 3)], k + G([0, 0, 8.2])
P.CORES['couro_r'] = ['#B98A64', '#94643F', '#6C4427', '#482B16', '#2A180B']


def caderno(c, ang=0., w=135., h=195.):
    """caderno aberto, em branco"""
    R = rot((0, 0, 1), ang); c = G(c, float); r = [('cx1', bloco(c + G([0, 0, 2]), (2 * w + 14, h + 12, 4), 1.6, R=R, n=4))]; u = np.linspace(0, 1, 40)
    for s in (-1, 1):
        z = 5 + 13 * np.sin(np.pi * np.clip(u, 0, 1) ** .55) ** .8 * (1 - .55 * u) + 2 * (1 - u); V, F_ = [], []
        for y in (-h / 2, h / 2): V += [[s * x * w, y, zz] for x, zz in zip(u, z)]
        for y in (-h / 2, h / 2): V += [[s * x * w, y, 3.6] for x in u]
        i = np.arange(39); 
        for a, b in ((0, 40), (80, 0), (40, 120)): F_ += np.stack([a + i, a + i + 1, b + i], 1).tolist() + np.stack([a + i + 1, b + i + 1, b + i], 1).tolist()
        F_ += [[39, 79, 119], [79, 159, 119]]; r.append(('papel', (G(V, float) @ R.T + c, G(F_))))
    return r


def caneta(a, b, mat='azul_c'):
    a, b = G(a, float), G(b, float); u = un(b - a); L = np.linalg.norm(b - a); return [cilindro(a + u * 12, u, L - 12, 4.4, mat), cilindro(a, u, 13, 1.2, 'metal', 3.8), cilindro(a + u * (L * .55), u, 3, 4.8, 'metal')]


def oculos_mesa(c, ang=0., esc=1.):
    from personagens import oculos
    p = paciente(2); r = []; o = oculos(p, 'redondo'); T = np.vstack([q[1] for q in o]); m = .5 * (T.min(0) + T.max(0)); R = rot((0, 0, 1), ang) @ rot((1, 0, 0), 0)
    for q in o: v = (q[1].astype(float) - m) * esc; r.append(('aro_pr', (v @ R.T + G(c, float), q[2])))
    zz = min(x[1][0][:, 2].min() for x in r); return [(a, (v - G([0, 0, zz - G(c, float)[2]]), f)) for a, (v, f) in r]


def caixa_rem(c, tam=(62, 118, 24), ang=0., mat='cx1'):
    R = rot((0, 0, 1), ang); c = G(c, float); return [(mat, bloco(c + G([0, 0, tam[2] / 2]), tam, 1.6, R=R, n=4)), ('papel', bloco(c + R @ G([0, tam[1] * .08, 0]) + G([0, 0, tam[2] + .9]), (tam[0] * .99, tam[1] * .42, 1.0), .4, R=R, n=3))]


def cartela(c, ang=0., nx=2, ny=5, vazios=(0, 1, 2, 5), mat='comp1'):
    R = rot((0, 0, 1), ang); c = G(c, float); w, h = nx * 23 + 10, ny * 19 + 8; r = [('aluminio', bloco(c + G([0, 0, 2]), (w, h, 1.6), .7, R=R, n=3))]
    for i in range(nx * ny):
        x, y = (i % nx - (nx - 1) / 2) * 23, ((i // nx) - (ny - 1) / 2) * 19; q = c + R @ G([x, y, 0]) + G([0, 0, 2.8]); v, f = travesseiro_(8.4, 6.2, 5.2)
        r.append(('aluminio' if i in vazios else mat, ((v * (G([1, 1, .28]) if i in vazios else 1)) @ R.T + q, f)))
    return r


def travesseiro_(a, b, h, n=18):
    t = np.linspace(0, 2 * np.pi, 2 * n, endpoint=False); f_ = np.linspace(0, np.pi / 2, 8); V = np.vstack([np.stack([a * np.cos(k) * np.cos(t), b * np.cos(k) * np.sin(t), np.full(2 * n, h * np.sin(k) ** .8)], 1) for k in f_]); m = 2 * n; F_ = []
    for i in range(7):
        for j in range(m): p, r = i * m + j, i * m + (j + 1) % m; F_ += [[p, r, p + m], [r, r + m, p + m]]
    return V, G(F_)


def conta_gotas(c, h=78., r=17., mat='ambar'): c = G(c, float); u = G([0, 0, 1.]); return [(mat, torno([(r - 3, 0), (r, 3), (r, h * .62), (r * .9, h * .70), (r * .46, h * .80), (r * .46, h * .84)], c, u)), ('preto', torno([(r * .60, h * .80), (r * .64, h * .82), (r * .64, h * 1.0), (r * .5, h * 1.03), (r * .34, h * 1.06), (r * .36, h * 1.28), (r * .2, h * 1.36)], c, u)), ('papel', torno([(r + .3, h * .12), (r + .5, h * .14), (r + .5, h * .52), (r + .3, h * .54)], c, u))]


def deitado_(pec, c, ang=0., eixo=(0, 1, 0)):
    """deita um objeto que estava de pé na origem"""
    R = rot((0, 0, 1), ang) @ G([[1., 0, 0], [0, 0, 1.], [0, -1., 0]]); r = [(m, (v @ R.T, f)) for m, (v, f) in pec]; z = min(v[:, 2].min() for _, (v, _f) in r); return [(m, (v + G(c, float) - G([0, 0, z]), f)) for m, (v, f) in r]


def bombinha(c, ang=0.): return deitado_([('cx3', bloco((0, 0, 38), (25, 31, 76), 9, n=8)), ('cx3', bloco((0, -24, 12), (22, 40, 22), 7, R=rot((1, 0, 0), 14), n=8)), ('metal', torno([(9, 0), (10.6, 2), (10.6, 26), (8.6, 30)], (0, 2, 74), (0, 0, 1)))], c, ang)
def colirio(c, ang=0.): return deitado_([('plastico', torno([(10, 0), (12, 2), (12, 34), (10, 40), (5, 44)], (0, 0, 0), (0, 0, 1))), ('cx1', torno([(7, 42), (7.6, 44), (7.0, 62), (4, 66)], (0, 0, 0), (0, 0, 1))), ('papel', torno([(12.3, 8), (12.5, 9), (12.5, 27), (12.3, 28)], (0, 0, 0), (0, 0, 1)))], c, ang)


def folhas(c, k=16, sem=3, raio=42.):
    """punhado de folhas secas"""
    R_ = np.random.default_rng(sem); r = []; u = np.linspace(-1, 1, 15); V0 = []; F_ = []
    for i in range(k):
        L, w = R_.uniform(17, 27), R_.uniform(6, 10); a = R_.uniform(0, 360); q = R_.normal(0, raio * .42, 2); t = R_.uniform(-26, 26); R = rot((0, 0, 1), a) @ rot((1, 0, 0), t) @ rot((0, 1, 0), R_.uniform(-18, 18)); la = w * (1 - np.abs(u) ** 1.7); V = []
        for s in (-1, 0, 1): V.append(np.stack([u * L, s * la, 3.6 * (abs(s)) + 5 * u ** 2 * R_.uniform(-1, 1)], 1))
        V = np.vstack(V) @ R.T + G([*q, 9 + i * 1.3]); V[:, 2] = np.maximum(V[:, 2], 1.); o = len(V0) * 45; j = np.arange(14); F_ += [np.vstack([np.stack([o + a_ * 15 + j, o + a_ * 15 + j + 1, o + (a_ + 1) * 15 + j], 1), np.stack([o + a_ * 15 + j + 1, o + (a_ + 1) * 15 + j + 1, o + (a_ + 1) * 15 + j], 1)]) for a_ in (0, 1)]; V0.append(V + G(c, float))
    return [('folha', (np.vstack(V0), np.vstack(F_)))]


P.CORES['pano_esc'] = ['#8E7853', '#6E5B3C', '#523F29', '#38291A', '#22180F']


def sacola(c, ang=0., w=165., h=250., alto=30.):
    """sacola de pano deitada, com a boca aberta para -y e duas alças"""
    R = rot((0, 0, 1), ang); c = G(c, float); u = np.linspace(0, 1, 46); t = np.linspace(0, 2 * np.pi, 90, endpoint=False); r = []
    for k, mat in ((1., 'pano_cru'), (.94, 'pano_esc')):
        V = []
        for y in u:
            a = w * (1 - .10 * np.exp(-((y - .5) / .3) ** 2)) * min(1, .35 + 1.05 * np.sqrt(max(0, 1 - y) * 6 + .02)) if y > .8 else w * (1 - .05 * np.sin(np.pi * y)); b = alto * (.42 + .58 * (1 - y) ** 1.1) * (1 if y < .94 else .5); X = a * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .55; Z = b * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .72; Z = np.where(Z > 0, Z * (1 + .16 * np.sin(X / 23. + 5 * y) + .12 * np.sin(X / 11. - 7 * y)), Z * .35); f_ = 1. if k == 1. else .74; V.append(np.stack([X * (1. if k == 1. else .985), np.full(90, -h / 2 + y * h + (0 if k == 1. else 3.)), Z * f_ + alto * .38], 1))
        V = np.vstack(V); i, j = np.meshgrid(np.arange(45), np.arange(90), indexing='ij'); a_ = (i * 90 + j).ravel(); b_ = (i * 90 + (j + 1) % 90).ravel(); F_ = np.vstack([np.stack([a_, b_, a_ + 90], 1), np.stack([b_, b_ + 90, a_ + 90], 1)]); fim = len(V); V = np.vstack([V, [[0, h / 2, alto * .38]]]); F_ = np.vstack([F_, np.stack([45 * 90 + np.arange(90), 45 * 90 + (np.arange(90) + 1) % 90, np.full(90, fim)], 1)]); r.append((mat, (V @ R.T + c, F_)))
    r.append(('pano_cru', cano(G([c + R @ G(q, float) for q in ((-62, -h / 2 + 30, alto * 1.38), (-68, -h / 2 + 96, alto * 1.44), (-40, -h / 2 + 156, alto * 1.40), (10, -h / 2 + 176, alto * 1.40), (58, -h / 2 + 148, alto * 1.42), (74, -h / 2 + 88, alto * 1.44), (64, -h / 2 + 30, alto * 1.38))]), 5.4, n=120)))
    return r
