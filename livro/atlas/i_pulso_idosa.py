"""213: as mãos do médico acolhem a mão da pessoa idosa, e o indicador e o médio dele repousam no pulso radial. uso: i_pulso_idosa.py s213
Vista de cima, do lugar do médico: x para a direita da folha, y para longe dele, z para cima."""
from i_bebe import *
from arterias import OSSO, cadeia
from scipy.optimize import minimize


def mao_velha(p, l, forca=1., sem=4):
    """pele de pessoa idosa no antebraço e no punho: rugas finas atravessadas, tendões, veias e manchas. U ao longo do antebraço (0 no punho, negativo para o cotovelo), R para o lado do polegar, N para a palma"""
    q = maos.quadros(p)[l]['palma']; ix = p.ix; o = G(p.cab[ix[f'mao.{l}']], float); a = un(o - p.cab[ix[f'antebraco.{l}']]); r = G(q['rad'], float); r = un(r - (r @ a) * a); n = np.cross(a, r); n = n if n @ G(q['n'], float) > 0 else -n; c0 = p.a0[(p.wp * (p.wi == ix[f'antebraco.{l}'])).sum(1) > .8]; R_ = np.random.default_rng(sem)
    d_ = c0 - o; us, rs, ns = d_ @ a, d_ @ r, d_ @ n; xs = np.arange(-190., 1., 19.); meio = G([[np.quantile(k[np.abs(us - x) < 12], (0, 1)).mean() if (np.abs(us - x) < 12).any() else 0. for k in (rs, ns)] for x in xs], float); larg = G([np.ptp(rs[np.abs(us - x) < 12]) / 2 if (np.abs(us - x) < 12).any() else 24. for x in xs], float)
    o, a, r, n = (k.astype(np.float32) for k in (o, a, r, n)); man = [(R_.uniform(-165, -8), R_.uniform(-.2, 1.), R_.uniform(1.3, 3.0), R_.uniform(.35, .70)) for _ in range(12)]
    VE = ([(-185, -.30), (-150, -.42), (-118, -.20), (-88, -.30), (-62, -.06), (-40, -.10), (-22, .10), (-4, .02)], [(-118, -.20), (-96, .16), (-74, .34), (-52, .30)], [(-62, -.06), (-46, -.40), (-24, -.48), (-8, -.34)])
    def f(c, T, A, sk):
        d = A - o; ok = sk & (np.abs(np.nan_to_num(d, nan=1e4)).max(-1) < 240); U, R, N = (np.nan_to_num(k, nan=1e4) for k in (d @ a, d @ r, d @ n)); u_ = np.clip(U, -190, 0); w = np.interp(u_, xs, larg).astype(np.float32); R = R - np.interp(u_, xs, meio[:, 0]).astype(np.float32); N = N - np.interp(u_, xs, meio[:, 1]).astype(np.float32); X = R / w; m = ok & (U > -190) & (np.abs(R) < 60) & (np.abs(N) < 60); ante = P.sobe(-U, -6., 8.); vol = P.sobe(N, -5., 5.); c = c.copy()
        gl = np.sin(U * .045 + R * .06 + 1.) * np.sin(R * .10 - U * .03 + .4) + .6 * np.sin(U * .11 + R * .05 + 2.); g2 = np.sin(U * .31 + R * .21) * np.sin(R * .37 - U * .12 + 1.3); fase = U / 5.4 + .04 * R + .55 * gl; ru = np.exp(-((fase - np.round(fase)) * 5.4 / .45) ** 2) * P.sobe(g2 + .15, 0, .6) * (.30 + .70 * np.exp(-((U + 14) / 44.) ** 2)) * m * ante * forca
        pr = np.maximum.reduce([maos._linha(U, R, G([(x, -15), (x - 2., 0), (x + .4, 15)], float), .55) for x in (-1., -8.5, -13.)]) * vol * m; c = c * (1 - (.24 * ru + .40 * pr * forca)[..., None] * (1 - P.hexa('#8E4A30')))
        for x, e, k in ((.02, 2.4, .09), (.32, 2.2, .08)): t = vol * m * P.sobe(-U, 8, 30) * (1 - P.sobe(-U, 90, 150)); z = R - x * w; c = c * (1 + (k * np.exp(-(z / e) ** 2) * t)[..., None]) * (1 - (k * .9 * (np.exp(-((z - 1.9 * e) / e) ** 2) + np.exp(-((z + 1.9 * e) / e) ** 2)) * t)[..., None] * (1 - P.hexa('#9A5A3E')))
        ve = np.maximum.reduce([maos._linha(U, X * 25., G([(x, y * 25.) for x, y in k], float), 1.8) for k in VE]) * vol * m * ante; c = c * (1 - (.34 * ve)[..., None] * (1 - P.hexa('#5F7DA3')))
        ang = np.arctan2(R, N); mm_ = np.zeros(U.shape, np.float32)
        for u, t_, ra, k in man: mm_ = np.maximum(mm_, k * P.sobe(1.2 - np.hypot(U - u, (ang - t_ * 1.7) * 24.) / ra + .35 * g2, 0, .35))
        return np.clip(c * (1 - .52 * (mm_ * m * ante)[..., None] * (1 - P.hexa('#A8683C'))), 0, 1)
    return f


def pesos_l(p, l): return sum((p.wp * (p.wi == i)).sum(1) for i, n in enumerate(p.ossos) if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('antebraco', 'mao', 'polegar', *DED))


def s213():
    """a pessoa idosa está à direita, com o antebraço em pé e a palma para quem olha; o médico, à esquerda, deita o indicador e o médio esticados no punho, do lado do polegar, e apoia o polegar atrás"""
    from pessoa import rot
    ME = 'MEDE' in os.environ; E_ = lambda k, v: float(os.environ.get(k, v)); e = np.radians(E_('EL', 8)); LG = E_('LG', 352); num = lambda q: {k: (round(float(x)) if k != 'alca' else round(float(x), 2)) for k, x in q.items()}
    p = mulher(NV); p.base = (rot((0, 0, 1), -90), np.zeros(3)); p.T = None; membro(p, 'R', braco=(-.75, .05, -.65), antebraco=(-.26, .04, .96)); mao(p, 'R', (-.05, .03, 1), (-.08, -1, .02)); dedos(p, 'R', {'indicador': (-2, 10, 6), 'medio': (2, 13, 7), 'anelar': (6, 16, 9), 'minimo': (9, 17, 10)}, (2, 3, 5, 0), abre=3); p.T = None; p.base = (p.base[0], p.base[1] - p.junta('mao.R')); p.T = None
    v, f_ = p.pele(); kb = pesos_l(p, 'R') > .6; sp = Solido(v[kb], normais(G(v, float), f_)[kb]); nb = normais(G(v, float), f_)[kb]; vb = v[kb]; q_ = (np.abs(vb[:, 0]) < 90) & (np.abs(vb[:, 1]) < 90); vb, nb = vb[q_], nb[q_]
    def frente_(x, z): k = vb[nb[:, 1] < -.35]; e_ = np.hypot(k[:, 0] - x, k[:, 2] - z); o_ = np.argsort(e_)[:4]; g_ = 1 / (e_[o_] + .5); return G([x, float((k[o_, 1] * g_).sum() / g_.sum()), z])
    z0 = E_('Z0', -33); fx = np.quantile(vb[np.abs(vb[:, 2] - z0) < 4][:, 0], (0, 1)); xa = float(fx.mean() + E_('RA', .42) * np.diff(fx)[0] / 2); alvo = frente_(xa, z0); print('punho x', fx.round(1), 'alvo', alvo.round(1), 'paciente', num(AR.mede(p, 'R')))
    d = medico(NV); d.base = (rot((0, 0, 1), 90), np.zeros(3)); d.T = None; d.base = (d.base[0], G([E_('DX', -430), E_('DY', -30), E_('DZ', 215)]) - d.junta('braco.R')); d.T = None; AR.OLHO = None
    fl = {'indicador': (E_('F1', -4), 2, 1), 'medio': (E_('F1', -4) + 2, 3, 1), 'anelar': (66, 80, 44), 'minimo': (70, 84, 46)}; po = (6, 8, 8, 6); fora = un((E_('NX', -.10), -1, 0)); para = un((1, 0, E_('PZ', -.15))); am = amostras(d, 'R'); fo = 4.; r = AR.pousa_bem(d, 'R', alvo, fora, para, cone=16, passo=8, folga=fo, flex=fl, polegar=po, abre=7, ponta=True); fun = lambda o: float(sp.funda(d.leva(*am[o])).max())
    def poe(fo_):
        AR.refaz(d, 'R', alvo, fora, para, r, folga=fo_, flex=fl, polegar=po, abre=7, ponta=True); u = un(d.junta('indicador3.R', True) - d.junta('indicador1.R')); w = un(d.junta('medio3.R', True) - d.junta('medio1.R')); m_ = un(u + w); c = d.junta('medio1.R') - d.junta('indicador1.R'); c = un(c - (c @ m_) * m_); g = E_('JUNTA', .085); aponta_dedo(d, 'R', 'indicador', un(m_ + g * c), 3., 1.); aponta_dedo(d, 'R', 'medio', un(m_ - g * c), 5., 3.); d.T = None; return m_ - g * c
    for _ in range(9):
        dm = poe(fo); k = max(fun(f'{q}{i}') for q in ('indicador', 'medio') for i in (2, 3)) - .9
        if abs(k) < .25: break
        fo += float(np.clip(k if k > -8 else -4., -4, 6))
    toque = lambda: max(fun('medio3'), fun('medio2')); hs = []
    for h in np.arange(-.10, .30, .01):
        aponta_dedo(d, 'R', 'medio', un(dm - h * fora), 5., 3.); d.T = None; hs.append((abs(toque() - .8), h))
    h = min(hs)[1]; aponta_dedo(d, 'R', 'medio', un(dm - h * fora), 5., 3.); d.T = None; print('médio', round(float(h), 2), round(toque(), 1))
    polegar_abraca(d, 'R', [sp], -fora, para, ini=((.55, .0, .83), (.78, -.22, .58), (.93, -.25, .25)))
    print('direita', {o: round(fun(o), 1) for o in am if fun(o) > -3}, num(AR.mede(d, 'R')), 'pontas', d.junta('indicador3.R', True).round(1), d.junta('medio3.R', True).round(1))
    if ME: return
    S = Palco(int(1000 * ESC), int(1000 * ESC), G([E_('CX', -60), 0., E_('CZ', 12)]), (1, 0, 0), (0, np.sin(e), np.cos(e)), LG, 5); ela(S, p, (), cabelo=None, so=so_braco('R', 1.06)); S.cam[0]['cam'] = sem_olhos(S.cam[0]['cam']); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), mao_velha(p, 'R')); so_antebraco(S, d, 'R', .0, **QK)
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='edcb', amp=.035); S.salva('i213' + os.environ.get('SUF', ''), reduz=int(1000 * ESC)); anota('i213' + os.environ.get('SUF', ''), pulso=alvo, dedo=d.junta('medio3.R', True))


if __name__ == '__main__':
    os.environ.setdefault('NV', '3'); s213()
