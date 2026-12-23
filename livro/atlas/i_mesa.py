"""Objetos sobre a mesa: 3 (material do exame), 4 (abertura 1), 10 (o que o paciente toma), 11 (abertura 2). uso: i_mesa.py m3|m4|m10|m11"""
from poses import *
from objetos import *
from instrumentos import marca_manometro
q = sys.argv[1]; P.CORES['folha'] = ['#E6DDA8', '#C2B473', '#95874A', '#665B2F', '#3D361C']; P.CORES['mesa_clara'] = ['#FFFEFB', '#FDF9F2', '#F1E9DD', '#D6C8B7', '#B09E8A']; P.CORES['pano_cru'] = ['#FBF3E2', '#EBDCC0', '#CFBB96', '#9A8461', '#625239']


def mesa(S, c=(0, 0), r=900):
    v = G([[c[0] - r, c[1] - r, -.4], [c[0] + r, c[1] - r, -.4], [c[0] + r, c[1] + r, -.4], [c[0] - r, c[1] + r, -.4]], float); g = np.linspace(-1, 1, 30); X, Y = np.meshgrid(g * r + c[0], g * r + c[1], indexing='ij'); V = np.stack([X, Y, 0 * X - .4], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(29), np.arange(29), indexing='ij'); k = (i * 30 + j).ravel()
    S.objeto('mesa', [('mesa', V, np.vstack([np.stack([k, k + 30, k + 1], 1), np.stack([k + 1, k + 30, k + 31], 1)]))], None, 'mesa_clara', linha=0., hachura=.03, lapis=.02)


def esfuma(S, amp=.03): cena.moldura(S.F, lados='cbed', amp=amp)


if q == 'm3':
    S = cena_(1320, 1050, (0, 0, 0), 0, 66, 960); mesa(S); x = [-354, -118, 118, 354]; y = [262, 22, -218]; r = []; P3 = {}
    r += escala(esteto_enrolado((x[0] - 26, y[0] + 40, 0), 196, 62, 1.35), (x[0] - 26, y[0] + 40, 0), .72); a, g = aparelho_pa((x[1] - 26, y[0] + 34, 0), 0, .78); r += a; r += termometro((x[2], y[0], 0), (.42, 1, 0)); r += lanterna((x[3], y[0], 0), (.42, 1, 0))
    r += abaixador((x[0] - 16, y[1], 0), (.42, 1, 0)) + abaixador((x[0] + 18, y[1] - 6, 0), (.10, 1, 0)); r += fita_rolo((x[1] - 26, y[1] + 10, 0), (1, -.18, 0), 6, 16, 32, 100); r += martelo((x[2] - 8, y[1] - 8, 0), (.34, 1, 0)); r += diapasao((x[3] - 6, y[1] - 4, 0), (.34, 1, 0))
    r += otoscopio((x[0] - 14, y[2] - 12, 0), (.26, 1, 0), (1, -.26, 0)); r += oftalmoscopio((x[1] - 14, y[2] - 12, 0), (.26, 1, 0)); S.objeto('algodao', [(f'a{i}', *a_) for i, (_, a_) in enumerate(algodao((x[2], y[2], 0), 4))], None, 'algodao', linha=.35, lapis=.03, hachura=.08); r += escala(luva((x[3] - 22, y[2] - 12, 0), 176, 'R') + luva((x[3] + 40, y[2] - 6, 14), 188, 'L'), (x[3], y[2] - 10, 0), .84)
    moveis(S, r); S.pinta(luz=LZ_); marca_manometro(S, g, (0, 0, 1), (0, 1, 0), 30 * .78); esfuma(S, .02); anota('m3', **{f'c{i}{j}': G([x[j], y[i] - 98, 0.]) for i in range(3) for j in range(4)}); S.salva('m3', reduz=1320)
if q == 'm4':
    S = cena_(1000, 1000, (4, -2, 0), 0, 64, 530); mesa(S); r = caderno((-34, 20, 0), 9, 128, 190); r += caneta((60, -118, 22), (118, 32, 23), 'azul_c'); r += oculos_mesa((-150, -150, 0), -14, .92); r += esteto_enrolado((142, 150, 0), 200, 62, 1.25); moveis(S, r); S.pinta(luz=LZ_); esfuma(S); S.salva('m4', reduz=1000)
if q == 'm11':
    S = cena_(1000, 1000, (6, -14, 0), 0, 64, 600); mesa(S); a, g = aparelho_pa((-94, 66, 0), 6, 1.02); r = a + esteto_enrolado((142, 112, 0), 170, 70, 1.3); r += termometro((-170, -168, 0), (1, .42, 0)); r += fita_rolo((-14, -176, 0), (1, .10, 0), 6, 17, 34, 104); b, k = relogio((196, -150, 0), 24); r += b; moveis(S, r); S.pinta(luz=LZ_); marca_manometro(S, g, (0, 0, 1), rot((0, 0, 1), 6) @ G([0, 1., 0]), 30 * 1.02); esfuma(S); anota('m11', man=g, rel=k); S.salva('m11', reduz=1000)
if q == 'm10':
    S = cena_(1200, 800, (6, 22, 20), 0, 62, 900); mesa(S); r = []; a, b = (250, 170), 26.
    r += sacola((-40, 196, 0), 8, 150, 236, 30)
    r += caixa_rem((-222, 30, 0), (66, 122, 25), 16, 'cx1') + caixa_rem((-128, 22, 0), (58, 104, 22), -8, 'cx2') + caixa_rem((186, 128, 0), (62, 112, 24), 24, 'cx3'); r += cartela((-36, 6, 0), 12, 2, 5, (0, 1, 2, 5), 'comp1') + cartela((40, -8, 0), -16, 2, 5, (0, 1, 3), 'cx3'); r += conta_gotas((118, 24, 0)); r += bombinha((214, -70, 0), -20) + colirio((108, -84, 0), 62); v2, f2 = travesseiro_(50, 40, 20, 20); r += [('papel', bloco((252, 36, 3), (112, 88, 5), 2.4, R=rot((0, 0, 1), 18), n=5))] + folhas((250, 38, 6), 18, 4, 40)
    moveis(S, r); p = paciente(NV); pousa(p, 'R', (-190, -86, 6), (0, 0, 1), (.90, .42, 0), (1, .42, -.10), folga=19, flex=(-4, -6, 0), polegar=(-4, 0, 0, 0), abre=5, braco=(1, .15, -.2)); idoso(S, p, ('camiseta',), so=so_braco('R', .5)); d = medico(NV); pousa(d, 'L', (52, -168, 6), (0, 0, 1), (-.62, .78, 0), (-.86, .50, -.10), folga=19, flex=(-4, -6, 0), polegar=(-4, 0, 0, 0), abre=5, braco=(-.90, .20, -.25)); so_antebraco(S, d, 'L', .3); S.pinta(luz=LZ_); esfuma(S, .02); S.salva('m10', reduz=1200)
