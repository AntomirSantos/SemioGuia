"""Vascular com as mãos do examinador: os quatro pulsos da perna (116), Allen (117), manobras da panturrilha (128). uso: i_vasc_maos.py s116a..d | s117a..c | s128a..d"""
import sys, os
from i_vasc import *
from i_prec_cam import de_cima
import arterias
DD = ('indicador', 'medio', 'anelar')


def tres(d, l, alvo, n, eixo, ab, folga=5., flex=None, polegar=(6, 8, 6, 0), abre=1):
    """polpas do indicador, do médio e do anular em cima da artéria"""
    fx = flex or {'indicador': (16, 24, 14), 'medio': (20, 30, 16), 'anelar': (20, 28, 16), 'minimo': (30, 40, 22)}; n = un(n); pousa(d, l, alvo, n, un(eixo), un(ab), folga=0, flex=fx, polegar=polegar, abre=abre, ponta=True, braco=un(ab)); t = sum(d.junta(f'{k}3.{l}', True) for k in DD) / 3; d.base = (d.base[0], d.base[1] + G(alvo, float) + n * folga - t); d.T = None; return d


def sem_braco(p):
    bra = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); return bra < .3


def nuvem(A, onda=34., sem=4):
    """manchas largas e macias em coordenadas do corpo (não mudam com a resolução)"""
    R = np.random.default_rng(sem); s = 0
    for _ in range(9): d = R.normal(size=3); d /= np.linalg.norm(d); s = s + np.sin(A @ (d * 2 * np.pi / (onda * R.uniform(.7, 1.5))).astype(np.float32) + R.uniform(0, 6.28))
    return s / 9 ** .5


def arteria_de(S, p, nomes, on=None, alfa=.95, cor='art_v'): lv, A = pe.livre_de(S, 0); pc = [q for q in arterias.arvore(p, .9) if q[0] in nomes]; pe.por_dentro(S, pc, cor, alfa, np.ones_like(lv) if on is None else on(np.nan_to_num(A)), linha=1., livre=lv); return lv, A


def s116(q):
    p = paciente(N3); d = medico(N3); pe.esculpe(p); mais = [pe.detalhes(p, .5)]
    if q == 'a':
        p.arregaca = 'R'; p.cos_ = 990.; deita(p, 3); membro(p, 'R', coxa=(1, -.20, .02), perna=(1, -.16, -.02)); poe(p); f = leva(p, 'R'); a, n = pele_perto(p, 'coxa.R', (-74, -60, 862), (0, -1, 0)); tres(d, 'R', a, n, (-.02, .94, -.34), un((-.26, .92, -.16)), folga=6., flex={'indicador': (-8, 0, 4), 'medio': (-3, 2, 4), 'anelar': (-6, 2, 4), 'minimo': (6, 10, 6)}, polegar=(8, 10, 8, -4)); S = de_cima(820, 820, (a[0] - 10, a[1] + 24, a[2]), 450, 10.); print('fem', a.round(), n.round(2)); ele(S, p, ('short',), cabelo=False, so=lambda p: (p.a0[:, 2] > 560) & (p.a0[:, 2] < 1180) & sem_braco(p), mais=pe.junta(*mais)); so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); O = lambda v: v + (.5 * (p.cab[p.ix['coxa.L']] + p.cab[p.ix['coxa.R']]) - G([0, -79, 813.]))
        interno(S, p, [(['FJ3152', 'FJ3288'], 'osso')], .30, desl=.5 * (p.cab[p.ix['coxa.L']] + p.cab[p.ix['coxa.R']]) - G([0, -79, 813.]), esc=1., osso='pelve', livre=(lv, A)); arteria_de(S, p, ('femoralR',)); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i116a', reduz=int(820 * ESC)); anota('i116a', alvo=a, eias=p.ponto('pelve', G([-129, -139 + 70, 943.])), pubis=p.ponto('pelve', G([-16, -100, 868.])), art=f(ART)[4])
    if q == 'b':
        deita(p, 6); membro(p, 'R', coxa=(.86, -.02, .50), perna=(.88, .02, -.46), pe=(.70, -.12, .62)); poe(p); J = p.junta('perna.R'); u = un(p.junta('pe.R') - J); S = cena_(820, 820, (J[0] + 26, J[1], J[2] - 34), 8, 16, 520); ex = medico(N3); H = {}
        for l, s in (('L', -1), ('R', 1)):
            e = d if l == 'L' else ex; a, n = pele_perto(p, 'perna.R', tuple(p.cab[p.ix['perna.R']] + G([0, 4., -22.])), (s, 0, 0)); ab = un((-.66, -s * .34, .20)); pousa(e, l, a + G([-8, 0, -8.]), un((.05, s, .05)), un((-.44, 0, -.90)), ab, folga=20, flex={'indicador': (10, 28, 16), 'medio': (12, 30, 18), 'anelar': (14, 32, 18), 'minimo': (16, 34, 20)}, polegar=(4, 8, 6, 0), abre=2, braco=ab); aponta_dedo(e, l, 'polegar', un((-.62, -s * .42, .66))); H[l] = a; print(l, a.round(), n.round(2), e.junta(f'medio3.{l}', True).round(), e.junta(f'polegar3.{l}', True).round())
        ele(S, p, ('short',), cabelo=False, so=lambda p: (p.a0[:, 2] < 900) & (p.a0[:, 0] < 0) & sem_braco(p), mais=pe.junta(*mais)); so_antebraco(S, d, 'L', .0, **QK); so_antebraco(S, ex, 'R', .0, **QK); moveis(S, maca(-930, 960, 797, larg=640, gros=96)); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); pe.por_dentro(S, ossos_pose_(p, 'R'), 'osso', .32, on, livre=lv); arteria_de(S, p, ('femoralR', 'tibialR')); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i116b', reduz=int(820 * ESC)); anota('i116b', pol=d.junta('polegar3.L', True), dedos=d.junta('medio3.L', True), dorso=d.junta('medio1.L'), fossa=p.ponto('perna.R', p.cab[p.ix['perna.R']] + G([0, 52, 6.])))
    if q == 'c':
        de_pe(p, .10); f = leva(p, 'R'); at = f(ART); n = un((1, .22, .0)); a = raio(p, at[21] + G([0, 1., 4.]), n); print('tib', a.round(), n.round(2), 'art', at[20:23].round().tolist()); tres(d, 'L', a, n, (-.42, -.90, -.10), un((-.16, -.92, -.30)), folga=6., flex={'indicador': (-8, 0, 4), 'medio': (-3, 2, 4), 'anelar': (-6, 2, 4), 'minimo': (6, 10, 6)}, polegar=(10, 10, 8, -6)); S = cena_(820, 820, (a[0], a[1] + 14, a[2] + 34), 84, 8, 360); ele(S, p, (), so=so_perna('R', 420), cabelo=False, mais=pe.junta(*mais)); so_antebraco(S, d, 'L', .0, **QK); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); pe.por_dentro(S, pe.ossos(p, 'R', ('tibia', 'fibula', 'talus', 'calcaneo')), 'osso', .34, on, livre=lv); pe.por_dentro(S, [fio('art', alisa_(at, 3), (6.2, 6.0, 5.6, 5.2, 4.8, 4.0, 3.4, 3.2))], 'art_v', .95, on, linha=1., livre=lv); cena.moldura(S.F, lados='ced', amp=.03); S.salva('i116c', reduz=int(820 * ESC)); t = p.cab[p.ix['pe.R']]; anota('i116c', alvo=a, mal=p.ponto('pe.R', G([t[0] + 34, t[1] - 2, t[2] + 4])), calc=p.ponto('perna.R', G([t[0], t[1] + 52, t[2] + 60])), art=at[17])
    if q == 'd':
        de_pe(p, .10); U = pe.PES['male']['unhas']; m1, m2 = G(U[0][0]), G(U[1][0]); j = p.cab[p.ix['pe.R']]; w = p.ponto('pe.R', G([-(abs(m1[0]) + abs(m2[0])) / 2 + 12., m1[1] + 50., 24.])); f = leva(p, 'R'); ta, dp = f(linha('FJ2065', 10)), f(linha('FJ2073', 6, 1)); ped = alisa_(np.vstack([ta[2:], dp, [.5 * (dp[-1] + w)], [w]]), 2); n = un((-.10, -.30, 1)); a = raio(p, .50 * dp[-1] + .50 * w, n); print('ped', a.round(), n.round(2), dp.round().tolist(), w.round()); tres(d, 'R', a, n, (.84, -.40, -.26), un((.90, -.34, -.10)), folga=6., flex={'indicador': (-8, 0, 4), 'medio': (-3, 2, 4), 'anelar': (-6, 2, 4), 'minimo': (6, 10, 6)}, polegar=(4, 6, 6, 0)); S = cena_(820, 820, (a[0] + 6, a[1] + 8, a[2] + 26), -14, 44, 360); ele(S, p, (), so=so_perna('R', 420), cabelo=False, mais=pe.junta(*mais)); so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); pe.por_dentro(S, pe.ossos(p, 'R', ('tibia', 'fibula', 'talus', 'calcaneo')), 'osso', .24, on, livre=lv); pe.por_dentro(S, [fio('ped', ped, (4.6, 4.2, 3.8, 3.4, 3.0))], 'art_v', .95, on, linha=1., livre=lv); cena.moldura(S.F, lados='ceb', amp=.03); S.salva('i116d', reduz=int(820 * ESC)); anota('i116d', alvo=a, m1=p.ponto('pe.R', G([m1[0], j[1] - 80., 30.])), art=ped[4])


def ossos_pose_(p, l): return pe.ossos_pose(p, l, ('femur', 'patela', 'tibia', 'fibula'))


def cor_palma(p, l, modo):
    """palma corada (1) ou pálida com placas (2)"""
    b = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); h = p.cab[p.ix['mao.' + l]].astype(float); e = un(p.cau[p.ix['antebraco.' + l]].astype(float) - p.cab[p.ix['antebraco.' + l]]); val = (np.where(b > .3, 1., 0) * P.sobe((p.a0 - h) @ e, -4, 18)).astype(np.float32)
    from i_resp import campo
    g_ = campo(p, val, '#000000', 1.)
    def f(c, T, A, sk):
        m = 1 - g_(np.ones_like(c), T, A, sk)[..., 0]
        if modo == 1: k = (m * .34)[..., None]; return c * (1 - k * (1 - P.hexa('#EE7A6C')))
        L = c.max(-1, keepdims=True) * .5 + .5 * c.mean(-1, keepdims=True); k = (m * .82)[..., None]; c = c * (1 - k) + k * np.clip(L * .90 + .14, 0, 1) * P.hexa('#FCF4EA'); z = nuvem(A); pl = P.sobe(z, .30, .85) * m; return c * (1 - (pl * .52)[..., None] * (1 - P.hexa('#E8786A')))
    return f


def s117(q):
    p = paciente(N3); d = medico(N3); l = 'R'; w0 = G([0, 0, 0.]); membro(p, l, braco=(0, 0, 1), antebraco=(0, 0, 1)); mao(p, l, (0, 0, 1), (0, -1, 0))
    if q == 'a': dedos(p, l, {'indicador': (82, 98, 62), 'medio': (84, 100, 64), 'anelar': (86, 100, 64), 'minimo': (86, 98, 62)}, (28, 34, 40, 34), abre=0)
    else: dedos(p, l, {'indicador': (6, 10, 6), 'medio': (5, 10, 6), 'anelar': (7, 12, 7), 'minimo': (10, 14, 8)}, (4, 4, 6, 0), abre=4)
    p.base = (p.base[0], p.base[1] - p.junta('mao.R')); p.T = None; J = p.junta; AR = {k: v for k, v, f in arterias.arvore(p, .9) if k in ('radialR', 'ulnarR')}; r = AR['radialR']; al = r[np.abs(r[:, 2] + 34) < 5].mean(0); v = p.pele()[0]; k = np.hypot(v[:, 0] - al[0], v[:, 2] - al[2]) < 7; y = v[k][:, 1].min(); alvo = G([al[0], y, al[2]]); print('radial', al.round(), 'pele y', y.round(1), 'ulnar', AR['ulnarR'][np.abs(AR['ulnarR'][:, 2] + 34) < 5].mean(0).round())
    polegar_em(d, 'R', alvo, un((-.90, .0, .42)), un((.10, -1, .05)), un((-.80, .30, .52)), folga=6., flex={'indicador': (30, 40, 24), 'medio': (32, 42, 24), 'anelar': (34, 44, 26), 'minimo': (36, 46, 28)}, polegar=(4, 6, 4, 0)); S = cena_(620, 860, (8, 0, 36.), 0, 0, 262)
    ele(S, p, (), so=so_braco('R', .30), cabelo=False, mais=(cor_palma(p, l, {'b': 1, 'c': 2}[q]) if q != 'a' else None)); so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); m1, m2, m3, m5, h = J('indicador1.R'), J('medio1.R'), J('anelar1.R'), J('minimo1.R'), J('mao.R'); lin = lambda k: G([AR[k][np.abs(AR[k][:, 2] - z) < 6].mean(0) for z in np.arange(-150, -6, 16.) if (np.abs(AR[k][:, 2] - z) < 6).any()]); ra, ul = lin('radialR'), lin('ulnarR'); ini = 0
    pc = [fio('ra', alisa_(ra), (3.2, 3.)), fio('ul', alisa_(ul), (3.2, 3.))]
    if q != 'a':       # arco da palma e ramos dos dedos
        L_ = lambda a, b, t: a + (b - a) * t; M = lambda s, t: L_(L_(ul[-1], m5, t), L_(ra[-1], m1, t), s); arco = alisa_(G([M(0, 0), M(.0, .28), M(.08, .48), M(.27, .60), M(.52, .62), M(.77, .52), M(.93, .30), M(1., .10), M(1, 0)]), 1); pc.append(fio('arco', arco, (3.0, 2.8, 2.8, 2.6)))
        for s_, t_, e_ in ((.14, .53, .17), (.42, .61, .50), (.68, .56, .80)): pc.append(fio(f'r{len(pc)}', [M(s_, t_), M(.5 * (s_ + e_), .80), M(e_, 1.02)], (2.2, 1.9)))
    if q == 'c':       # ulnar fechada: some a cor depois do ponto
        n = len(ul) // 2; pc[1] = fio('ul', alisa_(ul[:n + 1]), (3.2, 3., 1.2)); pe.por_dentro(S, [fio('ulx', alisa_(np.vstack([ul[n:], arco[1:4]])), (1.6, 1.5, 1.5))], 'cinza_a', .85, on, linha=1., livre=lv); pc = pc[:2] + []
    pe.por_dentro(S, pc, 'art_v', .92, on, linha=1., livre=lv); cena.moldura(S.F, lados='b', amp=.03); S.salva('i117' + q, reduz=int(620 * ESC)); anota('i117' + q, pol=d.junta('polegar3.R', True), ra=ra[2], ul=ul[3], palma=.5 * (h + m2) if q != 'a' else h, alto=J('medio3.R', True))


P.CORES['cinza_a'] = ['#D9CFC6', '#AFA298', '#83766D', '#564B45', '#332B28']


def sola(p, l='R'):
    """direção do pé (tornozelo aos dedos) e normal da sola, para fora"""
    e = un(p.junta(f'artelhos.{l}') - p.junta(f'pe.{l}')); u = un(p.junta(f'pe.{l}') - p.junta(f'perna.{l}')); return e, un(u - (u @ e) * e)


def raio(p, o, n):
    """ponto da pele na reta que sai de o (dentro do corpo) na direção n"""
    import trimesh
    v, f = p.pele(); loc, _, _ = trimesh.Trimesh(v, f, process=False).ray.intersects_location([G(o, float)], [un(n)]); t = (loc - G(o, float)) @ un(n); t = np.where(t > 0, t, 1e9); return loc[t.argmin()]


def s128(q):
    p = paciente(N3); d, e2 = medico(N3), medico(N3); pe.esculpe(p); mais = [pe.detalhes(p, .6)]; so_ = lambda p: (p.a0[:, 2] < 900) & (p.a0[:, 0] < 0) & sem_braco(p); deita(p, 6); mv = maca(-930, 960, 797, larg=640, gros=96)
    if q == 'a':
        membro(p, 'R', coxa=(1, -.04, .03), perna=(1, -.02, .0), pe=(-.34, -.10, 1.)); poe(p); J = p.junta; c = .5 * (J('perna.R') + J('pe.R')); S = cena_(900, 760, (c[0] + 50, c[1], c[2] + 50), 6, 14, 760)
        e, n = sola(p); k = p.cab[p.ix['perna.R']]; t, j = J('artelhos.R'), J('pe.R'); a = raio(p, t - e * 8, n); print('sola', a.round(), n.round(2)); ab = un((-.90, .26, .16)); pousa(d, 'R', a - e * 22, n, un(e + G([0, .10, 0])), ab, folga=19, flex=(8, 12, 8), polegar=(4, 6, 6, 0), abre=3, braco=ab); H = [(d, 'R')]; pts = dict(sola=a, dorso=d.junta('medio1.R'), pant=p.ponto('perna.R', G([k[0], k[1] + 52, k[2] - 120])), veia=p.ponto('perna.R', G([k[0], k[1] + 12, k[2] - 170])), dedos=J('artelhos.R', True))
    if q == 'b':
        membro(p, 'R', coxa=(.62, -.03, .78), perna=(.46, .02, -.88), pe=(1, -.14, -.02)); poe(p); J = p.junta; c = .5 * (J('perna.R') + J('pe.R')); S = cena_(900, 760, (c[0] - 20, c[1] - 30, c[2] + 10), 62, 10, 700); k = p.cab[p.ix['perna.R']]; o = p.ponto('perna.R', G([k[0], k[1] + 22, k[2] - 128])); u = un(J('pe.R') - J('perna.R')); n = un(G([-1, -.40, 0]) - (G([-1, -.40, 0]) @ u) * u); a = raio(p, o, n); f_ = un(np.cross(n, u)); f_ = f_ if f_[1] > 0 else -f_; print('pant', a.round(), n.round(2), f_.round(2)); ab = un((.10, .90, .22)); pousa(d, 'L', a - f_ * 50, n, f_, ab, folga=16, flex={'indicador': (18, 34, 20), 'medio': (20, 36, 22), 'anelar': (22, 38, 22), 'minimo': (24, 40, 24)}, polegar=(4, 8, 6, 0), abre=3, braco=ab); aponta_dedo(d, 'L', 'polegar', un((.72, .56, .40))); H = [(d, 'L')]; pts = dict(mao=a, pant=o, tib=J('perna.R'), pe=J('pe.R'))
    if q == 'c':
        membro(p, 'R', coxa=(.88, -.03, .48), perna=(.93, .0, -.36), pe=(.20, -.12, 1)); poe(p); J = p.junta; c = .5 * (J('perna.R') + J('pe.R')); S = cena_(900, 760, (c[0] + 20, c[1], c[2] + 4), 4, 8, 700); k = p.cab[p.ix['perna.R']]; o = p.ponto('perna.R', G([k[0], k[1] + 22, k[2] - 132])); u = un(J('pe.R') - J('perna.R')); n = un(G([0, -.10, -1]) - (G([0, -.10, -1]) @ u) * u); a = raio(p, o, n); print('pant', a.round(), n.round(2)); ab = un((-.46, .74, .50)); pousa(d, 'L', a + u * 26, n, -u, ab, folga=19, flex=(6, 12, 8), polegar=(4, 8, 6, 0), abre=2, braco=ab); aponta_dedo(d, 'L', 'polegar', un(-u * .5 + G([0, -.05, .85]))); H = [(d, 'L')]; pts = dict(mao=a, pant=o, tibia=p.ponto('perna.R', G([k[0], k[1] - 22, k[2] - 128])))
    if q == 'd':
        membro(p, 'R', coxa=(1, -.04, .03), perna=(1, -.02, .0), pe=(.06, -.10, 1.)); poe(p); e, n = sola(p); t, j = p.junta('artelhos.R'), p.junta('pe.R'); a = raio(p, .54 * t + .46 * j + G([0, -19, 0]), n); print('sola', a.round(), n.round(2)); polegar_em(d, 'R', a, un((-.05, -.96, .26)), un((1, -.05, .05)), un((-.20, -.90, .34)), folga=7.); S = Palco(int(900 * ESC), int(760 * ESC), G([a[0], a[1] + 40, a[2] - 6]), G([0, 1., 0]), G([-np.sin(.10), 0, np.cos(.10)]), 420); H = [(d, 'R')]; pts = dict(alvo=a, pol=d.junta('polegar3.R', True)); so_ = so_perna('R', 165)
    ele(S, p, ('short',) if q != 'd' else (), cabelo=False, so=so_, mais=pe.junta(*mais)); [so_antebraco(S, x, l, .0, **QK) for x, l in H]; moveis(S, mv); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv)
    if q in 'ac': pe.por_dentro(S, pe.ossos_pose(p, 'R', ('tibia', 'fibula')), 'osso', .30, on, livre=lv)
    if q in 'abc': f = leva(p, 'R'); pe.por_dentro(S, ([fio('pop', alisa_(f(VPOP[6:]), 2), (5.2, 5.))] if q != 'b' else []) + [fio('tv', alisa_(f(VTIB[:-1]), 2), (4.6, 4.2, 3.6)), fio('fv', alisa_(f(VFIB[:-1]), 2), (4.2, 3.6, 3.2))], 'veia_f', .62, on, linha=1., livre=lv)
    cena.moldura(S.F, lados='cbed', amp=.025); S.salva('i128' + q, reduz=int(900 * ESC)); anota('i128' + q, **pts)


if __name__ == '__main__': q = sys.argv[1]; {'s116': s116, 's117': s117, 's128': s128}[q[:4]](q[4:])
