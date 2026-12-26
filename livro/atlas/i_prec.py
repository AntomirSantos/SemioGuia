"""A mão e o estetoscópio no tórax: 66 (ictus), 68 (ventrículo direito), 70 (três posições), 77 (abdominojugular). uso: i_prec.py s66 | s68 | s70a | s70b | s70c | s77"""
from poses import *
from instrumentos import peca_esteto
from tronco import CORACAO, CORON, ESTERNO, CLAV, NC, costelas, FIGADO
import pe, cena
q = sys.argv[1]; VAS = [(['FJ2966', 'FJ3645'], 'veia'), (['FJ3413', 'FJ3411'], 'arteria')]; COR_ = [(CORACAO, 'coracao'), (CORON, 'arteria')] + VAS; cart = lambda n: [k for k in NC]; un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'veia_v': ['#D3DDEA', '#9FB4CF', '#6D88AC', '#465F82', '#2A3C56'], 'vd': ['#C9D6E8', '#93ABCB', '#6280A9', '#41597D', '#283952']})
AT, EY = G([0, 70.8, 48.]), (1, .925, 1); dentro = lambda S, p, it, al=.6, desl=AT, esc=EY, **k: interno(S, p, it, al, desl=desl, esc=esc, **k)
QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q']))
GR = [([k for k in costelas(8)] + ESTERNO, 'osso'), ([k for k in NC], 'cartilagem')]


def de_cima(W, H, c, larg, tomba=14.):
    """câmera por cima da maca, com a cabeça do paciente no alto da imagem; tomba: quanto ela vai para o lado direito dele (graus)"""
    e = np.radians(tomba); return Palco(int(W * ESC), int(H * ESC), G(c, float), G([0, np.cos(e), np.sin(e)]), G([-1., 0, 0]), larg)


if q == 's66':
    p, d = paciente(NV), medico(NV); deita(p, 3); a, n = pele_perto(p, 'torax', (74, 0, 1227), (.10, -1, 0)); c = p.ponto('torax', G([0, -100, float(os.environ.get('CZ', 1236))])); S = de_cima(1000, 760, c, float(os.environ.get('LG', 610)))
    from i_corrige3 import dois_dedos, todo, estica, AR, med_; g_ = lambda k_, v_: float(os.environ.get(k_, v_)); AR.OLHO = None; em_pe(d, (float(a[0]) + g_('DX', 40), g_('DY', -560)), (-.30, 1), lombar=18, torax=8); dois_dedos(d, 'R', todo(p), a, n, (g_('PX', -.20), .97, g_('PZ', -.06)), polegar=((.80, .22, .56), (.90, .04, .44), (.95, -.08, .30))); estica(d, 'R'); med_(d, 'R')
    ele(S, p, ('calca',)); moveis(S, leito(p, 3)); so_antebraco(S, d, 'R', .0); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1120, 1150) * (np.abs(A[..., 0]) < 168) * P.sobe(1432 - A[..., 2], 0, 14)
    dentro(S, p, COR_, .80, onde=on, livre=lv); dentro(S, p, GR + [(CLAV, 'osso')], .44, onde=on, livre=lv); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i66', reduz=1000)
    L_ = [pele_perto(p, 'torax' if z < 1290 else 'torax2', (76, 0, z), (.1, -1, 0))[0] for z in (1378, 1340, 1300, 1260, 1215)]; anota('i66', apice=a, clav=L_[0], l1=L_[1], l2=L_[2], l3=L_[3], l4=L_[4], coracao=p.ponto('torax', G([10, -70, 1250.])), esterno=p.ponto('torax', G([0, -100, 1290.])), dedo=d.junta('indicador2.R'))

if q == 's68':
    p, d = paciente(NV), medico(NV); deita(p, 3); a, n = pele_perto(p, 'torax', (30, 0, 1222), (.05, -1, 0)); c = p.ponto('torax', G([6, -100, 1270.])); S = de_cima(1000, 760, c, 520, 20.); f = un((-1, .30, .10)); palma = un((-.28, -1, .22))
    membro(d, 'R', braco=(-.70, .62, -.34), antebraco=(-.70, .62, -.34)); mao(d, 'R', f, palma); dedos(d, 'R', {'indicador': (-10, -2, 1), 'medio': (-8, 0, 2), 'anelar': (-7, 1, 2), 'minimo': (-4, 4, 3)}, (-6, -2, 0, -4), abre=6); d.base = (d.base[0], np.zeros(3)); d.T = None
    b_ = .5 * (d.junta('mao.R') + d.junta('minimo1.R')); d.base = (d.base[0], a + n * 13. - b_); d.T = None
    ele(S, p, ('calca',)); moveis(S, leito(p, 3, larg=900)); so_antebraco(S, d, 'R', .0); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1130, 1160) * (np.abs(A[..., 0]) < 160) * P.sobe(1432 - A[..., 2], 0, 14)
    dentro(S, p, COR_, .74, onde=on, livre=lv); cv_ = cena.malha('FJ2423')[0].mean(0); dentro(S, p, [(['FJ2423'], 'vd')], .84, desl=AT - .14 * cv_ * G([1, .925, 1]) + G([-4, -4, 0]), esc=(1.14, 1.14 * .925, 1.14), onde=on, livre=lv); dentro(S, p, [(CORON, 'arteria')], .80, onde=on, livre=lv); dentro(S, p, GR + [(CLAV, 'osso')], .40, onde=on, livre=lv); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i68', reduz=1000)
    anota('i68', borda=a, vd=p.ponto('torax', G([10, -110, 1262.])), apice=p.ponto('torax', G([78, -100, 1212.])), esterno=p.ponto('torax', G([0, -100, 1310.])), mao=d.junta('medio1.R'))

ES = lambda d, a, n, b=(0, -60, 40): esteto_ouvidos(d, a, n, b, 1.35)
if q == 's70a':
    p, d = paciente(NV), medico(NV); deita(p, 4); S = lado_direito(660, 640, 1420, -190, 985, 16); em_pe(d, (-90, -480), (-.06, 1), lombar=20, torax=12, pescoco=6, cabeca=14); a, n = pele_perto(p, 'torax', (30, 0, 1240), (0, -1, 0)); print('falta', toca(d, 'R', a + n * 15, n, (-.25, 1, 0), (1, -.3, .2), folga=15, flex=20)); toca(d, 'L', G([-250, -300, 815]), (0, 0, 1), (.2, 1, 0), (-1, -.2, .2), folga=18, flex=10)
    ele(S, p, ('calca',)); moveis(S, leito(p, 4) + ES(d, a, n)); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70a', reduz=660); anota('i70a', alvo=a)
if q == 's70b':
    p, d = paciente(NV), medico(NV); deita(p, 6, 42); S = lado_direito(660, 640, 1420, -190, 985, 16); J = p.junta
    membro(p, 'L', braco=(-.80, .55, -.10), antebraco=(-.55, -.75, .30)); mao(p, 'L', (-.5, -.8, .25), (.2, -.3, -.9)); membro(p, 'R', braco=(.92, -.10, -.20), antebraco=(.96, .25, -.10)); mao(p, 'R', (1, .1, -.1), (0, .3, -1)); membro(p, 'R', coxa=(.72, .66, -.05), perna=(.78, -.60, -.10), pe=(.7, .2, -.1)); membro(p, 'L', coxa=(.93, .34, -.02), perna=(.92, -.36, -.02), pe=(.8, .5, 0)); poe(p, 60, 800, -30)
    em_pe(d, (-70, -470), (-.08, 1), lombar=28, torax=16, pescoco=4, cabeca=12); a, n = pele_perto(p, 'torax', (80, 0, 1214), (.25, -1, 0)); print('n', n.round(2), 'falta', toca(d, 'R', a + n * 15, n, (-.35, 1, -.4), (1, -.2, .5), folga=15, flex=20)); toca(d, 'L', p.ponto('torax2', G([-150, 0, 1370.])), un(p.ponto('torax2', G([-250, 0, 1370.])) - p.ponto('torax2', G([-150, 0, 1370.]))), (.3, 1, -.2), (-1, -.2, .3), folga=18, flex=16)
    ele(S, p, ('calca',)); moveis(S, leito(p, 6) + ES(d, a, n, (0, -40, 60))); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70b', reduz=660); anota('i70b', alvo=a)
if q == 's70c':
    p, d = paciente(NV), medico(NV); na_beira(p, incl=34); [mao_na_coxa(p, l, dir_((0, -1))) for l in 'LR']; S = cena_(660, 640, (-60, -540, 1040), 74, 5, 1480); f = un((.14, 1)); em_pe(d, (-160, -995), tuple(f), lombar=6, torax=6, pescoco=6, cabeca=8); a, n = pele_perto(p, 'torax2', (32, 0, 1290), (.05, -1, 0)); print('falta', toca(d, 'R', a + n * 15, n, (.3, .2, 1), (-1, -.1, -.7), folga=15, flex=20)); D = dir_(tuple(f)); braco_(d, 'L', D, (.10, -.02, -1), (.04, -.34, -1))
    ele(S, p, ('calca',)); moveis(S, maca_beira(degrau=False) + ES(d, a, n, (0, 0, -110))); dr(S, d, esteto=False, barra=640., **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i70c', reduz=660); anota('i70c', alvo=a)

if q == 's77':          # refluxo abdominojugular: a palma no abdome e o olho no pescoço
    p, d = paciente(NV), medico(NV); deita(p, 32, 0); membro(p, 'R', braco=(.75, -.30, -.72), antebraco=(1, .06, .10)); mao(p, 'R', (1, -.02, -.06), (0, .75, .65)); dedos(p, 'R', 16, (8, 8, 8, 0)); p.dobra('cabeca', ('z', 14)); e = np.radians(24)
    S = Palco(int(1100 * ESC), int(800 * ESC), G([-128, 0, 1052.]), G([1., 0, 0]), G([0, np.sin(e), np.cos(e)]), 1440); f = un((-.93, .37)); D = dir_(tuple(f))
    em_pe(d, (500, -400), tuple(f), lombar=12, torax=8, pescoco=0, cabeca=2); a, n = pele_perto(p, 'lombar', (-34, 0, 1086), (-.1, -1, 0)); print('a', a.round(), 'falta', toca(d, 'R', a, n, (-.8, .6, 0), (.3, .9, .1), folga=13, flex=6, abre=6)); braco_(d, 'L', D, (.12, .02, -1), (.05, -.30, -1))
    ele(S, p, ('calca',)); moveis(S, leito(p, 32)); dr(S, d, grosso=1.4, barra=640., **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0); on = lambda A: P.sobe(A[..., 2], 1010, 1040) * (np.abs(A[..., 0]) < 200); R_ = lambda o, *v: p.ponto(o, G(v, float))
    dentro(S, p, [(FIGADO, 'figado')], .62, onde=on, livre=lv); dentro(S, p, [(CORACAO, 'coracao'), (CORON, 'arteria')], .62, onde=on, livre=lv); cam = [R_('torax2', -25, -46, 1386.), R_('torax2', -31, -44, 1408.), R_('pescoco', -38, -38, 1434.), R_('pescoco', -43, -29, 1464.), R_('cabeca', -46, -20, 1494.)]
    dentro(S, p, [(['FJ3441', 'FJ3659', 'FJ2424', 'FJ3645', 'FJ3583'], 'veia_v'), ('caminho', 'veia_v', *tubo_var(cam, [9, 9.4, 9.6, 9.4, 8.4], n=160))], .96, onde=lambda A: P.sobe(A[..., 2], 1050, 1080), livre=lv); dentro(S, p, GR, .30, onde=on, livre=lv)
    cena.moldura(S.F, lados='bd', amp=.02); S.salva(q, reduz=1100); anota(q, mao=a, jug=R_('pescoco', -50, -20, 1450.), atrio=R_('torax', -30, -44, 1282.), cava=R_('torax', -16, -36, 1190.), figado=R_('torax', -90, -60, 1165.), topo=cam[-1], olho=d.junta('cabeca') + G([0, 0, 70]))

if q in ('s75a', 's75b', 's75c'):          # manobras que mudam o sopro
    from objetos import *
    from instrumentos import curva
    import trimesh
    P.CORES['borracha'] = ['#FFD9CF', '#F79C8B', '#E06F5D', '#A84A3C', '#6E2C23']
    def peca_(a, n, u): c = a + n * 11; b_ = G([0, 0, -1.]); return peca_esteto(a, n) + [('esteto', curva([c, c + n * 34, c + n * 58 - u * 70 + b_ * 62, c + n * 40 - u * 240 + b_ * 88, c + n * 30 - u * 520 + b_ * 60, c - u * 900 + b_ * 30], 7.4))]
    p, d = paciente(NV), medico(NV); f = un((.35, -1)); D = dir_(tuple(f)); R = vira(tuple(f)); cz = {'s75a': 600, 's75b': 1057, 's75c': 670}[q]; S = cena_(560, 820, (40, 0, cz), 0, 5, 960)
    if q == 's75a':
        corpo_em(p, R); p.dobra('lombar', ('x', 26)); p.dobra('torax', ('x', 8)); p.dobra('pescoco', ('x', -10)); p.dobra('cabeca', ('x', -10))
        for l, s_ in (('L', 1), ('R', -1)): membro(p, l, coxa=R @ G([s_ * .36, -1, .58]), perna=R @ G([-s_ * .05, .70, -1]), pe=R @ G([s_ * .18, -1, -.24])); braco_(p, l, D, (s_ * .24, -.72, -.62), (s_ * .08, -1, .10), (s_ * .1, -1, -.25), (0, -.25, -1), flex=22)
        chao(p); leva_a(p, -20, 0, ref='torax')
    elif q == 's75b': corpo_em(p, R); [braco_(p, l, D, (s_ * .16, .02, -1), (s_ * .10, -.12, -1), (s_ * .05, -.10, -1), (-s_ * 1, -.1, 0), flex=18) for l, s_ in (('L', 1), ('R', -1))]; chao(p); leva_a(p, -20, 0, ref='torax')
    else:
        z = na_cadeira(p, (-20, 0), tuple(f), incl=2); [braco_(p, l, D, (s_ * .22, -.10, -1), (s_ * .10, -1, .12), (s_ * .02, -1, .16), (-s_ * 1, 0, 0), flex=(50, 72, 44), pol=(30, 34, 26, 0)) for l, s_ in (('L', 1), ('R', -1))]
    a, n = pele_perto(p, 'torax', (34, 0, 1246), (.05, -1, 0)); print('a', a.round(), n.round(2)); ante = un((.92, .36, .16))
    pousa(d, 'R', a + n * 15, n, (.8, 0, .6), ante, folga=15., flex=20, braco=ante)
    ele(S, p, ('calca',)); moveis(S, peca_(a, n, ante))
    if q == 's75c': bola = trimesh.creation.icosphere(4, 23.); moveis(S, [('borracha', (np.asarray(bola.vertices, float) + .5 * (p.junta(f'medio1.{l}') + p.junta(f'medio3.{l}')) , np.asarray(bola.faces))) for l in 'LR'] + cadeira(-20, 0, z, frente=(*f, 0)))
    so_antebraco(S, d, 'R', .0); S.pinta(luz=LZ_); chao_som(S, [p]); S.salva(q.replace('s', 'i'), reduz=560); anota(q.replace('s', 'i'), alvo=a)
