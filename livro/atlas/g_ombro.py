"""Arco doloroso: o braço sobe pelo lado (corpo) e o detalhe do tendão do supraespinal preso entre a cabeça do úmero e o acrômio (zoom)."""
from elenco import *
import cena, pe
from pessoa import rot
q = sys.argv[1]; NV = int(os.environ.get('NV', 3))
if q == 'zoom':
    from gente import tubo
    P.CORES['tendao'] = ['#FFFFFF', '#F4EFE8', '#DDD5CB', '#AFA498', '#70665B']; W, H = 760, 760; larg = 128.; C = G([-162., -75.1, 1315.5]); TH, ROLA, DESCE = 52., 17., 8.; R = rot((0, 1, 0), TH); gira = lambda v: (np.asarray(v, float) - C) @ R.T + C - (0, 0, DESCE)
    hv, hf = cena.malha('FJ3368'); hv = gira(hv); mv, mf = cena.malha('FJ1506'); zt = lambda x: float(hv[(np.abs(hv[:, 0] - x) < 3) & (np.abs(hv[:, 1] + 70) < 9)][:, 2].max()); xs = [-146., -154., -162., -170., -177.]; pts = [G([-72., -22, 1324.]), G([-98., -40, 1331.5]), G([-122., -56, 1335.2]), G([-140., -65, 1336.2]), G([-151., -68, 1337.3]), G([-161., -69, zt(-161) + 2.5]), G([-170., -69, zt(-170) + 2.2]), G([-178., -69, zt(-178) + .8]), G([-184., -69, zt(-184) - 1.8])]; tv, tf = tubo(pts, [6., 7., 6., 4.6, 3.2, 2.4, 2.3, 2.3, 1.8], [10., 13., 13., 11., 10., 9.5, 9., 8., 6.], eixo=(-150., -2000.), n=120, lados=30); print('topo', [round(zt(x), 1) for x in xs])
    c_, s_ = np.cos(np.radians(ROLA)), np.sin(np.radians(ROLA)); r0, u0 = olha(-12, 5); S = Palco(int(W * ESC), int(H * ESC), (-160., -60., 1321.), r0 * c_ + u0 * s_, u0 * c_ - r0 * s_, larg, 3); S.objeto('osso', [('escapula', *cena.malha('FJ3384')), ('clavicula', *cena.malha('FJ3362')), ('umero', hv, hf)], None, 'osso', hachura=.14)
    def cor(C_, T, A): t = P.sobe(-A[..., 0], 116, 140)[..., None]; k = C_ * (1 - t) + P.paleta(T, 'tendao') * t; g = np.exp(-(((A[..., 0] + 158) / 11) ** 2)) * .80; return (k * (1 - np.nan_to_num(g)[..., None] * (1 - P.hexa('#E0483A')))).astype(np.float32)
    S.objeto('musculo', [('supra', tv, tf, tv.astype(np.float32))], None, 'musculo', corfun=cor, hachura=.16); S.pinta(luz=LZ_, amostras=16); S.salva('ombro-zoom', reduz=int(W * ESC)); anota('ombro-zoom', tendao=G([-158., -75., zt(-158) + 2.4]), acromio=G([-150., -62., 1346.]), cabeca=C + G([0, -21, -9.]), musculo=G([-112., -50, 1333.]))
else:
    W, H = 940, 900; larg = 1128.
    def pose(ang):
        p = mulher(NV); de_pe(p, .16); a = np.radians(ang); d = G([-np.sin(a), -.06, -np.cos(a)])
        if ang > 40: p.dobra('clav.R', ('y', float(np.clip((ang - 40) * .20, 0, 26))))
        membro(p, 'R', braco=d, antebraco=G([-np.sin(a), -.12, -np.cos(a)])); t = G([-np.sin(a), -.10, -np.cos(a)]); mao(p, 'R', t, G([np.cos(a) * .2, -1, -np.sin(a) * .2]) if ang > 60 else G([np.cos(a), -.2, -np.sin(a)])); dedos(p, 'R', {'indicador': (-10, -14, -7), 'medio': (-7, -12, -6), 'anelar': (-4, -10, -5), 'minimo': (0, -8, -4)}, (4, 2, 2, 0), abre=4); return p
    p = pose(85); S = cena_(W, H, (-268., 0., 1458.), 0, 2, larg); ela(S, p, ('regata', 'legging')); S.pinta(luz=LZ_, amostras=16); dono = np.isfinite(S.Z); pt = {}; om = p.junta('braco.R')
    # setor de dor, por trás do braço
    o = S.vi.pixel(om[None])[0]; yy, xx = np.mgrid[:S.H, :S.W]; dx, dy = xx - o[0], yy - o[1]; an = np.degrees(np.arctan2(-dx, dy)); r = np.hypot(dx, dy) * S.vi.mm; w = P.sobe(an, 69.6, 70.2) * (1 - P.sobe(an, 99.8, 100.4)) * P.sobe(r, 60, 90) * (1 - P.sobe(r, 556, 566)) * ~dono; k = (P.borra(w.astype(np.float32), .8) * (.20 + .14 * r / 560))[..., None]; S.F.img = (S.F.img * (1 - k * (1 - P.hexa('#E0594A')))).astype(S.F.img.dtype)
    for ang in (168, 22):
        g = pose(ang); v, f = g.pele(); br = sum((g.wp * (g.wi == g.ix[o_])).sum(1) for o_ in g.ossos if o_.endswith('.R') and o_.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); m = br > .6; c = Camada().junta('pele', v, f[m[f].all(1)], 0, g.a0).fecha(); Z, N, I = cena.mapas(S.vi, c); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, 'pele', alfa=np.where(dono, 0, .42).astype(np.float32) * (I >= 0), hachura=.10, lapis=.05, linha=.75); pt[f'm{ang}'] = g.junta('mao.R')
    cena.moldura(S.F, lados='b', amp=.035); S.salva('ombro', reduz=int(W * ESC)); anota('ombro', omb=om, cot=p.junta('antebraco.R'), mao=p.junta('mao.R'), **pt)
