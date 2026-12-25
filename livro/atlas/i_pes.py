"""Pé no exame neurológico: a linha na planta, o reflexo normal e o Babinski (189); a vibração e a posição do hálux (196). uso: i_pes.py s189a|b|c s196a|b"""
import sys, os
from poses import *
from elenco import *
import pe, cena, objetos as O, maos
from i_vasc import so_perna
from i_vasc_maos import sola
un = lambda v: G(v, float) / np.linalg.norm(v); NV = int(os.environ.get('NV', 3)); QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}


def artelhos(p, sobe=(0,) * 5, abre=(0,) * 5, curva=(0,) * 5, l='R'):
    """gira cada dedo do pé na raiz: sobe (+ para o dorso), abre (+ para fora do pé) e curva (dobra das pontas, + para a planta), em graus.
    A quem pertence cada ponto sai da distância andando pela pele; a passagem para o pé é suave (Laplace na malha)"""
    from scipy.sparse import coo_matrix, diags; from scipy.sparse.csgraph import dijkstra; from scipy.sparse.linalg import spsolve
    s = -1. if l == 'R' else 1.; U = pe.PES[p.sexo]['unhas']; a = p.a0.astype(float); X = p.v0.astype(float); v = X.copy(); m = np.nonzero((np.abs(a[:, 0]) > 140) & (a[:, 0] * s > 0) & (a[:, 1] < 0) & (a[:, 2] < 75))[0]; novo = -np.ones(len(a), int); novo[m] = np.arange(len(m)); f = novo[p.f]; f = f[(f >= 0).all(1)]; e_ = np.unique(np.sort(np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1), axis=0); q = X[m]; n = len(m)
    c = np.linalg.norm(q[e_[:, 0]] - q[e_[:, 1]], axis=1); Gd = coo_matrix((c, (e_[:, 0], e_[:, 1])), (n, n)).tocsr(); C = G([[abs(u[0][0]) * s, u[0][1]] for u in U], float); comp = G([52., 45., 41., 37., 33.]); e = un(G([s * .30, -.955, 0.])); lat = un(np.cross(e, (0, 0, 1.)))
    src = [np.argmin(np.hypot(*(q[:, :2] - C[k]).T) - q[:, 2] * .2) for k in range(5)]; D = dijkstra(Gd, directed=False, indices=src, limit=110.); dono = np.argmin(D, 0); base = np.c_[C, np.full(5, 13.)] - e * comp[:, None]; base[0, 2] = 16.; t = ((q[None] - base[:, None]) @ e)
    A = coo_matrix((np.ones(len(e_)), (e_[:, 0], e_[:, 1])), (n, n)); A = (A + A.T).tocsr(); L = diags(np.asarray(A.sum(1)).ravel()) - A; W = np.zeros((5, n)); preso = np.zeros(n, bool)
    for k in range(5): r = (dono == k) & (t[k] > (15. if k else 20.)); W[k, r] = 1; preso |= r
    td = t[dono, np.arange(n)]; fora = (td < -20.) | ~np.isfinite(D.min(0)); preso |= fora; livre = ~preso; Lf = L[livre]; S_ = Lf[:, livre].tocsc()
    for k in range(5): W[k, livre] = spsolve(S_, -(Lf[:, preso] @ W[k, preso]))

    def gira(x, c, ax, an): an = np.radians(an); ax = un(ax); q = x - c; cs, sn = np.cos(an), np.sin(an); return c + q * cs + np.cross(ax, q) * sn + ax * (q @ ax)[:, None] * (1 - cs)
    y = q.copy()
    for k in range(5):
        meio = base[k] + e * comp[k] * .52; w2 = (P.sobe(t[k], comp[k] * .52 - 8, comp[k] * .52 + 8) * (W[k] > .999))[:, None]; x = q * (1 - w2) + gira(q, meio, -lat, curva[k]) * w2; x = gira(x, base[k], lat, sobe[k]); x = gira(x, base[k], G([0, 0, 1.]), -s * abre[k]); y += W[k][:, None] * (x - q)
    v[m] = y; p.v0 = v.astype(p.v0.dtype); p.T = None; return p


def tons_sola():
    """calcanhar e bola do pé mais rosados, arco mais claro, e as pregas da planta"""
    cs = [[(-214, -84), (-226, -70), (-240, -52), (-250, -34)], [(-190, -64), (-196, -40), (-204, -16), (-206, 12)], [(-206, -52), (-214, -30), (-218, -4)]]
    ro = pe.tinge('#DF8E78', .40, lambda A: P.sobe(26 - A[..., 2], 0, 14) * np.clip(np.exp(-(((A[..., 0] + 174) / 26) ** 2 + ((A[..., 1] - 84) / 30) ** 2)) + np.exp(-(((A[..., 0] + 206) / 26) ** 2 + ((A[..., 1] + 72) / 22) ** 2)) + .9 * np.exp(-(((A[..., 0] + 246) / 22) ** 2 + ((A[..., 1] + 48) / 24) ** 2)) + .5 * np.exp(-(((A[..., 0] + 236) / 14) ** 2 + ((A[..., 1] - 10) / 40) ** 2)), 0, 1))
    from scipy.interpolate import CubicSpline
    def dist(A, c): c = G(c, float); q = CubicSpline(np.arange(len(c)), c)(np.linspace(0, len(c) - 1, 110)); return np.min([np.hypot(A[..., 0] - x, A[..., 1] - y) for x, y in q], 0)
    pr = pe.tinge('#B9745B', .20, lambda A: P.sobe(18 - A[..., 2], 0, 8) * np.max([np.exp(-(dist(A, c) / 1.15) ** 2) for c in cs], 0)); return pe.junta(ro, pr)


def na_sola(p, x, y, l='R'):
    a = p.a0; k = np.nonzero((np.hypot(a[:, 0] - x, a[:, 1] - y) < 9) & (a[:, 2] < 34))[0]; k = k[np.argsort(a[k, 2])[:max(3, len(k) // 3)]]; return p.pele()[0][k].mean(0).astype(float)


def s189(q):
    p = paciente(NV); pe.esculpe(p); mm = .30
    if q == 'b': artelhos(p, (-30, -30, -30, -28, -26), (0,) * 5, (30, 32, 32, 30, 28))
    if q == 'c': artelhos(p, (48, 5, 4, 3, 2), (-5, 4, 10, 17, 25), (-4, 2, 2, 2, 2))
    deita(p, 0); membro(p, 'R', pe=(.10, -.16, 1) if q == 'a' else (.26, -.16, 1)); e, n = sola(p, 'R'); u = un(na_sola(p, -236, -96) - na_sola(p, -174, 84)); n = un(n - (n @ u) * u); r = un(np.cross(u, n)); a = np.radians({'a': 6., 'b': 40., 'c': 40.}[q]); o = n * np.cos(a) + r * np.sin(a); r = un(np.cross(u, o))
    c = .5 * (na_sola(p, -236, -96) + na_sola(p, -174, 84)) + u * 6 - o * 10; W_ = 800 if q == 'a' else 620; S = Palco(W_, 900, c - r * (34. if q == 'a' else 0.), r, u, 214 * W_ / 620, 7)
    ele(S, p, (), so=so_perna('R', 330), cabelo=False, mais=pe.junta(pe.detalhes(p, mm), tons_sola())); via = G([na_sola(p, *w) for w in ((-190, 88), (-206, 52), (-226, 14), (-243, -20), (-250, -46), (-238, -68), (-216, -78), (-202, -80))])
    if q == 'a':      # o cabo do martelo risca a planta; a mão vem de fora do pé e não cobre a linha
        d = medico(NV); P_ = via[5]; d_ = un(o * .62 - u * .42 - r * .66); po, ei = -o * .75 + u * .35 + r * .35, u * .6 + r * .2 + o * .5
        Rm = O.quadro(d_, un(np.cross(d_, u))); c_ = P_ + Rm[:, 0] * 99. - Rm[:, 2] * 9.; moveis(S, O.martelo(c_, d_, Rm[:, 2])); ab = un(u * .42 + r * .80 - o * .42); print(pinca(d, 'R', P_ + d_ * 82., un(po), un(ei), aberta=.12, antebraco=ab, braco=ab, resto=((44, 50, 30), (50, 58, 32), (56, 64, 36)), abre=1)); so_antebraco(S, d, 'R', .0, **QK)
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='be' if q == 'a' else 'bd', amp=.02); S.salva('i189' + q + os.environ.get('SUF', ''), reduz=int(W_ * ESC)); anota('i189' + q, **{f'v{i}': w for i, w in enumerate(via)}, halux=na_sola(p, -221, -118), base=na_sola(p, -202, -80), calc=na_sola(p, -176, 84))


def s189a(): s189('a')
def s189b(): s189('b')
def s189c(): s189('c')




def segura_lados(d, l, A, B, eixo, dorso, ante, flex=(30, 40, 16), resto=((52, 64, 34), (58, 70, 36), (62, 72, 38)), pele=8.):
    """segura uma coisa pelos lados: a polpa do polegar em A e a do indicador em B (pontos da pele). eixo: do punho para os dedos; dorso: para onde olham as costas da mão. Devolve o que faltou ao polegar (mm)"""
    from pessoa import _nat
    A, B = G(A, float), G(B, float); u = un(A - B); membro(d, l, braco=ante, antebraco=ante); mao(d, l, eixo, -un(dorso)); dedos(d, l, {'indicador': flex, 'medio': resto[0], 'anelar': resto[1], 'minimo': resto[2]}, (0, 0, 0, 0), abre=0)
    d.base = (d.base[0], np.zeros(3)); d.T = None; d.base = (d.base[0], B - u * pele - d.junta(f'indicador3.{l}', True)); d.T = None
    o = d.junta(f'polegar1.{l}'); L = [np.linalg.norm(d.junta(f'polegar{k + 1}.{l}') - d.junta(f'polegar{k}.{l}')) for k in (1, 2)] + [np.linalg.norm(d.junta(f'polegar3.{l}', True) - d.junta(f'polegar3.{l}'))]; alvo = A + u * pele; r = alvo - o; D = np.linalg.norm(r); r /= D; h = un(u + .35 * un(dorso)); h = un(h - (h @ r) * r); de = np.radians(10.)
    def arco(f):      # ângulo do 2º osso que traz a ponta de volta à reta, e o alcance
        a, b = 0., 1.5
        for _ in range(40): m = (a + b) / 2; a, b = (m, b) if L[1] * np.sin(m) + L[2] * np.sin(m + de) < L[0] * np.sin(f) else (a, m)
        return a, L[0] * np.cos(f) + L[1] * np.cos(a) + L[2] * np.cos(a + de)
    a, b = 0., 1.35
    for _ in range(40): m = (a + b) / 2; a, b = (m, b) if arco(m)[1] > D else (a, m)
    f = a; g = arco(f)[0]; V = [np.cos(x) * r + np.sin(x) * h for x in (f, -g, -g - de)]
    for k in (1, 2, 3): _nat(d, f'polegar{k}.{l}', V[k - 1]); d.T = None
    return dict(falta=np.linalg.norm(d.junta(f'polegar3.{l}', True) - alvo).round(1), dist=D.round(1), soma=round(sum(L), 1), dobra=np.degrees([f, g]).round())


def s196(q):
    from i_diapasao_garfo import garfo
    p = paciente(NV); pe.esculpe(p); mm = .30
    if q == 'b': artelhos(p, (26, 0, -2, -3, -4), (-7, 2, 3, 4, 5), (0,) * 5)
    de_pe(p, .14); z = lambda x, y, zz: p.ponto('pe.R', G([x, y, zz], float))
    if q == 'a':
        W, H = 800, 800; c = z(-206, -52, 62); S = cena_(W, H, c, 28, 24, 262); osso = na_pele(p, (-206, -80, 40), (.25, -.35, 1.)) if False else None
        a = p.a0; k = np.nonzero(np.hypot(a[:, 0] + 203, a[:, 1] + 74) < 7)[0]; v = p.pele()[0]; k = k[np.argsort(-a[k, 2])[:6]]; osso = v[k].mean(0).astype(float); dr_ = un((.46, -.10, .88)); fg, cabo = garfo(osso + G([0, 0, .5]), dr_, (.1, -1, 0)); d = medico(NV); po = un((-.86, .26, .36)); ab = un((-.90, .16, .06)); pinca(d, 'L', cabo + dr_ * 2, po, dr_, aberta=.0, antebraco=ab, braco=ab, resto=((66, 74, 40), (70, 78, 42), (72, 80, 44)), abre=0)
        ele(S, p, (), so=so_perna('R', 420), cabelo=False, mais=pe.detalhes(p, mm)); moveis(S, fg); so_antebraco(S, d, 'L', .0, **QK); pt = dict(osso=osso, hastes=cabo + dr_ * 120 * .74, cabo=cabo)
    else:
        W, H = 800, 800; c = z(-212, -84, 40) + G([0, -26, 4.]); S = cena_(W, H, c + G([0, -16, 50.]), 58, 28, 276); d = medico(NV); a = p.a0; v = p.pele()[0]; alv = {}
        for nome, x in (('med', -209.), ('lat', -233.)): k = np.nonzero((np.abs(a[:, 1] + 112) < 9) & (np.abs(a[:, 2] - 17) < 7) & (np.abs(a[:, 0] - x) < 9))[0]; k = k[np.argsort(np.abs(a[k, 0] - x))[:5]]; alv[nome] = v[k].mean(0).astype(float)
        print(segura_lados(d, 'L', alv['med'], alv['lat'], un((-.05, .80, -.55)), un((0, .55, .80)), un((-.12, .95, -.20)), flex=tuple(eval(os.environ.get('FX', '(20, 33, 13)')))))
        ele(S, p, (), so=so_perna('R', 420), cabelo=False, mais=pe.detalhes(p, mm)); so_antebraco(S, d, 'L', .0, **QK); pt = alv
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cbed', amp=.025); S.salva('i196' + q + os.environ.get('SUF', ''), reduz=int(W * ESC)); anota('i196' + q, **pt)


def s196a(): s196('a')
def s196b(): s196('b')


def baixo():
    """contorno do pé com o hálux abaixado, na mesma câmera da 196b: só o trecho que sai para fora do hálux erguido"""
    import json; from raios import Vista; M = []
    for g in (26, -20):
        p = paciente(NV); pe.esculpe(p); artelhos(p, (g, 0, -2, -3, -4), (-7, 2, 3, 4, 5), (0,) * 5); de_pe(p, .14); z = lambda x, y, zz: p.ponto('pe.R', G([x, y, zz], float)); c = z(-212, -84, 40) + G([0, -26, 4.]); S = cena_(800, 800, c + G([0, -16, 50.]), 58, 28, 276); v, f = p.pele(); k = cena.Camada(); k.junta('pele', v, f, 0); k.fecha(); M.append(np.isfinite(Vista(*S.cfg, 800, 800).raios(k)[0]))
    cs = max(cv2.findContours(M[1].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0]; fora = cv2.distanceTransform((~M[0]).astype(np.uint8), cv2.DIST_L2, 5)[cs[:, 1], cs[:, 0]] > 3; q = [[float(x) / 800, float(y) / 800, int(a and 3 < x < 796 and 3 < y < 796)] for (x, y), a in zip(cs, fora)]; json.dump(q, open(os.path.join(PL, 'i196-baixo.json'), 'w')); r = [a for a in q if a[2]]; print(len(r), min(a[0] for a in r), max(a[0] for a in r), min(a[1] for a in r), max(a[1] for a in r))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
