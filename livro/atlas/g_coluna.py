"""Coluna: curvas de perfil (com fio de prumo) e inclinação para a frente (gibosidade do lado convexo)."""
from elenco import *
import cena, pe, coluna as CO
from pessoa import rot
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); p = paciente(NV); cam = lambda r: [(k, v, f) for g, k, v, f in r]
if q == 'perfil':
    W, H = 640, 900; larg = 650.; de_pe(p, .10)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .10, -.34, -1), antebraco=(s * .02, -.62, -1)); mao(p, l, (0, -.5, -1), (-s * .9, .3, .1)); dedos(p, l, 16, (8, 8, 8, 0))
    S = cena_(W, H, (0., -60., 1284.), -90, 0, larg); ele(S, p, ('short',), oculos=False); S.pinta(luz=LZ_, amostras=16); r = CO.pecas(p)
else:
    W, H = 900, 760; larg = 760.; EL = float(os.environ.get('EL', 16)); v = p.v0.astype(np.float64); zz, yy = CO._linha(p.a0, p.sexo)
    def torce(v):
        v = np.asarray(v, float); z = v[:, 2]; g = lambda a, b, c, d: P.sobe(z, a, b) * (1 - P.sobe(z, c, d)); t = np.radians(-25. * g(1090, 1240, 1300, 1430) + 7. * g(930, 1010, 1050, 1130)); y0 = np.interp(np.clip(z, 780, 1500), zz, yy) - 62; b = 1 - P.sobe(np.abs(v[:, 0]), 185, 260) * (z > 1000); t = t * b; x, y = v[:, 0], v[:, 1] - y0; dx = -26. * g(1080, 1250, 1290, 1440) + 15. * g(920, 1010, 1050, 1120); return np.stack([x * np.cos(t) - y * np.sin(t) + dx * b, x * np.sin(t) + y * np.cos(t) + y0, z], 1)
    u = torce(v); a = p.a0; u[:, 1] += 32. * np.exp(-(((a[:, 0] + 82) / 52) ** 2 + ((a[:, 2] - 1272) / 92) ** 2)) * (a[:, 1] > 20); p.v0 = u.astype(np.float32)
    corpo_em(p, rot('x', 52) if False else rot((1, 0, 0), 58)); p.dobra('lombar', ('x', 16)); p.dobra('torax', ('x', 12)); p.dobra('torax2', ('x', 6)); p.dobra('pescoco', ('x', 14)); p.dobra('cabeca', ('x', 10))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(s * .05, -.02, -1), perna=(s * .02, .05, -1), pe=(s * .16, -1, -.42)); membro(p, l, braco=(-s * .20, -.06, -1), antebraco=(-s * .34, -.02, -1)); mao(p, l, (-s * .1, -.05, -1), (-s, .1, 0)); dedos(p, l, 8, (6, 6, 6, 0))
    chao(p); j = p.junta('torax2'); print('torax2', j.round(), 'pelve', p.junta('pelve').round()); b_ = p.junta('pelve'); S = cena_(W, H, (0., float(b_[1]), float(b_[2]) + 51), 180, EL, larg); ele(S, p, ('short',), oculos=False, mais=pe.tinge('#D9604F', .50, lambda A: np.exp(-(((A[..., 0] + 84) / 60) ** 2 + ((A[..., 2] - 1285) / 100) ** 2) ** 1.4) * (A[..., 1] > 15))); S.pinta(luz=LZ_, amostras=16); r = [x for x in CO.pecas(p, torce, sacro=False) if x[0] != 'n_azul' and not (x[0] == 'cartilagem' and not 915 < cena.malha(x[1])[0][:, 2].mean() < 1365)]
lv, A = pe.livre_de(S); g = {k: c for c, k, _, _ in r}; pe.por_dentro(S, cam(r), cor=lambda n: g[n], alfa=.86 if q == 'perfil' else .50, livre=lv, linha=.7)
cena.moldura(S.F, lados='b', amp=.035); S.salva('coluna-' + q, reduz=int(W * ESC)); c = {k: v.mean(0) for _, k, v, _ in r}
sil = lambda x0, x1: [float(np.nonzero(np.isfinite(S.Z[:, int(f * S.W)]))[0].min() / S.H) for f in np.linspace(x0, x1, 9)]; print('alto esq', min(sil(.28, .42)), 'alto dir', min(sil(.55, .72))); json.dump(dict(esq=min(sil(.28, .42)), dir=min(sil(.55, .72))), open(PL + '/coluna-sil.json', 'w')) if q != 'perfil' else None
anota('coluna-' + q, **{n: c[k] for n, k in (('cerv', 'FJ3164'), ('tora', 'FJ3173'), ('lomb', 'FJ3162'), ('sacro', 'FJ3393')) if k in c}, orelha=p.ponto('cabeca', G([-80., 0, 1560])), corcova=pe.na_pele(p, -85, 1275, y=-1), outro=pe.na_pele(p, 85, 1275, y=-1), quadril=p.junta('coxa.R'), ombro=p.junta('braco.R'))
