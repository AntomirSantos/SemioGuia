"""Marchas anormais: ceifante, parkinsoniana, escarvante e anserina."""
from elenco import *
import cena, cv2
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 560, 760
def sombra(S, pts, rx=95, ry=17, forca=.34):
    """sombra macia no chão, embaixo de cada ponto de apoio"""
    m = np.zeros((S.H, S.W), np.float32)
    for q in pts: u = S.vi.pixel(G([q[0], q[1], 0.])[None])[0]; m = np.maximum(m, np.exp(-(((np.arange(S.W)[None] - u[0]) * S.vi.mm / rx) ** 2 + ((np.arange(S.H)[:, None] - u[1]) * S.vi.mm / ry) ** 2)))
    v = (S.Z < -1e8) if S.Z.min() < -1e8 else ~np.isfinite(S.Z); a = (forca * m * v * (1 - .25 * P.ruido(S.H, S.W, 30 * S.e, 9)))[..., None]; S.F.img = S.F.img * (1 - a) + P.hexa('#6B5A48') * a
if qual == 'ceifante':
    p = paciente(NV); de_pe(p, .16); p.dobra('lombar', ('y', 5)); p.dobra('torax', ('y', 3)); p.dobra('pescoco', ('y', -6))
    membro(p, 'L', coxa=(-.03, -.02, -1), perna=(.0, .05, -1), pe=(.18, -1, -.42)); membro(p, 'R', coxa=(-.33, -.16, -1), perna=(-.36, -.14, -1), pe=(.05, -.86, -.95))
    membro(p, 'R', braco=(-.12, .06, -1), antebraco=(.62, -.72, .12)); mao(p, 'R', (.62, -.45, -.50), (.18, .75, -.55)); dedos(p, 'R', {'indicador': (72, 82, 40), 'medio': (76, 86, 42), 'anelar': (78, 88, 44), 'minimo': (80, 90, 44)}, (30, 26, 24, 0)); solto(p, 'L', .20); chao(p)
    S = cena_(W, H, (-40, -60, 850), -14, 4, 1310); ele(S, p, ('camiseta', 'calca'), oculos=True)
elif qual == 'parkinson':
    p = paciente(NV); de_pe(p, .12); p.dobra('lombar', ('x', 20)); p.dobra('torax', ('x', 12)); p.dobra('torax2', ('x', 8)); p.dobra('pescoco', ('x', 14)); p.dobra('cabeca', ('x', -20))
    for l, s, f in (('L', 1, -.10), ('R', -1, .06)): membro(p, l, coxa=(-s * .02, -.34 + f, -1), perna=(s * .01, .36 + f, -1), pe=(s * .10, -1, -.40)); membro(p, l, braco=(s * .12, .10, -1), antebraco=(-s * .16, -1, -.12)); mao(p, l, (-s * .25, -.85, -.42), (-s * .62, .15, -.78)); dedos(p, l, {'indicador': (42, 30, 14), 'medio': (44, 34, 16), 'anelar': (46, 38, 18), 'minimo': (48, 40, 18)}, (24, 20, 14, 0))
    chao(p); S = cena_(W, H, (0, -140, 800), -78, 4, 1310); ele(S, p, ('camiseta', 'calca'), oculos=True)
elif qual == 'escarvante':
    p = mulher(NV); de_pe(p, .14); membro(p, 'L', coxa=(-.02, .10, -1), perna=(.01, .16, -1), pe=(.12, -1, -.40)); membro(p, 'R', coxa=(-.04, -1, -.30), perna=(.02, .10, -1), pe=(-.04, -.42, -1))
    membro(p, 'L', braco=(.10, -.30, -1), antebraco=(.02, -.62, -1)); membro(p, 'R', braco=(-.12, .30, -1), antebraco=(-.10, .05, -1)); [mao(p, l, (0, -.25 if l == 'R' else -.75, -1), (-s * .92, .30, 0)) for l, s in (('L', 1), ('R', -1))]; chao(p)
    S = cena_(W, H, (0, -170, 815), -72, 4, 1290); ela(S, p, ('regata', 'legging'))
else:
    p = mulher(NV); de_pe(p, .20); t = -10; p.dobra('pelve', ('y', t)); p.dobra('lombar', ('y', -t + 7)); p.dobra('torax', ('y', 6)); p.dobra('pescoco', ('y', -8))
    membro(p, 'L', coxa=(-.13, -.02, -1), perna=(-.10, .06, -1), pe=(.18, -1, -.42)); solto(p, 'L', .16); solto(p, 'R', .24); membro(p, 'R', coxa=(-.02, -.30, -1), perna=(-.02, .98, -1), pe=(-.12, -.30, -1)); chao(p)
    S = cena_(W, H, (0, -20, 822), 180, 4, 1290); ela(S, p, ('regata', 'legging'))
v, _ = p.pele(); print('x', v.min(0).round(), v.max(0).round()); S.pinta(luz=LZ_, amostras=16); sombra(S, [(p.junta('pe.' + l) + p.junta('artelhos.' + l, True)) / 2 for l in 'LR' if p.junta('artelhos.' + l, True)[2] < 60]); S.salva('marcha-' + qual, reduz=int(W * ESC))
anota('marcha-' + qual, **{k: p.junta(b, f) for k, b, f in (('joeR', 'perna.R', False), ('joeL', 'perna.L', False), ('torR', 'pe.R', False), ('torL', 'pe.L', False), ('pontaR', 'artelhos.R', True), ('pontaL', 'artelhos.L', True), ('quaR', 'coxa.R', False), ('quaL', 'coxa.L', False), ('ombR', 'braco.R', False), ('ombL', 'braco.L', False))})
