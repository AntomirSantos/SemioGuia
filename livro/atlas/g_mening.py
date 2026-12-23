"""Sinais meníngeos: Brudzinski (dobra o pescoço, as pernas dobram) e Kernig (coxa a 90 graus, o joelho não estica)."""
from elenco import *
import cena
from gente import cano
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 900, (470 if qual == 'brudzinski' else 640); p = mulher(NV); deitado(p, abre=.20); [dedos(p, l, 9, (6, 6, 6, 0), abre=3 if l == 'R' else 1) for l in 'LR']
if qual == 'brudzinski':
    p.dobra('torax2', ('x', 7)); p.dobra('pescoco', ('x', 26)); p.dobra('cabeca', ('x', 16)); membro(p, 'L', coxa=(.62, .07, .78), perna=(.50, .02, -.86), pe=(1, .06, .06)); membro(p, 'R', coxa=(.50, -.07, .86), perna=(.42, -.02, -.90), pe=(1, -.06, .06)); LD = 'R'
else: membro(p, 'R', coxa=(.02, -.04, 1), perna=(.74, -.02, .67), pe=(-.42, -.04, .90)); LD = 'R'
apoia(p, 0, 0, 0); v, _ = p.pele(); x0, x1 = float(v[:, 0].min()), float(v[:, 0].max()); print('x', x0, x1, 'z', v[:, 2].max()); e = np.radians(9); T = 1640
S = Palco(W, H, (-30. if qual == 'brudzinski' else 40., 0, 300. if qual == 'brudzinski' else 440.), (1, 0, 0), (0, np.sin(e), np.cos(e)), 1700 if qual == 'brudzinski' else 1800, 5)
ela(S, p, ('regata', 'legging')); moveis(S, maca(x0 - 40, x1 + 40, -3, larg=640, gros=84, chao_=-560)); d = medico(NV); q = lambda o, x, y, z: p.ponto(o, G([x, y, z], float))
if qual == 'brudzinski': a = q('cabeca', 0, 34, 1585); n = q('cabeca', 0, 34 + 80, 1585 + 45) - a; pousa(d, 'R', a, n, (.75, 0, .55), (1, .02, .18), folga=20, flex=16, braco=(1, .1, -.10))
else: a = q('perna.R', -122, 72, 128); n = q('perna.R', -122, 172, 122) - a; pousa(d, 'R', a, n, (-.2, 1, .15), (-.95, .20, .30), folga=20, braco=(-1, .08, -.16), flex={'indicador': (30, 28, 12), 'medio': (32, 30, 12), 'anelar': (34, 32, 14), 'minimo': (36, 34, 14)})
so_antebraco(S, d, 'R', -.45)
S.pinta(luz=LZ_, amostras=16)
s = -1
corda = [q('cabeca', 0, -5, 1490), q('pescoco', 0, -2, 1425), q('torax2', 0, 14, 1340), q('torax2', 0, 28, 1250), q('torax', 0, 24, 1150), q('lombar', 0, 4, 1040), q('pelve', 0, 26, 940), q('pelve', s * 45, 44, 870), q(f'coxa.{LD}', s * 92, 34, 770), q(f'coxa.{LD}', s * 96, 30, 640), q(f'perna.{LD}', s * 96, 26, 480), q(f'perna.{LD}', s * 100, 34, 380)]
c = cena.Camada(); c.junta('corda', *cano(G(corda), 8.5, n=160), 0); c.fecha(); Z, N, I = cena.mapas(S.vi, c); P.CORES['corda'] = ['#FFF3BF', '#FFDD6B', '#F2B61C', '#C98A06', '#7E5503']; cena.pinta(S.F, S.vi, Z, N, I, c.nomes, lambda n: 'corda', alfa=(.86 * (I >= 0)).astype(np.float32), hachura=.1, linha=.9)
cena.moldura(S.F, lados='b' if qual == 'kernig' else 'be', amp=.035)
if qual == 'kernig': b = S.F.img.copy(); cena.moldura(S.F, lados='d', amp=.035, folga=.075); h = int(S.H * .60); S.F.img[h:] = b[h:]; S.salva('mening-' + qual, reduz=int(W * ESC)); anota('mening-' + qual, cabeca=q('cabeca', 0, -60, 1560), joe=p.junta('perna.R'), qua=p.junta('coxa.R'), tor=p.junta('pe.R'), coxa=q('coxa.R', -95, 90, 680), mao=d.junta('mao.R'), nuca=corda[1])
