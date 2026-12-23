"""O exame completo em oito paradas: o mesmo paciente e o mesmo médico, da porta até ficar de pé."""
from elenco import *
import cena, cv2
qual = int(sys.argv[1]); NV = int(os.environ.get('NV', 2)); W, H = 440, 440; Z0 = 800.; p, d = paciente(NV), medico(NV); calca = ('camiseta', 'calca')


def sentado(p, y=-210., incl=0., braco=True):
    """na beira da maca, pernas pendentes, olhando para -y"""
    if incl: p.dobra('lombar', ('x', incl * .55)); p.dobra('torax', ('x', incl * .35)); p.dobra('pescoco', ('x', -incl * .3))
    for l, s in (('L', 1), ('R', -1)):
        membro(p, l, coxa=(s * .14, -1, -.03), perna=(s * .02, -.05, -1), pe=(s * .16, -1, -.45))
        if braco: membro(p, l, braco=(s * .16, -.30 - incl * .006, -1), antebraco=(-s * .16, -1, -.42)); mao(p, l, (-s * .1, -1, -.25), (0, -.1, -1)); dedos(p, l, 12, (6, 6, 6, 0))
    q = p.junta('coxa.L')[2] - 92; p.base = (p.base[0], p.base[1] + G([0, y, Z0 - q])); p.T = None; return p


def pele_em(p, osso, r): return p.ponto(osso, G(r, float))


def maca_s(x0=-420, x1=420): return maca(x0, x1, Z0, larg=640, y=80, gros=96, chao_=0.) + [('madeira', bloco((0, -420, 262), (420, 260, 34), 8, n=6)), ('madeira', bloco((0, -540, 128), (420, 240, 34), 8, n=6))] + [('madeira', bloco((s * 196, -455, 126), (28, 300, 240), 6, n=5)) for s in (-1, 1)]


def deita(p, ang=0., vira_=0., bracos=True):
    """na maca, cabeça para -x; ang levanta o tronco, vira_ roda o corpo para a esquerda dele (graus)"""
    a, b = np.radians(ang), np.radians(vira_); up = G([-np.cos(a), 0, np.sin(a)]); l0, t0 = G([0, 1., 0]), G([-np.sin(a), 0, -np.cos(a)]); left = l0 * np.cos(b) + t0 * np.sin(b); back = np.cross(up, left); corpo_em(p, np.stack([left, back, up], 1)); return p


def poe(p, x):
    apoia(p, Z0); q = p.junta('coxa.L'); p.base = (p.base[0], p.base[1] + G([x - q[0], -q[1] + (60 if qual != 7 else 0), 0])); p.T = None; return p


def de_cima(larg, cx, cz, e=9.): e = np.radians(e); return Palco(int(W * ESC), int(H * ESC), (float(cx), 0., float(cz)), (-1, 0, 0), (0, -np.sin(e), np.cos(e)), larg, 7)


def chao_som(S, gente, mx, my):
    """sombra leve no chão, para os pés e a maca pousarem"""
    a = np.zeros((S.H, S.W), np.float32); r, u = G(S.cfg[1], float), G(S.cfg[2], float)
    def mancha(c, rx, ry, f): nonlocal a; q = np.stack(np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41)), -1).reshape(-1, 2); q = q[(q ** 2).sum(1) <= 1]; m = np.zeros((S.H, S.W), np.uint8); h = cv2.convexHull(np.round(S.vi.pixel(np.stack([c[0] + rx * q[:, 0], c[1] + ry * q[:, 1], np.zeros(len(q))], 1))).astype(np.int32)); cv2.fillPoly(m, [h], 255); a = np.maximum(a, f * P.borra(m.astype(np.float32) / 255, 16 / S.vi.mm))
    for g in gente:
        for l in 'LR': b = g.junta(f'pe.{l}'); c = g.junta(f'artelhos.{l}'); mancha(.5 * (b + c), 150, 150, .30)
    if mx: [mancha((x, my + s * 260), 60, 60, .22) for x in (mx[0] + 90, mx[1] - 90) for s in (-1, 1)]
    a = np.where(np.isfinite(S.Z), 0, a)[..., None]; S.F.img = S.F.img * (1 - a * (1 - P.hexa('#8C7A66')))


if qual == 1:
    S = cena_(W, H, (-40, -280, 1000), -30, 6, 2160); em_pe(p, (-60, 60), (.10, -1), passo=.16, cabeca=2, gira=-8); [membro(p, l, braco=vira((.1, -1)) @ G([s * .14, s * .20, -1]), antebraco=vira((.1, -1)) @ G([s * .08, s * .16 - .30, -1])) for l, s in (('L', 1), ('R', -1))]
    em_pe(d, (560, -480), (-.80, .55), cabeca=2); R = vira((-.80, .55)); membro(d, 'R', braco=R @ G([-.22, -.22, -1]), antebraco=R @ G([-.18, -1, .06])); mao(d, 'R', R @ G([-.18, -1, .05]), R @ G([.35, 0, 1])); dedos(d, 'R', 14, (6, 6, 6, 0))
    par = [('parede', bloco((s * 660, 420, 1080), (440, 90, 2160), 6, n=5)) for s in (-1, 1)] + [('madeira', bloco((s * 442, 415, 1050), (60, 120, 2100), 6, n=5)) for s in (-1, 1)] + [('madeira', bloco((0, 415, 2130), (944, 120, 70), 6, n=5))]; moveis(S, par); ele(S, p, calca); dr(S, d, grosso=1.4)
if qual == 2:
    S = cena_(W, H, (0, -330, 900), 62, 8, 2040); sentado(p); em_pe(d, (-190, -1010), (.10, 1), lombar=6, torax=6, pescoco=8, cabeca=8); membro(p, 'R', braco=(-.22, -.60, -1), antebraco=(-.10, -1, -.02)); mao(p, 'R', (-.05, -1, -.05), (.95, 0, .3)); dedos(p, 'R', 16, (8, 8, 8, 0)); w = p.junta('mao.R'); a = w + G([0, 30, 24]); print('falta', toca(d, 'R', a, (-.5, 0, .8), (.75, .55, 0), (-1, 0, -.6), folga=14, flex=34, ponta=False), toca(d, 'L', w + G([20, -40, -36]), (.1, 0, -1), (-.9, .4, 0), (1, 0, -.7), folga=14, flex=20)); ele(S, p, calca); moveis(S, maca_s()); dr(S, d, grosso=1.4)
if qual == 3:
    S = cena_(W, H, (0, -40, 900), 114, 8, 2040); sentado(p, incl=10); em_pe(d, (-540, 300), (.80, -.60), lombar=12, torax=8, pescoco=8, cabeca=10); a = pele_em(p, 'torax', (-40, 88, 1190)); b = pele_em(p, 'torax', (-40, 188, 1190)) - a; print('falta', toca(d, 'R', a + b / 5, b, (.5, 0, 1), (-1, .2, -.5), folga=14, flex=20)); ele(S, p, ('calca',)); moveis(S, maca_s(-260, 580) + esteto_ouvidos(d, a, b, (0, 0, -120), 1.35)); dr(S, d, esteto=False)
if qual == 4:
    S = cena_(W, H, (0, -330, 900), 62, 8, 2040); sentado(p, incl=34); em_pe(d, (-560, -850), (.62, .78), lombar=10, torax=8, pescoco=8, cabeca=12); a = pele_em(p, 'torax2', (26, -118, 1285)); b = pele_em(p, 'torax2', (26, -218, 1290)) - a; print('falta', toca(d, 'R', a + b / 5, b, (.7, .5, .4), (-1, 0, -.8), folga=14, flex=22)); ele(S, p, ('calca',)); moveis(S, maca_s() + esteto_ouvidos(d, a, b, (0, 0, -260), 1.35)); dr(S, d, esteto=False)
if qual in (5, 6, 7):
    ang = {5: 42, 6: 6, 7: 14}[qual]; deita(p, ang, {5: 0, 6: 0, 7: 46}[qual])
    if qual == 7: membro(p, 'L', coxa=(.86, .50, -.02), perna=(.80, -.55, -.03), pe=(.9, .3, .1)); membro(p, 'R', coxa=(.80, .62, .0), perna=(.86, -.40, -.32), pe=(.9, .3, -.2)); membro(p, 'L', braco=(-.62, .72, -.10), antebraco=(-.75, -.62, .12)); mao(p, 'L', (-.8, -.5, 0), (0, 0, 1)); membro(p, 'R', braco=(.95, .30, .35), antebraco=(.80, .55, -.45)); mao(p, 'R', (.9, .3, -.3), (0, -.5, -1)); dedos(p, 'R', 12, (6, 6, 6, 0))
    else:
        for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(1, s * .07, .02), perna=(1, s * .03, -.03), pe=(.42, s * .30, 1)); membro(p, l, braco=(1 if qual == 6 else .70, s * .22, -.05 if qual == 6 else -.72), antebraco=(1, s * .10, .02)); mao(p, l, (1, s * .05, -.05), (0, -s * .75, -.65)); dedos(p, l, 16, (8, 8, 8, 0))
    poe(p, 60.); v, _ = p.pele(); hx = p.ponto('cabeca', G([0, 30, 1560.])); S = de_cima(2040, -20 if qual != 5 else -10, 880)
    pec = maca(-930, 930, Z0 - 3, larg=640, y=0, gros=96, chao_=0.)
    if qual == 5: pec[0] = maca(float(p.junta('lombar')[0]), 930, Z0 - 3, larg=640, y=0, gros=96)[0]; o = p.ponto('pelve', G([0, 118, 900.])); t = p.ponto('cabeca', G([0, 95, 1700.])); u = (t - o) / np.linalg.norm(t - o); m = .5 * (o + t); nb = np.cross([0, 1., 0], u); nb *= -np.sign(nb[2]); pec += [('colchao', bloco(m + nb * 46, (float(np.linalg.norm(t - o)) + 60, 640, 90), 26, R=np.stack([u, G([0, 1., 0]), np.cross(u, [0, 1., 0])], 1), n=7))] + [('aco', cano([m + u * 120 + nb * 90 + G([0, s * 200, 0]), G([m[0] + 150, s * 200, Z0 - 112])], 13, n=8)) for s in (-1, 1)]
    else: pec += travesseiro(float(hx[0]) - 10, Z0 - 3, 40, tam=(330, 470, 130))
    cx = float(p.junta('torax2')[0]) + {5: 300, 6: 330, 7: 190}[qual]; em_pe(d, (cx, {5: -500, 6: -500, 7: -420}[qual]), ({5: -.45, 6: -.12, 7: -.12}[qual], 1), lombar={5: 14, 6: 18, 7: 24}[qual], torax=10, pescoco=6, cabeca={5: 6, 6: 14, 7: 4}[qual], gira={5: 12, 6: 0, 7: 0}[qual])
    if qual == 5: a = pele_em(p, 'pescoco', (-52, -40, 1420)); print('falta', toca(d, 'L', p.ponto('torax2', G([-150., -20, 1370])), (.0, -.3, 1), (-.5, .8, 0), (-1, 0, -.5), folga=14)); pe5 = t
    if qual == 6: a = p.ponto('lombar', G([-50., -110, 1040])); n = p.ponto('lombar', G([-50., -210, 1040])) - a; a = a + n * .0; print('falta', toca(d, 'R', a, n, (-.35, 1, 0), (1, -.3, .2), folga=20, flex=10), toca(d, 'L', a + n * .22 + G([-20, 6, 0]), n, (.15, 1, 0), (-1, -.3, .2), folga=20, flex=10))
    if qual == 7: a = p.ponto('torax', G([92., -98, 1225])); n = p.ponto('torax', G([130., -190, 1225])) - a; print('falta', toca(d, 'R', a + n * .18, n, (-.5, .8, -.4), (1, -.2, .5), folga=14, flex=22)); pec += esteto_ouvidos(d, a, n, (0, 0, 60), 1.35)
    ele(S, p, ('calca',)); moveis(S, pec); dr(S, d, esteto=qual != 7, grosso=1.4, barra=640.)
if qual == 8:
    S = cena_(W, H, (230, 0, 880), 24, 6, 2000); em_pe(p, (0, 0), (0, -1), abre=.0); [membro(p, l, coxa=(-s * .055, -.02, -1), perna=(-s * .02, .055, -1)) for l, s in (('L', 1), ('R', -1))]; em_pe(d, (560, 130), (-1, -.12), cabeca=4); print('falta', toca(d, 'R', p.ponto('torax', G([60., 95, 1210])) + G([40, 90, 0]), (.2, 1, 0), (-1, 0, .15), (.3, .6, -1), folga=20, flex=10), toca(d, 'L', p.ponto('torax', G([60., -130, 1180])) + G([60, -110, 0]), (.2, -1, 0), (-1, 0, .15), (.3, -.6, -1), folga=20, flex=10)); ele(S, p, ('short',)); dr(S, d, grosso=1.4)
moveis(S, sapatos(d)); S.pinta(luz=LZ_, amostras=16); chao_som(S, [d] + ([p] if qual in (1, 8) else []), None if qual in (1, 8) else {2: (-420, 420), 4: (-420, 420), 3: (-260, 580)}.get(qual, (-930, 930)), 80 if qual < 5 else 0)
if qual == 1: cena.moldura(S.F, lados='ce', amp=.03)
S.salva(f'exame-{qual}', reduz=W); anota(f'exame-{qual}', cab=p.junta('cabeca', True), torax=p.junta('torax2'), med=d.junta('cabeca', True), **({'pe5': t, 'dob5': o} if qual == 5 else {}))
