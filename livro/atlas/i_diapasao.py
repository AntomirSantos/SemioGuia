"""Diapasão no osso, no ar e na testa (figura 57). uso: i_diapasao.py s57a | s57b | s57c"""
import sys, os; from poses import *
import cena, orelha
from objetos import diapasao, escala
QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}; q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v); CO, ES_ = (-47.5, 1503.), .94; K = .74


def garfo(base, d, n):
    """diapasão de 512 Hz (sem pesos) com a base do cabo em 'base' e as hastes para o lado de d; n: face larga. Devolve as peças e o meio do cabo"""
    from objetos import quadro, cano, corda, cilindro
    R = quadro(d, n); a = G(base, float) + R[:, 0] * 122. * K; t = np.linspace(0, np.pi, 18); u = [a + K * R @ G([112, 12, 0])] + [a + K * R @ G([-22 - 12 * np.sin(x), 12 * np.cos(x), 0]) for x in t] + [a + K * R @ G([112, -12, 0])]
    return [('metal', cano(corda(u), 4.4 * K, n=160, lados=12)), cilindro(a - R[:, 0] * 33 * K, -R[:, 0], 82 * K, 3.8 * K, 'metal'), cilindro(a - R[:, 0] * 114 * K, -R[:, 0], 8 * K, 9 * K, 'metal')], G(base, float) + un(d) * 50. * K


MA, SG = os.environ.get('MA', 'L'), float(os.environ.get('SG', 1)); p = mulher(3); de_pe(p, .14); CAB = None if os.environ.get('CARECA') else 'preso'; eixo_ = lambda a, b, s=1: s * un(np.cross(un(a), un(b)))
if q in ('s57a', 's57b'):
    C_, L_ = ((0, 26, 1524), 240) if q == 's57a' else ((0, -66, 1424), 352); S = cena_(700, 700, C_, 90, 0, L_); p.sem_penugem = True; ela(S, p, ('camiseta',), CAB); c = S.cam[0]; c['cam'], X, FA = orelha.encaixa(p, c['cam'], 'L', centro=CO, esc=ES_); c['k']['mais'] = orelha.cor(CO, esc=ES_)
    def onde(A): y, z = A[..., 1], A[..., 2]; e = np.sqrt(((y + 36) / 25.) ** 2 + ((z - 1506) / 36.) ** 2); return (P.sobe(e, 1.02, 1.5) * np.maximum(P.sobe(y, -52, -36), P.sobe(z, 1546, 1562))).astype(np.float32)
    c['k']['couro_onde'] = onde; osso = na_pele(p, (62, -17, 1494)); d = medico(NV)
    if q == 's57a': dr_ = un((.30, .62, .72)); fg, cabo = garfo(osso + G([1., 0, 0]), dr_, (.8, -.1, -.4)); pt = un((-.06, -.76, .65)); ab = un((-.12, -.80, .50)); print(pinca(d, MA, cabo + dr_ * 8, pt, SG * dr_, aberta=.0, antebraco=ab, braco=ab, frente=(0, -1), resto=((66, 74, 40), (70, 78, 42), (72, 80, 44)), abre=0))
    else: tip = G([96., -75, 1500]); dr_ = un((-.06, .20, .97)); fg, cabo = garfo(tip - dr_ * (122 + 112) * K, dr_, (.95, 0, .1)); pt = un((-.10, .96, -.20)); ab = un((-.12, .94, .12)); print(pinca(d, 'L', cabo, pt, dr_, aberta=.0, antebraco=ab, braco=ab, frente=(0, 1)))
    moveis(S, fg); so_antebraco(S, d, MA if q == 's57a' else 'L', .0, **QK); anota('i' + q[1:], osso=osso, hastes=cabo + dr_ * 120 * K, cabo=cabo, ouvido=G([84., -52, 1500]))
else:
    S = cena_(700, 700, (-10, -60, 1612), 0, 0, 300); ela(S, p, ('camiseta',), CAB); alvo = na_pele(p, (0, -120, 1590)); dr_ = un((.06, -.32, .95)); fg, cabo = garfo(alvo + G([0, -1, 0]), dr_, (.1, -.9, -.4)); moveis(S, fg); d = medico(NV); pt = un((.90, -.16, .10)); ab = un((.88, -.04, .42)); cabo = cabo + dr_ * 7; print(pinca(d, 'R', cabo, pt, dr_, aberta=.0, antebraco=ab, braco=ab, frente=(1, 0)))
    so_antebraco(S, d, 'R', .0, **QK); anota('i57c', testa=alvo, hastes=cabo + dr_ * 120 * K, cabo=cabo)
S.pinta(luz=LZ_, amostras=18, **({} if q == 's57c' else dict(peso=.6))); cena.moldura(S.F, lados='cbed' if q != 's57c' else 'be', amp=.03); S.salva('i' + q[1:] + os.environ.get('SUF', ''), reduz=700)
