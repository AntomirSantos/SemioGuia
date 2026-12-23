"""Posturas anormais no coma: decorticação (flexão anormal) e descerebração (extensão). Vista de cima, paciente na maca."""
from elenco import *
import cena
import expressao as EX
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 1000, 460
p = (paciente if qual == 'flexao' else mulher)(NV)
linhas = [EX.palpebra(p, l) for l in 'LR']
deitado(p, bracos=False)
for l, s in (('L', 1), ('R', -1)):
    if qual == 'flexao':
        membro(p, l, braco=(1, s * .17, .06), antebraco=(-.93, -s * .36, .46)); mao(p, l, (.05, -s * .95, .05), (.95, s * .05, -.25)); dedos(p, l, {'indicador': (78, 88, 40), 'medio': (80, 90, 42), 'anelar': (82, 92, 44), 'minimo': (84, 92, 44)}, (38, 30, 30, 0))
    else:
        membro(p, l, braco=(1, s * .16, -.02), antebraco=(1, s * .13, .02)); mao(p, l, (.80, s * .55, -.05), (-.45, s * .75, -.45)); dedos(p, l, {'indicador': (30, 40, 20), 'medio': (34, 44, 22), 'anelar': (38, 48, 24), 'minimo': (42, 50, 24)}, (18, 14, 12, 0))
    membro(p, l, coxa=(1, s * .05, .01), perna=(1, s * .015, -.02), pe=(1, s * (-.10 if qual == 'flexao' else .02), .28))
apoia(p, 0, 0, 0); v, _ = p.pele(); print(v.min(0).round(), v.max(0).round())
S = Palco(W, H, (0, 0, 100), (1, 0, 0), (0, 1, 0), 1990, 5)
ele(S, p, ('camiseta', 'calca'), oculos=False) if qual == 'flexao' else ela(S, p, ('regata', 'legging'))
x0 = v[:, 0].min(); moveis(S, maca(-965, 965, -4, larg=720, pes=False)); moveis(S, travesseiro(x0 + 105, -4, 0, tam=(300, 500, 96)))
S.pinta(luz=LZ_, amostras=16); S.salva('consc-' + qual, reduz=int(W * ESC))
