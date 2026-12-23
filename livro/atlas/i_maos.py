"""Mãos do livro (Parte 8 e capítulo 35): abertura com metade em ossos, artrose e artrite, Tinel, Finkelstein, Dupuytren e gatilho."""
from poses import *
import cena, pe, maos, ossos_mao as OM
from elenco import *
NV = int(os.environ.get('NV', 3)); q = sys.argv[1] if len(sys.argv) > 1 and __name__ == '__main__' else ''
P.CORES['tend'] = ['#FCFAF4', '#ECE8DC', '#CFCABC', '#968F82', '#57504A']
RETA = {'indicador': (-10, -10, -4), 'medio': (-9, -10, -4), 'anelar': (-9, -8, -4), 'minimo': (-8, -6, -2)}


def braco_solto(p, l, para, palma, flex=RETA, polegar=(-6, 0, -4, 0), abre=6, ante=None):
    """mão isolada no espaço: dedos para 'para', palma para 'palma', punho na origem"""
    a = G(para, float); membro(p, l, braco=a if ante is None else ante, antebraco=a if ante is None else ante); mao(p, l, a, palma); dedos(p, l, flex, polegar, abre=abre); p.base = (p.base[0], np.zeros(3)); p.T = None; p.base = (p.base[0], -p.junta(f'mao.{l}')); p.T = None; return p


def s133():
    p = mulher(NV); braco_solto(p, 'R', (0, 0, 1), (0, 1, 0), abre=9, polegar=(-14, -4, -6, 0)); W = H = 900; larg = 262.; S = Palco(int(W * ESC), int(H * ESC), (6., 0, 52.), (1, 0, 0), (0, 0, 1), larg, 3); ela(S, p, (), cabelo=None, so=so_braco('R', 1.2)); S.pinta(luz=LZ_, amostras=16); r, o, esc = OM.pecas(p, 'R'); t = OM.tendoes_dorso(p, 'R'); print('escala', round(esc, 3))
    lv, A = pe.livre_de(S); Q = maos.quadros(p)['R']; m_ = Q['medio']; pal = Q['palma']; d_ = A - G(pal['o'], np.float32); u = d_ @ G(pal['a'], np.float32); w = d_ @ G(pal['rad'], np.float32); lin = float((m_[0]['h'] - pal['o']) @ pal['rad']); lin2 = float((m_[2]['h'] - pal['o']) @ pal['rad']); L1, L2 = float((m_[0]['h'] - pal['o']) @ pal['a']), float((m_[2]['h'] - pal['o']) @ pal['a'])
    x0 = np.interp(u, [-120, 0, L1, L2, L2 + 40], [lin * .3, lin * .45, lin, lin2, lin2 + .0]); osso = np.where(lv, P.sobe(x0 - w, -.5, .5), 0).astype(np.float32); print('mm', S.vi.mm); I_ = S.F.img; fundo = P.hexa('#FFFBF7'); dn = osso * lv; k = (dn * .80)[..., None]; bege = P.hexa('#FBEEE2'); S.F.img = (I_ * (1 - k) + bege * k).astype(I_.dtype)
    ph = [x for x in r if x[0] not in ('radio', 'ulna')]; ant = [x for x in r if x[0] in ('radio', 'ulna')]; vis = lambda n: osso > .5; pe.por_dentro(S, r, alfa=1., onde=osso, linha=1.); pe.por_dentro(S, t, 'tend', 1., osso, linha=1., hachura=.3)
    b = np.abs(osso - .5) < .5; fio = P.borra((np.abs(P.borra(osso, 1.2) - .5) < .22).astype(np.float32), .7) * lv; S.F.img = (S.F.img * (1 - .8 * fio[..., None]) + P.hexa('#6B4A3A') * .8 * fio[..., None]).astype(S.F.img.dtype); cena.moldura(S.F, lados='b', amp=.03); S.salva('i133', reduz=int(W * ESC))


def calombos(p, l, itens):
    """itens: (dedo, junta 1 a 3, altura, raio, lados, dorso): saliências nas juntas dos dedos, antes da pose"""
    from gente import normais
    Q = maos.quadros(p)[l]; n = normais(p.v0.astype(np.float64), p.f); h = np.zeros(len(p.v0)); a = p.a0
    for d, j, alt, r, lat, dor in itens:
        q = Q[d][j - 1]; o = q['h']; t = a - o; u, v, w = t @ q['e'], t @ q['N'], t @ q['W']; perto = np.linalg.norm(t, axis=1) < 3.2 * r + 10
        for s in (1, -1): h += perto * alt * lat * np.exp(-(((u) / r) ** 2 + ((v - 3) / (r * .9)) ** 2 + ((w - s * q['r'] * .95) / (r * .75)) ** 2))
        h += perto * alt * dor * np.exp(-(((u) / r) ** 2 + ((v - q['r'] * .9) / (r * .9)) ** 2 + (w / (r * 1.3)) ** 2))
    p.v0 = (p.v0 + n * h[:, None]).astype(np.float32); p.T = None


def roxo(p, l, itens, cor='#C8503F', forca=.34):
    """avermelha em volta de juntas"""
    Q = maos.quadros(p)[l]; C = [(Q[d][j - 1]['h'].astype(np.float32), r) for d, j, r in itens]
    def f(c, T, A, sk):
        k = np.zeros(A.shape[:2], np.float32)
        for o, r in C: k = np.maximum(k, np.exp(-(np.linalg.norm(A - o, axis=-1) / r) ** 2))
        return c * (1 - (k * forca * sk)[..., None] * (1 - P.hexa(cor)))
    return f


def s148(q):
    """a: osteoartrite (Heberden e Bouchard); b: artrite reumatoide (metacarpofalangianas inchadas, desvio para o lado do dedo mínimo)"""
    from pessoa import _nat, rot
    p = paciente(NV); D4 = maos.DED[1:]; mais = []
    if q == 'a': calombos(p, 'R', [(d, 3, a, 4.8, .62, .9) for d, a in zip(D4, (4.4, 3.9, 3.3, 3.7))] + [(d, 2, a, 6.0, .58, .8) for d, a in zip(D4, (4.0, 4.2, 3.4, 2.9))] + [('polegar', 3, 2.4, 6, .8, .6)])
    else: calombos(p, 'R', [(d, 1, a, 11.5, .30, 1.) for d, a in zip(D4, (10., 10., 7.5, 6.5))] + [(d, 2, a, 7., .5, .6) for d, a in zip(D4, (2.4, 2.4, 2.0, 1.6))]); pu = p.cab[p.ix['mao.R']]; from gente import normais; Q = maos.quadros(p)['R']['palma']; n = normais(p.v0.astype(np.float64), p.f); t = p.a0 - pu; p.v0 = (p.v0 + n * (6.5 * np.exp(-((t @ Q['a'] - 2) / 17) ** 2 - ((t @ Q['rad']) / 30) ** 2) * (t @ Q['n'] < 0))[:, None]).astype(np.float32)
    braco_solto(p, 'R', (0, 0, 1), (0, 1, 0), abre=5 if q == 'a' else 1, polegar=(-10, -2, -4, 0)); W, H = 760, 900; larg = 236.
    if q == 'b':
        for d, g in zip(D4, (27, 29, 31, 33)): o = f'{d}1.R'; A_, _ = p._fk(); e = un_(p.junta(f'{d}2.R') - p.junta(o)); t = np.radians(g); _nat(p, o, G([e[0] * np.cos(t) + e[2] * np.sin(t), e[1] - .05, -e[0] * np.sin(t) + e[2] * np.cos(t)])); p.T = None
    S = Palco(int(W * ESC), int(H * ESC), (0 if q == 'a' else 14, 0, 58.), (1, 0, 0), (0, 0, 1), larg, 3); v = roxo(p, 'R', [(d, 1, 19) for d in D4] if q == 'b' else [(d, j, 9) for d in D4 for j in (2, 3)], forca=.42 if q == 'b' else .16)
    ele(S, p, (), cabelo=None, so=so_braco('R', 1.2), mais=v) if False else idoso(S, p, (), so=so_braco('R', 1.2), mais=v, cabelo=None); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('i148' + q, reduz=int(W * ESC)); anota('i148' + q, **{f'{d}{j}': p.junta(f'{d}{j}.R') for d in maos.DED for j in (1, 2, 3)}, punho=p.junta('mao.R'))


def alisa(pts, n=60):
    from scipy.interpolate import CubicSpline
    pts = G(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; return CubicSpline(s / s[-1], pts)(np.linspace(0, 1, n))


def palma_em(p, l, dedo, falange, t, fundo=.55):
    """ponto na pose, do lado da palma do dedo: t de 0 a 1 ao longo da falange; fundo 1 = na pele"""
    q = maos.quadros(p)[l][dedo][falange - 1]; return p.ponto(f'{dedo}{falange}.{l}', q['h'] + q['e'] * q['L'] * t - q['N'] * q['r'] * fundo)


def palma_pt(p, l, u, r, v=.55, osso='mao'):
    """ponto na palma: u de 0 (punho) a 1 (base dos dedos), r em mm para o lado do polegar, v = fração da espessura até a pele"""
    q = maos.quadros(p)[l]['palma']; return p.ponto(f'{osso}.{l}', q['o'] + q['a'] * q['L'] * u + q['rad'] * r + q['n'] * 14 * v)


def mediano(p, l, r=2.6, pol=(1, -1), ini=-2):
    """nervo mediano: meio do antebraço, túnel do carpo e ramos até polegar, indicador, médio e metade do anular"""
    q = maos.quadros(p)[l]; T = []; g = q['palma']; A_ = p._fk()[0]; w, e = p.junta(f'mao.{l}'), p.junta(f'antebraco.{l}'); n = A_[p.ix[f'mao.{l}']] @ g['n']; ax = un_(e - w); n = un_(n - ax * (n @ ax))
    P0 = [w + ax * t + n * 13 for t in (150., 105., 60., 24.)] + [palma_pt(p, l, u, r_, v_) for u, r_, v_ in ((-.02, 2, .9), (.22, 2, .8), (.42, 3, .8))]; k0 = alisa(P0, 80); T.append(('n0', *tubo_var(k0, np.linspace(r * 1.25, r * 1.1, 80)))); b = P0[-1]
    for d, lado in [('polegar', x_) for x_ in pol] + list((('indicador', 1), ('indicador', -1), ('medio', 1), ('medio', -1), ('anelar', 1))):
        if d == 'polegar': a, m, z, t = P0[ini], palma_pt(p, l, .34 if ini == -2 else .16, 15 if ini == -2 else 12, .9), p.junta(f'polegar2.{l}'), p.junta(f'polegar3.{l}'); f_ = p.junta(f'polegar3.{l}', True); ex = un_(t - z); lat = un_(np.cross(n, ex)) * lado * 5.; k = [a, m, .60 * z + .40 * m + n * 3 + lat * .4, z + ex * 9 + n * 4 + lat, t + n * 3.4 + lat, .45 * t + .55 * f_ + n * 3 + lat * .8]
        else:
            k = [b]; h = q[d][0]['h']; hu, hr = (h - g['o']) @ g['a'] / g['L'], (h - g['o']) @ g['rad']; k.append(palma_pt(p, l, .74 * hu + .08, .62 * hr + lado * 2, .8))
            for f_, t in ((1, .30), (1, .85), (2, .5), (3, .1), (3, .55)): c = q[d][f_ - 1]; W_ = c['W'] * (1 if (c['W'] @ g['rad']) > 0 else -1); k.append(palma_em(p, l, d, f_, t, .62) + (A_[p.ix[f'{d}{f_}.{l}']] @ W_) * lado * c['r'] * .52)
        T.append((f'n{d}{lado}', *tubo_var(alisa(k, 60), np.linspace(r * .72, r * .34, 60))))
    return T


def s149(q=''):
    """território do nervo mediano na palma da mão direita"""
    p = mulher(NV); braco_solto(p, 'R', (0, 0, 1), (0, -1, 0), abre=5, polegar=(-10, -2, -4, 0)); Q = maos.quadros(p)['R']; W, H = 760, 900; S = Palco(int(W * ESC), int(H * ESC), (0, 0, 58.), (1, 0, 0), (0, 0, 1), 236., 3); g = Q['palma']; wi = {d: [p.ix[f'{d}{j}.R'] for j in (1, 2, 3)] for d in maos.DED}
    an = Q['anelar']; Wr = an[0]['W'] * (1 if an[0]['W'] @ g['rad'] > 0 else -1)
    def cor(c, T, A, sk):
        a = A - g['o'].astype(np.float32); u = a @ g['a'].astype(np.float32) / g['L']; r = a @ g['rad'].astype(np.float32); n = a @ g['n'].astype(np.float32); ra = float((an[0]['h'] - g['o']) @ g['rad']); eixo = np.interp(u, [0, 1.0, 1.35, 1.7, 2.1], [6, ra + .5] + [float((an[j]['h'] - g['o']) @ g['rad']) for j in (1, 2)] + [float((an[2]['h'] + an[2]['e'] * 20 - g['o']) @ g['rad'])]); ba = .10 + .16 * P.sobe(r, 26, 4); m = P.sobe(r - eixo, -.9, .9) * P.sobe(u - ba, -.05, .05); return c * (1 - (m * .52 * sk)[..., None] * (1 - P.hexa('#DE6A56')))
    ela(S, p, (), cabelo=None, so=so_braco('R', 1.2), mais=cor); S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S)[0]; pe.por_dentro(S, mediano(p, 'R'), 'nervo_v', .96, livre=lv, linha=.9); cena.moldura(S.F, lados='b', amp=.03); S.salva('i149b', reduz=int(W * ESC)); anota('i149b', nervo=palma_pt(p, 'R', .1, 2), polpa=palma_em(p, 'R', 'medio', 3, .5, 1), minimo=palma_em(p, 'R', 'minimo', 2, .5, 1), anelar=palma_em(p, 'R', 'anelar', 3, .4, 1))


def s150(q):
    """a: Phalen, dorso com dorso; b: Tinel, o dedo bate no meio da prega do punho"""
    if q == 'a':
        p = mulher(NV); em_pe(p, (0, 0), (0, -1)); W, H = 900, 860
        for l, s in (('R', -1), ('L', 1)):
            X, fm = 17., -20.; tl = .10; op = -10.
            def pos(): alcanca(p, l, G([s * X, -285., 1262.]), (s * 1., .1, .25)); mao(p, l, un_((-s * tl, .02, -1)), un_((s, 0, -tl))); dedos(p, l, {'indicador': (fm - 2, -16, -8), 'medio': (fm, -14, -6), 'anelar': (fm, -14, -6), 'minimo': (fm + 2, -8, -2)}, (0, 0, 0, op), abre=4)
            def folga_(nomes): v_ = p.pele()[0]; m_ = (p.wp * (np.isin(p.wi, [p.ix[f'{o}.{l}'] for o in nomes]))).sum(1) > .75; return float((v_[m_][:, 0] * s).min())
            for _ in range(7): pos(); a_, b_ = folga_(('mao', 'medio1', 'anelar1', 'minimo1')), folga_(('medio3', 'anelar3', 'minimo3')); X += .8 * (.8 - a_); fm += np.clip((b_ - a_) * -.55, -8, 8)
            for op_ in range(-10, -70, -6):
                op = op_; pos(); t_ = p.junta(f'polegar3.{l}', True)[0] * s; h_ = p.junta(f'medio1.{l}')[0] * s
                if t_ - h_ < 4: break
            pos(); print(l, 'X', round(X, 1), 'mcp', round(fm, 1), 'folgas', round(a_, 1), round(b_, 1), 'op', op, 'polegar', round(float(t_ - h_), 1))
        S = cena_(W, H, (0, 0, 1330), 0, 4, 900); ela(S, p, ('regata', 'legging')); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.03); S.salva('i150a', reduz=int(W * ESC)); anota('i150a', mao=.5 * (p.junta('medio1.R') + p.junta('medio1.L')), punho=p.junta('mao.L'))
    else:
        p, d = mulher(NV), medico(NV); braco_solto(p, 'R', (1, 0, 0), (0, 0, 1), abre=4, polegar=(-10, -2, -4, 0)); W, H = 1000, 860; e = np.radians(42); S = Palco(int(W * ESC), int(H * ESC), (14., 6., 26.), (1, 0, 0), (0, np.sin(e), np.cos(e)), 330., 3); a = raio_(p, palma_pt(p, 'R', .0, 6, 0), (0, 0, 1)); print('alvo', a.round()); n = G([0, 0, 1.]); f2 = un_((.86, -.50, 0))
        membro(d, 'R', braco=(0, .2, -1), antebraco=un_(f2 + G([0, .06, 0])) - n * .34); mao(d, 'R', un_(f2 - n * .16), un_(-n - f2 * .16)); dedos(d, 'R', {'indicador': (30, 50, 24), 'medio': (24, 44, 18), 'anelar': (48, 72, 34), 'minimo': (52, 78, 36)}, (4, 14, 10, 0), abre=2); d.base = (d.base[0], np.zeros(3)); d.T = None; d.base = (d.base[0], a + n * 1.5 - d.junta('medio3.R', True)); d.T = None
        ela(S, p, (), cabelo=None, so=so_braco('R', 1.0)); so_antebraco(S, d, 'R', .0, **QK_); S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S)[0]; pe.por_dentro(S, mediano(p, 'R', pol=(0,), ini=-3), 'nervo_v', .96, livre=lv, linha=.9); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i150b', reduz=int(W * ESC)); anota('i150b', alvo=a, nervo=palma_pt(p, 'R', .30, 2), dedo=d.junta('medio2.R'))


def raio_(p, o, n):
    """ponto da pele saindo de o na direção n"""
    import trimesh
    v, f = p.pele(); loc = trimesh.Trimesh(v, f, process=False).ray.intersects_location([o], [G(n, float)])[0]; t = (loc - o) @ G(n, float); return loc[np.argmin(np.where(t > 0, t, 1e9))]


QK_ = dict(quadros=0) if os.environ.get('Q') == '0' else {}


def s151(q='', var=''):
    """Finkelstein: polegar dentro da mão fechada, punho inclinado para o lado do dedo mínimo"""
    p = paciente(NV); f = un_((-.86, 0, -.52)); membro(p, 'R', braco=(-1, 0, .02), antebraco=(-1, 0, .02)); mao(p, 'R', f, un_((0, -1, 0))); V = eval(var) if var else ((58, 86, 46), ((.62, .22, .74), (.40, -.88, .24), (.0, -1., -.1))); (m, pi, di), DP = V; f1 = f2 = f3 = op = 0
    dedos(p, 'R', {d: (m + 3 * k, pi + 2 * k, di) for k, d in enumerate(maos.DED[1:])}, (f1, f2, f3, op), abre=-1); n_ = G([0, -1., 0]); r_ = un_(np.cross(f, n_)); from pessoa import _nat
    for o, dv in zip(('polegar1.R', 'polegar2.R', 'polegar3.R'), DP): _nat(p, o, un_(f * dv[0] + r_ * dv[1] + n_ * dv[2])); p.T = None
    p.base = (p.base[0], np.zeros(3)); p.T = None; p.base = (p.base[0], -p.junta('mao.R')); p.T = None
    W, H = 960, 640; e = np.radians(float(os.environ.get('EL', 58))); S = Palco(int(W * ESC), int(H * ESC), (8., 0, -4.), (1, 0, 0), (0, np.sin(e), np.cos(e)), 330., 3); ele(S, p, (), oculos=False, cabelo=None, so=so_braco('R', .9)); S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S)[0]
    Q = maos.quadros(p)['R']; po = Q['polegar']; r = []; w, el = p.junta('mao.R'), p.junta('antebraco.R'); ax = un_(el - w); rd = un_(G([0, 0, 1.]) - ax * ax[2]); nn = G([0, -1., 0]); z1, z2, z3 = p.junta('polegar1.R'), p.junta('polegar2.R'), p.junta('polegar3.R')
    for k, dv in enumerate((-3.0, 3.0)): c = [w + ax * 128 + rd * (4 + dv * .4) + nn * -6, w + ax * 78 + rd * (15 + dv * .6) + nn * 2, w + ax * 30 + rd * (22 + dv * .5) + nn * (7 - dv), w + ax * 2 + rd * (23 + dv * .4) + nn * (9 - dv)] + [z1 * .62 + z2 * .38 + rd * (8 + dv * .4) + nn * (3 - dv * .6)] + ([z2 + rd * 7 + nn * 2, z2 * .55 + z3 * .45 + rd * 6 + nn * 2] if k else []); r.append((f't{k}', *tubo_var(alisa(c, 60), np.full(60, 2.3))))
    pe.por_dentro(S, r, 'nervo_mau_', .90, livre=lv, linha=1.); cena.moldura(S.F, lados='d', amp=.03); S.salva('i151' + os.environ.get('SUF', ''), reduz=int(W * ESC)); anota('i151', tend=w + ax * 30 + rd * 22 + nn * 7, pol=z3, punho=w)
P.CORES['nervo_mau_'] = ['#FBD3C4', '#F0907A', '#D8503F', '#A8301F', '#5E150D']


def s152(q, vx=None):
    """a: Dupuytren, cordão na palma que puxa o anular e o mínimo; b: dedo em gatilho, nódulo do tendão preso na polia"""
    from gente import normais
    p = paciente(NV); Q = maos.quadros(p)['R']; g = Q['palma']
    if q == 'a':
        n = normais(p.v0.astype(np.float64), p.f); a = p.a0 - g['o']; U = a @ g['a'] / g['L']; R = a @ g['rad']; V = a @ g['n']; hr = {d: float((Q[d][0]['h'] - g['o']) @ g['rad']) for d in maos.DED}; hu = {d: float((Q[d][0]['h'] - g['o']) @ g['a']) / g['L'] for d in maos.DED}; h = np.zeros(len(a)); mn = np.isin(p.wi[:, 0], [p.ix[k] for k in ('mao.R', 'anelar1.R', 'minimo1.R')])
        def cordao_(c, T, A, sk):
            a = A - g['o'].astype(np.float32); U = a @ g['a'].astype(np.float32) / g['L']; R = a @ g['rad'].astype(np.float32); V = a @ g['n'].astype(np.float32)
            for d, al in (('anelar', 1.),):
                r0 = np.interp(U, [.22, .60, hu[d] + .30], [hr['anelar'] + 3, hr[d] * .9 + hr['anelar'] * .1, hr[d]]); x = R - r0; f = P.sobe(U, .20, .40) * (1 - P.sobe(U, hu[d] + .22, hu[d] + .38)) * (V > -2) * al; no = np.exp(-((U - .72) / .05) ** 2) + .8 * np.exp(-((U - .95) / .05) ** 2); cr = np.exp(-(x / (2.4 + 1.2 * no)) ** 2); bo = np.exp(-((np.abs(x) - 5.6 - 1.6 * no) / 1.7) ** 2)
                c = c + (P.hexa('#FFF1DC') - c) * (cr * f * .74)[..., None]; c = c * (1 - (bo * f * .30)[..., None] * (1 - P.hexa('#8A4A30')))
            return c
        for d, alt in (('anelar', 6.2), ('minimo', 0.)): r0 = np.interp(U, [.22, .60, hu[d] + .30], [hr['anelar'] + 3, hr[d] * .9 + hr['anelar'] * .1, hr[d]]); no = 1 + .55 * np.exp(-((U - .72) / .05) ** 2) + .45 * np.exp(-((U - .95) / .05) ** 2); h += alt * no * np.exp(-((R - r0) / 4.2) ** 2) * P.sobe(U, .20, .42) * (1 - P.sobe(U, hu[d] + .18, hu[d] + .36))
        p.v0 = (p.v0 + n * (h * (V > 0) * mn)[:, None]).astype(np.float32); fx = {'indicador': (-10, 0, 0), 'medio': (-8, 2, 1), 'anelar': (30, 26, -4), 'minimo': (16, 14, 0)}
    else: fx = {'indicador': (-4, 2, 3), 'medio': (14, 74, 34), 'anelar': (0, 6, 4), 'minimo': (0, 8, 5)}
    vx = float(vx) if vx else (.44 if q == 'a' else .62); braco_solto(p, 'R', (0, 0, 1), un_((vx, -np.sqrt(1 - vx * vx), 0)), flex=fx, abre=4, polegar=(-6, 0, -2, 0)); W, H = 760, 900; S = Palco(int(W * ESC), int(H * ESC), (0, 0, 46.), (1, 0, 0), (0, 0, 1), 236., 3); ele(S, p, (), oculos=False, cabelo=None, so=so_braco('R', 1.2), mais=cordao_ if q == 'a' else None); S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S)[0]; pt = {}
    if q == 'b':
        c = [palma_pt(p, 'R', u, r_, .5) for u, r_ in ((.10, 2), (.45, 4))] + [palma_em(p, 'R', 'medio', 1, t, .55) for t in (.0, .4, .85)] + [palma_em(p, 'R', 'medio', 2, t, .55) for t in (.2, .7)] + [palma_em(p, 'R', 'medio', 3, .15, .5)]; k = alisa(c, 90); s_ = np.linspace(0, 1, 90); no = k[34]; pe.por_dentro(S, [('tendao', *tubo_var(k, 2.7 + 3.4 * np.exp(-((s_ - 34 / 89) / .035) ** 2)))], 'tend', .97, livre=lv, linha=1.); b = k[43:52]; pe.por_dentro(S, [('polia', *tubo_var(b, np.full(len(b), 5.6)))], 'polia', .92, livre=lv, linha=1.2); pt = dict(nodulo=no, polia=k[48], tendao=k[70])
    else: pt = dict(cordao=raio_(p, palma_pt(p, 'R', .62, float((Q['anelar'][0]['h'] - g['o']) @ g['rad']), 0), un_((vx, -np.sqrt(1 - vx * vx), 0))))
    cena.moldura(S.F, lados='b', amp=.03); S.salva('i152' + q + os.environ.get('SUF', ''), reduz=int(W * ESC)); anota('i152' + q, dedo=p.junta('anelar3.R' if q == 'a' else 'medio3.R'), **pt)
P.CORES['nervo_v'] = ['#FFF6CF', '#FBE38A', '#EFC63F', '#B98A16', '#6B4C08']
P.CORES['polia'] = ['#EAF1F6', '#BFD2E0', '#86A5BC', '#557993', '#2E4A5F']


un_ = lambda v: G(v, float) / np.linalg.norm(v)
if q: globals()[q[:4]](*q[4:], *sys.argv[2:])
