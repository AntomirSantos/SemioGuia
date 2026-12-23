"""Capítulos 36 e 37: meniscos (156), Trendelenburg (157), aperto da panturrilha (159) e pontos ósseos do tornozelo (160)."""
from i_osteo import *
from i_vasc import so_perna, leva as leva_perna
from i_palpa import lado_direito
import raios
un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'osso_v': ['#FBD6CB', '#F0A392', '#DC6C58', '#A9402F', '#64201A'], 'glut': ['#F6C0B4', '#E48A7A', '#C95A4C', '#92352C', '#571B18'], 'glut_f': ['#FBE3DC', '#F2C3B8', '#DE9A8C', '#AC6B5F', '#6E3F38'], 'tend_c': ['#FFFFFF', '#F6F0E6', '#E0D4C2', '#B09E86', '#6E5E4A']})
FLEX = lambda a, b, c: {'indicador': (a, b, c), 'medio': (a + 2, b + 2, c), 'anelar': (a + 4, b + 4, c + 2), 'minimo': (a + 6, b + 6, c + 4)}


def prono(p):
    """de bruços, cabeça para -x; a esquerda dele fica em -y"""
    deita(p, 0, 180)
    for l, s in (('L', -1), ('R', 1)): membro(p, l, coxa=(1, s * .05, .02), perna=(1, s * .02, .02), pe=(.25, 0, -1)); membro(p, l, braco=(.97, s * .22, -.05), antebraco=(1, s * .04, -.02)); mao(p, l, (1, 0, -.03), (0, 0, 1)); dedos(p, l, 12, (4, 4, 4, 0))
    return p


def s156(q):
    """a) McMurray; b) Appley; c) Steinmann"""
    p, d = paciente(NV), medico(NV); J = p.junta; W, H = 1100, 820
    if q == 'a':
        deita(p, 0); [(membro(p, l, braco=(.86, s * .42, -.02), antebraco=(.10, -s * .84, .52)), mao(p, l, (.0, -s * .95, .10), (0, -.10, -1)), dedos(p, l, 8, (4, 6, 4, 0))) for l, s in (('L', 1), ('R', -1))]; membro(p, 'R', coxa=un((-.12, -.04, 1)), perna=un((.80, -.04, -.60)), pe=un((.80, -.52, .30))); poe(p, 60, 760, 0); S = lado_direito(W, H, 1720., 40, 1150, 13); em_pe(d, (190, -500), tuple(un((-.02, 1.))), lombar=6, torax=6, pescoco=6, cabeca=14)
        k = J('perna.R'); a, n = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([0, 0, -2.])), (0, -1, .10)); b, m = pele_perto(p, 'pe.R', tuple(p.cab[p.ix['pe.R']] + G([0, -40, -24.])), (0, -.55, 1)); print('joelho', a.round(), n.round(2), 'falta', toca(d, 'L', k + G([-14, 20, 58.]), un((-.10, .10, 1)), un((.15, .95, -.28)), (-.7, -.2, -.5), folga=15, flex=FLEX(26, 34, 20), polegar=(6, 8, 6, 8), abre=3)); print('pe', b.round(), m.round(2), 'falta', toca(d, 'R', b, m, un((-.05, .96, -.20)), (.85, -.1, -.4), folga=16, flex=FLEX(24, 34, 20), polegar=(6, 8, 6, 10), abre=3))
        ele(S, p, ('short',), oculos=True); moveis(S, leito(p, 0)); dr(S, d, grosso=1.4, barra=640., **QK); jun = k + G([40, 40, -34.])
    elif q == 'b':
        prono(p); membro(p, 'R', coxa=(1, .05, .02), perna=(.03, .0, 1), pe=un((.92, .36, .02))); poe(p, 60, 640, 0); S = cena_(W, H, (40, 0, 1120), 0, 9, 1720.); em_pe(d, (500, 500), tuple(un((-.02, -1.))), lombar=3, torax=5, pescoco=6, cabeca=16)
        ca = p.ponto('pe.R', p.cab[p.ix['pe.R']] + G([0, 34, -60.])); fo = p.ponto('pe.R', p.cab[p.ix['pe.R']] + G([-8, -78, -62.])); ex = un(p._fk()[0][p.ix['pe.R']] @ G([0, -1., 0])); print('calc', ca.round(), 'frente', fo.round())
        print('falta', toca(d, 'R', ca, un((-.25, .10, 1)), un((.30, -.95, -.1)), (-.8, .1, -.4), folga=17, flex=FLEX(22, 34, 20), polegar=(6, 8, 6, 8), abre=3), toca(d, 'L', fo, un((.1, .05, 1)), un((-.1, -.97, -.12)), (.8, .1, -.4), folga=17, flex=FLEX(22, 34, 20), polegar=(6, 8, 6, 8), abre=3))
        ele(S, p, ('short',), oculos=False); moveis(S, maca(-930, 960, 637, larg=640, gros=96, chao_=0.) + travesseiro(-760, 637, 0, (300, 440, 70))); dr(S, d, grosso=1.4, barra=480., **QK); jun = J('perna.R') + G([0, -40, 30.])
    else:
        W, H = 1000, 820; p = mulher(NV); J = p.junta; na_beira(p, braco=False, abre=.20); membro(p, 'R', pe=un((-.76, -.62, -.30))); p.T = None; hq = J('coxa.L')
        for l, s in (('L', 1), ('R', -1)): alcanca(p, l, G([s * 262., hq[1] - 96, 846.]), (s * .5, .8, 0)); mao(p, l, un((s * .34, -.90, -.16)), (0, -.1, -1)); dedos(p, l, FLEX(4, 10, 6), (4, 6, 4, 0), abre=2)
        S = cena_(W, H, (-10, -300, 640), 8, 8, 1000.); k = J('perna.R'); t = J('pe.R'); f_ = J('artelhos.R'); b, m = pele_perto(p, 'pe.R', tuple(p.cab[p.ix['pe.R']] + G([20, -62, -38.])), (1, 0, .30)); print('pe', b.round(), m.round(2), 'dedos', f_.round()); ab = un((-.74, .16, .62))
        pousa(d, 'R', b, m, un((-.80, .05, .55)), ab, folga=17, flex=FLEX(30, 40, 22), polegar=(8, 10, 8, 16), abre=4, braco=ab); ela(S, p, ('regata', 'legging'), cabelo='preso'); moveis(S, maca_beira(degrau=False)); so_antebraco(S, d, 'R', .0, **QK); jun = k + G([0, -60, -20.])
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='bed' if q != 'c' else 'cbed', amp=.02); S.salva('i156' + q, reduz=int(W * ESC)); anota('i156' + q, junta=jun, joelho=J('perna.R'), pe=J('pe.R'), dedos=J('artelhos.R'))


def bacia(p, S, fraco=False):
    """bacia, cabeça do fêmur e glúteo médio direito por dentro"""
    O = ossos_quadril(p); lv = pe.livre_de(S, 0); A, b = p._fk(); ip, ic = p.ix['pelve'], p.ix['coxa.R']; pel = [(k, 'osso', leva_por(p, 'pelve', O(malha(k)[0].astype(float))), malha(k)[1]) for k in PELVE]; interno(S, p, pel, .80, livre=lv); pe.por_dentro(S, [(n + l, v, f) for l in 'RL' for n, v, f in pe.ossos(p, l, ('femur',))], alfa=.70, livre=lv[0])
    v, f = malha('FJ1419'); v = v.astype(float); v = v + raios.normais(v, f) * (-2.6 if fraco else 3.2); w = P.sobe(-v[:, 2], -862, -812)[:, None]; u = O(v); g = (u @ A[ip].T + b[ip]) * (1 - w) + (u @ A[ic].T + b[ic]) * w; interno(S, p, [('gluteo', 'glut_f' if fraco else 'glut', g, f)], .95, livre=lv, linha=1.1); return g.mean(0)


def s157(q):
    """de costas, em pé só na perna direita. a: bacia reta; b: cai para o lado da perna levantada"""
    z_ = 'z' in q; q = q[0]; p = (paciente if q == 'a' else mulher)(NV); t = np.radians(3. if q == 'a' else -13.); R = np.stack([G([np.cos(t), 0, np.sin(t)]), G([0, 1., 0]), G([-np.sin(t), 0, np.cos(t)])], 1); corpo_em(p, R); J = p.junta      # x dele = esquerda; t > 0: a esquerda sobe
    s2 = np.degrees(t); p.dobra('lombar', ('y', s2 * .62)); p.dobra('torax', ('y', s2 * (.42 if q == 'a' else .85))); p.dobra('pescoco', ('y', 0 if q == 'a' else -s2 * .3)); p.T = None
    membro(p, 'R', coxa=un((.10 if q == 'a' else .20, -.02, -1)), perna=un((.03 if q == 'a' else -.02, .02, -1)), pe=(-.12, -1, -.42)); membro(p, 'L', coxa=un((.03, -.16, -1)), perna=un((.02, .93, -.36)), pe=un((.05, .36, -.93)))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .20, .0, -1), antebraco=(s * .08, -.12, -1)); mao(p, l, (0, -.05, -1), (-s, 0, 0)); dedos(p, l, 12, (6, 6, 6, 0))
    chao(p, 0.) if False else None; v, _ = p.pele(); p.base = (p.base[0], p.base[1] - G([J('pe.R')[0], J('pe.R')[1], v[:, 2].min()])); p.T = None; c = J('pelve'); W, H = (680, 1180) if not z_ else (720, 720); S = cena_(W, H, (0, 0, 872.) if not z_ else (float(c[0]), 0, float(c[2]) - 30), 180, 2, 1062. if not z_ else 430.)
    (ele(S, p, ('camiseta', 'short'), oculos=False) if q == 'a' else ela(S, p, ('camiseta', 'legging'))); S.pinta(luz=LZ_); m = bacia(p, S, q == 'b'); e = [p.ponto('pelve', G([s * 118., 40, 955.])) for s in (-1, 1)]; cena.moldura(S.F, lados='cbed', amp=.02) if z_ else None; S.salva('i157' + q + 'z' * z_, reduz=int(W * ESC)); anota('i157' + q + 'z' * z_, gluteo=m, crD=e[0], crE=e[1], pelve=c, quadD=J('coxa.R'), quadE=J('coxa.L'), pe=J('pe.R'))


def dentro_(S, pecas, mat, alfa, livre, linha=1., quina=2., hachura=.14, onde=None, salto=2.2):
    """como pe.por_dentro, sem os riscos de quina dentro da peça"""
    c = cena.Camada(); [c.junta(n, v, f, 0) for n, v, f in pecas]; c.fecha(); Z, N, I = cena.mapas(S.vi, c); a = (I >= 0).astype(np.float32) * alfa * P.borra(livre.astype(np.float32), 1.2); a = a if onde is None else a * onde; cena.pinta(S.F, S.vi, Z, N, I, c.nomes, mat if callable(mat) else (lambda n: mat), alfa=a.astype(np.float32), hachura=hachura, linha=linha, quina=quina, salto=salto, grupo=lambda n: hash(n.split('_')[0]) % 997)


TEND = [(66., -30.5, 158, 24.), (66., -30., 135, 21.), (64., -31., 110, 16.), (61., -33., 85, 12.), (59., -34.5, 60, 9.5), (58., -35., 40, 8.2), (57., -34.5, 18, 8.0), (57., -32.5, -4, 8.6), (57., -28.5, -26, 10.), (58., -25., -44, 10.)]


def tendao_(z0, z1, desfia=0, sem=4):
    """tendão do calcâneo em coordenadas do atlas, de z0 (em cima) a z1; desfia: +1 fiapos para baixo, -1 para cima"""
    from cena import tubo; from poses import tubo_var
    T = G(TEND, float) + G([0, 2.2, 0, 0]); zz = np.linspace(z0, z1, 26); q = np.stack([np.interp(-zz, -T[:, 2], T[:, k]) for k in (0, 1)] + [zz], 1); w = np.interp(-zz, -T[:, 2], T[:, 3]); r = [('tendao_c', *tubo(q, w, np.interp(-zz, [-158, -135, -100, -60, 0, 44], [.4, 1.8, 4.2, 5.4, 5.2, 4.6]), eixo=(58., -300.), n=80, lados=22))]
    if desfia:
        g = np.random.default_rng(sem); o = q[-1] if desfia > 0 else q[0]; W_ = w[-1] if desfia > 0 else w[0]
        for i in range(11): x = (i / 5. - 1) * W_ * .92; L_ = g.uniform(7, 17); y = g.uniform(-4.4, 4.4); a = o + G([x * .92, y * .7, 5. * desfia]); r.append((f'tendao_{i}', *tubo_var([a, a + G([x * .05, y * .6, -desfia * L_ * .55]), a + G([x * .10 + g.uniform(-1.5, 1.5), y * 1.5 + g.uniform(-1.5, 1.5), -desfia * L_])], [2.1, 1.5, .5])))
    return r


def s159(q):
    """de bruços, pé para fora da maca: a mão aperta a panturrilha. a: tendão íntegro; b: tendão rompido"""
    p, d = paciente(3), medico(NV); pe.esculpe(p); pe.detalhes(p, 1.) if False else None; prono(p); membro(p, 'R', coxa=(1, 0, 0), perna=(1, 0, .0), pe=un((.86, 0, -.52) if q == 'a' else (.20, 0, -1))); poe(p, 60, 800, 0); J = p.junta; k, t = J('perna.R'), J('pe.R'); W, H = 1100, 690; S = cena_(W, H, (float(k[0]) + 236, 0, float(t[2]) + 46), 0, 5, 800.); lp = leva_perna(p, 'R'); vv, ff = p.pele(); nn = gente.normais(vv.astype(np.float64), ff); c = k + (t - k) * .34; i = np.nonzero((np.abs(vv[:, 0] - c[0]) < 14) & (np.abs(vv[:, 1] - c[1]) < 14) & (vv[:, 2] > c[2]))[0]; a = vv[i[vv[i, 2].argmax()]].astype(float); print('panturrilha', a.round(), 'tornozelo', t.round())
    ab = un((-.30, -.34, -.89)); pousa(d, 'R', a + G([0, -8, 0]), un((0, -.12, 1)), un((.10, -.96, -.26)), ab, folga=15, flex=FLEX(34, 40, 24), polegar=(16, 22, 14, 30), abre=3, braco=ab)
    ele(S, p, ('short',), oculos=False, so=so_perna('R', 900)); so_antebraco(S, d, 'R', .0, **QK); zz_ = float(vv[(vv[:, 0] > k[0] - 60) & (vv[:, 0] < t[0] - 110) & (vv[:, 1] > 60), 2].min()); moveis(S, maca(-930, float(t[0]) - 84, zz_ - 1, larg=640, gros=96)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); pc = lambda n, k_, eng=0., so=None: (lambda v, f: (n, lp(v + raios.normais(v, f) * eng), (f[:, ::-1] if so is None else f[so(v)[f].all(1)][:, ::-1])))(*(lambda v, f: (v.astype(float), f))(*malha(k_)))
    dentro_(S, [(n, v, f) for n, v, f in pe.ossos(p, 'R', ('femur', 'tibia', 'fibula', 'talus', 'calcaneo'))], 'osso', .55, lv[0]); dentro_(S, [pc('musculo_s', 'FJ1437M'), pc('musculo_l', 'FJ1394M', 1.5, lambda v: v[:, 2] < 398), pc('musculo_m', 'FJ1397M', 1.5, lambda v: v[:, 2] < 402)], 'glut', .78, lv[0], hachura=.22, salto=70.)
    tt = tendao_(158, -44) if q == 'a' else tendao_(158, 64, 1) + tendao_(6, -44, -1, 9); dentro_(S, [(n, lp(v), f[:, ::-1]) for n, v, f in tt], 'tend_c', 1., lv[0], linha=1.15, hachura=.2)
    y = float(p.junta('pe.R')[1]); L_ = np.linalg.norm(J('artelhos.R', True) - t); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i159' + q, reduz=int(W * ESC)); ten = lp(G([[70., -40, 40.], [70., -36, 6.], [70., -36, -20.]])); anota('i159' + q, tendao=ten[0], falha=lp(G([[58., -35., 24.]]))[0], baixo=ten[2], musculo=lp(G([[66., -40, 270.]]))[0], tor=t, dedos=J('artelhos.R', True), repouso=t + un((.20, 0, -1)) * L_, mao=a)


FOOT = {'navicular': None, 'cuboide': 'FJ3258', 'cun1': 'FJ3271', 'cun2': 'FJ3264', 'cun3': 'FJ3267', 'mt1': 'FJ3241', 'mt2': 'FJ3244', 'mt3': 'FJ3247', 'mt4': 'FJ3250', 'mt5': 'FJ3253', **{f'f{i}': k for i, k in enumerate(('FJ3329', 'FJ3182', 'FJ3328', 'FJ3293', 'FJ3179', 'FJ3311', 'FJ3294', 'FJ3180', 'FJ3312', 'FJ3295', 'FJ3181', 'FJ3315', 'FJ3298', 'FJ3185'))}}


def s160(q):
    """pé direito por fora (a) e por dentro (b), com os quatro pontos que pedem radiografia"""
    p = paciente(3); pe.esculpe(p); de_pe(p, .10); J = p.junta; j0, j1, _ = J('pe.R'); W, H = 900, 760; S = cena_(W, H, (float(j0), float(j1) - 46, 118), -90 if q == 'a' else 90, 6, 330.); FOOT['navicular'] = FOOT['navicular'] or __import__('json').load(open('indice.json')) and [k for k, v in __import__('json').load(open('indice.json')).items() if 'navicular' in v['n'].lower() and v['a'][0] > 0][0]
    ele(S, p, (), oculos=False, so=so_perna('R', 330)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); lp = leva_perna(p, 'R'); B = {n: malha(k) for n, k in {**{a: pe.OSSOS_L[a] for a in ('tibia', 'fibula', 'talus', 'calcaneo')}, **FOOT}.items()}; nm, vm, pts = [], [], {}
    zona = {'fibula': lambda v: (v[:, 2] < -25 + 62) & (v[:, 1] > np.interp(v[:, 2], [-25, -14, 40], [-90, -64, -58])), 'tibia': lambda v: (v[:, 2] < -6 + 62) & (v[:, 0] < 66) & (v[:, 1] > np.interp(v[:, 2], [-6, 6, 56], [-110, -84, -70])), 'mt5': lambda v: v[:, 1] > -108, 'navicular': lambda v: v[:, 1] > -999}
    quer = ('fibula', 'mt5') if q == 'a' else ('tibia', 'navicular')
    from trimesh.remesh import subdivide
    for n, (v, f) in B.items():
        v = v.astype(float)
        if n in quer: v, f = subdivide(*subdivide(v, f))
        w = lp(v); g = f[:, ::-1]; k = zona[n](v) if n in quer else np.zeros(len(v), bool); t = k[g].all(1); vm.append((n, w, g[~t])) if (~t).any() else None
        if t.any(): nm.append((n + '_z', w + raios.normais(w, g) * .5, g[t])); pts[n] = w[np.unique(g[t])].mean(0)
    c = cena.Camada(); [c.junta(n, v, f, 0) for n, v, f in vm + nm]; c.fecha(); Z, N, I = cena.mapas(S.vi, c); ks = list(B); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, lambda n: 'osso_v' if n.endswith('_z') else 'osso', alfa=((I >= 0).astype(np.float32) * .84 * P.borra(lv[0].astype(np.float32), 1.2)).astype(np.float32), hachura=.14, linha=.9, grupo=lambda n: ks.index(n[:-2] if n.endswith('_z') else n)); cena.moldura(S.F, lados='c', amp=.03); S.salva('i160' + q, reduz=int(W * ESC)); anota('i160' + q, **pts, **{f'{n}_cima': lp(G([z]))[0] for n, z in (('fibula', (104., -56, 37.)), ('tibia', (56., -68, 56.)))}, **{f'{n}_ponta': lp(G([z]))[0] for n, z in (('fibula', (108., -66, -25.)), ('tibia', (54., -84, -6.)))})


if __name__ == '__main__' and len(sys.argv) > 1:
    for n in sys.argv[1:]: globals()[n[:4]](n[4:])
