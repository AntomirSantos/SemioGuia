"""Edema com cacifo na perna (figura 79). uso: i_cacifo.py s79a | s79b | s79az | s79bz"""
import sys; from poses import *
import pe, cena, maos
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v); QK = {} if 'Q' not in os.environ else dict(quadros=int(os.environ['Q'])); zoom = q.endswith('z'); buraco = q[3] == 'b'
p = paciente(NV); de_pe(p, .10); l, s_ = 'R', -1
# perna inchada: engrossa em volta do eixo do joelho ao tornozelo, com o tornozelo e o dorso do pé cheios
a0 = p.a0; jo, to = p.cab[p.ix[f'perna.{l}']].astype(float), p.cab[p.ix[f'pe.{l}']].astype(float); z = a0[:, 2]; t = np.clip((jo[2] - z) / (jo[2] - to[2]), -.4, 1.5); w = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('perna', 'pe')); eixo = jo + np.clip(t, 0, 1.1)[:, None] * (to - jo); rad = p.v0 - eixo; rad[:, 2] = 0
k = np.interp(t, [-.1, .15, .45, .75, .95, 1.10, 1.3], [0, .07, .13, .30, .42, .30, .10]); frente = P.sobe(-(a0[:, 1] - to[1]), 6, 46) * P.sobe(150 - z, 0, 50); r_ = np.linalg.norm(rad, axis=1); lim_ = 1 / (1 + np.clip(r_ - 62, 0, None) / 16); p.v0 = (p.v0 + (w * k * (frente * .25 + (1 - frente) * lim_))[:, None] * rad + (w * frente * np.exp(-((a0[:, 1] - to[1] + 62) / 42.) ** 2) * 8.)[:, None] * np.float32([0, 0, 1])).astype(np.float32); p.T = None
zc = to[2] + .40 * (jo[2] - to[2]); fora = un((-s_ * .12, -.99, 0)); al, n_ = pele_perto(p, f'perna.{l}', G([(jo + (1 - .40) * (to - jo))[0] + s_ * 11, (jo + (1 - .40) * (to - jo))[1], zc]), fora, lim=90); print('alvo', al.round(1), n_.round(2))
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
if not buraco:
    az_ = np.radians(az); dir_t = G([np.cos(az_), np.sin(az_), 0]); d = medico(NV); ML = os.environ.get('MA', 'R'); e_ = un(dir_t * .46 - G([0, 0, .52]) - n_ * .62); do = un(n_ * .70 + dir_t * .30 - G([0, 0, .30]) + G([0, 0, .2])); ab = un(dir_t * .72 - G([0, 0, .40]) - n_ * .50); polegar_em(d, ML, al - n_ * 3.0, e_, do, ab, flex={'indicador': (34, 46, 24), 'medio': (42, 54, 28), 'anelar': (48, 60, 30), 'minimo': (52, 62, 32)}); so_antebraco(S, d, ML, .0, **QK)
S.pinta(luz=LZ_); lv, Ar = pe.livre_de(S, 0)
if not zoom: pe.por_dentro(S, pe.ossos(p, l, ('tibia',)), alfa=.40, livre=lv, onde=P.sobe(np.nan_to_num(Ar)[..., 2], to[2] - 30, to[2] + 10))
anota('i' + q[1:], alvo=al, tornozelo=p.junta(f'pe.{l}'), joelho=p.junta(f'perna.{l}')); cena.moldura(S.F, lados='c' if not zoom else 'cbed', amp=.03); S.salva('i' + q[1:] + os.environ.get('SUF', ''), reduz=620 if not zoom else 640)
