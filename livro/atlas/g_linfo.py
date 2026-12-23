"""Linfonodos: a paciente de perfil (cabeça e pescoço) e o paciente de corpo inteiro. Os gânglios são grãos sob a pele, achados pela superfície."""
from elenco import *
P.CORES.update({'ganglio': ['#D8EBC4', '#A9CC8C', '#76A45A', '#4C7438', '#2C4721'], 'ganglio_alerta': ['#F9C2B4', '#EC8F7D', '#D35B48', '#9A3529', '#5F1C15']})
qual = sys.argv[1]


def graos(S, lista, some=None):
    """lista: (x, y em pixel de fração da largura e altura, raio em mm, giro, alongamento, cor). Desenha grão sob a pele: fundo translúcido, volume e contorno"""
    F, mm = S.F, S.vi.mm; H, W = S.H, S.W; Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    for (px, py), r, gi, al, cor in lista:
        a = np.radians(gi); u = ((X - px) * np.cos(a) + (Y - py) * np.sin(a)) * mm / (r * al); v = (-(X - px) * np.sin(a) + (Y - py) * np.cos(a)) * mm / r; q = np.sqrt(u ** 2 + v ** 2); m = P.sobe(1.06 - q, 0, .12); h = np.sqrt(np.clip(1 - q ** 2, 0, 1)); lz = np.clip(.30 + .55 * h + .28 * (-.5 * u - .75 * v), 0, 1); C = P.paleta(lz.astype(np.float32), cor); sb = P.sobe(1.5 - np.sqrt((u - .14) ** 2 + (v - .22) ** 2), 0, .6) * (1 - m) * .20; F.img = F.img * (1 - sb[..., None] * G([.45, .75, .8], np.float32)); F.img = F.img * (1 - .90 * m[..., None]) + C * .90 * m[..., None]; an = np.exp(-((q - 1) / (.8 * mm / r + .05)) ** 2) * .75; F.img = F.img * (1 - an[..., None] * (1 - P.hexa('#2F4A25' if cor == 'ganglio' else '#6B2219'))); bri = np.exp(-(((u + .35) / .32) ** 2 + ((v + .42) / .22) ** 2)) * .45; F.img = F.img + (1 - F.img) * bri[..., None]


CAM_ = (700, 760, (0, -34, 1478), -90, 0, 330)
# posição de cada gânglio no perfil: (y para trás/frente, altura) em mm, raio, giro, alongamento
GL = {'occipital': [((13, 1489), 5.0, 70, 1.35), ((5, 1476), 4.6, 80, 1.3)],
      'retroauricular': [((-13, 1502), 4.2, 82, 1.35), ((-15, 1487), 4.0, 78, 1.3)],
      'preauricular': [((-66, 1505), 4.4, 95, 1.35), ((-67, 1490), 3.8, 95, 1.3)],
      'submandibular': [((-72, 1441), 4.6, 32, 1.4), ((-88, 1434.5), 4.8, 18, 1.4), ((-104, 1431), 4.6, 4, 1.4)],
      'submentoniana': [((-123, 1431), 4.6, -6, 1.4)],
      'cervical_profunda': [((-37, 1456), 5.6, 70, 1.45), ((-43, 1436), 5.2, 70, 1.45), ((-49, 1416), 4.8, 70, 1.4)],
      'cervical_posterior': [((-11, 1444), 4.4, 62, 1.35), ((-19, 1424), 4.2, 60, 1.35), ((-27, 1405), 4.0, 58, 1.35)],
      'supraclavicular': [((-45, 1385), 5.0, 14, 1.4), ((-30, 1387), 4.6, 10, 1.4)]}
if qual == 'cabeca':
    p = mulher(3); de_pe(p, .12); p.base = (np.eye(3), np.zeros(3)); p.R = {}; p.T = None
    S = cena_(*CAM_); ela(S, p, ('regata',), 'preso'); ch = .3 * cena.cerdas(S.H, S.W, 7 * S.e, 16, 31) + .7 * cena.cerdas(S.H, S.W, 26 * S.e, 5, 32); corte = np.linspace(0, 1, S.H)[:, None] * np.ones((1, S.W)); S.pinta(luz=LZ_, amostras=16, some=P.sobe(.975 - corte - .035 * ch, 0, .02).astype(np.float32))
    import pickle; pickle.dump((S.F.img, S.Z), open('../pl/_linfo.pkl', 'wb')); S.salva('linfo-cabeca0', reduz=int(700 * ESC))
if qual in ('cabeca', 'graos'):
    if qual == 'graos':
        import pickle; S = cena_(*CAM_); S.F.img, S.Z = pickle.load(open('../pl/_linfo.pkl', 'rb'))
    graos(S, [(tuple(S.vi.pixel(G([-90., y, z]))), r, g, al, 'ganglio_alerta' if k == 'supraclavicular' else 'ganglio') for k, L in GL.items() for (y, z), r, g, al in L])
    anota('linfo-cabeca', **{k: G([-90., *np.mean([a[0] for a in L], 0)]) for k, L in GL.items()}); S.salva('linfo-cabeca', reduz=int(700 * ESC))
if qual == 'corpo':
    p = paciente(3); de_pe(p, .30)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .30, .02, -1), antebraco=(s * .26, -.12, -1)); mao(p, l, (s * .16, -.10, -1), (-s * .35, -.94, 0)); dedos(p, l, 14, (8, 8, 8, 0))
    chao(p); S = cena_(460, 1000, (0, -10, 862), 0, 0, 828); ele(S, p, ('short',)); S.pinta(luz=LZ_, amostras=16); px = lambda x, z: tuple(S.vi.pixel(G([x, -100, z]))); V, A = 'ganglio', 'ganglio_alerta'; L = []
    for l, s in (('L', 1), ('R', -1)):
        e = p.junta('antebraco.' + l); o = p.junta('braco.' + l); d = (o - e) / np.linalg.norm(o - e); m = e + d * 34 + G([-s * 27, 0, 0])
        for dx, dz, r in ((150, 1262, 8.5), (141, 1240, 8), (147, 1216, 7.5)): L.append((px(s * dx, dz), r, s * 62, 1.3, V))
        L += [(px(m[0], m[2]), 7.5, s * -72, 1.4, A), (px(m[0] + d[0] * 24, m[2] + d[2] * 24), 7, s * -72, 1.4, A)]
        for dx, dz, r in ((104, 858, 8.5), (84, 842, 8.5), (63, 826, 8.), (82, 812, 7.5)): L.append((px(s * dx, dz), r, -s * 38, 1.4, V))
        for dx, dz, r in ((88, 1352, 7.6), (103, 1343, 7.2)): L.append((px(s * dx, dz), r, -s * 20, 1.35, V))      # infraclaviculares
        k = p.junta('perna.' + l); L += [(px(k[0] - 4, k[2] + 6), 8, 80, 1.3, V), (px(k[0] + 9, k[2] - 16), 7, 80, 1.3, V)]
        anota('linfo-corpo-' + l, axila=G([s * 146, -100, 1240]), infra=G([s * 96, -100, 1347]), cotovelo=m, joelho=k, virilha=G([s * 84, -100, 838]))
    graos(S, [(a, r * 1.42, g_, al, c) for a, r, g_, al, c in L]); S.salva('linfo-corpo', reduz=int(460 * ESC))
