"""Vascular periférico, membros (114, 121, 122, 123, 125, 127, 129, 132). uso: i_vasc.py s114 | s121a..c | s122a|b | s123a|b | s125a..e | s127 | s129a|b | s132"""
import sys, os
from poses import *
import pe, cena, maos, gente, veias
import pintura as P
from arterias import OSSO, cadeia, giro_perna
from cena import malha
from scipy.spatial import cKDTree
un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q'])); N3 = int(os.environ.get('NV', 3))
P.CORES.update({'veia_s': ['#D8E4F1', '#A9C0DA', '#7793B8', '#4B6488', '#2C3E58'], 'veia_f': ['#C9D6EA', '#93AAD0', '#5F7BAA', '#3A5180', '#22314F'], 'coag': ['#B0605A', '#7E3434', '#561D20', '#351013', '#1D0709'], 'musc_t': ['#FBD3C6', '#EDAA99', '#CF7C6C', '#985145', '#602D25'], 'art_v': ['#FF9A86', '#E8553F', '#BE2B1B', '#80180F', '#4D0C07']})


def leva(p, l):
    """do atlas (perna esquerda, espelhada para a direita) para a perna do personagem"""
    s = 1 if l == 'L' else -1; A = [G(OSSO[k], float) * (s, 1, 1) for k in ('quadril', 'joelho', 'tornozelo', 'ponta')]; B = [p.junta(f'coxa.{l}'), p.junta(f'perna.{l}'), p.junta(f'pe.{l}'), p.junta(f'artelhos.{l}', True)]; M = giro_perna(p, l); return lambda v: cadeia(G(v, float) * (s, 1, 1), A, B, M)


def linha(k, n=9, ax=2, desce=True):
    v = malha(k)[0].astype(float); a = v[:, ax]; b = np.linspace(a.max(), a.min(), n + 1); q = G([v[(a <= b[i]) & (a >= b[i + 1])].mean(0) for i in range(n) if ((a <= b[i]) & (a >= b[i + 1])).any()]); return q if desce else q[::-1]


def alisa_(q, voltas=3):
    q = G(q, float)
    for _ in range(voltas): r = q.copy(); r[1:-1] = .25 * q[:-2] + .5 * q[1:-1] + .25 * q[2:]; q = r
    return q


def fio(nome, pts, r, n=170, lados=16): v, f = gente.tubo(G(pts, float), list(r), list(r), n=n, lados=lados); return nome, v, f


FEM = lambda: np.vstack([linha('FJ2074', 9), linha('FJ2086', 7)[1:]]); TIB = lambda: linha('FJ2087', 12); SAF = lambda: linha('FJ2103', 16); FEMV = lambda: np.vstack([linha('FJ2102', 9), linha('FJ2117', 7)[1:]])
TIBV = lambda: linha('FJ2118', 11); FIBV = lambda: linha('FJ2187', 9); PARVA = lambda: linha('FJ2121', 12)


ART = [(49, -123, 818), (50, -137, 770), (47, -139, 715), (44, -133, 660), (42, -120, 605), (46, -110, 550), (56, -96, 490), (66, -78, 445), (73, -62, 405), (76, -57, 375), (80, -60, 345), (84, -66, 318), (84, -63, 292), (78, -60, 262), (70, -61, 232), (65, -63, 200), (62, -66, 166), (60, -65, 138), (58, -61, 108), (55, -55, 78), (53, -52, 54), (54, -54, 28), (56, -62, -2), (56, -66, -22)]
SAFM = [(33, -144, 783), (22, -119, 716), (20, -105, 671), (18, -97, 618), (17, -88, 563), (15, -79, 511), (17, -67, 462), (26, -58, 409), (33, -60, 361), (33, -67, 309), (32, -72, 256), (36, -74, 207), (45, -79, 159), (52, -83, 101), (56, -88, 55), (59, -97, 20), (63, -110, -4), (68, -126, -20)]
VPOP = [(38, -142, 795), (38, -146, 750), (38, -134, 690), (42, -118, 640), (50, -111, 590), (58, -103, 540), (68, -90, 494), (78, -76, 455), (82, -68, 415), (83, -59, 381), (85, -59, 350), (87, -63, 322)]
VTIB = [(87, -63, 322), (84, -64, 292), (74, -63, 262), (60, -63, 235), (51, -63, 205), (47, -65, 175), (45, -65, 145), (43, -61, 115), (43, -55, 88), (44, -51, 58), (47, -52, 30), (48, -57, -2)]
VFIB = [(87, -63, 322), (89, -60, 288), (88, -56, 252), (86, -52, 215), (81, -49, 175), (76, -47, 146), (70, -47, 106), (66, -48, 75), (65, -47, 38)]


def engrossa(p, l, ts, ks, frente=0.):
    """engrossa (ou afina) a perna em volta do próprio eixo; t: 0 quadril, 1 joelho, 2 tornozelo, 2,6 ponta do pé"""
    a = p.a0; h, j, t, e = (p.cab[p.ix[f'{o}.{l}']].astype(float) for o in ('coxa', 'perna', 'pe', 'artelhos')); z = a[:, 2]; u = np.where(z > j[2], np.clip((h[2] - z) / (h[2] - j[2]), -.4, 1), 1 + np.clip((j[2] - z) / (j[2] - t[2]), 0, 1.6)); w = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('coxa', 'perna', 'pe', 'artelhos') if f'{o}.{l}' in p.ix); k = np.interp(u, ts, ks)
    ex = np.where((u <= 1)[:, None], h + np.clip(u, 0, 1)[:, None] * (j - h), j + np.clip(u - 1, 0, 1.05)[:, None] * (t - j)); r = p.v0 - ex; r[:, 2] = 0; pezinho = P.sobe(-(a[:, 1] - t[1]), 14, 60) * P.sobe(120 - z, 0, 50); r[:, 1] *= (1 - pezinho); n = gente.normais(p.v0.astype(float), p.f); p.v0 = (p.v0 + (w * k)[:, None] * r + (w * pezinho * frente * P.sobe(z, 14, 44))[:, None] * n).astype(np.float32); p.T = None; return p


def teia(p, centros, raio=26., n=11, sem=2, cor='#A8324A', forca=.75, meia=.55):
    """telangiectasias: vasinhos em teia que saem de um ponto; cada centro (x,y,z) em repouso"""
    R = np.random.default_rng(sem); L = []; a0 = p.a0; no = gente.normais(p.v0.astype(float), p.f)
    for c in centros:
        c = G(c, float); i = np.argmin(np.linalg.norm(a0 - c, axis=1)); c = a0[i].astype(float); m = no[i]; e = np.cross(m, [0, 0, 1.]); e /= np.linalg.norm(e); g = np.cross(m, e)
        for k in range(n):
            th = 2 * np.pi * k / n + R.uniform(-.25, .25); Lr = raio * R.uniform(.55, 1.); t = np.linspace(.04, 1, 9); d = th + np.cumsum(R.normal(0, .20, 9)); q = c + np.cumsum((np.cos(d)[:, None] * e + np.sin(d)[:, None] * g) * Lr / 9, 0); L.append((q, 1.))
            if R.random() < .75: j = R.integers(3, 6); d2 = d[j] + R.choice([-1, 1]) * R.uniform(.5, .9) + np.cumsum(R.normal(0, .2, 6)); L.append((np.vstack([q[j], q[j] + np.cumsum((np.cos(d2)[:, None] * e + np.sin(d2)[:, None] * g) * Lr * .09, 0)]), .75))
    pts, K = [], []
    for q, k in L: u = np.linspace(0, 1, 60); w = np.linspace(0, 1, len(q)); c = np.stack([np.interp(u, w, q[:, i]) for i in range(3)], 1); pts.append(c); K.append(k * (1 - .55 * u))
    pts, K = np.vstack(pts), np.concatenate(K); t_ = cKDTree(a0); d, j = t_.query(pts, k=8); s = (a0[j] * (1 / (d + .6) ** 2)[..., None]).sum(1) / (1 / (d + .6) ** 2).sum(1)[:, None]; s = np.vstack([alisa_(q_, 14) for q_ in s.reshape(-1, 60, 3)]); t = cKDTree(s); lo, hi = s.min(0) - 6, s.max(0) + 6
    def f(c, T, A, sk):
        m = (sk > .02) & np.all((A > lo) & (A < hi), -1); w = np.zeros(sk.shape, np.float32)
        if m.any(): dd, jj = t.query(A[m], distance_upper_bound=5.); o = np.isfinite(dd); z = np.zeros(len(dd), np.float32); kk = K[np.minimum(jj, len(K) - 1)]; z[o] = np.exp(-(np.maximum(dd[o] - .35, 0) / (meia * kk[o] + .12)) ** 2) * np.minimum(1, kk[o] + .2); w[m] = z
        w = (w * sk * forca)[..., None]; return c * (1 - w * (1 - P.hexa(cor)))
    return f


def so_perna(l, zmax):
    """só a perna, sem a mão que fica ao lado dela"""
    s = 1 if l == 'L' else -1
    def f(p): bra = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); return (p.a0[:, 0] * s > 0) & (p.a0[:, 2] < zmax) & (bra < .3)
    return f


def s114(q=''):
    """abertura 7: perna direita em passo, vista por dentro, com as artérias e a safena"""
    p = paciente(N3); pe.esculpe(p); de_pe(p, .12); membro(p, 'R', coxa=(-.05, -.76, -.65), perna=(.02, .40, -.92), pe=(-.08, -.97, -.22)); j, t = p.junta('perna.R'), p.junta('pe.R'); c = .5 * (j + t); S = cena_(900, 900, (c[0], c[1] + 40, c[2] + 4), 90, 3, 640); ele(S, p, (), so=so_perna('R', 860), cabelo=False, mais=pe.detalhes(p, .8)); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); f = leva(p, 'R'); on = np.ones_like(lv)
    pe.por_dentro(S, pe.ossos(p, 'R', ('femur', 'patela', 'tibia', 'fibula', 'talus', 'calcaneo')), 'osso', .36, on, livre=lv)
    pe.por_dentro(S, [fio('art', alisa_(f(ART), 3), (6.2, 6.0, 5.6, 5.2, 4.8, 4.2, 3.8, 3.4))], 'art_v', .95, on, linha=1., livre=lv); sa = G(SAFM, float); pe.por_dentro(S, [fio('safena', alisa_(f(sa), 3), (5.4, 5.2, 4.8, 4.2, 3.8))], 'veia_s', .95, on, linha=1., livre=lv); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i114', reduz=int(900 * ESC)); anota('i114', art=f(ART)[4], saf=f(sa)[6], tib=f(ART)[18])


def mao_unica(l='L', eixo=(0, 0, 1), palma=(0, 1, 0), abre=5, flex=None, dono=None):
    """uma mão com punho, na vertical, para comparar cores"""
    p = (dono or mulher)(N3); s = 1 if l == 'L' else -1; membro(p, l, braco=eixo, antebraco=eixo); mao(p, l, eixo, palma); dedos(p, l, flex or {'indicador': (2, 5, 3), 'medio': (0, 4, 3), 'anelar': (2, 6, 4), 'minimo': (4, 8, 5)}, polegar=(2, 4, 6, 0), abre=abre); return p


def cor_dedos(p, l, tom, forca, meio=None, clareia=False, dedos_=('indicador', 'medio', 'anelar', 'minimo'), nitido=2.2, unhas=None):
    """muda a cor dos dedos até um limite nítido, no meio da falange do meio (meio=None) ou no ponto t da falange média"""
    A_, b_ = p._fk(); lim = {}
    val = np.zeros(len(p.a0), np.float32); a0 = p.a0.astype(float)
    for d in dedos_:
        w = sum((p.wp * (p.wi == p.ix[f'{d}{i}.{l}'])).sum(1) for i in (1, 2, 3)); h1, h2, h3 = (p.cab[p.ix[f'{d}{i}.{l}']].astype(float) for i in (1, 2, 3)); fim = p.cau[p.ix[f'{d}3.{l}']].astype(float); e = un(h2 - h1); t0 = (h1 + (h2 - h1) * (.62 if meio is None else meio)) @ e; u = a0 @ e - t0; ok = w > .5; val = np.where(ok, np.maximum(val, P.sobe(u, -nitido, nitido)), val)
    from i_resp import campo
    if clareia:
        def f(c, T, A, sk): m = g(c, T, A, sk)[..., None]; L = c.max(-1, keepdims=True) * .55 + .45 * c.mean(-1, keepdims=True); return c * (1 - m) + m * np.clip((L * .80 + .24) * P.hexa(tom), 0, 1)
        import i_resp; g_ = campo(p, val, '#000000', 1.); 
        def g(c, T, A, sk): o = np.ones_like(c); return 1 - g_(o, T, A, sk)[..., 0]
        def f(c, T, A, sk): m = (g(c, T, A, sk) * forca)[..., None]; L = c.max(-1, keepdims=True) * .45 + .55 * c.mean(-1, keepdims=True); return c * (1 - m) + m * np.clip(L * .88 + .15, 0, 1) * P.hexa(tom)
        return f
    return campo(p, val, tom, forca)


def s121(q):
    p = mao_unica('L', palma=(0, 1, 0), abre=4); w = p.junta('mao.L'); C = w + G([-4, 0, 64.]); S = cena_(520, 640, tuple(C), 0, 0, 188); cor = {'a': cor_dedos(p, 'L', '#FDF9F2', .94, clareia=True), 'b': cor_dedos(p, 'L', '#7B8FC4', .80), 'c': cor_dedos(p, 'L', '#E0564A', .72)}[q]; ela(S, p, (), cabelo=None, so=so_braco('L', 1.05), mais=cor); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.03); S.salva('i121' + q, reduz=int(520 * ESC)); anota('i121' + q, lim=p.junta('medio2.L'), punho=w)


def s123(q):
    if q == 'a':
        p = mulher(N3); de_pe(p, .14); S = cena_(700, 900, (0, -30, 330), 20, 2, 520); ela(S, p, (), cabelo=None, so=lambda p: p.a0[:, 2] < 660, mais=pe.junta(pe.detalhes(p, .5), pe.tinge('#C98FA6', .20, lambda A: P.sobe(A[..., 2], 60, 150)), pe.marmore('#8A4F7C', .56, lambda A: P.sobe(A[..., 2], 60, 150) * (.62 + .38 * P.sobe(A[..., 2], 100, 300)), passo=27., larg=.24, sem=7))); S.pinta(luz=LZ_); cena.moldura(S.F, lados='c', amp=.03); S.salva('i123a', reduz=int(700 * ESC)); return
    from i_resp import campo
    p = paciente(N3); un_ = {}
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(-s * .10, 0, 1), antebraco=(-s * .10, 0, 1)); mao(p, l, (-s * .05, 0, 1), (0, 1, 0)); dedos(p, l, {'indicador': (3, 6, 4), 'medio': (1, 6, 4), 'anelar': (3, 7, 5), 'minimo': (6, 9, 6)}, polegar=(4, 6, 8, 0), abre=4)
    J = {l: p.junta('mao.' + l) for l in 'LR'}; print('punhos', J['L'].round(), J['R'].round()); val = np.zeros(len(p.a0), np.float32)
    for l in 'LR':
        h = p.cab[p.ix['mao.' + l]].astype(float); e = un(p.cau[p.ix['antebraco.' + l]].astype(float) - p.cab[p.ix['antebraco.' + l]]); u = (p.a0 - h) @ e; w = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); val = np.maximum(val, np.where(w > .5, P.sobe(u, -26, -2), 0))
    return p, val, J


def s123b():
    p = s123('b')[0] if False else None
    # as duas mãos saem de baixo, lado a lado, com o dorso para quem olha
    from i_resp import campo
    S = Palco(int(900 * ESC), int(900 * ESC), G([0, 0, 0.]), G([1., 0, 0]), G([0, 0, 1.]), 330)
    for l, s in (('L', 1), ('R', -1)):
        p = paciente(N3); membro(p, l, braco=(-s * .06, 0, 1), antebraco=(-s * .06, 0, 1)); mao(p, l, (-s * .02, 0, 1), (0, 1, 0)); dedos(p, l, {'indicador': (3, 6, 4), 'medio': (1, 6, 4), 'anelar': (3, 7, 5), 'minimo': (6, 9, 6)}, polegar=(4, 6, 8, 0), abre=4); h = p.cab[p.ix['mao.' + l]].astype(float); e = un(p.cau[p.ix['antebraco.' + l]].astype(float) - p.cab[p.ix['antebraco.' + l]]); u = (p.a0 - h) @ e; w = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); val = np.where(w > .5, P.sobe(u, -22, 2), 0).astype(np.float32)
        b = p.junta('mao.' + l); p.base = (p.base[0], p.base[1] + G([s * 74., 0, -62.]) - b); p.T = None; ele(S, p, (), so=so_braco(l, .55), cabelo=False, mais=pe.junta(campo(p, val, '#7F86BE', .58), campo(p, val, '#8C6FA6', .16))); anota('i123b' + l, punho=p.junta('mao.' + l))
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.03); S.salva('i123b', reduz=int(900 * ESC))


def s125(q):
    """perna direita por dentro, do joelho ao pé"""
    p = mulher(N3); pe.esculpe(p); j, t = p.cab[p.ix['perna.R']].astype(float), p.cab[p.ix['pe.R']].astype(float); H_ = j[2] - t[2]; z = lambda f: t[2] + f * H_; mm = .45; cor = [pe.detalhes(p, 1.1)]; nz = lambda A: P.ruido(*A.shape[:2], 34 / mm, 3, 21); xm = lambda f: float(j[0] + (t[0] - j[0]) * (1 - f)); med = lambda y, f: (xm(f) + 60, t[1] + y, z(f))
    ocre = lambda A, f0=.10, f1=.42: P.sobe(A[..., 0], xm(.2) - 30, xm(.2) + 6) * P.sobe(A[..., 2], z(.03), z(.13)) * (1 - P.sobe(A[..., 2], z(f1 - .08), z(f1 + .08))) * np.clip(.35 + 1.15 * nz(A), 0, 1)
    if q == 'a': cor.append(teia(p, [med(-6, .62), med(22, .40), med(-14, .16)], 34., 12, 3)); 
    if q in 'b': cor.append(veias.salta(p, [([med(-16, .98), med(8, .80), med(-10, .62), med(16, .44), med(-4, .26), med(6, .12)], 1.15), ([med(8, .80), med(44, .64), med(38, .46)], .85), ([med(-10, .62), med(-34, .48), med(-24, .34)], .7)], alto=3.6, meia=4.2, cor='#5F78A6', forca=.55, tort=7., onda=40., sem=4, liso=17))
    if q == 'c': engrossa(p, 'R', [1, 1.15, 1.45, 1.75, 1.95, 2.1, 2.4], [0, .06, .16, .36, .46, .38, .2], frente=9.)
    if q in 'de': engrossa(p, 'R', [1, 1.12, 1.35, 1.58, 1.74, 1.88, 2.0, 2.2], [0, .06, .13, .05, -.13, -.13, -.02, 0]); cor += [pe.tinge('#8F5638', .70, ocre), pe.tinge('#6E3B27', .38, lambda A: ocre(A, f1=.32) * P.sobe(nz(A), .45, .7))]
    if q == 'e': c = pele_perto_rep(p, med(8, .17)); cor.append(pe.ferida(c[0], c[1], (31, 23.), 'venosa', 1.1, mm))
    de_pe(p, .10); J, T_ = p.junta('perna.R'), p.junta('pe.R'); S = cena_(460, 860, (T_[0], T_[1] - 47, .5 * (J[2] + T_[2]) - 6), 90, 3, 286); ela(S, p, (), cabelo=None, so=so_perna('R', j[2] + 90), mais=pe.junta(*cor)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='c', amp=.03); S.salva('i125' + q, reduz=int(460 * ESC)); anota('i125' + q, mal=p.ponto('pe.R', G([t[0] + 30, t[1] - 4, t[2]])), fer=p.ponto('perna.R', G(med(8, .17))))


def pele_perto_rep(p, a):
    """ponto e normal da pele em repouso mais perto de a"""
    i = np.argmin(np.linalg.norm(p.a0 - G(a, float), axis=1)); n = gente.normais(p.v0.astype(float), p.f); k = np.linalg.norm(p.a0 - p.a0[i], axis=1) < 16; return p.a0[i].astype(float), un(n[k].mean(0))


def s129(q):
    """da cintura aos pés, de frente: perna esquerda dele inchada desde a raiz da coxa"""
    p = paciente(N3); p.cos_ = 950.; k = (1., .62)[q == 'a']; pe.esculpe(p); engrossa(p, 'L', [0, .2, .6, 1, 1.3, 1.7, 1.95, 2.15, 2.5], [.10 * k + .06, .30 * k + .02, .34 * k, .34 * k, .36 * k, .46 * k, .56 * k, .42 * k, .26 * k], frente=11. * k); de_pe(p, .22); a0 = p.a0; hz = p.cab[p.ix['coxa.L']][2]; lado = lambda A: P.sobe(A[..., 0], 4, 22) * np.maximum(P.sobe(208 - A[..., 0], 0, 6), P.sobe(560 - A[..., 2], 0, 20)) * (1 - P.sobe(A[..., 2], hz - 30, hz + 50)); nz = lambda A, e=46, s=5: P.ruido(*A.shape[:2], e, 3, s); mais = [pe.detalhes(p, .6)]
    if q == 'a':
        def pal(c, T, A, sk): m = (lado(A) * sk * .72)[..., None]; L = c.max(-1, keepdims=True) * .5 + .5 * c.mean(-1, keepdims=True); return c * (1 - m) + m * np.clip(L * .92 + .13, 0, 1) * P.hexa('#FCF3E6')
        mais.append(pal)
    else:
        mais += [pe.tinge('#7078B6', .72, lambda A: lado(A) * (.80 + .30 * nz(A))), pe.tinge('#5C3F78', .42, lambda A: lado(A) * P.sobe(1 - A[..., 2] / 520., 0, .9) * P.sobe(nz(A, 60, 9), .40, .70)), pe.tinge('#2B2230', .80, lambda A: lado(A) * P.sobe(70 - A[..., 2], 0, 40) * P.sobe(nz(A, 26, 13), .56, .68))]; R = np.random.default_rng(3); no = gente.normais(p.v0.astype(float), p.f); bo = []
        for fz, r in ((250, 9.), (218, 6.5), (196, 10.), (300, 7.), (150, 8.), (270, 5.), (120, 6.)):
            i = np.where((a0[:, 0] > 60) & (np.abs(a0[:, 2] - fz) < 5) & (no[:, 1] < -.75))[0]; i = i[R.integers(len(i))]; c = a0[i].astype(float); bo.append((c, r)); d = np.linalg.norm(a0 - c, axis=1); p.v0 = (p.v0 + no * (r * .62 * np.sqrt(np.clip(1 - (d / r) ** 2, 0, 1)))[:, None]).astype(np.float32)
        p.T = None
        def bolhas(C, T, A, sk):
            for c, r in bo: d = np.linalg.norm(A - G(c, np.float32), axis=-1); m = (P.sobe(r - d, -.8, .8) * sk)[..., None]; C = C * (1 - .55 * m) + .55 * m * P.hexa('#C9B6D8'); b = (np.exp(-((d - r) / 1.3) ** 2) * sk * .5)[..., None]; C = C * (1 - b * (1 - P.hexa('#3E2C55')))
            return C
        mais.append(bolhas)
    S = cena_(620, 1100, (0, -40, 500), 0, 2, 590); ele(S, p, ('short',), cabelo=False, so=lambda p: p.a0[:, 2] < 1060, mais=pe.junta(*mais)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='c', amp=.03); S.salva('i129' + q, reduz=int(620 * ESC)); anota('i129' + q, coxa=p.ponto('coxa.L', G([90, -90, hz - 150.])), pe=p.junta('pe.L'))


def s132(q=''):
    """perna direita de trás e de dentro, com o aneurisma da poplítea e um dedo azul"""
    p = paciente(N3); pe.esculpe(p); de_pe(p, .10); j, t = p.junta('perna.R'), p.junta('pe.R'); S = cena_(760, 1100, (j[0] + 0, j[1] - 20, 330), 128, 6, 510); u0 = pe.PES['male']['unhas'][0]; (hx, hy) = u0[0]; ex = float(p.cab[p.ix['artelhos.R']][1])
    azul = lambda A: P.sobe(-(A[..., 1] - (hy + 26)), 0, 10) * P.sobe(A[..., 0] - (-abs(hx) - 13.5), 0, 3) * P.sobe(60 - A[..., 2], 0, 10); ele(S, p, (), so=so_perna('R', 700), cabelo=False, mais=pe.junta(pe.detalhes(p, .5), pe.tinge('#5A5FA8', .82, azul))); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); f = leva(p, 'R'); on = P.sobe(690 - np.nan_to_num(A)[..., 2], 0, 40)
    pe.por_dentro(S, pe.ossos(p, 'R', ('femur', 'patela', 'tibia', 'fibula', 'talus', 'calcaneo')), 'osso', .30, on, livre=lv); fe = alisa_(f(ART), 3); c = f([(74., -64., 402.)])[0]; print('aneurisma', c.round())
    from barriga import esfera; sv, sf = esfera(4); pe.por_dentro(S, [fio('art', fe, (6., 5.8, 5.4, 5.2, 4.8, 4.2, 3.8, 3.4)), ('aneu', sv * G([21, 19, 31.]) + c, sf)], 'art_v', .96, on, linha=1.1, livre=lv); pt = fe; pe.por_dentro(S, [(f'fr{i}', sv[:, :] * r + a, sf) for i, (a, r) in enumerate(((pt[11], 4.2), (pt[14], 3.8), (pt[17], 3.4), (pt[20], 3.2)))], 'coag', 1., on, linha=1., livre=lv); cena.moldura(S.F, lados='c', amp=.03); S.salva('i132', reduz=int(760 * ESC)); anota('i132', aneu=c, frag=pt[14], dedo=p.ponto('artelhos.R', G([-abs(hx), hy, 20.])), art=fe[4])


def s127(q=''):
    """perna direita de trás, com músculos, veias fundas e o coágulo"""
    p = paciente(N3); pe.esculpe(p); de_pe(p, .10); j, t = p.junta('perna.R'), p.junta('pe.R'); cor = veias.salta(p, [([(-150, 60, 470), (-160, 70, 380), (-148, 74, 300), (-156, 62, 220), (-150, 50, 130)], .8), ([(-120, 70, 420), (-108, 78, 330), (-118, 70, 250)], .6)], alto=1.6, meia=3., cor='#5F78A6', forca=.55, tort=4., onda=50., sem=3, liso=17); S = cena_(620, 1000, (j[0], j[1], 292), 180, 2, 370); ele(S, p, (), so=so_perna('R', 640), cabelo=False, mais=pe.junta(pe.detalhes(p, .5), cor)); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); f = leva(p, 'R'); on = P.sobe(600 - np.nan_to_num(A)[..., 2], 0, 30) * P.sobe(np.nan_to_num(A)[..., 2], 30, 70)
    mus = lambda k: (k, f(malha(k)[0]), malha(k)[1][:, ::-1]); pe.por_dentro(S, [mus(k + 'M') for k in ('FJ1394', 'FJ1397', 'FJ1437', 'FJ1405')], 'musc_t', .50, on, linha=1., livre=lv); pe.por_dentro(S, pe.ossos(p, 'R', ('femur', 'tibia', 'fibula')), 'osso', .34, on, livre=lv)
    po, tv, fv = (alisa_(f(k_), 2) for k_ in (VPOP, VTIB, VFIB)); pe.por_dentro(S, [fio('pop', po, (6., 5.6, 5.4)), fio('tib', tv, (5., 4.2, 3.6)), fio('fib', fv, (4.4, 3.8, 3.2)), fio('parva', f(alisa_(PARVA())), (3.4, 3., 2.6))], 'veia_f', .96, on, linha=1., livre=lv); k = 7; pe.por_dentro(S, [fio('coag', np.vstack([po[-3:-1], tv[:k]]), (3.4, 6.2, 5.8, 4.6))], 'coag', 1., on, linha=1.1, livre=lv); cena.moldura(S.F, lados='c', amp=.03); S.salva('i127', reduz=int(620 * ESC)); anota('i127', coag=tv[2], pop=po[-5], sup=p.ponto('perna.R', G([-150, 60, 300])), musc=p.ponto('perna.R', G([-90, 60, 330])))


def s122(q):
    """pé direito em três quartos: gangrena seca (a) e úmida (b)"""
    p = paciente(N3); pe.esculpe(p); U = pe.PES['male']['unhas']; a0 = p.a0; mm = .30; j = p.cab[p.ix['pe.R']].astype(float); mais = [pe.detalhes(p, mm)]; nz = lambda A, e, s: P.ruido(*A.shape[:2], e / mm, 3, s)
    # cada ponto pertence ao dedo de eixo mais próximo
    EIX = [((x, y), G([-np.sin(np.radians(g_)), -np.cos(np.radians(g_))]), hw, hl) for ((x, y), g_, hw, hl) in U]
    def dedo_de(X, Y):
        D, W_, L_ = [], [], []
        for (x, y), e, hw, hl in EIX: u = (X - x) * e[0] + (Y - y) * e[1]; w = (X - x) * -e[1] + (Y - y) * e[0]; D.append(np.hypot(w, np.maximum(0, -u - 34) + np.maximum(0, u - hl - 8)) / (hw + 4.)); W_.append(w); L_.append(u)
        return np.argmin(np.stack(D), 0), np.stack(W_), np.stack(L_)
    if q == 'a':
        Q3 = (3, 4); k_, W_, L_ = dedo_de(a0[:, 0], a0[:, 1]); n = gente.normais(p.v0.astype(float), p.f); d = np.zeros((len(a0), 3))
        for i in Q3:          # dois dedos pequenos, secos e encolhidos
            (x, y), e, hw, hl = EIX[i]; ok = (k_ == i) & (a0[:, 2] < 60) & (a0[:, 0] < 0); m = P.sobe(L_[i], -hl - 15, -hl - 7) * ok; d[:, 0] += m * .20 * W_[i] * e[1]; d[:, 1] -= m * .20 * W_[i] * e[0]; d[:, 2] += m * .22 * (11. - a0[:, 2]); d -= n * (2.4 * np.exp(-((L_[i] + hl + 13) / 2.6) ** 2) * ok)[:, None]
        p.v0 = (p.v0 + d).astype(np.float32); p.T = None
        def seca(C, T_, A, sk):
            X, Y, Z = A[..., 0], A[..., 1], A[..., 2]; B = sk & (X < 0) & (Z < 62) & (Y < j[1] - 60)
            if not B.any(): return C
            k_, W_, L_ = dedo_de(X[B], Y[B]); m = np.zeros(sk.shape, np.float32); r = m.copy(); t_ = np.zeros(len(k_), np.float32); r_ = t_.copy()
            for i in Q3: hl = EIX[i][3]; t_ = np.where(k_ == i, P.sobe(L_[i], -hl - 13.4, -hl - 12.2), t_); r_ = np.where(k_ == i, np.exp(-((L_[i] + hl + 14.6) / 1.5) ** 2), r_)
            m[B], r[B] = t_, r_; g = nz(A, 5, 5)[..., None]; m = P.borra(m, .8)[..., None]; L = C.mean(-1, keepdims=True); C = C * (1 - .97 * m) + .97 * m * np.clip(P.hexa('#4A3836') * (.35 + 1.10 * L) * (.62 + .75 * g), 0, 1); b = (P.borra(r, .8) * .85)[..., None]; return C * (1 - b * (1 - P.hexa('#A5342B')))
        mais.append(seca)
    else:
        n = gente.normais(p.v0.astype(float), p.f); w = P.sobe(-(a0[:, 1] - (j[1] - 78)), 0, 60) * (a0[:, 0] < 0) * (a0[:, 2] < 120); p.v0 = (p.v0 + n * (w * (4.6 + 1.6 * P.sobe(a0[:, 2], 10, 40)))[:, None]).astype(np.float32); R = np.random.default_rng(5); bo = []
        for (x, y), r in (((-232, -110), 8.5), ((-206, -92), 6.5), ((-250, -84), 7.), ((-216, -126), 5.), ((-188, -112), 5.5)):
            i = np.where((np.hypot(a0[:, 0] - x, a0[:, 1] - y) < 7) & (n[:, 2] > .55) & (a0[:, 2] < 110))[0]
            if not len(i): continue
            c = a0[i[0]].astype(float); bo.append((c, r)); d = np.hypot(a0[:, 0] - c[0], a0[:, 1] - c[1]) + 60 * (n[:, 2] < .1); p.v0 = (p.v0 + n * (r * .60 * np.sqrt(np.clip(1 - (d / r) ** 2, 0, 1)))[:, None]).astype(np.float32)
        p.T = None; dist = lambda A: -(A[..., 1] - (j[1] - 78)) + 26 * (nz(A, 40, 7) - .5)
        def umida(C, T_, A, sk):
            d = dist(A); pe_ = sk * (A[..., 0] < 0) * (A[..., 2] < 160); ver = (np.exp(-((d + 4) / 34.) ** 2) * pe_ * .62)[..., None]; C = C * (1 - ver * (1 - P.hexa('#D9584C'))); m = (P.sobe(d, 6, 52) * pe_ * .86)[..., None]; g = nz(A, 16, 9)[..., None]; C = C * (1 - m) + m * (P.hexa('#5B4152') * (.60 + .55 * g) + P.hexa('#3F4A3C') * .22) * (.45 + .85 * C.mean(-1, keepdims=True)); 
            for c, r in bo: e = np.hypot(A[..., 0] - c[0], A[..., 1] - c[1]) + 60 * (np.abs(A[..., 2] - c[2]) > 14); k = (P.sobe(r - e, -.6, .6) * sk)[..., None]; br_ = (np.exp(-(((A[..., 0] - c[0] - r * .25) / (r * .34)) ** 2 + ((A[..., 1] - c[1] - r * .30) / (r * .26)) ** 2)) * k[..., 0] * .75)[..., None]; C = C * (1 - .62 * k) + .62 * k * P.hexa('#C7A9B4'); C = C * (1 - br_) + br_; b = (np.exp(-((e - r) / 1.) ** 2) * sk * .55)[..., None]; C = C * (1 - b * (1 - P.hexa('#3A2230')))
            return C
        mais.append(umida)
    S = cena_(800, 700, (float(j[0]) - 14, float(j[1]) - 92, 66.), -38, 34, 286); ele(S, p, (), so=so_perna('R', 330), cabelo=False, mais=pe.junta(*mais)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='c', amp=.035); S.salva('i122' + q, reduz=int(800 * ESC)); anota('i122' + q, dedo=p.ponto('artelhos.R', G([U[3][0][0], U[3][0][1], 18.])), dorso=p.ponto('pe.R', G([-226., j[1] - 86, 46.])))


if __name__ == '__main__':
    q = sys.argv[1]; k = q[:4]; {'s114': s114, 's121': s121, 's122': s122, 's123': (lambda a: s123b() if a == 'b' else s123(a)), 's125': s125, 's127': s127, 's129': s129, 's132': s132}[k](q[4:])
