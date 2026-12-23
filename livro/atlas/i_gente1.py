"""Cenas com pessoas do lote A. uso: i_gente1.py <nome>"""
from poses import *
q = sys.argv[1]; C2 = ('camiseta', 'calca')


def bloco_notas(c, u, n, tam=(150, 210, 8)):
    """bloco de papel: centro, direção do comprimento, normal"""
    n = G(n, float) / np.linalg.norm(n); u = G(u, float); u = u - (u @ n) * n; u /= np.linalg.norm(u); R = np.stack([np.cross(u, n), u, n], 1); return [('papel', bloco(G(c, float), tam, 3, R=R, n=4))]


if q == 'i5':
    S = cena_(1200, 800, (0, 0, 660), 0, 7, 2300); p, d = paciente(NV), medico(NV); fp, fd = (1, -.46), (-1, -.46); Dp, Dd = dir_(fp), dir_(fd)
    z = na_cadeira(p, (-660, 0), fp, incl=2, gira=4, cabeca=2); na_cadeira(d, (660, 0), fd, incl=13, pescoco=-4, cabeca=-3, gira=-4)
    braco_(p, 'R', Dp, (-.30, -.28, -1), (-.10, -1, .42), (.10, -1, .30), (.55, .1, 1), {'indicador': (14, 12, 6), 'medio': (20, 18, 9), 'anelar': (26, 26, 12), 'minimo': (30, 30, 14)}, (6, 6, 6, 0), abre=5); mao_na_coxa(p, 'L', Dp)
    jo = .5 * (d.junta('perna.L') + d.junta('perna.R')); qd = .5 * (d.junta('coxa.L') + d.junta('coxa.R')); co = .62 * jo + .38 * qd + G([0, 0, 92]); nb_ = Dd(.10, .20, 1); pec = bloco_notas(co, Dd(.0, -1, .1), nb_, (212, 285, 10))      # o bloco, em branco, pousado nas coxas
    toca(d, 'L', co + Dd(98, 96, 10), nb_, Dd(-.55, -.85, 0), Dd(.8, .4, -.5), folga=15, flex=20); toca(d, 'R', co + Dd(-24, 60, 26), nb_, Dd(.30, -1, .0), Dd(-.8, .4, -.4), folga=16, flex={'indicador': (30, 34, 10), 'medio': (38, 44, 20), 'anelar': (46, 50, 24), 'minimo': (50, 52, 26)}, polegar=(18, 16, 14, 0))
    m = d.junta('indicador3.R', True); pec += [('preto', cano([m + G([0, 0, -16]), m + Dd(-16, 40, 92)], 4.6, n=8))]
    ele(S, p, C2); dr(S, d, grosso=1.4, corte=915.); moveis(S, cadeira(-660, 0, z, frente=(*fp, 0)) + cadeira(660, 0, z, frente=(*fd, 0)) + pec + sapatos(d) + sapatos(p)); S.pinta(luz=LZ_); chao_som(S, [p, d], [(x + a, b, 60) for x in (-660, 660) for a in (-180, 180) for b in (-180, 180)]); S.salva('i5', reduz=1200); anota('i5', olho_p=p.junta('cabeca') + G([0, 0, 70]), olho_d=d.junta('cabeca') + G([0, 0, 70]), cab_p=p.junta('cabeca', True), cab_d=d.junta('cabeca', True))
if q == 'i6':
    S = cena_(1200, 800, (10, 0, 655), 0, 3, 2150); p, d = paciente(NV), medico(NV); fp, fd = (1, -.30), (.10, -1); Dp, Dd = dir_(fp), dir_(fd); z = na_cadeira(p, (-520, 40), fp, incl=10, pescoco=14, cabeca=20, gira=0); na_cadeira(d, (430, 170), fd, incl=6, pescoco=6, cabeca=8, gira=6)
    for l, s in (('L', 1), ('R', -1)): toca(p, l, .5 * (p.junta('perna.L') + p.junta('perna.R')) * .5 + .5 * p.junta('pelve') + Dp(s * 18, 0, 104 - s * 14), (0, 0, 1), Dp(-s * .9, -.55, 0), Dp(s * .8, .5, -.4), folga=10, flex=26)
    zt = z + 262; tx, ty = 470, -330; mesa = [('madeira', bloco((tx, ty, zt - 16), (640, 400, 32), 9, n=6))] + [('madeira', cano([(tx + a * 285, ty + b * 165, zt - 30), (tx + a * 285, ty + b * 165, 0)], 17, n=8)) for a in (-1, 1) for b in (-1, 1)]
    tel = [('preto', bloco((tx + 20, ty - 70, zt + 214), (430, 26, 262), 12, n=6)), ('preto', bloco((tx + 20, ty - 78, zt + 50), (56, 20, 110), 6, n=5)), ('preto', bloco((tx + 20, ty - 74, zt + 6), (190, 130, 12), 6, n=5)), ('papel', bloco((tx - 40, ty + 90, zt + 8), (330, 110, 14), 6, n=5))]
    for l, s in (('L', 1), ('R', -1)): toca(d, l, (tx - 40 + s * 70, ty + 96, zt + 22), (0, 0, 1), (-s * .15, -1, -.08), (s * .8, .5, -.5), folga=20, flex=26)
    ele(S, p, C2); dr(S, d, grosso=1.4, corte=915.); moveis(S, cadeira(-520, 40, z, frente=(*fp, 0)) + cadeira(430, 170, z, frente=(*fd, 0)) + mesa + tel + sapatos(d) + sapatos(p)); S.pinta(luz=LZ_); chao_som(S, [p, d], [(-520 + a, 40 + b, 60) for a in (-180, 180) for b in (-180, 180)] + [(tx + a * 285, ty + b * 165, 60) for a in (-1, 1) for b in (-1, 1)]); S.salva('i6', reduz=1200); anota('i6', cab_p=p.junta('cabeca', True), cab_d=d.junta('cabeca', True), tela=(tx + 20, ty - 70, zt + 214))
