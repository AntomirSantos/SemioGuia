"""Ficha do médico: jaleco branco aberto sobre o pijama azul e estetoscópio no pescoço. Uso: f_medico.py corpo|busto|lado|costas"""
from elenco import *
qual = sys.argv[1] if len(sys.argv) > 1 else 'corpo'; NV = int(os.environ.get('NV', 3)); d = medico(NV); d.folga = 130; em_pe(d, (0, 0), (0, -1), cabeca=1)
for l, s in (('L', 1), ('R', -1)): membro(d, l, braco=(s * .25, .06, -1), antebraco=(s * .13, -.22, -1)); mao(d, l, (s * .05, -.14, -1), (-s * .90, .35, 0)); dedos(d, l, {'indicador': (16, 24, 12), 'medio': (22, 30, 15), 'anelar': (27, 35, 18), 'minimo': (30, 38, 20)}, (12, 10, 8, 0))
W, H, c, az, larg = dict(corpo=(620, 1240, (0, 0, 862.), -18, 900), busto=(1000, 900, (0, 0, 1395.), -28, 760), lado=(620, 1240, (0, 0, 862.), 80, 900), costas=(620, 1240, (0, 0, 862.), 168, 900))[qual]
S = cena_(W, H, c, az, 3, larg, 5); dr(S, d)
if qual != 'busto': moveis(S, sapatos(d))
S.pinta(luz=LZ_, amostras=16)
if qual == 'busto': cena.moldura(S.F, lados='b', amp=.035)
S.salva('medico-' + qual, reduz=int(W * ESC))
