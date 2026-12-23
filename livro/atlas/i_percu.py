"""O golpe da percussão (posição aprovada pelo autor): só as duas mãos, vistas de cima; um dedo embaixo e um dedo batendo. uso: i_percu.py i2z | i90"""
from poses import *
un = lambda q: G(q, float) / np.linalg.norm(q)


def golpe(f1=(.43, .90, 0), f2=(-.74, .67, 0), SL=.44, sobe=0.):
    """mão esquerda com só o dedo médio na pele (z = 0) e mão direita batendo com o médio na segunda falange. sobe: mão que bate afastada (mm). Devolve d1, d2, alvo"""
    n = G([0, 0, 1.]); f1, f2 = un(f1), un(f2); d1, d2 = medico(NV), medico(NV); e1 = un(f1 - n * SL)
    membro(d1, 'L', braco=(0, .2, -1), antebraco=un(f1 + G([-.12, 0, 0])) - n * .50); mao(d1, 'L', e1, un(-n - f1 * SL)); dedos(d1, 'L', {'indicador': (58, 84, 40), 'medio': (0, 0, 0), 'anelar': (56, 84, 40), 'minimo': (56, 84, 40)}, (16, 26, 20, 0), abre=2); aponta_dedo(d1, 'L', 'medio', e1, 0, -8); d1.base = (d1.base[0], np.zeros(3)); d1.T = None; d1.base = (d1.base[0], n * 8.5 - d1.junta('medio3.L', True)); d1.T = None
    alvo = .30 * d1.junta('medio2.L') + .70 * d1.junta('medio3.L') + n * 8.
    membro(d2, 'R', braco=(0, .2, -1), antebraco=un(f2 + G([.10, 0, 0])) - n * .30); mao(d2, 'R', un(f2 - n * .16), un(-n - f2 * .16)); dedos(d2, 'R', {'indicador': (40, 66, 32), 'medio': (24, 44, 18), 'anelar': (56, 82, 38), 'minimo': (58, 84, 40)}, (4, 14, 10, 0), abre=2); d2.base = (d2.base[0], np.zeros(3)); d2.T = None; d2.base = (d2.base[0], alvo + n * (2 + sobe) - d2.junta('medio3.R', True)); d2.T = None; return d1, d2, alvo


def chao_pele(alvo, r=420, curva_=60.):
    """a pele do tórax por baixo: superfície lisa e pouco curva"""
    g = np.linspace(-1, 1, 61); X, Y = np.meshgrid(g * r, g * r, indexing='ij'); Z = -((Y - 40) / 330) ** 2 * curva_ - (X / r) ** 2 * 10; V = np.stack([X + alvo[0], Y + alvo[1], Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(60), np.arange(60), indexing='ij'); q = (i * 61 + j).ravel(); return V, np.vstack([np.stack([q, q + 61, q + 1], 1), np.stack([q + 1, q + 61, q + 62], 1)])


if __name__ == '__main__':
    q = sys.argv[1]; d1, d2, al = golpe(); W, H, L, dx, dy = (560, 560, 236, -10, -26) if q == 'i2z' else (1000, 760, 330, -6, -42); S = lado_direito(W, H, L, al[0] + dx, 40, 50, al[1] + dy); S.objeto('pele', [('chao', *chao_pele(al))], None, 'pele', linha=0., hachura=.06, lapis=.05)
    so_antebraco(S, d1, 'L', .35); so_antebraco(S, d2, 'R', .35); S.pinta(luz=LZ_)
    if q != 'i2z': cena.moldura(S.F, lados='cbed', amp=.025)
    S.salva(q, reduz=W); anota(q, plex=d1.junta('medio3.L', True), alvo=al, plexor=d2.junta('medio2.R'), palma=.5 * (d1.junta('indicador1.L') + d1.junta('minimo1.L')), punho=d2.junta('mao.R'), palma2=.5 * (d2.junta('indicador1.R') + d2.junta('minimo1.R')))
