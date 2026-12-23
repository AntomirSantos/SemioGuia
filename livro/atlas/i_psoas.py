"""Sinais do psoas e do obturador (fig-27-3), vistos de cima. uso: i_psoas.py a | az | b | bz"""
from i_palpa import *
un = lambda v: G(v, float) / np.linalg.norm(v); QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}
RETA_ = {'indicador': (-6, 2, 3), 'medio': (-3, 3, 3), 'anelar': (-4, 3, 3), 'minimo': (2, 6, 4)}
PSO = [(-20, -66, 1094, 7), (-27, -75, 1050, 14), (-33, -80, 1010, 19), (-39, -83, 975, 22), (-48, -88, 940, 21.5), (-59, -96, 905, 19), (-68, -103, 870, 15), (-72, -105, 835, 10.5), (-78, -100, 803, 7.5), (-87, -86, 775, 6), (-93, -72, 757, 5)]
APE = [(-80, -110, 922), (-70, -117, 912), (-60, -118.5, 899), (-55, -118, 884), (-59, -119.5, 868), (-68, -122, 855), (-75, -123, 842)]


def curva_(pts, n=60):
    from scipy.interpolate import CubicSpline
    pts = G(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; return CubicSpline(s / s[-1], pts)(np.linspace(0, 1, n))


def por_dentro_(S, p, lv, musculo, extra=(), femur=True):
    O = ossos_quadril(p); A, b = p._fk(); ip, ic, il = p.ix['pelve'], p.ix['coxa.R'], p.ix['lombar']
    pel = lambda ks, m: [(k, m, leva_por(p, 'pelve', O(malha(k)[0].astype(float))), malha(k)[1]) for k in ks]
    lom = [(k, 'osso', leva_por(p, 'lombar', O(malha(k)[0].astype(float))), malha(k)[1]) for k in VERT if 960 < malha(k)[0][:, 2].mean() < 1110]; fe = [(k, 'osso', O(malha(k)[0].astype(float)) @ A[ic].T + b[ic], malha(k)[1]) for k in ('FJ3365',)] if femur else []
    interno(S, p, pel(PELVE, 'osso') + lom + fe, .58, livre=lv)
    def leva(v): v = G(v, float); u = O(v); w = (1 - P.sobe(v[:, 2] - 745, 0, 105))[:, None]; t = P.sobe(v[:, 2], 940, 1060)[:, None]; g = lambda i: u @ A[i].T + b[i]; return (g(ip) * (1 - w) + g(ic) * w) * (1 - t) + g(il) * t
    return leva, pel


def a(z_=''):
    p, d, d2 = paciente(NV), medico(NV), medico(NV); p.cos_ = 940.; deita(p, 0, 82); J = p.junta; cx = un((.925, -.375, .05))
    membro(p, 'L', coxa=(.86, .51, -.02), perna=(.80, -.60, .0), pe=(.62, .74, .1)); membro(p, 'R', coxa=cx, perna=cx, pe=(.50, .86, .06)); membro(p, 'L', braco=(-.40, .91, -.10), antebraco=(-.60, -.79, -.10)); mao(p, 'L', (-.55, -.83, -.04), (0, 0, 1.)); dedos(p, 'L', (46, 60, 30), (10, 12, 10, 0))
    membro(p, 'R', braco=(.60, .42, -.68), antebraco=(-.56, .52, -.65)); mao(p, 'R', (-.90, .42, -.08), (0, -.05, -1.)); dedos(p, 'R', RETA_, (4, 6, 6, 0), abre=2); poe(p, 60, 800, 20)
    ca = J('cabeca'); print('cabeca', ca.round(), 'pe R', J('pe.R').round(), 'pe L', J('pe.L').round(), 'mao R', J('mao.R').round(), 'mao L', J('mao.L').round()); e = np.radians(68); q = J('pelve')
    S = Palco(int(1400 * ESC), int(690 * ESC), G([64., 34, 950]), G([-1., 0, 0]), G([0, -np.sin(e), np.cos(e)]), 1870) if not z_ else Palco(int(760 * ESC), int(760 * ESC), G([q[0] - 40, q[1] + 34, q[2] + 40]), G([-1., 0, 0]), G([0, -np.sin(e), np.cos(e)]), 400)
    b_, n = pele_perto(p, 'pelve', (-118, 30, 958), (-.62, .78, .1)); f, m = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([-6, 0, 92.])), (-.72, -.70, 0)); ab = un((.04, .90, -.44)); ab2 = un((-.10, .92, -.38)); print('bacia', b_.round(), n.round(2), 'coxa', f.round(), m.round(2))
    pousa(d, 'L', b_, n, un((.10, .96, .1)), ab, folga=17, flex=RETA_, polegar=(4, 6, 4, 2), abre=2, braco=ab); pousa(d2, 'R', f, m, un((.06, .60, -.80)), ab2, folga=17, flex={'indicador': (14, 22, 14), 'medio': (16, 24, 14), 'anelar': (18, 26, 16), 'minimo': (20, 28, 16)}, polegar=(4, 6, 4, 6), abre=2, braco=ab2)
    ele(S, p, ('calca',), oculos=True); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-960, 1010, 797, larg=760, gros=96, y=10) + travesseiro(float(ca[0]) - 96, 797, 60, (300, 420, 150))); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); leva, pel = por_dentro_(S, p, lv, 'psoas')
    k = curva_(leva([q_[:3] for q_ in PSO])); r = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(PSO)), [q_[3] for q_ in PSO]); pe.por_dentro(S, [('psoas', *tubo_var(k, r))], 'psoas_r', .94, linha=1.1, livre=lv[0]); O = ossos_quadril(p); ap = curva_(leva_por(p, 'pelve', O(G(APE, float))), 50); pe.por_dentro(S, [('apendice', *tubo_var(ap, np.interp(np.linspace(0, 1, 50), [0, .6, .9, 1], [4.6, 6.4, 7.6, 4.])))], 'apend_r', 1., linha=1.2, livre=lv[0])
    cena.moldura(S.F, lados='bed' if not z_ else 'cbed', amp=.02); S.salva('i111a' + z_, reduz=int((1400 if not z_ else 760) * ESC)); h = J('coxa.R'); anota('i111a' + z_, musculo=k[22], insercao=k[-4], alto=k[4], apend=ap[30], quadril=h, joelho=J('perna.R'), pe=J('pe.R'), neutro=h + G([np.linalg.norm(J('pe.R') - h), 0, 0.]), m1=b_, m2=f, rosto=J('cabeca'))


def b(z_=''):
    p, d, d2 = paciente(NV), medico(NV), medico(NV); p.cos_ = 940.; deita(p, 2); J = p.junta
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.90, s * .36, -.06), antebraco=(-.05, -s * .84, .54)); mao(p, l, (-.22, -s * .95, .06), (0, -.10, -1)); dedos(p, l, RETA_, (2, 4, 4, 0), abre=2)
    cx = un((.06, -.06, 1.)); gi = np.radians(32); membro(p, 'R', coxa=cx, perna=un((np.cos(gi), -np.sin(gi), -.02)), pe=un((.42, -.34, .84))); poe(p, 60, 800, 0); c = J('pelve'); e = np.radians(64); R_, U_ = G([0, 1., 0]), G([-np.sin(e), 0, np.cos(e)])
    S = Palco(int(960 * ESC), int(1040 * ESC), G([c[0] - 172, -70, 980.]), R_, U_, 1120) if not z_ else Palco(int(700 * ESC), int(700 * ESC), G([c[0] + 66, -46, 900.]), R_, U_, 300); jo, to = J('perna.R'), J('pe.R'); vv, ff = p.pele(); nn = gente.normais(vv.astype(np.float64), ff)
    def acha(alvo, dire, r=70.): k = np.linalg.norm(vv - G(alvo), axis=1) < r; c_ = np.where(k)[0]; j = c_[(nn[c_] @ un(dire)).argmax()]; return vv[j].astype(float), nn[j]
    a_, n = acha(jo + G([-30, 0, 0.]), (-.62, -.05, .78)); b_, m = acha(to - un(to - jo) * 50, (.0, -.1, 1)); ab = un((.16, .96, -.20)); ab2 = un((-.10, .97, -.14)); print('joelho', a_.round(), n.round(2), 'tornozelo', b_.round(), m.round(2)); pousa(d, 'L', a_, n, un((.10, .98, .0)), ab, folga=17, flex={'indicador': (10, 16, 10), 'medio': (12, 18, 10), 'anelar': (14, 20, 12), 'minimo': (16, 22, 12)}, polegar=(4, 6, 4, 6), abre=2, braco=ab); pousa(d2, 'R', b_, m, un((-.05, .97, -.2)), ab2, folga=16, flex={'indicador': (14, 26, 16), 'medio': (16, 28, 16), 'anelar': (18, 30, 18), 'minimo': (20, 32, 18)}, polegar=(4, 6, 4, 8), abre=2, braco=ab2)
    ele(S, p, ('calca',), oculos=True); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-930, 960, 797, larg=760, gros=96)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); leva, pel = por_dentro_(S, p, lv, 'obt', femur=False); O = ossos_quadril(p)
    ob = leva(malha('FJ1426')[0].astype(float)); interno(S, p, [('FJ1426', 'psoas_r', ob, malha('FJ1426')[1])], .94, livre=lv, linha=1.1); ap = curva_(leva_por(p, 'pelve', O(G([(-78, -112, 900), (-68, -112, 880), (-60, -104, 862), (-62, -92, 844), (-72, -84, 830), (-84, -82, 818)], float))), 50); pe.por_dentro(S, [('apendice', *tubo_var(ap, np.interp(np.linspace(0, 1, 50), [0, .6, .9, 1], [4.4, 5.8, 6.8, 3.6])))], 'apend_r', 1., linha=1.2, livre=lv[0])
    cena.moldura(S.F, lados='bed' if not z_ else 'cbed', amp=.025); S.salva('i111b' + z_, reduz=int((960 if not z_ else 700) * ESC)); anota('i111b' + z_, musculo=ob.mean(0), apend=ap[30], joelho=jo, pe=to, neutro=jo + G([np.linalg.norm(to - jo), 0, 0.]), quadril=J('coxa.R'), rosto=J('cabeca'))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[0]](n[1:])
