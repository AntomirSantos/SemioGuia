"""Cenas refeitas na revisão de anatomia, terceira leva: mãos que entravam na roupa, na maca ou no corpo (2, 5, 8, 15, 26, 31, 102, 204...). uso: i_corrige3.py <nome>"""
from i_corrige2 import *
import expressao as EX
from vestir import veste_pano
from personagens import veste_personagem
CM = ('camiseta', 'legging')


def roupa_(p, roupas, so_pano=True):
    """a roupa vestida como sólido: a mão pousa por cima do pano, sem entrar"""
    cam = veste_pano(p, list(roupas))[0] if p.sexo == 'female' else veste_personagem(p, tuple(roupas), armacao=False, cabelo_=False); V, F, P_ = G(cam.V, float), cam.F, cam.P
    ks = [i for i, n in enumerate(cam.nomes) if any(n.startswith(r) for r in roupas)] if so_pano else list(range(len(cam.nomes))); f = F[np.isin(P_, ks)]; nv = normais(V, F); i = np.unique(f); return Solido(V[i], nv[i])


def alto_(sol, xy, raio=14.):
    """ponto mais alto do pano sobre (x, y) e a direção média para fora"""
    m = np.hypot(sol.v[:, 0] - xy[0], sol.v[:, 1] - xy[1]) < raio; i = np.nonzero(m)[0]; a = sol.v[i[sol.v[i, 2].argmax()]]; k = sol.K.query_ball_point(a, 44.); return a, un(sol.n[k].mean(0))


def na_coxa(p, l, roupas, u=.62, lado=0., giro=-.10, cone=34, sol=None, **k):
    """mão aberta pousada na própria coxa, por cima da roupa"""
    s = 1 if l == 'L' else -1; A, B = p.junta(f'coxa.{l}'), p.junta(f'perna.{l}'); D = un(B - A); E = un(np.cross(D, [0, 0, 1.])); E = E * (1 if E @ (p.junta(f'braco.{l}') - p.junta('torax')) > 0 else -1); sol = sol or roupa_(p, roupas); a, n = alto_(sol, ((1 - u) * A + u * B + E * lado)[:2])
    r = mao_em(p, l, sol, a, un(n + G([0, 0, .6])), un(D + E * giro), cone=cone, ini=(-8., 2., 2.), lim=(36, 42, 26), po=(3, 4, 5, -8), abre=3, **k); med_(p, l); return r


def c2a():
    """inspeção: as mãos do médico quietas ao lado do corpo, só o olhar"""
    S = cena_(640, 640, (-60, -330, 890), 62, 6, 2020); p, d = mulher(NV), medico(NV); na_beira(p, braco=False); AR.OLHO = None; sol = roupa_(p, CM); [na_coxa(p, l, CM, E_('U', .74), sol=sol) for l in 'LR']; AR.olha(S); em_pe(d, (-60, -1080), (.12, 1), lombar=3, torax=3, pescoco=5, cabeca=5)
    if ME: return
    ela(S, p, CM); moveis(S, maca_beira()); dr(S, d, grosso=1.4, **QK); moveis(S, sapatos(d)); S.pinta(luz=LZ_); chao_som(S, [d], [(x, 80 + s * 260, 60) for x in (-330, 330) for s in (-1, 1)]); S.salva('i2a' + SUF, reduz=640); anota('i2a' + SUF, olho=d.junta('cabeca', True))


def c2d():
    """ausculta das costas: a peça na pele; a outra mão do médico apoiada na maca"""
    S = cena_(640, 640, (-60, -20, 1010), 120, 8, 1720); p, d = paciente(NV), medico(NV); na_beira(p, incl=10, braco=False); AR.OLHO = None; sol = roupa_(p, ('calca',)); [na_coxa(p, l, ('calca',), .74, sol=sol) for l in 'LR']; AR.olha(S); em_pe(d, (E_('DX', -500), E_('DY', 330)), (.80, -.60), lombar=12, torax=8, pescoco=6, cabeca=8)
    a, n = pele_perto(p, 'torax2', (-62, 0, 1262), (-.15, 1, 0)); n = plano_(p, a, 40.); pega_esteto(d, 'R', a, n, (E_('PX', .15), 0, 1), cone=50); alvo = G([E_('MX', -190), E_('MY', 330), 800.]); AR.assenta(d, 'L', 800., alvo, G([0, 0, 1.]), un((E_('MU', .75), E_('MV', -.6), 0)), flex=RETA, polegar=(3, 4, 4, -6), abre=2); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, maca_beira(x0=-260, x1=580, degrau=False) + esteto_ouvidos(d, a, n, (0, 0, -120), 1.35)); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); S.salva('i2d' + SUF, reduz=640)


RETA = {'indicador': (-21, -9, -3), 'medio': (-18, -8, -4), 'anelar': (-19, -8, -3), 'minimo': (-14, -4, 0)}


def c8c():
    """três travesseiros: ela só respira deitada com o tronco erguido; as mãos abertas pousadas na barriga"""
    p = mulher(NV); z = 640.; deita(p, 40, z=z, x=140); S = cena_(900, 640, (-120, 0, 900), 0, 7, 1960); tr = []; AR.OLHO = None; sol = roupa_(p, CM)
    for l, s in (('R', -1), ('L', 1)): a = p.ponto('lombar', G([s * 34, -118, 1046 - 40 * (l == 'L')])); f = un(p.ponto('lombar', G([s * 34, -218, 1046.])) - p.ponto('lombar', G([s * 34, -118, 1046.]))); j = np.linalg.norm(sol.v - (a + f * 10), axis=1).argmin(); mao_em(p, l, sol, sol.v[j], f, (.20, -s * 1, -.15), cone=46, ini=(-8., 2., 2.), lim=(30, 34, 20), po=(3, 4, 5, -8), abre=3)
    med_(p, 'L', 'R')
    if ME: return
    c = p.ponto('torax2', G([0, 100, 1290.]))
    for dx, dz, a, w in ((60, 78, 6, 520), (-20, 190, 20, 470), (-70, 320, 34, 430)): r = rot((0, 1, 0), a); t = travesseiro(0, 0, 0, tam=(w, 620, 150))[0][1]; tr += [('travesseiro', (t[0] @ r.T + G([c[0] + dx - 60, 0, z + dz - 40]), t[1]))]
    q_ = [(l, EX.palpebra(p, l, fecha=1.)) for l in 'LR']; ela(S, p, CM); moveis(S, maca(-930, 930, z - 3, larg=900, y=0, gros=190, pes=False) + [('madeira', bloco((0, 0, z - 250), (1900, 940, 120), 12, n=6)), ('madeira', bloco((-965, 0, 780), (50, 960, 760), 12, n=6))]); moveis(S, tr); S.pinta(luz=LZ_)
    [EX.olho_fechado(S, p, l, q) for l, q in q_]; cena.moldura(S.F, lados='bd', amp=.02); S.salva('i8c' + SUF, reduz=900); anota('i8c' + SUF, cab=p.junta('cabeca', True))


def c26a():
    """ortopneica: sentada na beira, tronco à frente, pés no chão, mãos apoiadas nos joelhos"""
    p = mulher(NV); na_beira(p, z=455., incl=E_('IN', 34), y=-150, abre=.20, braco=False); [membro(p, l, pe=(s * .16, -1, -.20)) for l, s in (('L', 1), ('R', -1))]; zb = -float(p.pele()[0][:, 2].min()); p.base = (p.base[0], p.base[1] + G([0, 0, zb])); p.T = None; zc = 455 + zb; p.dobra('pescoco', ('x', -8)); p.dobra('cabeca', ('x', -6))
    S = cena_(640, 640, (20, -40, 640), 48, 7, 1500); AR.OLHO = None; sol = roupa_(p, CM); [na_coxa(p, l, CM, E_('U', .84), sol=sol) for l in 'LR']
    if ME: return
    ela(S, p, CM); moveis(S, maca(-470, 560, zc, larg=700, y=150, gros=150, chao_=0.)); S.pinta(luz=LZ_); chao_som(S, [p], [(x, 150 + s * 290, 60) for x in (-400, 490) for s in (-1, 1)]); cena.moldura(S.F, lados='d', amp=.02); S.salva('i26a' + SUF, reduz=640)


def c26b():
    """genupeitoral: de joelhos, tronco dobrado sobre as coxas, testa no travesseiro baixo e palmas abertas ao lado da cabeça"""
    p = paciente(NV); p.cos_ = E_('CS', 975); a = np.radians(E_('AP', -4)); up = G([-np.cos(a), 0, -np.sin(a)]); back = G([-np.sin(a), 0, np.cos(a)]); left = np.cross(back, up); corpo_em(p, np.stack([left, back, up], 1)); p.dobra('lombar', ('x', E_('LO', 22))); p.dobra('torax', ('x', E_('TO', 14))); p.dobra('torax2', ('x', E_('TC', 6))); p.dobra('pescoco', ('x', E_('PE', -14))); p.dobra('cabeca', ('x', E_('CA', -8)))
    CO = E_('CO', 40); c_, s_ = np.cos(np.radians(CO)), np.sin(np.radians(CO)); L2 = [(l, 1 if left[1] * s > 0 else -1) for l, s in (('L', 1), ('R', -1))]
    for l, sy in L2: membro(p, l, coxa=(-c_, sy * E_('AB', .16), -s_), perna=(1, -sy * .03, -.02), pe=(1, sy * .02, -.30)); membro(p, l, braco=(-.80, sy * .55, -.10), antebraco=(-.96, -sy * .10, -.10)); mao(p, l, (-1, -sy * .10, 0), (0, 0, -1)); dedos(p, l, RETA, (3, 4, 4, -6), abre=1)
    p.T = None; v = p.pele()[0]; q = np.isin(p.wi[:, 0], [p.ix[f'{o}.{l}'] for o in ('perna', 'pe') for l in 'LR']); p.base = (p.base[0], p.base[1] + G([40 - float(p.junta('pelve')[0]), 0, 640. - float(v[q, 2].min())])); p.T = None; h = p.junta('cabeca'); f_ = p.ponto('cabeca', G([0, -147, 1612.])); print('   testa', f_.round(), 'cabeça', h.round(), 'joelho', p.junta('perna.R').round(), 'quadril', p.junta('coxa.R').round())
    S = cena_(640, 640, (E_('CX', -60), 0, 760), E_('AZ', 14), E_('EL', 12), E_('LG', 1500)); AR.OLHO = None
    for l, sy in L2: AR.assenta(p, l, 640., G([float(h[0]) - E_('MX', 150), sy * E_('MY', 190), 640.]), G([0, 0, 1.]), un((-1, -sy * .12, 0)), flex=RETA, polegar=(3, 4, 4, -6), abre=1, livre=lambda c, w: 6. * max(640. + E_('CB', 50) - float(c[2]), 0.))
    med_(p, 'L', 'R')
    if ME: return
    ele(S, p, ('short',), oculos=False); alto = max(float(f_[2]) - 640 - 6, 24); moveis(S, maca(-760, 700, 637, larg=760, y=0, gros=130, chao_=0.) + travesseiro(float(f_[0]) + 10, 634, 0, tam=(300, 400, alto))); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.015); S.salva('i26b' + SUF, reduz=640)


def estica(p, l):
    """braço na mesma linha do antebraço, sem mexer no antebraço nem na mão: assim a manga sai inteira pela borda do quadro. usar um corpo para cada mão"""
    from pessoa import _g
    Ra, w = p._fk()[0][p.ix['antebraco.' + l]].copy(), p.junta('mao.' + l).copy(); e = un(w - p.junta('antebraco.' + l)); membro(p, l, braco=e); p.R['antebraco.' + l] = _g(p, 'antebraco.' + l).T @ Ra; p.T = None; p.base = (p.base[0], p.base[1] + w - p.junta('mao.' + l)); p.T = None; return p


def c8b():
    """para no meio da escada: uma mão segura o corrimão à frente, a outra aberta no peito"""
    import boca3d as B3
    DG, LG = 170., 290.; S = cena_(640, 800, (150, 0, 1050), -8, 5, 1880); p = mulher(NV); D = dir_((1, 0.)); corpo_em(p, vira((1, 0.))); nd = 5; x0 = -420
    esc = [('parede2', bloco((x0 + LG * i + 700, 0, DG * (i + .5)), (1400, 720, DG), 5, n=4)) for i in range(nd)]; cor_ = [('madeira', cano([(x0 + LG * i + LG * .5, 330, DG * (i + 1)), (x0 + LG * i + LG * .5, 330, DG * (i + 1) + 830)], 13, n=8)) for i in range(nd)]; A, B = G([x0 + LG * .1, 330, DG * .6 + 850]), G([x0 + LG * (nd - .1), 330, DG * (nd - .1 + .5) + 850]); cor_ += [('madeira', cano([A, B], 24, n=10))]
    tronco_(p, 10, 8, 4, 6); mem = dict(coxa=D(.03, -.10, -1), perna=D(0, .10, -1), pe=D(.10, -1, -.32)); membro(p, 'L', **mem); membro(p, 'R', coxa=D(-.03, -.02, -1), perna=D(0, .06, -1), pe=D(-.10, -1, -.32)); q_ = p.junta('artelhos.L'); p.base = (p.base[0], p.base[1] + G([x0 + LG * 2 + 150 - q_[0], -q_[1] + 60, DG * 3 + 16 - q_[2]])); p.T = None
    AR.olha(S); u = un(B - A); t = (float(p.junta('pelve')[0]) + E_('CR', 430) - A[0]) / (B - A)[0]; c = A + (B - A) * t; v_ = un(G([0, 0, 1.]) - u * u[2]); vt, ft = cano([c + u * x for x in np.arange(-170, 171, 5.)], 24, n=36); tr = solido((vt, np.asarray(ft)[:, ::-1])); mao_em(p, 'L', tr, c + v_ * 24, un(v_ - G([0, E_('CV', .25), 0])), un(u * E_('CU', .75) + G([0, E_('CY', .66), 0])), cone=50, ini=(E_('I1', -24), 0., 0.), lim=(84, 92, 60), po=(4, 6, 6, 10), abre=2, polegar=((.60, .66, .45), (.80, .30, .52), (.88, .0, .48)))
    sol = roupa_(p, CM); a = p.ponto('torax2', G([E_('PX', 14), -150, E_('PZ', 1268)])); j = np.linalg.norm(sol.v - a, axis=1).argmin(); a = sol.v[j]; n = un(sol.n[sol.K.query_ball_point(a, 50.)].mean(0)); mao_em(p, 'R', sol, a, n, D(1, -.1, .42), cone=46, ini=(-8., 2., 2.), lim=(30, 34, 20), po=(3, 4, 5, -8), abre=3); med_(p, 'L', 'R')
    if ME: return
    for s in (1, -1): EX.move(p, (s * 13, 1554), (11, 8), (0, 0, 2.6)); EX.move(p, (s * 24, 1465), (9, 7), (0, 0, -.6))
    B3.abre(p, 4.); ela(S, p, CM, mais=B3.pinta_mucosa(p)); moveis(S, esc); moveis(S, cor_); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.03); S.salva('i8b' + SUF, reduz=640); anota('i8b' + SUF, cab=p.junta('cabeca', True), peito=p.junta('torax2'))


def c5():
    """consulta: ele conta, o médico olha para ele e anota no bloco pousado nas coxas"""
    from i_gente1 import bloco_notas
    S = cena_(1200, 800, (0, 0, 660), 0, 7, 2300); p, d = paciente(NV), medico(NV); fp, fd = (1, -.46), (-1, -.46); Dp, Dd = dir_(fp), dir_(fd); z = na_cadeira(p, (-660, 0), fp, incl=2, gira=4, cabeca=2); na_cadeira(d, (660, 0), fd, incl=13, pescoco=-4, cabeca=-3, gira=-4); AR.OLHO = None
    braco_(p, 'R', Dp, (-.30, -.28, -1), (-.10, -1, .42), (.10, -1, .30), (.55, .1, 1), {'indicador': (14, 12, 6), 'medio': (20, 18, 9), 'anelar': (26, 26, 12), 'minimo': (30, 30, 14)}, (6, 6, 6, 0), abre=5); na_coxa(p, 'L', ('camiseta', 'calca'), .60)
    jo = .5 * (d.junta('perna.L') + d.junta('perna.R')); qd = .5 * (d.junta('coxa.L') + d.junta('coxa.R')); co = .62 * jo + .38 * qd + G([0, 0, 92]); nb_ = un(Dd(.10, .20, 1)); pec = bloco_notas(co, Dd(.0, -1, .1), nb_, (212, 285, 10)); ex, ey = un(Dd(1, 0, 0) - nb_ * (Dd(1, 0, 0) @ nb_)), un(Dd(0, 1, 0) - nb_ * (Dd(0, 1, 0) @ nb_))
    gx, gy = np.meshgrid(np.arange(-106, 107, 5.), np.arange(-142, 143, 5.)); pl = co + nb_ * 6 + gx.ravel()[:, None] * ex + gy.ravel()[:, None] * ey; ca = roupa_(d, ('pijama', 'calca')); sol = Solido(np.vstack([pl, ca.v]), np.vstack([np.tile(nb_, (len(pl), 1)), ca.n])); AR.olha(S)
    mao_em(d, 'L', sol, co + nb_ * 6 + ex * E_('LX', 88) + ey * E_('LY', 78), nb_, -ey * .9 - ex * E_('LG', .2), cone=50, ini=(-6., 4., 3.), lim=(36, 42, 26), po=(3, 4, 5, -8), abre=2)
    pt = co + nb_ * 7 - ex * E_('RX', 30) - ey * E_('RY', 60); pi, di = AR.pinca_bem(d, 'R', pt + un(nb_ + ey * .5 + ex * .1) * 40, un(-ey * E_('A1', .8) - nb_ * E_('A2', .4) + ex * E_('A3', .35)), un(ex * E_('P1', .35) - nb_ * E_('P2', .9))); med_(d, 'L', 'R'); print('   ponta da caneta', ((pi - di * 40 - co) @ nb_).round(1), 'pinça', (pi - co).round(1))
    if ME: return
    q = pi - di * ((pi - co) @ nb_ - 6) / (di @ nb_); pec += [('preto', cano([q, q + di * 132], 4.6, n=8))]
    ele(S, p, ('camiseta', 'calca')); dr(S, d, grosso=1.4, corte=915., **QK); moveis(S, cadeira(-660, 0, z, frente=(*fp, 0)) + cadeira(660, 0, z, frente=(*fd, 0)) + pec + sapatos(d) + sapatos(p)); S.pinta(luz=LZ_); chao_som(S, [p, d], [(x + a, b, 60) for x in (-660, 660) for a in (-180, 180) for b in (-180, 180)]); S.salva('i5' + SUF, reduz=1200)
    anota('i5' + SUF, olho_p=p.junta('cabeca') + G([0, 0, 70]), olho_d=d.junta('cabeca') + G([0, 0, 70]), cab_p=p.junta('cabeca', True), cab_d=d.junta('cabeca', True))


def c15():
    """primeiro os dedos, depois o estetoscópio: a mão esquerda do médico sente o pulso radial com dois dedos, a direita infla o manguito"""
    from i_bracos import veste, anel_membro, curva, pera, tubo_var, Vista
    W, H = 960, 640; p = paciente(NV); de_pe(p, 0); membro(p, 'L', braco=(1, 0, 0), antebraco=(1, 0, .02)); mao(p, 'L', (1, 0, .02), (0, 0, 1)); dedos(p, 'L', {'indicador': (6, 14, 8), 'medio': (8, 18, 10), 'anelar': (12, 22, 12), 'minimo': (16, 26, 14)}, (4, 5, 6, 0), abre=2); o, c, m = p.junta('braco.L'), p.junta('antebraco.L'), p.junta('mao.L'); e = un(m - o); t_ = p.junta('polegar2.L') - m; t_ = t_ - (t_ @ e) * e; t_[2] = 0; t_ = un(t_); n = G([0, 0, 1.])
    S = cena_(W, H, .5 * (o + m) + G([66, 0, -8]) + t_ * 104, 180, 62, 690); mesa = min(c[2], m[2]) - 40; L1, L2 = np.linalg.norm(c - o), np.linalg.norm(m - c); w1, w2 = o + e * .27 * L1, o + e * .78 * L1
    P1 = [o + e * .06 * L1 - t_ * 26 + n * 14, o + e * .25 * L1 - t_ * 22 + n * 20, o + e * .5 * L1 - t_ * 18 + n * 26, o + e * .76 * L1 - t_ * 12 + n * 30, c - e * 6 - t_ * 3 + n * 33]; P2 = [c - e * 6 - t_ * 3 + n * 33, c + e * .16 * L2 + t_ * 4 + n * 32, c + e * .45 * L2 + t_ * 16 + n * 28, c + e * .75 * L2 + t_ * 18 + n * 21, m + t_ * 17 + n * 15, m + e * 14 + t_ * 22 + n * 10]
    AR.olha(S); d = medico(NV); em_pe(d, (float(m[0]) + E_('DX', -150), float(m[1]) + E_('DY', 520)), (E_('FX', 0), -1), lombar=10, torax=6, z=mesa - E_('DZ', 900)); sp = so_membro(p, 'L'); al, fo = pele_perto(p, 'antebraco.L', p.cau[p.ix['antebraco.L']], (0, -1, 0)); q = m - e * E_('RE', 26) + t_ * 18; i = np.argmin(np.linalg.norm(sp.v[:, :2] - q[:2], axis=1) - sp.v[:, 2] * .5); alvo = sp.v[i]; fora = un(n + t_ * E_('FT', .45))
    lv = lambda c_, w_: 5. * max(mesa + 52 - float(c_[2]), 0.) + 5. * max(mesa + 46 - float(w_[2]), 0.)
    dois_dedos(d, 'L', sp, alvo, fora, un(-t_ * .95 + e * E_('PE', .12) - n * .2), cone=30, polegar=POLG, nome='pulso', livre=lv)
    d2 = medico(NV); em_pe(d2, (float(m[0]) + E_('DX', -150), float(m[1]) + E_('DY', 520)), (E_('FX', 0), -1), lombar=10, torax=6, z=mesa - E_('DZ', 900))
    pb = w2 + t_ * E_('BT', 150) + e * E_('BE', 6) + G([0, 0, mesa + E_('BZ', 86) - w2[2]]); fe = un(e * .96 - t_ * E_('B1', .20)); bu = pera(pb - fe * 46, fe, 100., 26.); sb = solido(*[x[1] for x in bu if len(x[1][0]) > 400]); mao_em(d2, 'R', sb, pb - n * 26 + t_ * E_('PT', 4), un(-n + t_ * E_('PN', .25)), un(-t_ + e * E_('PE2', .10)), cone=40, ini=(16., 26., 12.), lim=(76, 92, 60), po=(10, 10, 10, 10), abre=1, polegar=((.49, .39, .78), (.34, -.17, .93), (.77, -.29, .58)), livre=lv); med_(d, 'L'); med_(d2, 'R'); estica(d, 'L'); estica(d2, 'R')
    if ME: return
    cam = veste_personagem(p, (), so=so_braco('L', .02)); veste(cam, p, 'manguito', anel_membro(p, 'braco.L', .27, .78, 6.5)); cam.fecha(); S.pessoa(p, cam, tecido=lambda k: 'manguito'); moveis(S, [('madeira', bloco((c[0] + 40, c[1] + 40, mesa - 14), (1100, 900, 28), 8, n=6))] + bu)
    s0 = w2 + t_ * 40 + n * 6; moveis(S, [('tubo_pa', curva([s0 + e * -9, s0 + t_ * 34 + n * -26 + e * -9, s0 + t_ * 62 - e * 14 + n * -10, pb - fe * 74 + n * 4, pb - fe * 50], 4.6))]); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]
    S.pinta(luz=LZ_); lv_ = pe.livre_de(S)[0]; art = [('a1', *tubo_var(P1, [4.4, 4.4, 4.2, 4.0, 1.5])), ('a2', *tubo_var(P2, [1.5, 1.5, 1.4, 1.3, 1.2, 1.0]))]; ip = S.cam[0]['cam'].nomes.index('pele'); I_ = Vista(*S.cfg, S.W, S.H).raios(S.cam[0]['cam'])[2]; pe.por_dentro(S, art, 'arteria', .86, None, livre=lv_ & (I_ == ip)); cena.moldura(S.F, lados='cbed', amp=.035)
    anota('i15' + SUF, alvo=alvo, bra=P1[3], cuff=.5 * (w1 + w2), rad=P2[2], fossa=P2[0], sup=P1[0]); S.salva('i15' + SUF, reduz=int(W * ESC))


def c102():
    """piparote: a mão do auxiliar na linha do meio, a mão aberta do médico num flanco e o peteleco no outro"""
    from i_prec_cam import de_cima; from barriga import barriga, sem_bracos
    p, d, a = paciente(NV), medico(NV), mulher(NV); barriga(p, 'globoso', .80); barriga(p, 'batraquio', .35); p.cos_ = 925.; deita(p, 3)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.40, s * 1., -.05), antebraco=(.75, s * .75, -.02)); mao(p, l, (.8, s * .4, -.05), (0, 0, -1)); dedos(p, l, 16, (8, 8, 8, 0))
    U = p.ponto('lombar', G([0, -215, 1035.])); S = de_cima(1000, 800, (U[0] - 44, 0, 960), 776, 4.); v, f = p.pele(); n = normais(v.astype(float), f); tr = np.asarray(sem_bracos(p)); sp = Solido(v[tr > .9], n[tr > .9])
    def acha(x0, alvo, r=40.): k = np.nonzero((np.abs(v[:, 0] - x0) < 22) & (tr > .9))[0]; j = k[(n[k] @ un(alvo)).argmax()]; m = (np.linalg.norm(v - v[j], axis=1) < r) & (tr > .9); return v[j].astype(float), un(n[m].mean(0))
    esq, ne = acha(U[0] + E_('EX', -20), (0, E_('EN', .62), .78), 62.); dirr, nd = acha(U[0] + 26, (0, -.80, .60)); meio, nm = acha(U[0] + 58, (0, 0, 1)); meio[1] = 0; AR.olha(S); em_pe(d, (float(U[0]) + E_('DX', -60), E_('DY', -560)), (E_('FX', .05), 1), lombar=E_('LO', 30), torax=E_('TO', 12), pescoco=4, cabeca=8)
    AR.BAIXO = 0.; mao_em(d, 'L', sp, esq, ne, un((E_('PX', .80), .55, -.30)), cone=46, ini=(-9., -2., 0.), lim=(34, 34, 22), po=(2, 2, 2, -10), abre=2, polegar=POLG, livre=AR.fora_de(sp, 46., .05)); AR.BAIXO = .10; med_(d, 'L'); estica(d, 'L')
    d2 = medico(NV); ab = un((-.10, .95, -.22)); pousa(d2, 'R', dirr, un((0, -.62, .78)), un((-.12, .90, -.34)), ab, folga=4, flex={'indicador': (36, 46, 22), 'medio': (2, 6, 5), 'anelar': (42, 52, 26), 'minimo': (48, 56, 28)}, polegar=(10, 10, 14, 2), abre=2, ponta=True, braco=ab); d2.base = (d2.base[0], d2.base[1] + dirr + nd * 5 - d2.junta('medio3.R', True)); d2.T = None
    ant = un((-.90, -.38, -.22)); membro(a, 'R', braco=ant, antebraco=ant); mao(a, 'R', (-1, 0, -.02), (0, -1, .06), divide=.2); dedos(a, 'R', {k_: (3, 5, 4) for k_ in ('indicador', 'medio', 'anelar', 'minimo')}, (6, 6, 6, -4), abre=0)      # auxiliar: a borda do dedo mínimo encostada na linha do meio
    w0, t0 = a.junta('mao.R'), a.junta('medio3.R', True); R_ = rot((0, 0, 1), np.degrees(np.arctan2(t0[1] - w0[1], -(t0[0] - w0[0])))); a.base = (R_ @ a.base[0], R_ @ a.base[1]); a.T = None
    for _ in range(4): w = a.pele()[0]; m = (np.isin(a.wi[:, 0], [a.ix[k_] for k_ in ('mao.R', 'minimo1.R', 'minimo2.R', 'minimo3.R')])); q_ = w[m]; b_ = q_[q_[:, 2] < q_[:, 2].min() + 9]; a.base = (a.base[0], a.base[1] + (meio + G([-10, 0, -3.]) - G([.5 * (q_[:, 0].min() + q_[:, 0].max()), b_[:, 1].mean(), q_[:, 2].min()]))); a.T = None
    if ME: return
    ele(S, p, ('short',), oculos=True); ela(S, a, (), cabelo=None, so=so_braco('R', -.2)); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'L'), (d2, 'R'))]; moveis(S, maca(-900, 900, 797, larg=640, gros=70)[:1]); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i102' + SUF, reduz=int(1000 * ESC)); anota('i102' + SUF, esq=esq, dir=dirr, meio=meio, aux=a.junta('medio3.R', True))


def c31():
    """circunferência da panturrilha: a pessoa inteira, mãos nas coxas, a fita na parte mais grossa"""
    p = paciente(NV); afina(p, {'coxa': .90, 'perna': .88, 'braco': .90, 'antebraco': .92}); f = (-1, -.12); z = na_cadeira(p, (170, 0), f, incl=4, pescoco=6, cabeca=10, abre=.10); AR.OLHO = None; sol = roupa_(p, ('camiseta', 'short')); [na_coxa(p, l, None, E_('U', .52), sol=sol) for l in 'LR']
    if ME: return
    jo, to = p.junta('perna.L'), p.junta('pe.L'); zz = p.cab[p.ix['perna.L']][2] - 118; pec, marcas, _, _ = pe.fita(p, 'perna.L', zz, meia=8, cauda=0); c = jo + un(to - jo) * 118; S = cena_(640, 860, (30, -60, 640), 0, 5, 1010)
    idoso(S, p, ('camiseta', 'short')); [S.objeto('fita', [(k[0], k[1], k[2], k[3])], None, 'fita', corfun=marcas(S.vi.mm)) for k in pec]; moveis(S, cadeira(170, 0, z, frente=(*f, 0))); S.pinta(luz=LZ_); chao_som(S, [p], [(170 + a, b, 60) for a in (-180, 180) for b in (-180, 180)]); anota('i31' + SUF, fita=c, joelho=jo, tornozelo=to); S.salva('i31' + SUF, reduz=640)


def c70a():
    """deitado: o médico passa o braço direito por cima e pousa o diafragma; o braço do paciente descansa ao lado do corpo"""
    p, d = paciente(NV), medico(NV); deita(p, 4); ao_lado(p); poe(p, 60, 800, 0); S = lado_direito(660, 640, 1420, -190, 985, E_('EL', 16)); AR.olha(S)
    em_pe(d, (E_('DX', -120), E_('DY', -480)), (E_('FX', -.05), 1), lombar=E_('LO', 22), torax=E_('TO', 11), pescoco=2, cabeca=E_('CA', 6)); a, n = pele_perto(p, 'torax', (30, 0, 1240), (0, -1, 0)); n = plano_(p, a, 40.); sp = todo(p); AR.BAIXO = 0.; pega_esteto(d, 'R', a, n, (E_('PX', -.30), 1, -.10), cone=50, livre=AR.fora_de(sp, 46., .05)); AR.BAIXO = .10; med_(d, 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, leito(p, 4) + esteto_ouvidos(d, a, n, (0, -40, 60), 1.35)); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70a' + SUF, reduz=660); anota('i70a' + SUF, alvo=a)


def c113():
    """Giordano: a borda da mão fechada no ângulo costovertebral; a outra mão aberta apoia o ombro"""
    import i_palpa as IP
    from tronco import RINS, VERT, costelas
    p, d, d2 = paciente(NV), medico(NV), medico(NV); p.cos_ = 925.; de_pe(p, .10); [membro(p, l, braco=G([s * .20, -.12, -1.]), antebraco=G([-s * .10, -.62, -.60])) for l, s in (('L', 1), ('R', -1))]; S = cena_(1000, 900, (0, 0, 1205), 180, 4, 640); AR.olha(S)
    a, n = pele_perto(p, 'torax', (-58, 0, 1134), (0, 1, 0)); f = un((.86, -.12, .40)); nn_ = un(G([.42, 0, -.90])); ab = un((.80, -.34, .46)); membro(d, 'R', braco=ab, antebraco=ab); mao(d, 'R', f, nn_); dedos(d, 'R', {k_: (74, 92, 52) for k_ in DED}, (18, 30, 34, 30), abre=0)
    for _ in range(4): w = d.pele()[0]; m = np.isin(d.wi[:, 0], [d.ix[k_] for k_ in ('mao.R', 'minimo1.R', 'minimo2.R', 'minimo3.R')]); q_ = w[m]; b_ = q_[q_[:, 1] < q_[:, 1].min() + 8]; c_ = b_.mean(0); d.base = (d.base[0], d.base[1] + a + n * 4 - G([c_[0], q_[:, 1].min(), c_[2]])); d.T = None
    em_pe(d2, (E_('DX', 330), E_('DY', 470)), (-.35, -1), lombar=6, torax=4); o, _ = pele_perto(p, 'torax2', (E_('OX', 104), 40, E_('OZ', 1352)), (0, 1, .25)); mao_em(d2, 'L', todo(p), o, plano_(p, o, 50.), un((E_('PX', -.28), -.25, E_('PZ', .92))), cone=40, **PALMA, polegar=POLG); med_(d2, 'L'); estica(d2, 'L')
    if ME: return
    ele(S, p, ('calca',), oculos=False); [so_antebraco(S, x, l, .0, **QK) for x, l in ((d, 'R'), (d2, 'L'))]; S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1000, 1040) * P.sobe(1232 - A[..., 2], 0, 26)
    IP.dentro(S, p, [(RINS, 'rim')], .86, livre=lv, linha=1.); IP.dentro(S, p, [([k for k in costelas(12)] + [k for k in VERT if malha(k)[0][:, 2].mean() > 930], 'osso')], .46, onde=on, livre=lv); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i113' + SUF, reduz=int(1000 * ESC)); anota('i113' + SUF, ponto=a, rim=p.ponto('torax', G([-60, 40, 1080.])), mao=d.junta('minimo1.R'), ombro=o, col=p.ponto('torax', G([0, 60, 1130.])), rimE=p.ponto('torax', G([60, 40, 1100.])))


def c144c():
    """Gerber: as costas da mão saem da cintura; as pontas dos dedos do médico seguram a palma dela, que fica à vista"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; u = un((-.42, .42, -1)); an = un((.86, .30, .16)); membro(p, 'R', braco=u, antebraco=an); f = un((.86, .02, .30)); mao(p, 'R', f, un((0, 1, .10))); dedos(p, 'R', RETA, (3, 4, 4, -6), abre=2); W, H = 900, 860
    S = cena_(W, H, (200, 0, 1330), 180, 4, 1220); AR.olha(S); em_pe(d, (E_('DX', 560), E_('DY', 330)), (-.80, -.60), lombar=8, torax=6, pescoco=2, cabeca=10); sp = so_membro(p, 'R'); m = E_('MM', .62) * J('medio1.R') + (1 - E_('MM', .62)) * J('mao.R'); i = (sp.v[:, 1] - 1.2 * np.linalg.norm(sp.v[:, [0, 2]] - m[[0, 2]], axis=1)).argmax(); q = sp.v[i]
    AR.pousa_bem(d, 'R', q, un((0, 1, E_('FZ', .15))), un((E_('PX', -.42), -.20, E_('PZ', .88))), cone=E_('CN', 30), folga=2., ponta=True, flex={'indicador': (4, 10, 6), 'medio': (6, 12, 7), 'anelar': (6, 12, 7), 'minimo': (4, 10, 6)}, polegar=(4, 6, 6, -6), abre=5); med_(p, 'R'); med_(d, 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='be', amp=.02); S.salva('i144c' + SUF, reduz=int(W * ESC)); anota('i144c' + SUF, punhoR=J('mao.R'), punhoL=J('mao.L'), cotR=J('antebraco.R'), omb=J('braco.R'), mao=J('medio2.R'))


def c150b():
    """Tinel: um dedo só, esticado, bate no meio da prega do punho; os outros descansam dobrados"""
    from i_maos import braco_solto, palma_pt, raio_ as raio1, mediano
    p, d = mulher(NV), medico(NV); braco_solto(p, 'R', (1, 0, 0), (0, 0, 1), abre=4, polegar=(-10, -2, -4, 0)); W, H = 1000, 860; e = np.radians(42); S = Palco(int(W * ESC), int(H * ESC), (14., 6., 26.), (1, 0, 0), (0, np.sin(e), np.cos(e)), 330., 3); c0 = palma_pt(p, 'R', .0, 6, 0); nv_ = np.concatenate([v_ for _, v_, _f in mediano(p, 'R', pol=(0,), ini=-3)]); nv_ = nv_[np.abs(nv_[:, 0] - c0[0] - E_('NX', 0)) < 6].mean(0); a = raio1(p, nv_, S.vi.o); print('alvo', a.round(1), 'nervo', nv_.round(1)); n = G([0, 0, 1.])
    F = un((E_('FX', .56), E_('FY', -.10), -1 * E_('FZ', .82))); T = un((E_('TX', .10), -1, E_('TZ', .35))); T = un(T - (T @ F) * F); N = np.cross(F, T); ab = un((E_('AX', .86), E_('AY', -.12), -E_('AZ', .50))); pe.dedo_em(d, 'L', a, F, N, ab, aponta=un((E_('IX', .42), -.10, -.90)), polegar=(E_('G1', 8), 12, 10, 6), pip=E_('P1', 14), dip=E_('P2', 8))
    dedos(d, 'L', {'indicador': (0, 0, 0), 'medio': (E_('M1', 44), 62, 34), 'anelar': (E_('M1', 44) + 10, 72, 40), 'minimo': (E_('M1', 44) + 16, 76, 42)}, (E_('G1', 8), 12, 10, 6), abre=2); aponta_dedo(d, 'L', 'indicador', un((E_('IX', .42), -.10, -.90)), E_('P1', 14), E_('P2', 8)); d.base = (d.base[0], d.base[1] + a + n * 1.2 - ponta_(d, 'indicador3.L')); d.T = None; estica(d, 'L'); med_(d, 'L')
    if ME: return
    ela(S, p, (), cabelo=None, so=so_braco('R', 1.0)); so_antebraco(S, d, 'L', .0, **QK); S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S)[0]; pe.por_dentro(S, mediano(p, 'R', pol=(0,), ini=-3), 'nervo_v', .96, livre=lv, linha=.9); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i150b' + SUF, reduz=int(W * ESC)); anota('i150b' + SUF, alvo=a, nervo=palma_pt(p, 'R', .30, 2), dedo=d.junta('indicador2.L'))


def ponta_(p, osso):
    """ponto mais baixo da pele de uma falange"""
    v = p.pele()[0]; k = p.wi[np.arange(len(p.wi)), np.argmax(p.wp, 1)] == p.ix[osso]; q = v[k]; return q[q[:, 2] < q[:, 2].min() + 1.5].mean(0).astype(float)


def c116b():
    """pulso poplíteo, joelho direito meio dobrado visto por trás: as duas mãos abraçam o joelho e as pontas dos dedos se encontram na fossa, dos dois lados da artéria"""
    import i_vasc_maos as VM; from i_vasc import leva as leva_, alisa_, ART; from poses import tubo_var
    p = paciente(NV); pe.esculpe(p); mais = [pe.detalhes(p, .5)]; deita(p, 6); membro(p, 'R', coxa=(.86, -.02, .50), perna=(.88, .02, -.46), pe=(.70, -.12, .62)); poe(p); J = p.junta('perna.R'); S = Palco(int(820 * ESC), int(820 * ESC), G([J[0] + E_('CX', 40), J[1], J[2]]), G([0, -1., 0]), G([-1., 0, 0]), E_('LG', 470)); AR.olha(S); sp = so_membro(p, 'R', ('coxa', 'perna')); M = {}; H = {}
    ln = alisa_(leva_(p, 'R')(ART), 3); c = ln[np.abs(ln[:, 0] - (J[0] + E_('AV', 6))).argmin()]; print('artéria', c.round(), 'joelho', J.round())
    for l, s in (('L', -1), ('R', 1)):
        e = medico(NV); em_pe(e, (float(J[0]) + E_('DX', 340), float(J[1]) + s * E_('DY', 120)), (-1, .02), lombar=E_('LO', 26), torax=10, z=float(J[2]) - E_('DZ', 1000)); a = raio_(p, c + G([0, s * E_('SEP', 13), 0]), (0, 0, -1))[0]; n = un((0, s * E_('NY', .55), -.84))
        r = AR.pousa_bem(e, l, a, n, un((E_('PX', -.55), -s * .80, .10)), cone=40, passo=10, ponta=True, folga=E_('FO', 5), flex={'indicador': (18, 30, 16), 'medio': (18, 32, 16), 'anelar': (22, 34, 18), 'minimo': (28, 38, 20)}, polegar=(4, 8, 8, -4), abre=6); med_(e, l); estica(e, l); M[l] = e; H[l] = a
        v = e.pele()[0]; w = sum((e.wp * (e.wi == i)).sum(1) for k, i in e.ix.items() if k.endswith('.' + l) and k.split('.')[0].rstrip('123') in ('mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')) > .5; _, q = sp.K.query(v[w]); print('  entra', l, round(float((-((v[w] - sp.v[q]) * sp.n[q]).sum(1)).max()), 1))
    if ME: return
    ele(S, p, ('short',), cabelo=False, so=lambda p: (p.a0[:, 2] < 900) & (p.a0[:, 0] < 0) & VM.sem_braco(p), mais=pe.junta(*mais)); [so_antebraco(S, M[l], l, .0, **QK) for l in 'LR']; S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); on = np.ones_like(lv); pe.por_dentro(S, VM.ossos_pose_(p, 'R'), 'osso', .32, on, livre=lv)
    k = (ln[:, 0] > J[0] - 330) & (ln[:, 0] < J[0] + 330); q_ = ln[k]; pe.por_dentro(S, [('art', *tubo_var(q_, np.interp(q_[:, 0], [J[0] - 200, J[0], J[0] + 200], [4.6, 4.2, 3.2]), n=160, lados=18))], 'art_v', .95, on, linha=1., livre=lv); cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i116b' + SUF, reduz=int(820 * ESC)); anota('i116b' + SUF, alvo=c, maoL=H['L'], maoR=H['R'], joelho=J, fossa=c, coxa=.55 * J + .45 * p.junta('coxa.R'), perna=.6 * J + .4 * p.junta('pe.R'))


def c156c():
    """Steinmann: sentada, pernas soltas; a mão do médico segura o calcanhar por baixo e gira o pé, que fica inteiro à vista"""
    from i_perna import FLEX
    W, H = 1000, 820; p, d = mulher(NV), medico(NV); J = p.junta; na_beira(p, braco=False, abre=.20); membro(p, 'R', pe=un((E_('TX', -.62), -.74, E_('TZ', -.20)))); p.T = None; hq = J('coxa.L')
    for l, s in (('L', 1), ('R', -1)): alcanca(p, l, G([s * 262., hq[1] - 96, 846.]), (s * .5, .8, 0)); mao(p, l, un((s * .34, -.90, -.16)), (0, -.1, -1)); dedos(p, l, FLEX(4, 10, 6), (4, 6, 4, 0), abre=2)
    S = cena_(W, H, (E_('CX', -40), E_('CY', -400), E_('CZ', 640)), E_('AZ', -78), E_('EL', 6), 1000.); AR.olha(S); k = J('perna.R'); fr = un(J('artelhos.R') - J('pe.R')); sp = so_membro(p, 'R', ('perna', 'pe', 'artelhos')); c = J('pe.R') - fr * E_('RE', 30); i = (-sp.v[:, 2] - .9 * np.linalg.norm(sp.v[:, :2] - c[:2], axis=1)).argmax(); q = sp.v[i]; tr_ = un(-fr * G([1, 1, 0])); print('calcanhar', q.round(), 'para trás', tr_.round(2))
    em_pe(d, (float(J('pe.R')[0]) + E_('DX', 150), float(J('pe.R')[1]) - E_('DY', 560)), (.05, 1), lombar=24, torax=12, z=E_('DZ', -960)); mao_em(d, 'L', sp, q, un(G([0, 0, -1.]) - tr_ * E_('NT', .15)), un(tr_ + G([0, 0, E_('PZ', .10)])), cone=44, ini=(-4., 6., 4.), lim=(66, 72, 46), po=(4, 6, 6, 4), abre=4, polegar=((.40, .60, .70), (.30, .35, .90), (.20, .20, .96))); med_(d, 'L'); estica(d, 'L')
    if ME: return
    ela(S, p, ('regata', 'legging'), cabelo='preso'); moveis(S, maca_beira(degrau=False)); so_antebraco(S, d, 'L', .0, **QK); jun = k + G([0, -60, -20.]); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i156c' + SUF, reduz=int(W * ESC)); anota('i156c' + SUF, junta=jun, joelho=J('perna.R'), pe=J('pe.R'), dedos=J('artelhos.R'))


if __name__ == '__main__': globals()[sys.argv[1]]()
