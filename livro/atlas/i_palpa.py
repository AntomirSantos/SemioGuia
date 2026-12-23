"""Manobras no abdome com pessoas: Schuster (105), mãos em garra (106), psoas e obturador (111), Murphy (112), punho-percussão lombar (113). uso: i_palpa.py s105 | s105z | s106 | s111a | s111b | s112 | s113"""
import os, sys
from i_resp import *
from i_prec_cam import de_cima
from barriga import esfera, sem_bracos
from tronco import FIGADO, BACO, VESICULA, APENDICE, PELVE, RINS, ESTOMAGO, malha
from expressao import olho_fechado, rugas, move, palpebra
un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q'])); AT, EY = G([0, 70.8, 48.]), (1, .925, 1)
P.CORES['baco_r'] = ['#E9B9C4', '#C07A8E', '#934A62', '#65293F', '#3C1424']; P.CORES['psoas_r'] = ['#F7B09B', '#DF7560', '#B8463A', '#7E2720', '#4C1410']; P.CORES['apend_r'] = ['#FFB3A0', '#F0705C', '#CF3528', '#8E1C16', '#560D0A']
GR2 = [([k for k in costelas(12)] + ESTERNO, 'osso'), ([k for k in NC], 'cartilagem')]
dentro = lambda S, p, it, al=.6, desl=AT, esc=EY, **k: interno(S, p, it, al, desl=desl, esc=esc, **k)


def baco(k=(1.9, 1.7, 2.0), c=(80, -46, 1118), g=26, pele=None):
    """baço grande e liso, com o entalhe na borda da frente, em coordenadas do homem em repouso"""
    u, f = esfera(5); e = u * G([19.5, 17.5, 35.]) * G(k); en = np.exp(-(((u[:, 2] + .30) / .13) ** 2)) * P.sobe(-u[:, 0], .3, .95); en2 = np.exp(-(((u[:, 2] + .02) / .10) ** 2)) * P.sobe(-u[:, 0], .4, .95); e[:, 0] += 9 * en + 5 * en2; e[:, 0] += 12 * u[:, 2] ** 2; return e @ rot((0, 1, 0), g).T + G(c, float), f


def cena105(zoom):
    p, d = paciente(NV), medico(NV); p.cos_ = 925.; deita(p, 0, -78); J = p.junta
    membro(p, 'R', braco=(-.42, -.90, -.02), antebraco=(-.86, -.40, .06)); mao(p, 'R', (-.9, -.2, .05), (0, .1, 1)); dedos(p, 'R', 16, (8, 8, 8, 0))
    membro(p, 'L', braco=(-.86, -.16, .48), antebraco=(-.30, -.52, -.62)); mao(p, 'L', (-.45, -.62, -.30), (.35, .30, -.85)); dedos(p, 'L', 14, (8, 8, 8, 0))
    membro(p, 'R', coxa=(1, .02, .0), perna=(1, .03, .0), pe=(.35, -.92, -.1)); membro(p, 'L', coxa=(.20, -.95, -.14), perna=(.93, -.22, -.26), pe=(.55, -.80, -.1)); p.dobra('pescoco', ('x', 8)); poe(p, 60, 800, 20)
    a, n = pele_perto(p, 'torax', (62, -60, 1094), (.35, -1, 0)); b, m = pele_perto(p, 'torax', (110, 0, 1168), (1, -.45, .1)); print('reb', a.round(), n.round(2), 'cost', b.round(), m.round(2)); cam = p.ponto('torax', G([84, -46, 1112.]))
    cau = un(p.ponto('torax', G([0, 0, 1000.])) - p.ponto('torax', G([0, 0, 1200.])))
    pousa(d, 'R', a + cau * 6, n, un(-cau + G([0, .30, .16])), un((-.72, .60, .34)), folga=4, flex={k: (24, 26, 12) for k in ('indicador', 'medio', 'anelar', 'minimo')}, polegar=(4, 6, 4, 0), abre=3, ponta=True, braco=un((-.72, .60, .34)))
    d2 = medico(NV); pousa(d2, 'L', b, m, un((.46, .52, .70)), un((.52, .62, .58)), folga=17, flex=(8, 12, 9), polegar=(4, 6, 6, 0), abre=5, braco=un((.52, .62, .58)))
    S = cena_(900, 760, tuple(cam + G([0, 0, -6])), 8, 34, 520) if zoom else cena_(1500, 900, (55, -60, 900), 8, 34, 1960); ele(S, p, ('calca',), oculos=True); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'R'), (d2, 'L')) if zoom]; moveis(S, maca(-930, 960, 797, larg=700, gros=96)); S.pinta(luz=LZ_)
    lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 0], -6, 16) * P.sobe(1290 - A[..., 2], 0, 40); v, f = baco(); interno(S, p, [('baco', 'baco_r', leva_por(p, 'torax', v), f)], .90, livre=lv, linha=1.); dentro(S, p, GR2, .34, onde=on, livre=lv); cena.moldura(S.F, lados='cbed' if zoom else 'b', amp=.025); S.salva('i105z' if zoom else 'i105', reduz=int((900 if zoom else 1500) * ESC)); anota('i105z' if zoom else 'i105', reb=a, cost=b, baco=p.ponto('torax', G([84, -60, 1130.])), ponta=d.junta('medio3.R', True), mao=d2.junta('medio1.L'), coxa=J('perna.L'), braco=J('antebraco.L'), pebx=J('perna.R'))


def s105(q=''): cena105(q == 'z')


def s106(q=''):
    """Mathieu: o médico ao lado do ombro direito, voltado para os pés; dedos em gancho sob o rebordo direito"""
    p, d = paciente(NV), medico(NV); p.cos_ = 925.; deita(p, 4); c = p.ponto('torax', G([-40, -80, 1180.])); S = de_cima(1100, 820, (c[0] + 36, -30, 960), 780, 20.); D = {}
    for l, x, z in (('L', -52, 1118), ('R', -112, 1086)):
        a, n = pele_perto(p, 'torax', (x, -60, z), (-.18 if x < -80 else -.05, -1, 0)); D[l] = a; e = medico(NV); D['m' + l] = e; ab = un((.64, .72 if l == 'L' else .62, -.36))
        pousa(e, l, a, n, un((.95, .26, -.10)), ab, folga=0, flex={k: (30, 52, 34) for k in ('indicador', 'medio', 'anelar', 'minimo')}, polegar=(6, 8, 6, -4), abre=1, ponta=True, braco=ab)
        for _ in range(2): t = .5 * (e.junta(f'medio3.{l}', True) + e.junta(f'anelar3.{l}', True)); e.base = (e.base[0], e.base[1] + a - n * 5 - t); e.T = None
    ele(S, p, ('calca',), oculos=True); [so_antebraco(S, D['m' + l], l, .0, **QK) for l in 'LR']; moveis(S, leito(p, 4)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: (np.abs(A[..., 0]) < 180) * P.sobe(1290 - A[..., 2], 0, 40)
    dentro(S, p, [(FIGADO, 'figado')], .72, onde=on, livre=lv); dentro(S, p, GR2, .40, onde=on, livre=lv); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i106', reduz=int(1100 * ESC)); anota('i106', ma=D['L'], mb=D['R'], figado=p.ponto('torax', G([-80, -60, 1160.])), ombro=p.junta('braco.R'))


def ossos_quadril(p):
    """leva peças da pelve do atlas para o homem na pose"""
    k = .5 * (p.cab[p.ix['coxa.L']] + p.cab[p.ix['coxa.R']]) - G([0, -79, 813.]); return lambda v: v + k


def s111(q):
    zz_ = q == 'bz'; q = q[0]
    p, d = paciente(NV), medico(NV); p.cos_ = 940.; O = ossos_quadril(p)
    if q == 'a':
        deita(p, 0, 80); J = p.junta; membro(p, 'L', braco=(-.40, .90, -.04), antebraco=(-.86, .42, .05)); mao(p, 'L', (-.9, .2, .05), (0, -.1, 1)); membro(p, 'R', braco=(.46, .66, -.42), antebraco=(-.30, .92, -.20)); mao(p, 'R', (-.4, .9, -.05), (0, .1, -1)); dedos(p, 'R', 14, (8, 8, 8, 0)); dedos(p, 'L', 16, (8, 8, 8, 0))
        membro(p, 'L', coxa=(.93, .36, .0), perna=(.90, -.44, .0), pe=(.6, .75, 0)); cx = un((.90, -.42, .06)); membro(p, 'R', coxa=cx, perna=cx, pe=(.45, .88, .05)); poe(p, 60, 800, 30)
        S = Palco(int(1300 * ESC), int(960 * ESC), G([40., 30, 1040]), G([-1., 0, 0]), G([0, -np.sin(np.radians(30)), np.cos(np.radians(30))]), 1720); em_pe(d, (330, -470), tuple(un((-.10, 1.))), lombar=16, torax=8, pescoco=4, cabeca=12)
        a, n = pele_perto(p, 'pelve', (-150, -30, 930), (-1, -.15, .1)); b, m = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([-10, 0, 60.])), (-.3, -1, 0)); print('bacia', a.round(), n.round(2), 'falta', toca(d, 'R', a, n, un((-.25, .92, -.2)), (.6, -.3, .3), folga=17, flex=(8, 12, 10))); print('coxa', b.round(), m.round(2), 'falta', toca(d, 'L', b, m, un((.10, -.15, -1.)), (.7, .1, .6), folga=18, flex=(20, 26, 16), polegar=(4, 6, 4, 8)))
        ele(S, p, ('calca',), oculos=True); moveis(S, maca(-930, 960, 797, larg=700, gros=96)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0)
    else:
        deita(p, 3); J = p.junta; [membro(p, l, braco=(.94, s * .30, -.05), antebraco=(1, s * .12, .02)) for l, s in (('L', 1), ('R', -1))]; cx = un((.10, -.10, 1.)); membro(p, 'R', coxa=cx, perna=un((.80, -.60, .02)), pe=un((.55, -.42, .72))); poe(p, 60, 800, 0); c = J('pelve'); e_ = np.radians(48); S = Palco(int(900 * ESC), int(1000 * ESC), G([c[0] + 40, -70, 1040.]), G([0, 1., 0]), G([-np.sin(e_), 0, np.cos(e_)]), 1010) if not zz_ else Palco(int(700 * ESC), int(700 * ESC), G([c[0] + 66, -40, 900.]), G([0, 1., 0]), G([-np.sin(e_), 0, np.cos(e_)]), 330)
        jo, to = J('perna.R'), J('pe.R'); vv, ff = p.pele(); nn = gente.normais(vv.astype(np.float64), ff)
        def acha(alvo, dire, r=70.): k = np.linalg.norm(vv - G(alvo), axis=1) < r; c_ = np.where(k)[0]; j = c_[(nn[c_] @ un(dire)).argmax()]; return vv[j].astype(float), nn[j]
        a, n = acha(jo, (-.55, .35, .75)); b, m = acha(to - un(to - jo) * 40, (.2, .2, 1)); d2 = medico(NV); print('joelho', a.round(), n.round(2), 'tornozelo', b.round(), m.round(2)); ab = un((-.10, .96, .16)); pousa(d, 'L', a, n, un((.55, .75, -.1)), ab, folga=16, flex=(16, 22, 14), polegar=(4, 6, 4, 6), abre=4, braco=ab); ab2 = un((-.42, .88, .10)); pousa(d2, 'R', b, m, un((-.45, .85, -.05)), ab2, folga=16, flex=(18, 30, 18), polegar=(4, 6, 4, 8), abre=3, braco=ab2)
        ele(S, p, ('calca',), oculos=True); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-930, 960, 797, larg=640, gros=96)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0)
    iL = p.ix['lombar']; A_, b_ = p._fk(); ip, ic = p.ix['pelve'], p.ix['coxa.R']

    def leva(v):
        if len(v) == len(malha('FJ1431')[0]) and np.allclose(v[0], malha('FJ1431')[0][0]): nn2 = gente.normais(v, malha('FJ1431')[1]); v = v + nn2 * (5.5 * P.sobe(905 - v[:, 2], 0, 40) * P.sobe(v[:, 2], 742, 790))[:, None]
        u = O(v); w = P.sobe(v[:, 2], 700, 100 + 730)[:, None] if False else (1 - P.sobe(v[:, 2] - 748, 0, 74))[:, None]; g = lambda i: u @ A_[i].T + b_[i]; t = P.sobe(v[:, 2], 940, 1060)[:, None]; return (g(ip) * (1 - w) + g(ic) * w) * (1 - t) + g(iL) * t
    pel = lambda ks, m: [(k, m, leva_por(p, 'pelve', O(malha(k)[0].astype(float))), malha(k)[1]) for k in ks]
    cinza = lambda A: 1.
    S_ = lambda it, al, **k: interno(S, p, it, al, livre=lv, **k); S_(pel(PELVE, 'osso') + [(k, 'osso', leva_por(p, 'lombar', O(malha(k)[0].astype(float))), malha(k)[1]) for k in VERT if 960 < malha(k)[0][:, 2].mean() < 1110] + [(k, 'osso', (O(malha(k)[0].astype(float))) @ A_[ic].T + b_[ic], malha(k)[1]) for k in ('FJ3365',) if q == 'a'], .42)
    ms = ('FJ1431',) if q == 'a' else ('FJ1426',); S_([(k, 'psoas_r', leva(malha(k)[0].astype(float)), malha(k)[1]) for k in ms], .92, linha=1.); ap = [(k, 'apend_r', leva_por(p, 'pelve', O(malha(k)[0].astype(float) + (G([0, 0, 0.]) if q == 'a' else G([6, 10, -40.])))), malha(k)[1]) for k in APENDICE]; S_(ap, 1., linha=1.)
    cena.moldura(S.F, lados='b' if q == 'a' else 'cbed', amp=.025); S.salva('i111' + q + 'z' * zz_, reduz=int((1300 if q == 'a' else 700 if zz_ else 900) * ESC)); m_ = leva(malha(ms[0])[0].astype(float)); anota('i111' + q + 'z' * zz_, musculo=m_.mean(0), alto=m_[m_[:, 0].argmin()], apend=ap[0][2].mean(0), joelho=J('perna.R'), pe=J('pe.R'), m1=a, m2=b, quadril=J('coxa.R'))


def s112(q=''):
    """Murphy: o polegar no ponto cístico, a vesícula inflamada desce e encosta nele, e a inspiração para no meio"""
    p, d = mulher(3), medico(NV); p.erguida = 1150.; k = dict(); a0 = p.a0; v0 = p.v0
    for x0 in (-1, 1): move(p, (x0 * 13, 1553), (15, 11), (-x0 * 3.6, -1., -5.2)); move(p, (x0 * 40, 1557), (18, 9), (0, 0, -2.4)); move(p, (x0 * 25, 1465), (12, 9), (x0 * 3.4, 1., 1.6)); move(p, (x0 * 36, 1512), (14, 12), (0, -1.6, 2.6))
    lin = {l: palpebra(p, l, fecha=1., sobe=.34, dobra=9.) for l in 'LR'}
    deita(p, 4); c = p.ponto('torax', G([0, -80, 1240.])); S = de_cima(1100, 1100, (c[0] + 10, -14, 960), 830, 20.); a, n = pele_perto(p, 'torax', (-58, -60, 1078), (-.10, -1, 0)); print('cistico', a.round(), n.round(2)); ab = un((-.40, .86, -.30))
    polegar_em(d, 'L', a, un((-.42, .84, -.34)), un((-.25, -.35, .9)), ab, folga=5., flex={'indicador': (14, 18, 10), 'medio': (18, 22, 12), 'anelar': (22, 26, 14), 'minimo': (26, 30, 16)})
    k['mais'] = rugas([[(-5.5, 1540, .4), (-6.5, 1552, 1), (-4.5, 1566, .3)], [(5.5, 1540, .4), (6.5, 1552, 1), (4.5, 1566, .3)], [(-46, 1534, .2), (-54, 1531, .8), (-60, 1525, .1)], [(46, 1534, .2), (54, 1531, .8), (60, 1525, .1)], [(-22, 1494, .2), (-32, 1478, 1), (-34, 1462, .2)], [(22, 1494, .2), (32, 1478, 1), (34, 1462, .2)]], esp=1.); ela(S, p, ('camiseta', 'legging'), **k); so_antebraco(S, d, 'L', .0, **QK); moveis(S, leito(p, 4)); S.pinta(luz=LZ_); [olho_fechado(S, p, l, q_) for l, q_ in lin.items()]
    lv = pe.livre_de(S, 0); M = lambda v: v * G([.93, .925, .97]) + G([0, 52., 40.]); on = lambda A: (np.abs(A[..., 0]) < 170) * P.sobe(1290 - A[..., 2], 0, 60); L = lambda ks, m, dz=0.: [(k_, m, leva_por(p, 'torax', M(malha(k_)[0].astype(float)) + G([0, 0, dz])), malha(k_)[1]) for k_ in ks]
    interno(S, p, L(FIGADO, 'figado', -14), .74, onde=on, livre=lv); interno(S, p, L(VESICULA, 'apend_r', -20), .96, onde=on, livre=lv, linha=1.); interno(S, p, L([k_ for k_ in costelas(12)] + ESTERNO, 'osso') + L(NC, 'cartilagem'), .34, onde=on, livre=lv)
    cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i112', reduz=int(1100 * ESC)); anota('i112', ponto=a, ves=leva_por(p, 'torax', M(malha(VESICULA[0])[0].astype(float)) + G([0, 0, -20.])).mean(0), figado=p.ponto('torax', G([-70, -60, 1140.])), rosto=p.ponto('cabeca', G([0, -100, 1500.])))


def s113(q=''):
    """Giordano: borda da mão fechada no ângulo costovertebral, a outra mão no ombro"""
    p, d, d2 = paciente(3), medico(NV), medico(NV); p.cos_ = 925.; de_pe(p, .10); [membro(p, l, braco=G([s * .20, -.12, -1.]), antebraco=G([-s * .10, -.62, -.60])) for l, s in (('L', 1), ('R', -1))]; D = AT; S = cena_(1000, 900, (0, 0, 1205), 180, 4, 640)
    a, n = pele_perto(p, 'torax', (-58, 0, 1134), (0, 1, 0)); print('angulo', a.round(), n.round(2)); f = un((.86, -.12, .40)); nn_ = un(G([.42, 0, -.90])); ab = un((.80, -.34, .46)); membro(d, 'R', braco=ab, antebraco=ab); mao(d, 'R', f, nn_); dedos(d, 'R', {k_: (74, 92, 52) for k_ in ('indicador', 'medio', 'anelar', 'minimo')}, (18, 30, 34, 30), abre=0)
    for _ in range(4): w = d.pele()[0]; m = np.isin(d.wi[:, 0], [d.ix[k_] for k_ in ('mao.R', 'minimo1.R', 'minimo2.R', 'minimo3.R')]); q_ = w[m]; b_ = q_[q_[:, 1] < q_[:, 1].min() + 8]; c_ = b_.mean(0); d.base = (d.base[0], d.base[1] + a + n * 4 - G([c_[0], q_[:, 1].min(), c_[2]])); d.T = None
    o, m = pele_perto(p, 'torax2', (112, 40, 1378), (.10, .8, .7)); ab2 = un((-.52, -.66, .54)); pousa(d2, 'L', o, m, un((-.34, -.52, .62)), ab2, folga=17, flex=(8, 14, 10), polegar=(6, 8, 6, -4), abre=6, braco=ab2)
    ele(S, p, ('calca',), oculos=False); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'R'), (d2, 'L'))]; S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1000, 1040) * P.sobe(1232 - A[..., 2], 0, 26)
    dentro(S, p, [(RINS, 'rim')], .86, livre=lv, linha=1.); dentro(S, p, [([k for k in costelas(12)] + [k for k in VERT if malha(k)[0][:, 2].mean() > 930], 'osso')], .46, onde=on, livre=lv); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i113', reduz=int(1000 * ESC)); anota('i113', ponto=a, rim=p.ponto('torax', G([-60, 40, 1080.])), mao=d.junta('minimo1.R'), ombro=o, col=p.ponto('torax', G([0, 60, 1130.])), rimE=p.ponto('torax', G([62, 40, 1090.])))


P.CORES['rim'] = ['#F0B9A4', '#D58168', '#AE513E', '#762E24', '#461713']
if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[:4]](n[4:])
