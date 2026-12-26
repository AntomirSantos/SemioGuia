"""Edema com cacifo na perna (figura 79). uso: i_cacifo.py s79a | s79b | s79az | s79bz"""
import sys; from poses import *
import pe, cena, maos
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q'])); zoom = q.endswith('z'); buraco = q[3] == 'b'
p = paciente(NV); de_pe(p, .10); l, s_ = 'R', -1
# perna inchada: engrossa em volta do eixo do joelho ao tornozelo, com o tornozelo e o dorso do pé cheios
a0 = p.a0; jo, to = p.cab[p.ix[f'perna.{l}']].astype(float), p.cab[p.ix[f'pe.{l}']].astype(float); z = a0[:, 2]; t = np.clip((jo[2] - z) / (jo[2] - to[2]), -.4, 1.5); w = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('perna', 'pe')); eixo = jo + np.clip(t, 0, 1.1)[:, None] * (to - jo); rad = p.v0 - eixo; rad[:, 2] = 0
k = np.interp(t, [-.1, .15, .45, .75, .95, 1.10, 1.3], [0, .07, .13, .30, .42, .30, .10]); frente = P.sobe(-(a0[:, 1] - to[1]), 6, 46) * P.sobe(150 - z, 0, 50); r_ = np.linalg.norm(rad, axis=1); lim_ = 1 / (1 + np.clip(r_ - 62, 0, None) / 16); p.v0 = (p.v0 + (w * k * (frente * .25 + (1 - frente) * lim_))[:, None] * rad + (w * frente * np.exp(-((a0[:, 1] - to[1] + 62) / 42.) ** 2) * 8.)[:, None] * np.float32([0, 0, 1])).astype(np.float32); p.T = None
# a mão esquerda do médico abraça a perna pelo lado de fora: dedos atrás da panturrilha, polegar na frente, em cima da tíbia
from i_corrige2 import mao_em, so_membro, raio_, AR, E_, polegar_ate
d = medico(NV); AR.OLHO = None; zc = to[2] + E_('ZA', .47) * (jo[2] - to[2]); _v = p.pele()[0]; _m = (w > .5) & (np.abs(_v[:, 2] - zc) < 12); ex = G([*(.5 * (_v[_m][:, :2].min(0) + _v[_m][:, :2].max(0))), zc], float); sl = so_membro(p, l, ('perna',)); em_pe(d, (float(ex[0]) + E_('DX', -60), float(ex[1]) + E_('DY', -480)), (E_('FX', .30), E_('FY', 1)), lombar=20, torax=14, pescoco=0, cabeca=10); d.base = (d.base[0], d.base[1] + G([0, 0, zc - float(d.junta('antebraco.L')[2]) + E_('DZ', 60)])); d.T = None
gx = E_('GX', -.25); nl = un((-1, gx, 0)); alvo_ = raio_(p, G([ex[0], ex[1] + E_('AY', -24), zc]), nl)[0]; mao_em(d, 'L', sl, alvo_, nl, un((gx, 1, E_('PZ', -.12))), cone=24, ini=(6., 4., 2.), lim=(58, 64, 34), po=(4, 6, 6, 0), abre=3); al, n_ = raio_(p, G([ex[0], ex[1], zc + E_('TZ', 34)]), un((E_('TX', -.12), -1, 0))); tp = polegar_ate(d, 'L', sl, al, ((.55, -.45, .70), (.92, -.35, .15), (.95, .20, -.10))); print('mão', AR.mede(d, 'L'))
n_ = un(n_); print('alvo', al.round(1), n_.round(2), 'polpa', tp.round(1), 'eixo', ex.round(1))
v, f = p.pele(); d_ = np.linalg.norm(v - al, axis=1); fundo_, R_ = (7.5, 11.) if buraco else (5.0, 13.)
cova = fundo_ * np.exp(-(d_ / R_) ** 4) - (1.6 if buraco else 1.2) * np.exp(-((d_ - R_ * 1.55) / (R_ * .42)) ** 2); A_, b_ = p._fk(); Ri = A_[p.ix[f'perna.{l}']]; p.v0 = (p.v0 - (cova * (d_ < 60) * w)[:, None] * (Ri.T @ n_).astype(np.float32)).astype(np.float32); p.T = None
az = 24.; C = al + G([4, 0, -22]) if not zoom else al; S = cena_(620, 860, C, az, 4, 330) if not zoom else cena_(640, 640, al, az, 2, 96)
so = lambda p: (a0[:, 0] * s_ > 0) & (a0[:, 2] < jo[2] + 150)
ele(S, p, (), so=so, cabelo=False)
def cor(c, T, A, sk):
    if buraco:           # parede do buraco: sombra do lado da luz, brilho do lado oposto
        q_ = np.nan_to_num(A) - G(p.a0[np.argmin(d_)]); u_, v_ = q_ @ S.vi.r, q_ @ S.vi.u; r_h = np.hypot(u_, v_) + 1e-3; pa = np.exp(-((r_h - R_ * .80) / (R_ * .34)) ** 2) * sk; lz = (-.55 * u_ + .83 * v_) / r_h; c = c * (1 - (.50 * pa * np.clip(lz + .10, 0, 1))[..., None] * (1 - P.hexa('#8A4A32'))); c = c + (1 - c) * (.42 * pa * np.clip(-lz - .15, 0, 1))[..., None]; c = c * (1 - (.10 * np.exp(-(r_h / (R_ * .8)) ** 4) * sk)[..., None] * (1 - P.hexa('#C08A6A')))               # pele esticada, pálida e lisa; no fundo do cacifo, um pouco mais pálida
    g = np.linalg.norm(np.nan_to_num(A) - G(p.a0[np.argmin(d_)]), axis=-1); m = np.exp(-(g / (R_ * 1.05)) ** 4) * sk; an = np.exp(-((g - R_ * 1.5) / 5.) ** 2) * sk; return c * (1 - .10 * sk[..., None] * (1 - P.hexa('#E8B6A4'))) * (1 - .16 * an[..., None] * (1 - P.hexa('#D98A78'))) + (.16 * m[..., None] * (1 - c) if buraco else 0)
S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), cor)
if not buraco: so_antebraco(S, d, 'L', .0, **QK)
S.pinta(luz=LZ_); lv, Ar = pe.livre_de(S, 0)
if not zoom: pe.por_dentro(S, pe.ossos(p, l, ('tibia',)), alfa=.40, livre=lv, onde=P.sobe(np.nan_to_num(Ar)[..., 2], to[2] - 30, to[2] + 10))
anota('i' + q[1:], alvo=al, tornozelo=p.junta(f'pe.{l}'), joelho=p.junta(f'perna.{l}')); cena.moldura(S.F, lados='c' if not zoom else 'cbed', amp=.03); S.salva('i' + q[1:] + os.environ.get('SUF', ''), reduz=620 if not zoom else 640)
