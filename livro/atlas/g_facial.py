"""Paralisia facial: periférica (os três andares) e central (só a boca). Lado afetado: direito do paciente (esquerda da folha)."""
from elenco import *
import cena, cv2
from expressao import *
qual = sys.argv[1]; per = qual == 'periferica'; C = (0, -60, 1566); p = paciente(3); de_pe(p, .14); lin = {}
if per: move(p, (-34, 1603), (22, 13), (0, 0, -3.6)); palpebra(p, 'R', fecha=.30, sobe=0, cai=1.5)
else: lin['R'] = palpebra(p, 'R')
lin['L'] = palpebra(p, 'L')
move(p, (30, 1508), (15, 12), (5.0, .5, 4.6)); move(p, (-28, 1508), (16, 13), (2.6, .4, -5.2)); move(p, (2, 1508), (20, 16), (2.8, 0, 0)); move(p, (40, 1540), (17, 14), (0, -2.2, 2.2)); move(p, (-38, 1530), (20, 18), (0, 1.4, -2.))
test = lambda s, x1: [[(s * 3, z - 1.5), (s * 12, z + 1), (s * 24, z + 2.6), (s * 34, z + 1.2), (s * 45, z + 1.4), (s * x1, z - 3.5)] for z in (1621, 1629.5, 1638, 1646)]
L = test(1, 56) + ([] if per else test(-1, 56)); pe = lambda s: [[(s * 50.5, 1580), (s * 57, 1583.5), (s * 63, 1588)], [(s * 51, 1577), (s * 58, 1577), (s * 65, 1577)], [(s * 50, 1574), (s * 57, 1570.5), (s * 62.5, 1565.5)]]
sulco = [[(17, 1545), (26, 1535), (34.5, 1521), (38, 1506)]]; R1 = rugas(L + pe(1) + ([] if per else pe(-1)), .95); R2 = rugas(sulco, 1.35, forca=.62)
S = cena_(560, 640, C, 0, 0, 216); ele(S, p, ('camiseta',), oculos=False, olhar=(0, -17), sobrancelha=1.5); import maos; S.cam[0]['k']['mais'] = maos.soma(R1, R2); S.pinta(luz=LZ_, amostras=16)
for l, q in lin.items(): olho_fechado(S, p, l, q)

v2 = Vista(*S.cfg, S.W, S.H); Z2, N2, I2 = v2.raios(S.cam[0]['cam']); A2 = v2.A; pele = (I2 == S.cam[0]['cam'].nomes.index('pele')) & (A2[..., 1] < -62 - 0 * A2[..., 0]) & ~((A2[..., 2] < 1492) & (A2[..., 1] > -92 - .35 * (1492 - A2[..., 2]) + .55 * np.abs(A2[..., 0]))) & (np.hypot(A2[..., 0] / 78, (A2[..., 1] + 40) / 200) < 1); veu = pele * P.sobe(-A2[..., 0], .2, 1.6) * (1. if per else P.sobe(1541 - A2[..., 2], 0, 1.5)); veu = P.borra(veu.astype(np.float32), 1.2 * S.e); S.F.img = S.F.img * (1 - (.19 * veu)[..., None] * (1 - P.hexa('#EE6A5C')))
cena.moldura(S.F, lados='b', amp=.05); S.salva('facial-' + qual, reduz=int(560 * ESC)); anota('facial-' + qual, testa=G([0, -140, 1634]), olho=G([0, -140, 1580]), boca=G([0, -140, 1508]))
