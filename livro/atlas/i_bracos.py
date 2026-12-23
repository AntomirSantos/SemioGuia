"""Braço e manguito: 14 (estreito, adequado, largo demais), 15 (primeiro os dedos, depois o estetoscópio). uso: i_bracos.py c14-1 c14-2 c14-3 i15"""
from poses import *
from instrumentos import *
import pe, maos
q = sys.argv[1]


def grosso(p, l, k):
    """engorda (k > 1) ou afina o braço e o antebraço: escala em volta do eixo do osso"""
    pb = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) * f for o, f in (('braco', 1.), ('antebraco', .80))); v = p.v0.astype(float); s = np.zeros((len(v), 3)); W = np.zeros(len(v))
    for o, f in (('braco', 1.), ('antebraco', .80)):
        a, b = p.cab[p.ix[f'{o}.{l}']], p.cau[p.ix[f'{o}.{l}']]; e = (b - a) / np.linalg.norm(b - a); w = (p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1); u = (v - a) @ e; L = np.linalg.norm(b - a); fade = P.sobe(u, -30, 70) if o == 'braco' else 1 - P.sobe(u, .62 * L, 1.02 * L); r = v - a - u[:, None] * e; s += (w * fade * (1 + (k - 1) * f - 1))[:, None] * r; W += w
    p.v0 = (v + s).astype(np.float32); p.T = None; return p


if q[:3] == 'c14':
    n = int(q[-1]); p = grosso(paciente(NV), 'L', 1.36 if n < 3 else .84); de_pe(p, 0); solto(p) if 0 else None; membro(p, 'L', braco=(.34, -.04, -1), antebraco=(.30, -.10, -1)); mao(p, 'L', (.30, -.10, -1), (0, -1, 0)); a, b = p.junta('braco.L'), p.junta('antebraco.L'); c = .5 * (a + b) + G([4, 0, -8]); W, H = 420, 640
    t0, t1, fo = {1: (.50, .66, 7.), 2: (.20, .80, 7.), 3: (.16, .985, 17.)}[n]; S = cena_(W, H, c + G([0, 0, -30]), 8, 16, 292); cam = veste_personagem(p, ()); veste(cam, p, 'manguito', anel_membro(p, 'braco.L', t0, t1, fo)); cam.fecha(); S.pessoa(p, cam, tecido=lambda k: 'manguito', oculos=False) if 0 else S.pessoa(p, cam, tecido=lambda k: 'manguito')
    u = G([.42, -.90, 0]); r0 = 46 * (1.36 if n < 3 else .84) + fo; z0 = a[2] + (b[2] - a[2]) * t1; x0 = a + (b - a) * t1
    for k, dx in enumerate((-9, 9)): s0 = G([x0[0] + 16 + dx, x0[1] - r0 * .86, z0 + 16]); moveis(S, [('tubo_pa', curva([s0, s0 + G([3 + dx * .3, -8, -40]), s0 + G([14 + dx * .8, -6, -96]), s0 + G([28 + dx, 0, -190]), s0 + G([46 + dx, 0, -290])], 4.4))])
    yy, xx = np.mgrid[0:S.H, 0:S.W]; xm = S.vi.c[0] + (xx - S.W / 2) * S.vi.mm; ch = cena.cerdas(S.H, S.W, 18, 6, 31, True); ch = ch if ch.shape == xm.shape else 0; lim = a[0] - 74; som = P.sobe(xm - lim - 16 * ch, 0, 9).astype(np.float32); S.pinta(luz=LZ_, some=som); cena.moldura(S.F, lados='cb', amp=.05); anota(q, a=a, b=b); S.salva(q, reduz=int(W * ESC))

if q == 'i15':
    W, H = 960, 640; p = paciente(NV); de_pe(p, 0); membro(p, 'L', braco=(1, 0, 0), antebraco=(1, 0, .02)); mao(p, 'L', (1, 0, .02), (0, 0, 1)); dedos(p, 'L', 12, (6, 6, 6, 0), abre=3); o, c, m = p.junta('braco.L'), p.junta('antebraco.L'), p.junta('mao.L'); e = (m - o) / np.linalg.norm(m - o); t_ = p.junta('polegar2.L') - m; t_ = t_ - (t_ @ e) * e; t_[2] = 0; t_ /= np.linalg.norm(t_); n = G([0, 0, 1.]); print('polegar para', t_.round(2))
    S = cena_(W, H, .5 * (o + m) + G([66, 0, -8]) + t_ * 104, 180, 62, 690); cam = veste_personagem(p, (), so=so_braco('L', .02)); veste(cam, p, 'manguito', anel_membro(p, 'braco.L', .27, .78, 6.5)); cam.fecha(); S.pessoa(p, cam, tecido=lambda k: 'manguito'); mesa = min(c[2], m[2]) - 40; moveis(S, [('madeira', bloco((c[0] + 40, c[1] + 40, mesa - 14), (1100, 900, 28), 8, n=6))])
    L1, L2 = np.linalg.norm(c - o), np.linalg.norm(m - c); w1, w2 = o + e * .27 * L1, o + e * .78 * L1; P1 = [o + e * .06 * L1 - t_ * 26 + n * 14, o + e * .25 * L1 - t_ * 22 + n * 20, o + e * .5 * L1 - t_ * 18 + n * 26, o + e * .76 * L1 - t_ * 12 + n * 30, c - e * 6 - t_ * 3 + n * 33]; P2 = [c - e * 6 - t_ * 3 + n * 33, c + e * .16 * L2 + t_ * 4 + n * 32, c + e * .45 * L2 + t_ * 16 + n * 28, c + e * .75 * L2 + t_ * 18 + n * 21, m + t_ * 17 + n * 15, m + e * 14 + t_ * 22 + n * 10]
    alvo = m - e * 20 + t_ * 17 + n * 15
    if '-m' not in sys.argv:
        d = medico(NV); dedos_ = (-e * .30 - t_ * .95); toca_ = pousa(d, 'R', alvo + e * -6, n * .8 + t_ * .5, -t_ + e * .1, (-t_ * .95 + n * -.16 + e * .10), folga=5, flex={'indicador': (30, 24, 12), 'medio': (32, 26, 12), 'anelar': (38, 44, 20), 'minimo': (40, 50, 24)}, polegar=(6, 8, 8, 4), abre=1, ponta=True, braco=-t_ * .9 + n * -.30 + e * .12); so_antebraco(S, d, 'R', .0)
        pb = w2 + t_ * 118 - e * 36 + G([0, 0, mesa + 62 - w2[2]]); fe = -t_ * .55 + e * .84; moveis(S, pera(pb - fe * 34, fe)); d2 = medico(NV); pousa(d2, 'R', pb, G([0, 0, -1.]) + t_ * .25, (-t_ * .92 + e * .30), (-t_ * .97 + e * .22 + n * .06), folga=24, flex=(38, 62, 40), polegar=(22, 18, 16, 26), abre=0, braco=-t_ * .9 + n * -.25 + e * .2); so_antebraco(S, d2, 'R', .0)
        s0 = w2 + t_ * 40 + n * 6; moveis(S, [('tubo_pa', curva([s0 + e * k, s0 + t_ * 34 + n * -26 + e * k, s0 + t_ * 66 + e * (k * .6 - 4) + n * -24, pb - fe * 40], 4.6)) for k in (-9, 9)][:1])
    S.pinta(luz=LZ_); lv = pe.livre_de(S)[0]; art = [('a1', *tubo_var(P1, [4.4, 4.4, 4.2, 4.0, 1.5])), ('a2', *tubo_var(P2, [1.5, 1.5, 1.4, 1.3, 1.2, 1.0]))]; ip = S.cam[0]['cam'].nomes.index('pele'); u_ = Vista(*S.cfg, S.W, S.H); I_ = u_.raios(S.cam[0]['cam'])[2]; pe.por_dentro(S, art, 'arteria', .86, None, livre=lv & (I_ == ip)); cena.moldura(S.F, lados='cbed', amp=.035); anota(q, alvo=alvo, bra=P1[3], cuff=.5 * (w1 + w2), rad=P2[2], fossa=P2[0], sup=P1[0]); S.salva(q, reduz=int(W * ESC))
