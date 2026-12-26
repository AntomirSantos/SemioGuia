"""Respiratório, pessoas: 83 (esforço), 87 (expansibilidade), 88 (frêmito), 92 (bases). uso: i_resp.py s83 | s87a | s87b | s88 | s92"""
import sys, os, json
from elenco import *
from poses import *
from tronco import costelas, ESTERNO, NC, CLAV, VERT, DISCO, ESCAP
import cena, pe, maos, pescoco, gente
from i_pulmao import BRO, IDX
ESC = float(os.environ.get('ESC', 1.)); AT, EY = G([0, 70.8, 48.]), G([1, .925, 1])
QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q']))
P.CORES.update({'pulm_t': ['#FBE3DE', '#F0BDB5', '#D98F88', '#A35F5C', '#6B3A3B'], 'via': ['#F4F8F6', '#D6E3E2', '#A9C0C2', '#728C92', '#45595F']})
corpo = lambda v: np.asarray(v, float) * EY + AT
Z_T10 = lambda: None


def braços(p): return sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('braco', 'antebraco', 'mao') for l in 'LR')


def campo(p, val, cor='#8E5040', forca=.5, fora=None):
    """pinta na pele um valor dado por vértice (0..1): cor funda ou clara"""
    from scipy.spatial import cKDTree
    a0 = p.a0; k = val > .02; tr = cKDTree(a0[k]); vv = val[k]; co = P.hexa(cor)
    def f(c, T, A, sk):
        A_ = np.nan_to_num(A, nan=9e3); q = A_.reshape(-1, 3); d, i = tr.query(q, k=3, distance_upper_bound=7., workers=4); w = 1 / (np.where(np.isfinite(d), d, 1e3) + .3); i = np.minimum(i, len(vv) - 1); m = ((vv[i] * np.isfinite(d) * w).sum(1) / w.sum(1)).reshape(A.shape[:2]); m = P.borra(m.astype(np.float32), 1.2)[..., None] * forca
        return (c * (1 - m) + c * co * 1.15 * m).astype(np.float32)
    return f


def macio(p, val, n=6):
    """espalha um campo por vértice pelos vizinhos da malha"""
    from scipy.sparse import coo_matrix
    f = p.f; a = np.r_[f[:, 0], f[:, 1], f[:, 2]]; b = np.r_[f[:, 1], f[:, 2], f[:, 0]]; N = len(p.v0); M = coo_matrix((np.ones(2 * len(a)), (np.r_[a, b], np.r_[b, a])), shape=(N, N)).tocsr(); M.data[:] = 1; g = np.asarray(M.sum(1)).ravel() + 1e-9; x = np.asarray(val, float)
    for _ in range(n): x = .5 * x + .5 * (M @ x) / (g if x.ndim == 1 else g[:, None])
    return x


def mapa_costelas(z0=1100, z1=1400, meia=180):
    """de frente, em milímetros: 1 onde há costela ou cartilagem logo abaixo da pele, 0 no espaço entre elas"""
    m = np.zeros(((z1 - z0) * 2, meia * 4), np.uint8)
    for k in list(costelas(10)) + list(NC):
        v, f = cena.malha(k); v = corpo(v); q = v[f]; q = q[q[:, :, 1].mean(1) < 62]; cv2.fillPoly(m, [np.int32(np.stack([(t[:, 0] + meia) * 2, (z1 - t[:, 2]) * 2], 1)) for t in q], 1)
    m = cv2.erode(m, np.ones((5, 5), np.uint8)); b = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4.2); return lambda x, z: b[np.clip(((z1 - z) * 2).astype(int), 0, m.shape[0] - 1), np.clip(((x + meia) * 2).astype(int), 0, m.shape[1] - 1)]


def costelas_marcadas(p, fundo=6., peito=.25, prega=True):
    """a pele afunda entre as costelas; devolve quanto cada ponto afundou (0..1)"""
    v = p.v0.astype(float); n = gente.normais(v, p.f); x, y, z = v.T; ax = np.abs(x); reg = P.sobe(z, 1112, 1140) * (1 - P.sobe(z, 1330, 1366)) * (1 - P.sobe(braços(p), .03, .22)) * (1 - P.sobe(y, 20, 58)) * P.sobe(ax, 20, 40)
    pe_ = P.sobe(z, 1222, 1246) * (1 - P.sobe(ax, 112, 150)); reg = reg * (1 - pe_ * (1 - peito)); reg = reg if prega else reg * (1 - P.sobe(z, 1188, 1206) * (1 - P.sobe(ax, 118, 146))); reg = reg * (1 - (1 - P.sobe(z, 1204, 1246)) * (1 - P.sobe(ax, 112, 140))); b = mapa_costelas()(x, z); k = (1 - P.sobe(b, .12, .62)) * reg; h = P.sobe(b, .35, .85) * reg
    k, h = macio(p, k, 5), macio(p, h, 5); p.v0 = (v - n * (fundo * k)[:, None] + n * (fundo * .34 * h)[:, None]).astype(p.v0.dtype); return k


def cordao(p, pecas, r, h, z0, z1):
    """músculo que salta sob a pele, seguindo o centro da peça do atlas em cada altura"""
    al = pescoco.Alinha(p); v = p.v0.astype(float); n = gente.normais(v, p.f); K = np.zeros(len(v))
    for k in pecas:
        q = al(cena.malha(k)[0]); zs = np.arange(q[:, 2].min() + 2, q[:, 2].max() - 2, 4.); c = np.array([q[np.abs(q[:, 2] - z) < 5].mean(0) for z in zs]); c = np.stack([np.interp(v[:, 2], zs, np.convolve(np.pad(c[:, i], 3, 'edge'), np.ones(7) / 7, 'valid')) for i in range(2)], 1)
        w = v[:, :2] - c; t = np.stack([-n[:, 1], n[:, 0]], 1); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-6; dl = np.abs((w * t).sum(1)); fo = (w * n[:, :2]).sum(1) > -4; K = np.maximum(K, np.exp(-(dl / r) ** 2) * fo * (np.linalg.norm(w, axis=1) < 40) * P.sobe(v[:, 2], max(z0, zs[0]), z0 + 16) * (1 - P.sobe(v[:, 2], z1 - 40, z1)))
    K = macio(p, K, 4); p.v0 = (v + n * (h * K)[:, None]).astype(p.v0.dtype); return K


def seca_peito(p, n=620, forca=1.):
    """peito de pessoa magra: desmancha o relevo dos peitorais, para as costelas aparecerem"""
    v = p.v0.astype(float); x, y, z = v.T; w = P.sobe(z, 1060, 1150) * (1 - P.sobe(z, 1310, 1385)) * (1 - P.sobe(braços(p), .01, .10)) * (1 - P.sobe(y, 20, 70)) * (1 - P.sobe(np.abs(x), 122, 164)) * forca; w = macio(p, w, 8); u = macio(p, v, n); p.v0 = (v * (1 - w[:, None]) + u * w[:, None]).astype(p.v0.dtype)


def esforco(p, fundo=7.5, peito=.25, prega=True):
    """inspiração difícil: fossas afundadas, músculos do pescoço saltados, asas do nariz abertas. Devolve campos (fundo, músculo)"""
    fu = costelas_marcadas(p, fundo, peito, prega); mu = np.maximum(cordao(p, ('FJ1573', 'FJ1595'), 8.5, 7.5, 1396, 1530), .6 * cordao(p, ('FJ1571', 'FJ1593'), 6.5, 4., 1404, 1490)); v = p.v0.astype(float); x, y, z = v.T; ax = np.abs(x); fr = 1 - P.sobe(y, 20, 60)
    g1 = np.exp(-(((ax - 76) / 25.) ** 2 + ((z - 1411 + .16 * (ax - 74)) / 13.) ** 2) ** 1.2) * fr; g2 = np.exp(-((x / 11.) ** 2 + ((z - 1402) / 13.) ** 2) ** 1.2) * fr; g3 = np.exp(-((x / 40.) ** 2 + ((z - 1186) / 28.) ** 2) ** 1.2) * fr
    v = v + G([0, .72, -.40]) * (19 * g1)[:, None] + G([0, 1, -.1]) * (12 * g2)[:, None] + G([0, 1, 0]) * (17 * g3)[:, None]; a = np.exp(-(((ax - 17) / 9.) ** 2 + ((z - 1546) / 11.) ** 2)) * (y < -122); v[:, 0] += np.sign(x) * 4.2 * a; p.v0 = v.astype(p.v0.dtype); return np.clip(np.maximum.reduce([.62 * fu, g1, g2, .7 * g3 if prega else 0 * g3]), 0, 1), mu


def s83():
    W = H = 1000; p = paciente(3); afina(p, {'braco': .86, 'antebraco': .90}); seca_peito(p); fu, mu = esforco(p, 8., .75); D = dir_((0, -1)); na_cadeira(p, (0, 0), (0, -1), abre=.24, incl=24., pescoco=-12., cabeca=-8.)
    from i_corrige3 import na_coxa
    for l in 'LR': na_coxa(p, l, ('calca',), .84)
    c = p.ponto('torax', G([0, -20, 1290.])); S = cena_(W, H, (c[0] - 20, c[1] - 90, c[2] - 60), 36, 5, 960); idoso(S, p, ('calca',), mais=maos.soma(campo(p, fu, '#8A5242', .40)), oculos=True); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.03); S.salva('i83', reduz=int(W * ESC))
    q = lambda o, r: p.ponto(o, G(r, float)); anota('i83', alvo=q('torax2', (20, -60, 1392)), mao=p.junta('medio1.L'), nariz=q('cabeca', (20, -128, 1548)))


def s83z():
    """o pescoço e o peito de perto, em plena inspiração difícil"""
    W = H = 900; p = paciente(3); afina(p, {'braco': .86}); seca_peito(p); fu, mu = esforco(p, 9., .80); de_pe(p, .30); S = cena_(W, H, (8, -40, 1330), 18, 4, 366); idoso(S, p, (), mais=maos.soma(campo(p, fu, '#8A5242', .46)), oculos=False); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i83z', reduz=int(W * ESC))
    q = lambda o, r: p.ponto(o, G(r, float)); anota('i83z', supra=q('torax2', (74, -52, 1410)), fur=q('torax2', (0, -62, 1400)), inter=q('torax', (118, -40, 1206)), epi=q('torax', (0, -66, 1190)), ecm=q('pescoco', (34, -52, 1440)), esca=q('pescoco', (58, -30, 1432)))


def via(p):
    """mapa das vias aéreas do atlas para o homem: tórax embaixo, pescoço em cima, com passagem macia"""
    al = pescoco.Alinha(p)
    def M(v): v = np.asarray(v, float); w = P.sobe(v[:, 2], 1300, 1396)[:, None]; return corpo(v) * (1 - w) + np.asarray(al(v), float) * w
    return M


def alisa(v, f, n=30):
    """desmancha as marcas das costelas na superfície do pulmão"""
    from scipy.sparse import coo_matrix
    a = np.r_[f[:, 0], f[:, 1], f[:, 2]]; b = np.r_[f[:, 1], f[:, 2], f[:, 0]]; M = coo_matrix((np.ones(2 * len(a)), (np.r_[a, b], np.r_[b, a])), shape=(len(v), len(v))).tocsr(); M.data[:] = 1; g = np.asarray(M.sum(1)).ravel()[:, None] + 1e-9; x = np.asarray(v, float)
    for i in range(2 * n): x = x + (.60 if i % 2 == 0 else -.62) * ((M @ x) / g - x)
    return x


def pulmoes_(n=0):
    L = np.load('pulmoes_lisos.npz' if n else 'pulmoes.npz'); n = 0; return [(k, corpo(alisa(L['v' + e], L['f' + e], n) if n else L['v' + e]), L['f' + e]) for k, e in (('pe', 'e'), ('pd', 'd'))]


def arvore_(p, S, i=0, alfa=.92, livre=None, onde=None):
    M = via(p); it = [(k, 'via', leva_por(p, 'torax', M(cena.malha(k)[0])), cena.malha(k)[1]) for k in BRO + ['FJ2541']] + [(k, 'cartilagem', leva_por(p, 'torax', M(cena.malha(k)[0])), cena.malha(k)[1]) for k in ('FJ2808', 'FJ2440')]; return interno(S, p, it, alfa, i=i, livre=livre, onde=onde, linha=.7)


def s88():
    """a voz desce pelos brônquios e chega à palma"""
    W, H = 1000, 860; p = paciente(3); de_pe(p, .16); az = 232; S = cena_(W, H, (0, 30, 1390), az, 5, 780); ele(S, p, ('calca',), oculos=True); pv, fv_ = p.pele(); nn = gente.normais(pv, fv_); d = medico(3); x0, z0 = -88., 1212.
    m = (np.abs(pv[:, 0] - x0) < 6) & (np.abs(pv[:, 2] - z0) < 6) & (pv[:, 1] > 20); a = pv[m][pv[m, 1].argmax()]; k = (np.linalg.norm(pv - a, axis=1) < 62) & (nn[:, 1] > .1); n = nn[k].mean(0); n /= np.linalg.norm(n)
    ab = G([.30, -.95, .30]); pousa(d, 'R', a, n, (-.10, -.12, 1.), ab, folga=22, flex=(3, 8, 6), polegar=(4, 6, 6, 0), abre=2, braco=ab); so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_)
    it = [(n_, 'pulm_t', leva_por(p, 'torax', v), f) for n_, v, f in pulmoes_(120)]; lv, A = interno(S, p, it, .50, linha=.7); arvore_(p, S, livre=(lv, A)); cena.moldura(S.F, lados='bed', amp=.03); S.salva('i88', reduz=int(W * ESC)); M = via(p)
    anota('i88', laringe=leva_por(p, 'torax', M(G([[0, -110, 1404]])))[0], carina=leva_por(p, 'torax', M(G([[0, -85, 1284]])))[0], bron=leva_por(p, 'torax', M(G([[-60, -70, 1212]])))[0], palma=a, boca=p.ponto('cabeca', G([-20, -140, 1508])))


def s92():
    """bases por trás: o pulmão passa da ponta da escápula"""
    from instrumentos import peca_esteto, curva
    W, H = 1000, 1000; p = paciente(3); de_pe(p, .26); S = cena_(W, H, (0, 60, 1336), 180, 3, 640); ele(S, p, ('calca',), oculos=True); pv, fv_ = p.pele(); nn = gente.normais(pv, fv_); zt = float(corpo(cena.malha(_vert('tenth'))[0])[:, 2].mean())
    x0, z0 = 88., zt + 22; m = (np.abs(pv[:, 0] - x0) < 6) & (np.abs(pv[:, 2] - z0) < 6) & (pv[:, 1] > 20); a = pv[m][pv[m, 1].argmax()]; k = (np.linalg.norm(pv - a, axis=1) < 40) & (nn[:, 1] > .1); n = nn[k].mean(0); n /= np.linalg.norm(n); d = medico(3)
    g_ = lambda k_, v_: float(os.environ.get(k_, v_)); un_ = lambda v: G(v, float) / np.linalg.norm(v); ante = un_((g_('AX', -.74), g_('AY', -.40), g_('AZ', .54))); ante = un_(ante - (ante @ n + .16) * n); para = un_(ante - (ante @ n) * n)
    pousa(d, 'L', a + n * 23 + para * 5, n, para, ante, folga=8, flex={'indicador': (2, 8, 5), 'medio': (3, 9, 6), 'anelar': (8, 14, 8), 'minimo': (12, 18, 10)}, polegar=(6, 8, 8, -4), abre=5, ponta=True, braco=ante)
    c = a + n * 11; S.objeto('esteto', [(f'e{i}', v, f) for i, (mt, (v, f)) in enumerate(peca_esteto(a, n))], None, 'metal'); u = G([1., 0, -.25]); S.objeto('tubo', [('t', *curva([c + n * 10, c + n * 30 + u * 24, c + n * 34 + u * 90 + G([0, 0, -40.]), c + n * 40 + u * 190 + G([0, 0, -30.]), c + n * 50 + u * 330 + G([0, 0, 30.])], 6.2))], None, 'esteto')
    so_antebraco(S, d, 'L', .0, **QK); S.pinta(luz=LZ_)
    it = [(n_, 'pulm_t', leva_por(p, 'torax', v), f) for n_, v, f in pulmoes_()]; lv, A = interno(S, p, it, .55, linha=.7); interno(S, p, [(costelas(12), 'osso'), (VERT, 'osso'), (DISCO, 'cartilagem')], .40, desl=AT, esc=EY, livre=(lv, A), linha=.7); interno(S, p, [(ESCAP, 'osso')], .62, desl=AT, esc=EY, livre=(lv, A), linha=1.); cena.moldura(S.F, lados='bed', amp=.03); S.salva('i92', reduz=int(W * ESC))
    E = np.vstack([corpo(cena.malha(k)[0]) for k in ESCAP]); E = E[E[:, 0] > 0]; pu = np.vstack([v for _, v, _ in pulmoes_()]); pu = pu[pu[:, 0] > 0]; anota('i92', esteto=a, ponta=E[np.argmin(E[:, 2])], t10=(0., 90., zt), base=pu[np.argmin(pu[:, 2] + 9e3 * (pu[:, 1] < 60))]); print('ponta da escápula', E[:, 2].min().round(), 'T10', round(zt), 'base', pu[pu[:, 1] > 60][:, 2].min().round())


def _vert(n): return next(k for k, e in IDX.items() if e['n'].lower() == f'{n} thoracic vertebra')


def s87(q):
    """as duas mãos na base do tórax, por trás. a: ar solto; b: inspiração"""
    W, H = 760, 800; ins = q == 'b'; p = paciente(3); v = p.v0.astype(float); w = np.exp(-((v[:, 2] - 1200) / 150.) ** 2) * (1 - P.sobe(braços(p), .1, .5)); p.v0 = (v + (G([.055, 0, 0]) * v * w[:, None] if ins else 0)).astype(p.v0.dtype); de_pe(p, .30)
    zt = float(corpo(cena.malha(_vert('tenth'))[0])[:, 2].mean()); S = cena_(W, H, (0, 60, 1222), 180, 4, 470); ele(S, p, ('calca',), oculos=False, cabelo=False); print('T10', zt)
    pv, fv_ = p.pele(); nn = gente.normais(pv, fv_)
    for l, s in (('L', 1), ('R', -1)):
        d = medico(3); xx, zz = 74 + (30 if ins else 0), zt - 40; ab = G([-s * .34, -.70, .62])
        for _ in range(4):
            m = (np.abs(pv[:, 0] - s * xx) < 6) & (np.abs(pv[:, 2] - zz) < 6) & (pv[:, 1] > 20); a = pv[m][pv[m, 1].argmax()]; k = (np.linalg.norm(pv - a, axis=1) < 62) & (nn[:, 1] > .1); n = nn[k].mean(0); n /= np.linalg.norm(n)
            pousa(d, l, a, n, (s * .56, -.24, .76), ab, folga=float(os.environ.get('FO', 22)), flex=(3, 9, 7), polegar=(2, 2, 2, -10), abre=5, braco=ab); aponta_dedo(d, l, 'polegar', G([-s * .93, -.02, .34])); t = d.junta(f'polegar3.{l}', True); xx -= s * t[0] - (36 if ins else 11); zz -= t[2] - (zt + 12)
        so_antebraco(S, d, l, .0, **QK); anota('i87' + q, **{'pol' + l: t}); print(l, 'ponta do polegar', t.round(), 'T10', round(zt), 'mão', round(xx), round(zz))
    S.pinta(luz=LZ_); itens = [(costelas(12), 'osso'), (VERT, 'osso'), (DISCO, 'cartilagem')]; interno(S, p, itens, .26, desl=AT, esc=EY); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i87' + q, reduz=int(W * ESC)); anota('i87' + q, t10=(0, 90, zt))


def _diaf(v, plano):
    """diafragma do atlas no homem; plano: ar preso empurra a cúpula para baixo"""
    v = corpo(v); t = P.sobe(v[:, 2], 1096, 1240)
    return v if not plano else np.stack([v[:, 0], v[:, 1], np.where(v[:, 2] > 1118, 1118 + (v[:, 2] - 1118) * .30, v[:, 2])], 1)


def s85(q):
    """Hoover: as mãos no rebordo costal, de frente. a: normal, abre; b: ar preso, fecha"""
    W, H = 760, 760; mau = q == 'b'; p = paciente(3); v = p.v0.astype(float); w = np.exp(-((v[:, 2] - 1160) / 90.) ** 2) * (1 - P.sobe(braços(p), .1, .5)); fx = -.055 if mau else .05; p.v0 = (v + G([fx, 0, 0]) * v * w[:, None]).astype(p.v0.dtype); de_pe(p, .34); lar = lambda v: np.stack([v[:, 0] * (1 + fx * 1.2 * np.exp(-((v[:, 2] - 1150) / 80.) ** 2)), v[:, 1], v[:, 2]], 1)
    S = cena_(W, H, (0, 0, 1208), 0, 3, 440); ele(S, p, ('calca',), oculos=False, cabelo=False); pv, fv_ = p.pele(); nn = gente.normais(pv, fv_)
    for l, s in (('R', 1), ('L', -1)):      # de frente: a mão direita do médico fica no lado esquerdo do paciente
        d = medico(3); al_x, al_z = (13 if mau else 40), 1166.; xx, zz = al_x + 68, al_z - 58; ab = G([-s * .30, .74, .60]) * G([1, 1, 1])
        for _ in range(4):
            m = (np.abs(pv[:, 0] - s * xx) < 6) & (np.abs(pv[:, 2] - zz) < 6) & (pv[:, 1] < 20); a = pv[m][pv[m, 1].argmin()]; k = (np.linalg.norm(pv - a, axis=1) < 62) & (nn[:, 1] < -.1); n = nn[k].mean(0); n /= np.linalg.norm(n)
            pousa(d, l, a, n, (s * .66, .20, .70), ab, folga=22, flex=(3, 9, 7), polegar=(2, 2, 2, -10), abre=5, braco=ab); aponta_dedo(d, l, 'polegar', G([-s * .93, .02, .34])); t = d.junta(f'polegar3.{l}', True); xx -= s * t[0] - al_x; zz -= t[2] - al_z
        so_antebraco(S, d, l, .0, **QK); anota('i85' + q, **{'pol' + ('E' if s > 0 else 'D'): t}); print(l, 'polegar', t.round(), 'mão', round(xx), round(zz))
    S.pinta(luz=LZ_); dv, df = cena.malha('FJ3131'); dw = corpo(dv); df = df[~(((np.abs(dw[:, 0]) < 58) & (dw[:, 2] < 1150)) | (dw[:, 2] < 1100))[df].any(1)]; it = []
    for n_, v, f in pulmoes_(): t = 1 - P.sobe(v[:, 2], 1190, 1300); v = v.copy(); v[:, 2] -= t * (40 if mau else 8); v[:, 0] *= (1 + (.05 if mau else 0)); it.append((n_, 'pulm_t', leva_por(p, 'torax', lar(v)), f))
    lv, A = interno(S, p, it, .62, linha=.8); interno(S, p, [(k, 'cartilagem' if k in NC else 'osso', leva_por(p, 'torax', lar(corpo(cena.malha(k)[0]))), cena.malha(k)[1]) for k in list(costelas(10)) + list(NC) + list(ESTERNO)], .50, livre=(lv, A), linha=.8)
    interno(S, p, [('diaf', 'musculo', leva_por(p, 'torax', lar(_diaf(dv, mau))), df)], .78, livre=(lv, A), linha=1.3)
    cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i85' + q, reduz=int(W * ESC)); anota('i85' + q, diaf=p.ponto('torax', G([62, -20, 1120 if mau else 1200])), rebE=p.ponto('torax', G([120, -20, 1140])))


def s86(q):
    """deitado, visto de lado, na inspiração. a: barriga sobe; b: barriga afunda"""
    W, H = 1240, 430; p = paciente(3); v = p.v0.astype(float); deita(p); base = p.pele()[0]; S0 = (W, H, (-160, 0, 0), 90, 0, 1120); bx = 1 - P.sobe(braços(p), .05, .3); f_ = 1 - P.sobe(v[:, 1], 10, 70)
    to = np.exp(-((v[:, 2] - 1290) / 92.) ** 2) * (1 - P.sobe(np.abs(v[:, 0]), 110, 170)) * f_ * bx; ba = np.exp(-(np.abs(v[:, 2] - 1035) / 92.) ** 2.6) * (1 - P.sobe(np.abs(v[:, 0]), 96, 165)) * f_ * bx
    p.v0 = (v - G([0, 1, 0]) * (20 * to + (24 if q == 'a' else -34) * ba)[:, None]).astype(p.v0.dtype); p.T = None; cz = float(p.junta('torax')[2]); cx = float(p.junta('lombar')[0]) - 130
    from i_corrige2 import ao_lado; ao_lado(p)
    S = cena_(W, H, (cx, 0, cz + 6), 0, 6, 1080); ele(S, p, ('calca',), oculos=True); moveis(S, leito(p, 0, x0=-930, x1=930)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bed', amp=.03); S.salva('i86' + q, reduz=int(W * ESC))
    xs = np.linspace(cx - 330, cx + 250, 60); lin = []
    for x in xs: m = (np.abs(base[:, 0] - x) < 5) & (np.abs(base[:, 1]) < 90); lin.append([float(t) for t in S.vi.pixel(base[m][base[m, 2].argmax()])[:2] / G([S.W, S.H])]) if m.any() else None
    json.dump(lin, open(f'../pl/i86{q}-linha.json', 'w')); anota('i86' + q, torax=p.ponto('torax', G([0, -60, 1290])), abd=p.ponto('lombar', G([0, -60, 1040])))


P.CORES['via_r'] = ['#FFB9A6', '#EF7C68', '#CC4638', '#8E2A24', '#571714']


def s94(q):
    """de perfil, com as vias aéreas do nariz aos brônquios. a: aperto na laringe; b: aperto nos brônquios finos"""
    W, H = 900, 900; p = paciente(3); de_pe(p, .14); [membro(p, l, braco=G([s * .30, .80, -1.]), antebraco=G([s * .20, .45, -1.])) for l, s in (('L', 1), ('R', -1))]; S = cena_(W, H, (0, -6, 1432), 76, 3, 618); ele(S, p, ('calca',), oculos=False); S.pinta(luz=LZ_); M = via(p); lv = np.ones((S.H, S.W), bool); A = pe.livre_de(S, 0)[1]; li = (lv, A)
    it = [(n_, 'pulm_t', leva_por(p, 'torax', v), f) for n_, v, f in pulmoes_(1)]; interno(S, p, it, .46, linha=.7, livre=li)
    alto = G([(0, -151, 1541), (0, -140, 1550), (0, -118, 1558), (0, -92, 1560), (0, -74, 1549), (0, -66, 1522), (0, -62, 1492), (0, -62, 1466), (0, -62, 1450)]); interno(S, p, [('nariz', 'via', *tubo_var(leva_por(p, 'cabeca', alto), [5.5, 7.5, 10., 10.5, 9.5, 8., 7.6, 8., 9.], n=160, lados=28))], .92, livre=li, linha=.8)
    fino = [k for k in BRO if k not in ('FJ2539', 'FJ2450', 'FJ2540')]; grossos = [k for k in BRO if k not in fino] + ['FJ2541']; mat = 'via_r' if q == 'b' else 'via'
    interno(S, p, [(k, 'via', leva_por(p, 'torax', M(cena.malha(k)[0])), cena.malha(k)[1]) for k in grossos] + [(k, mat, leva_por(p, 'torax', M(cena.malha(k)[0])), cena.malha(k)[1]) for k in fino], .94, livre=li, linha=.7); lar = [(k, 'cartilagem' if q == 'b' else 'via_r', leva_por(p, 'torax', M(cena.malha(k)[0])), cena.malha(k)[1]) for k in ('FJ2808', 'FJ2440')]; interno(S, p, lar, .94, livre=li, linha=.9)
    cena.moldura(S.F, lados='bed', amp=.03); S.salva('i94' + q, reduz=int(W * ESC)); L = np.vstack([l[2] for l in lar]).mean(0); anota('i94' + q, laringe=L, traq=leva_por(p, 'torax', M(G([[0, -96, 1340]])))[0], fino=leva_por(p, 'torax', M(G([[60, -70, 1205]])))[0], nariz=leva_por(p, 'cabeca', alto[2]))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[:3]](n[-1]) if n[:3] in ('s87', 's85', 's86', 's94') else globals()[n]()
