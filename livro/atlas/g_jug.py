"""Pulso venoso jugular: tronco a 30 graus, cabeça um pouco para a esquerda, coluna de sangue vista pela pele do pescoço direito."""
from elenco import *
import cena, pe, pescoco
from gente import bloco
NV = int(os.environ.get('NV', 3)); W, H = 1000, 770; ANG = float(os.environ.get('ANG', 30)); L = 500.; p = paciente(NV)
a = np.radians(ANG); up = G([-np.cos(a), 0, np.sin(a)]); left = G([0, 1., 0]); back = np.cross(up, left); corpo_em(p, np.stack([left, back, up], 1))
for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=-.98 * up + .20 * s * left + .10 * back, antebraco=-up + .05 * s * left); mao(p, l, -up, -s * left)
p.dobra('pescoco', ('x', 6)); p.dobra('cabeca', ('x', 4), ('z', float(os.environ.get('GZ', 18))))
al = pescoco.Alinha(p); q = pescoco.pecas(al); ang_ = al.pose(G([[0, -186., 1286.]]))[0]; print('angulo', ang_.round(1), 'junta', q['manu'][0][:, 2].min())
S = Palco(int(W * ESC), int(H * ESC), (float(ang_[0]) - 112., 0., float(ang_[2]) + 40.), (1, 0, 0), (0, 0, 1), L, 5)
R = np.stack([up, left, np.cross(up, left)], 1); c = p.ponto('torax2', G([0, 100, 1250.])); costas = lambda z, y: p.ponto('torax', G([0., y, z]))
sup = costas(1100, 80); cab = p.ponto('cabeca', G([0., 40., 1560.])); d0 = float((cab - sup) @ back); t0 = float((cab - sup) @ up); trav = travesseiro(0, 0, 0, tam=(300, 470, 120), R=R)[0]
moveis(S, [('colchao', bloco(sup + up * 60 + back * 52, (1000, 640, 100), 26, R=R, n=7)), (trav[0], (trav[1][0] - G([0, 0, 48.]) + sup + up * (t0 + 18) + back * (-34), trav[1][1]))]); print('folga da cabeca', round(d0, 1), round(t0, 1))
ele(S, p, ('calca',), oculos=False, olhar=(-24, 0)); S.pinta(luz=LZ_, amostras=16)
i0 = pe.livre_de(S, 0)[0] if False else None; topo = float(ang_[2]) + 20.; lin = S.vi.pixel(G([[0, 0, topo]]))[0, 1]; yy = np.mgrid[0:S.H, 0:S.W][0]
pe.por_dentro(S, [(n, *q[n]) for n in ('manu', 'corpo', 'clav')], 'osso', .42)
pe.por_dentro(S, [('mus', *q['mus'])], 'musculo', .30)
pe.por_dentro(S, [('atrio', *q['atrio'])], 'coracao', .60)
pe.por_dentro(S, [(n, *q[n]) for n in ('vcs', 'bra')], 'veia', .72)
pe.por_dentro(S, [('jug', *q['jug'])], 'veia', .96, onde=(yy >= lin).astype(np.float32)); pe.por_dentro(S, [('jug', *q['jug'])], 'veia', .22, onde=(yy < lin).astype(np.float32), linha=.5)
cena.moldura(S.F, lados='bde', amp=.03); S.salva('jug', reduz=int(W * ESC))
def no_alto(k):   # ponto da veia na altura do topo da coluna
    v = q['jug'][0]; m = np.abs(v[:, 2] - topo) < 3; return v[m].mean(0)
anota('jug', ang=ang_, topo=no_alto('jug'), atrio=q['atrio'][0].mean(0), clav=q['clav'][0].mean(0), mus=q['mus'][0][np.abs(q['mus'][0][:, 0] - np.median(q['mus'][0][:, 0])) < 12].mean(0), vcs=q['vcs'][0].mean(0), manu=q['manu'][0].mean(0), corpo=q['corpo'][0].mean(0), mand=p.ponto('cabeca', G([-50., -40., 1478.])))
