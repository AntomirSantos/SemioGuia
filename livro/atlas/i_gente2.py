"""Cenas com pessoas do lote A (2, 8, 26, 31, 18, 21). uso: i_gente2.py <nome>"""
from poses import *
q = sys.argv[1]; C2 = ('camiseta', 'calca'); sm = lambda n, **k: anota(n, **k)

if q == 'i2a':     # inspeção: mãos quietas, só o olhar
    S = cena_(640, 640, (-60, -330, 890), 62, 6, 2020); p, d = mulher(NV), medico(NV); na_beira(p); f = (.12, 1); em_pe(d, (-60, -1080), f, lombar=3, torax=3, pescoco=5, cabeca=5); D = dir_(f)
    for l, s in (('L', 1), ('R', -1)): toca(d, l, d.junta('pelve') + D(s * 12, -150, 40), D(0, -1, 0), D(-s * .9, -.1, -.45), D(s * 1, .2, -.4), folga=18 + 16 * (l == 'L'), flex=26)
    ela(S, p, ('camiseta', 'legging')); moveis(S, maca_beira()); dr(S, d, grosso=1.4, barra=640.); moveis(S, sapatos(d)); S.pinta(luz=LZ_); chao_som(S, [d], [(x, 80 + s * 260, 60) for x in (-330, 330) for s in (-1, 1)]); S.salva('i2a', reduz=640); sm('i2a', olho=d.junta('cabeca') + G([0, 60, 72]), peito=p.junta('torax2') + G([0, -120, -40]))
if q == 'i2b':     # palpação: palma no abdome
    p, d = paciente(NV), medico(NV); deita(p, 8); S = lado_direito(640, 640, 1720, -110, 930, 14); em_pe(d, (240, -470), (-.10, 1), lombar=20, torax=12, pescoco=4, cabeca=12); a, n = pele_perto(p, 'lombar', (-30, 0, 1040), (0, -1, 0)); print('falta', toca(d, 'R', a, n, (-.35, 1, 0), (1, -.3, .2), folga=17, flex=8), toca(d, 'L', a + n * 22 + G([-20, 8, 0]), n, (.15, 1, 0), (-1, -.3, .2), folga=17, flex=10))
    ele(S, p, ('calca',)); moveis(S, leito(p, 8)); dr(S, d, grosso=1.4, barra=640.); S.pinta(luz=LZ_); S.salva('i2b', reduz=640)
def maos_percutem(a, n, f1, f2, ante1, ante2, ti=0.):
    """as duas mãos da percussão: a esquerda aberta com o dedo médio firme na pele, a direita com só o médio batendo. Devolve (d1, d2, alvo)"""
    d1, d2 = medico(NV), medico(NV); f1, f2 = G(f1, float), G(f2, float); n = G(n, float) / np.linalg.norm(n)
    pousa(d1, 'L', a, n, f1, ante1, folga=13., flex={'indicador': (-3, 5, 3), 'medio': (12, 2, 1), 'anelar': (-3, 5, 3), 'minimo': (-5, 6, 3)}, polegar=(-8, 4, 2, 0), abre=12); alvo = .45 * d1.junta('medio3.L') + .55 * d1.junta('medio3.L', True) + n * 9
    membro(d2, 'R', braco=(0, .2, -1), antebraco=ante2); lado = np.cross(n, f2); mao(d2, 'R', f2 - n * .16, -n - f2 * .16 + lado * ti); dedos(d2, 'R', {'indicador': (8, 40, 20), 'medio': (20, 48, 24), 'anelar': (52, 74, 34), 'minimo': (58, 78, 36)}, (10, 16, 12, 0), abre=3); d2.base = (d2.base[0], np.zeros(3)); d2.T = None; d2.base = (d2.base[0], alvo + n * 2 - d2.junta('medio3.R', True)); d2.T = None; return d1, d2, alvo


if q == 'i2z':     # o detalhe da percussão, para a lente: só um dedo encosta, o outro bate
    p = paciente(NV); deita(p, 4); a, n = pele_perto(p, 'lombar', (30, 0, 1075), (0, -1, 0)); f1, f2 = G([.60, .80, 0]), G([-.94, .32, 0]); d1, d2, al = maos_percutem(a, n, f1, f2, f1 * .8 + G([0, .25, -.34]), f2 * .9 + G([0, .2, -.10])); S = lado_direito(560, 560, 210, a[0] - 2, a[2] + 12, 18, a[1] + 40)
    ele(S, p, ('calca',)); so_antebraco(S, d1, 'L', .35); so_antebraco(S, d2, 'R', .35); S.pinta(luz=LZ_); S.salva('i2z', reduz=560); sm('i2z', dedo=d1.junta('medio3.L', True), bate=d2.junta('medio2.R'))
if q == 'i2c':     # percussão das costas, com as duas mãos
    S = cena_(640, 640, (-60, -20, 1010), 120, 8, 1720); p, d = paciente(NV), medico(NV); na_beira(p, incl=14); em_pe(d, (-360, 330), (.72, -.70), lombar=12, torax=8, pescoco=8, cabeca=12); D = dir_((.72, -.70)); a, n = pele_perto(p, 'torax', (30, 0, 1190), (0, 1, 0)); f1 = G([-.85, 0, .52]); f2 = G([.55, 0, .83])
    print('falta', toca(d, 'L', a, n, f1, (1, .3, -.7), folga=14, flex=6, abre=8)); al = d.junta('medio3.L') + n * 12; print(toca(d, 'R', al, n, f2 - n * .5, (-1, .3, -.6), folga=4, flex={'indicador': (6, 34, 18), 'medio': (24, 48, 24), 'anelar': (20, 44, 24), 'minimo': (18, 44, 24)}, ponta=True))
    ele(S, p, ('calca',)); moveis(S, maca_beira(x0=-196, x1=580, y=-25, larg=430, degrau=False)); dr(S, d, grosso=1.4, barra=640.); S.pinta(luz=LZ_); S.salva('i2c', reduz=640); sm('i2c', maos=al)
if q == 'i2d':     # ausculta: peça na pele das costas
    S = cena_(640, 640, (-60, -20, 1010), 120, 8, 1720); p, d = paciente(NV), medico(NV); na_beira(p, incl=10); em_pe(d, (-500, 330), (.80, -.60), lombar=12, torax=8, pescoco=8, cabeca=10); a, n = pele_perto(p, 'torax2', (-62, 0, 1262), (-.15, 1, 0)); print('falta', toca(d, 'R', a + n * 16, n, (.5, 0, 1), (-1, .2, -.5), folga=14, flex=20)); ele(S, p, ('calca',)); moveis(S, maca_beira(x0=-260, x1=580, degrau=False) + esteto_ouvidos(d, a, n, (0, 0, -120), 1.35)); dr(S, d, esteto=False, barra=640.); S.pinta(luz=LZ_); S.salva('i2d', reduz=640)

if q in ('i8a', 'i8b'):   # a escada
    DG, LG = 170., 290.; S = cena_(640, 800, (150, 0, 1050), -8, 5, 1880); p = mulher(NV); f = (1, 0.); D = dir_(f); corpo_em(p, vira(f)); nd = 5; x0 = -420
    esc = [('madeira', bloco((x0 + LG * i + LG / 2 + 400, 0, DG * (i + 1) - 18), (LG + 824 - (0 if i else 0) - LG * 0, 760, 36), 8, n=5)) for i in range(0)]
    esc = [('parede2', bloco((x0 + LG * i + 700 + 0, 0, DG * (i + .5)), (1400, 720, DG), 5, n=4)) for i in range(nd)]; cor_ = [('madeira', cano([(x0 + LG * i + LG * .5, 330, DG * (i + 1)), (x0 + LG * i + LG * .5, 330, DG * (i + 1) + 830)], 13, n=8)) for i in range(nd)]; cor_ += [('madeira', cano([(x0 + LG * .1, 330, DG * .6 + 850), (x0 + LG * (nd - .1), 330, DG * (nd - .1 + .5) + 850)], 24, n=10))]
    if q == 'i8a':
        tronco_(p, 6, 4, 0, -4); membro(p, 'L', coxa=D(.03, -.62, -.78), perna=D(0, .10, -1), pe=D(.10, -1, -.22)); membro(p, 'R', coxa=D(-.03, .16, -1), perna=D(0, .40, -1), pe=D(-.10, -1, -.55)); SO_ = {'indicador': (-4, 6, 4), 'medio': (0, 10, 6), 'anelar': (4, 14, 8), 'minimo': (8, 18, 10)}; braco_(p, 'R', D, (-.16, -.34, -1), (-.06, -.80, -.80), (0, -.86, -.72), (.9, 0, -.3), SO_, (2, 3, 5, 0), 3); braco_(p, 'L', D, (.12, .66, -1), (.05, .34, -1), (0, .20, -1), (-.9, .1, 0), SO_, (2, 3, 5, 0), 3); q_ = p.junta('artelhos.L'); p.base = (p.base[0], p.base[1] + G([x0 + LG * 2 + 120 - q_[0], -q_[1] + 40, DG * 3 + 22 - q_[2]])); p.T = None
    else:
        tronco_(p, 12, 10, 6, 10); mem = dict(coxa=D(.03, -.10, -1), perna=D(0, .10, -1), pe=D(.10, -1, -.32)); membro(p, 'L', **mem); membro(p, 'R', coxa=D(-.03, -.02, -1), perna=D(0, .06, -1), pe=D(-.10, -1, -.32)); q_ = p.junta('artelhos.L'); p.base = (p.base[0], p.base[1] + G([x0 + LG * 2 + 150 - q_[0], -q_[1] + 40, DG * 3 + 16 - q_[2]])); p.T = None
        a, n = pele_perto(p, 'torax2', (-10, 0, 1270), (0, -1, 0)); print('falta', toca(p, 'R', a + n * 6, n, D(1., -.12, .35), D(-1, .1, -.6), folga=15, flex=12), toca(p, 'L', G([p.junta('pelve')[0] + 190, 330, 0]) + G([0, 0, DG * .5 + 850 + (p.junta('pelve')[0] + 190 - x0) * DG / LG + 22]), (0, 0, 1), (.85, .1, .45), D(1, .3, -.5), folga=18, flex=34))
        from expressao import move
    ela(S, p, ('camiseta', 'legging')); moveis(S, esc); moveis(S, cor_); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.03); S.salva(q, reduz=640); sm(q, cab=p.junta('cabeca', True), peito=p.junta('torax2'))
if q == 'i8c':   # três travesseiros
    p = mulher(NV); z = 640.; deita(p, 40, z=z, x=140); S = cena_(900, 640, (-120, 0, 900), 0, 7, 1960); D = G([0, 0, 1.]); tr = []; o = p.ponto('pelve', G([0, 100, 940.])); t = p.ponto('cabeca', G([0, 95, 1600.])); u = (t - o) / np.linalg.norm(t - o)
    for l, s in (('L', 1), ('R', -1)): toca(p, l, p.ponto('lombar', G([s * 34, -118, 1040])), p.ponto('lombar', G([s * 34, -218, 1040])) - p.ponto('lombar', G([s * 34, -118, 1040])), (.25, -s * 1, -.2), (0, s * 1, -.5), folga=15 + 14 * (l == 'L'), flex=12)
    c = p.ponto('torax2', G([0, 100, 1290.])); from expressao import palpebra
    for i, (dx, dz, a, w) in enumerate(((60, 78, 6, 520), (-20, 190, 20, 470), (-70, 320, 34, 430))): r = rot((0, 1, 0), a); tr += [('travesseiro', (travesseiro(0, 0, 0, tam=(w, 620, 150))[0][1][0] @ r.T + G([c[0] + dx - 60, 0, z + dz - 40]), travesseiro(0, 0, 0, tam=(w, 620, 150))[0][1][1]))]
    [palpebra(p, l, fecha=1.) for l in 'LR']; ela(S, p, ('camiseta', 'legging')); moveis(S, maca(-930, 930, z - 3, larg=900, y=0, gros=190, pes=False) + [('madeira', bloco((0, 0, z - 250), (1900, 940, 120), 12, n=6)), ('madeira', bloco((-965, 0, 780), (50, 960, 760), 12, n=6))]); moveis(S, tr); S.pinta(luz=LZ_); cena.moldura(S.F, lados='bd', amp=.02); S.salva('i8c', reduz=900); sm('i8c', cab=p.junta('cabeca', True))
