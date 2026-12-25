"""Três tórax da criança (só ossos e coração): recém-nascido, lactente e escolar, com o ictus em cada idade (212). uso: i_torax_cr.py s212a|b|c"""
import sys, os
import tronco as TR
from tronco import *
from poses import anota
Q = sys.argv[1][-1]
# forma do tórax: no recém-nascido as costelas são quase deitadas e a caixa é redonda; vai ficando como a do adulto
F = {'a': (.62, 1.06), 'b': (.34, 1.03), 'c': (.0, 1.0)}[Q]; m0 = TR.malha
def forma(v):
    v = np.array(v, float); y = np.clip(v[:, 1], -190, 20); k = F[0]; v[:, 2] += k * .42 * (-(y + 40.)) * np.clip((1310 - v[:, 2]) / 120., 0, 1.); v[:, 0] *= F[1]; return v
# coração: ponta para o lado e para cima no recém-nascido
AP0 = {'a': (85., 1236.), 'b': (76., 1201.), 'c': (63., 1167.)}[Q]; _p = forma([[AP0[0], -150., AP0[1]]])[0]; APEX = (_p[0], _p[2]); GR = {'a': 1.0, 'b': 1.0, 'c': 1.}[Q]


def main():
    W, H = 760, 820; t = Tronco(W, H, (0, -100, 1216), 372); base = G([18., -120., 1262.]); ap0 = G([66., -150., 1182.])
    an = np.radians({'a': 9., 'b': 5., 'c': 0.}[Q]); c_, s_ = np.cos(an), np.sin(an)
    def g0(v): d = np.array(v, float) - base; return np.stack([d[:, 0] * c_ - d[:, 2] * s_, d[:, 1], d[:, 0] * s_ + d[:, 2] * c_], 1) * GR + base
    de = G([APEX[0], 0, APEX[1]]) - g0([ap0])[0]; de[1] = 0.
    ax = (ap0 - base); ax[1] = 0
    def cora(k, v): w = ((np.array(v, float) - base) @ ax) / (ax @ ax); w = np.clip(w * .88 + .12, 0, 1.1)[:, None]; return g0(v) + de * w
    TR.malha = lambda k: (forma(m0(k)[0]), m0(k)[1])
    cost = costelas(12); t.ossos(VERT, alfa=.8, clarear=.35); t.ossos(ESCAP, alfa=.62, clarear=.30)
    Z, N, I = t.coracao(deforma=cora, cisco=300, vasos=False)[:3]; al = 1 - t.transparencia(I, .60, limite=1300, largo=150); t.ossos(cost + ESTERNO + CLAV + sorted(NC), alfa=al)
    t.fim(PL_ + 'i212%s.png' % Q, W); anota('i212' + Q, ictus=G([APEX[0], -150., APEX[1]]), linha0=G([76. * F[1], -150., 1320.]), linha1=G([76. * F[1], -150., 1100.]))


PL_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../pl/')
main()
