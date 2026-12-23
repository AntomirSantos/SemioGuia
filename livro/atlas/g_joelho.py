"""Ligamento cruzado anterior: gaveta anterior (joelho a 90 graus) e Lachman (20 graus). Joelho esquerdo visto pelo lado de dentro, ossos em transparência; a tíbia em posição normal fica como sombra."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); p = paciente(NV); pe.joelho(p); pe.esculpe(p); PE0 = p.cau[p.ix['pe.L']] - p.cab[p.ix['pe.L']]; PE0 = PE0 / np.linalg.norm(PE0); EP = (float(np.hypot(PE0[0], PE0[1])), float(PE0[2])); deitado(p, abre=.2); W, H, larg = 860, 640, 700.
if q == 'gaveta': membro(p, 'L', coxa=(.70, .02, .72), perna=(.645, -.02, -.765), pe=(EP[0], .08, EP[1])); C = (183, -138)
else: membro(p, 'L', coxa=(.985, .02, .17), perna=(.985, -.02, -.17), pe=(.40, .14, 1)); C = (78, 40)
apoia(p, 0, 0, 0); J = p.junta('perna.L'); e = np.radians(9); S = Palco(int(W * ESC), int(H * ESC), (float(J[0]) + C[0], float(J[1]), float(J[2]) + C[1]), (1, 0, 0), (0, np.sin(e), np.cos(e)), larg, 5); mm = larg / W
ele(S, p, ('short',), oculos=False, so=lambda p: (p.a0[:, 0] > 0) & (p.a0[:, 0] < 235) & (p.a0[:, 2] < 1000), mais=pe.junta(pe.detalhes(p, mm), pe.relevo_joelho(p, mm, 'L', .2))); moveis(S, maca(float(J[0]) - 900, float(J[0]) + 900, -2, larg=640, gros=84, pes=False))
M, _ = p._fk(); T = M[p.ix['perna.L']]; F = M[p.ix['coxa.L']]; fr, pra_pe = T @ G([0, -1., 0]), T @ G([0, 0, -1.]); lat = lambda o, x, y, z: p.ponto(o, G([x, y, z])); jx, jy, jz = p.cab[p.ix['perna.L']]; mos = []
fl = lambda a, b, c: {'indicador': (a, b, c), 'medio': (a + 2, b + 2, c), 'anelar': (a + 4, b + 4, c + 2), 'minimo': (a + 6, b + 6, c + 2)}
if q == 'gaveta':
    a = lat('perna.L', jx - 52, jy + 22, jz - 118); d = medico(NV); pousa(d, 'L', a, (0, -1, 0), -fr * .97 - pra_pe * .22, (-.93, .30, -.10), folga=13, flex=fl(8, 48, 34), polegar=(-10, 2, 2, 0), abre=1); mos.append((d, 'L'))
    a = lat('perna.L', jx + 58, jy + 22, jz - 118); d2 = medico(NV); pousa(d2, 'R', a, (0, 1, 0), -fr * .97 - pra_pe * .22, (-.93, -.30, -.10), folga=13, flex=fl(8, 48, 34), polegar=(-16, 0, 0, 0), abre=1); mos.append((d2, 'R'))
else:
    a = pe.na_pele(p, jx - 26, jz + 116); d = medico(NV); pousa(d, 'R', a, (0, -.34, .94), (.10, -.94, -.34), (.10, -.62, -.76), folga=19, flex=fl(14, 40, 28), polegar=(-4, 6, 6, 0), abre=1); mos.append((d, 'R'))
    a = lat('perna.L', jx + 22, jy + 60, jz - 92); d2 = medico(NV); pousa(d2, 'L', a, (0, .60, -.80), (-.10, -.80, -.60), (-.12, -.62, -.78), folga=17, flex=fl(30, 40, 24), polegar=(-10, 4, 4, 55), abre=1); mos.append((d2, 'L'))
[so_antebraco(S, d, l, .02) for d, l in mos]; S.pinta(luz=LZ_, amostras=16); lv, A = pe.livre_de(S); lv &= A[..., 2] < 900; G_ = 14.
pe.por_dentro(S, pe.ossos_pose(p, 'L', ('tibia',)), alfa=.20, livre=lv, linha=.5); pe.por_dentro(S, pe.ossos_pose(p, 'L', ('femur', 'patela', 'tibia'), gaveta=G_), alfa=.50, livre=lv); cena.moldura(S.F, lados='ed', amp=.03); S.salva('joelho-' + q, reduz=int(W * ESC))
anota('joelho-' + q, joe=J, tub=pe.na_pele(p, jx, jz - 45), frente=pe.na_pele(p, jx, jz - 45) + fr * 60, quadril=p.junta('coxa.L'), tor=p.junta('pe.L'), pat=pe.na_pele(p, jx, jz + 16))
