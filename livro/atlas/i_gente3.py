"""Mais cenas do lote A: 7 (dor), 16 (veias), 18 e 21 (pulso e respiração), 26 (posições), 27 (biotipos), 31 (panturrilha), 42 (nódulos do pescoço), 43 (axila). uso: i_gente3.py <nome>"""
from poses import *
from tronco import PELVE, CORACAO, CORON, ESTOMAGO, PANCREAS, FIGADO, ESTERNO, CLAV, costelas, cart, NC
import pe
from ganglios import graos
import fatia
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'pancreas': ['#FFF3D2', '#F5D593', '#DEAB5C', '#A97534', '#6B471C'], 'veia_v': ['#E3EDF8', '#AFC8E4', '#7C9FCB', '#4A6C9B', '#2A4468'], 'nervo_v': ['#FFFBE0', '#FFE98F', '#F0C748', '#B48A1C', '#6E5210']})


def tinge_tudo(S, i, cor, forca, onde):
    """mancha sobre a pele e sobre a roupa da pessoa i, em coordenadas de repouso"""
    lv, A = pe.livre_de(S, i); m = P.borra((lv * onde(A)).astype(np.float32), 2 * S.e)[..., None] * forca; S.F.img = S.F.img * (1 - m) + S.F.img * P.hexa(cor) * m * 1.02 + 0 * m


COR_ = [(CORACAO, 'coracao'), (CORON, 'arteria')]; GRADE = lambda n=10: [(costelas(n) + ESTERNO, 'osso'), (cart(n), 'cartilagem')]


def perto_de(pts, r, atras=None):
    """máscara (0..1) de quem está a menos de r mm da linha, no repouso, olhando de frente ou de trás (x, z)"""
    pts = G(pts, float)
    def f(A):
        x, z = A[..., 0], A[..., 2]; d = np.full(x.shape, 1e3, np.float32)
        for a, b in zip(pts[:-1], pts[1:]): e = b - a; t = np.clip(((x - a[0]) * e[0] + (z - a[1]) * e[1]) / (e @ e + 1e-6), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * e[0], z - a[1] - t * e[1]))
        m = 1 - P.sobe(d, r * .55, r * 1.12); return (m * (1 if atras is None else P.sobe(A[..., 1] * atras, -40, 0))).astype(np.float32)
    return f


if q in ('i7a', 'i7b', 'i7c'):      # três dores, de costas
    p = paciente(NV); de_pe(p, .20); [solto(p, l) for l in 'LR']; [__import__('i_corrige2').natural(p, l, (s * .10, -.12, -1), 14) for l, s in (('L', 1), ('R', -1))]; p.T = None; S = cena_(420, 980, (0, 0, 905), 180, 0, 820); J = lambda o: p.cab[p.ix[o]]; k_ = J('perna.R'); mais = None
    if q == 'i7a': c = k_ + G([-40, 0, 8.]); mais = pe.tinge('#D8402E', .86, lambda A: (1 - P.sobe(np.hypot(A[..., 0] - c[0], A[..., 2] - c[2]), 14, 36)) * (A[..., 0] < 0) * (A[..., 2] > 300) * (A[..., 2] < 640))
    cx, jo, to = J('coxa.R'), J('perna.R'), J('pe.R'); CIA = [((-26, 60, 1046), 'pelve'), ((-58, 78, 968), 'pelve'), ((-92, 80, 890), 'coxa.R'), (cx * .55 + jo * .45 + G([0, 42, 0]), 'coxa.R'), (jo + G([4, 30, 70]), 'coxa.R'), (jo + G([-10, 26, -30]), 'perna.R'), (jo * .55 + to * .45 + G([-22, 28, 0]), 'perna.R'), (to + G([-24, 30, 30]), 'perna.R'), (to + G([-26, 6, -34]), 'pe.R')]
    if q == 'i7b': L = [(a[0], a[2]) for a, _ in CIA]; banda = perto_de(L, 42, 1)
    if q == 'i7c': c7 = k_ + G([12, 0, 4.]); mais = pe.tinge('#D8402E', .86, lambda A: (1 - P.sobe(np.hypot(A[..., 0] - c7[0], A[..., 2] - c7[2]), 16, 40)) * (A[..., 0] < 0) * (A[..., 2] > 300) * (A[..., 2] < 640))
    ele(S, p, ('short',), mais=mais); S.pinta(luz=LZ_)
    if q == 'i7b': tinge_tudo(S, 0, '#EE6A55', .82, banda); interno(S, p, [('ciatico', 'nervo_v', *tubo_var([p.ponto(o, G(a, float)) for a, o in CIA], [4.5, 7, 8.5, 8, 7, 5.5, 5, 4.5, 3.5]))], .96)
    if q == 'i7c': dz = .5 * (J('coxa.L') + J('coxa.R')) - G([0, -79, 813.]); lv7 = pe.livre_de(S, 0); interno(S, p, [(PELVE, 'osso')], .50, osso='pelve', desl=dz, livre=lv7); pe.por_dentro(S, pe.ossos(p, 'R', ('femur',)), 'osso', .78, None, .8, .14, lv7[0].astype(np.float32)); jq = J('coxa.R'); tinge_tudo(S, 0, '#E8604C', .62, lambda A: 1 - P.sobe(np.hypot(A[..., 0] - jq[0], A[..., 2] - jq[2]), 26, 52)); tinge_tudo(S, 0, '#D8402E', .90, lambda A: 1 - P.sobe(np.hypot(A[..., 0] - c7[0], A[..., 2] - c7[2]), 20, 44))
    anota(q, joelho=p.junta('perna.R') + G([-40, 0, 8]), lombar=p.ponto('pelve', G([-26, 60, 1046.])), coxa=p.ponto('coxa.R', CIA[3][0]), pe=p.junta('pe.R'), quadril=p.junta('coxa.R'), joelhoc=p.junta('perna.R') + G([12, 0, 4])); S.salva(q, reduz=420)

if q in ('i16a', 'i16b'):          # onde está o sangue: deitado e de pé
    p = paciente(NV); J = lambda o: p.cab[p.ix[o]]; dt = q == 'i16a'
    if dt: deita(p, 0, z=640, x=0); S = Palco(1000, 440, (0, 0, 700), (1, 0, 0), (0, 1, 0), 2040)
    else:
        de_pe(p, .30); S = cena_(440, 900, (0, 0, 905), 0, 0, 918)
        for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .42, .16, -1), antebraco=(s * .30, -.05, -1)); __import__('i_corrige2').natural(p, l, (s * .12, -.10, -1), 14); dedos(p, l, {'indicador': (-4, 6, 4), 'medio': (0, 10, 6), 'anelar': (4, 14, 8), 'minimo': (8, 18, 10)}, (2, 3, 5, 0), abre=3)
    ele(S, p, ('short',)); moveis(S, maca(-985, 985, 637, larg=760, y=0, gros=110, chao_=None) + travesseiro(float(p.junta('cabeca')[0]) - 60, 632, 0, tam=(330, 500, 70))) if dt else None; S.pinta(luz=LZ_); chao_som(S, [p]) if not dt else None; V = []; f = 1. if dt else 0.
    rp, rc, ra, rt, rn = (9., 10., 12.5, 13., 9.) if dt else (16., 18., 18., 7., 3.8)
    for l, s in (('L', 1), ('R', -1)):
        cx, jo, to = J('coxa.' + l), J('perna.' + l), J('pe.' + l)
        pt = [p.ponto('pe.' + l, to + G([-s * 26, -14, 8])), p.ponto('perna.' + l, .7 * to + .3 * jo + G([-s * 16, -4, 0])), p.ponto('perna.' + l, .35 * to + .65 * jo + G([-s * 12, 2, 0])), p.ponto('perna.' + l, jo + G([-s * 10, 8, -8])), p.ponto('coxa.' + l, .5 * jo + .5 * cx + G([-s * 14, -14, 0])), p.ponto('coxa.' + l, cx + G([-s * 24, -34, -10])), p.ponto('pelve', G([s * 38, -8, 982.])), p.ponto('pelve', G([s * 10, 10, 1030.]))]
        V.append((f'perna{l}', 'veia_v', *tubo_var(pt, [rp * .72, rp * .9, rp, rp, rc, rc, rc, ra * .9], n=150)))
        V.append((f'jug{l}', 'veia_v', *tubo_var([p.ponto('torax2', G([s * 12 - 14, -20, 1352.])), p.ponto('torax2', G([s * 36, -14, 1392.])), p.ponto('pescoco', G([s * 40, -14, 1440.])), p.ponto('cabeca', G([s * 40, -10, 1492.]))], [rt * .85, rn, rn, rn * .8], n=60)))
        o, e, w = J('braco.' + l), J('antebraco.' + l), J('mao.' + l); V.append((f'braco{l}', 'veia_v', *tubo_var([p.ponto('torax2', G([s * 12 - 14, -20, 1354.])), p.ponto('torax2', G([s * 74, -8, 1384.])), p.ponto('braco.' + l, o + G([0, -4, -14])), p.ponto('braco.' + l, .5 * o + .5 * e), p.ponto('antebraco.' + l, e), p.ponto('antebraco.' + l, .3 * e + .7 * w)], [rt * .8, rt * .62, rt * .52, rt * .46, rt * .42, rt * .35], n=90)))
    V.append(('cava', 'veia_v', *tubo_var([p.ponto('pelve', G([-8, 12, 1026.])), p.ponto('lombar', G([-14, 8, 1090.])), p.ponto('torax', G([-22, 0, 1170.])), p.ponto('torax', G([-22, -40, 1246.]))], [ra, ra * 1.04, ra, ra * .95], n=80))); V.append(('cavas', 'veia_v', *tubo_var([p.ponto('torax', G([-26, -26, 1262.])), p.ponto('torax2', G([-26, -24, 1310.])), p.ponto('torax2', G([-16, -20, 1352.]))], [rt, rt, rt * .9], n=60)))
    interno(S, p, V, .92); e_ = 1.08 if dt else .84; interno(S, p, [(CORACAO, 'coracao'), (CORON, 'arteria')], .96, desl=G([14, -70, 1180.]) * (1 - e_) + ATLAS, esc=(e_, e_, e_))
    anota(q, perna=p.junta('perna.L'), coxa=.5 * (p.junta('coxa.L') + p.junta('perna.L')), panturrilha=.5 * (p.junta('pe.L') + p.junta('perna.L')), abdome=p.ponto('lombar', G([-8, 0, 1060.])), coracao=p.ponto('torax', G([14, -70, 1228.])), pescoco=p.ponto('pescoco', G([36, -14, 1440.])), cabeca=p.junta('cabeca', True)); S.salva(q, reduz=1000 if dt else 440)

if q == 'i18':                     # o pulso e a ponta do coração ao mesmo tempo
    p, d = paciente(NV), medico(NV); deita(p, 6); s = -1; membro(p, 'R', braco=(.86, -.42, -.05), antebraco=(1, -.10, .02)); mao(p, 'R', (1, -.02, -.02), (0, .35, 1)); dedos(p, 'R', 18, (8, 8, 8, 0))
    S = lado_direito(1100, 800, 1470, -200, 1042, 28, 0); em_pe(d, (-120, -500), (-.05, 1), lombar=22, torax=12, pescoco=8, cabeca=14); a, n = pele_perto(p, 'torax', (82, 0, 1207), (.10, -1, 0)); w = p.junta('mao.R'); e = p.junta('antebraco.R'); pr = topo_em(p, w + un(e - w) * 26 + G([0, -10, 0]), 8, ('mao.R', 'antebraco.R'))
    print('falta', toca(d, 'L', a + n * 15, n, (.30, .9, 0), (-1, -.3, .2), folga=15, flex=20), toca(d, 'R', pr, (0, -.15, 1), (-.10, 1, -.55), (1, -.3, .3), folga=7, flex={'indicador': (30, 22, 10), 'medio': (30, 22, 10), 'anelar': (46, 40, 20), 'minimo': (54, 46, 22)}, polegar=(20, 16, 12, 0), ponta=True))
    ele(S, p, ('calca',)); moveis(S, leito(p, 6) + esteto_ouvidos(d, a, n, (0, -60, 40), 1.35)); dr(S, d, esteto=False, barra=640.); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); onde = lambda A: P.sobe(A[..., 2], 1090, 1112) * (np.abs(A[..., 0]) < 175) * P.sobe(1420 - A[..., 2], 0, 14)
    interno(S, p, COR_, .74, onde=onde, livre=lv); interno(S, p, GRADE(), .46, onde=onde, livre=lv); cena.moldura(S.F, lados='bd', amp=.02); anota('i18', apice=a, pulso=pr, coracao=p.ponto('torax', G([10, -70, 1238.]))); S.salva('i18', reduz=1100)

if q == 'i21':                     # contar a respiração sem avisar
    p, d = paciente(NV), medico(NV); deita(p, 38); membro(p, 'R', braco=(.55, -.42, -.80), antebraco=(1, -.10, -.10)); mao(p, 'R', (1, -.02, -.10), (0, .35, 1)); dedos(p, 'R', 18, (8, 8, 8, 0)); S = lado_direito(1100, 800, 1700, -100, 1090, 14, 0); em_pe(d, (60, -520), (-.30, 1), lombar=12, torax=8, pescoco=6, cabeca=6, gira=14)
    w = p.junta('mao.R'); e = p.junta('antebraco.R'); pr = topo_em(p, w + un(e - w) * 26 + G([0, -10, 0]), 8, ('mao.R', 'antebraco.R')); print('falta', toca(d, 'R', pr, (0, -.15, 1), (-.10, 1, -.55), (1, -.3, .3), folga=7, flex={'indicador': (30, 22, 10), 'medio': (30, 22, 10), 'anelar': (46, 40, 20), 'minimo': (54, 46, 22)}, polegar=(20, 16, 12, 0), ponta=True))
    ele(S, p, ('calca',)); moveis(S, leito(p, 38)); dr(S, d, grosso=1.4, barra=640.); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); C = [pele_perto(p, o, (30, 0, z), (0, -1, 0)) for o, z in (('torax2', 1372), ('torax2', 1330), ('torax', 1290), ('torax', 1250), ('torax', 1210), ('torax', 1170), ('lombar', 1120), ('lombar', 1070), ('lombar', 1020))]; anota('i21', pulso=pr, olho=d.junta('cabeca') + G([0, 40, 80]), **{f'c{i}': c for i, (c, _) in enumerate(C)}, **{f'n{i}': c + n_ * 100 for i, (c, n_) in enumerate(C)}); S.salva('i21', reduz=1100)

if q == 'i26a':                    # ortopneica
    p = mulher(NV); na_beira(p, z=455., incl=30, y=-150, abre=.20); D = dir_((0, -1)); [membro(p, l, pe=(s * .16, -1, -.20)) for l, s in (('L', 1), ('R', -1))]; zb = -float(p.pele()[0][:, 2].min()); p.base = (p.base[0], p.base[1] + G([0, 0, zb])); p.T = None; zc = 455 + zb; p.dobra('pescoco', ('x', -6)); p.dobra('cabeca', ('x', -4))
    for l, s in (('L', 1), ('R', -1)): print(toca(p, l, (s * 255, -178, zc), (0, 0, 1), (s * .25, -1, -.2), (s * .9, .6, 0), folga=16, flex=(22), abre=4))
    S = cena_(640, 640, (20, -40, 640), 48, 7, 1500); ela(S, p, ('camiseta', 'legging')); moveis(S, maca(-470, 560, zc, larg=700, y=150, gros=150, chao_=0.)); p2 = [(x, 150 + s * 290, 60) for x in (-400, 490) for s in (-1, 1)]; S.pinta(luz=LZ_); chao_som(S, [p], p2); cena.moldura(S.F, lados='d', amp=.02); S.salva('i26a', reduz=640)
if q == 'i26b':                    # genupeitoral
    p = paciente(NV); a = np.radians(40); up = G([-np.cos(a), 0, -np.sin(a)]); back = G([-np.sin(a), 0, np.cos(a)]); left = np.cross(back, up); corpo_em(p, np.stack([left, back, up], 1)); p.dobra('lombar', ('x', 2)); p.dobra('torax', ('x', -10)); p.dobra('torax2', ('x', -8)); p.dobra('pescoco', ('x', -8)); p.dobra('cabeca', ('x', -4), ('z', 62))
    for l, s in (('L', 1), ('R', -1)): sy = 1 if left[1] * s > 0 else -1; membro(p, l, coxa=(-.10, sy * .12, -1), perna=(1, sy * .02, -.03), pe=(1, sy * .05, -.42)); membro(p, l, braco=(-.50, sy * .85, -.20), antebraco=(-.95, -sy * .30, -.02)); mao(p, l, (-1, -sy * .25, 0), (0, 0, -1)); dedos(p, l, 10, (8, 8, 8, 0))
    apoia(p, 640., 40, 0); hx = float(p.junta('cabeca')[0]); [print(toca(p, l, (hx - 40, (1 if left[1] * s > 0 else -1) * 235, 640), (0, 0, 1), (-1, -(1 if left[1] * s > 0 else -1) * .25, 0), (.5, (1 if left[1] * s > 0 else -1) * 1, .2), folga=15, flex=10)) for l, s in (('L', 1), ('R', -1))]; S = cena_(640, 640, (-10, 0, 720), 20, 12, 1500); ele(S, p, ('short',), oculos=False); moveis(S, maca(-690, 640, 637, larg=760, y=0, gros=130, chao_=0.) + travesseiro(float(p.junta('cabeca')[0]) - 20, 628, 0, tam=(300, 420, 60))); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.015); S.salva('i26b', reduz=640)
if q == 'i26c':                    # criança de cócoras
    from cria import *
    p = cria('crianca', 2); f = (.62, -1); R = vira(f); corpo_em(p, R); p.dobra('lombar', ('x', 26)); p.dobra('torax', ('x', 12)); p.dobra('pescoco', ('x', -14)); p.dobra('cabeca', ('x', -10))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=R @ G([s * .26, -1, .62]), perna=R @ G([-s * .06, .46, -1]), pe=R @ G([s * .16, -1, -.22]))
    chao(p); leva_a(p, 0, 0)
    for l, s in (('L', 1), ('R', -1)): k = .5 * (p.junta('perna.L') + p.junta('perna.R')); t = k + R @ G([-s * 26, -62 - 14 * (l == 'L'), -62]); print(toca(p, l, t, R @ G([0, -1, -.1]), R @ G([-s * 1, -.1, -.25]), R @ G([s * 1, .2, -.4]), folga=10, flex=26))
    S = cena_(640, 640, p.junta('torax') + G([20, 0, -50]), 0, 5, 860); az = pe.tinge('#6E7FB0', .55, lambda A: 0 * A[..., 0]); poe_cria(S, p, roupinha(p, 'camiseta') + shorts(p), 7., mat_labio='labio_azul', cor_labio=.74, bochecha=.02, mais=lambda c, T, A, sk: c * (1 - .16 * sk[..., None] * (1 - P.hexa('#7C8CC4')))); S.pinta(luz=LZ_); chao_som(S, [p]); anota('i26c', boca=p.junta('cabeca')); S.salva('i26c', reduz=640)
if q == 'i26d':                    # opistótono
    p = paciente(NV); deita(p, 0); 
    for o, g in (('lombar', -17), ('torax', -13), ('torax2', -7), ('pescoco', -24), ('cabeca', -24)): p.dobra(o, ('x', g))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(1, s * .05, -.30), perna=(1, s * .02, -.34), pe=(1, s * .06, -.10)); membro(p, l, braco=(.96, s * .22, .10), antebraco=(.86, s * .02, -.42)); mao(p, l, (.9, s * .05, -.42), (0, -s * .9, -.3)); dedos(p, l, {'indicador': (62, 84, 44), 'medio': (66, 88, 46), 'anelar': (68, 90, 48), 'minimo': (70, 90, 48)}, (24, 30, 26, 14))
    from pessoa import rot
    for _ in range(6):             # gira até nuca e calcanhares ficarem na mesma altura
        v, _f = p.pele(); x = v[:, 0]; za = v[x < x.min() + 330][:, 2].min(); zb = v[x > x.max() - 260][:, 2].min(); xa, xb = x.min() + 100, x.max() - 60; g = np.degrees(np.arctan2(zb - za, xb - xa)); p.base = (rot((0, 1, 0), g) @ p.base[0], p.base[1]); p.T = None
    apoia(p, 640., 0, 0); S = cena_(1000, 520, (0, 0, 790), 0, 6, 2020); ele(S, p, ('short',), oculos=False); moveis(S, maca(-950, 950, 637, larg=640, y=0, gros=110, chao_=None)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.015); S.salva('i26d', reduz=1000)

if q in ('i27a', 'i27b', 'i27c'):  # biotipos: pinta o corpo médio e molda a figura pronta
    from pessoa import rot
    p = paciente(NV); de_pe(p, .22); S = cena_(520, 1060, (0, 0, 930), 0, 0, 1000); gm = {'i27a': 26, 'i27b': 0, 'i27c': -22}[q]; ele(S, p, ('short',)); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 985, 1010) * (np.abs(A[..., 0]) < 185) * P.sobe(1430 - A[..., 2], 0, 14)
    cc = G([14, -70, 1180.]); Rg = rot((0, 1, 0), gm); est = G([20, -70, 1060.]); se = {'i27a': (1.10, 1., .74), 'i27b': (1, 1, 1), 'i27c': (.92, 1., 1.22)}[q]; Lp = lambda v: leva_por(p, 'torax', v); Lc = lambda v: Lp((G(v, float) - ATLAS - cc) @ Rg.T + cc + ATLAS); Le = lambda v: Lp((G(v, float) - ATLAS - est) * G(se) + est + ATLAS)
    interno(S, p, [(ESTOMAGO, 'viscera')], .84, onde=on, leva=Le, livre=lv); interno(S, p, COR_, .90, onde=on, leva=Lc, livre=lv); interno(S, p, GRADE() + [(CLAV, 'osso')], .40, onde=on, livre=lv)
    # mapa de alturas (z do corpo médio -> z do biotipo) e de larguras
    Z0 = [0, 80, 500, 940, 1390, 1470, 1720]; Z1 = {'i27a': [0, 74, 440, 836, 1262, 1312, 1562], 'i27b': Z0, 'i27c': [0, 84, 536, 1012, 1484, 1588, 1838]}[q]; KX = {'i27a': [1.10, 1.08, 1.16, 1.22, 1.20, 1.04, 1.02], 'i27b': [1] * 7, 'i27c': [.92, .90, .88, .84, .84, .93, .96]}[q]; from scipy.interpolate import PchipInterpolator as I_
    inv, larg_, dir__ = I_(Z1, Z0, extrapolate=True), I_(Z0, KX, extrapolate=False), I_(Z0, Z1, extrapolate=True); H, W, mm = S.H, S.W, S.vi.mm; zt = 930 + (H / 2 - np.arange(H)) * mm; z0 = np.where(zt > Z1[-1], Z0[-1] + zt - Z1[-1], np.where(zt < 0, zt, inv(np.clip(zt, 0, Z1[-1])))); k = np.nan_to_num(larg_(np.clip(z0, 0, 1720)), nan=1.); xx = (np.arange(W) - W / 2)[None] / k[:, None] + W / 2; yy = np.repeat((H / 2 - (z0 - 930) / mm)[:, None], W, 1)
    for n in ('img',): S.F.img = cv2.remap(S.F.img, xx.astype(np.float32), yy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    P0 = lambda x, y, z: (lambda v: G([v[0] * float(larg_(np.clip(v[2], 0, 1720))), v[1], float(dir__(v[2]))]))(Lp(G([x, y, z], float))); anota(q, coracao=P0(14, -70, 1228), pescoco=P0(0, -40, 1440), angulo=P0(0, -110, 1185), estomago=P0(40, -80, 1100), topo=G([0, 0, float(dir__(1700))]), pe=G([0, 0, 0])); S.salva(q, reduz=520)

if q in ('i31', 'i31z'):           # circunferência da panturrilha: a pessoa inteira e a lente
    p = paciente(NV); afina(p, {'coxa': .90, 'perna': .88, 'braco': .90, 'antebraco': .92}); f = (-1, -.12); D = dir_(f); z = na_cadeira(p, (170, 0), f, incl=4, pescoco=6, cabeca=10, abre=.10); [mao_na_coxa(p, l, D) for l in 'LR']
    jo, to = p.junta('perna.L'), p.junta('pe.L'); zz = p.cab[p.ix['perna.L']][2] - 118; pec, marcas, _, _ = pe.fita(p, 'perna.L', zz, meia=8, cauda=0); c = jo + un(to - jo) * 118; S = cena_(640, 860, (30, -60, 640), 0, 5, 1010) if q == 'i31' else cena_(620, 620, c + G([-10, 0, -4]), 0, 5, 330)
    idoso(S, p, ('camiseta', 'short'), so=(lambda p: sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in ('coxa.R', 'perna.R', 'pe.R', 'artelhos.R')) < .5) if q == 'i31z' else None); [S.objeto('fita', [(k[0], k[1], k[2], k[3])], None, 'fita', corfun=marcas(S.vi.mm)) for k in pec]; moveis(S, cadeira(170, 0, z, frente=(*f, 0)))
    if q == 'i31z':                # uma mão só, em pinça, onde a fita se cruza na frente
        d1 = medico(NV); al, n_ = pele_perto(p, 'perna.L', G([p.cab[p.ix['perna.L']][0], p.cab[p.ix['perna.L']][1], zz]), (1, -.75, 0), lim=90); pinca(d1, 'L', al + n_ * 8, (.90, .22, -.36), (.38, 0, .92), antebraco=(.52, .04, .85), frente=(1, .1)); so_antebraco(S, d1, 'L', .30)
    S.pinta(luz=LZ_); chao_som(S, [p], [(170 + a, b, 60) for a in (-180, 180) for b in (-180, 180)]) if q == 'i31' else None; anota(q, fita=c, joelho=jo, tornozelo=to); S.salva(q, reduz=640 if q == 'i31' else 620)

if q in ('i42', 'i42z'):           # linfonodos do pescoço, por trás
    p, d = mulher(NV), medico(NV); f = (0, -1); z = na_cadeira(p, (0, 0), f, incl=2, pescoco=10, cabeca=8); D = dir_(f); [mao_na_coxa(p, l, D) for l in 'LR']; em_pe(d, (0, 300), f, lombar=14, torax=10, pescoco=6, cabeca=10); d.base = (d.base[0], d.base[1] + G([0, 0, z + 420 - 0]) * 0); d.T = None; print('ombro dr', d.junta('braco.L').round(), 'queixo', p.junta('cabeca').round())
    for l, s in (('L', 1), ('R', -1)): a, n = pele_perto(p, 'cabeca', (s * 34, -84, 1500), (s * .22, -.10, -1), lim=60); print('falta', toca(d, l, a, n, (-s * .50, -.80, .42), (s * 1, .3, -.5), folga=6, flex={'indicador': (34, 30, 14), 'medio': (34, 30, 14), 'anelar': (34, 32, 16), 'minimo': (36, 34, 18)}, polegar=(4, 8, 8, 0), abre=2, ponta=True))
    c = p.junta('cabeca'); S = cena_(900, 900, (0, 60, c[2] + 40), 30, 4, 1150) if q == 'i42' else cena_(620, 620, (14, -40, c[2] - 34), 30, 4, 300); ela(S, p, ('regata', 'legging')); moveis(S, cadeira(0, 0, z, encosto=0)); dr(S, d, grosso=1.4, corte=None); S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0); L = []
    for q_, r, g, al in [((55, -26, 1434), 4.6, 60, 1.35), ((50, -30, 1415), 4.6, 65, 1.35), ((46, -36, 1396), 4.4, 65, 1.3), ((36, -86, 1431), 4.6, 15, 1.35), ((16, -118, 1421), 4.2, 5, 1.3), ((-50, -30, 1415), 4.6, 115, 1.35), ((-46, -36, 1396), 4.4, 115, 1.3), ((-36, -86, 1431), 4.6, 165, 1.35)]:
        a = na_pele(p, q_)
        if a_vista(p, a, S.vi.o): L.append((tuple(S.vi.pixel(a)), r, g, al, 'ganglio'))
    L = [n_ for n_ in L if 0 <= n_[0][0] < S.W and 0 <= n_[0][1] < S.H and lv[int(n_[0][1]), int(n_[0][0])] > .5]; graos(S, L); cena.moldura(S.F, lados='b', amp=.02) if q == 'i42' else None; anota(q, **{f'g{i}': S.vi.c * 0 + a[0][0] * 0 + G([a[0][0] / S.W, a[0][1] / S.H, 0]) for i, a in enumerate(L)}); S.salva(q, reduz=1000 if q == 'i42' else 620)

if q in ('i43', 'i43z'):                     # axila: braço sustentado, mão em garra, médico inteiro ao lado
    Q_ = int(os.environ.get('Q', -1)); p, d = paciente(NV), medico(NV); na_beira(p, incl=0); D = dir_((0, -1)); mao_na_coxa(p, 'L', D); membro(p, 'R', braco=(-.86, -.22, -.42), antebraco=(-.62, -.76, -.10)); mao(p, 'R', (-.7, -.7, -.12), (0, .1, -1)); dedos(p, 'R', 20, (8, 8, 8, 0)); e = p.junta('antebraco.R'); w = p.junta('mao.R'); m = .86 * e + .14 * w
    em_pe(d, (-700, -150), (1, .10), lombar=6, torax=6, pescoco=4, cabeca=10); a, n = pele_perto(p, 'torax2', (-70, -6, 1216), (-1, -.05, 0), lim=140); print('axila', a.round(), n.round(2))
    print('falta', toca(d, 'R', m + G([0, 0, -38]), (0, 0, -1), (.75, .60, 0), (-.1, -.6, -1), folga=14, flex=24, polegar=(10, 10, 8, 0)), toca(d, 'L', a, (-.92, -.30, 0), (.40, .02, .92), (-.1, .7, -1), folga=8, flex={'indicador': (20, 24, 12), 'medio': (18, 24, 12), 'anelar': (20, 26, 14), 'minimo': (24, 30, 16)}, polegar=(-14, 6, 4, 0), abre=3, ponta=True))
    zt = float(p.junta('torax')[2] - p.cab[p.ix['torax']][2]); S = cena_(1100, 960, (-306, 0, 1196 + zt), -8, 3, 1350) if q == 'i43' else cena_(620, 620, (-176, -120, 1262 + zt), -8, 3, 470); ele(S, p, ('calca',)); moveis(S, maca_beira(x0=-210, x1=560, degrau=False)); dr(S, d, grosso=1.4, barra=640., **({} if Q_ < 0 else dict(quadros=Q_))); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1100, 1130) * P.sobe(-A[..., 0], -20, 10) * (np.abs(A[..., 0]) < 200) * P.sobe(1425 - A[..., 2], 0, 14)
    interno(S, p, GRADE(9) + [(['FJ3178'], 'osso')], .50, onde=on, livre=lv); L = []; GG = [(-150, -10, 1290), (-146, -14, 1262), (-140, -18, 1234), (-158, -4, 1318), (-120, -50, 1352), (-98, -60, 1366)]
    for b, r, g in zip(GG, (8, 8, 7.5, 8, 7, 7), (60, 70, 75, 50, 30, 20)): L.append((tuple(S.vi.pixel(p.ponto('torax2', G(b, float)))), r, g, 1.35, 'ganglio'))
    graos(S, L); cena.moldura(S.F, lados='be', amp=.02) if q == 'i43' else None; anota(q, apice=a, braco=m, **{f'g{i}': p.ponto('torax2', G(b, float)) for i, b in enumerate(GG)}); S.salva(q, reduz=1100 if q == 'i43' else 620)
