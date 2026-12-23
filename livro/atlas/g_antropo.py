"""Antropometria: o homem encostado na régua, de perfil."""
from elenco import *
W, H = 420, 1000
p = paciente(2); de_pe(p, .12)
for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(-s * .012, .012, -1), perna=(s * .008, .03, -1), pe=(s * .16, -1, -.40)); solto(p, l, .12, .0)
chao(p); v, _ = p.pele(); topo = v[:, 2].max() + 7; tras = {}
for n, z0, z1 in (('calcanhar', 0, 90), ('panturrilha', 260, 420), ('gluteo', 780, 960), ('escapula', 1180, 1320), ('ombro', 1340, 1420)): m = (v[:, 2] > z0) & (v[:, 2] < z1) & (np.abs(v[:, 0]) < 190); i = np.nonzero(m)[0][np.argmax(v[m, 1])]; tras[n] = v[i].round(1).tolist()
par = max(q[1] for q in tras.values()); print('topo', topo, 'parede', par, tras)
S = cena_(W, H, (0, -40 + 0, 868), -90, 0, 790); ele(S, p, ('short',), oculos=True)
moveis(S, [('parede', bloco((0, par + 420, 880), (900, 836, 2300), 3)), ('aco', bloco((0, par - 6, 960), (70, 14, 1960), 4)), ('madeira', bloco((0, par - 175, topo + 13), (120, 330, 22), 6)), ('parede', bloco((0, -200, -60), (900, 2400, 118), 3))])
S.pinta(luz=LZ_, amostras=16, lado=-1); S.salva('antropo-perfil', reduz=int(W * ESC)); json.dump(dict(par=float(par), topo=float(topo), **tras), open('../pl/antropo-pontos.json', 'w'))
