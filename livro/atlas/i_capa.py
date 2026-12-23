"""Imagem 1, capa: tronco de frente com os órgãos em transparência, estetoscópio no pescoço e quatro instrumentos embaixo."""
from tronco import *
from objetos import martelo, diapasao, termometro, lanterna, escala
from instrumentos import peca_esteto
from gente import cano
from cena import Camada
import cena
PX = int(os.environ.get('PX', 1400)); t = Tronco(PX, int(PX * 1.5), (0, -100, 1236), 640); t.pele(z0=948, z1=1412, corte_braco=1180); J = t.janela_costal(); c = Camada()
for k in FIGADO + ESTOMAGO + BACO: c.junta(k, *malha(k), 4)
_, _, Iv = t.vi.raios(c.fecha()); J = np.maximum(J, P.sobe(P.borra((Iv >= 0).astype(np.float32), 2 / t.mm) + (t.r1 - .5) * .1, .2, .5)); t.janela(J); t.orgaos([(['FJ3131'], 'musculo')], some=J, extra=.2)
t.orgaos([('pulmao', 'pulmao')] + [(FIGADO, 'figado'), (ESTOMAGO, 'viscera'), (BACO, 'veia')], some=J, extra=.36); Zl = t.Zo_.copy(); fora = np.where(t.zz > 1318, np.maximum(P.sobe(1384 - t.zz - 26 * t.ch, 0, 6) * P.sobe(78 - np.abs(t.xx) - 14 * t.r2, 0, 8), J), J); Z, N, I, n = t.coracao(some=fora)
no = costelas() + list(NC) + ESTERNO; al = .52 * np.where(t.zz > 1322, P.sobe(1352 - t.zz, 0, 16), 1); t.ossos(no, alfa=al, atras=Zl, vis=J > .02, linha=.7, lapis=.14); t.ossos(CLAV)
# pele de verdade por baixo do estetoscópio
v, f = cena.casca_externa(); Zp, _, Ip = t.vi.raios(Camada().junta('pele', v, f, 0).fecha()); o = t.vi.o; Zp = np.where(Ip >= 0, Zp, -1e9)
def ysk(x, z, fora_=9.):
    q = t.vi.pixel(np.array([x, -100., z], float)); i, j = int(round(q[1])), int(round(q[0])); w = Zp[max(0, i - 3):i + 4, max(0, j - 3):j + 4]; return -float(w.max()) - fora_ if w.max() > -1e8 else -40.
s_ = np.sign((np.array([0, -1., 0]) @ o)); z0 = Zp[np.isfinite(Zp) & (Zp > -1e8)]; ref = float((np.array([0., 0, 0]) - np.asarray(t.vi.c)) @ o)      # Z mede ao longo de o a partir do centro
prof = lambda x, z: -(Zp[int(round(t.vi.pixel(np.array([x, -100., z], float))[1])), int(round(t.vi.pixel(np.array([x, -100., z], float))[0]))] - ref) if Zp[int(round(t.vi.pixel(np.array([x, -100., z], float))[1])), int(round(t.vi.pixel(np.array([x, -100., z], float))[0]))] > -1e8 else -30.
A = np.array; ap = A([80., prof(80, 1160) - 1, 1160.]); L = lambda x, z, d=10.: A([x, prof(x, z) - d, z])
tub = [A([20., 60, 1398.]), A([64., 10, 1396.]), L(74, 1366), L(92, 1330), L(118, 1270), L(132, 1205, 16), L(112, 1172, 30), ap + A([10, -17, 2.])]; esq = [A([-20., 60, 1398.]), A([-64., 10, 1396.]), L(-74, 1366), L(-88, 1330), L(-98, 1280), L(-96, 1236)]; y = L(-96, 1236)
pec = peca_esteto(ap, (0.12, -1, .05)) + [('esteto', cano(tub, 5.4, n=200)), ('esteto', cano(esq, 5.4, n=140)), ('esteto', cano([y + A([0, 0, 4.]), y + A([-9, -3, -14.]), L(-114, 1200)], 4.6, n=40)), ('esteto', cano([y + A([0, 0, 4.]), y + A([9, -3, -14.]), L(-78, 1200)], 4.6, n=40)), ('metal', cano([L(-114, 1202), L(-124, 1168), L(-120, 1128), L(-108, 1104)], 2.9, n=60)), ('metal', cano([L(-78, 1202), L(-68, 1168), L(-72, 1128), L(-84, 1104)], 2.9, n=60))]
from instrumentos import torno
for x in (-106.5, -85.5): pec.append(('esteto', torno([(1.5, 0), (5.2, 2), (5.8, 8), (3, 13)], L(x, 1106), A([.5 if x < -100 else -.5, -.2, -1.]))))
fr = (0, -1, 0); mesa_ = []; mesa_ += escala(lanterna((-232, -330, 846), (.30, 0, 1), fr), (-232, -330, 846), 1.02); mesa_ += escala(martelo((-150, -330, 846), (-.22, 0, 1), fr), (-150, -330, 846), .84); mesa_ += escala(diapasao((148, -330, 852), (.22, 0, 1), fr), (148, -330, 852), .84); mesa_ += escala(termometro((232, -330, 840), (-.30, 0, 1), fr), (232, -330, 840), 1.)
def poe(pecas, sombra=.34):
    c = Camada(); m = [a for a, _ in pecas]; [c.junta(f'{i}', *q, 0) for i, (_, q) in enumerate(pecas)]; c = c.fecha(); Z, N, I = cena.mapas(t.vi, c, 2); vis = (I >= 0) & (Z > Zp - 1.); M = P.borra(np.roll(np.roll(vis.astype(np.float32), int(7 / t.mm), 0), int(5 / t.mm), 1), 5 / t.mm) * (1 - vis) * sombra * (Zp > -1e8); t.F.img = t.F.img * (1 - M[..., None] * (1 - P.hexa('#8A5A48'))); cena.pinta(t.F, t.vi, Z, N, I, c.nomes, lambda n: m[int(n)], vis=vis, hachura=.16, lapis=.08, linha=.85, quina=.5)
poe(pec); poe(mesa_, 0.); t.fim('../pl/i1.png', int(PX))
