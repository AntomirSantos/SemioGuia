"""Rótulos das pranchas do tronco. Os textos são os já revisados do livro; os pontos vêm do modelo anatômico."""
from placa import *
import sys
MCL, EAX, ESC = 76, 138, 80
COSTELAS = {1: (-44.0, 1310.6), 2: (-58.0, 1282.6), 3: (-58.0, 1252.1), 4: (-58.0, 1217.6), 5: (-58.0, 1181.7), 6: (-58.0, 1150.5), 7: (-58.0, 1121.9)}
def ausculta():
    p = Placa(680, 342, 'ausculta-cardiaca-1'); g = p.prancha('insp-frente', 0, 0, 398, corte=(.0, .01, 1, .985)); a, b = g((MCL, 0, 1374)), g((MCL, 0, 1163))
    p.traco([a, (b[0], b[1] - 12)], CREME, 3.4, alfa=.75); p.traco([a, (b[0], b[1] - 12)], PET, 1.5, '5 4'); p.traco([a, (a[0] + 22, a[1] - 13)], PET, .9); p.texto(a[0] + 26, a[1] - 13, 'linha hemiclavicular', 12.4, PET, 700)
    for n, (x, z) in COSTELAS.items(): q = g((x, 0, z)); p.texto(q[0], q[1] + 3.6, f'{n}ª', 10.4, NAN, 800, 'middle')
    for i, (x, z, t, ls) in enumerate(((-26, 1263, 'Aórtico', ('2º espaço intercostal,', 'à direita do esterno')), (26, 1263, 'Pulmonar', ('2º espaço intercostal,', 'à esquerda do esterno')), (30, 1229, 'Aórtico acessório', ('3º a 4º espaço intercostal,', 'à esquerda do esterno')), (15, 1180, 'Tricúspide', ('base do apêndice xifoide,', 'à esquerda')), (MCL, 1163, 'Mitral', ('5º espaço intercostal,', 'em cima do ictus')))):
        y = 30 + 66 * i; p.cheio(g((x, 0, z)), i + 1, 11.4, PET); p.cheio((432, y - 5), i + 1, 11, PET); p.texto(450, y, t, 14.8, PET, 900); p.linhas(450, y + 18, ls, 12.8)
    p.salva()
def precordio():
    p = Placa(680, 378, 'inspecao-e-palpacao-do-precordio-1')
    for i, (n, t, cor, ls, alvo) in enumerate((('precordio-a', 'Coração normal', VERDE, ('Ictus na linha,', 'no 5º espaço'), (76, -200, 1163)), ('precordio-b', 'Ventrículo esquerdo dilatado', COR, ('Ictus desceu e', 'saiu da linha'), (106, -190, 1139)))):
        x = 0 if i == 0 else 346; p.titulo(x, 14, 334, t, cor); g = p.prancha(n, x, 28, 334, corte=(.02, .075, .98, .905)); a, b = g((MCL, 0, 1372)), g((MCL, 0, 1066)); p.traco([a, b], CREME, 3.4, alfa=.75); p.traco([a, b], PET, 1.5, '5 4'); q = g(alvo); p.disco(q, '', 10.5, cor, .55); p.livre(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="4.4" fill="{cor}"/>'); y = 344; ly = 339
        p.texto(x + 2, 358, 'linha hemiclavicular', 12.4, PET, 700); w = largura('linha hemiclavicular', 12.4, 700); p.traco([(x + w + 8, 354), (b[0], b[1] + 2)], PET, .9)
        p.texto(x + 332, 356, ls[0], 13.2, cor, 900, 'end'); p.texto(x + 332, 371, '~' + ls[1], 13.2, cor, 900, 'end'); p.traco([(x + 332 - largura(ls[0], 13.2, 900) / 2, 343), (q[0] + 3, q[1] + 11)], CREME, 3.2, alfa=.8); p.traco([(x + 332 - largura(ls[0], 13.2, 900) / 2, 343), (q[0] + 3, q[1] + 11)], cor, 1.3)
    p.salva()
def inspecao():
    p = Placa(680, 372, 'inspecao-do-torax-1'); p.titulo(0, 14, 334, 'Frente'); p.titulo(346, 14, 334, 'Costas'); c = (.0, .02, 1, .985)
    def linha(g, x, z0, z1, n): a, b = g((x, 0, z0)), g((x, 0, z1)); p.traco([a, b], CREME, 3.4, alfa=.8); p.traco([a, b], PET, 1.5, '5 4'); p.cheio((b[0], b[1] + 9), n, 9.4)
    g = p.prancha('insp-frente', 0, 28, 334, corte=c); linha(g, 0, 1368, 1052, 1); linha(g, -MCL, 1362, 1052, 2); linha(g, -EAX, 1290, 1052, 3)
    a = g((36, 0, 1362)); p.linhas(332, 40, ['Ápice: 3 cm', 'acima da', 'clavícula'], 12.6, COR, 800, 'end', halo=True); p.seta([(258, 48), (a[0] + 3, a[1] - 3)], COR, 1.7)
    a = g((MCL + 6, 0, 1147)); p.texto(332, 231, '6ª costela', 12.6, COR, 800, 'end', halo=True); p.seta([(290, 213), (a[0] + 4, a[1] + 4)], COR, 1.7)
    g = p.prancha('insp-costas', 346, 28, 334, corte=c); linha(g, 0, 1384, 1040, 4); linha(g, ESC + 14, 1352, 1040, 5)
    a, b = g((-14, 0, 1118)), g((-112, 0, 1118)); p.traco([a, b], CREME, 4.6, alfa=.8); p.traco([a, b], COR, 2.4); p.texto(678, a[1] + 4, '10ª torácica', 12.6, COR, 800, 'end', halo=True); a, b = g((-14, 0, 1066)), g((-104, 0, 1066)); p.traco([a, b], CREME, 4.2, alfa=.8); p.traco([a, b], AZUL, 2, '5 4'); p.texto(678, a[1] + 4, 'na inspiração', 12.6, AZUL, 800, 'end', halo=True)
    y = 338
    for x, y, n, t in ((2, 336, 1, 'medioesternal'), (124, 336, 2, 'hemiclavicular'), (2, 359, 3, 'axilar anterior'), (348, 336, 4, 'vertebral'), (450, 336, 5, 'escapular')): p.cheio((x + 9.4, y - 4.4), n, 9.4); p.texto(x + 24, y, t, 13, PET, 800)
    p.salva()
def palpacao():
    p = Placa(680, 338, 'palpacao-do-torax-1'); g = p.prancha('palp-costas', 0, 0, 392, corte=(.02, .03, .98, .985)); P_ = [(54, 1334), (38, 1272), (60, 1166), (74, 1104)]; q = [(g((x, 0, z)), g((-x, 0, z))) for x, z in P_]
    for i, (a, b) in enumerate(q):
        if i < 3: c = q[i + 1][0]; p.seta([(b[0] - 9, b[1] + 8), (c[0] + 11, c[1] - 8)], CREME, 4.2, trac=None, cab=.1); p.seta([(b[0] - 9, b[1] + 8), (c[0] + 11, c[1] - 8)], PET, 1.7, trac='5 4', cab=7)
    for i, (a, b) in enumerate(q): p.seta([(a[0] + 11, a[1]), (b[0] - 11.5, b[1])], CREME, 5.4, cab=.1); p.seta([(a[0] + 11, a[1]), (b[0] - 11.5, b[1])], COR, 2.7); p.cheio(a, 2 * i + 1, 10.4, COR); p.cheio(b, 2 * i + 2, 10.4, PET)
    x = 416; p.seta([(x, 57), (x + 34, 57)], COR, 2.7); p.texto(x + 44, 62, 'primeiro, compare', 14.8, COR, 900); p.linhas(x, 81, ['1 com 2, 3 com 4: o mesmo ponto,', 'do outro lado, com a mesma força'], 12.8)
    p.seta([(x, 137), (x + 34, 137)], PET, 1.9, trac='5 4', cab=7.5); p.texto(x + 44, 142, 'depois, desça', 14.8, PET, 900); p.linhas(x, 161, ['do ápice para as bases,', 'um degrau de cada vez'], 12.8)
    p.texto(x, 222, 'A mesma escada', 14.8, PET, 900); p.linhas(x, 241, ['serve para o frêmito', 'toracovocal, a percussão', 'e a ausculta'], 12.8); p.salva()
def percussao():
    p = Placa(680, 392, 'percussao-do-torax-1'); g = p.prancha('percussao', 0, 0, 392, corte=(.02, .02, .98, .925))
    for (x, z), n, c in (((-72, 1262), 1, VERDE), ((74, 1292), 1, VERDE), ((46, 1206), 2, COR), ((-66, 1106), 3, '#6B3324'), ((66, 1092), 4, OCRE)): p.cheio(g((x, 0, z)), n, 12, c)
    p.texto(2, 388, 'direita do paciente', 12.4, CINZA, 700); p.texto(390, 388, 'esquerda', 12.4, CINZA, 700, 'end'); x = 416; y = 58
    for n, t, ls, c in ((1, 'Claro pulmonar', ('pulmão: dos dois lados,', 'até acima das clavículas'), VERDE), (2, 'Submaciço', ('coração: à esquerda,', 'da 4ª à 6ª costela'), COR), (3, 'Maciço', ('fígado: à direita,', 'do 5º ou 6º espaço para baixo'), '#6B3324'), (4, 'Timpânico', ('estômago: à esquerda,', 'no espaço de Traube'), OCRE)): p.item(x, y, n, t, ls, c, tl=12.8); y += 78
    p.salva()
def hepat():
    p = Placa(680, 372, 'percussao-do-abdome-1'); g = p.prancha('hepatimetria', 0, 0, 370, corte=(.02, .03, .98, .97)); a, b = g((-MCL, 0, 1246)), g((-MCL, 0, 986)); p.traco([a, b], CREME, 3.6, alfa=.8); p.traco([a, b], PET, 1.6, '5 4'); u, d = g((-MCL, 0, 1166)), g((-MCL, 0, 1047)); s = g((-176, 0, 1166))[0]
    for q in (u, d): p.traco([(s - 4, q[1]), (q[0] - 10, q[1])], PET, .9)
    p.seta([(s, u[1] + 1), (s, d[1] - 1)], PET, 2.4, duas=True)
    for q, c in ((u, '#FFC93C'), (d, '#FF6B5B')): p.livre(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="9" fill="{c}" stroke="#FFFFFF" stroke-width="2.2"/><circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="10.4" fill="none" stroke="{PET}" stroke-width="1.4"/>')
    x = 396; y = 58
    for t, ls, c, cc in (('Borda superior: percuta', ('desça até o som claro virar', 'maciço: 5º ou 6º espaço'), '#FFC93C', PET), ('Borda inferior: palpe', ('ela desce na inspiração', 'e encontra a sua mão'), '#FF6B5B', PET)):
        p.livre(f'<circle cx="{x + 9}" cy="{y - 5}" r="8" fill="{c}" stroke="{PET}" stroke-width="1.4"/>'); p.texto(x + 26, y, t, 14.8, cc, 900); p.linhas(x + 26, y + 18, ls, 12.8); y += 88
    p.seta([(x + 9, y - 17), (x + 9, y + 9)], PET, 2.2, duas=True); p.texto(x + 26, y, 'Hepatimetria: a distância', 14.8, PET, 900); p.linhas(x + 26, y + 20, ['6 a 12 cm, na linha hemiclavicular', '4 a 8 cm, na linha medioesternal'], 13.2, PET, 800); p.texto(x + 26, y + 56, 'É estimativa, e não prova.', 12.8, CINZA, 600); p.salva()
def agudo():
    p = Placa(680, 386, 'abdome-agudo-e-sinais-peritoneais-1'); g = p.prancha('agudo', 0, 0, 392, corte=(.03, .01, .97, .945)); U, E, D = (0, 0, 962), (129.3, 0, 895), (-129.8, 0, 895.8); m = (-129.8 + 43.3, 0, 895.8 + 22.1); r = (86.5, 0, 918); u, e, d, mb, rv = g(U), g(E), g(D), g(m), g(r); mu = g((-57, 0, 1064))
    p.traco([d, u], CREME, 4.2, alfa=.85); p.traco([d, u], PET, 1.8, '6 4'); p.seta([(rv[0] - 5, rv[1] + 13), ((mb[0] + rv[0]) / 2, mb[1] + 78), (mb[0] + 9, mb[1] + 13)], CREME, 6, True, cab=.1); p.seta([(rv[0] - 5, rv[1] + 13), ((mb[0] + rv[0]) / 2, mb[1] + 78), (mb[0] + 9, mb[1] + 13)], COR, 2.8, True)
    for q in (d, e): p.livre(f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="5.6" fill="#FFFFFF" stroke="{PET}" stroke-width="2.4"/>')
    p.livre(f'<ellipse cx="{u[0]:.1f}" cy="{u[1]:.1f}" rx="5.4" ry="6.6" fill="#B9835F" stroke="#7A4B30" stroke-width="1.3"/><ellipse cx="{u[0]:.1f}" cy="{u[1] + 1:.1f}" rx="2.4" ry="3.2" fill="#6B3F28"/>'); p.texto(u[0] + 11, u[1] + 4, 'umbigo', 12.8, PET, 800, halo=True)
    p.cheio(mu, 1, 11.4, VERDE); p.cheio(mb, 2, 11.4, COR); p.cheio(rv, 3, 11.4, AZUL); p.texto((mb[0] + rv[0]) / 2, 383, 'a dor responde do outro lado', 13, COR, 800, 'middle'); x = 414; y = 40
    for n, t, o, ls, c in ((1, 'Murphy', 'vesícula biliar', ('aperte sob o rebordo costal:', 'ao inspirar, ele para no meio'), VERDE), (2, 'McBurney', 'apêndice', ('um terço da linha, do lado', 'da espinha ilíaca'), COR), (3, 'Rovsing', 'apêndice', ('aperte a fossa ilíaca esquerda:', 'dói na direita'), AZUL)): p.item(x, y, n, t, ls, c, tl=12.8); p.texto(678, y, o, 13, c, 800, 'end'); y += 84
    p.livre(f'<circle cx="{x + 10}" cy="{y - 5}" r="6.4" fill="#FFFFFF" stroke="{PET}" stroke-width="2.4"/>'); p.texto(x + 27, y, 'Espinha ilíaca anterossuperior', 14.2, PET, 900); p.linhas(x + 27, y + 17, ['é a ponta do osso da bacia: a', 'linha vai dela até o umbigo'], 12.8); p.salva()
def nove():
    p = Placa(680, 420, 'inspecao-e-ausculta-do-abdome-1'); w = 400; X = 140; g = p.prancha('abdome9', X, 10, w, corte=(.06, .02, .94, .985)); T = 1150; B = 822; HS, HI = 1036, 926
    for l in (((-MCL, 0, T), (-MCL, 0, B)), ((MCL, 0, T), (MCL, 0, B)), ((-168, 0, HS), (168, 0, HS)), ((-172, 0, HI), (172, 0, HI))): a, b = g(l[0]), g(l[1]); p.traco([a, b], CREME, 5, alfa=.8); p.traco([a, b], PET, 2, '7 4.5')
    L = 116; zs = (1092, 984, 872); C = {}
    for i, z in enumerate(zs):
        for j, x in enumerate((-L, 0, L)): q = g((x, 0, z)); C[i * 3 + j + 1] = q
    esq = {1: ('Hipocôndrio direito', ('fígado', 'e vesícula')), 4: ('Flanco direito', ('cólon ascendente', 'e rim')), 7: ('Fossa ilíaca direita', ('ceco e apêndice',))}; dir_ = {3: ('Hipocôndrio esquerdo', ('baço e fundo', 'do estômago')), 6: ('Flanco esquerdo', ('cólon descendente', 'e rim')), 9: ('Fossa ilíaca esquerda', ('sigmoide',))}
    for d, xt, an in ((esq, 132, 'end'), (dir_, 548, 'start')):
        for n, (t, ls) in d.items():
            q = C[n]; a, b = t.rsplit(' ', 1); y = q[1] - 14; p.texto(xt, y, a, 14.4, PET, 900, an); p.texto(xt, y + 16, '~' + b, 14.4, PET, 900, an); p.linhas(xt, y + 33, ls, 12.6, ancora=an); s = 5 if an == 'end' else -5; p.traco([(xt + s, y + 6), (q[0] - (12 if an == 'end' else -12), q[1])], PET, .9)
    for n, t in ((2, 'epigástrio'), (5, 'mesogástrio'), (8, 'hipogástrio')): p.texto(C[n][0], C[n][1] + 27, t, 13.4, PET, 900, 'middle', halo=True)
    for n, q in C.items(): p.cheio(q, n, 12)
    p.texto(2, 14, 'direita do paciente', 12.4, CINZA, 700); p.texto(678, 14, 'esquerda', 12.4, CINZA, 700, 'end'); p.salva()
F_ = dict(precordio=precordio, inspecao=inspecao, palpacao=palpacao, percussao=percussao, hepat=hepat, agudo=agudo, nove=nove, ausculta=ausculta)
for n in (sys.argv[1:] or F_): F_[n]()
