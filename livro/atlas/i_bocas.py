"""Rosto de boca aberta: 30 (hidratado e desidratado), 36 (cianose central e periférica). uso: i_bocas.py b30a|b30b|b36a|b36b|h36a|h36b"""
from poses import *
from boca3d import *
from expressao import *
import maos
q = sys.argv[1]


def mancha(cor, forca, regioes, tudo=False):
    def f(c, T, A, sk):
        x, zz = np.abs(A[..., 0]), A[..., 2]; m = np.zeros(x.shape, np.float32)
        for x0, z0, rx, rz, g in regioes: m = np.maximum(m, g * np.exp(-(((x - x0) / rx) ** 2 + ((zz - z0) / rz) ** 2)))
        m = m * sk * (1. if tudo else P.sobe(-A[..., 1], 38, 60)); return c * (1 - (forca * m)[..., None] * (1 - P.hexa(cor)))
    return f


def rosto(nome, W, H, cz, larg, seca=False, lingua_='lingua', mais=(), antes=None, **k):
    p = paciente(3); de_pe(p, .14)
    if antes: antes(p)
    abre(p, 15); S = cena_(W, H, (0, -60, cz), 0, 0, larg); ele(S, p, ('camiseta',), oculos=False, **k); m0 = S.cam[0]['k'].get('mais'); S.cam[0]['k']['mais'] = maos.soma(m0, pinta_mucosa(p), *[f(p) if getattr(f, 'precisa', 0) else f for f in mais]); v, f, A = lingua(p); S.objeto('lingua', [('lingua', v, f, A)], None, lingua_, corfun=pinta_lingua(seca)); S.objeto('dentes', *dentes(p), 'dente'); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva(nome, reduz=W)


def fundos(p):
    a0 = p.a0; ax, z = np.abs(a0[:, 0]), a0[:, 2]
    for s, l in ((1, 'L'), (-1, 'R')): move(p, (s * 33, 1594), (17, 8), (0, 1.6, -1.)); move(p, (s * 40, 1532), (15, 16), (0, 5., 0)); o, f = p.olho0[l]; p.olho0[l] = (o + np.float32([0, 2.0, 0]), f); palpebra(p, l, fecha=.24, sobe=0)
def _p(f): f.precisa = 1; return f


if q == 'b30a': rosto(q, 620, 690, 1530, 206, mais=(_p(brilho_labio),))
if q == 'b30b': rosto(q, 620, 690, 1530, 206, seca=True, lingua_='lingua_seca', antes=fundos, cor_labio=.38, bochecha=0., mais=(mancha('#E2CDB0', .34, [(0, 1500, 900, 900, 1)], True), mancha('#7A5A5C', .52, [(31, 1569, 16, 8.5, 1), (22, 1583, 9, 8, .6)]), mancha('#A9795A', .20, [(43, 1528, 11, 19, 1)]), rugas([[(s * 20, 1563.5), (s * 30, 1559.5), (s * 41, 1563)] for s in (1, -1)], .9, forca=.5), _p(racha_labio)))
if q == 'b36a': rosto(q, 620, 560, 1500, 168, lingua_='lingua_azul', mat_labio='labio_azul', cor_labio=.95, bochecha=0., mais=(mancha('#C9CBDC', .30, [(0, 1500, 900, 900, 1)], True),))
if q == 'b36b': rosto(q, 620, 560, 1500, 168, mais=(_p(brilho_labio),))
if q[:3] == 'h36':
    p = paciente(3); mao_solta(p, 'L', (0, 0, 1), (0, 1, 0), (0, 0, 1)); dedos(p, 'L', (2, 4, 4) if q[-1] == 'a' else (8, 14, 10), polegar=(0, 0, 0, 0) if q[-1] == 'a' else (4, 6, 8, 4), abre=6 if q[-1] == 'a' else 3); c = .5 * (p.junta('mao.L') + p.junta('medio3.L', True)); S = cena_(560, 620, c + G([4, 0, -14]), 0, 0 if q[-1] == 'a' else 16, 236); ele(S, p, (), so=so_braco('L', .55)); m0 = S.cam[0]['k'].get('mais'); m = (maos.pontas(p, '#7484BC', .66, so_unha=True), maos.pontas(p, '#A9B4D2', .34, 24)) if q[-1] == 'a' else (mancha('#F2EDE6', .55, [(0, 0, 9e3, 9e3, 1)], True), maos.pontas(p, '#7C8CBC', .74, 46), maos.pontas(p, '#6A7CB4', .36, so_unha=True)); S.cam[0]['k']['mais'] = maos.soma(m0, *m); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva(q, reduz=560)
