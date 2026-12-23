"""Teste de elevação: pernas erguidas (uma empalidece) e pendentes (a mesma fica vermelho-escura)."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 860, 780; p = paciente(NV); pe.esculpe(p); PER = lambda z0, z1: (lambda A: (A[..., 0] < 0) * (1 - P.sobe(A[..., 2], z0, z1)))
if q == 'erguida':
    deitado(p, abre=.20); [dedos(p, l, 9, (6, 6, 6, 0)) for l in 'LR']; membro(p, 'R', coxa=(.0, -.10, 1), perna=(.02, -.03, 1), pe=(-.34, -.10, 1)); membro(p, 'L', coxa=(.13, .06, 1), perna=(.15, .05, 1), pe=(-.22, .12, 1)); [p.dobra(o, ('x', a)) for o, a in (('pescoco', 6), ('cabeca', 4))]
    apoia(p, 0, 0, 0); v, _ = p.pele(); x0, x1 = float(v[:, 0].min()), float(v[:, 0].max()); print(v.min(0).round(), v.max(0).round()); e = np.radians(13); larg = 1600.; S = Palco(int(W * ESC), int(H * ESC), (float(p.junta('coxa.R')[0]) - 100, 0., 470.), (1, 0, 0), (0, np.sin(e), np.cos(e)), larg, 5); mm = larg / W
    ele(S, p, ('camiseta', 'short'), oculos=False, mais=pe.junta(pe.detalhes(p, mm), pe.tinge('#EEE6E2', .92, PER(330, 620)), lambda C, T, A, sk: C + (1 - C) * (.46 * PER(300, 600)(A) * sk)[..., None])); moveis(S, maca(x0 - 40, float(p.junta('coxa.R')[0]) + 640, -3, larg=640, gros=84) + travesseiro(x0 + 60, -3, 20, tam=(300, 430, 74)))
else:
    p.dobra('pescoco', ('x', 8)); p.dobra('cabeca', ('x', 8))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(s * .15, -1, -.03), perna=(s * .03, -.06, -1), pe=(s * .16, -1, -.62)); membro(p, l, braco=(s * .20, -.26, -1), antebraco=(-s * .12, -1, -.46)); mao(p, l, (-s * .02, -1, -.22), (0, -.1, -1)); dedos(p, l, 12, (6, 6, 6, 0))
    z = p.junta('coxa.L')[2] - 92; larg = 1610.; S = cena_(W, H, (-10, -120, z + 172), -58, 9, larg); mm = larg / W
    ele(S, p, ('camiseta', 'short'), mais=pe.junta(pe.detalhes(p, mm), pe.tinge('#C9544A', .74, PER(120, 520)), pe.tinge('#96383A', .30, PER(20, 260)))); moveis(S, maca(-420, 420, float(z), larg=640, y=235, gros=96, chao_=float(z) - 760))
S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.035) if q != 'erguida' else None; S.salva('elev-' + q, reduz=int(W * ESC)); anota('elev-' + q, quadril=p.junta('coxa.R'), joe=p.junta('perna.R'), tor=p.junta('pe.R'), ponta=p.junta('artelhos.R', True), torL=p.junta('pe.L'), pontaL=p.junta('artelhos.L', True), cab=p.junta('cabeca', True))
