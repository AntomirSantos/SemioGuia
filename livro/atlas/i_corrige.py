"""Cenas refeitas na revisão de anatomia (2 palpação, 17, 18, 21, 42, 75, 77, 202 alucinação). uso: i_corrige.py <nome>
Regra das mãos: cotovelo baixo, punho quase reto, dedos abertos e apoiados pela polpa, nada afundado."""
from poses import *
from tronco import CORACAO, CORON, ESTERNO, CLAV, NC, FIGADO, costelas
from i_bebe import *
from arterias import OSSO, cadeia
from gente import tubo
from pessoa import rot
import cena, cv2
E_ = lambda k, v: float(os.environ.get(k, v)); SUF = os.environ.get('SUF', ''); ME = 'MEDE' in os.environ
num = lambda q: {k: (round(float(x)) if k != 'alca' else round(float(x), 2)) for k, x in q.items()}


def dois_dedos(d, l, sp, alvo, fora, para, cone=16, passo=8, junta=.085, polegar=None, po=(6, 8, 8, 6), nome='', **k):
    """indicador e médio esticados, lado a lado, com as polpas encostadas em 'alvo' (na pele do sólido sp). polegar: direções iniciais para ele apoiar por trás"""
    fl = {'indicador': (-4, 2, 1), 'medio': (-2, 3, 1), 'anelar': (E_('AN', 84), 98, 52), 'minimo': (E_('AN', 84) + 5, 102, 54)}; fora, para = un(fora), un(para); am = amostras(d, l); fo = 4.; r = AR.pousa_bem(d, l, alvo, fora, para, cone=cone, passo=passo, folga=fo, flex=fl, polegar=po, abre=7, ponta=True, **k); fun = lambda o: float(sp.funda(d.leva(*am[o])).max())
    def poe(fo_):
        AR.refaz(d, l, alvo, fora, para, r, folga=fo_, flex=fl, polegar=po, abre=7, ponta=True); u = un(d.junta(f'indicador3.{l}', True) - d.junta(f'indicador1.{l}')); w = un(d.junta(f'medio3.{l}', True) - d.junta(f'medio1.{l}')); m_ = un(u + w); c = d.junta(f'medio1.{l}') - d.junta(f'indicador1.{l}'); c = un(c - (c @ m_) * m_); aponta_dedo(d, l, 'indicador', un(m_ + junta * c), 3., 1.); aponta_dedo(d, l, 'medio', un(m_ - junta * c), 5., 3.); d.T = None; return m_ - junta * c
    for _ in range(9):
        dm = poe(fo); q = max(fun(f'{x}{i}.{l}' if f'{x}{i}.{l}' in am else f'{x}{i}') for x in ('indicador', 'medio') for i in (2, 3)) - .9
        if abs(q) < .25: break
        fo += float(np.clip(q if q > -8 else -4., -4, 6))
    hs = []
    for h in np.arange(-.30, .46, .015): aponta_dedo(d, l, 'medio', un(dm - h * fora), 5., 3.); d.T = None; hs.append((abs(max(fun('medio3'), fun('medio2')) - .8), h))
    h = min(hs)[1]; aponta_dedo(d, l, 'medio', un(dm - h * fora), 5., 3.); d.T = None; print('médio: inclina', round(float(h), 2), 'sobra', round(min(hs)[0], 1), 'folga', round(fo, 1))
    if polegar: polegar_abraca(d, l, [sp], -fora, para, ini=polegar)
    print(nome, 'dedos', {o: round(fun(o), 1) for o in am if fun(o) > -3}, num(AR.mede(d, l))); return r


def c17():
    """o pulso radial: antebraço da paciente em pé, palma para quem olha, com osso, tendão e artéria aparecendo pela pele; o médico deita o indicador e o médio, juntos, sobre a artéria, e o polegar fica atrás"""
    p = mulher(NV); membro(p, 'R', braco=(-.2, .6, -.3), antebraco=(-1, 0, 0)); mao(p, 'R', (-1, .02, .02), (0, -1, 0)); dedos(p, 'R', {'indicador': (-2, 6, 4), 'medio': (2, 9, 5), 'anelar': (6, 12, 7), 'minimo': (9, 13, 8)}, (2, 3, 5, 0), abre=3); p.base = (p.base[0], p.base[1] - p.junta('mao.R')); p.T = None; ES = G([-1., 1, 1])     # as peças do atlas são do lado esquerdo: espelha
    A = [G(OSSO[k], float) for k in ('cotovelo', 'punho', 'dedo')]; B = [p.junta('antebraco.R') * ES, p.junta('mao.R') * ES, p.junta('medio3.R', True) * ES]; leva_ = lambda v: cadeia(v.astype(float), A, B) * ES
    OS = ['FJ3277', 'FJ3286', 'FJ3278', 'FJ3268', 'FJ3283', 'FJ3257', 'FJ3285', 'FJ3276', 'FJ3261', 'FJ3284', 'FJ3240', 'FJ3243', 'FJ3246', 'FJ3249', 'FJ3252']; M = G([[0, 0, 1.], [0, 1., 0], [-1., 0, 0]]); T_ = lambda v: G(v, float) @ M.T
    ossos_ = [(k, T_(leva_(cena.malha(k)[0])), cena.malha(k)[1][:, ::-1]) for k in OS]
    p.base = (M @ p.base[0], M @ p.base[1]); p.T = None;
    v, f_ = p.pele(); w_ = sum((p.wp * (p.wi == i)).sum(1) for i, n in enumerate(p.ossos) if n.endswith('.R') and n.split('.')[0].rstrip('123') in ('antebraco', 'mao', 'polegar', *DED)) > .6; nv = normais(G(v, float), f_); sp = Solido(v[w_], nv[w_]); vb, nb = v[w_], nv[w_]; vz = vb; q_ = (np.abs(vb[:, 0]) < 90) & (np.abs(vb[:, 2]) < 180); vb, nb = vb[q_], nb[q_]
    def frente_(x, z): k = vb[nb[:, 1] < -.35]; e_ = np.hypot(k[:, 0] - x, k[:, 2] - z); o_ = np.argsort(e_)[:4]; g_ = 1 / (e_[o_] + .5); return G([x, float((k[o_, 1] * g_).sum() / g_.sum()), z])
    zs = np.arange(-168., 13., 12.); bo = G([np.quantile(vz[np.abs(vz[:, 2] - z) < 5][:, 0], (.002, .998)) for z in zs]); me, ha = np.convolve(np.r_[bo.mean(1)[0], bo.mean(1), bo.mean(1)[-1]], [.25, .5, .25], 'valid'), np.convolve(np.r_[np.diff(bo, axis=1)[0, 0], np.diff(bo, axis=1)[:, 0], np.diff(bo, axis=1)[-1, 0]], [.25, .5, .25], 'valid') / 2
    def fr(a, b, c): x = [float(np.interp(z, zs, me) + k * np.interp(z, zs, ha)) for z, k in ((-168, a), (-60, b))]; q = np.polyfit((-168, -60, 6), (x[0], x[1], x[1] + c), 2); return lambda z: float(np.polyval(q, z))
    zart, ztd = fr(E_('A0', .34), E_('A1', .43), 3.), fr(-.06, .05, 3.5)
    def fio_(g, fundo, r, ate): z_ = np.linspace(-168, ate, 15); return tubo(G([frente_(g(z), z) + G([0, fundo, 0]) for z in z_]), r, r, n=150, lados=16)
    arte = fio_(zart, 4.2, [2.9, 2.7, 2.5], 10.); tend = fio_(ztd, 3.6, [2.7] * 3, 16.)
    z0 = E_('Z0', -36); alvo = frente_(zart(z0) + E_('RA', 6), z0); lar = np.quantile(vb[np.abs(vb[:, 2] - z0) < 4][:, 0], (0, 1)); print('punho x', lar.round(1), 'artéria', round(zart(z0), 1), 'alvo', alvo.round(1))
    d = medico(NV); d.base = (rot((0, 0, 1), E_('DG', 90)), np.zeros(3)); d.T = None; d.base = (d.base[0], G([E_('DX', -430), E_('DY', -30), E_('DZ', 250)]) - d.junta('braco.R')); d.T = None; AR.OLHO = None; fora = un((E_('NX', -.10), -1, 0)); para = un((1, 0, E_('PZ', -.30)))
    dois_dedos(d, 'R', sp, alvo, fora, para, polegar=((.55, .0, .83), (.78, -.22, .58), (.93, -.25, .25)), nome='c17')
    print('polegar', [d.junta(f'polegar{i}.R').round().tolist() for i in (1, 2, 3)], d.junta('polegar3.R', True).round(), 'dorso y', float(vb[np.abs(vb[:, 2] + 20) < 5][:, 1].max().round()))
    if ME: return
    e = np.radians(E_('EL', 4)); W = 1000; H = 1000; S = Palco(int(W * ESC), int(H * ESC), G([E_('CX', -56), 0., E_('CZ', 8)]), (1, 0, 0), (0, np.sin(e), np.cos(e)), E_('LG', 330), 5); ela(S, p, (), cabelo=None, so=so_braco('R', 1.05)); S.cam[0]['cam'] = sem_olhos(S.cam[0]['cam']); so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_, amostras=16)
    u = Vista(*S.cfg, S.W, S.H); Zp, _, _ = u.raios(S.cam[0]['cam']); livre = np.isfinite(Zp) & (np.nan_to_num(Zp, nan=-1e9) > np.nan_to_num(S.Z, nan=-1e9) - .8); Y = (S.H / 2 - np.arange(S.H) - .5)[:, None] * S.vi.mm + E_('CZ', 8); meio = P.sobe(Y, -150, -112) * (1 - P.sobe(Y, 30, 78))
    def camada_(pecas, cor, alfa, linha=.8, hach=.15, m=None): c = cena.Camada(); [c.junta(n, v, f, 0) for n, v, f in pecas]; c.fecha(); Z, N, I = cena.mapas(S.vi, c); a = (alfa * P.borra(livre.astype(np.float32), 1.2) * (meio if m is None else m) * (I >= 0)).astype(np.float32); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, lambda n: cor, alfa=a, hachura=hach, linha=linha)
    camada_(ossos_, 'osso', .42); camada_([('tendao', *tend)], 'cartilagem', .80, m=P.sobe(Y, -146, -112) * (1 - P.sobe(Y, -2, 16))); camada_([('radial', *arte)], 'arteria', .97, 1., m=P.sobe(Y, -152, -130) * (1 - P.sobe(Y, -6, 8)))
    # o polegar do médico, escondido atrás do punho: contorno tracejado
    r_ = 9.; b1 = G([E_('PX', -10), 0, E_('PY', -9)]); u1 = un((1, 0, E_('PI', -.10))); v1 = G([-u1[2], 0, u1[0]]); a1 = b1 - u1 * 40; arco = [b1 + r_ * (np.cos(t) * v1 + 1.15 * np.sin(t) * u1) for t in np.linspace(0, np.pi, 40)]; c_ = np.vstack([np.linspace(a1 + r_ * v1, arco[0], 60)[:-1], arco, np.linspace(arco[-1], a1 - r_ * v1, 60)[1:]]); c_ = S.vi.pixel(c_)[:, :2].astype(np.float32); m = np.zeros((S.H, S.W), np.uint8); cv2.fillPoly(m, [np.round(c_ * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c_, axis=0), axis=1))]; L = np.zeros((S.H, S.W), np.uint8); e_ = S.W / 1040.
    for a0 in np.arange(0, s_[-1], 17 * e_): j = (s_ >= a0) & (s_ <= a0 + 10 * e_); (cv2.polylines(L, [np.round(c_[j] * 16).astype(np.int32)], False, 255, max(1, int(round(2.6 * e_))), cv2.LINE_AA, 4) if j.sum() > 1 else None)
    on = P.borra(livre.astype(np.float32), 1.); t = (P.borra(m.astype(np.float32) / 255, 1.5) * on * .20)[..., None]; S.F.img = S.F.img * (1 - t * (1 - P.hexa('#A8623F'))); a = (L.astype(np.float32) / 255 * on * .92)[..., None]; S.F.img = S.F.img * (1 - a) + P.hexa('#7A2E1E') * a; yy, xx = np.nonzero((m > 0) & livre); print('polegar atrás px', len(xx))
    json.dump([float(xx.mean() / S.W), float(yy.mean() / S.H)] if len(xx) else [0, 0], open(PL.rstrip('/') + '/i17-pol.json', 'w')); cena.moldura(S.F, lados='edcb', amp=.035); S.salva('i17' + SUF, reduz=int(W * ESC)); anota('i17' + SUF, artesq=G([zart(-100), -40, -100]), alvo=alvo, dedo=d.junta('medio3.R', True), ind=d.junta('indicador3.R', True), sulco=G([.5 * (zart(-8) + ztd(-8)), -40, -8.]), tendao=G([ztd(-86), -40, -86.]))


def raio_(p, o, n, lim=140.):
    """ponto da pele saindo de o (dentro do corpo) na direção n"""
    import trimesh
    v, f_ = p.pele(); m = trimesh.Trimesh(v, f_, process=False); n = un(n); loc, _, t = m.ray.intersects_location([G(o, float)], [n], multiple_hits=True); k = (loc - o) @ n; k = np.where((k > 0) & (k < lim), k, 1e9); j = int(k.argmin()); return loc[j], m.face_normals[t[j]]


def punho_(p, l, recuo=28., rad=.62):
    """o lugar do pulso radial: devolve o ponto na pele e as direções do antebraço F (para a mão), V (face da palma) e T (lado do polegar)"""
    w, e = p.junta(f'mao.{l}'), p.junta(f'antebraco.{l}'); F = un(w - e); r = p.junta(f'indicador1.{l}') - p.junta(f'minimo1.{l}'); T = un(r - (r @ F) * F); V = np.cross(T, F) * (1 if l == 'R' else -1); return raio_(p, w - F * recuo, V + rad * T)[0], F, V, T


def so_membro(p, l, nomes=('antebraco', 'mao', 'polegar', *DED)):
    """só o antebraço e a mão de alguém, como sólido para medir contato"""
    v, f_ = p.pele(); w = sum((p.wp * (p.wi == i)).sum(1) for i, n in enumerate(p.ossos) if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in nomes) > .6; nv = normais(G(v, float), f_); return Solido(v[w], nv[w])


def todo(p): v, f_ = p.pele(); return Solido(v, normais(G(v, float), f_))


def ergue_punho(p, l, braco, F, V, flex=None, abre=2):
    """antebraço apoiado no cotovelo e levantado, palma para V: o punho fica à vista"""
    membro(p, l, braco=braco, antebraco=F); F = un(F); mao(p, l, un(F + G([.10, 0, -.10])), V); dedos(p, l, flex or {'indicador': (-4, 6, 4), 'medio': (0, 10, 6), 'anelar': (4, 14, 8), 'minimo': (8, 18, 10)}, (2, 3, 5, 0), abre=abre); p.T = None


def med_(q, *ls):
    for l in ls: print('   mede', l, num(AR.mede(q, l)))


def plano_(p, a, r=62., corte=.35):
    """normal média da pele em volta de a: a palma pousa nela, e não na normal de um ponto só"""
    v, f_ = p.pele(); nv = normais(G(v, float), f_); k = np.linalg.norm(v - a, axis=1); m0 = un(nv[k < 14].mean(0)); return un(nv[(k < r) & (nv @ m0 > corte)].mean(0))


PALMA = dict(ini=(-9., -2., 0.), lim=(26, 22, 14), po=(2, 2, 2, -10), abre=3)      # mão aberta e pousada
POLG = ((.60, .80, .02), (.72, .69, .06), (.80, .59, .10))                                       # polegar deitado ao lado, na pele
COR_ = [(CORACAO, 'coracao'), (CORON, 'arteria')]


def solta_dedos(d, l, sol, po=(4, 6, 6, 0), abre=1, lim=1.3):
    """nenhum dedo entra na pele: solta a dobra de cada um até só encostar (usa os ângulos que mao_em deixou em d.flexao)"""
    fl = {q: list(v) for q, v in d.flexao.items()}; am = amostras(d, l); fun = lambda q: max(float(sol.funda(d.leva(*am[f'{q}{i}'])).max()) for i in (1, 2, 3))
    for q in DED:
        for _ in range(40):
            if fun(q) < lim: break
            fl[q] = [fl[q][0] - .7, fl[q][1] - 1.3, fl[q][2] - 1.1]; dedos(d, l, {a: tuple(v) for a, v in fl.items()}, po, abre=abre); d.T = None
    d.flexao = {a: tuple(v) for a, v in fl.items()}; print('   dedos', l, {q: ([round(x) for x in fl[q]], round(fun(q), 1)) for q in DED})


def pega_pulso(d, l, p, lp, recuo=30, tv=.20, cone=30):
    """segura o punho levantado do paciente: indicador e médio passam por cima da borda do polegar e encostam na artéria; anelar e mínimo ficam soltos; o polegar apoia por trás"""
    pr, F, V, T = punho_(p, lp); sp = so_membro(p, lp); w = p.junta(f'mao.{lp}'); i, m = d.junta(f'indicador1.{l}'), d.junta(f'minimo1.{l}'); b = raio_(p, w - F * recuo, T - .35 * V)[0]
    mao_em(d, l, sp, b, un(T - tv * V), V, cone=cone, ini=(-6., 6., 4.), lim=(66, 88, 52), po=(4, 6, 6, 0), abre=2); fl = d.flexao; fl['anelar'] = tuple(x - q for x, q in zip(fl['anelar'], (26, 16, 8))); fl['minimo'] = tuple(x - q for x, q in zip(fl['minimo'], (34, 22, 10))); dedos(d, l, fl, (4, 6, 6, 0), abre=1); d.T = None; d.flexao = fl; solta_dedos(d, l, sp)
    polegar_abraca(d, l, [sp], -un(T - tv * V), V, ini=((.40, .55, .74), (.62, .10, .78), (.70, -.20, .68))); return pr


def apoia_punho(d, l, p, lp, recuo=30, m=.55, cone=30, alto=0.):
    """segura o punho do paciente por baixo: a palma ampara o dorso e a borda do mínimo, e as polpas chegam à artéria pela frente"""
    pr, F, V, T = punho_(p, lp); sp = so_membro(p, lp); w = p.junta(f'mao.{lp}'); fo = un(-T - m * V); b = raio_(p, w - F * recuo + T * alto, fo)[0]
    mao_em(d, l, sp, b, fo, V - m * T, cone=cone, ini=(-6., 6., 4.), lim=(80, 92, 56), po=(4, 6, 6, 0), abre=2, polegar=((.40, .55, .74), (.62, .10, .78), (.70, -.20, .68))); return pr


def solta_lado(p, l, ang=0.):
    """deitado: o braço que não está sendo examinado descansa ao lado do corpo, com a mão pousada na maca, sem entrar na coxa nem no colchão"""
    from i_corrige2 import ao_lado; ao_lado(p, l)


def c2b():
    """palpação: a palma direita aberta no meio do abdome, cotovelo baixo; a outra mão solta ao lado do corpo"""
    p, d = paciente(NV), medico(NV); deita(p, 4); solta_lado(p, 'L', 4); S = lado_direito(640, 640, E_('LG', 1720), E_('CX', -110), 930, 14); AR.olha(S); fr = (E_('FX', -.42), .90); em_pe(d, (E_('DX', 120), E_('DY', -500)), fr, lombar=E_('LO', 20), torax=12, pescoco=2, cabeca=8, gira=E_('GI', 0)); sp = todo(p)
    a, _ = pele_perto(p, 'lombar', (E_('X1', -10), 0, E_('Z1', 1050)), (0, -1, 0)); n = plano_(p, a); mao_em(d, 'R', sp, a, n, un((E_('PX', -.75), .66, 0)), cone=28, polegar=POLG, **PALMA); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, leito(p, 4) + sapatos(d)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); S.salva('i2b' + SUF, reduz=640)


def c18(zoom=False):
    """o pulso e a ponta do coração ao mesmo tempo: a mão esquerda firma o estetoscópio no ápice, a direita segura o punho levantado do paciente"""
    from tronco import cart
    p, d = paciente(NV), medico(NV); AN = E_('AN_', 6); deita(p, AN); solta_lado(p, 'L', AN); S = lado_direito(1100, 800, E_('LG', 1620), E_('CX', -200), E_('CZ', 1112), E_('EL', 20), 0); AR.olha(S); AR.BAIXO = E_('BX_', .35); GR_ = [(costelas(10) + ESTERNO, 'osso'), (cart(10), 'cartilagem')]
    ergue_punho(p, 'R', (.90, -.30, -.10), un((E_('AX', .76), E_('AY', .32), E_('AZ', .66))), (0, 1, .12)); FR = E_('FRENTE', 1); fr = (E_('FX', 0 if FR else -.75), 1 if FR else .66); em_pe(d, (E_('DX', -160 if FR else 150), E_('DY', -520 if FR else -470)), fr, lombar=E_('LO', 20), torax=12, pescoco=E_('PE_', -12), cabeca=E_('CA_', -9), gira=E_('GI', 0))
    a, n = pele_perto(p, 'torax', (82, 0, 1207), (.10, -1, 0)); n = plano_(p, a, 40.); u = un((E_('UX', .50 if FR else -.60), .80, 0)); AR.pousa_bem(d, 'L' if FR else 'R', a + n * 24 - u * 4, n, u, cone=36, folga=14., flex=(16, 24, 14), polegar=(12, 12, 8, 0), abre=1, ponta=True)
    pr = apoia_punho(d, 'R', p, 'R', E_('RE', 64), E_('M', .55), alto=E_('ALT', 8)) if FR else pega_pulso(d, 'L', p, 'R', E_('RE', 44), E_('TV', .20)); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    if zoom: e = np.radians(E_('EL', 20)); c_ = pr + G([E_('ZX', 6), 0, E_('ZZ', -8)]); S = Palco(int(620 * ESC), int(620 * ESC), c_, (-1, 0, 0), (0, -np.sin(e), np.cos(e)), E_('ZL', 260), 7)
    ele(S, p, ('calca',)); moveis(S, leito(p, AN) + esteto_ouvidos(d, a, n, (0, -60, 40), 1.35)); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_)
    if zoom: S.salva('i18z' + SUF, reduz=int(620 * min(ESC, 1))); return
    lv = pe.livre_de(S, 0); onde = lambda A: P.sobe(A[..., 2], 1090, 1112) * (np.abs(A[..., 0]) < 175) * P.sobe(1420 - A[..., 2], 0, 14)
    interno(S, p, COR_, .74, onde=onde, livre=lv); interno(S, p, GR_, .46, onde=onde, livre=lv); cena.moldura(S.F, lados='bd', amp=.02); anota('i18' + SUF, apice=a, pulso=pr, coracao=p.ponto('torax', G([10, -70, 1238.]))); S.salva('i18' + SUF, reduz=int(1100 * min(ESC, 1)))


def c18z(): c18(True)


def c21():
    """contar a respiração sem avisar: os dedos no pulso e os olhos no tórax"""
    p, d = paciente(NV), medico(NV); AN = 38; deita(p, AN); solta_lado(p, 'L', AN); S = lado_direito(1100, 800, E_('LG', 1740), E_('CX', -100), E_('CZ', 1112), E_('EL', 14), 0); AR.olha(S)
    ergue_punho(p, 'R', (E_('BX', .60), -.30, E_('BZ', -.74)), un((E_('AX', .84), E_('AY', .34), E_('AZ', .40))), (0, 1, .12), {'indicador': (-10, 1, 3), 'medio': (-6, 4, 4), 'anelar': (-2, 8, 6), 'minimo': (3, 12, 8)}, 5); em_pe(d, (E_('DX', 200), E_('DY', -510)), (E_('FX', -.60), .80), lombar=E_('LO', 12), torax=8, pescoco=4, cabeca=6, gira=E_('GI', 14)); l = 'L'
    pr = pega_pulso(d, l, p, 'R', E_('RE', 44), E_('TV', .20)); med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, leito(p, AN)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); C = [pele_perto(p, o, (30, 0, z), (0, -1, 0)) for o, z in (('torax2', 1372), ('torax2', 1330), ('torax', 1290), ('torax', 1250), ('torax', 1210), ('torax', 1170), ('lombar', 1120), ('lombar', 1070), ('lombar', 1020))]
    anota('i21' + SUF, pulso=pr, olho=d.junta('cabeca') + G([0, 40, 80]), **{f'c{i}': c for i, (c, _) in enumerate(C)}, **{f'n{i}': c + n_ * 100 for i, (c, n_) in enumerate(C)}); S.salva('i21' + SUF, reduz=int(1100 * min(ESC, 1)))


def polpas(d, l, sol, alvo, fora, para, flex=None, cone=30, passo=10, po=(4, 8, 8, 0), abre=2, toca_=DED, meta=.8, polegar=None, **k):
    """só as polpas encostam, com os dedos quase retos e deitados: acha o braço natural, aproxima a mão e acerta cada dedo até a pele tocar"""
    fl = {q: list(v) for q, v in (flex or {'indicador': (12, 14, 8), 'medio': (13, 15, 8), 'anelar': (13, 15, 8), 'minimo': (14, 16, 9)}).items()}; am = amostras(d, l); fun = lambda q: max(float(sol.funda(d.leva(*am[f'{q}{i}'])).max()) for i in (2, 3)); fo = 6.
    kw = lambda: dict(flex={q: tuple(v) for q, v in fl.items()}, polegar=po, abre=abre, ponta=True); r = AR.pousa_bem(d, l, alvo, fora, para, cone=cone, passo=passo, folga=fo, **kw(), **k)
    for _ in range(8):
        e = max(fun(q) for q in toca_[:2]) - meta
        if abs(e) < .25: break
        fo += float(np.clip(e if e > -8 else -5., -5, 7)); AR.refaz(d, l, alvo, fora, para, r, folga=fo, **kw())
    for q in DED:
        for _ in range(26):
            e = fun(q)
            if e > meta + .5: fl[q][0] -= 1.5
            elif e < meta - .6 and q in toca_ and fl[q][0] < 40: fl[q][0] += 1.5
            else: break
            dedos(d, l, {a: tuple(v) for a, v in fl.items()}, po, abre=abre); d.T = None
    if polegar: polegar_abraca(d, l, [sol], -un(fora), para, ini=polegar)
    print('polpas', l, 'folga', round(fo, 1), {q: [round(x) for x in v] for q, v in fl.items()}, 'entra', {o: round(float(sol.funda(d.leva(*am[o])).max()), 1) for o in am if float(sol.funda(d.leva(*am[o])).max()) > .2}, num(AR.mede(d, l))); return r


def c42(zoom=False):
    """linfonodos do pescoço, por trás: as polpas deitadas abaixo da mandíbula, dos dois lados"""
    from ganglios import graos
    p, d = mulher(NV), medico(NV); f = (0, -1); z = na_cadeira(p, (0, 0), f, incl=2, pescoco=10, cabeca=8); D = dir_(f); em_pe(d, (0, E_('DY', 330)), f, lombar=E_('LO', 12), torax=8, pescoco=8, cabeca=14); sp = todo(p); c = p.junta('cabeca')
    for l, s_ in (('L', 1), ('R', -1)): j = .45 * p.junta(f'coxa.{l}') + .55 * p.junta(f'perna.{l}'); q_ = topo_em(p, j[:2], 14, (f'coxa.{l}', f'perna.{l}')); mao_em(p, l, denso((0, 0, -900), (10, 10, 10)), q_, (0, 0, 1), D(-s_ * .22, -1, 0), cone=30, fecha=False, ini=(-8., 4., 4.), po=(4, 5, 5, -6)) if E_('COLO', 0) else mao_na_coxa(p, l, D)
    S = cena_(620, 620, (14, -40, c[2] - 34), 30, 4, 300) if zoom else cena_(900, 900, (0, 60, c[2] + 40), 30, 4, 1150); AR.olha(S); AR.OLHO = None
    for l, s_ in (('L', 1), ('R', -1)): a, n = pele_perto(p, 'pescoco', (s_ * 10, E_('AY', -48), E_('AZ', 1426)), (s_, -.15, 0), lim=90); polpas(d, l, sp, a, un((s_ * .9, -.30, E_('NZ', .05))), (-s_ * E_('PX', .30), -.85, E_('PZ', -.38)), abre=E_('AB', 8), cone=20, toca_=('indicador', 'medio', 'anelar'))
    med_(d, 'L', 'R')
    if ME: return
    ela(S, p, ('regata', 'legging')); moveis(S, cadeira(0, 0, z, encosto=0)); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); L = []
    # os linfonodos ficam logo à frente das polpas, na linha do músculo esternocleidomastóideo, e mais dois sob a mandíbula
    k_ = 1 / S.vi.mm; tips = [S.vi.pixel(d.junta(f'{q}3.L', True)) for q in ('indicador', 'medio', 'anelar', 'minimo')]
    for (x, y), r, g, al in [((tips[0][0] - 14 * k_, tips[0][1] + 13 * k_), 5.2, 60, 1.3), ((tips[1][0] - 19 * k_, tips[1][1] + 7 * k_), 4.8, 70, 1.3), ((tips[2][0] - 18 * k_, tips[2][1] + 6 * k_), 4.4, 75, 1.3), ((tips[0][0] - 42 * k_, tips[0][1] + 31 * k_), 4.6, 15, 1.35)]: L.append(((float(x), float(y)), r, g, al, 'ganglio'))
    L = [n_ for n_ in L if 0 <= n_[0][0] < S.W and 0 <= n_[0][1] < S.H and lv[int(n_[0][1]), int(n_[0][0])] > .5]; graos(S, L); nome = ('i42z' if zoom else 'i42') + SUF; cena.moldura(S.F, lados='b', amp=.02) if not zoom else None; anota(nome, **{f'g{i}': G([a[0][0] / S.W, a[0][1] / S.H, 0]) for i, a in enumerate(L)}); S.salva(nome, reduz=int((620 if zoom else 1000) * min(ESC, 1)))


def c42z(): c42(True)


def c75(q):
    """manobras que mudam o sopro: agachado (a), em pé (b), apertando as mãos (c). O estetoscópio firme na borda esternal esquerda; o braço do médico não cruza os membros do paciente"""
    from objetos import cadeira
    from instrumentos import peca_esteto, curva
    import trimesh
    P.CORES['borracha'] = ['#FFD9CF', '#F79C8B', '#E06F5D', '#A84A3C', '#6E2C23']; p, d = paciente(NV), medico(NV); f = un((E_('FX', .35), -1)); D = dir_(tuple(f)); R = vira(tuple(f)); cz = dict(a=600, b=1057, c=670)[q]; S = cena_(560, 820, (40, 0, cz), 0, 5, 960); L2 = (('L', 1), ('R', -1))
    if q == 'a':
        corpo_em(p, R); p.dobra('lombar', ('x', 26)); p.dobra('torax', ('x', 8)); p.dobra('pescoco', ('x', -10)); p.dobra('cabeca', ('x', -10))
        for l, s_ in L2: membro(p, l, coxa=R @ G([s_ * E_('AC', .52), -1, .52]), perna=R @ G([-s_ * .05, .70, -1]), pe=R @ G([s_ * .22, -1, -.24])); braco_(p, l, D, (s_ * E_('BA', .62), -.62, -.62), (s_ * .02, -.92, -.10), (s_ * .02, -1, -.35), (0, -.35, -1), flex={'indicador': (6, 14, 8), 'medio': (9, 17, 10), 'anelar': (12, 20, 11), 'minimo': (15, 23, 13)}, pol=(4, 6, 6, 0))
        chao(p); leva_a(p, -20, 0, ref='torax')
    elif q == 'b': corpo_em(p, R); [braco_(p, l, D, (s_ * .16, .02, -1), (s_ * .10, -.12, -1), (s_ * .05, -.10, -1), (-s_ * 1, -.1, 0), flex=18) for l, s_ in L2]; chao(p); leva_a(p, -20, 0, ref='torax')
    else: z = na_cadeira(p, (-20, 0), tuple(f), incl=2); [braco_(p, l, D, (s_ * .30, -.06, -1), (s_ * .10, -1, .06), (s_ * .02, -1, .10), (-s_ * 1, 0, 0), flex=(50, 72, 44), pol=(30, 34, 26, 0)) for l, s_ in L2]
    a, n = pele_perto(p, 'torax', (E_('PX_', 34), 0, 1246), (.05, -1, 0)); n = plano_(p, a, 36.); an = dict(a=(.84, .30, -.44), b=(.88, .32, .34), c=(.93, .34, .10))[q]; ante = un((E_('AX', an[0]), E_('AY', an[1]), E_('AZ', an[2]))); ante = un(ante - (ante @ n + .16) * n); para = un(ante - (ante @ n) * n)
    pousa(d, 'R', a + n * E_('ALT', 23) + para * E_('AV', 5), n, para, ante, folga=E_('FO', 8), flex={'indicador': (2, 8, 5), 'medio': (3, 9, 6), 'anelar': (8, 14, 8), 'minimo': (12, 18, 10)}, polegar=(6, 8, 8, -4), abre=5, ponta=True, braco=ante); med_(d, 'R')
    if ME: return
    ele(S, p, ('calca',)); c = a + n * 11; ex = para; ez = un(np.cross(n, para)); ez = ez if ez[2] < 0 else -ez        # o tubo sai de lado, passa sob a mão e cai
    kq = E_('KQ', dict(a=.80, b=1., c=.62)[q]); tb = [c + n * 4 + ez * 20, c + n * 8 + ez * 50 - ex * 10, c + n * 16 + ez * 96 * kq - ex * 70, c + n * 26 + ez * 128 * kq - ex * 190, c + n * 34 + ez * 120 * kq - ex * 330, c + n * 34 + ez * 70 * kq - ex * 520]
    moveis(S, peca_esteto(a, n) + [('esteto', curva([c] + tb, 7.4))])
    if q == 'c': bola = trimesh.creation.icosphere(4, 23.); moveis(S, [('borracha', (np.asarray(bola.vertices, float) + .5 * (p.junta(f'medio1.{l}') + p.junta(f'medio3.{l}')), np.asarray(bola.faces))) for l in 'LR'] + cadeira(-20, 0, z, frente=(*f, 0)))
    so_antebraco(S, d, 'R', .0, **QK); S.pinta(luz=LZ_); chao_som(S, [p]); nome = 'i75' + q + SUF; S.salva(nome, reduz=int(560 * min(ESC, 1))); anota(nome, alvo=a)


def c75a(): c75('a')
def c75b(): c75('b')
def c75c(): c75('c')


def c77():
    """refluxo abdominojugular: a palma aberta firme no meio do abdome e os olhos no pescoço"""
    from i_prec_cam import de_cima
    p, d = paciente(NV), medico(NV); deita(p, 32, 0); hz = 800.
    p.dobra('cabeca', ('z', 14)); e = np.radians(24); AR.OLHO = None; sc = so_membro(p, 'R', ('coxa', 'perna')); v_, f_ = p.pele(); wq = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in ('pelve', 'coxa.R')) > .6; sc = Solido(v_[wq], normais(G(v_, float), f_)[wq]); k_ = (np.abs(v_[:, 0] - E_('HX', 112)) < 9) & (np.abs(v_[:, 1] - E_('HY', -120)) < 9) & wq; h = v_[k_][v_[k_][:, 2].argmax()].astype(float)
    mao_em(p, 'R', sc, h, un((0, E_('HN', -.45), .84)), un((1, E_('HP', .20), 0)), cone=34, ini=(-8., 2., 2.), lim=(30, 30, 18), po=(3, 4, 5, -8), abre=4); solta_dedos(p, 'R', sc, (3, 4, 5, -8), 4)      # a mão dele descansa na própria coxa
    S = Palco(int(1100 * ESC), int(800 * ESC), G([E_('CX', -90), 0, E_('CZ', 955)]), G([1., 0, 0]), G([0, np.sin(e), np.cos(e)]), E_('LG', 1540)); AR.olha(S); f = un((E_('FX', -.90), .44)); em_pe(d, (E_('DX', 500), E_('DY', -400)), tuple(f), lombar=E_('LO', 20), torax=10, pescoco=E_('PC', -10), cabeca=E_('CA', -10), gira=E_('GI', 6)); sp = todo(p)
    a, _ = pele_perto(p, 'lombar', (E_('X1', -10), 0, E_('Z1', 1062)), (0, -1, 0)); n = plano_(p, a); mao_em(d, 'R', sp, a, n, un((E_('PX', -.80), .60, 0)), cone=30, polegar=POLG, **PALMA)
    b = G([E_('EX', 300), E_('EY', -290), hz + 2]); AR.assenta(d, 'L', hz, b, (0, 0, 1), un((-.80, .60, 0)), cone=40, flex={'indicador': (-18, -6, -3), 'medio': (-15, -5, -3), 'anelar': (-16, -5, -3), 'minimo': (-12, -3, 0)}, polegar=(4, 5, 5, -6), abre=3) if E_('APOIA', 0) else None; med_(d, 'L', 'R'); med_(p, 'R')
    if ME: return
    ele(S, p, ('calca',)); moveis(S, leito(p, 32)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1010, 1040) * (np.abs(A[..., 0]) < 200); R_ = lambda o, *v: p.ponto(o, G(v, float)); AT_, EY_ = G([0, 70.8, 48.]), (1, .925, 1); dentro = lambda it, al, **k: interno(S, p, it, al, desl=AT_, esc=EY_, **k)
    P.CORES.update({'veia_v': ['#D3DDEA', '#9FB4CF', '#6D88AC', '#465F82', '#2A3C56']}); GR = [([k for k in costelas(8)] + ESTERNO, 'osso'), ([k for k in NC], 'cartilagem')]
    dentro([(FIGADO, 'figado')], .62, onde=on, livre=lv); dentro([(CORACAO, 'coracao'), (CORON, 'arteria')], .62, onde=on, livre=lv); cam = [R_('torax2', -25, -46, 1386.), R_('torax2', -31, -44, 1408.), R_('pescoco', -38, -38, 1434.), R_('pescoco', -43, -29, 1464.), R_('cabeca', -46, -20, 1494.)]
    dentro([(['FJ3441', 'FJ3659', 'FJ2424', 'FJ3645', 'FJ3583'], 'veia_v'), ('caminho', 'veia_v', *tubo_var(cam, [9, 9.4, 9.6, 9.4, 8.4], n=160))], .96, onde=lambda A: P.sobe(A[..., 2], 1050, 1080), livre=lv); dentro(GR, .30, onde=on, livre=lv)
    cena.moldura(S.F, lados='bd', amp=.02); nome = 's77' + SUF; S.salva(nome, reduz=int(1100 * min(ESC, 1))); anota(nome, mao=a, jug=R_('pescoco', -50, -20, 1450.), atrio=R_('torax', -30, -44, 1282.), cava=R_('torax', -16, -36, 1190.), figado=R_('torax', -90, -60, 1165.), topo=cam[-1], olho=d.junta('cabeca') + G([0, 0, 70]))


def c202b():
    """alucinação: ele conversa com a cadeira vazia; uma mão levantada, a outra pousada na coxa"""
    from i_psi import tec
    W, H = 660, 640; S = cena_(W, H, (0, 0, 645), 0, 6, 1520); f1 = (1, -.62); X = 430; k = {}; p = paciente(NV); z = na_cadeira(p, (-X + 20, 40), f1, incl=9, gira=0, cabeca=2); D = dir_(f1); p.dobra('cabeca', ('z', 16)); boca3d.abre(p, 7.); k['mais'] = boca3d.pinta_mucosa(p)
    braco_(p, 'L', D, (.22, -.42, -1), (-.10, -1, .46), (-.05, -.80, .55), (-.30, -.20, 1), {'indicador': (-6, 5, 3), 'medio': (-2, 9, 5), 'anelar': (4, 13, 7), 'minimo': (8, 17, 9)}, (3, 4, 5, -10), abre=1)
    sp = so_membro(p, 'R', ('coxa', 'perna')); u = E_('U', .74); j = (1 - u) * p.junta('coxa.R') + u * p.junta('perna.R'); a = topo_em(p, j[:2], 14, ('coxa.R', 'perna.R')); AR.olha(S); mao_em(p, 'R', sp, a, D(-E_('IN', .30), -.18, 1), D(E_('PX', .30), -1, -.05), cone=34, ini=(-8., 2., 2.), lim=(34, 34, 20), po=(4, 5, 5, -8), abre=3, polegar=((.60, .80, .02), (.72, .69, .06), (.80, .59, .10))); med_(p, 'L', 'R')
    if ME: return
    ele(S, p, ('camiseta', 'calca'), oculos=False, olhar=(12, 0), cor_cab='cab_preto', tecido=tec('camisa_az', 'calca_g'), **k); S.objeto('dentes', *boca3d.dentes(p), 'dente')
    moveis(S, cadeira(-X + 20, 40, z, frente=(*f1, 0)) + cadeira(X, 40, z, frente=(-1, -.62, 0)) + sapatos(p)); S.pinta(luz=LZ_, amostras=16); chao_som(S, [p], [(x + a_, 40 + b, 60) for x in (-X + 20, X) for a_ in (-180, 180) for b in (-180, 180)])
    nome = 'i202b' + SUF; S.salva(nome, reduz=int(W * min(ESC, 1))); anota(nome, rosto=p.ponto('cabeca', G([0, -120, 1540.])), cadeira=G([X, 40, 460.]))


if __name__ == '__main__':
    os.environ.setdefault('NV', '3'); globals()[sys.argv[1]]()
