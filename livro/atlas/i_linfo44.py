"""44: por que o linfonodo acima da clavícula esquerda preocupa: o ducto torácico sobe e deságua no ângulo venoso esquerdo."""
from tronco import *
from pe import _g
from poses import tubo_var
import ganglios, cena
PX = int(os.environ.get('PX', 1300)); t = Tronco(PX, PX, (12, -100, 1338), 276); t.pele(z0=1212, z1=1470, corte_braco=1180, bracos=False); zz, xx, ch = t.zz, t.xx, t.ch
P.CORES.update({'ducto': ['#FFFBE6', '#F8E9A6', '#E6CC68', '#AF9238', '#6E5A20'], 'veia_c': ['#E3EAF3', '#BFCEE1', '#92A9C6', '#5F7797', '#384A63'], 'no_mau': ['#F2B9A6', '#D9806A', '#B24B38', '#7C2C1F', '#481610'], 'no_ok': ['#E4EFD0', '#C2D8A2', '#96B371', '#637F45', '#3B4E28']})
som = (P.sobe(zz - 1216 - 9 * ch, 0, 10) * P.sobe(1462 - zz - 9 * ch, 0, 10) * P.sobe(140 - np.abs(xx - 12) - 8 * ch, 0, 10)).astype(np.float32); jan = som * (1 - P.sobe(((xx - 12) / 128.) ** 2 + ((zz - 1336) / 118.) ** 2, .82, 1.0)).astype(np.float32)
AO = ['FJ3413', 'FJ3411', 'FJ3417', 'FJ3483', 'FJ3479', 'FJ3564', 'FJ3579', 'FJ3427']; VE = ['FJ3645', 'FJ3482', 'FJ3583', 'FJ3485', 'FJ3585', 'FJ3486', 'FJ3587']
t.orgaos([(['FJ2541'], 'traqueia'), (AO, 'arteria')], .78, jan); t.orgaos([(VE, 'veia_c')], .96, jan)
import pe, trimesh
t.ossos(CLAV + ['FJ3290'], .62, jan)
du = tubo_var([(2, -140, 1214), (3, -140, 1250), (6, -140, 1292), (13, -140, 1334), (23, -140, 1362), (33, -140, 1370), (41, -140, 1361), (41, -140, 1348), (35, -140, 1340)], [2.6, 2.6, 2.6, 2.6, 2.6, 2.5, 2.4, 2.3, 2.2]); pe.por_dentro(t, [('ducto', *du)], 'ducto', .98, jan, linha=.8)
def bola(c, r, k=(1, 1, 1), sem=0, amp=0.):
    m = trimesh.creation.icosphere(4, 1.); v = m.vertices; g = 1 + amp * np.sin(4 * v[:, 0] + sem) * np.cos(5 * v[:, 1] + 2 * sem) * np.sin(4 * v[:, 2] + 1); return v * G(k, float) * r * g[:, None] + G(c, float), m.faces
pe.por_dentro(t, [(f'n{i}', *bola((x, -150, z), r, (1.25, 1, .85))) for i, (x, z, r) in enumerate(((78, 1351, 3.6), (90, 1345, 3.2), (-62, 1352, 3.4), (-76, 1347, 3.0)))], 'no_ok', .92, jan, linha=.7)
pe.por_dentro(t, [('virchow', *bola((60, -152, 1355), 10.5, (1.06, 1, .95), 1, .05))], 'no_mau', 1., jan, linha=1.)
from poses import anota
t.fim('../pl/i44.png', 900); anota('i44', virchow=(60, -100, 1355), ducto=(4, -100, 1262), angulo=(33, -100, 1341), jug=(27, -100, 1374), sub=(82, -100, 1336), clav=(104, -100, 1346), clavd=(-84, -100, 1346), traq=(1, -100, 1385), aorta=(26, -100, 1262), vcs=(-14, -100, 1290), jugd=(-26, -100, 1374))
