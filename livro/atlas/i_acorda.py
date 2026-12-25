"""Acordar alguém por etapas (175). uso: i_acorda.py s175a | s175b | s175c | s175d"""
import os, sys
from poses import *
from elenco import *
from i_palpa import lado_direito
import cena, maos, pe, expressao as EX, boca3d as B3, articula as AR
QK = {} if os.environ.get('Q', '') == '' else dict(quadros=0); NV = int(os.environ.get('NV', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)


def s175(q):
    """o paciente recostado, de olhos fechados, visto dos pés e da esquerda dele; o médico do lado direito dele, com o rosto e o braço à vista"""
    W, H = 760, 760; p = paciente(NV); lin = {l: EX.palpebra(p, l, fecha=1., sobe=.34, dobra=9.) for l in 'LR'}; deita(p, 42); c = p.ponto('cabeca', G([0, -60, 1560.])).astype(float); d = medico(NV); k = {}
    S = cena_(W, H, (c[0] + float(os.environ.get('CX', 250)), -330, float(os.environ.get('CZ', 1290))), float(os.environ.get('AZ', 142)), float(os.environ.get('EL', 12)), float(os.environ.get('LG', 1120)))
    em_pe(d, (c[0] + 540, -640), (-.9, 1) if q != 'c' else (-.7, 1), **{'a': dict(lombar=4, torax=3, pescoco=2, cabeca=6, gira=8), 'b': dict(lombar=20, torax=10, pescoco=-6, cabeca=-4, gira=10), 'c': dict(lombar=10, torax=6, pescoco=2, cabeca=6, gira=8)}[q]); D = dir_((-.9, 1))
    for l, s in (('L', 1), ('R', -1)): braco_(d, l, D, (s * .20, .06 if q != 'b' else -.12, -1), (s * .06, -.22, -1), (0, -.2, -1), (-s * .92, .3, 0), {'indicador': (14, 20, 10), 'medio': (18, 26, 13), 'anelar': (22, 30, 15), 'minimo': (25, 32, 16)})
    if q == 'c':
        al, n = pele_perto(p, 'braco.R', p.cab[p.ix['braco.R']] + G([-30, -22, 22.]), (-.60, -.35, .72)); AR.pousa_bem(d, 'L', al, n, al - d.junta('braco.L'), folga=19, flex={'indicador': (18, 24, 12), 'medio': (20, 26, 12), 'anelar': (22, 28, 14), 'minimo': (26, 30, 16)}, polegar=(8, 10, 8, -12), abre=-2)
    AR.confere(d); AR.confere(p)
    if q == 'b': B3.abre(d, 15.); k['mais'] = B3.pinta_mucosa(d)
    ele(S, p, ('camiseta', 'calca'), oculos=False); dr(S, d, grosso=1.4, barra=640., **QK, **k)
    if q == 'b': S.objeto('dentes', *B3.dentes(d), 'dente')
    moveis(S, leito(p, 42)); S.pinta(luz=LZ_, amostras=16); [EX.olho_fechado(S, p, l, v) for l, v in lin.items()]; cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i175' + q + os.environ.get('SUF', ''), reduz=int(W * ESC)); anota('i175' + q, boca=d.ponto('cabeca', G([0, -150, 1508.])), ouvido=p.ponto('cabeca', G([-84, -40, 1560.])), ombro=p.junta('braco.R'), rosto=c)


def s175d():
    """close: a caneta atravessada no leito da unha, apertada entre o polegar e o indicador do médico"""
    from i_pes import segura_lados; from objetos import caneta
    W, H = 760, 760; p = paciente(3); s_ = 'L'; LD = os.environ.get('LD', 'L'); TX = float(os.environ.get('TX', 8)); SUF = os.environ.get('SUF', ''); a = un((1, .06, -.02)); mao_solta(p, s_, a, un((0, .12, -1)), a); dedos(p, s_, {'indicador': (-16, -8, -12), 'medio': (2, 10, 8), 'anelar': (5, 13, 9), 'minimo': (4, 14, 9)}, (6, 6, 6, -6), abre=-4); q = maos.quadros(p)[s_]['indicador'][2]; nu = q['h'] + q['e'] * q['fim'] * float(os.environ.get('UN', .62)); sup = na_pele(p, nu + q['N'] * 20) if False else None
    un_, N = pele_perto(p, 'indicador3.' + s_, nu + q['N'] * 8, q['N']); po, _ = pele_perto(p, 'indicador3.' + s_, nu - q['N'] * 8, -q['N']); e = un(p.junta('indicador3.' + s_, True) - p.junta('indicador3.' + s_)); tr = un(np.cross(N, e)); tr = un(tr + .16 * e); tr = tr if tr[1] < 0 else -tr; c = un_ + N * 4.3; can = caneta(c - tr * 54, c + tr * 52, 'azul_c')
    d = medico(3); ab = un((-1, .18, -.30)); print('unha', un_.round(1), N.round(2), segura_lados(d, LD, c + N * 4.4 - tr * TX, po - tr * TX * .6, un((-1, float(os.environ.get('EY', 0)), -.05)), un((.0, 1 if LD == 'R' else -1, float(os.environ.get('DZ', .10)))), ab, flex=(40, 60, 21), resto=((48, 60, 28), (52, 64, 30), (56, 66, 32))))
    print({x: round(float(y), 1) for x, y in AR.mede(d, LD).items()}); AR.confere(d); AR.confere(p)
    un0 = p.a0[np.argmin(np.linalg.norm(p.pele()[0] - un_, axis=1))]
    def palido(C, T, A, sk): m = (np.exp(-(np.linalg.norm(A - un0, axis=-1) / 7.5) ** 2) * .62)[..., None]; return C * (1 - m) + P.hexa('#FFF6EE') * m
    S = cena_(W, H, un_ + G([float(os.environ.get('CX', -42)), 0, -4.]), float(os.environ.get('AZ', 14)), float(os.environ.get('EL', 50)), float(os.environ.get('LG', 300))); ele(S, p, (), so=so_braco(s_, .0), cabelo=False, oculos=False, mais=palido); so_antebraco(S, d, LD, .0, **QK); moveis(S, can); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cbed', amp=.025); S.salva('i175d' + SUF, reduz=int(W * ESC)); anota('i175d', unha=un_, caneta=c + tr * 44, polpa=po)


for _q in 'abc': globals()['s175' + _q] = (lambda q: lambda: s175(q))(_q)
if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
