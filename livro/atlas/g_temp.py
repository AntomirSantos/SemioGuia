"""Temperatura: o paciente com o termômetro na axila; os outros lugares vão numerados."""
from elenco import *
P.CORES.update({'plastico': ['#FFFFFF', '#F1F4F5', '#D6DEE1', '#A3B0B5', '#6F7D83'], 'visor': ['#BFE0E6', '#8FC3CD', '#5C9AA7', '#386E7A', '#1F4650']})
p = paciente(3); de_pe(p, .10); membro(p, 'R', braco=(-.09, .02, -1), antebraco=(.30, -.60, -.75)); chao(p)
S = cena_(640, 700, (4, -20, 1395), -24, 4, 640); ele(S, p, ('short',))
ax = G([-150., -62., 1236.]); d = G([.10, -.80, -.62]); d /= np.linalg.norm(d); u = np.cross(d, [1., 0, 0]); u /= np.linalg.norm(u); R = np.stack([np.cross(u, d), d, u], 1)   # colunas: largura, comprimento, altura
corpo = lambda a, b, l, h: bloco(ax + d * (a + b) / 2, (l, b - a, h), 4.5, R=R, n=6)
moveis(S, [('aco', cano([ax - d * 28, ax + d * 4], 3.4, n=12)), ('plastico', corpo(0, 104, 17, 10)), ('visor', bloco(ax + d * 58 + R[:, 2] * 4.4, (10.5, 27, 3.4), 1.5, R=R, n=5)), ('verdinho', bloco(ax + d * 88 + R[:, 2] * 4.4, (9, 10, 4), 1.9, R=R, n=5))])
corte = np.linspace(0, 1, S.H)[:, None] * np.ones((1, S.W)); ch = .3 * cena.cerdas(S.H, S.W, 7 * S.e, 16, 31) + .7 * cena.cerdas(S.H, S.W, 26 * S.e, 5, 32)
S.pinta(luz=LZ_, amostras=16, some=P.sobe(.965 - corte - .035 * ch, 0, .02).astype(np.float32)); S.salva('temperatura', reduz=int(640 * ESC)); anota('temperatura', axila=ax + d * 50, ponta=ax + d * 104)
