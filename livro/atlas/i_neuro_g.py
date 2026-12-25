"""Exame neurológico com pessoas: 186 (impulso cefálico), 185 (ombros e pescoço). uso: i_neuro_g.py s186a | s186b | s186c | s185a | s185b"""
import sys, os
from poses import *
from elenco import *
import cena, maos, pe
QK = {} if os.environ.get('Q', '') == '' else dict(quadros=0)
un = lambda v: G(v, float) / np.linalg.norm(v)


def gira_cabeca(p, g):      # rotação do pescoço e da cabeça em volta do eixo do corpo: positivo = para a esquerda do paciente
    p.dobra('pescoco', ('z', g * .45)); p.dobra('cabeca', ('z', g * .55)); p.T = None


def s186(q):
    """a: começo; b: cabeça virada, olhos no alvo; c: cabeça virada, olhos foram junto. Quem vê a imagem é o examinador"""
    W, H = 700, 700; g = 0. if q == 'a' else 25.; p = mulher(3); de_pe(p, .14); gira_cabeca(p, g); c = p.junta('cabeca') + G([0, 0, 62.]); S = cena_(W, H, (0, c[1], c[2] - 24.), 0, 0, 372); ela(S, p, ('camiseta',), cabelo='preso', olhar=(-g if q == 'b' else 0., 0.)); R = rot((0, 0, 1), g)
    from encosta import polegar_em; FL = {'L': dict(indicador=(-7.2, -10.4, -6.4), medio=(-3.6, -5.2, -3.2), anelar=(-3.6, -5.2, -3.2), minimo=(14.4, 20.8, 12.8)), 'R': dict(indicador=(-9., -13., -8.), medio=(-3.6, -5.2, -3.2), anelar=(-3.6, -5.2, -3.2), minimo=(14.4, 20.8, 12.8))}
    for l, s in (('L', -1), ('R', 1)):      # mão esquerda do médico no lado direito do paciente (esquerda da imagem); dobras e folga medidas em encosta.py: só encosta
        a, n = pele_perto(p, 'cabeca', G([s * 72., -56., 1508.]), G([s * 1., -.10, 0.])); fora = un(R @ G([s * .97, -.20, -.08])); ab = un((-s * .22, .62, .75)); d = medico(3); pousa(d, l, a, fora, R @ G([0., .42, .90]), ab, folga=36., flex=FL[l], polegar=(4, 6, 6, 4), abre=2, braco=ab); polegar_em(d, l, fora, -.6); so_antebraco(S, d, l, .0, **QK)
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05); S.salva('i186' + q, reduz=int(W * ESC)); o = {l: p.ponto('cabeca', G([s * 31, -120, 1534])) for l, s in (('L', 1), ('R', -1))}; anota('i186' + q, olhoe=o['L'], olhod=o['R'], nariz=p.ponto('cabeca', G([0, -150, 1505])))


def s186a(): s186('a')
def s186b(): s186('b')
def s186c(): s186('c')



def musculos(S, p, pecas, alfa=.62, onde=None, corta=None, espelha=False):
    """trapézio e esternocleidomastóideo do atlas em transparência, já na pose. onde: função das coordenadas de repouso na tela; corta: função dos vértices do atlas"""
    import pescoco; al = pescoco.Alinha(p); i = next(k for k, c in enumerate(S.cam) if c['p'] is p); L = []; lv, A = pe.livre_de(S, i)
    for k in pecas:
        v, f = malha(k); v = np.array(v, float); f = np.array(f)
        if corta is not None: f = f[corta(v)[f].all(1)]
        L.append((k, al.pose(v), f)); w = v * G([-1., 1, 1]); (L.append((k + 'e', al.pose(w), f[:, ::-1])) if espelha else None)
    m = lv if onde is None else lv * onde(np.nan_to_num(A, nan=9e3)); pe.por_dentro(S, L, 'musculo', alfa, None, hachura=.26, livre=m); return {k: v for k, v, f in L}


def eixo_ecm(p):
    """linha do esternocleidomastóideo direito em repouso, do processo mastoide ao esterno"""
    import pescoco; r = pescoco.Alinha(p)(malha('FJ1595')[0]); z = np.linspace(r[:, 2].min() + 6, r[:, 2].max() - 6, 8); return [r[np.abs(r[:, 2] - t) < 9].mean(0) + G([-3., -6., 0]) for t in z]


def trapezio(p, alto=10.):
    """a parte de cima do trapézio, do pescoço ao acrômio: relevo na pele e cor de músculo com fibras. Muda p.v0 e devolve a função de cor"""
    from scipy.interpolate import CubicSpline; from scipy.spatial import cKDTree
    q0 = G([[53, 24, 1512], [63, 16, 1456], [80, 11, 1438], [105, 16, 1424], [130, 16, 1412], [160, 10, 1394]], float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q0, axis=0), axis=1))]; cs = CubicSpline(t, q0); w_ = np.linspace(0, t[-1], 260); C = cs(w_); D = cs(w_, 1); D /= np.linalg.norm(D, axis=1, keepdims=True); K = cKDTree(C); L = t[-1]
    def campo(A):
        fo = A.shape[:-1]; q = np.stack([np.abs(A[..., 0]), A[..., 1], A[..., 2]], -1).reshape(-1, 3); d, k = K.query(q, distance_upper_bound=60.); ok = np.isfinite(d); m, h, u = (np.zeros(len(q), np.float32) for _ in range(3)); e = q[ok] - C[k[ok]]; n1 = np.cross(D[k[ok]], [0, 1., 0]); n1 /= np.linalg.norm(n1, axis=1, keepdims=True); n2 = np.cross(D[k[ok]], n1); u[ok] = w_[k[ok]]; m[ok] = P.sobe(u[ok], 0, 24) * (1 - P.sobe(u[ok], L - 22, L)) * (1 - P.sobe(d[ok], 42, 54)); h[ok] = np.arctan2((e * n2).sum(1), (e * n1).sum(1)); return m.reshape(fo), h.reshape(fo), u.reshape(fo)
    m = campo(p.a0)[0]; from gente import normais; p.v0 = (p.v0 + normais(p.v0, p.f) * (alto * m)[:, None]).astype(np.float32); p.T = None
    def cor(c, T, A, sk):
        m, h, u = campo(np.nan_to_num(A, nan=9e3)); fi = .5 + .5 * np.sin(h * 13 + .9 * np.sin(u / 17.)); w = (m * sk * (.66 + .16 * fi))[..., None]; k = P.paleta(np.clip(T * 1.0 - .06 + .20 * (fi - .5), 0, 1), 'musculo'); borda = np.clip(4 * m * (1 - m), 0, 1) * sk; return (c * (1 - w) + k * w) * (1 - .22 * borda[..., None])
    return cor


def s185a():
    """ergue os ombros; o médico, atrás, empurra para baixo"""
    W, H = 800, 960; p = paciente(3); tz = trapezio(p); hq = na_cadeira(p, (0, 0), (0, -1), abre=.16); [p.dobra('clav.' + l, ('y', -s * 13)) for l, s in (('L', 1), ('R', -1))]; p.T = None
    for l, s in (('L', 1), ('R', -1)): solto(p, l)
    d = medico(2); em_pe(d, (0, 330), (0, -1), cabeca=2, pescoco=4); S = cena_(W, H, (0, 0, 1286), 0, 0, 830); ele(S, p, ('calca',), oculos=False); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), tz); a = {}; v = p.pele()[0]
    for l, s in (('L', 1), ('R', -1)):      # mão direita do médico, atrás dele, no ombro direito do paciente
        o = p.junta('braco.' + l); m = np.hypot(v[:, 0] - (o[0] + s * 4), v[:, 1] - (o[1] + 4)) < 14; t = v[m][np.argmax(v[m][:, 2])]; n = un((s * .16, 0, 1.)); a[l] = t; falta = toca(d, l, t, n, un((s * .10, -.92, -.30)), (s * .62, .62, -.30), folga=20., flex=(20, 22, 10), polegar=(4, 8, 6, 0), abre=2); print(l, t, falta)
    dr(S, d, esteto=True, olhar=(0, -10), **QK); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.04); S.salva('i185a', reduz=int(W * ESC)); anota('i185a', ombroe=a['L'], ombrod=a['R'], trape=p.leva(G([[78., 4, 1438]]), *p.perto(G([[78., 4, 1438]])))[0], trapd=p.leva(G([[-78., 4, 1438]]), *p.perto(G([[-78., 4, 1438]])))[0])


def s185b():
    """gira a cabeça para a esquerda dele contra a mão no queixo: salta o esternocleidomastóideo direito"""
    import veias; W, H = 800, 900; p = paciente(3); veias.salta(p, [eixo_ecm(p)], alto=6.5, meia=10., forca=0.); de_pe(p, .14); gira_cabeca(p, 34.); S = cena_(W, H, (30, 0, 1432), 0, 0, 520); ele(S, p, ('calca',), oculos=False); R = rot((0, 0, 1), 34.); d = medico(3)
    t, n = pele_perto(p, 'cabeca', G([36., -122., 1476.]), un((.62, -.76, -.1))); n = un(R @ G([.66, -.75, .0])); an = un((-.95, .10, .26)); pousa(d, 'R', t, n, R @ G([.10, .22, .96]), an, folga=20., flex=(8, 14, 8), polegar=(6, 8, 6, 6), abre=3, braco=an); so_antebraco(S, d, 'R', .0, **QK)
    S.pinta(luz=LZ_, amostras=16); v = musculos(S, p, ('FJ1595',), .70); cena.moldura(S.F, lados='b', amp=.04); S.salva('i185b', reduz=int(W * ESC)); w = v['FJ1595']; anota('i185b', ecm=w[np.abs(w[:, 2] - np.median(w[:, 2])) < 12].mean(0), mao=t)



def ate_o_nariz(p, l, alvo, eixo, palma, ante, polegar=(13, 20, 18, 9), pip=5., dip=4., resto=((88, 106, 70), (92, 112, 78), (96, 116, 84))):
    """a própria pessoa leva a ponta do indicador até 'alvo': acerta o punho até a ponta cair no lugar"""
    from pessoa import mao as mao_, dedos as dedos_
    alvo = G(alvo, float); punho = alvo - un(eixo) * 165.
    for _ in range(6):
        alcanca(p, l, punho, ante); mao_(p, l, eixo, palma); dedos_(p, l, {'indicador': (8, 8, 5), 'medio': resto[0], 'anelar': resto[1], 'minimo': resto[2]}, polegar, abre=1); aponta_dedo(p, l, 'indicador', eixo, pip, dip); p.T = None; e = alvo - p.junta(f'indicador3.{l}', True); punho = punho + e
        if np.linalg.norm(e) < .5: break
    return np.linalg.norm(e)


def s194(q):
    """a: o dedo toca a ponta do nariz; b: passa do alvo e bate na bochecha"""
    W, H = 800, 860; p = mulher(2); de_pe(p, .14); solto(p, 'L'); b = q == 'b'; v = p.pele()[0]
    if not b: k = np.argmin(v[:, 1] + 1e3 * (np.abs(p.a0[:, 0]) > 12) + 1e3 * (np.abs(p.a0[:, 2] - 1505) > 16)); t = v[k].astype(float); eixo = un((.80, .52, .20))
    else: t, _ = pele_perto(p, 'cabeca', G([-44., -112., 1486.]), un((-.6, -.8, 0))); eixo = un((.84, .50, .22))
    print(q, 'alvo', t.round(0), 'erro', ate_o_nariz(p, 'R', t + un((-.4, -1., 0)) * 3., eixo, un((.10, .80, -.60)), G([-.62, -.30, -.72]))); S = cena_(W, H, (-105, 0, 1330), 0, 0, 660); ela(S, p, ('camiseta', 'legging'), cabelo='preso'); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.04); S.salva('i194' + q, reduz=int(W * ESC)); anota('i194' + q, dedo=p.junta('indicador3.R', True), nariz=v[np.argmin(v[:, 1] + 1e3 * (np.abs(p.a0[:, 0]) > 12) + 1e3 * (np.abs(p.a0[:, 2] - 1505) > 16))], ombro=p.junta('braco.R'), cotovelo=p.junta('antebraco.R'))


def s194a(): s194('a')
def s194b(): s194('b')


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
