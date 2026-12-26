"""Cabeça e pescoço do lote B: 62 (palpar a tireoide por trás), 64 (Pemberton). uso: i_cabeca.py s62 | s62z | s64a | s64b"""
import sys
from poses import *
from tronco import ach, CLAV
from expressao import *
import pe, cena, maos
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q']))
P.CORES.update({'tireoide': ['#F0AE97', '#CE7059', '#A44635', '#702A20', '#401510'], 'veia_v': ['#D3DDEA', '#9FB4CF', '#6D88AC', '#465F82', '#2A3C56'], 'esclera3': ['#FFFFFF', '#F4F1EC', '#D8D6D4', '#A9A8A8', '#77767A'], 'nervo_v': ['#FFFBE0', '#FFE98F', '#F0C748', '#B48A1C', '#6E5210'], 'cart_c': ['#FBFAF3', '#E4E6E0', '#C2C9C8', '#8E999C', '#58646A']})


def glandula_():
    """a glândula já modelada em g_tireo, nas coordenadas do atlas"""
    a = sys.argv[:]; sys.argv = ['g_tireo.py', 'nada']
    try: import g_tireo
    finally: sys.argv = a
    return g_tireo.glandula()


if q in ('s62', 's62z'):
    p, d = mulher(NV), medico(NV); f = (0, -1); z = na_cadeira(p, (0, 0), f, incl=2, pescoco=6, cabeca=4); D = dir_(f); [mao_na_coxa(p, l, D) for l in 'LR']; em_pe(d, (0, 285), f, lombar=12, torax=8, pescoco=8, cabeca=12)
    fr = na_pele(p, (0, -200, 1368)); a0 = p.a0; m = (np.abs(a0[:, 0]) < 7) & (np.abs(a0[:, 2] - 1368) < 6); yw = float(a0[m, 1].min()); b, _ = cena.malha('FJ2810'); mb = (np.abs(b[:, 0]) < 7) & (np.abs(b[:, 2] - 1375) < 6); yb = float(b[mb, 1].min()); print('frente do pescoço', yw, yb)
    K = .90; leva = lambda v: (lambda r: p.leva(r, *p.perto(r)))(np.stack([v[:, 0] * K, (v[:, 1] - yb) * K + yw, (v[:, 2] - 1375) * .92 + 1368], 1))
    for l, s in (('L', 1), ('R', -1)):
        a, n = pele_perto(p, 'pescoco', (s * 11, 0, 1364), (s * .30, -1, 0), lim=120); print(l, a.round(), n.round(2), 'falta', toca(d, l, a, n, (-s * .86, -.50, .06), (s * 1, .25, -.45), folga=7, flex={'indicador': (12, 16, 8), 'medio': (12, 17, 8), 'anelar': (14, 20, 10), 'minimo': (18, 24, 12)}, polegar=(-4, 6, 6, 0), abre=3, ponta=True))
    c = p.junta('pescoco'); S = cena_(1000, 900, (0, 40, c[2] + 196), 34, 4, 1300) if q == 's62' else cena_(640, 640, p.ponto('pescoco', G([0, -40, 1384.])), 12, -6, 250)
    ela(S, p, ('regata', 'legging')); moveis(S, cadeira(0, 0, z, encosto=0)); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: (P.sobe(A[..., 2], 1318, 1330) * P.sobe(1424 - A[..., 2], 0, 10) * (np.abs(A[..., 0]) < 46) * (A[..., 1] < 10)).astype(np.float32)
    P_ = lambda ks, mt: [(k, mt, *(lambda v, f_: (leva(v), f_))(*cena.malha(k))) for k in ks]; v, f_ = glandula_(); e_ = .70 if q == 's62' else .86
    interno(S, p, P_(['FJ2541'], 'cart_c') + P_(['FJ2808', 'FJ2440'], 'cartilagem'), e_, onde=on, livre=lv); interno(S, p, [('TIREO', 'tireoide', leva(v), f_)], e_ + .06, onde=on, livre=lv)
    cena.moldura(S.F, lados='b' if q == 's62' else 'cbed', amp=.02); g_ = lambda *r: leva(G([r], float))[0]; anota('i' + q[1:], tireoide=g_(-13, -113, 1414), cricoide=g_(-9, -110, 1396), istmo=g_(0, -115, 1375), lobo=g_(24, -104, 1385), traqueia=g_(0, -112, 1352)); S.salva('i' + q[1:], reduz=1000 if q == 's62' else 640)

if q in ('s64a', 's64b'):
    p = paciente(NV); a0 = p.a0; ax, zz = np.abs(a0[:, 0]), a0[:, 2]; v = p.v0; k = dict(oculos=False, sobrancelha=1.45); mais = []; b2 = q == 's64b'
    fr_ = P.sobe(-a0[:, 1], -30, 26); x0 = a0[:, 0]; lob = lambda c, r, zc, rz: np.exp(-(np.abs(x0 - c) / r) ** 2.5 - (np.abs(zz - zc) / rz) ** 2.5); A = fr_ * (28 * np.exp(-(np.abs(x0 - 3) / 50) ** 3.2 - (np.abs(zz - 1403) / 27) ** 2.8) + 11 * lob(31, 24, 1404, 25) + 7.5 * lob(-29, 21, 1407, 22)); u = np.stack([.52 * np.sign(x0) * np.clip(ax / 40, 0, 1), -np.ones(len(ax)), -.10 * np.ones(len(ax))], 1); v[:] = (v + u * A[:, None]).astype(np.float32)
    if b2:
        w = np.exp(-((zz - 1512) / 40) ** 2) * P.sobe(ax, 20, 62) * (a0[:, 1] < 25) * (1 - P.sobe(ax, 76, 84) * (zz > 1530)); v[:] = (v + np.stack([np.sign(a0[:, 0]) * 6.5 * w, -2 * w, 0 * w], 1)).astype(np.float32); [palpebra(p, l, fecha=.18, bolsa=2.4) for l in 'LR']
    p.v0 = v; p.T = None
    if b2:
        from veias import salta
        mais.append(salta(p, [([(s_ * 60, -20, 1472), (s_ * 60, -30, 1440), (s_ * 64, -36, 1410), (s_ * 74, -34, 1380), (s_ * 84, -30, 1352)], 1.25) for s_ in (1, -1)] + [([(s_ * 22, -86, 1446), (s_ * 34, -90, 1420), (s_ * 41, -92, 1390), (s_ * 44, -78, 1356), (s_ * 66, -92, 1318), (s_ * 80, -104, 1276), (s_ * 72, -116, 1236)], .85) for s_ in (1, -1)] + [([(s_ * 60, -92, 1322), (s_ * 104, -80, 1308), (s_ * 138, -52, 1296)], .7) for s_ in (1, -1)], alto=2.6, meia=3.6, forca=.48))
    de_pe(p, .16)
    if b2:
        for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(-s * .21, -.02, 1), antebraco=(-s * .06, -.05, 1)); mao(p, l, (-s * .03, -.05, 1), (-s * 1, -.10, 0)); dedos(p, l, {'indicador': (-12, -3, 1), 'medio': (-9, -1, 1), 'anelar': (-9, 0, 1), 'minimo': (-6, 3, 2)}, (2, 3, 5, 0), abre=3)
        def roxo(c, T, A, sk):
            z_ = A[..., 2]; m = P.sobe(z_, 1412, 1470) * sk * .42 * (.86 + .28 * P.ruido(*z_.shape, 40 * S.e, 3, 5)) + .16 * sk * np.exp(-(((np.abs(A[..., 0]) - 40) / 30) ** 2 + ((z_ - 1532) / 34) ** 2)); m = np.clip(m * (np.abs(A[..., 0]) < 96), 0, .72); return c * (1 - m[..., None] * (1 - P.hexa('#AC5468')))
        mais.append(roxo); k.update(mat_labio='labio_azul', cor_labio=.60, bochecha=.10)
    S = cena_(620, 1060, (0, -60, 1562), 22, 0, 640); ele(S, p, ('calca',), **k)
    if mais: S.cam[0]['k']['mais'] = maos.soma(*[m for m in [S.cam[0]['k'].get('mais')] + mais if m is not None])
    S.pinta(luz=LZ_)
    cena.moldura(S.F, lados='b', amp=.03); anota('i' + q[1:], bocio=na_pele(p, (24, -120, 1398)), veia=na_pele(p, (64, -28, 1424)), face=na_pele(p, (44, -100, 1530))); S.salva('i' + q[1:], reduz=620)


def mancha(cor, forca, regioes):
    """manchas de cor na pele do rosto; regiões (x, z, rx, rz, força) com sinal: x positivo é o lado esquerdo dele"""
    def f(c, T, A, sk):
        m = np.zeros(T.shape, np.float32)
        for x0, z0, rx, rz, g in regioes: m = np.maximum(m, g * np.exp(-(np.abs((A[..., 0] - x0) / rx) ** 2.4 + np.abs((A[..., 2] - z0) / rz) ** 2.4)))
        m = m * sk * P.sobe(-A[..., 1], 38, 60); return c * (1 - (forca * m)[..., None] * (1 - P.hexa(cor)))
    return f


def incha(S, p, lin, cor='#E0625A'):
    """volume das pálpebras inchadas: duas almofadas lisas e brilhantes, com sulco em volta"""
    from palco import leva_osso
    u = S.vi.pixel(leva_osso(p, G(lin))); mm = S.vi.mm; H, W = S.H, S.W; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); o = np.argsort(u[:, 0]); Y = (np.interp(xx[0], u[o, 0], u[o, 1])[None] - yy) * mm; X = (xx - u[:, 0].mean()) * mm; I = S.F.img
    a = np.sqrt((X / 19.) ** 2 + ((Y - 6.8) / 8.6) ** 2); b = np.sqrt((X / 18.5) ** 2 + ((Y + 7.4) / 8.4) ** 2); ma = (1 - P.sobe(a, .78, 1.10)) * (Y > .5); mb = (1 - P.sobe(b, .78, 1.10)) * (Y < -1.2); w = np.maximum(ma, mb).astype(np.float32); I = I * (1 - (.30 * ma + .10 * mb)[..., None] * (1 - P.hexa(cor)))
    for r, y0, h in ((a, 6.8, 8.6), (b, -7.4, 8.4)): so = np.exp(-((r - 1.02) / .10) ** 2) * (np.abs(Y) > 2.2) * np.where(Y > 0, .16, .20 * (Y < y0 - .5)); I = I * (1 - so[..., None] * (1 - P.hexa('#A33C3C'))); br = np.exp(-(((X + 4.5) / 6.5) ** 2 + ((Y - y0 - 1.6) / 2.1) ** 2)) * .42 + np.exp(-(((X + 5.5) / 2.4) ** 2 + ((Y - y0 - 2.2) / .8) ** 2)) * .45; br = br * (.8 + .4 * S.F.grao); I = I + (1 - I) * np.clip(br, 0, 1)[..., None] * G([1., .93, .90])
    S.F.img = np.clip(I, 0, 1).astype(np.float32); from expressao import traco3d; traco3d(S, leva_osso(p, G(lin)), 1.35, .95)


if q in ('s51a', 's51b'):
    p = paciente(3); a0 = p.a0; mais = [mancha('#EE8F78', .14, [(44, 1540, 20, 14, 1), (-44, 1540, 20, 14, 1)])]; F_ = 6.2
    for s, l in ((1, 'L'), (-1, 'R')):
        c = p.olho0[l][0].mean(0); w = np.exp(-(np.linalg.norm(p.v0 - c, axis=1) / 17.5) ** 4) * (a0[:, 1] < -100); p.v0 = (p.v0 + w[:, None] * np.float32([0, -.80 * F_, 0])).astype(np.float32); o, f = p.olho0[l]; p.olho0[l] = (o + np.float32([0, -F_, 0]), f); palpebra(p, l, fecha=0, abre=3.9, cai=3.0)
    p.T = None; de_pe(p, .14); k = dict(oculos=False, sobrancelha=1.45, pupila=.36); S = cena_(700, 640, (0, -60, 1562), 0, 0, 196) if q == 's51a' else cena_(700, 640, (0, -76, 1562), 90, 0, 196); ele(S, p, ('camiseta',), **k); S.cam[0]['k']['mais'] = maos.soma(*mais); S.pinta(luz=LZ_)
    if q == 's51b':
        c = p.olho0['L'][0].mean(0).astype(float); D = c - G([29.5, -151.5, 1518.]); ei = G([.30, .95, .18]); ei /= np.linalg.norm(ei); lv = pe.livre_de(S, 0)
        def musc(v, k_=1.75):
            """músculos inchados: engrossa em volta do eixo de cada um, sem mexer nas pontas presas no globo"""
            m = v.mean(0); e = np.linalg.svd(v - m, full_matrices=False)[2][0]; t = (v - m) @ e; ax_ = m + t[:, None] * e; u_ = (t - t.min()) / np.ptp(t); g = 1 + (k_ - 1) * np.sin(np.pi * u_) ** .8; return ax_ + (v - ax_) * g[:, None]
        cab = lambda v: p.ponto('cabeca', G([0, 0, 0.])) * 0 + leva_por(p, 'cabeca', v); L = []
        g_, tr = np.meshgrid(np.linspace(0, np.pi, 40), np.linspace(-np.pi, np.pi, 60), indexing='ij'); el_ = np.stack([15.5 * np.sin(g_) * np.cos(tr), -23.5 * np.cos(g_), 16.0 * np.sin(g_) * np.sin(tr) * (1 - .22 * (1 - np.cos(g_)) / 2)], -1).reshape(-1, 3); el_ = el_ * (1 + .05 * np.sin(el_[:, 1] * .8)[:, None]) + c + G([2, 21., 1.0]); n1, n2 = g_.shape; i_ = (np.arange(n1 - 1)[:, None] * n2 + np.arange(n2 - 1)).ravel(); fe = np.vstack([np.stack([i_, i_ + 1, i_ + n2], 1), np.stack([i_ + 1, i_ + n2 + 1, i_ + n2], 1)])
        on = lambda A: (P.sobe(A[..., 1] - c[1], -5, 1) * (np.abs(A[..., 2] - c[2]) < 40)).astype(np.float32); interno(S, p, [('gord', 'gordura', cab(el_), fe)], .74, onde=on, livre=lv); import trimesh; gb = trimesh.creation.icosphere(4, 12.6); interno(S, p, [('globo', 'esclera3', cab(np.asarray(gb.vertices, float) + c), np.asarray(gb.faces))], .72, onde=on, livre=lv)
        for n in ('FJ1313', 'FJ1323', 'FJ1295', 'FJ1304'):
            v, f = cena.malha(n); v = v.astype(float) + D; v = v if n == 'FJ1313' else musc(v);  interno(S, p, [(n, 'nervo_v' if n == 'FJ1313' else 'musculo', cab(v), f)], .92, onde=on, livre=lv)
        anota('i51b', gordura=cab((c + G([10, 34, -11]))[None])[0], musculo=cab((c + G([8, 20, 9]))[None])[0], globo=cab((c + G([0, -13, 0]))[None])[0], nervo=cab((c + G([-8, 40, 6]))[None])[0])
    cena.moldura(S.F, lados='b' if q == 's51a' else 'bd', amp=.03); S.salva('i' + q[1:], reduz=700)

if q == 's54':
    p = paciente(3); a0 = p.a0; x, z = a0[:, 0], a0[:, 2]; c = p.olho0['L'][0].mean(0).astype(float); lin = palpebra(p, 'L', fecha=.93, sobe=.42, dobra=19, bolsa=14); dx, dz = x - c[0] - 1, z - c[2]; fr_ = (a0[:, 1] < -62)
    b = (10.5 * np.exp(-(np.abs(dx) / 21) ** 2.8 - (np.abs(dz - 9.0) / 10.5) ** 2.6) + 9.0 * np.exp(-(np.abs(dx) / 20) ** 2.8 - (np.abs(dz + 12.0) / 9.5) ** 2.6)) * fr_ * P.sobe(np.abs(dz + 1.4), .3, 5.5); p.v0 = (p.v0 + b[:, None] * np.float32([.16, -1, 0])).astype(np.float32); move(p, (54, 1550), (17, 16), (1.6, -3.2, 0)); p.T = None; de_pe(p, .14); ex, ez = c[0] + 1, c[2]
    mais = [mancha('#D9564F', .44, [(ex + 1, ez + 8, 25, 14, 1), (ex + 1, ez - 11, 24, 13, 1)]), mancha('#B5486A', .20, [(ex + 2, ez + 4, 17, 6, 1), (ex, ez - 6, 17, 6, 1)]), mancha('#E88070', .20, [(50, 1542, 20, 15, 1)])]; k = dict(oculos=False, sobrancelha=1.45); S = cena_(900, 900, (0, -60, 1556), 0, 0, 236); import trimesh; gb = trimesh.creation.icosphere(4, 13.3); o_, fo_ = p.olho0['L']; p.olho0['L'] = (o_ + np.float32([0, 9, 0]), fo_); ele(S, p, ('camiseta',), **k); S.cam[0]['k']['mais'] = maos.soma(*mais); S.objeto('tampa', leva_por(p, 'cabeca', np.asarray(gb.vertices, float) + c + G([0, .4, 0])), np.asarray(gb.faces), 'pele', corfun=lambda C_, T, *a: C_ * (1 - .52 * (1 - P.hexa('#D05A50')))); S.pinta(luz=LZ_); from expressao import olho_fechado; olho_fechado(S, p, 'L', lin, prega=False); incha(S, p, lin); cena.moldura(S.F, lados='b', amp=.03); anota('i54', olho=p.ponto('cabeca', c + G([0, -14, 0])), cima=p.ponto('cabeca', c + G([4, -16, 11])), baixo=p.ponto('cabeca', c + G([4, -16, -11]))); S.salva('i54', reduz=900)

if q in ('s49a', 's49b'):          # palpar a articulação da mandíbula: boca fechada e boca bem aberta
    from boca3d import abre, dentes, lingua, pinta_mucosa, pinta_lingua
    ab_ = q == 's49b'; p = paciente(3); de_pe(p, .14); mais = []
    if ab_: abre(p, 15.); mais.append(pinta_mucosa(p))
    S = cena_(700, 760, (0, -58, 1518), 90, 0, 286); k = dict(oculos=True); ele(S, p, ('camiseta',), **k)
    if ab_: S.objeto('dentes', *dentes(p), 'dente'); S.objeto('dentes2', *dentes(p, cima=False), 'dente'); pass
    al, n_ = pele_perto(p, 'cabeca', (58, -69, 1549), (1, -.05, 0), lim=60); d = medico(NV); e_ = un((-.16, -.46, .87)); ab = un((-.10, -.62, .78)); pousa(d, 'L', al + n_ * 1.5, n_, e_, ab, folga=6.5, flex={'indicador': (-4, 3, 1), 'medio': (-3, 5, 2), 'anelar': (0, 9, 4), 'minimo': (5, 15, 8)}, polegar=(2, 6, 4, 0), abre=13, ponta=True, braco=ab); so_antebraco(S, d, 'L', .0, **QK)
    if mais: S.cam[0]['k']['mais'] = maos.soma(*mais)
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.03); anota('i' + q[1:], atm=al, trago=na_pele(p, (76, -50, 1552))); S.salva('i' + q[1:], reduz=700)
