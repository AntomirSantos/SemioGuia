"""Capítulo 34: Neer e Hawkins, Jobe, Patte e Gerber, Yergason, Speed, cachecol, braço caído e Cozen."""
from i_resp import *
from poses import *
from elenco import *
import cena, pe, maos, gente
import arterias as AR
from raios import Camada
q_ = sys.argv[1] if __name__ == '__main__' and len(sys.argv) > 1 else ''
un = lambda v: G(v, float) / np.linalg.norm(v); QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}
IDS = {'R': dict(escapula='FJ3384', clavicula='FJ3362', umero='FJ3368'), 'L': dict(escapula='FJ3279', clavicula='FJ3237', umero='FJ3262')}


def ossos_ombro(p, l='R', gira=0.):
    """escápula, clavícula e úmero do atlas na pose. gira: báscula da escápula (graus) quando o braço sobe"""
    s = -1 if l == 'R' else 1; fem = p.sexo == 'female'; m = G([.90, .90, .965]) if fem else G([1, .925, 1.]); d = G([0, 58., 26.]) if fem else G([0, 70.8, 48.]); O = lambda v: v.astype(float) * m + d; r = []
    A_, b_ = p._fk(); iT = p.ix['torax2']; ac = O(G([[s * 158., -58., 1340.]]))[0]; al = p.junta(f'braco.{l}'); ac_p = A_[iT] @ ac + b_[iT]; des = al + A_[iT] @ G([0, 0, 24.]) - ac_p
    for n in ('escapula', 'clavicula'):
        v, f = malha(IDS[l][n]); q = O(v)
        if n == 'escapula' and gira: c = O(G([[s * 96., -20., 1290.]]))[0]; t = np.radians(gira) * -s; R = np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]]); q = (q - c) @ R.T + c
        w = P.sobe(np.abs(v[:, 0]), 30, 150)[:, None]; r.append((n, q @ A_[iT].T + b_[iT] + des * w, f))
    v, f = malha(IDS[l]['umero']); A = G(AR.OSSO['ombro']) * (1 if l == 'L' else [-1, 1, 1]); B = G(AR.OSSO['cotovelo']) * (1 if l == 'L' else [-1, 1, 1]); a, b = p.junta(f'braco.{l}'), p.junta(f'antebraco.{l}'); R0 = AR.quadro(B - A, (0, -1, 0)); i = p.ix[f'braco.{l}']; R1 = AR.quadro(b - a, A_[i] @ G([0, -1., 0])); k = np.linalg.norm(b - a) / np.linalg.norm(B - A); r.append(('umero', (v.astype(float) - A) @ R0 @ R1.T * k + a, f)); return r


def s143(q):
    """a: Neer, o braço esticado sobe pela frente com a escápula presa; b: Hawkins-Kennedy, braço a 90 graus e antebraço girado para baixo"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); s = -1; J = p.junta
    if q == 'a': t = np.radians(171); u = un([-.20, -np.sin(t), -np.cos(t)]); membro(p, 'R', braco=u, antebraco=u + G([0, 0, 0])); mao(p, 'R', u, un((1, 0, 0))); dedos(p, 'R', {'indicador': (-8, 0, 2), 'medio': (-6, 0, 2), 'anelar': (-6, 0, 2), 'minimo': (-4, 2, 2)}, (4, 4, 2, 0), abre=1)
    else: u = un((.06, -1, .02)); an = un((.30, -.12, -1)); membro(p, 'R', braco=u, antebraco=an); mao(p, 'R', an, un((.25, 1, 0))); dedos(p, 'R', 10, (6, 6, 4, 0), abre=1)
    W, H = 900, 900; larg = 1180.; S = cena_(W, H, (0, 60 if q == 'a' else -390, 1400 if q == 'a' else 1290), -76, 3, larg if q == 'a' else 1240.); om, co, pu = J('braco.R'), J('antebraco.R'), J('mao.R')
    if q == 'a':
        em_pe(d, (-150, 330), (.06, -1), lombar=2, torax=2, cabeca=4); a, n = pele_perto(p, 'torax2', (-110, 40, 1360), (-.3, .5, .9)); print('esc', a.round(), n.round(2), 'falta', toca(d, 'L', a, n, un((.05, -.8, .5)), (.9, .4, -.4), folga=18, flex=(10, 16, 10), polegar=(4, 6, 4, 6))); b = co + un(pu - co) * 34; k = un(np.cross(u, G([1., 0, 0]))); print('braco', b.round(), 'falta', toca(d, 'R', b - k * -34 if False else b + G([-26, 26, 0]), un((-.75, .66, .1)), un((.55, -.60, .58)), (-.7, .6, -.6), folga=14, flex=(26, 36, 22), polegar=(6, 8, 6, 20)))
    else:
        em_pe(d, (-20, -800), (-.10, 1), lombar=6, torax=6, cabeca=12); b = co + G([-4, 8, -40]); print('cot falta', toca(d, 'R', b, un((.1, .1, -1)), un((-.35, .92, -.1)), (.6, -.5, -.6), folga=14, flex=(18, 26, 14), polegar=(6, 8, 6, 14))); c = pu + un(co - pu) * 24 + G([-20, -26, 0]); print('punho falta', toca(d, 'L', c, un((-.65, -.75, .05)), un((.10, .60, -.75)), (-.6, -.5, -.5), folga=14, flex=(22, 32, 18), polegar=(6, 8, 6, 18)))
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0)[0]; pe.por_dentro(S, ossos_ombro(p, 'R', 40 if q == 'a' else 18), alfa=.55, livre=lv, linha=.9); cena.moldura(S.F, lados='bed', amp=.02); S.salva('i143' + q, reduz=int(W * ESC)); anota('i143' + q, ombro=om, cot=co, punho=pu)


def s144(q):
    """a: Jobe, polegares para baixo; b: Patte, rotação para fora contra resistência; c: Gerber, mão nas costas"""
    p, d = mulher(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; ret = {'indicador': (-8, 0, 2), 'medio': (-6, 0, 2), 'anelar': (-6, 0, 2), 'minimo': (-4, 2, 2)}
    if q == 'a':
        na_cadeira(p, (0, 0), (0, -1)); p.base = (p.base[0], p.base[1] + G([0, 0, 130.])); p.T = None; J = p.junta
        for l, s in (('R', -1), ('L', 1)): u = un((s * .86, -.50, .02)); membro(p, l, braco=u, antebraco=u); mao(p, l, u, un((s * .50, .86, 0)) * 1); dedos(p, l, ret, (0, 0, 0, -6), abre=7)
        W, H = 1000, 800; S = cena_(W, H, (0, 0, 1300), 0, 3, 1500); em_pe(d, (0, 240), (0, -1), lombar=6, torax=5, cabeca=12)
        for l, s in (('R', -1), ('L', 1)): w = J(f'mao.{l}'); e = J(f'antebraco.{l}'); print(l, 'falta', toca(d, l, w + un(e - w) * 84 + G([0, 0, 28]), (0, 0, 1), un((s * .25, -1, -.1)), (s * .6, .5, -.4), folga=16, flex=(16, 26, 14), polegar=(6, 8, 6, 12)))
    elif q == 'b':
        u = un((-1, -.10, .02)); an = un((-.05, .10, 1)); membro(p, 'R', braco=u, antebraco=an); mao(p, 'R', an, un((-.02, -1, 0))); dedos(p, 'R', ret, (4, 4, 2, 0), abre=1); W, H = 900, 860; S = cena_(W, H, (-250, 0, 1385), 0, 4, 1240); em_pe(d, (-660, 260), (.34, -1), lombar=2, torax=2, cabeca=6, gira=6); w, e = J('mao.R'), J('antebraco.R')
        print('falta', toca(d, 'L', w + un(e - w) * 34 + G([0, 30, 0]), (0, 1, 0), un((.92, .0, .30)), (.6, .4, -.7), folga=15, flex=(18, 30, 18), polegar=(6, 8, 6, 14)), toca(d, 'R', e + G([-12, 6, -44]), (0, 0, -1), un((.5, -.85, 0)), (-.7, .3, -.6), folga=14, flex=(18, 26, 14), polegar=(6, 8, 6, 10)))
    else:
        u = un((-.42, .42, -1)); an = un((.86, .30, .16)); membro(p, 'R', braco=u, antebraco=an); f = un((.80, .02, .40)); mao(p, 'R', f, un((0, 1, .10))); dedos(p, 'R', 12, (6, 6, 4, 0), abre=1); w, e = J('mao.R'), J('antebraco.R'); print('mao', w.round(), J('medio1.R').round()); a, n = pele_perto(p, 'lombar', (0, 0, 1062), (0, 1, 0)); print('costas', a.round()); dy = a[1] + 26 - J('medio1.R')[1]; print('dy', round(float(dy)))
        W, H = 900, 860; S = cena_(W, H, (200, 0, 1330), 180, 4, 1220); m = .5 * (J('medio1.R') + J('medio2.R')); em_pe(d, (560, 330), (-.80, -.60), lombar=8, torax=6, cabeca=16); print('falta', toca(d, 'R', m + G([0, 26, 0]), (0, 1, .1), un((-.75, 0, .60)), (.4, .5, -.8), folga=17, flex=(6, 12, 8), polegar=(4, 6, 4, 4)))
    ela(S, p, ('regata', 'legging')); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); cena.moldura(S.F, lados='be' if q != 'a' else 'b', amp=.02); S.salva('i144' + q, reduz=int(W * ESC)); anota('i144' + q, punhoR=J('mao.R'), punhoL=J('mao.L'), cotR=J('antebraco.R'), omb=J('braco.R'), mao=J('medio2.R'))


def s145(q):
    """a: Yergason; b: Speed; c: cachecol; d: braço caído. O examinador aparece inteiro, do lado direito do paciente"""
    p, d = paciente(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; W, H = 860, 860; larg = 1160.; ret = {'indicador': (-8, 0, 2), 'medio': (-6, 0, 2), 'anelar': (-6, 0, 2), 'minimo': (-4, 2, 2)}; fa = None
    if q == 'a':
        an = un((-.10, -1, .03)); membro(p, 'R', braco=(-.10, .04, -1), antebraco=an); mao(p, 'R', an, un((.80, -.1, .60))); dedos(p, 'R', 10, (6, 6, 4, 0), abre=1); S = cena_(W, H, (0, -330, 1330), -70, 5, 1240); w, e = J('mao.R'), J('antebraco.R')
        em_pe(d, (90, -790), (-.14, 1), lombar=6, torax=6, cabeca=14); print('falta', toca(d, 'L', w + un(e - w) * 22 + G([-26, 0, 22]), un((-.6, 0, .8)), un((-.45, .55, -.35)), (.2, -.6, -.8), folga=13, flex=(22, 34, 20), polegar=(6, 8, 6, 20)))
    elif q == 'b':
        u = un((-.10, -1, -.16)); membro(p, 'R', braco=u, antebraco=u); mao(p, 'R', u, (0, -.1, 1)); dedos(p, 'R', ret, (4, 4, 2, 0), abre=1); S = cena_(W, H, (0, -410, 1330), -74, 5, 1300); w, e = J('mao.R'), J('antebraco.R')
        em_pe(d, (60, -900), (-.05, 1), lombar=2, torax=4, cabeca=10); print('falta', toca(d, 'L', .55 * w + .45 * e + G([0, 0, 40]), (0, 0, 1), un((-1, .1, 0)), (.2, -.6, -.8), folga=15, flex=(16, 28, 16), polegar=(6, 8, 6, 14)))
    elif q == 'c':
        o = J('braco.L'); alvo = o + G([-30, -62, 44]); print('ombro', alcanca(p, 'R', alvo + G([-96, -44, -4]), (-.5, -1, -.05))); mao(p, 'R', un((1, .30, .10)), un((-.1, .70, -.72))); dedos(p, 'R', (10, 24, 16), (6, 6, 4, 0), abre=1); S = cena_(W, H, (-170, 0, 1340), -6, 4, larg); w, e = J('mao.R'), J('antebraco.R')
        em_pe(d, (-540, -190), (1, .12), lombar=4, torax=4, cabeca=10); print('falta', toca(d, 'R', e + G([-26, -30, -4]), un((-.6, -.8, 0)), un((.60, -.35, .70)), (-.4, -.4, -.8), folga=16, flex=(10, 18, 10), polegar=(4, 6, 4, 4)), toca(d, 'L', J('braco.R') + G([-50, 62, 20]), un((-.5, .8, .3)), un((.8, .5, .2)), (-.3, .6, -.7), folga=16, flex=(12, 18, 10), polegar=(4, 6, 4, 6)))
    else:
        u = un((-.66, -.08, -.66)); membro(p, 'R', braco=u, antebraco=un((-.60, -.12, -.74))); mao(p, 'R', un((-.50, -.10, -.80)), un((.75, -.2, -.45))); dedos(p, 'R', 14, (6, 6, 4, 0), abre=1); S = cena_(W, H, (-300, 0, 1340), 0, 4, 1420); w, e = J('mao.R'), J('antebraco.R'); g = paciente(NV); em_pe(g, (0, 0), (0, -1)); u2 = un((-1, -.10, .02)); membro(g, 'R', braco=u2, antebraco=u2); mao(g, 'R', u2, (0, -.3, -1)); dedos(g, 'R', 8, (6, 6, 4, 0), abre=1); fa = g
        em_pe(d, (-760, 330), (.40, -.90), lombar=2, torax=2, cabeca=8); gm = g.junta('mao.R'); print('falta', toca(d, 'L', gm + G([30, 40, -110]), (0, 0, -1), un((.8, -.5, 0)), (-.2, .2, -.9), folga=16, flex=(4, 8, 4), polegar=(0, 0, 0, -8), abre=5))
    ele(S, p, ('calca',), oculos=True); dr(S, d, grosso=1.4, corte=None, **QK); S.pinta(luz=LZ_); pt = {}
    if fa is not None:
        v, f = fa.pele(); br = sum((fa.wp * (fa.wi == fa.ix[o_])).sum(1) for o_ in fa.ossos if o_.endswith('.R') and o_.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')); m = br > .6; c = Camada().junta('pele', v, f[m[f].all(1)], 0, fa.a0).fecha(); Z, N, I = cena.mapas(S.vi, c); atras = np.isfinite(S.Z) & ~(np.nan_to_num(Z, nan=-1e9, neginf=-1e9) > np.nan_to_num(S.Z, nan=-1e9, neginf=-1e9) + 6); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, 'pele', alfa=np.where(atras, 0, .46).astype(np.float32) * (I >= 0), hachura=.10, lapis=.05, linha=.75); pt = dict(alto=fa.junta('medio2.R'), punho_alto=fa.junta('mao.R'))
    cena.moldura(S.F, lados='be' if q != 'b' else 'bed', amp=.02); S.salva('i145' + q, reduz=int(W * ESC)); anota('i145' + q, ombro=J('braco.R'), cot=J('antebraco.R'), punho=J('mao.R'), mao=J('medio2.R'), **pt)


def s146():
    """Cozen: o punho sobe contra a mão do examinador; dói no epicôndilo lateral"""
    import ossos_mao as OM
    p, d = paciente(NV), medico(NV); em_pe(p, (0, 0), (0, -1)); J = p.junta; an = un((-.06, -1, .06)); membro(p, 'R', braco=un((-.06, .08, -1)), antebraco=an); f = un((0, -.80, .60)); mao(p, 'R', f, un((0, -.55, -.83))); dedos(p, 'R', {'indicador': (16, 20, 10), 'medio': (18, 22, 12), 'anelar': (20, 24, 12), 'minimo': (22, 26, 14)}, (10, 10, 8, 0), abre=1); w, e = J('mao.R'), J('antebraco.R')
    W, H = 1000, 720; larg = 560.; S = cena_(W, H, (0, float(.5 * (w + e)[1]) - 44, float(e[2]) - 18), -84, 6, larg); mm = larg / W
    m = .45 * w + .55 * J('medio1.R'); n = un(np.cross(f, G([-1., 0, 0]))); n = n * (1 if n[2] > 0 else -1); ab = un((-.10, .60, -.80)); pousa(d, 'L', m + n * 14, n, un((-.35, .55, .42)), ab, folga=16, flex=(12, 22, 14), polegar=(4, 6, 4, 10), braco=ab)
    q = [x for x in OM.pecas(p, 'R')[0]]; ep = p.ponto('braco.R', p.cab[p.ix['antebraco.R']] + G([-27, -2, 14.])); print('epic', ep.round(), 'cot', e.round())
    ver = pe.tinge('#D8402F', .62, lambda A: np.exp(-(np.linalg.norm(A - G(p.cab[p.ix['antebraco.R']] + G([-34, -6, 8.]), np.float32), axis=-1) / 30) ** 2.2)); ele(S, p, (), oculos=False, so=so_braco('R', .15), mais=ver); so_antebraco(S, d, 'L', .0, **QK); S.pinta(luz=LZ_); lv = pe.livre_de(S, 0)[0]; U = [x for x in ossos_ombro(p, 'R') if x[0] == 'umero']; pe.por_dentro(S, U + q, alfa=.46, livre=lv, linha=.7)
    B = []; wr = {'radio': None}; cx = {k: v.mean(0) for k, v, _ in q}; dn = un(np.cross(w - e, G([-1., 0, 0]))); dn = dn * (1 if dn[2] > 0 else -1); lat = G([-1., 0, 0])
    for k, (a0, al, al2) in enumerate(((lat * 20 + dn * 12, 15, 12), (lat * 9 + dn * 17, 5, 13), (lat * 24 + dn * 2, 24, 8))):
        c = [ep, ep + (w - e) * .16 + a0 * .9, ep * .60 + w * .40 + a0 * .95 * .9, ep * .30 + w * .70 + a0 * .72, w + a0 * .62, .5 * (w + J(('medio1.R', 'indicador1.R', 'minimo1.R')[k])) + n * 11]; g = alisa(c, 70); B.append((f'm{k}', *tubo_var(g, np.interp(np.linspace(0, 1, 70), [0, .12, .30, .52, .70, 1], [3.2, 6.4, 9.6, 6.0, 2.4, 1.9]))))
    def cor(C_, T, A): return C_
    P.CORES['ext_m'] = ['#F9CDBE', '#E99884', '#D06550', '#9E3C2C', '#5E1D14']; pe.por_dentro(S, B, 'ext_m', .80, linha=1., livre=lv, hachura=.3); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i146', reduz=int(W * ESC)); anota('i146', epi=ep, musc=ep * .6 + w * .4 + G([-14, 0, 14.]), mao=J('medio1.R'), punho=w)


def alisa(pts, n=60):
    from scipy.interpolate import CubicSpline
    pts = G(pts, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; return CubicSpline(s / s[-1], pts)(np.linspace(0, 1, n))


if q_: globals()[q_[:4]](*q_[4:])
