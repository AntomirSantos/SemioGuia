"""Capítulos 32 e 33: temperatura das juntas com o dorso da mão, elevação da perna, Spurling e Patrick."""
from i_resp import *
from poses import *
from elenco import *
import cena, pe, maos, gente
from tronco import PELVE, VERT, DISCO
from i_palpa import ossos_quadril, lado_direito
q_ = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else ''
un = lambda v: G(v, float) / np.linalg.norm(v); QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}
P.CORES['ciat'] = ['#FFF9DC', '#FBE9A0', '#EBCB63', '#B8912F', '#6B5116']
MOLE = {'indicador': (-10, -6, -2), 'medio': (-8, -6, -2), 'anelar': (-7, -4, -1), 'minimo': (-4, 0, 1)}


def dorso_em(d, l, alvo, n, eixo, ante, folga=13., flex=MOLE, polegar=(2, 2, 2, -4), abre=0, onde=.5):
    """encosta o DORSO dos dedos do examinador em 'alvo' (a palma fica para fora)"""
    n = un(n); f = G(eixo, float); f = un(f - (f @ n) * n); a = un(ante); membro(d, l, braco=a, antebraco=a); mao(d, l, f, n); dedos(d, l, flex, polegar, abre=abre); d.base = (d.base[0], np.zeros(3)); d.T = None
    v, _ = d.pele(); w = sum((d.wp * (d.wi == d.ix[f'{o}.{l}'])).sum(1) for o in ('indicador1', 'medio1', 'anelar1', 'indicador2', 'medio2', 'anelar2')); q = v[w > .5]; c = np.median(q, 0); t = q @ n; c = c + n * (np.percentile(t, 4) - c @ n); d.base = (d.base[0], G(alvo, float) + n * folga - c); d.T = None; return d


def incha_joelho(p, l, forca=1.):
    """derrame no joelho: abaúla em volta e acima da patela (antes da pose)"""
    j = p.cab[p.ix[f'perna.{l}']]; s = 1 if l == 'L' else -1; a = p.a0; dx, dz = (a[:, 0] - j[0]) * s, a[:, 2] - j[2]; fr = P.sobe(j[1] + 22 - a[:, 1], 0, 46); g = lambda x, z, rx, rz: np.exp(-(((dx - x) / rx) ** 2 + ((dz - z) / rz) ** 2)); h = 15 * g(0, 62, 50, 40) + 13 * g(-36, 12, 26, 44) + 12 * g(36, 12, 26, 44) + 6 * g(0, 10, 60, 60); n = gente.normais(p.v0.astype(np.float64), p.f); p.v0 = (p.v0 + n * (h * fr * forca)[:, None]).astype(np.float32); p.T = None


def s135():
    from i_prec_cam import de_cima
    p = paciente(NV); pe.joelho(p); pe.esculpe(p); incha_joelho(p, 'R', 1.25); deita(p, 4); [membro(p, l, coxa=un((1, s * .10, .10)), perna=un((1, s * .06, -.10)), pe=(.42, s * .30, 1), braco=(-.80, s * .60, .04), antebraco=(-.90, s * .30, .04)) for l, s in (('L', 1), ('R', -1))]; p.T = None; poe(p, 60, 800, 0); J = {l: p.junta(f'perna.{l}') for l in 'LR'}; c = .5 * (J['L'] + J['R']); W, H = 960, 760; larg = 640.; S = de_cima(W, H, (c[0] + 6, 0, c[2]), larg, 24.)
    jj = p.cab[p.ix['perna.R']]; ver = pe.tinge('#D8503F', .55, lambda A: np.exp(-(((A[..., 0] - jj[0]) / 64) ** 2 + ((A[..., 2] - jj[2] - 14) / 80) ** 2) ** 1.6)); pts = {}; D = []
    for l, s, m in (('R', -1, 'L'), ('L', 1, 'R')):
        a, n = pele_perto(p, f'perna.{l}', tuple(p.cab[p.ix[f'perna.{l}']] + G([0, 0, 0.])), (0, -1, .06)); d = medico(NV); print(l, a.round(), n.round(2)); ab = un((-.62, -s * .78, -.16)); dorso_em(d, m, a + G([-26, s * 6, 4]), un((0, 0, 1)), un((-.42, -s * .90, 0)), ab, folga=11., abre=7); D.append((d, m)); pts['k' + l] = a
    ele(S, p, ('short',), oculos=False, mais=pe.junta(ver, pe.relevo_joelho(p, S.vi.mm, 'LR', .30))); [so_antebraco(S, d, l, .0, **QK) for d, l in D]; moveis(S, maca(-930, 960, 797, larg=1100, gros=96)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i135', reduz=int(W * ESC)); anota('i135', **pts)


def ciatico(p, l, r=8.):
    """nervo ciático na pose: da coluna lombar, por trás do quadril e da coxa, até o tornozelo"""
    s = 1 if l == 'L' else -1; J = lambda o: p.cab[p.ix[o]]; h, k, t = J(f'coxa.{l}'), J(f'perna.{l}'), J(f'pe.{l}'); u = un(k - h); Q = [('lombar', (s * 14, 34, 1068)), ('lombar', (s * 22, 30, 1030)), ('pelve', (s * 30, 34, 990)), ('pelve', (s * 44, 46, 945)), ('pelve', (s * 60, 60, 905)), (f'coxa.{l}', h + G([-s * 6, 58, -10.])), (f'coxa.{l}', h + (k - h) * .30 + G([0, 40, 0.])), (f'coxa.{l}', h + (k - h) * .62 + G([0, 34, 0.])), (f'coxa.{l}', h + (k - h) * .90 + G([0, 34, 0.])), (f'perna.{l}', k + (t - k) * .10 + G([0, 34, 0.])), (f'perna.{l}', k + (t - k) * .42 + G([0, 30, 0.])), (f'perna.{l}', k + (t - k) * .78 + G([0, 26, 0.])), (f'perna.{l}', t + G([-s * 14, 26, 10.]))]
    pts = [p.ponto(o, G(a, float)) for o, a in Q]; return ('ciatico', *tubo_var(alisa_(pts), [r * f for f in np.interp(np.linspace(0, 1, len(alisa_(pts))), [0, .2, .5, .75, 1], [.6, 1., 1.1, .8, .55])]))


def alisa_(pts, n=60):
    from scipy.interpolate import CubicSpline
    pts = G(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; return CubicSpline(s / s[-1], pts)(np.linspace(0, 1, n))


def s137(q):
    """elevação da perna esticada, com o nervo ciático; b: o pé é empurrado para a canela"""
    p, d = mulher(NV), medico(NV); deita(p, 0); t = np.radians(44 if q == 'a' else 34); [(membro(p, l, braco=(.86, s * .42, -.02), antebraco=(.42, -s * .80, .52)), mao(p, l, (.30, -s * .90, .10), (0, -.15, -1)), dedos(p, l, 12, (6, 6, 6, 0))) for l, s in (('L', 1), ('R', -1))]; cx = G([np.cos(t), -.03, np.sin(t)]); membro(p, 'R', coxa=cx, perna=cx, pe=un(G([-np.sin(t), 0, np.cos(t)]) + cx * (.34 if q == 'a' else -.38))); poe(p, 60, 800, 0); J = p.junta; W, H = 1100, 820; larg = 1720.; S = lado_direito(W, H, larg, 40, 1168, 9)
    em_pe(d, (330, -490), tuple(un((.10, 1.))), lombar=4, torax=4, pescoco=4, cabeca=12); u = cx; f = un(np.cross(u, G([0, 1., 0])));  f = f * (1 if f[0] < 0 else -1); tor, jo = J('pe.R'), J('perna.R')
    calc = p.ponto('pe.R', p.cab[p.ix['pe.R']] + G([0, 44, -34.])); print('calc', calc.round(), 'tor', tor.round())
    fr, nf = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([0, 0, 64.])), (-.15, -1, 0)); print('frente', fr.round(), nf.round(2), 'falta', toca(d, 'L', fr, nf, un((.25, .95, .05)), (-.5, -.2, -.6), folga=17, flex=(10, 18, 10), polegar=(4, 6, 4, 4)))
    if q == 'a': print('calcanhar falta', toca(d, 'R', calc - G([0, 0, 6.]) + f * -6, -f * .8 + u * .5, un((-.35, .9, .35)), (.6, -.2, -.7), folga=20, flex=(26, 34, 20), polegar=(4, 6, 4, 6)))
    else: b = p.ponto('pe.R', p.cab[p.ix['pe.R']] + G([-10, -96, -62.])); nb = un(p._fk()[0][p.ix['pe.R']] @ G([0, -.25, -1.])); print('planta', b.round(), nb.round(2), 'falta', toca(d, 'R', b, nb, un(p._fk()[0][p.ix['pe.R']] @ G([.4, -1, 0.])), (.6, -.2, -.7), folga=17, flex=(20, 30, 18), polegar=(4, 6, 4, 14)))
    ela(S, p, ('regata', 'legging')); moveis(S, leito(p, 0)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); pe.por_dentro(S, [ciatico(p, 'R')], 'ciat', .95, linha=1., livre=lv[0]); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i137' + q, reduz=int(W * ESC)); anota('i137' + q, quadril=J('coxa.R'), joelho=jo, tor=tor, dedos=J('artelhos.R'), nadega=p.ponto('pelve', G([-60, 60, 905.])))


def espinha(S, p, zmin=1322, zmax=1500, lado=1):
    """coluna do pescoço por dentro, com as raízes: a do lado inclinado fica apertada"""
    import coluna as CO
    r = [('osso' if k in CO.CERV + CO.TORA else 'cartilagem', k, v, f) for _, k, v, f in CO.pecas(p, sacro=False) if zmin < malha(k)[0][:, 2].mean() < zmax and k not in ('FJ3176', 'FJ3177')]; g = {k: c for c, k, _, _ in r}; lv = pe.livre_de(S, 0)[0]; pe.por_dentro(S, [(k, v, f) for _, k, v, f in r], cor=lambda n: g[n], alfa=.62, livre=lv, linha=.8)
    C = sorted([v.mean(0) for c, k, v, _ in r if c == 'osso'], key=lambda c: -c[2]); eix = un(C[-1] - C[0]); lat = un(np.cross(eix, G([0, 1., 0]))); lat = lat * (1 if lat[0] > 0 else -1); print('vertebras', len(C), [k for _, k, _, _ in r]); R = []; pts = {}
    for i in (1, 2, 3):
        m = .5 * (C[i] + C[i + 1]) + G([0, -14., 0]); a = m + lat * 13; b = a + lat * 20 + eix * 17; c = b + lat * 24 + eix * 34; k = alisa_([a, .5 * (a + b) + eix * 2, b, c], 40); R.append((f'raiz{i}', *tubo_var(k, np.interp(np.linspace(0, 1, 40), [0, .08, .3, 1], [2.2, 1.9, 3.2, 2.3] if i == 2 else [2.6, 3.4, 3.2, 2.2])))); pts[i] = k[6]
    def cor(C_, T, A): return C_
    pe.por_dentro(S, [x for x in R if x[0] != 'raiz2'], 'ciat', .96, linha=1., livre=lv); pe.por_dentro(S, [x for x in R if x[0] == 'raiz2'], 'nervo_mau', .98, linha=1., livre=lv); return pts


P.CORES['nervo_mau'] = ['#FBD3C4', '#F0907A', '#D8503F', '#A8301F', '#5E150D']


def s139(z_=''):
    """Spurling: cabeça inclinada para o lado, as duas mãos apertam para baixo"""
    p, d = paciente(NV), medico(NV); z = na_cadeira(p, (0, 0), (0, -1)); [mao_na_coxa(p, l, dir_((0, -1))) for l in 'LR']; p.dobra('pescoco', ('y', 15), ('x', -6)); p.dobra('cabeca', ('y', 15), ('x', -8)); p.T = None
    W, H = 900, 1000; larg = 960.; J = p.junta; ca, pe_ = J('cabeca'), J('pescoco'); print('cab', ca.round(), 'pesc', pe_.round()); S = cena_(W, H, (0, 0, float(ca[2]) + 96), 12, 3, larg) if not z_ else cena_(720, 720, (16, 0, float(pe_[2]) + 44), 12, 3, 250)
    em_pe(d, (0, 330), (0, -1), lombar=2, torax=4, pescoco=4, cabeca=22); tp = p.ponto('cabeca', G([0, -30, 1690.])); up = un(p.ponto('cabeca', G([0, -20, 1700.])) - p.ponto('cabeca', G([0, -20, 1500.]))); lat = un(p.ponto('cabeca', G([80, -20, 1600.])) - p.ponto('cabeca', G([-80, -20, 1600.]))); print('alto', tp.round(), up.round(2))
    for l, s in (('R', -1), ('L', 1)): a, n = pele_perto(p, 'cabeca', (s * 30, -10, 1600), (s * .12, .0, 1)); print(l, a.round(), n.round(2), 'falta', toca(d, l, a + n * 7, un(n * .6 + up * .6), un(lat * -s * .70 + G([0, -.72, .0])), (s * .9, .1, .25), folga=20, flex=(16, 22, 12), polegar=(4, 6, 4, 4)))
    ele(S, p, ('camiseta', 'calca')); dr(S, d, grosso=1.4, corte=None, **QK); moveis(S, cadeira(0, 30, z, (0, -1, 0), larg=430)); S.pinta(luz=LZ_); R_ = espinha(S, p); cena.moldura(S.F, lados='bed' if not z_ else 'cbed', amp=.02); S.salva('i139' + z_, reduz=int((W if not z_ else 720) * ESC)); anota('i139' + z_, raiz=R_[2], raiz3=R_[1], topo=tp, up=tp + up * 100, pesc=pe_, cab=ca)


def s140():
    """Patrick: tornozelo no joelho oposto, uma mão na bacia do outro lado e a outra no joelho dobrado"""
    from i_prec_cam import de_cima
    p, d, d2 = paciente(NV), medico(NV), medico(NV); O = ossos_quadril(p); deita(p, 2); J = p.junta; cx = un((.62, -.66, .36)); membro(p, 'L', coxa=un((1, .06, .02)), perna=un((1, .02, -.02))); poe(p, 60, 800, 0); kL = J('perna.L'); kR = J('coxa.R'); L1 = np.linalg.norm(p.junta('perna.R') - kR); L2 = np.linalg.norm(p.junta('pe.R') - p.junta('perna.R')); alvo = kL + G([26, -26, 78.]); D = alvo - kR
    dd = np.linalg.norm(D); u = D / dd; x = (L1 ** 2 - L2 ** 2 + dd ** 2) / (2 * dd); h = np.sqrt(max(L1 ** 2 - x ** 2, 1)); lado = un(np.cross(u, G([0, 0, 1.]))); lado = lado * (1 if lado[1] < 0 else -1); jo = kR + u * x + un(lado + G([0, 0, .42])) * h; membro(p, 'R', coxa=un(jo - kR), perna=un(alvo - jo), pe=un((.5, .8, .15))); poe(p, 60, 800, 0); jo = J('perna.R'); W, H = 1000, 900; larg = 790.; S = de_cima(W, H, (float(J('pelve')[0]) + 150, -26, 900), larg, 20.)
    a, n = pele_perto(p, 'pelve', (118, -60, 905), (.45, -1, .1)); b, m = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([0, 0, 18.])), (0, -1, .0)); print('bacia', a.round(), n.round(2), 'joelho', b.round(), m.round(2)); ab = un((.52, .74, -.42)); pousa(d, 'L', a, un(n + G([0, 0, .5])), un((.30, .95, 0)), ab, folga=18, flex=(8, 14, 10), polegar=(4, 6, 4, 6), abre=3, braco=ab); ab2 = un((-.10, .82, -.56)); pousa(d2, 'R', b, un(m + G([0, 0, .5])), un((.10, .95, 0)), ab2, folga=18, flex=(16, 24, 14), polegar=(4, 6, 4, 8), abre=3, braco=ab2)
    ele(S, p, ('short',), oculos=True); [so_antebraco(S, x_, l, .0, **QK) for x_, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-930, 960, 797, larg=1200, gros=96)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); A_, b_ = p._fk()
    pel = [(k, 'osso', leva_por(p, 'pelve', O(malha(k)[0].astype(float))), malha(k)[1]) for k in PELVE]; interno(S, p, pel, .50, livre=lv); pe.por_dentro(S, pe.ossos(p, 'R', ('femur',)) + pe.ossos(p, 'L', ('femur',)), alfa=.42, livre=lv[0]); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i140', reduz=int(W * ESC)); anota('i140', bacia=a, joelho=b, quadril=J('coxa.R'), tor=J('pe.R'), sacro=p.ponto('pelve', G([48, 60, 940.])), sacroD=p.ponto('pelve', G([-48, 60, 940.])))


if q_: globals()[q_[:4]](*q_[4:])
