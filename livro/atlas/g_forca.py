"""Manobras de força: braços estendidos à frente (um cai e a palma vira) e Mingazzini (coxas e joelhos dobrados no ar)."""
from elenco import *
import cena
import expressao as EX
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3)); p = mulher(NV)
if qual == 'bracos':
    W, H = 900, 840; [EX.palpebra(p, l) for l in 'LR']; de_pe(p, .14)
    membro(p, 'L', braco=(.06, -1, .02), antebraco=(-.02, -1, .03)); mao(p, 'L', (-.02, -1, -.13), (.05, -.13, 1)); dedos(p, 'L', 4, (4, 4, 4, 0), abre=1)
    membro(p, 'R', braco=(-.06, -1, -.42), antebraco=(.10, -1, -.55)); mao(p, 'R', (.12, -1, -.62), (.80, .42, -.42)); dedos(p, 'R', {'indicador': (10, 16, 8), 'medio': (13, 20, 10), 'anelar': (16, 24, 12), 'minimo': (18, 26, 12)}, (6, 6, 6, 0), abre=4)
    S = cena_(W, H, (-10, -285, 1240), -62, 6, 960); ela(S, p, ('regata', 'legging')); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05); S.salva('forca-bracos', reduz=int(W * ESC))
    anota('forca-bracos', maoL=p.junta('medio3.L', True), maoR=p.junta('medio3.R', True), punL=p.junta('mao.L'), punR=p.junta('mao.R'), ombL=p.junta('braco.L'), ombR=p.junta('braco.R'))
else:
    W, H = 900, 640; deitado(p, abre=.20); [dedos(p, l, 9, (6, 6, 6, 0), abre=3 if l == 'R' else 1) for l in 'LR']
    membro(p, 'L', coxa=(.04, .06, 1), perna=(1, .02, .02), pe=(.34, .06, 1)); membro(p, 'R', coxa=(.56, -.08, .82), perna=(.90, -.03, -.42), pe=(.86, -.10, .52))
    apoia(p, 0, 0, 0); v, _ = p.pele(); x0, x1 = v[:, 0].min(), v[:, 0].max(); print('x', x0, x1, 'z', v[:, 2].max()); e = np.radians(9); S = Palco(W, H, (float(x0 + x1) / 2 + 10, 0, 232), (1, 0, 0), (0, np.sin(e), np.cos(e)), float(x1 - x0) * 1.10, 5)
    ela(S, p, ('regata', 'legging')); moveis(S, maca(x0 - 40, x1 + 40, -3, larg=640, gros=84, chao_=-560)); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05); S.salva('forca-mingazzini', reduz=int(W * ESC))
    anota('forca-mingazzini', joeL=p.junta('perna.L'), torL=p.junta('pe.L'), joeR=p.junta('perna.R'), torR=p.junta('pe.R'), pontaL=p.junta('artelhos.L', True), pontaR=p.junta('artelhos.R', True))
