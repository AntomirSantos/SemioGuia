"""Cenas refeitas na revisão de anatomia, segunda leva (43, 57, 64, 70, 106, 137, 139, 140, 143 a 146, 199, 214...). uso: i_corrige2.py <nome>
Regra dos braços: nenhum braço atravessa o tronco, o cotovelo do lado de quem olha aparece, e uma mão só quando a outra confunde."""
from i_corrige import *
from objetos import *
SOLTA = {'indicador': (-4, 6, 4), 'medio': (0, 10, 6), 'anelar': (4, 14, 8), 'minimo': (8, 18, 10)}      # mão aberta, em repouso
FECHO = ((.55, .0, .83), (.78, -.22, .58), (.93, -.25, .25))


def natural(p, l, eixo, prono=0., passo=6):
    """mão na direção 'eixo' com a rotação do antebraço que o corpo pede (prono: 0 = polegar para cima, + palma para baixo)"""
    e = un(eixo); a = un(np.cross(e, [0, 0, 1.]) if abs(e[2]) < .9 else np.cross(e, [0, 1., 0])); q = []
    for t in np.arange(0, 360, passo): n = rot(e, t) @ a; mao(p, l, e, n); q.append((abs(AR.mede(p, l)['prono'] - prono), t))
    n = rot(e, min(q)[1]) @ a; mao(p, l, e, n); p.T = None; return n


def pega_esteto(d, l, a, n, para, cone=44, **k):
    """polegar, indicador e médio em volta da peça do estetoscópio pousada em a"""
    u = un(para); return AR.pousa_bem(d, l, a + n * 24 - u * 4, n, u, cone=cone, folga=14., flex=(16, 24, 14), polegar=(12, 12, 8, 0), abre=3, **k)


def decubito(p, rol=48., z=800., y=-70., x=60.):
    """decúbito lateral esquerdo, de frente para quem olha: braço de baixo na maca, braço de cima ao longo do corpo, quadris e joelhos dobrados"""
    r = np.radians(rol); X, F, E = G([1., 0, 0]), G([0, np.sin(r), np.cos(r)]), G([0, np.cos(r), -np.sin(r)]); D = lambda a, b, c: a * X + b * F + c * E; deita(p, 4, rol, z)
    membro(p, 'R', coxa=(.74, .66, .06), perna=(.80, -.58, -.10), pe=(.72, .30, -.1)); membro(p, 'L', coxa=(.93, .34, -.02), perna=(.93, -.36, -.02), pe=(.8, .5, 0))
    membro(p, 'L', braco=(E_('BX', -.50), .85, -.10), antebraco=(-.98, .16, .03)); mao(p, 'L', (-.98, .06, .05), (0, .30, .95)); dedos(p, 'L', SOLTA, (2, 3, 5, 0), abre=2)
    membro(p, 'R', braco=(.96, -.16, -.12), antebraco=(.95, .26, E_('AZ', -.02))); mao(p, 'R', (.97, .20, -.14), (0, .45, -.9)); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2); p.T = None; poe(p, x, z, y); return D


def ausculta_lado(p, d, S, x=-80, y=-470):
    """o médico, atrás da maca, passa o braço direito por cima do paciente e pousa a campânula na ponta do coração"""
    decubito(p); AR.olha(S); med_(p, 'L', 'R'); em_pe(d, (E_('DX', x), E_('DY', y)), (E_('FX', -.08), 1), lombar=E_('LO', 28), torax=E_('TO', 14), pescoco=2, cabeca=10); a, n = pele_perto(p, 'torax', (82, 0, 1210), (.28, -1, 0)); n = plano_(p, a, 40.); sp = todo(p); AR.BAIXO = 0.
    f_ = AR.fora_de(sp, 46., .05); r = pega_esteto(d, 'R', a, n, (E_('PX', -.35), .8, -.6), cone=50, livre=f_); print('   dentro do paciente', round(f_(d.junta('antebraco.R'), d.junta('mao.R')) / .05), 'mm somados'); AR.BAIXO = .10; med_(d, 'R'); return a, n


def c70b():
    p, d = paciente(NV), medico(NV); S = lado_direito(660, 640, 1420, -190, 1000, E_('EL', 20)); a, n = ausculta_lado(p, d, S)
    if ME: return
    x = float(p.ponto('cabeca', G([0, 30, 1560.]))[0]); ele(S, p, ('calca',)); moveis(S, maca(-930, 930, 797, larg=640, y=0, gros=96) + travesseiro(x - 10, 797, 20, tam=(330, 470, E_('TV', 118))) + esteto_ouvidos(d, a, n, (0, -40, 60), 1.35))
    dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70b' + SUF, reduz=660); anota('i70b' + SUF, alvo=a)


def maos_no_joelho(p, u=.70, ls='LR'):
    """sentado: as mãos abertas por cima das coxas, perto do joelho"""
    for l in ls:
        s = 1 if l == 'L' else -1; j = (1 - u) * p.junta(f'coxa.{l}') + u * p.junta(f'perna.{l}'); a = topo_em(p, j[:2], 14, (f'coxa.{l}', f'perna.{l}')); D = un(p.junta(f'perna.{l}') - p.junta(f'coxa.{l}'))
        mao_em(p, l, so_membro(p, l, ('coxa', 'perna')), a, (0, 0, 1), D + G([-s * .10, 0, 0]), cone=34, ini=(-8., 2., 2.), lim=(36, 42, 26), po=(3, 4, 5, -8), abre=3)
    med_(p, *ls)


def ausculta_sentado(p, d, S, xy=(-420, -860), fr=(.46, .89), incl=24):
    na_beira(p, incl=incl, braco=False, abre=.17); AR.OLHO = None; maos_no_joelho(p); AR.olha(S); em_pe(d, (E_('DX', xy[0]), E_('DY', xy[1])), fr, lombar=E_('LO', 4), torax=4, pescoco=2, cabeca=8); a, n = pele_perto(p, 'torax2', (30, 0, 1285), (.05, -1, 0)); n = plano_(p, a, 40.)
    u = un((E_('PX', .4), .25, .9)); AR.pousa_bem(d, 'R', a + n * 20, n, u, cone=50, inclina=-E_('INC', .55), folga=8., ponta=True, flex=(18, 28, 16), polegar=(12, 12, 8, 0), abre=3, livre=AR.fora_de(todo(p))); med_(d, 'R'); return a, n


def c70c():
    p, d = paciente(NV), medico(NV); S = cena_(660, 640, (-60, -540, 1040), 74, 5, 1480); a, n = ausculta_sentado(p, d, S)
    if ME: return
    ele(S, p, ('calca',)); moveis(S, maca_beira(degrau=False) + esteto_ouvidos(d, a, n, (0, 0, -110), 1.35)); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70c' + SUF, reduz=660); anota('i70c' + SUF, alvo=a)


def ombro_(p, l='R', gira=18, S=None): from i_ombro import ossos_ombro; lv = pe.livre_de(S, 0)[0]; pe.por_dentro(S, ossos_ombro(p, l, gira), alfa=.55, livre=lv, linha=.9)


def c143a():
    """Neer, de frente: o médico, atrás e ao lado, prende a escápula com a esquerda e sobe o braço esticado com a direita"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; p.dobra('clav.R', ('y', 12)); p.T = None; u = un((E_('UX', -.42), -.30, .86)); v = un((E_('UX', -.42) + .06, -.26, .90)); membro(p, 'R', braco=u, antebraco=v); natural(p, 'R', v + G([.04, 0, 0]), 20); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2)
    W, H = 900, 900; S = cena_(W, H, (E_('CX', -330), 0, E_('CZ', 1480)), 0, 3, E_('LG', 1240)); AR.olha(S); em_pe(d, (E_('DX', -520), E_('DY', 300)), (E_('FX', .40), -1), lombar=2, torax=2, cabeca=2); sp = todo(p); om, co, pu = J('braco.R'), J('antebraco.R'), J('mao.R')
    t = topo_em(p, (om[0] + E_('TX', 34), om[1] + 14), 16, ('clav.R', 'torax2', 'pescoco', 'braco.R')); mao_em(d, 'L', sp, t, plano_(p, t, 40.), (.6, -.8, 0), cone=44, polegar=POLG, **PALMA)
    sb = so_membro(p, 'R', ('braco', 'antebraco', 'mao')); f = un((-.80, .30, -.45)); f = un(f - (f @ v) * v); b = raio_(p, co + v * E_('RB', 50), f)[0]; mao_em(d, 'R', sb, b, f, np.cross(v, f) * E_('GI', 1), cone=40, ini=(-6., 6., 4.), lim=(70, 80, 46), po=(4, 6, 6, 0), abre=2, polegar=FECHO, livre=AR.nao_tapa(d, 'R', [d.ponto('cabeca', G([0, -120, 1540.]))], 100)); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); ombro_(p, 'R', 40, S); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i143a' + SUF, reduz=int(W * ESC)); anota('i143a' + SUF, ombro=om, cot=co, punho=pu)


def c143b():
    """Hawkins: braço à frente a 90 graus; a direita ampara o cotovelo por baixo e a esquerda gira o antebraço para baixo"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; u = un((-.08, -1, .0)); an = un((.04, -.10, -1)); membro(p, 'R', braco=u, antebraco=an); natural(p, 'R', an, E_('PR', 20)); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2)
    W, H = 900, 900; S = cena_(W, H, (0, -390, 1290), -76, 3, 1240.); AR.olha(S); em_pe(d, (E_('DX', 10), E_('DY', -760)), (E_('FX', -.06), 1), lombar=6, torax=6, cabeca=10); om, co, pu = J('braco.R'), J('antebraco.R'), J('mao.R'); sb = so_membro(p, 'R', ('braco', 'antebraco', 'mao'))
    b = raio_(p, co + G([0, E_('RY', 22), 0]), (0, 0, 1))[0]; mao_em(d, 'R', sb, b, (0, -.1, 1), (-.2, 1, .0), cone=50, ini=(-6., 6., 4.), lim=(46, 50, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO)
    f = un((E_('GX', -1), E_('GY', -.25), 0)); c = raio_(p, pu + un(co - pu) * 34, f)[0]; mao_em(d, 'L', sb, c, f, (E_('HX', -.15), 1, E_('HZ', -.10)), cone=40, ini=(-6., 6., 4.), lim=(62, 74, 46), po=(4, 6, 6, 0), abre=4, polegar=FECHO); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); ombro_(p, 'R', 18, S); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i143b' + SUF, reduz=int(W * ESC)); anota('i143b' + SUF, ombro=om, cot=co, punho=pu)


def c144b():
    """Patte: braço aberto e cotovelo dobrado; a esquerda segura o punho por trás e a direita ampara o cotovelo"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; u = un((-1, -.10, .02)); an = un((-.05, .06, 1)); membro(p, 'R', braco=u, antebraco=an); natural(p, 'R', an, E_('PR', 10)); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2)
    W, H = 900, 860; S = cena_(W, H, (E_('CX', -390), 0, 1385), 0, 4, 1240); AR.olha(S); em_pe(d, (E_('DX', -860), E_('DY', 110)), (1, E_('FY', -.16)), lombar=2, torax=2, cabeca=4); w, e = J('mao.R'), J('antebraco.R'); sb = so_membro(p, 'R', ('braco', 'antebraco', 'mao')); F = un(w - e)
    a = raio_(p, w - F * 26, (0, 1, 0))[0]; mao_em(d, 'L', sb, a, (0, 1, 0), (1, 0, .25), cone=44, ini=(-6., 6., 4.), lim=(74, 84, 50), po=(4, 6, 6, 0), abre=2, polegar=FECHO); b = raio_(p, e + G([30, 0, 0]), (0, 0, -1))[0]; mao_em(d, 'R', sb, b, (0, 0, -1), (1, -.2, 0), cone=50, ini=(-6., 6., 4.), lim=(46, 50, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='be', amp=.02); S.salva('i144b' + SUF, reduz=int(W * ESC)); anota('i144b' + SUF, punhoR=w, punhoL=J('mao.L'), cotR=e, omb=J('braco.R'), mao=J('medio2.R'))


def flat(d, l, sb, a, n, para, cone=40, polegar=POLG, **k):
    """mão aberta que empurra: palma encostada, dedos juntos quase retos até tocar, polegar deitado ao lado"""
    r = mao_em(d, l, sb, a, n, para, cone=cone, polegar=polegar, **{**PALMA, 'abre': 4, 'lim': (24, 20, 12)}, **k); return r


def c145b():
    """Speed: braço esticado à frente, palma para cima; uma mão só, aberta, empurra o antebraço para baixo"""
    p, d = paciente(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; u = un((-.08, -1, E_('UZ', -.52))); membro(p, 'R', braco=u, antebraco=un(u + G([0, 0, .05]))); mao(p, 'R', u, un((0, -.45, .9))); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=3)
    W, H = 860, 860; S = cena_(W, H, (0, -430, 1330), -74, 5, 1300); AR.olha(S); em_pe(d, (E_('DX', 30), E_('DY', -900)), (E_('FX', -.05), 1), lombar=4, torax=4, cabeca=12); w, e = J('mao.R'), J('antebraco.R'); sb = so_membro(p, 'R', ('braco', 'antebraco', 'mao')); F = un(w - e); n = un(np.cross(F, G([1., 0, 0]))); n = n * (1 if n[2] > 0 else -1)
    a = raio_(p, w - F * E_('RF', 96), n)[0]; flat(d, 'L', sb, a, n, -F + G([.35, 0, 0]), cone=50, livre=AR.fora_de(todo(p))); med_(d, 'L'); med_(p, 'R')
    if ME: return
    ele(S, p, ('calca',), oculos=True); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i145b' + SUF, reduz=int(W * ESC)); anota('i145b' + SUF, ombro=J('braco.R'), cot=e, punho=w, mao=J('medio2.R'))


def c145c():
    """cachecol: a mão do paciente vai ao ombro oposto; uma mão só empurra o cotovelo"""
    p, d = paciente(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; W, H = 860, 860; S = cena_(W, H, (E_('CX', -200), 0, 1340), -6, 4, 1180.); AR.olha(S); sp = todo(p); a, n = pele_perto(p, 'torax2', (150, 0, 1392), (.2, -.7, .8)); mao_em(p, 'R', sp, a, plano_(p, a, 40.), (.9, .15, .25), cone=36, livre=lambda c, w: 1.2 * max(1345 - c[2], 0) + 1.5 * max(c[1] + 150, 0), polegar=POLG, **PALMA)
    w, e = J('mao.R'), J('antebraco.R'); em_pe(d, (E_('DX', -640), E_('DY', -170)), (1, E_('FY', .10)), lombar=4, torax=4, cabeca=10); sb = so_membro(p, 'R', ('braco', 'antebraco')); f = un((-.88, -.42, -.1)); b = raio_(p, e + G([10, 0, 0]), f)[0]
    mao_em(d, 'R', sb, b, f, (.45, -.5, .75), cone=60, ini=(-6., 6., 4.), lim=(46, 50, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO); med_(d, 'R'); med_(p, 'R')
    if ME: return
    ele(S, p, ('calca',), oculos=True); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='be', amp=.02); S.salva('i145c' + SUF, reduz=int(W * ESC)); anota('i145c' + SUF, ombro=J('braco.R'), cot=e, punho=w, mao=J('medio2.R'))


def c146():
    """Cozen: punho fechado, palma para baixo, subindo contra a mão do médico, que empurra os nós dos dedos para baixo"""
    import ossos_mao as OM; from i_ombro import ossos_ombro, alisa
    p, d = paciente(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; an = un((-.06, -1, .06)); membro(p, 'R', braco=un((-.06, .08, -1)), antebraco=an); f = un((0, -.92, E_('SOBE', .20))); mao(p, 'R', f, un(np.cross(f, G([1., 0, 0])) * 1.)); p.T = None
    if AR.mede(p, 'R')['prono'] < 0: mao(p, 'R', f, un(-np.cross(f, G([1., 0, 0]))))
    dedos(p, 'R', {'indicador': (66, 86, 46), 'medio': (68, 88, 48), 'anelar': (70, 90, 50), 'minimo': (72, 92, 52)}, (24, 18, 34, 22), abre=4); p.T = None; w, e = J('mao.R'), J('antebraco.R'); n = un(np.cross(G([1., 0, 0]), f)); n = n * (1 if n[2] > 0 else -1)
    W, H = 1000, 720; larg = 600.; S = cena_(W, H, (0, float(.5 * (w + e)[1]) - E_('CY', 74), float(e[2]) + E_('CZ', 2)), -84, 6, larg); AR.olha(S); em_pe(d, (E_('DX', 100), E_('DY', -800)), (0, 1), lombar=8, torax=6, cabeca=10); d.base = (d.base[0], d.base[1] + G([0, 0, E_('DZ', -60)])); d.T = None
    sb = so_membro(p, 'R'); nk = un(n * E_('NK', .80) + f * E_('FK', .60)); m = raio_(p, .25 * w + .75 * J('medio1.R'), nk)[0]; mao_em(d, 'L', sb, m, nk, -f + n * .4 + G([E_('PX', .25), 0, 0]), cone=40, ini=(-4., 6., 4.), lim=(60, 50, 30), po=(4, 6, 6, 0), abre=4, polegar=FECHO); med_(d, 'L'); med_(p, 'R')
    if ME: return
    q = [x for x in OM.pecas(p, 'R')[0]]; ep = p.ponto('braco.R', p.cab[p.ix['antebraco.R']] + G([-27, -2, 14.]))
    ver = pe.tinge('#D8402F', .62, lambda A: np.exp(-(np.linalg.norm(A - G(p.cab[p.ix['antebraco.R']] + G([-34, -6, 8.]), np.float32), axis=-1) / 30) ** 2.2)); ele(S, p, (), oculos=False, so=so_braco('R', .15), mais=ver); so_antebraco(S, d, 'L', .0, **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0)[0]
    U = [x for x in ossos_ombro(p, 'R') if x[0] == 'umero']; pe.por_dentro(S, U + q, alfa=.42, livre=lv, linha=.8); B = []; dn = un(np.cross(w - e, G([-1., 0, 0]))); dn = dn * (1 if dn[2] > 0 else -1); lat = G([-1., 0, 0])
    for k, (a0, r_) in enumerate(((lat * 20 + dn * 12, 1.), (lat * 9 + dn * 17, .92), (lat * 24 + dn * 2, .9))):
        c = [ep, ep + (w - e) * .16 + a0 * .9, ep * .60 + w * .40 + a0 * .86, ep * .30 + w * .70 + a0 * .72, w + a0 * .62, .5 * (w + J(('medio1.R', 'indicador1.R', 'minimo1.R')[k])) + n * 11]; g = alisa(c, 70); B.append((f'm{k}', *tubo_var(g, r_ * np.interp(np.linspace(0, 1, 70), [0, .12, .30, .52, .70, 1], [3.2, 6.4, 9.6, 6.0, 2.4, 1.9]))))
    P.CORES['ext_m'] = ['#F9CDBE', '#E99884', '#D06550', '#9E3C2C', '#5E1D14']; pe.por_dentro(S, B, 'ext_m', .80, linha=1., livre=lv, hachura=.3); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i146' + SUF, reduz=int(W * ESC)); anota('i146' + SUF, epi=ep, musc=ep * .6 + w * .4 + G([-14, 0, 14.]), mao=J('medio1.R'), punho=w)


def corda_(S, p, l, dobra_=True):
    """a corda das meninges ao ciático, vista pela pele: some atrás do braço e volta"""
    from gente import cano
    s = 1 if l == 'L' else -1; q = lambda o, x, y, z: p.ponto(o, G([x, y, z], float)); C_ = [q('cabeca', 0, 12, 1482), q('pescoco', 0, 6, 1420), q('torax2', 0, 18, 1340), q('torax2', 0, 32, 1250), q('torax', 0, 28, 1150), q('lombar', 0, 8, 1040), q('pelve', 0, 30, 940), q('pelve', s * 45, 48, 870), q(f'coxa.{l}', s * 92, 34, 770), q(f'coxa.{l}', s * 96, 30, 640), q(f'perna.{l}', s * 96, 26, 480), q(f'perna.{l}', s * 100, 34, 380)]
    P.CORES['corda'] = ['#FFF3BF', '#FFDD6B', '#F2B61C', '#C98A06', '#7E5503']; m, A = pe.livre_de(S, next(k for k, c in enumerate(S.cam) if c['p'] is not None)); m = m * (1 - ((np.abs(A[..., 0]) > np.interp(A[..., 2], [980, 1060], [212, 172])) & (A[..., 2] > 640) & (A[..., 2] < 1420)))
    pe.por_dentro(S, [('corda', *cano(G(C_), 9., n=170))], 'corda', .90, linha=.9, hachura=.1, livre=m.astype(np.float32)); return C_


def c199(q):
    """Brudzinski: a mão esquerda do médico ergue a cabeça e os joelhos sobem. Kernig: coxa a 90 graus, uma mão firma o joelho e a outra tenta esticar a perna"""
    p, d = mulher(NV), medico(NV); deita(p, 0); K_ = q == 'b'; W, H = 900, 570; S = lado_direito(W, H, E_('LG', 1880), E_('CX', 60), E_('CZ', 1235), 9); AR.olha(S)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.88, s * .44, -.02), antebraco=(.50, -s * .74, .52)); mao(p, l, (.40, -s * .88, .12), (0, -s * .12, -1)); dedos(p, l, SOLTA, (2, 3, 5, 0), abre=2)
    if not K_:
        p.dobra('torax2', ('x', 7)); p.dobra('pescoco', ('x', 26)); p.dobra('cabeca', ('x', 16)); membro(p, 'L', coxa=(.60, .07, .80), perna=(.50, .02, -.86), pe=(1, .06, .06)); membro(p, 'R', coxa=(.50, -.07, .86), perna=(.42, -.02, -.90), pe=(1, -.06, .06)); p.T = None; poe(p, 60, 800, 0)
        h = p.ponto('cabeca', G([0, 0, 1540.])); em_pe(d, (h[0] + E_('DX', 210), E_('DY', -500)), (E_('FX', -.10), 1), lombar=E_('LO', 14), torax=8, pescoco=4, cabeca=10); sc = so_membro(p, 'X', ()) if False else None; v, f_ = p.pele(); wc = (p.wp * (p.wi == p.ix['cabeca'])).sum(1) > .6; sc = Solido(v[wc], normais(G(v, float), f_)[wc])
        a, n = pele_perto(p, 'cabeca', (0, 60, 1540), (0, 1, -.25)); print('nuca', a.round(), n.round(2)); mao_em(d, 'L', sc, a + G([0, E_('AY', -14), 0]), n, (.0, 1, .1), cone=36, ini=(-6., 6., 4.), lim=(40, 40, 24), po=(4, 6, 6, 0), abre=2, polegar=FECHO); med_(d, 'L')
    else:
        membro(p, 'R', coxa=(.03, -.04, 1), perna=(.90, -.02, E_('PZ', .44)), pe=(-.20, -.04, .98)); p.T = None; poe(p, 60, 800, 0); k, t = p.junta('perna.R'), p.junta('pe.R'); em_pe(d, (E_('DX', -190), E_('DY', -500)), (E_('FX', .24), 1), lombar=E_('LO', 6), torax=6, pescoco=2, cabeca=8, gira=E_('GI', -10)); sl = so_membro(p, 'R', ('coxa', 'perna', 'pe'))
        b = raio_(p, k + G([0, 0, -E_('BZ', 96)]), (-1, 0, 0))[0]; mao_em(d, 'L', sl, b, (-1, 0, .05), (.0, .9, .45), cone=60, ini=(-6., 6., 4.), lim=(46, 50, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO)
        F = un(t - k); fn = un(np.cross(F, G([0, 1., 0]))); fn = fn * (1 if fn[2] < 0 else -1); fn = un(fn + G([0, -.35, 0])); c = raio_(p, t - F * E_('RF', 40), fn)[0]; mao_em(d, 'R', sl, c, fn, (-.1, 1, .1), cone=60, ini=(-6., 6., 4.), lim=(76, 84, 50), po=(4, 6, 6, 0), abre=2, polegar=FECHO); med_(d, 'L', 'R')
    if ME: return
    ela(S, p, ('regata', 'legging'), olhar=(E_('OH', 16), E_('OV', 4))); moveis(S, maca(-930, 930, 797, larg=640, y=0, gros=96)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); C_ = corda_(S, p, 'R'); cena.moldura(S.F, lados='b', amp=.03); nome = 'i199' + q + SUF; S.salva(nome, reduz=int(W * ESC))
    anota(nome, cabeca=p.ponto('cabeca', G([0, -60, 1560.])), joe=p.junta('perna.R'), joel=p.junta('perna.L'), qua=p.junta('coxa.R'), tor=p.junta('pe.R'), pe=p.junta('artelhos.R', True), maoL=d.junta('mao.L'), maoR=d.junta('mao.R'), nuca=C_[1], coxa=p.ponto('coxa.R', G([-95, 90, 680.])))


def c199a(): c199('a')
def c199b(): c199('b')


def ao_lado(p, ls='LR', x=.955, abre=.0, tomba=.62):
    """deitado: o braço descansa ao lado do corpo, cotovelo pouco dobrado e apoiado, a mão pousada no colchão com o dorso para fora e para cima (nunca a palma virada para o leitor)"""
    v = G(p.pele()[0], float); pes = lambda *o: sum((p.wp * (p.wi == p.ix[q])).sum(1) for q in o) > .5; z0 = float(v[pes('pelve', 'coxa.L', 'coxa.R')][:, 2].min()); olho, AR.OLHO = AR.OLHO, None
    for l in ls:
        s = 1 if l == 'L' else -1; b, c, m = (p.junta(f'{o}.{l}') for o in ('braco', 'antebraco', 'mao')); R = np.linalg.norm(c - b) + np.linalg.norm(m - c) + 82; q = v[pes('pelve', 'lombar', 'coxa.' + l)]
        def larg(X, d=70): e = q[(np.abs(q[:, 0] - X) < d) & (q[:, 2] < z0 + 190)]; return float((e[:, 1] * s).max()) if len(e) else 150.
        X = b[0] + .9 * R
        for _ in range(4): Y = larg(X) + 62 + 260 * abre; X = b[0] + np.sqrt(max((x * R) ** 2 - (b[2] - z0 - 40) ** 2 - (Y - s * b[1]) ** 2, 1.))
        def livre(co, pu): return 6 * max(z0 + 46 - co[2], 0) + 6 * max(z0 + 30 - pu[2], 0) + 3 * max(larg(co[0], 30) + 44 - s * co[1], 0)
        fo = AR.assenta(p, l, z0, (X, s * Y, z0 + 22), (0, s * tomba, np.sqrt(1 - tomba ** 2)), (1, s * .05, -.04), cone=18, passo=9, livre=livre, folga=6, flex={'indicador': (-2, 8, 5), 'medio': (2, 10, 6), 'anelar': (6, 12, 7), 'minimo': (10, 14, 8)}, polegar=(4, 6, 6, 0), abre=4)
    AR.OLHO = olho; p.T = None


def peito_(p, ls='LR', x=(-.05, -.30)):
    """deitado: mãos pousadas uma ao lado da outra na barriga ou no peito, sem afundar (x: quanto o antebraço de cada lado sobe para a cabeça)"""
    v, f_ = p.pele(); w = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in ('pelve', 'lombar', 'torax', 'torax2')) > .75; nv = normais(G(v, float), f_); g = 7. if p.sexo == 'female' else 1.; so = Solido((v + nv * g)[w], nv[w])
    def fundo(P_): _, j = so.K.query(P_); return float(-((P_ - so.v[j]) * so.n[j]).sum(1).min() * 0 + (-((P_ - so.v[j]) * so.n[j]).sum(1)).max())
    for l, x_ in zip('LR', x):
        if l not in ls: continue
        s = 1 if l == 'L' else -1; am = amostras(p, l); melhor = None
        for k in np.arange(.30, 1.3, .05):
            membro(p, l, braco=(.92, s * .34, -.05), antebraco=un((x_, -s * .84, k)))
            for desce in (.0, .12, .24, .36):
                mao(p, l, un((x_ * .6 - .06, -s, -desce)), un((0, -s * desce, -1))); dedos(p, l, SOLTA, (2, 3, 5, 0), abre=2); p.T = None; q = [fundo(p.leva(*am[o])) for o in am]; e = max(q); perto = np.mean([min(max(-x__, 0), 60) for x__ in q]); c = 6 * max(e - .8, 0) + perto + 2 * abs(desce - .1)
                if melhor is None or c < melhor[0]: melhor = (c, k, desce, e)
        _, k, desce, e = melhor; membro(p, l, braco=(.92, s * .34, -.05), antebraco=un((x_, -s * .84, k))); mao(p, l, un((x_ * .6 - .06, -s, -desce)), un((0, -s * desce, -1))); dedos(p, l, SOLTA, (2, 3, 5, 0), abre=2); p.T = None; print('   mão no corpo', l, [round(float(z), 2) for z in melhor], num(AR.mede(p, l)))


def c43(zoom=False):
    """axila direita: a mão direita do médico sustenta o antebraço, a esquerda sobe entre o braço e as costelas até o ápice"""
    from ganglios import graos
    from i_gente3 import GRADE
    p, d = paciente(NV), medico(NV); ZM = E_('ZM', 890); na_beira(p, ZM, incl=0, braco=False, abre=.17); AR.OLHO = None; maos_no_joelho(p, ls='L'); J = p.junta
    membro(p, 'R', braco=un((-.82, -.30, E_('BZ', -.48))), antebraco=un((-.86, -.46, E_('AZ', .08)))); natural(p, 'R', un((-.86, -.46, 0)), 50); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2); amacia(p, (-158, 10, 1290), 140); zt = float(J('torax')[2] - p.cab[p.ix['torax']][2])
    S = cena_(1100, 960, (E_('CX', -330), 0, 1196 + zt), -8, 3, E_('LG', 1420)) if not zoom else cena_(620, 620, (E_('ZX', -196), -120, E_('ZZ', 1258) + zt), -8, 3, 430); AR.olha(S); em_pe(d, (E_('DX', -720), E_('DY', -60)), (1, E_('FY', -.08)), lombar=E_('LO', 10), torax=8, pescoco=2, cabeca=8)
    sb, sp = so_membro(p, 'R', ('braco', 'antebraco', 'mao')), todo(p); e, w = J('antebraco.R'), J('mao.R'); b = raio_(p, e + (w - e) * E_('RB', .55), (0, 0, -1))[0]; mao_em(d, 'R', sb, b, (0, 0, -1), (.55, .80, .1), cone=60, ini=(-6., 6., 4.), lim=(50, 54, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO)
    v_, f_ = p.pele(); wt = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in ('torax', 'torax2')); k_ = np.where(wt > .62, np.linalg.norm(p.a0 - G([-150, E_('AY', 14), E_('AXZ', 1284)]), axis=1), 1e9); a = v_[int(k_.argmin())].astype(float); n = un(normais(G(v_, float), f_)[(np.linalg.norm(v_ - a, axis=1) < 24) & (wt > .6)].mean(0)); n = un(G([-.80, E_('NY', .5), E_('NZ', .55)])); AR.pousa_bem(d, 'L', a, n, (E_('PX', .62), E_('PIY', -.10), .75), cone=E_('CN', 28), passo=7, folga=6., ponta=True, flex={'indicador': (8, 16, 9), 'medio': (6, 16, 9), 'anelar': (8, 18, 10), 'minimo': (12, 22, 12)}, polegar=(4, 6, 4, 0), abre=5, livre=AR.junto(AR.fora_de(sb, 46, .3), lambda c, w_: 1.5 * max(w_[2] - a[2] + E_('WZ', 70), 0) + 1.5 * max(c[2] - a[2] + 110, 0))); print('   axila', a.round(), n.round(2), 'braço', J('braco.R').round(), e.round()); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, maca_beira(z=ZM, x0=-210, x1=560, degrau=False)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1100, 1130) * P.sobe(-A[..., 0], -20, 10) * (np.abs(A[..., 0]) < 200) * P.sobe(1425 - A[..., 2], 0, 14)
    interno(S, p, GRADE(9) + [(['FJ3178'], 'osso')], .50, onde=on, livre=lv); L = []; GG = [(-150, -10, 1290), (-146, -14, 1262), (-140, -18, 1234), (-158, -4, 1318), (-120, -50, 1352), (-98, -60, 1366)]
    for b_, r, g in zip(GG, (8, 8, 7.5, 8, 7, 7), (60, 70, 75, 50, 30, 20)): L.append((tuple(S.vi.pixel(p.ponto('torax2', G(b_, float)))), r, g, 1.35, 'ganglio'))
    nome = ('i43z' if zoom else 'i43') + SUF; graos(S, L); cena.moldura(S.F, lados='be', amp=.02) if not zoom else None; S.salva(nome, reduz=620 if zoom else 1100); anota(nome, apice=a, braco=b, **{f'g{i}': p.ponto('torax2', G(b_, float)) for i, b_ in enumerate(GG)})


def c43z(): c43(True)


def c137(q):
    """perna esticada erguida pelo calcanhar, a outra mão firma o joelho; b (Bragard): perna mais baixa, a palma empurra a sola para a canela"""
    from i_osteo import ciatico
    p, d = mulher(NV), medico(NV); deita(p, 0); t = np.radians(46 if q == 'a' else 36); cx = G([np.cos(t), -.03, np.sin(t)]); J = p.junta; membro(p, 'R', coxa=cx, perna=cx, pe=un(G([-np.sin(t), 0, np.cos(t)]) + cx * (.34 if q == 'a' else -.36))); ao_lado(p); poe(p, 60, 800, 0)
    W, H = 1100, 820; S = lado_direito(W, H, E_('LG', 1860), E_('CX', 110), E_('CZ', 1200), 9); AR.olha(S); sl = so_membro(p, 'R', ('coxa', 'perna', 'pe', 'artelhos')); tor, jo = J('pe.R'), J('perna.R'); F = un(tor - jo); fn = un(np.cross(F, G([0, 1., 0]))); fn = fn * (1 if fn[2] < 0 else -1); fn = un(fn + G([0, -.35, 0])); c = raio_(p, tor - F * E_('RF', 34), fn)[0]
    AG = dict(ini=(-6., 6., 4.), lim=(76, 84, 50), po=(4, 6, 6, 0), abre=2, polegar=FECHO, cone=60)
    if q == 'a':
        em_pe(d, (E_('DX', 300), E_('DY', -500)), (E_('FX', .08), 1), lombar=E_('LO', 6), torax=6, pescoco=2, cabeca=10); fr, nf = pele_perto(p, 'coxa.R', tuple(p.cab[p.ix['perna.R']] + G([0, 0, E_('KZ', 74)])), (-.15, -1, 0)); flat(d, 'L', sl, fr, plano_(p, fr, 45.), (.1, .95, .1), cone=50); mao_em(d, 'R', sl, c, fn, (-.1, 1, .1), **AG)
    else:
        em_pe(d, (E_('DX', 420), E_('DY', -520)), (E_('FX', .14), 1), lombar=E_('LO', 4), torax=4, pescoco=2, cabeca=10); c = raio_(p, tor - F * E_('RG', 150), fn)[0]; mao_em(d, 'L', sl, c, fn, (-.1, 1, .1), **AG)
        R_ = p._fk()[0][p.ix['pe.R']]; b = p.ponto('pe.R', p.cab[p.ix['pe.R']] + G([-6, -92, -62.])); nb = un(R_ @ G([0, -.25, -1.])); b = raio_(p, b - nb * 20, nb)[0]; mao_em(d, 'R', sl, b, nb, (0, 1, .1), **{**AG, 'lim': (50, 60, 36)})
    med_(d, 'L', 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); moveis(S, leito(p, 0)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); A_ = np.nan_to_num(lv[1]); bra = A_[..., 0] > np.where(A_[..., 2] > 1080, 158, 205); pe.por_dentro(S, [ciatico(p, 'R')], 'ciat', .95, linha=1., livre=lv[0] & ~bra); cena.moldura(S.F, lados='cbed', amp=.02); nome = 'i137' + q + SUF; S.salva(nome, reduz=int(W * ESC)); anota(nome, quadril=J('coxa.R'), joelho=jo, tor=tor, dedos=J('artelhos.R'), nadega=p.ponto('pelve', G([-60, 60, 905.])))


def c137a(): c137('a')
def c137b(): c137('b')


def cabeca_(p, cabelo=16., zc=1604.):
    """a cabeça como sólido, já com a altura do cabelo: a mão pousa nele, não entra"""
    v, f_ = p.pele(); w = (p.wp * (p.wi == p.ix['cabeca'])).sum(1) > .6; nv = normais(G(v, float), f_); return Solido((v + nv * (cabelo * P.sobe(p.a0[:, 2], zc, zc + 26))[:, None])[w], nv[w])


def c139(z_=''):
    """Spurling: cabeça inclinada para o lado que dói; as duas mãos abertas, lado a lado no topo da cabeça, apertam para baixo"""
    from i_osteo import espinha
    p, d = paciente(NV), medico(NV); z = na_cadeira(p, (0, 0), (0, -1)); AR.OLHO = None; maos_no_joelho(p, .62); p.dobra('pescoco', ('y', 15), ('x', -6)); p.dobra('cabeca', ('y', 15), ('x', -8)); p.T = None; J = p.junta; ca, pe_ = J('cabeca'), J('pescoco')
    W, H = 900, 1000; S = cena_(W, H, (0, 0, float(ca[2]) + 96), 12, 3, 960.) if not z_ else cena_(720, 720, (16, 0, float(pe_[2]) + 44), 12, 3, 250); AR.olha(S); em_pe(d, (E_('DX', 30), E_('DY', 330)), (0, -1), lombar=2, torax=4, pescoco=2, cabeca=18); q = lambda x, y, z__: p.ponto('cabeca', G([x, y, z__], float)); tp = q(0, -30, 1690); up = un(q(0, -20, 1700) - q(0, -20, 1500)); lat = un(q(80, -20, 1600) - q(-80, -20, 1600)); sc = cabeca_(p)
    for l, s in (('R', -1), ('L', 1)): a, n = pele_perto(p, 'cabeca', (s * E_('AX', 40), E_('AY', 6), 1650), (s * .30, .0, 1)); a = a + n * 16; mao_em(d, l, sc, a, un(n + up * .8), un(lat * -s * E_('LT', .34) + G([0, -.95, .0])), cone=40, polegar=POLG, **{**PALMA, 'abre': 3, 'lim': (34, 34, 20)})
    med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('camiseta', 'calca')); dr(S, d, grosso=1.4, corte=None, **QK); moveis(S, cadeira(0, 30, z, (0, -1, 0), larg=430)); S.pinta(luz=LZ_); R_ = espinha(S, p); cena.moldura(S.F, lados='bed' if not z_ else 'cbed', amp=.02); nome = 'i139' + z_ + SUF; S.salva(nome, reduz=int((W if not z_ else 720) * ESC)); anota(nome, raiz=R_[2], raiz3=R_[1], topo=tp, up=tp + up * 100, pesc=pe_, cab=ca)


def c139z(): c139('z')


def c140():
    """Patrick: tornozelo no joelho oposto; o médico, atrás da maca, firma a bacia do outro lado e empurra o joelho dobrado"""
    import i_osteo as IO
    p, d = paciente(NV), medico(NV); O = IO.ossos_quadril(p); deita(p, 2); J = p.junta; membro(p, 'L', coxa=un((1, .06, .02)), perna=un((1, .02, -.02))); poe(p, 60, 800, 0); kL = J('perna.L'); kR = J('coxa.R'); L1 = np.linalg.norm(J('perna.R') - kR); L2 = np.linalg.norm(J('pe.R') - J('perna.R')); alvo = kL + G([26, -26, 78.]); D = alvo - kR
    dd = np.linalg.norm(D); u = D / dd; x = (L1 ** 2 - L2 ** 2 + dd ** 2) / (2 * dd); h = np.sqrt(max(L1 ** 2 - x ** 2, 1)); lado = un(np.cross(u, G([0, 0, 1.]))); lado = lado * (1 if lado[1] < 0 else -1); jo = kR + u * x + un(lado + G([0, 0, .42])) * h; membro(p, 'R', coxa=un(jo - kR), perna=un(alvo - jo), pe=un((.5, .8, .15))); ao_lado(p, abre=.10); poe(p, 60, 800, 0); jo = J('perna.R')
    W, H = 1000, 900; S = lado_direito(W, H, E_('LG', 1600), E_('CX', -30), E_('CZ', 1060), E_('EL', 34)); AR.olha(S); em_pe(d, (E_('DX', -30), E_('DY', -620)), (E_('FX', -.10), 1), lombar=E_('LO', 28), torax=E_('TO', 14), pescoco=2, cabeca=6); sp = todo(p)
    a, n = pele_perto(p, 'pelve', (118, -60, 905), (.45, -1, .1)); flat(d, 'L', sp, a, un(plano_(p, a, 45.) + G([0, 0, .4])), (-.15, 1, 0), cone=50); u = un(jo - J('coxa.R')); b = raio_(p, jo - u * E_('KB', 6), (0, 0, 1))[0]; flat(d, 'R', sp, b, un(plano_(p, b, 45.) + G([0, 0, .5])), (.1, 1, 0), cone=60, polegar=FECHO); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('short',), oculos=True); moveis(S, maca(-930, 960, 797, larg=640, y=0, gros=96) + sapatos(d)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); pel = [(k, 'osso', IO.leva_por(p, 'pelve', O(IO.malha(k)[0].astype(float))), IO.malha(k)[1]) for k in IO.PELVE]
    interno(S, p, pel, .50, livre=lv); pe.por_dentro(S, pe.ossos(p, 'R', ('femur',)) + pe.ossos(p, 'L', ('femur',)), alfa=.42, livre=lv[0]); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i140' + SUF, reduz=int(W * ESC)); anota('i140' + SUF, bacia=a, joelho=b, quadril=J('coxa.R'), tor=J('pe.R'), sacro=p.ponto('pelve', G([48, 60, 940.])), sacroD=p.ponto('pelve', G([-48, 60, 940.])), med=d.junta('cabeca', True))


def c106():
    """Mathieu: o médico ao lado do ombro direito, voltado para os pés; os dedos das duas mãos dobram sob o rebordo costal"""
    import i_palpa as IP
    p, d = paciente(NV), medico(NV); p.cos_ = 925.; deita(p, 4); ao_lado(p); poe(p, 60, 800, 0); W, H = 1100, 820; S = lado_direito(W, H, E_('LG', 1420), E_('CX', -260), E_('CZ', 1110), E_('EL', 32)); AR.olha(S); sp = todo(p); A_ = {}
    em_pe(d, (E_('DX', -470), E_('DY', -540)), (E_('FX', .72), .69), lombar=E_('LO', 38), torax=E_('TO', 14), pescoco=2, cabeca=6)
    for l, x, z in (('L', -48, 1116), ('R', -112, 1084)):
        a, n = pele_perto(p, 'torax', (x, -60, z), (-.18 if x < -80 else -.05, -1, 0)); A_[l] = a; AR.pousa_bem(d, l, a - n * 5, n, (1, .12, -.05), cone=36, folga=0., ponta=True, flex={k: (E_('F1', 20), E_('F2', 40), E_('F3', 24)) for k in DED}, polegar=(6, 8, 6, -4), abre=5)
    med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('calca',), oculos=True); moveis(S, leito(p, 4)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: (np.abs(A[..., 0]) < 180) * P.sobe(1290 - A[..., 2], 0, 40); IP.dentro(S, p, [(FIGADO, 'figado')], .72, onde=on, livre=lv); IP.dentro(S, p, IP.GR2, .40, onde=on, livre=lv)
    cena.moldura(S.F, lados='bed', amp=.02); S.salva('i106' + SUF, reduz=int(W * ESC)); anota('i106' + SUF, ma=A_['L'], mb=A_['R'], figado=p.ponto('torax', G([-80, -60, 1160.])), ombro=J('braco.R') if False else p.junta('braco.R'))


def c2c():
    """percussão do dorso: a mão esquerda aberta na pele, o médio da direita bate no médio da esquerda; cotovelos soltos"""
    p, d = paciente(NV), medico(NV); S = cena_(640, 640, (E_('CX', -60), -20, 1010), E_('AZ_', 118), 8, 1720); na_beira(p, incl=12, braco=False, abre=.17); AR.OLHO = None; maos_no_joelho(p); AR.olha(S); em_pe(d, (E_('DX', -380), E_('DY', 260)), (E_('FX', 1.0), -.80), lombar=8, torax=6, pescoco=4, cabeca=12); sp = todo(p)
    a, n = pele_perto(p, 'torax', (E_('TX', -40), 0, E_('TZ', 1186)), (0, 1, 0)); mao_em(d, 'L', sp, a, plano_(p, a, 45.), (E_('F1', .75), 0, .55), cone=40, polegar=POLG, **PALMA); al = .35 * d.junta('medio2.L') + .65 * d.junta('medio3.L') + n * 9
    AR.pousa_bem(d, 'R', al, n, (E_('F2', .35), 0, E_('Z2', -.75)), cone=60, inclina=-E_('INC', .35), folga=2., ponta=True, flex={'indicador': (30, 60, 30), 'medio': (22, 46, 20), 'anelar': (46, 72, 36), 'minimo': (50, 76, 38)}, polegar=(4, 14, 10, 0), abre=2); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, maca_beira(x0=-196, x1=580, y=-25, larg=430, degrau=False)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); S.salva('i2c' + SUF, reduz=640); anota('i2c' + SUF, maos=al)


def amacia(p, centro, raio, borda=60., n=60):
    """desfaz a pele amassada pela dobra da articulação: alisa em volta do ponto (em repouso) e devolve só o relevo original, na pose de agora"""
    v0 = p.v0.astype(np.float64); x, f = p.pele(); x = G(x, float); d = np.linalg.norm(p.a0 - G(centro), axis=1); w = 1 - P.sobe(d, raio - borda, raio); m = d < raio + 90; ix = np.nonzero(m)[0]; nv = np.full(len(v0), -1); nv[ix] = np.arange(len(ix)); fs = nv[f[m[f].all(1)]]
    from gente import alisa_l
    e = np.sort(np.vstack([fs[:, [0, 1]], fs[:, [1, 2]], fs[:, [2, 0]]]), 1); u, c = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c == 1]); r0, xs = v0[ix].copy(), x[ix].copy()
    for _ in range(n):   # a beirada fica presa: nada anda fora da região
        for a in (r0, xs): b = alisa_l(a, fs, 1, .5); b[bd] = a[bd]; a[:] = b
    h = ((v0[ix] - r0) * normais(r0, fs)).sum(1); novo = xs + normais(xs, fs) * h[:, None]; alvo = x.copy(); alvo[ix] += (novo - x[ix]) * w[ix, None]
    A, b = p._fk(); M = np.einsum('vk,vkij->vij', p.wp[ix], A[p.wi[ix]]); t_ = np.einsum('vk,vki->vi', p.wp[ix], b[p.wi[ix]]); p.v0 = p.v0.copy(); p.v0[ix] = np.linalg.solve(M, (alvo[ix] - t_)[..., None])[..., 0].astype(np.float32); p.T = None; print('   pele alisada', round(float(np.linalg.norm(alvo - x, axis=1).max()), 1), 'mm'); return p


def polegar_ate(p, l, sol, alvo, ini, solta=.45, fundo_=.6):
    """leva a polpa do polegar até um ponto da pele contornando o corpo (sem atravessar); ini: três direções no mundo, da base para a ponta"""
    from pessoa import _nat
    from scipy.optimize import minimize
    am = {o: v for o, v in amostras(p, l, 3).items() if o.startswith('polegar')}; d0 = [un(v) for v in ini]; alvo = G(alvo, float); q3 = p.a0[p.wi[np.arange(len(p.wi)), np.argmax(p.wp, 1)] == p.ix[f'polegar3.{l}']]
    def fundo(P_): _, j = sol.K.query(P_); return -((P_ - sol.v[j]) * sol.n[j]).sum(1)
    def poe(x):
        ds = [un(d0[k] + G(x[3 * k:3 * k + 3])) for k in range(3)]
        for k, v in enumerate(ds): _nat(p, f'polegar{k + 1}.{l}', v)
        p.T = None; return ds
    def custo(x):
        ds = poe(x); c = 14 * float((G(x) ** 2).sum()) * solta
        for o, q in am.items(): z = p.leva(*q); c += (.6 if o == 'polegar1' else 2.) * max(float(fundo(z).max()) - fundo_, 0) ** 1.4; z3 = z
        c += 1.1 * float(np.linalg.norm(z3 - alvo, axis=1).min()) + 40 * sum(max(.35 - float(ds[k] @ ds[k + 1]), 0) ** 2 for k in (0, 1)); return c
    m = min((minimize(custo, x0, method='Powell', options=dict(maxiter=5, xtol=.02, ftol=.02)) for x0 in (np.zeros(9),)), key=lambda r: r.fun); poe(m.x); z = p.leva(*am['polegar3']); k = int(np.linalg.norm(z - alvo, axis=1).argmin()); print('   polegar até o ponto: custo', round(float(m.fun), 1), 'distância', round(float(np.linalg.norm(z[k] - alvo)), 1), {o: round(float(fundo(p.leva(*q)).max()), 1) for o, q in am.items()}); return z[k]


def c145d():
    """braço caído: o braço sobe até a linha do ombro (transparente) e desce devagar"""
    p = paciente(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; W, H = 860, 860; solto(p, 'L'); solta_ = dict(flex=SOLTA, polegar=(2, 3, 5, 0), abre=2)
    membro(p, 'R', braco=un((-.66, -.08, -.66)), antebraco=un((-.60, -.12, -.74))); natural(p, 'R', un((-.52, -.12, -.80)), 20); dedos(p, 'R', solta_['flex'], solta_['polegar'], abre=2)
    g = paciente(NV); em_pe(g, (0, 0), (0, -1)); u2 = un((-1, -.10, .02)); membro(g, 'R', braco=u2, antebraco=u2); mao(g, 'R', u2, (0, -.3, -1)); dedos(g, 'R', solta_['flex'], solta_['polegar'], abre=2); med_(p, 'R'); med_(g, 'R')
    if ME: return
    S = cena_(W, H, (E_('CX', -260), 0, E_('CZ', 1330)), 0, 4, E_('LG', 1320)); ele(S, p, ('calca',)); S.pinta(luz=LZ_); v, f = g.pele(); br = sum((g.wp * (g.wi == g.ix[o])).sum(1) for o in g.ossos if o.endswith('.R') and o.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); m = br > .6; c = Camada().junta('pele', v, f[m[f].all(1)], 0, g.a0).fecha(); Z, N, I = cena.mapas(S.vi, c)
    z_ = lambda a: np.nan_to_num(a, nan=-1e9, neginf=-1e9); atras = np.isfinite(S.Z) & ~(z_(Z) > z_(S.Z) + 6); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, 'pele', alfa=np.where(atras, 0, .46).astype(np.float32) * (I >= 0), hachura=.10, lapis=.05, linha=.75)
    cena.moldura(S.F, lados='b', amp=.02); S.salva('i145d' + SUF, reduz=860); anota('i145d' + SUF, ombro=J('braco.R'), cot=J('antebraco.R'), punho=J('mao.R'), mao=J('medio2.R'), alto=g.junta('medio2.R'), punho_alto=g.junta('mao.R'))


def c214(n):
    """as paradas 2, 4 e 7 do exame completo"""
    p, d = paciente(NV), medico(NV); W = H = 440; J = p.junta
    if n == 2:
        S = cena_(W, H, (0, -330, 900), 62, 8, 2040); na_beira(p, incl=0, braco=False, abre=.17); AR.OLHO = None; maos_no_joelho(p, ls='R'); membro(p, 'L', braco=un((.10, -.66, -1)), antebraco=un((-.10, -1, .06))); natural(p, 'L', un((-.10, -1, .02)), -8); dedos(p, 'L', SOLTA, (2, 3, 5, 0), abre=2); AR.olha(S)
        em_pe(d, (E_('DX', -40), E_('DY', -1080)), (E_('FX', .08), 1), lombar=4, torax=4, pescoco=4, cabeca=16); pega_pulso(d, 'R', p, 'L', E_('RE', 40), E_('TV', .20)); med_(d, 'R'); med_(p, 'L')
        if ME: return
        ele(S, p, ('camiseta', 'calca')); moveis(S, maca_beira() + sapatos(d)); dr(S, d, grosso=1.4, barra=640., **QK)
    if n == 4:
        S = cena_(W, H, (0, -330, 900), 62, 8, 2040); a, m = ausculta_sentado(p, d, S)
        if ME: return
        ele(S, p, ('calca',)); moveis(S, maca_beira() + esteto_ouvidos(d, a, m, (0, 0, -150), 1.35) + sapatos(d)); dr(S, d, esteto=False, barra=640., **QK)
    if n == 7:
        S = lado_direito(W, H, 2040, -20, 880, 12); a, m = ausculta_lado(p, d, S)
        if ME: return
        x = float(p.ponto('cabeca', G([0, 30, 1560.]))[0]); ele(S, p, ('calca',)); moveis(S, maca(-930, 930, 797, larg=640, y=0, gros=96, chao_=0.) + travesseiro(x - 10, 797, 20, tam=(330, 470, 118)) + esteto_ouvidos(d, a, m, (0, -40, 60), 1.35) + sapatos(d)); dr(S, d, esteto=False, barra=640., **QK)
    S.pinta(luz=LZ_, amostras=16); pt = [(*d.junta(f'pe.{l}')[:2], 150) for l in 'LR'] + ([(x_, 80 + s_ * 260, 60) for x_ in (-330, 330) for s_ in (-1, 1)] if n < 5 else [(x_, s_ * 260, 60) for x_ in (-840, 840) for s_ in (-1, 1)])
    chao_som(S, [d], pt); nome = f'exame-{n}' + SUF; S.salva(nome, reduz=W); anota(nome, cab=J('cabeca', True), torax=J('torax2'), med=d.junta('cabeca', True))


def c156b():
    """Appley: de bruços, joelho a 90 graus. Uma mão aperta o calcanhar, a outra gira pela ponta; o pé aparece inteiro entre as duas"""
    from i_perna import prono
    p, d = paciente(NV), medico(NV); prono(p); membro(p, 'R', coxa=(1, .05, .02), perna=(.03, .0, 1), pe=un((.95, E_('PEY', .10), E_('PEZ', .0)))); poe(p, 60, 640, 0); J = p.junta; W, H = 1100, 820; S = cena_(W, H, (E_('CX', 88), 0, E_('CZ', 1120)), 0, E_('EL', 9), E_('LG', 1830)); AR.olha(S)
    em_pe(d, (E_('DX', 470), E_('DY', 700)), (E_('FX', -.02), -1), lombar=E_('LO', 14), torax=6, pescoco=2, cabeca=8, gira=E_('GI', 0)); sl = so_membro(p, 'R', ('perna', 'pe')); q = p.cab[p.ix['pe.R']]
    a = raio_(p, p.ponto('pe.R', q + G([0, E_('HY', 40), -30.])), (0, 0, 1))[0]; b = raio_(p, p.ponto('pe.R', q + G([-14, E_('BY', -150), -34.])), (0, 0, 1))[0]; print('   calcanhar', a.round(), 'ponta', b.round(), 'dedos', p.junta('artelhos.R', True).round())
    k = dict(cone=60, ini=(E_('I0', -4.), 6., 4.), lim=(E_('L0', 60), 62, 40), po=(4, 6, 6, 0), abre=3)
    mao_em(d, 'R', sl, a, un((E_('RX', -.20), .10, 1)), un((E_('RU', .25), -.95, -.15)), polegar=POLG, **k); mao_em(d, 'L', sl, b, un((E_('LX', .20), .10, 1)), un((E_('LU', -.20), -.95, -.15)), polegar=POLG, **k); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('short',), oculos=False); moveis(S, maca(-930, 960, 637, larg=640, gros=96, chao_=0.) + travesseiro(-760, 637, 0, (300, 440, 70))); dr(S, d, grosso=1.4, barra=480., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i156b' + SUF, reduz=int(W * ESC)); anota('i156b' + SUF, junta=J('perna.R') + G([0, -40, 30.]), joelho=J('perna.R'), pe=J('pe.R'), dedos=J('artelhos.R'))


def c214_2(): c214(2)
def c214_4(): c214(4)
def c214_7(): c214(7)


if __name__ == '__main__': globals()[sys.argv[1]]()
