"""Articulações isoladas: manguito rotador (141) e joelho por dentro (153). uso: i_juntas.py s141a | s141b | s153"""
from elenco import *
import cena, pe
from cena import tubo
from poses import anota, tubo_var
from pessoa import rot
from palco import Palco
un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'tendao': ['#FFFFFF', '#F6F1E9', '#E1D8CC', '#B3A797', '#73675B'], 'cart_j': ['#F2FAFD', '#D3E9F2', '#A6CBDA', '#6E99AC', '#40606F'], 'menisco': ['#FFF4DC', '#F6DDB0', '#E2BC82', '#B08A54', '#6C5231'], 'lca': ['#FFE3DA', '#F7B8A6', '#E08672', '#AE5444', '#6A2C22'], 'lcp': ['#EAF1E4', '#C9DBBF', '#9DB993', '#69865F', '#3E5438'], 'capsula': ['#EFD9CA', '#D9B8A4', '#B58A74', '#80594A', '#4B3026'], 'colat': ['#FBF7EC', '#ECE3CC', '#D2C4A2', '#A0906A', '#625638']})


def leque(ins, eixo, dentro, n=46, forca=.34, tend=26., sem=3):
    """músculo em leque: fibras que convergem para a inserção 'ins'; tendão claro perto dela. eixo: normal do plano do leque"""
    from scipy.ndimage import gaussian_filter as gf, map_coordinates
    ins = G(ins, float); w = un(eixo); u = un(G(dentro, float) - ins); u = un(u - (u @ w) * w); t = np.cross(w, u); r = np.random.default_rng(sem); M = gf(r.standard_normal((n * 10, 260)), (1.7, 30)); M /= M.std(); M2 = gf(r.standard_normal((n * 10, 260)), (5., 70)); M2 /= M2.std(); M = .65 * M + .55 * M2
    def cor(C, T, A):
        d = np.nan_to_num(A) - ins; x, y = d @ u, d @ t; a = np.arctan2(y, x + 30.); s = np.hypot(x, y); q = map_coordinates(M, [np.clip(.5 + a / 2.2, 0, 1) * (n * 10 - 1), np.clip(s / 170., 0, 1) * 259], order=1); C = C * (1 - np.clip(forca * (q - .1), -.18, .62)[..., None] * (1 - P.hexa('#7E241C')))
        m = (P.sobe(-s + 4. * q, -tend, -tend * .35) * .92)[..., None]; return (C * (1 - m) + P.paleta(np.clip(T * 1.02, 0, 1), 'tendao') * m).astype(np.float32)
    return cor


def s141(q):
    """ombro direito isolado: a) por trás, com supraespinal, infraespinal e redondo menor; b) pela frente, com o subescapular"""
    osso = [('escapula', *cena.malha('FJ3384')), ('clavicula', *cena.malha('FJ3362')), ('umero', *cena.malha('FJ3368'))]; W, H = 760, 800; larg = 214.
    az, el, C = (190, 16, (-124., -46., 1262.)) if q == 'a' else (14, 4, (-128., -56., 1262.)); r, u = olha(az, el); S = Palco(int(W * ESC), int(H * ESC), C, r, u, larg, 5); S.objeto('osso', osso, None, 'osso', hachura=.15)
    M = dict(supra='FJ1506', infra='FJ1500', redondo='FJ1508') if q == 'a' else dict(sub='FJ1504'); pts = {}
    for n, k in M.items(): v, f = cena.malha(k); v = v.astype(float); lim = v[:, 0].min(); ins = v[v[:, 0] < lim + 9].mean(0); med = v[v[:, 0] > np.percentile(v[:, 0], 70)].mean(0); nn = cena.normais(v, f) if hasattr(cena, 'normais') else __import__('raios').normais(v, f); v2 = v + nn * .9; S.objeto('m_' + n, [(n, v2, f, v.astype(np.float32))], None, 'musculo', corfun=leque(ins, G([0, 1, 0]) if n != 'supra' else G([0, .5, 1]), med, sem=3 + len(n), tend=30. if n != 'redondo' else 22.), hachura=.14, quina=2.); pts[n] = v.mean(0); pts['ins_' + n] = ins; print(n, 'ins', ins.round(), 'meio', v.mean(0).round())
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('i141' + q, reduz=int(W * ESC)); anota('i141' + q, acromio=G([-150., -62., 1346.]), espinha=G([-108., -14., 1326.]), clavicula=G([-60., -100., 1335.]), umero=G([-196., -76., 1200.]), **pts)


def cunha(c, a, b, t0, t1, z0, larg=(5, 10, 11, 10, 5), alto=(3.4, 6.2, 6.6, 6.2, 3.4), n=100):
    """menisco: crescente com seção em cunha, alto na borda de fora e fino por dentro"""
    sec = G([(0, -.5), (.12, -.2), (.14, .15), (.02, .46), (-.16, .52), (-.45, .16), (-.75, -.16), (-1, -.40), (-.8, -.5), (-.4, -.5)]); th = np.radians(np.linspace(t0, t1, n)); L = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(larg)), larg); H = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(alto)), alto); m = len(sec); V = []
    for t, l, h in zip(th, L, H): o = G([a * np.cos(t), b * np.sin(t)]); u = o / np.linalg.norm(o); V += [(c[0] + o[0] + u[0] * x * l, c[1] + o[1] + u[1] * x * l, z0 + z * h) for x, z in sec]
    F = [q for i in range(n - 1) for j in range(m) for q in ((i * m + j, i * m + (j + 1) % m, (i + 1) * m + j), (i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j))]; V += [tuple(np.mean(V[:m], 0)), tuple(np.mean(V[-m:], 0))]; k = n * m; F += [(k, (j + 1) % m, j) for j in range(m)] + [(k + 1, (n - 1) * m + j, (n - 1) * m + (j + 1) % m) for j in range(m)]; return G(V, float), np.array(F)


def s153():
    """joelho DIREITO dobrado, de frente, sem pele: côndilos, cruzados, meniscos, colaterais, fíbula; patela rebatida para baixo"""
    m = lambda k: (lambda v, f: (v.astype(float), f))(*cena.malha(k)); C = G([0, -70., 390.]); Rf = rot((1, 0, 0), -82.); gira = lambda v: (G(v, float) - C) @ Rf.T + C + G([0, 1.0, 1.6]); fv, ff = m('FJ3365'); fg = gira(fv); tv, tf = m('FJ3387'); bv, bf = m('FJ3366')
    W, H = 900, 900; larg = 188.; r, u = olha(float(os.environ.get('AZ', 0)), float(os.environ.get('EL', 9))); S = Palco(int(W * ESC), int(H * ESC), (-73., -80., 353.), r, u, larg, 5)
    def cf(c, T, A): z, y, x = A[..., 2], A[..., 1], A[..., 0]; k = np.maximum(P.sobe(-z, -389, -385) , P.sobe(-y, 100, 103) * P.sobe(-z, -403, -399) * (np.abs(x + 74) < 24)); fossa = np.exp(-(((x + 74) / 9.5) ** 2 + ((y + 66) / 22) ** 2) ** 2); k = (np.nan_to_num(k * (1 - .9 * P.sobe(fossa, .3, .7))) * .92)[..., None]; return (c * (1 - k) + P.paleta(np.clip(T * 1.03, 0, 1), 'cart_j') * k).astype(np.float32)
    def ct(c, T, A): z, y, x = A[..., 2], A[..., 1], A[..., 0]; k = np.nan_to_num(P.sobe(z, 364.0, 366.2) * (1 - np.exp(-(((x + 72) / 7.) ** 4)))) * .9; k = k[..., None]; return (c * (1 - k) + P.paleta(np.clip(T * 1.03, 0, 1), 'cart_j') * k).astype(np.float32)
    S.objeto('femur', [('femur', fg, ff, fv.astype(np.float32))], None, 'osso', corfun=cf, hachura=.15); S.objeto('tibia', [('tibia', tv, tf, tv.astype(np.float32))], None, 'osso', corfun=ct, hachura=.15); S.objeto('fibula', [('fibula', bv, bf)], None, 'osso', hachura=.15)
    arco = lambda c, a, b, t0, t1, z0: [(c[0] + a * np.cos(np.radians(t)), c[1] + b * np.sin(np.radians(t)), z0) for t in np.linspace(t0, t1, 15)]
    mm, ml = arco((-56., -82.), 20., 25., -152, 128, 371.), arco((-91., -80.), 17.5, 21., -28, -308, 371.); S.objeto('meniscos', [('medial', *cunha((-56., -82.), 20.5, 25.5, -152, 128, 371.)), ('lateral', *cunha((-91., -80.), 18., 21.5, -28, -308, 371.))], None, 'menisco', hachura=.14); S.objeto('capsula', [('capsula', *tubo([(-104., -38., 378.), (-73., -34., 382.), (-42., -38., 378.)], [20, 24, 20], [3, 3, 3], eixo=(-73., 300.), n=60, lados=24))], None, 'capsula', hachura=.3)
    fp = lambda *a: gira(G([a]))[0]; lca = [G([-70., -99., 367.]), G([-73., -91., 374.]), G([-78., -80., 383.]), fp(-83.5, -60., 393.)]; lcp = [G([-72., -50., 361.]), G([-71., -58., 376.]), G([-67., -72., 392.]), fp(-62.5, -82., 380.)]
    S.objeto('lca', [('lca', *tubo(lca, [5.2, 4.4, 4.6, 6.4], [3.6, 3.2, 3.2, 3.6], eixo=(-75., 300.), n=70, lados=22))], None, 'lca', hachura=.22); S.objeto('lcp', [('lcp', *tubo(lcp, [5.6, 4.8, 5.0, 7.0], [3.8, 3.4, 3.4, 4.0], eixo=(-75., 300.), n=70, lados=22))], None, 'lcp', hachura=.22)
    # colaterais: colados nos ossos
    di = fg[fv[:, 2] < 420]; em, el_ = di[di[:, 0].argmax()], di[di[:, 0].argmin()]; bor = lambda V, z, s, y0: (lambda k: V[k][(V[k][:, 0] * s).argmax()])(np.nonzero((np.abs(V[:, 2] - z) < 3) & (np.abs(V[:, 1] - y0) < 26))[0]); print('epi medial', em.round(1), 'epi lateral', el_.round(1))
    med = [em + G([1.2, -3., 4.])] + [bor(di, z, 1, -66.) + G([1.5, 0, 0]) for z in (388, 380)] + [bor(tv, z, 1, -84.) + G([1.6, 0, 0]) for z in (362, 350, 338, 324, 310)]; fi = bv[bv[:, 2] > 340]; ca = fi.mean(0); lat = [el_ + G([.6, -5., 4.]), .5 * (el_ + ca) + G([-2.6, -5, 3.]), G([fi[:, 0].min() + 5., ca[1] - 9, 351.])]
    S.objeto('colaterais', [('lcm', *tubo(med, [5, 7.5, 7.2, 7, 6.6, 6, 5.2, 3.6], [1.4, 2.2, 2.3, 2.4, 2.4, 2.2, 1.9, .9], eixo=(-300., -84.), n=90, lados=20)), ('lcl', *tubo(lat, [1.6, 3.6, 3.3, 3.2, 3.3, 3.6, 1.6], [1.2, 2.8, 2.6, 2.5, 2.6, 2.8, 1.2], eixo=(300., -70.), n=70, lados=20))], None, 'colat', hachura=.24)
    # patela rebatida: a face da cartilagem olha para quem vê
    tb = tv[(np.abs(tv[:, 0] + 78) < 7) & (np.abs(tv[:, 2] - 336) < 5)]; tb = tb[tb[:, 1].argmin()]; pv, pf = m('FJ3381'); o = G([0, tb[1] - 3.0, tb[2] - 2.]); pv2 = pv.copy(); pv2[:, 1:] = 2 * o[1:] - pv[:, 1:]; pv2 += G([0, 2.0, -(pv2[:, 2].max() - (tb[2] - 20.))]); print('tuberosidade', tb.round(1), 'patela', pv2.min(0).round(), pv2.max(0).round())
    def cp(c, T, A): y, z, x = A[..., 1], A[..., 2], A[..., 0]; k = (np.nan_to_num(P.sobe(y, -112.5, -109.5) * P.sobe(z, 370, 374)) * .92)[..., None]; return (c * (1 - k) + P.paleta(np.clip(T * 1.03, 0, 1), 'cart_j') * k).astype(np.float32)
    S.objeto('patela', [('patela', pv2, pf, pv.astype(np.float32))], None, 'osso', corfun=cp, hachura=.15); pc = pv2.mean(0); tl = [G([tb[0], tb[1] - .6, tb[2] + 5.]), G([tb[0], tb[1] - 4.6, tb[2] - 6.]), G([pc[0], pv2[:, 1].min() + 7., pv2[:, 2].max() - 5.])]; S.objeto('lig_patelar', [('lp', *tubo(tl, [5., 9.5, 11., 11.5, 10.], [.5, 2.2, 2.8, 3., 1.2], eixo=(-75., 300.), n=60, lados=22))], None, 'colat', hachura=.24)
    tq = [G([pc[0], pc[1] + 1.0, pv2[:, 2].min() + 8.]), G([pc[0] + 1, pc[1] + 2., pv2[:, 2].min() - 8.]), G([pc[0] + 2., pc[1] + 5., pv2[:, 2].min() - 34.])]; S.objeto('quadriceps', [('tq', *tubo(tq, [13., 14., 15.], [3.4, 3.4, 3.2], eixo=(-75., 300.), n=60, lados=22))], None, 'colat', hachura=.24)
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('i153', reduz=int(W * ESC)); anota('i153', lca=lca[1], lcp=lcp[2], mm=G(mm[5]), ml=G(ml[5]), lcm=med[3], lcl=lat[1], fibula=ca + G([-4, -8, 0.]), cond_l=fp(-96., -66., 372.), cond_m=fp(-52., -70., 370.), patela=pc, lp=tl[1], tuberosidade=tb)


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n[:4]](*n[4:])
