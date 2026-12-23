"""Cortes do abdome com as mãos: pulsação expansiva e transmitida (107), descompressão brusca (109), Courvoisier (108). uso: i_cortes_abd.py aneu | massa | aperta | solta | courv"""
import sys, os, json
q = sys.argv[1]; ESC = float(os.environ.get('ESC', 1.)); FIN = int(os.environ.get('FINO', 2))
if q != 'courv':
    from i_ascite import *
    from elenco import medico, G
    from poses import Palco, LZ_, pousa, so_antebraco
    import cv2
    un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q']))


def cola_maos(S, W, H, larg, centro, lista, sombra=(2.2, -2.6, 3.2, .30)):
    """mãos do médico em 3D (x para a direita, y para cima, z para o leitor) coladas sobre a fatia; devolve o contorno de cada uma, em mm"""
    out = []
    for l, d in lista:
        Q = Palco(S.W // FIN, S.H // FIN, G([centro[0], centro[1], 0.]), G([1., 0, 0]), G([0, 1., 0]), larg); so_antebraco(Q, d, l, .0, **QK); Q.pinta(luz=LZ_); m = np.isfinite(Q.Z); a = P.borra(m.astype(np.float32), .6); S.sombra(m, sombra[:2], sombra[2], sombra[3]); S.cola(np.clip(Q.F.img, 0, 1).astype(np.float32), a)
        c = max(cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); k = max(1, len(c) // 240); out.append([[float(x / Q.W), float(y / Q.H)] for x, y in c[::k]])
    return out


def aorta(q):
    W, H, L_, C_ = 760, 640, 372., (0, 34); S = Fatia(W, H, L_, C_, 9); X, Y = S.X, S.Y; an = q == 'aneu'; xe, xd = (-54, 60) if an else (-46, 50); T = lambda p: p
    def bate(p): return [(x, y - (17 * np.exp(-((x - xe) / 15.) ** 2) + 17 * np.exp(-((x - xd) / 15.) ** 2) - 5 * np.exp(-(x / 26.) ** 2)) * (y > 0)) for x, y in p]
    ba = forma(150, 88, 2.35, 8, .04); inn = lambda k: [(x * (1 - k / 150.), y * (1 - k / 92.)) for x, y in ba]; fx = -(Y / 85.); fy = X / 145.; nn = np.hypot(fx, fy) + 1e-6; dx, dy = (fx / nn).astype(np.float32), (fy / nn).astype(np.float32)
    S.peca('derme', S.poli(bate(ba)), 0., 1.6, 3., linha=1.2, tex=False); S.peca('gordura2', S.poli(bate(inn(3.))), .6, 2.2, 5., linha=.7); S.peca('musc', S.poli(bate(inn(11.5))), 1.2, 2.6, 5., linha=.9, direc=(dx, dy))
    for sg in (-1, 1): S.peca('musc', S.elip((sg * 37, -61), 29, 17, 0), 2.2, 4., 9., linha=.9); S.peca('musc', S.elip((sg * 38, -30), 16, 19, 0), 2.4, 4., 8., linha=.9)
    S.peca('osso_e', S.elip((0, -35), 24, 17.5, 0) | S.tubo([(0, -52), (0, -78)], [6, 4]) | S.tubo([(-31, -55), (0, -52), (31, -55)], [3.4, 6, 3.4]), 3.4, 3., 6., linha=1.); S.peca('nervo', S.elip((0, -56), 8., 5.4, 0), 4., -1., 3., linha=.8)
    cav = S.poli(bate([(x, max(y, -52 + 40 * np.exp(-(x / 40.) ** 2)) if abs(x) < 108 else y) for x, y in inn(22)])) & ~S.elip((0, -35), 30, 23.5, 0); S.peca('per', S.engorda(cav, 1.6), 2.6, .8, 1.6, linha=.9, tex=False); S.peca('gordura2', cav, 1.2, 1., 6., linha=.6)
    cy = -17.5 + (33 if an else 10.5); r = 33. if an else 10.5; alvo = S.elip((6, cy), r * 1.04, r); massa = None if an else S.poli([(-24, 14), (-14, 34), (4, 42), (24, 36), (34, 18), (30, 0), (14, -5), (-10, -4), (-22, 2)])
    ocup = S.engorda(alvo | (massa if massa is not None else alvo), 2.5)
    for i, (e, a, b, gr) in enumerate((((-92, 6), 22, 17, 20), ((-60, 22), 17, 20, -10), ((-64, -12), 18, 13, 6), ((-98, -20), 14, 12, 0), ((92, 8), 22, 17, -18), ((66, 24), 16, 18, 8), ((66, -12), 18, 13, -6), ((98, -20), 14, 12, 0), ((-34, 44), 15, 11, -14), ((44, 46), 15, 10, 12))): m = S.elip(e, a, b, gr) & cav & ~ocup; S.peca('alca', m, 4. + .1 * i, 2.8, 5., linha=1., nome=f'alca{i}'); S.peca('lum_', S.elip(e, a * .34, b * .30, gr) & cav & ~ocup, 5.4, -1., 2., linha=.6, nome=f'lz{i}')
    S.peca('parede_v', S.elip((-25, -13), 9.5, 6.6), 4.4, 1.6, 3., linha=1.); S.peca('vaso_v', S.elip((-25, -13), 7.6, 4.8), 4.8, -1., 3., linha=.6)
    S.peca('parede_a', alvo, 6., 2.4, 4., linha=1.3); S.peca('vaso_a', S.elip((6, cy), r * (.90 if an else .78), r * (.90 if an else .78)), 6.8, -2.2 if an else -1.4, 9. if an else 4., linha=.9)
    if massa is not None: S.peca('tumor', massa, 7., 6., 13., linha=1.2, nome='massa')
    S.pinta(hachura=.22, lapis=.12); L = []
    for l, x0, s in (('L', xe, -1), ('R', xd, 1)):
        d = medico(3); y0 = float(np.interp(x0, *zip(*sorted((x, y) for x, y in bate(ba) if y > 0)))); ab = un((-s * .56, -.80, -.20)); pousa(d, l, G([x0, y0 + 1, 0.]), un((s * .55, .80, .22)), un((-s * .30, -.94, -.16)), ab, folga=6, flex={'indicador': (10, 14, 8), 'medio': (12, 16, 9), 'anelar': (16, 20, 11), 'minimo': (20, 24, 13)}, polegar=(4, 6, 6, 4), abre=2, ponta=True, braco=ab); t = d.junta('indicador3.' + l, True); d.base = (d.base[0], d.base[1] + G([x0, y0 - 1.5, 0]) - .5 * (t + d.junta('medio3.' + l, True))); d.T = None; L.append((l, d))
    c = cola_maos(S, S.W0 if hasattr(S, 'W0') else W, H, L_, C_, L); json.dump(c, open('../pl/i107-' + q + '-maos.json', 'w')); S.salva('i107-' + q, reduz=760, moldura='c')


def blumberg(q):
    W, H, L_, C_ = 760, 800, 300., (0, 46); S = Fatia(W, H, L_, C_, 5); X, Y = S.X, S.Y; ap = q == 'aperta'; f = -38 * np.exp(-(np.abs(X + 6) / 47.) ** 3.0) if ap else 7 * np.exp(-(X / 40.) ** 2) - 2.4 * np.exp(-((np.abs(X) - 74) / 17.) ** 2); um, ze = np.ones_like(X), np.zeros_like(X); lim = lambda a, b=-300.: (Y < a + f) & (Y > b)
    k = np.gradient(f[0], S.mm if hasattr(S, 'mm') else L_ / X.shape[1]); dy = np.broadcast_to(k, X.shape).astype(np.float32); al = 1 - .22 * np.exp(-(X / 34.) ** 2) * ap
    S.peca('gordura2', lim(-44 * al), -1., 0, 2., linha=0); S.peca('alca_', lim(-50 * al), -.8, 0, 2., linha=0, tex=False)
    S.peca('derme', lim(0.), 0., 1.6, 3., linha=1.3); S.peca('gordura2', lim(-5.), .5, 1.6, 5., linha=.8); S.peca('musc', lim(-22 * al), 1., 2.6, 6., linha=.9, direc=(um, dy)); S.peca('gordura2', lim(-38 * al), 1.2, .6, 2., linha=.7); fim = lim(-43 * al); S.peca('per', fim, 1.8, 1.6, 2., linha=1.2, tex=False, cor=(lambda C, T: C * (1 - .55 * np.exp(-(X / 50.) ** 2)[..., None]) + P.hexa('#C9281E') * .55 * np.exp(-(X / 50.) ** 2)[..., None] * (.6 + .5 * T[..., None])) if not ap else (lambda C, T: C)); S.peca('fundo_', lim(-48.5 * al), 1., 0, 2., linha=.8, tex=False)
    # alças: a inflamada encosta no peritônio
    base = lambda x: float(np.interp(x, X[0], f[0])) - 48.5 * float(np.interp(x, X[0], al[0] if np.ndim(al) else np.full(X.shape[1], al)))
    y0 = base(0) - (17 if ap else 25); ach = (31, 17) if ap else (29, 25); viz = [((-66, base(-66) - 25), 27, 23, 8), ((-122, base(-122) - 24), 26, 22, -6), ((66, base(66) - 25), 27, 23, -8), ((122, base(122) - 24), 26, 22, 6)]
    for i, (e, a, b, g) in enumerate(viz + [((-30, -104), 25, 16, 10), ((30, -106), 26, 15, -8), ((-88, -108), 24, 16, 0), ((90, -108), 24, 16, 0)]): m = S.elip(e, a, b, g) & lim(-49.5 * al); S.peca('alca', m, 3. + .1 * i, 3., 6., linha=1., nome=f'a{i}'); S.peca('lum_', S.elip(e, a * .55, b * .50, g) & m, 4.4, -1.4, 3., linha=.7, nome=f'l{i}')
    m = S.elip((0, y0), *ach, 0) & lim(-49. * al); S.peca('parede_i', S.engorda(m, 1.) & lim(-49. * al), 5.2, 3.4, 6., linha=1.3); S.peca('pus', S.elip((0, y0 - 1), ach[0] * .52, ach[1] * .46, 0), 6.4, -1.4, 3., linha=.8)
    S.pinta(hachura=.24, lapis=.12, some=(P.sobe(X, -148, -140) * P.sobe(-X, -148, -140) * P.sobe(Y, -120, -108)).astype(np.float32))
    d = medico(3); ab = un((-.62, -.76, -.10)); f_ = un((-.16, -.98, -.10)); topo = base(0) + 48.5 * (1 - .22 * ap); topo = float(np.interp(0, X[0], f[0])); alvo = G([2, topo + (0 if ap else 40), 0.]); pousa(d, 'R', alvo, un((.10, .30, 1.)), f_, ab, folga=6, flex={'indicador': (4, 10, 6), 'medio': (5, 11, 7), 'anelar': (7, 13, 8), 'minimo': (9, 15, 9)} if ap else {'indicador': (-6, 12, 8), 'medio': (-4, 14, 9), 'anelar': (0, 18, 10), 'minimo': (4, 22, 12)}, polegar=(2, 6, 6, -10), abre=2 if ap else 9, ponta=True, braco=ab); t = d.junta('medio3.R', True); d.base = (d.base[0], d.base[1] + alvo + G([0, 1.5, 0]) - t); d.T = None
    c = cola_maos(S, W, H, L_, C_, [('R', d)], (2., -2.6, 3., .30 if ap else .0)); json.dump(c, open('../pl/i109-' + q + '-maos.json', 'w')); S.salva('i109-' + q, reduz=760, moldura='c')


def courv():
    from tronco import Tronco, FIGADO, VESICULA, malha; import pe, gente, pintura as P, numpy as np; from barriga import esfera; from poses import anota; ESC = float(os.environ.get('ESC', 1.)); FI = int(os.environ.get('FINO', 2)); G = np.array
    P.CORES.update({'bile_c': ['#F1F2B4', '#D3D66F', '#A6AE3B', '#6E7720', '#3F460F'], 'pancreas': ['#FFEBC2', '#F5D08F', '#DDA95E', '#A47536', '#6A471C'], 'tumor_p': ['#FBE3D6', '#E2A893', '#B9675A', '#7C332E', '#471513'], 'duod': ['#FFDCCB', '#F3B49D', '#DB8A71', '#A35A45', '#6A3426']}); t = Tronco(int(1000 * ESC * FI), int(720 * ESC * FI), (-14, -100, 1079), 300); n = lambda k, e=0., c=None, s=None: (lambda v, f: ((v + gente.normais(v.astype(float), f) * e) if c is None else (v - G(c)) * G(s) + G(c), f))(*malha(k))
    um = np.ones((t.H, t.W), np.float32); t.orgaos([(FIGADO, 'figado')], some=um, extra=.2, lobos=False, linha=1.); pe.por_dentro(t, [('panc', *n('FJ2629', 1.2))], 'pancreas', 1., um, linha=1.); pe.por_dentro(t, [('duo', *n('FJ2573', .5))], 'duod', 1., um, linha=1.)
    vh, fh = n('FJ3079', 4.2); fh = fh[(vh[:, 2] > 1037)[fh].all(1)]; D = [('hc', vh, fh), ('he', *n('FJ3096', 3.2)), ('hd', *n('FJ3123', 3.4)), ('ci', *n('FJ3080', 2.4))]; v, f = malha(VESICULA[0]); c = v[v[:, 2] > v[:, 2].max() - 8].mean(0); D.append(('ves', (v - c) * G([1.75, 1.5, 2.1]) + c, f)); pe.por_dentro(t, D, 'bile_c', .97, um, linha=1.1)
    u, f = esfera(5); r = 1 + .09 * np.sin(5 * u[:, 0] + 1) * np.cos(4 * u[:, 2]) + .06 * np.sin(7 * u[:, 1] + 3 * u[:, 0]); pe.por_dentro(t, [('tum', u * r[:, None] * G([17.5, 13, 15.5]) + G([-28, -149, 1034.]), f)], 'tumor_p', 1., um, linha=1.2); t.fim('../pl/i108.png', int(1000 * ESC)); anota('i108', tumor=(-29, -150, 1036), col=(-28, -140, 1062), ves=(-52, -150, 1030), fig=(-70, -150, 1140), panc=(42, -130, 1062), duo=(-58, -140, 1020), hep=(-24, -140, 1098))


P_ = {'aneu': aorta, 'massa': aorta, 'aperta': blumberg, 'solta': blumberg}
if q == 'courv': courv()
else:
    P.CORES.update({'lum_': ['#FFE9DC', '#F6C6B4', '#DB9684', '#9E5B4C', '#66332A'], 'parede_i': ['#FF9C87', '#EC5E49', '#C8301F', '#8B1810', '#530B07'], 'fundo_': ['#FFEDE3', '#F8D5C6', '#E7B4A0', '#B77F6B', '#7F4F40'], 'alca_': ['#FFEDE3', '#F8D5C6', '#E7B4A0', '#B77F6B', '#7F4F40']}); P_[q](q)
