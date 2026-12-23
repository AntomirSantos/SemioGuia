"""Abdome: formas (97), Cullen e Grey-Turner (98), veias que desviam (99). uso: i_abdome.py s97a … s97e | s98a | s98b | s99a | s99b | s99c"""
import os, sys
if len(sys.argv) > 1 and sys.argv[1][:3] == 's99': os.environ.setdefault('NV', '3')
from i_resp import *
from barriga import barriga, arroxeado, sem_bracos, esfera
import veias
from tronco import ach as ach_
from cena import *
un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q']))
FI = int(os.environ.get('FINO', 2))
from i_prec_cam import de_cima
FI_ = 1


def s97(q):
    p = paciente(NV); tipo = dict(a='plano', b='globoso', c='escavado', d='batraquio', e='avental')[q]
    if tipo == 'escavado': seca_peito(p); [setattr(p, 'v0', p.v0)]; afina(p, {'coxa': .84, 'perna': .84, 'braco': .84})
    barriga(p, tipo, 1.75 if q == 'd' else 1.); p.cos_ = 912. if q == 'e' else 925.
    if q == 'e':
        de_pe(p, .12); [membro(p, l, braco=G([s * .30, .80, -1.]), antebraco=G([s * .20, .45, -1.])) for l, s in (('L', 1), ('R', -1))]; S = cena_(500, 1000, (0, -60, 935), 90, 0, 500); ele(S, p, ('short',), oculos=False)
    else:
        deita(p, 3)
        for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(-.55, s * 1., .12), antebraco=(-.75, -s * .75, .25)); mao(p, l, (-.2, -s * 1, .1), (.3, 0, 1)); dedos(p, l, 20, (8, 8, 8, 0))
        c = p.ponto('lombar', G([0, 0, 965.]))
        S = de_cima(580, 1000, (c[0] + 0, 0, 900), 580, 0) if q == 'd' else cena_(1000, 600, (c[0], 0, 900), 0, -.6, 1000); ele(S, p, ('short',), oculos=False)
        moveis(S, [('colchao', maca(c[0] - 900, c[0] + 900, 797, larg=640, gros=70)[0][1])] if False else maca(c[0] - 900, c[0] + 900, 797, larg=640, gros=70)[:1])
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='cb' if q in 'de' else 'ed', amp=.03); S.salva('i97' + q, reduz=int(S.W0 * ESC) if hasattr(S, 'W0') else int(dict(d=580, e=500).get(q, 1000) * ESC)); u = p.ponto('lombar', G([0, -125, 1018.])); anota('i97' + q, umb=u)


def s98(q):
    p = paciente(3); barriga(p, 'plano'); p.cos_ = 925.; de_pe(p, .14); [membro(p, l, braco=G([s * .55, .62, -1.]), antebraco=G([s * .35, .30, -1.])) for l, s in (('L', 1), ('R', -1))]
    if q == 'a': S = cena_(760, 760, (0, -60, 1040), 0, 0, 430); f = arroxeado(lambda A: np.exp(-((np.hypot(A[:, 0], (A[:, 2] - 1016) * .92) / 58.) ** 3.2)) * (A[:, 1] < 0))
    else: S = cena_(760, 760, (20, -40, 1040), 68, 0, 430); f = arroxeado(lambda A: np.exp(-(np.abs((A[:, 1] - 2) / 62.) ** 3 + np.abs((A[:, 2] - 1018 - .15 * A[:, 1]) / 66.) ** 3)) * (A[:, 0] > 60))
    ele(S, p, ('short',), oculos=False); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), f); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i98' + q, reduz=int(760 * ESC)); anota('i98' + q, umb=(0, -125, 1018) if q == 'a' else p.ponto('lombar', G([0, -125, 1018.])))


def s99(q):
    p = paciente(3); p.cos_ = 912.; U = (0, -122, 1018); L = []; ang = lambda g, r, r0=9.: [(np.sin(np.radians(g)) * k, -130, 1018 + np.cos(np.radians(g)) * k) for k in np.linspace(r0, r, 5)]
    if q == 'a':
        barriga(p, 'globoso', .42); L = [(ang(g, r), k) for g, r, k in ((-9, 236, 1.2), (14, 214, 1.1), (-38, 232, 1.15), (40, 226, 1.2), (-66, 150, 1.), (68, 142, 1.), (-102, 104, .95), (106, 108, .95), (-142, 92, .9), (146, 88, .9), (180, 82, .85))]
    if q == 'b':
        for s in (-1, 1): L += [([(s * 66, -110, 905), (s * 74, -128, 960), (s * 70, -132, 1030), (s * 84, -135, 1100), (s * 92, -138, 1170), (s * 106, -120, 1244)], 1.25), ([(s * 98, -100, 912), (s * 118, -96, 970), (s * 126, -78, 1040), (s * 134, -72, 1110), (s * 146, -66, 1180), (s * 150, -60, 1240)], 1.2), ([(s * 34, -128, 912), (s * 30, -132, 970), (s * 44, -132, 1040), (s * 40, -138, 1110)], .95), ([(s * 74, -128, 960), (s * 100, -112, 990), (s * 122, -88, 1010)], .8), ([(s * 84, -135, 1100), (s * 110, -108, 1130), (s * 142, -66, 1160)], .8)]
    if q == 'c':
        for s in (-1, 1): L += [([(s * 30, -96, 1386), (s * 52, -96, 1350), (s * 74, -104, 1310), (s * 80, -128, 1262), (s * 66, -138, 1210)], 1.2), ([(s * 118, -70, 1372), (s * 112, -92, 1330), (s * 122, -100, 1280), (s * 128, -96, 1226), (s * 116, -110, 1180)], 1.1), ([(s * 74, -104, 1310), (s * 104, -98, 1322), (s * 150, -62, 1340), (s * 176, -40, 1330)], 1.), ([(s * 24, -110, 1330), (s * 30, -130, 1280), (s * 22, -138, 1226), (s * 30, -138, 1180)], 1.), ([(s * 46, -64, 1448), (s * 48, -60, 1424), (s * 42, -70, 1396)], 1.4)]
        a = p.a0; t = sem_bracos(p); k = np.exp(-((a[:, 2] - 1424) / 34.) ** 4) * t; p.v0 = (p.v0 + np.stack([a[:, 0] * .16 * k, (a[:, 1] - 10) * .13 * k, 0 * k], 1)).astype(np.float32)
    if q == 'c':
        for l, s in (('L', 1), ('R', -1)):
            o, c_ = p.cab[p.ix['braco.' + l]], p.cau[p.ix['braco.' + l]]; w_ = lambda t, dx, dy: tuple(o + (c_ - o) * t + G([s * dx, dy, 0])); L += [([w_(.18, -6, -60), w_(.42, -8, -58), w_(.68, -10, -52), w_(.95, -12, -46)], 1.05), ([w_(.40, 14, -52), w_(.62, 18, -46), w_(.90, 16, -40)], .85)]
    de_pe(p, .14); f = veias.salta(p, L, alto=2.8, meia=3.5, tort=5.2, onda=52., sem=4, forca=.62, cor='#5F7DA3', liso=21); ex = []
    if q == 'c':
        W_ = p.pele()[0]
        for l, s in (('L', 1), ('R', -1)): a = p.a0
    [membro(p, l, braco=G([s * .34, .10, -1.]), antebraco=G([s * .16, -.10, -1.])) for l, s in (('L', 1), ('R', -1))]; S = cena_(700, 900, (0, -60, 1155 if q != 'c' else 1190), 0, 0, 470); ele(S, p, ('short',), oculos=False); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), f); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i99' + q, reduz=int(700 * ESC)); anota('i99' + q, umb=(0, -125, 1018), epi=(0, -140, 1190), cla=(80, -60, 1345))


def s95(q=''):
    """abertura da parte: a parede do abdome aberta como uma janela, do diafragma à bacia"""
    from tronco import Tronco, FIGADO, ESTOMAGO, BACO, COLON, DELGADO, RETO, APENDICE, BEXIGA, VESICULA, Camada, malha; import cv2
    t = Tronco(int(900 * ESC * FI), int(900 * ESC * FI), (0, -100, 1012), 452); t.pele(z0=806, z1=1242, corte_braco=1180, bracos=False); c = Camada()
    for k in DELGADO + COLON + RETO + FIGADO + ESTOMAGO + BACO + BEXIGA + ['FJ3131']: c.junta(k, *malha(k), 3)
    Z, N, I = t.vi.raios(c.fecha()); m = ((I >= 0) & (t.zz < 1176) & (t.zz > 812)).astype(np.uint8); k = int(26 / t.mm) | 1; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))); J = P.sobe(P.borra(m.astype(np.float32), 5 / t.mm) + (t.r1 - .5) * .06, .30, .52).astype(np.float32); t.janela(J); t.orgaos([(['FJ3131'], 'musculo')], some=J, extra=.30, lobos=False)
    t.orgaos([(FIGADO, 'figado'), (ESTOMAGO, 'viscera'), (BACO, 'veia'), (COLON, 'intestino'), (DELGADO, 'delgado'), (RETO, 'intestino'), (APENDICE, 'intestino'), (BEXIGA, 'gordura'), (VESICULA, 'vesicula')], some=J, extra=.20, lobos=False, quina=.55, linha=.95)
    # beirada da parede: gordura e sombra para dentro, dando espessura à janela
    H, W = J.shape; b = P.borra(J, 3.2 / t.mm); borda_ = np.clip(1 - np.abs(b - .5) * 2.6, 0, 1) * (J < .5); t.F.img = t.F.img * (1 - (borda_ * .75)[..., None]) + P.hexa('#F3D79A') * (borda_ * .75)[..., None]; som = np.roll(np.roll(1 - J, int(5 / t.mm), 0), int(3 / t.mm), 1); som = P.borra(som.astype(np.float32), 5 / t.mm) * J * .42; t.F.img = t.F.img * (1 - som[..., None] * (1 - P.hexa('#6B3A2E')))
    t.fim('../pl/i95.png', int(900 * ESC))


def bolha_ar(S, c, a, b, forca=.8, cor='#FFFDF4', anel='#8FB3BE'):
    """bolha de ar dentro de um órgão: miolo claro, anel fino e um brilho"""
    X, Y = S.xx, S.zz; r = np.hypot((X - c[0]) / a, (Y - c[1]) / b); m = P.sobe(1 - r, -.02, .05); q = (m * forca * (.72 + .28 * P.sobe(r, .2, 1)))[..., None]; S.F.img = S.F.img * (1 - q) + P.hexa(cor) * q; e = (np.exp(-((r - 1) / .035) ** 2) * .85)[..., None]; S.F.img = S.F.img * (1 - e * (1 - P.hexa(anel))); g = (np.exp(-(((X - c[0] + a * .42) / (a * .20)) ** 2 + ((Y - c[1] - b * .42) / (b * .13)) ** 2)) * .9)[..., None]; S.F.img = S.F.img * (1 - g) + g


def s103(q):
    from tronco import Tronco, FIGADO, ESTOMAGO, BACO, Camada, malha
    t = Tronco(int(760 * ESC * FI), int(720 * ESC * FI), (14, -100, 1118), 378); t.pele(z0=952, z1=1290, corte_braco=1170, bracos=False); sf = (P.sobe(1278 - t.zz - 10 * t.ch, 0, 8) * P.sobe(t.zz - 962 - 10 * t.ch, 0, 8)).astype(np.float32)
    t.orgaos([(FIGADO, 'figado')], alfa=.55, some=sf, extra=.16, lobos=False); t.orgaos([(ESTOMAGO, 'viscera')], alfa=.90, some=sf, extra=.10, lobos=False); bolha_ar(t, (66, 1126), 33, 25, .86)
    if q == 'a': t.orgaos([(BACO, 'veia')], alfa=.62, some=sf, extra=.12, lobos=False)
    else:
        u, f = esfera(5); e = u * G([37, 30, 71.]); en = np.exp(-(((u[:, 2] + .30) / .13) ** 2)) * P.sobe(-u[:, 0], .3, .95); en2 = np.exp(-(((u[:, 2] + .02) / .10) ** 2)) * P.sobe(-u[:, 0], .4, .95); e[:, 0] += 9 * en + 5 * en2; e[:, 0] += 13 * u[:, 2] ** 2; e = e @ rot((0, 1, 0), 21).T + G([86, -150, 1070.]); pe.por_dentro(t, [('baco', e, f)], 'veia', .95, sf, linha=1.)
    lu = Camada().junta('d', *malha('FJ3131'), 0).fecha(); Zl, _, _ = t.vi.raios(lu); t.ossos(costelas(11) + list(NC) + ach_('xiphoid') + ['FJ3178'], alfa=.44, some=sf, atras=np.fmax(np.nan_to_num(Zl, nan=-40.), -40.), linha=.75, lapis=.12); t.fim(f'../pl/i103{q}.png', int(760 * ESC)); anota('i103' + q, bolha=(66, -100, 1126), baco=(100, -100, 1080) if q == 'a' else (96, -100, 1064), fig=(-70, -100, 1130), est=(10, -100, 1070), reb=(72, -100, 1052))


def s102(q=''):
    """piparote: a mão do auxiliar na linha do meio, a mão aberta num flanco e o peteleco no outro"""
    p, d, a = paciente(NV), medico(NV), mulher(NV); barriga(p, 'globoso', .80); barriga(p, 'batraquio', .35); p.cos_ = 925.; deita(p, 3)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.40, s * 1., -.05), antebraco=(.75, s * .75, -.02)); mao(p, l, (.8, s * .4, -.05), (0, 0, -1)); dedos(p, l, 16, (8, 8, 8, 0))
    U = p.ponto('lombar', G([0, -215, 1035.])); S = de_cima(1000, 800, (U[0] - 44, 0, 960), 776, 4.); v, f = p.pele(); n = gente.normais(v.astype(np.float64), f)

    tr = p.wp[:, 0] * 0 + sem_bracos(p)

    def acha(x0, alvo, r=40.): k = (np.abs(v[:, 0] - x0) < 22) & (tr > .9); c_ = np.where(k)[0]; j = c_[(n[c_] @ un(alvo)).argmax()]; m = (np.linalg.norm(v - v[j], axis=1) < r) & (tr > .9); q_ = n[m].mean(0); return v[j].astype(float), un(q_)
    esq, ne = acha(U[0] - 74, (0, .66, .75)); dirr, nd = acha(U[0] + 26, (0, -.80, .60)); meio, nm = acha(U[0] + 58, (0, 0, 1)); meio[1] = 0; print('pontos', esq.round(), ne.round(2), dirr.round(), nd.round(2), meio.round())
    pousa(d, 'L', esq, ne, un((.56, .70, -.42)), un((.10, .97, -.16)), folga=16, flex=(4, 7, 6), polegar=(4, 6, 6, -8), abre=6, braco=un((.10, .97, -.16)))
    d2 = medico(NV); pousa(d2, 'R', dirr, un((0, -.62, .78)), un((-.12, .90, -.34)), un((-.10, .95, -.22)), folga=4, flex={'indicador': (36, 46, 22), 'medio': (2, 6, 5), 'anelar': (42, 52, 26), 'minimo': (48, 56, 28)}, polegar=(10, 10, 14, 2), abre=2, ponta=True, braco=un((-.10, .95, -.22))); d2.base = (d2.base[0], d2.base[1] + dirr + nd * 5 - d2.junta('medio3.R', True)); d2.T = None
    # auxiliar: mão de lado, a borda do dedo mínimo encostada na linha do meio
    ant = un((-.90, -.38, -.22)); membro(a, 'R', braco=ant, antebraco=ant); mao(a, 'R', (-1, 0, -.02), (0, -1, .06), divide=.2); dedos(a, 'R', {k_: (3, 5, 4) for k_ in ('indicador', 'medio', 'anelar', 'minimo')}, (6, 6, 6, -4), abre=0)
    w0, t0 = a.junta('mao.R'), a.junta('medio3.R', True); R_ = rot((0, 0, 1), np.degrees(np.arctan2(t0[1] - w0[1], -(t0[0] - w0[0])))); a.base = (R_ @ a.base[0], R_ @ a.base[1]); a.T = None
    for _ in range(4): w = a.pele()[0]; m = (np.isin(a.wi[:, 0], [a.ix[k_] for k_ in a.ix if k_ in ('mao.R', 'minimo1.R', 'minimo2.R', 'minimo3.R')])); q_ = w[m]; b_ = q_[q_[:, 2] < q_[:, 2].min() + 9]; a.base = (a.base[0], a.base[1] + (meio + G([-10, 0, -3.]) - G([.5 * (q_[:, 0].min() + q_[:, 0].max()), b_[:, 1].mean(), q_[:, 2].min()]))); a.T = None
    ele(S, p, ('short',), oculos=True); ela(S, a, (), cabelo=None, so=so_braco('R', -.2)); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-900, 900, 797, larg=640, gros=70)[:1]); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i102', reduz=int(1000 * ESC)); anota('i102', esq=esq, dir=dirr, meio=meio, aux=a.junta('medio3.R', True))


def s101(q):
    """pessoinha inteira, para dizer como está deitado (a: de costas; b: de lado)"""
    p = paciente(NV); p.cos_ = 930.; barriga(p, 'globoso', .62)
    if q == 'a': deita(p, 3)
    else:
        deita(p, 0, -84); membro(p, 'R', braco=(-.42, -.90, -.02), antebraco=(-.90, -.30, .06)); membro(p, 'L', braco=(.80, -.42, .10), antebraco=(.62, -.70, -.32)); mao(p, 'L', (.6, -.75, -.2), (.1, .2, -1)); dedos(p, 'L', 14, (8, 8, 8, 0)); membro(p, 'R', coxa=(.96, -.24, 0), perna=(.92, .36, 0), pe=(.4, -.9, -.1)); membro(p, 'L', coxa=(.90, -.42, -.03), perna=(.88, .46, -.06), pe=(.45, -.88, -.1)); poe(p, 60, 800, 20)
    S = cena_(1100, 420, (60, 0, 890), 4, 14 if q == 'a' else 20, 1960); ele(S, p, ('calca',), oculos=True); moveis(S, leito(p, 3) if q == 'a' else maca(-930, 930, 797, larg=640, gros=96)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.03); S.salva('i101p' + q, reduz=int(1100 * ESC)); u = p.ponto('lombar', G([0, -200, 1035.])); anota('i101p' + q, cima=u + G([0, 0, 110.]), baixo=u - G([0, 0, 260.]))


if __name__ == '__main__':
    for n in sys.argv[1:]: k = n[:4] if n[:4] in globals() else n[:3]; globals()[k](n[len(k):])
