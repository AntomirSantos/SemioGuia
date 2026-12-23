"""Órgãos e mãos soltos para compor pranchas: coração (19), mão aberta na horizontal (19)."""
import sys, os
q = sys.argv[1]
if q == 'cor19':
    from tronco import *
    t = Tronco(420, 420, (14, -100, 1232), 172); t.coracao(vasos=False); t.fim(PL + '/cor19.png' if 'PL' in globals() else '../pl/cor19.png', 420)
if q == 'mao19':
    from poses import *
    p = paciente(3); mao_solta(p, 'L', (1, 0, 0), (0, -1, 0), (1, 0, 0)); dedos(p, 'L', 10, (4, 4, 4, 0), abre=5); c = p.junta('mao.L') + G([62, 0, 0]); S = cena_(520, 330, c, 0, 0, 290); ele(S, p, (), so=so_braco('L', .5)); S.pinta(luz=LZ_); cena.moldura(S.F, lados='e', amp=.05); anota('mao19', punho=p.junta('mao.L')); S.salva('mao19', reduz=520)
