"""Deformidades dos dedos na artrite reumatoide: pescoço de cisne e botoeira. Indicador visto do lado do polegar, dorso para cima, falanges por dentro."""
from elenco import *
import cena, pe
from pessoa import _nat
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 900, 600; larg = 186.; mm = larg / W; p = mulher(NV)
membro(p, 'L', braco=(.2, .5, -.6), antebraco=(1, 0, .12)); mao(p, 'L', (1, 0, .10), (0, 0, -1)); dr_ = lambda a, y=0.: G([np.cos(np.radians(a)), y, np.sin(np.radians(a))])
AG = {'cisne': (-34, 14, -50), 'botoeira': (16, -60, -22)}[q]
for i, (d, y, e) in enumerate((('indicador', -.02, 1.), ('medio', 0., .97), ('anelar', .02, .93), ('minimo', .05, .88))): [_nat(p, f'{d}{j + 1}.L', dr_(a * e, y)) for j, a in enumerate(AG)]
[_nat(p, f'polegar{j}.L', v) for j, v in ((1, G([.62, -.10, -.78])), (2, G([.66, .10, -.74])), (3, G([.70, .22, -.68])))]; p.T = None
c = p.junta('indicador1.L'); p.base = (p.base[0], p.base[1] - c); p.T = None; e = np.radians(6); S = Palco(int(W * ESC), int(H * ESC), (22., 0., -8. if q == 'cisne' else -16.), (1, 0, 0), (0, np.sin(e), np.cos(e)), larg, 5); ela(S, p, (), cabelo=None, so=so_braco('L', 1.6)); S.pinta(luz=LZ_, amostras=16)
# falanges: cada osso do atlas vai para o seu segmento
J = [p.junta('indicador1.L'), p.junta('indicador2.L'), p.junta('indicador3.L'), p.junta('indicador3.L', True)]; J[3] = J[2] + (J[3] - J[2]) * .84; at = [cena.malha(k) for k in ('FJ3243', 'FJ3313', 'FJ3296', 'FJ3183')]; pc = []
def pontas(v): v = v.astype(float); c0 = v.mean(0); w, V = np.linalg.eigh(np.cov((v - c0).T)); d = V[:, 2]; d = d * (1 if d[2] < 0 else -1); t = (v - c0) @ d; return c0 + d * t.min(), c0 + d * t.max()
from arterias import quadro
P0 = p.junta('mao.L'); seg = [(P0, J[0]), (J[0], J[1]), (J[1], J[2]), (J[2], J[3])]
for (v, f), (a, b) in zip(at, seg): A0, A1 = pontas(v); d0, d1 = A1 - A0, b - a; s = np.linalg.norm(d1) * .95 / np.linalg.norm(d0); R = quadro(d1, (0, 0, -1.)) @ quadro(d0, (0, -1., 0)).T; pc.append((f'o{len(pc)}', a + d1 * .025 + (v.astype(float) - A0) @ R.T * (s, s, s), f))
lv, A = pe.livre_de(S); pe.por_dentro(S, pc, alfa=.40, livre=lv); cena.moldura(S.F, lados='e', amp=.035); S.salva('dedos-' + q, reduz=int(W * ESC)); anota('dedos-' + q, mcf=J[0], ifp=J[1], ifd=J[2], ponta=p.junta('indicador3.L', True), dorso=p.junta('mao.L') * .4 + J[0] * .6)
