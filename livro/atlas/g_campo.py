"""Campo visual por confrontação: a paciente tapa o olho direito, o examinador fecha o esquerdo, que fica em frente; a mão dele para no meio do caminho."""
from elenco import *
import cena, pe
un = lambda v: G(v, float) / np.linalg.norm(v)
from expressao import palpebra, olho_fechado
NV = int(os.environ.get('NV', 3)); W, H = 1360, 640; D = 790.; VP, VD = np.radians(float(os.environ.get('VP', 60))), np.radians(24)   # os dois viram um pouco para quem lê
p, d = mulher(NV), medico(NV); fp, fd = G([-np.sin(VP), -np.cos(VP), 0]), G([-np.sin(VD), np.cos(VD), 0])
em_pe(p, (0, 0), fp); em_pe(d, (0, -D), fd, z=-62.); meio = lambda q: .5 * (olho(q, 'L') + olho(q, 'R')); olho = lambda q, l: q.ponto('cabeca', G(q.olho0[l][0].mean(0), float))
a, b = meio(p), meio(d); d.base = (d.base[0], d.base[1] + G([a[0] - b[0], (a[1] - D) - b[1], a[2] - b[2]])); d.T = None; print('olhos', meio(p).round(), meio(d).round())
# a mão direita dela cobre o olho direito, em concha, sem apertar
r = olho(p, 'R'); le = np.cross(fp, G([0, 0, 1.])) * -1; up = G([0, 0, 1.])   # le: esquerda dela
import articula as AR; AR.OLHO = None; om = p.junta('braco.R'); E_ = lambda n, v: float(os.environ.get(n, v))
from i_corrige2 import mao_em, cabeca_, PALMA, POLG
sc = cabeca_(p, E_('CB', 7), E_('ZC', 1600)); mao_em(p, 'R', sc, r + fp * E_('RF', 6) + up * E_('RU', -30) - le * E_('RL', 14), un(fp - E_('NL', .46) * le), un(E_('FL', .22) * le + up - .12 * fp), cone=36, ini=(-6., 2., 0.), lim=(40, 34, 22), po=(0, 2, 2, 0), abre=4, polegar=((.75, .62, .10), (.80, .58, .16), (.86, .46, .22)), livre=lambda c, w: 1.2 * max(float((c - om) @ le) + E_('EL', 10), 0)); print('mede', AR.mede(p, 'R')); p.T = None
# a mão direita dele, no meio do caminho, mostra dois dedos no alto
c = .5 * (meio(p) + meio(d)) + G([150, 0, 72]); alcanca(d, 'R', c - G([0, 0, 84]), (.35, -.1, -1)); n = G([-.80, .60, 0]); mao(d, 'R', (.02, .05, 1), n); dedos(d, 'R', {'indicador': (6, 6, 4), 'medio': (6, 6, 4), 'anelar': (76, 92, 50), 'minimo': (78, 92, 50)}, (36, 34, 44, 0), abre=3)
f1 = G([.02, .05, 1.]); t = np.cross(f1, n); aponta_dedo(d, 'R', 'indicador', f1 + .20 * t); aponta_dedo(d, 'R', 'medio', f1 - .10 * t)
q = palpebra(d, 'L', fecha=1.)
S = cena_(W, H, (0., float(a[1] - D / 2 + 6), float(a[2]) - 158.), -90, 2, 1420, 5)
ela(S, p, ('regata', 'legging'), olhar=(36, 0)); dr(S, d)
S.pinta(luz=LZ_, amostras=16); olho_fechado(S, d, 'L', q)
cena.moldura(S.F, lados='b', amp=.035); S.salva('campo', reduz=int(1760 * ESC))
anota('campo', oe=olho(p, 'L'), od=olho(p, 'R'), me=olho(d, 'L'), md=olho(d, 'R'), mao=d.junta('medio3.R'), punho=d.junta('mao.R'), pb=p.junta('mao.R'), topop=p.ponto('cabeca', G([0, 0, 1639.])), topod=d.ponto('cabeca', G([0, 0, 1697.])))
