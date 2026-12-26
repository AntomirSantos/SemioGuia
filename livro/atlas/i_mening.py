"""Sinais meníngeos (imagem 199). Brudzinski: uma mão no peito, a outra ergue a cabeça, e os joelhos sobem. Kernig: coxa a 90 graus, a perna não estica. uso: i_mening.py s199a|s199b"""
from i_corrige2 import *
from i_corrige2 import E_, SUF, ME
import coluna as CO
from poses import tubo_var
from i_osteo import alisa_


def parte_de(p, nomes, g=0.):
    """parte do corpo (por nome dos ossos) como sólido; g: espessura da roupa por cima"""
    v, f_ = p.pele(); nv = normais(G(v, float), f_); w = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in nomes) > .6; return Solido((v + nv * g)[w], nv[w])


def centros(p):
    """em repouso, o meio do canal de cada vértebra: o vão entre o corpo e o arco de trás -> [(z, y, k)]"""
    C = []
    for ks in (CO.CERV, CO.TORA, CO.LOMB):
        for k in ks: r = CO.leva_coluna(p, CO.cena.malha(k)[0]); m = np.abs(r[:, 0]) < 7; y = np.sort(r[m, 1]); i = int(np.argmax(np.diff(y))); C.append((float(np.median(r[m, 2])), float(.5 * (y[i] + y[i + 1])), k))
    return sorted(C, key=lambda t: -t[0])


def achata(p, quanto=None):
    """deitado com o quadril dobrado, a coluna encosta e fica quase reta: puxa cada vértebra para a linha entre a base do pescoço e a bacia, sem mudar a forma dela"""
    q = E_('QA', .62) if quanto is None else quanto; C = centros(p); z = G([c[0] for c in C][::-1]); y = np.convolve(np.pad(G([c[1] for c in C][::-1]), 2, mode='edge'), np.ones(5) / 5, 'valid'); a, b = 2, len(z) - 9; reta = np.interp(z, [z[a], z[b]], [y[a], y[b]]); d = np.where((z > z[0] - 60) & (z < z[b]), (reta - y) * q, 0.)
    return lambda u: u + np.stack([0 * u[:, 2], np.interp(u[:, 2], np.r_[z[0] - 90, z, z[-1] + 40], np.r_[0, d, 0]), 0 * u[:, 2]], 1)


def canal(p, molda):
    r = []
    for z0, y0, k in centros(p): u = molda(G([[0., y0, z0]])); wi, wp = p.perto(CO._pele_atras(p, G([0., y0, z0]))); r.append(p.leva(u, wi, wp)[0])
    return r


def nervo_(p, l):
    """da nuca ao ciático, na pose: a medula no canal, o nervo por trás da coxa, a curva por dentro da dobra do joelho e a panturrilha"""
    from scipy.interpolate import splprep, splev
    s = 1 if l == 'L' else -1; J = lambda o: p.cab[p.ix[o]]; h, k, t = J(f'coxa.{l}'), J(f'perna.{l}'), J(f'pe.{l}'); c = G(canal(p, achata(p)), float); tk, _ = splprep(c.T, s=len(c) * E_('SM', 110.)); c = G(splev(np.linspace(0, 1, 26), tk)).T
    co = lambda q, y: p.ponto(f'coxa.{l}', h + (k - h) * q + G([-s * 2, y, 0.])); pr = lambda q, y: p.ponto(f'perna.{l}', k + (t - k) * q + G([0, y, 0.])); a, b, a0, b0 = co(.76, 44), pr(.26, 40), co(.60, 46), pr(.42, 38); u, v = un(a - a0), un(b0 - b); w = a - b; m = 1 - (u @ v) ** 2; x = a + u * float(np.clip(((u @ v) * (v @ w) - (u @ w)) / m, 5, 160)) if m > .02 else .5 * (a + b)
    y = b + v * min(float((x - b) @ v), -5); x = .5 * (x + y); bz = [(1 - q) ** 2 * a + 2 * q * (1 - q) * x + q * q * b for q in np.linspace(.08, .92, 8)]
    Q = [p.ponto('pelve', G([s * 34, 40, 965.]) if p.sexo != 'female' else G([s * 34, 40, 930.])), p.ponto(f'coxa.{l}', h + G([-s * 10, 60, 6.])), co(.20, 54), co(.40, 48), a0, a, *bz, b, b0, pr(.62, 32)]
    return np.vstack([c, G(Q)]), len(c)


def desenha(S, p, l):
    P.CORES['corda'] = ['#FFF6CF', '#FFE07A', '#F4BC2B', '#CB8E0C', '#7E5503']; i = next(k for k, c in enumerate(S.cam) if c['p'] is not None); m, A = pe.livre_de(S, i); x = np.abs(A[..., 0]); m = (m * (1 - E_('AB', .72) * ((x > np.interp(A[..., 2], [980, 1060], [218, 182])) & (A[..., 2] > 640) & (A[..., 2] < 1420)))).astype(np.float32)
    pe.por_dentro(S, [(g, u, f) for g, k, u, f in CO.pecas(p, molda=achata(p), sacro=False)], lambda n: 'cartilagem' if n == 'cartilagem' else 'osso', E_('AO', .58), linha=.7, hachura=.12, livre=m); q, nc = nervo_(p, l); q = alisa_(q, 160); L = np.linspace(0, 1, len(q)); r = np.interp(L, [0, .03, .40, .55, .72, .90, 1], [1.2, 5.6, 5.2, 6.4, 6.4, 4.6, .8]) * E_('RC', .9)
    pe.por_dentro(S, [('corda', *tubo_var(q, r, n=200))], 'corda', E_('AC', .93), linha=.8, hachura=.1, livre=m); return q


def curva_(p, g):
    """quadril dobrado achata a lombar: a bacia bascula para trás e as costas encostam no colchão"""
    p.dobra('lombar', ('x', g)); p.dobra('torax', ('x', g * .5)); R, b = p.base; p.base = (rot((0, 1., 0), -g * 1.35) @ R, b); p.T = None


def bracos_(p):
    """braços soltos na maca. O de cá, um pouco afastado, deixa a coluna à vista; o de lá, dobrado, some atrás do quadril"""
    o = p.junta('braco.L'); AR.assenta(p, 'L', 800., G([o[0] + E_('HX', 560), o[1] + E_('HY', 118), 800.]), (0, 0, 1), (1, E_('HF', .05), 0), flex={'indicador': (-12, -2, 0), 'medio': (-8, 2, 2), 'anelar': (-6, 4, 4), 'minimo': (0, 8, 5)}, polegar=(2, 3, 4, 0), abre=2, cone=40, passo=10)
    membro(p, 'R', braco=(.55, -.80, -.10), antebraco=(.66, .60, .02)); mao(p, 'R', (.80, .45, -.05), (0, .25, -1)); dedos(p, 'R', SOLTA, (2, 3, 5, 0), abre=2); p.T = None


def s199a():
    p, d = paciente(NV), medico(NV); deita(p, 0); W, H = 900, 620; S = lado_direito(W, H, E_('LG', 1640), E_('CX', 30), E_('CZ', 1190), E_('EL', 13)); AR.olha(S)
    curva_(p, E_('LU', 12)); p.dobra('torax2', ('x', 8)); p.dobra('pescoco', ('x', E_('PE', 28))); p.dobra('cabeca', ('x', E_('CA', 14)))
    for l, s, a, b in (('L', 1, E_('TL', 50), E_('SL', 57)), ('R', -1, E_('TR', 54), E_('SR', 62))): a, b = np.radians(a), np.radians(b); membro(p, l, coxa=(np.cos(a), s * .05, np.sin(a)), perna=(np.cos(b), s * .01, -np.sin(b)), pe=(.92, s * .06, E_('PZ', .36)))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.8, s * .3, .5), antebraco=(.8, 0, .6))   # fora do caminho: quem encosta no colchão são as costas
    p.T = None; poe(p, 60, 800, 0); bracos_(p); h = p.ponto('cabeca', G([0, 0, 1580.]))
    em_pe(d, (h[0] + E_('DX', 270), E_('DY', -510)), (E_('FX', .10), 1), lombar=E_('LO', 12), torax=E_('TO', 8), pescoco=E_('PD', 2), cabeca=E_('CD', 4), gira=E_('GI', -14))
    sc = parte_de(p, ('cabeca',)); a, n = pele_perto(p, 'cabeca', (0, 52, 1590), (0, 1, -.30)); r1 = mao_em(d, 'L', sc, a + G([0, E_('AY', -12), 0]), n, (.0, 1, .12), cone=36, ini=(-6., 6., 4.), lim=(40, 40, 24), po=(4, 6, 6, 0), abre=2, polegar=FECHO)
    st = parte_de(p, ('torax2', 'torax'), 5.); b, m = pele_perto(p, 'torax2', (E_('BX', -12), -60, E_('BZ', 1262)), (0, -1, .10)); r2 = mao_em(d, 'R', st, b, m, (E_('MX', -.80), .60, .0), cone=44, **PALMA, polegar=((.86, E_('TR1', .10), E_('TN', .62)), (.88, .06, E_('TN', .62)), (.92, -.05, E_('TN', .62) * .8))); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('camiseta', 'calca')); moveis(S, maca(-930, 930, 797, larg=640, y=0, gros=96)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); q = desenha(S, p, 'L'); cena.moldura(S.F, lados='b', amp=.03); S.salva('i199a' + SUF, reduz=int(W * ESC))
    anota('i199a' + SUF, cabeca=p.ponto('cabeca', G([0, -60, 1600.])), topo=p.ponto('cabeca', G([0, -10, 1690.])), joe=p.junta('perna.R'), joel=p.junta('perna.L'), qua=p.junta('coxa.L'), tor=p.junta('pe.L'), pe=p.junta('artelhos.L', True), maoL=d.junta('medio1.L'), maoR=d.junta('medio1.R'), nuca=q[4], coxa=q[len(q) * 7 // 10])


def s199b():
    p, d = paciente(NV), medico(NV); deita(p, 0); W, H = 900, 620; S = lado_direito(W, H, E_('LG', 1790), E_('CX', 122), E_('CZ', 1215), E_('EL', 13)); AR.olha(S)
    membro(p, 'L', coxa=(1, .06, .03), perna=(1, .02, -.03), pe=(.26, .16, 1)); membro(p, 'R', coxa=(.03, -.04, 1), perna=(.90, -.02, E_('PZ', .42)), pe=(-.20, -.04, .98))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(.8, s * .3, .5), antebraco=(.8, 0, .6))
    p.T = None; poe(p, 60, 800, 0); bracos_(p); k, t = p.junta('perna.R'), p.junta('pe.R'); em_pe(d, (E_('DX', -190), E_('DY', -500)), (E_('FX', .24), 1), lombar=E_('LO', 6), torax=6, pescoco=2, cabeca=E_('CD', 5), gira=E_('GI', -16)); sl = so_membro(p, 'R', ('coxa', 'perna', 'pe'))
    b = raio_(p, k + G([0, 0, -E_('BZ', 100)]), (-1, 0, 0))[0]; mao_em(d, 'L', sl, b, (-1, 0, .05), (.0, .9, .45), cone=60, ini=(-6., 6., 4.), lim=(46, 50, 30), po=(4, 6, 6, 0), abre=2, polegar=FECHO)
    F = un(t - k); fn = un(np.cross(F, G([0, 1., 0]))); fn = fn * (1 if fn[2] < 0 else -1); fn = un(fn + G([0, -.35, 0])); c = raio_(p, t - F * E_('RF', 40), fn)[0]; mao_em(d, 'R', sl, c, fn, (-.1, 1, .1), cone=60, ini=(-6., 6., 4.), lim=(76, 84, 50), po=(4, 6, 6, 0), abre=2, polegar=FECHO); med_(d, 'L', 'R')
    if ME: return
    ele(S, p, ('camiseta', 'calca')); moveis(S, maca(-930, 1060, 797, larg=640, y=0, gros=96)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); q = desenha(S, p, 'R'); cena.moldura(S.F, lados='b', amp=.03); S.salva('i199b' + SUF, reduz=int(W * ESC))
    anota('i199b' + SUF, cabeca=p.ponto('cabeca', G([0, -60, 1600.])), joe=p.junta('perna.R'), joel=p.junta('perna.L'), qua=p.junta('coxa.R'), tor=p.junta('pe.R'), pe=p.junta('artelhos.R', True), maoL=d.junta('mao.L'), maoR=d.junta('mao.R'), nuca=q[4], coxa=q[len(q) * 6 // 10])


if __name__ == '__main__': globals()[sys.argv[1]]()
