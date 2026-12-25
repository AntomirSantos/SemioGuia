"""206: a criança no colo de quem cuida, e a mão do médico no pulso da pessoa idosa (213). uso: i_colo.py s206|s213"""
from i_bebe import *
from poses import dir_, na_cadeira, topo_em, leva_a, mao_na_coxa, braco_
from i_psi import tec
import expressao
from encosta import Casca

QK = globals().get('QK', {})


def sorri(p, f=1., ab=0.):
    """sorriso leve de boca fechada (adultos)"""
    z, x = (1508.5, 28) if p.sexo == 'male' else (1465.5, 24)
    for s in (1, -1): expressao.move(p, (s * x, z), (11, 8), (s * 2.0 * f, 1.4 * f, 4.4 * f)); expressao.move(p, (s * (x + 12), z + 24), (14, 12), (s * .9 * f, -1.6 * f, 1.8 * f))
    p.T = None


def anel_brinquedo(c, eixo, R=31., r=6.4):
    """argola lisa de brinquedo: centro, eixo e raios"""
    e = un(eixo); a = un(np.cross(e, G([0, 0, 1.])) if abs(e[2]) < .9 else G([1., 0, 0])); b = np.cross(e, a); th = np.linspace(0, 2 * np.pi, 41); return cano([G(c) + R * (np.cos(x) * a + np.sin(x) * b) for x in th], r, n=90)


def na_barriga(p, x, y, z, raio=16.):
    """ponto e normal da pele do bebê perto de (x, y, z) nas medidas dele (p.v0)"""
    k = np.argsort(((p.v0 - G([x, y, z])) ** 2).sum(1))[:60]; v, f = p.pele(); n = normais(G(v, float), f); return v[k].mean(0), un(n[k].mean(0))


def suave_ela(p, m=1., b=1.):
    """rosto sereno: canto da boca um pouco para cima e parte de dentro da sobrancelha solta (mulher)"""
    for s_ in (1, -1):
        expressao.move(p, (s_ * 23.5, 1466), (9, 6), (s_ * 1.0 * m, .6 * m, 2.6 * m)); expressao.move(p, (s_ * 13, 1554), (10, 7), (s_ * .5 * b, 0, 3.4 * b)); expressao.move(p, (s_ * 38, 1557), (14, 8), (0, 0, -1.0 * b))
    p.T = None


P.CORES.setdefault('blusa_l', ['#F3ECF7', '#DCCDE8', '#BCA6CF', '#8A72A2', '#58456C'])


def pontos_de(p, ossos, cond=None, passo=3):
    w = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in ossos) > .6
    if cond is not None: w = w & cond(p.v0)
    return np.nonzero(w)[0][::passo]


def deita_perna(p, l, sol, D, abre=.14, sobra=-2.5):
    """perna da criança apoiada em outra pessoa: a coxa desce até encostar e depois a perna dobra até encostar, sem entrar"""
    k = 1 if l == 'L' else -1; o = p.ix[f'coxa.{l}']; h, t = p.cab[o], p.cau[o]; co = pontos_de(p, [f'coxa.{l}'], lambda v: ((v - h) @ (t - h)) / ((t - h) @ (t - h)) > .30); pe_ = pontos_de(p, [f'perna.{l}', f'pe.{l}', f'artelhos.{l}'])
    def poe(z, y): c = D(k * abre, -1, z); a = np.arctan(z) - np.radians(y); membro(p, l, coxa=c, perna=D(k * abre * .5, -np.cos(a), np.sin(a)), pe=D(k * .18, -np.cos(a + 1.25), np.sin(a + 1.25))); p.T = None; return p.pele()[0]
    z = .60
    while z > -.30 and sol.funda(poe(z - .04, 4.)[co]).max() < sobra: z -= .04
    y = 4.
    while y < 95 and sol.funda(poe(z, y + 4.)[pe_]).max() < sobra: y += 4.
    v = poe(z, y); print('perna', l, 'coxa', round(z, 2), 'joelho', y, 'entra', round(float(sol.funda(v[np.r_[co, pe_]]).max()), 1)); return z, y


def s206():
    W, H = 1500, 1000; LG = float(os.environ.get('LG', 1540)); S = cena_(W, H, G([float(os.environ.get('CX', 78)), 0, 792.]), 0, 8, LG); AR.OLHO = None
    m = mulher(NV); suave_ela(m, float(os.environ.get('EM', 1.)), float(os.environ.get('EB', 1.))); fm = (1, -.80); Dm = dir_(fm); zm = na_cadeira(m, (-330, 60), fm, abre=.12, incl=-3, pescoco=6, cabeca=12, gira=-9); m.T = None; sm = solido((G(m.pele()[0], float), m.pele()[1]))
    p = juntas0(cria('lactente', NV)); escala(p, 1.09); fb = (1, -.64); Rb = vira(fb); Db = dir_(fb); corpo_em(p, Rb @ rot((1, 0, 0), 6.))
    for l, k in (('L', 1), ('R', -1)): membro(p, l, coxa=Db(k * .14, -1, .30), perna=Db(k * .07, -1, .2), pe=Db(k * .12, -.4, 1))
    membro(p, 'R', braco=Db(-.24, .10, -1), antebraco=Db(.20, -1, .02)); mao(p, 'R', Db(.30, -1, .06), Db(1, .30, -.10)); membro(p, 'L', braco=Db(.34, .02, -1), antebraco=Db(.06, -.85, -.55)); mao(p, 'L', Db(.04, -.90, -.42), Db(-.30, -.35, -1)); dedos(p, 'L', (16, 22, 12), (6, 8, 6, 0), abre=0)
    p.dobra('pescoco', ('x', 3), ('z', -7)); p.dobra('cabeca', ('x', -2), ('z', -12)); p.T = None
    # senta no colo: desce até encostar nas coxas e recua até encostar no tronco dela, sem entrar
    qm = .5 * (m.junta('coxa.L') + m.junta('coxa.R')); jm = .5 * (m.junta('perna.L') + m.junta('perna.R')); al = .56 * qm + .44 * jm; b0 = .5 * (p.junta('coxa.L') + p.junta('coxa.R')); eixo = un(G([*(qm - jm)[:2], 0])); p.base = (p.base[0], p.base[1] + G([al[0] - b0[0], al[1] - b0[1], 760 - b0[2]]) - eixo * float(os.environ.get('REC', 110))); p.T = None
    qu = pontos_de(p, ['pelve', 'coxa.L', 'coxa.R'], lambda v: v[:, 2] > p.cab[p.ix['coxa.L']][2] - 45); tr = pontos_de(p, ['lombar', 'torax', 'torax2', 'cabeca', 'pelve'])
    def anda(d): p.base = (p.base[0], p.base[1] + G(d, float)); p.T = None; return p.pele()[0]
    def desce():
        for _ in range(90):
            if sm.funda(anda((0, 0, -4))[qu]).max() > 2.: break
        else: print('NÃO ACHOU O COLO')
        anda((0, 0, 4))
    desce()
    for _ in range(60):
        if sm.funda(anda(eixo * 4)[tr]).max() > 1.: anda(-eixo * 4); break
        if sm.funda(p.pele()[0][qu]).max() > 2.: anda((0, 0, 3))
    desce()
    print('colo', round(float(sm.funda(p.pele()[0][qu]).max()), 1), 'costas', round(float(sm.funda(p.pele()[0][tr]).max()), 1)); [deita_perna(p, l, sm, Db) for l in 'LR']
    # a mão direita do bebê fecha em volta da argola
    md = .5 * (p.junta('indicador1.R') + p.junta('minimo1.R')); pn = un(Db(1, .30, -.10)); dd = un(Db(.30, -1, .06)); dd = un(dd - (dd @ pn) * pn); tv = un(np.cross(pn, dd)); r_, R_ = 6.4, 29.; c0 = md - dd * 5. + pn * (r_ + 5.); am = amostras(p, 'R')
    for _ in range(12):
        ar = anel_brinquedo(c0 + pn * R_, dd, R_, r_); sa = solido(ar); e = float(sa.funda(p.leva(*am['mao'])).max())
        if e < .4: break
        c0 = c0 + pn * max(e - .3, .3)
    base0 = p.base; agarra(p, 'R', sa, pn, ini=(-4., 0., 0.), po=(6, 10, 8, 4), solta=0); polegar_abraca(p, 'R', [sa], pn, dd, ini=((.10, .55, .83), (-.75, .35, .56), (-.95, .10, .28))); p.base = base0; p.T = None
    # quem cuida segura o bebê pelo quadril com as duas mãos
    vb, fb_ = p.pele(); nb = p.wi; bra = pesos(p, 'braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo') > .5; fk = fb_[~bra[fb_].any(1)]; sb = solido((G(vb, float), fk)); zc = p.cab[p.ix['lombar']][2]; zh = p.cab[p.ix['coxa.L']][2]; zq = .55 * zc + .45 * zh; xl = float(np.abs(p.v0[(np.abs(p.v0[:, 2] - zq) < 4) & ~bra][:, 0]).max())
    for l, k in (('R', -1), ('L', 1)):
        a, n = na_barriga(p, k * xl, -6., zq); mao_em(m, l, sb, a, un(n * .8 + Db(k * .2, 0, .12)), Db(-k * .12, -1, -.06), cone=50, ini=(-10., 0., 0.), lim=(46, 40, 26), entra=.8, polegar=(Db(k * .20, -.62, .76), Db(-k * .05, -.86, .50), Db(-k * .12, -.95, .26)))
    d = medico(NV); XD, YD = float(os.environ.get('XD', 515)), float(os.environ.get('YD', -222)); fd = (-.80, -1); Dd = dir_(fd); zd = na_cadeira(d, (XD, YD), fd, incl=20, pescoco=-2, cabeca=4, gira=-10); d.dobra('pescoco', ('z', -14)); d.dobra('cabeca', ('z', -18)); d.T = None
    zp, zt = p.cab[p.ix['torax2']][2], p.cab[p.ix['torax']][2]; a, n = na_barriga(p, .20 * xl, -90., .62 * zp + .38 * zt); n = un(n * .8 + Db(0, -1, .05) * .2); print('ouve', a.round(), n.round(2)); sp = solido((G(p.pele()[0], float), p.pele()[1])); ad = {q: x for q, x in amostras(d, 'R', 10).items()}; dentro = lambda q: max(float(sp.funda(q.leva(*x)).max()) for x in ad.values() if len(x[0])); ex = lambda q: 5. * max(dentro(q) + 2.5, 0.)
    pu, hs = AR.pinca_bem(d, 'R', a + n * 29, un(-n + G([.10, 0, -.10])), G([0, -.85, -.52]), extra=ex, flex={'indicador': (30, 44, 20), 'medio': (36, 50, 24), 'anelar': (48, 56, 28), 'minimo': (56, 60, 32)}, polegar=(8, 14, 12, 14))
    jo, qd = d.junta('perna.L'), d.junta('coxa.L'); c_ = topo_em(d, .36 * qd + .64 * jo, 18, ('coxa.L', 'perna.L')); r = AR.pousa_bem(d, 'L', c_, (0, 0, 1), Dd(-.20, -1, -.12), folga=24., flex={'indicador': (4, 8, 5), 'medio': (5, 10, 5), 'anelar': (6, 12, 6), 'minimo': (10, 16, 8)}, polegar=(6, 8, 6, -8), abre=1, cone=50)
    pec = cadeira(-330, 60, zm, frente=(*fm, 0)) + cadeira(XD, YD, zd, frente=(*fd, 0)) + [('conta_r', ar)] + esteto_ouvidos(d, a, n, (10, -190, -70), 1.35) + sapatos(d); vd = solido((G(d.pele()[0], float), d.pele()[1]))
    def onde(nome, sol, o, lim=1.):
        v = o.pele()[0][::3]; e = sol.funda(v); m = e > lim; b = [o.ossos[int(w[np.argmax(q)])] for w, q in zip(o.wi[::3][m], o.wp[::3][m])]; print(nome, round(float(e.max()), 1), {x: b.count(x) for x in sorted(set(b))})
    onde('bebê no médico', vd, p); onde('médico na mulher', sm, d); onde('médico no bebê', solido((G(p.pele()[0], float), p.pele()[1])), d); onde('mulher no médico', vd, m); print({q: {a_: round(float(b_)) for a_, b_ in AR.mede(o, l).items()} for q, o, l in (('mR', m, 'R'), ('mL', m, 'L'), ('dR', d, 'R'), ('dL', d, 'L'))}); return S, m, p, d, pec, (a, n), (W, H)


if __name__ == '__main__':
    q = sys.argv[1]
    if q == 's206':
        S, m, p, d, pec, (a, n), (W, H) = s206(); [os._exit(0) for _ in '1' if os.environ.get('MEDE')]; roupa = roupinha(p, 'body', manga=.55, folga=3.4, perna=.55, gola=(26., 74.))
        ela(S, m, ('camiseta', 'legging'), tecido=tec('blusa_l', 'calca_ele'), olhar=(4, -14)); poe_cria(S, p, roupa, 0, tecido=lambda n: 'body', olhar=(12, 4), mais=maos.soma(penugem(p), maos.detalhes(p, mm=2.))); dr(S, d, esteto=False, grosso=1.4, corte=915., olhar=(-8, -6), **QK)
        moveis(S, pec); S.pinta(luz=LZ_); chao_som(S, [m, d]); cena.moldura(S.F, lados='b', amp=.03); S.salva('i206', reduz=int(W * ESC)); anota('i206', peito=a, crianca=p.junta('cabeca', True), colo=p.junta('pelve'), medico=d.junta('cabeca', True), cuidador=m.junta('cabeca', True), argola=.5 * (p.junta('mao.R') + p.junta('medio1.R')))
    if q == 's206z':
        S, m, p, d, pec, (a, n), (W, H) = s206(); c = .5 * (p.junta('mao.R') + p.junta('medio1.R')); S = cena_(700, 700, c, float(os.environ.get('AZ', 0)), 8, 190); poe_cria(S, p, roupinha(p, 'body', manga=.55, folga=3.4, perna=.55, gola=(26., 74.)), 0, tecido=lambda n: 'body', olhar=(12, 4)); moveis(S, [x for x in pec if x[0] in ('conta_r', 'metal', 'esteto')]); S.pinta(luz=LZ_); S.salva('i206z', reduz=700)
    if q == 's206r':
        m = mulher(NV); suave_ela(m, float(os.environ.get('EM', 1.)), float(os.environ.get('EB', 1.))); fm = (1, -.80); na_cadeira(m, (-330, 60), fm, abre=.12, incl=-3, pescoco=6, cabeca=float(os.environ.get('CC', 11)), gira=float(os.environ.get('GG', -4))); m.T = None; S = cena_(640, 700, m.junta('cabeca') + G([14, 0, 56]), 0, 8, 270); ela(S, m, ('camiseta', 'legging'), tecido=tec('blusa_l', 'calca_ele'), olhar=(float(os.environ.get('OH', 0)), float(os.environ.get('OV', -8)))); S.pinta(luz=LZ_); S.salva('i206r' + os.environ.get('SUF', ''), reduz=640)
