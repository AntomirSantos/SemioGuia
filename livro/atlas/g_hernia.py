"""Região inguinal direita de frente: osso, músculos, ligamento, vasos e os três caminhos de saída (indireta, direta e femoral)."""
from elenco import *
import cena, pe
from gente import tubo
W, H = 850, 1000; larg = 166.; C = (-66., -140., 812.); m = cena.malha
P.CORES['ligamento'] = ['#FCF7EC', '#F2E8D3', '#DCCBAA', '#A8916C', '#66523A']; P.CORES['saco_i'] = ['#DCEBEC', '#A9C9CD', '#6E9CA4', '#3C6C76', '#143F4A']; P.CORES['saco_d'] = ['#DDF5E6', '#A5DFBE', '#5DBB88', '#2E8659', '#14502F']; P.CORES['saco_f'] = ['#FFF3CF', '#FFE08A', '#F2BD3E', '#B4841C', '#6B4B0C']; P.CORES['bolsa'] = ['#FBE6DA', '#F0CBB8', '#DBA58E', '#A86F5A', '#6B4033']
r, u = olha(0, 4); S = Palco(int(W * ESC), int(H * ESC), C, r, u, larg, 5)
def esfera(c, raios, n=36, k=None):
    th, ph = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing='ij'); q = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1)
    if k is not None: q = q * np.stack([k(q[..., 2])] * 2 + [np.ones(q.shape[:2])], -1)
    v = (q * np.array(raios) + np.array(c)).reshape(-1, 3); a = np.arange(n * 2 * n).reshape(n, 2 * n); b = np.roll(a, -1, 1); f = np.concatenate([np.stack([a[:-1], b[:-1], a[1:]], -1).reshape(-1, 3), np.stack([b[:-1], b[1:], a[1:]], -1).reshape(-1, 3)]); return v.astype(np.float32), f
def gira_(ma, g, c): a = np.radians(g); R = np.array([[np.cos(a), 0, -np.sin(a)], [0, 1, 0], [np.sin(a), 0, np.cos(a)]]); return (ma[0] @ R.T + np.array(c)).astype(np.float32), ma[1]
def une(*ms): o = np.cumsum([0] + [len(v) for v, _ in ms])[:-1]; return np.concatenate([v for v, _ in ms]).astype(np.float32), np.concatenate([f + k for (_, f), k in zip(ms, o)])
def corta(k, z0=-1e9, z1=1e9): v, f = m(k); z = v[f][:, :, 2].mean(1); return v, f[(z > z0) & (z < z1)]
def cano_(pts, raio): n = len(pts); a = [raio] * n if np.ndim(raio) == 0 else list(raio); return tubo(pts, a, a, eixo=(-66., 900.), n=90, lados=28)
S.objeto('osso', [('bacia', *m('FJ3152')), ('bacia2', *m('FJ3288')), ('sacro', *m('FJ3393')), ('femur', *m('FJ3365'))], None, 'osso', hachura=.14); S.objeto('sinfise', [('sinfise', *esfera((0, -113, 785), (4.6, 13, 17)))], None, 'cartilagem')
S.objeto('musculo', [(n, *m(k)) for n, k in (('iliaco', 'FJ1422'), ('psoas', 'FJ1431'), ('pectineo', 'FJ1427'), ('adutor', 'FJ1402'))], None, 'musculo', hachura=.16)
def meio(k, zs): v, _ = m(k); return [v[np.abs(v[:, 2] - z) < 3.5].mean(0) for z in zs if (np.abs(v[:, 2] - z) < 3.5).sum() > 4]
def vaso(pts, raio):
    """tubo liso pela linha central medida nas peças do atlas"""
    q = np.array(pts, float); q = q[np.argsort(-q[:, 2])]; k = [np.poly1d(np.polyfit(q[:, 2], q[:, i], 5)) for i in (0, 1)]; z = np.linspace(q[0, 2], q[-1, 2], 14); return cano_(np.stack([k[0](z), k[1](z), z], 1), raio)
bx = list(range(690, 790, 8)); S.objeto('veia', [('v', *une(corta('FJ3568', 813), m('FJ3605'), vaso(meio('FJ3568', (826, 820, 814, 808, 802)) + meio('FJ2144', bx), 5.6), vaso(meio('FJ2145', range(690, 785, 8)) + [G([-36., -146, 791])], 2.9)))], None, 'veia')
S.objeto('arteria', [('a', *une(corta('FJ3567', 818), m('FJ3604'), vaso([G([-56., -106, 832]), G([-55., -114, 826]), G([-53, -123, 818]), G([-51.2, -131, 810]), G([-50.2, -136, 800])] + meio('FJ2143', bx), 5.2)))], None, 'arteria')
A, B = G([-128., -141., 892.]), G([-19., -142., 803.5]); lv, lf = tubo([A, A * .72 + B * .28 + (0, -2, -5), A * .45 + B * .55 + (0, -5, -7.5), A * .2 + B * .8 + (0, -4, -4.6), B], [3.4, 3.9, 3.6, 4., 4.6], [2.2, 2., 2., 2., 2.2], eixo=(-60., 400.), n=120, lados=24); S.objeto('ligamento', [('lig', lv, lf)], None, 'ligamento', hachura=.26, lapis=.22)
S.pinta(luz=LZ_, amostras=16)
# bolsa em transparência, com o testículo dentro
tv, tf = m('FJ3142'); d = G([-19., -150., 741.5]) - .5 * (tv.min(0) + tv.max(0)); bolsa = esfera((-17.5, -150., 751.5), (19.5, 16, 32), k=lambda z: 1 - .42 * P.sobe(z, -.1, 1.)); pe.por_dentro(S, [('bolsa', *bolsa)], cor='bolsa', alfa=.50, linha=.8, hachura=.10); pe.por_dentro(S, [('testiculo', (tv + d).astype(np.float32), tf)], cor='bolsa', alfa=.62, linha=.7, hachura=.12)
cam = [(-64, -139, 859), (-54, -146, 847.5), (-43, -151, 836.5), (-32, -155, 826), (-23, -158, 815.5), (-17.5, -160, 802), (-16, -160, 788), (-17, -160, 776), (-18, -160, 769)]; pe.por_dentro(S, [('ind', *une(cano_(cam, [5., 5.4, 5.6, 5.8, 6., 6.6, 7.4, 8.2, 8.4]), esfera(cam[0], (5, 5, 5)), esfera(cam[-1], (8.4, 8.4, 8.4))))], cor='saco_i', alfa=.72, linha=.9, hachura=.16)
pe.por_dentro(S, [('dir', *gira_(esfera((0, 0, 0), (12., 8, 9.2), k=lambda z: 1 - .10 * z), -34, (-31.5, -146, 848)))], cor='saco_d', alfa=.76, linha=.9, hachura=.16); pe.por_dentro(S, [('fem', *gira_(esfera((0, 0, 0), (6.6, 6, 8.4), k=lambda z: 1 - .22 * z), 10, (-29.5, -152, 793.5)))], cor='saco_f', alfa=.90, linha=.9, hachura=.16)
cena.moldura(S.F, lados='cbed', amp=.02); S.salva('hernia', reduz=int(W * ESC))
anota('hernia', cam=np.array(cam, float), dir=G([-31.5, -152, 847]), fem=G([-29.5, -156, 794]), epig=G([-37, -157, 893]), lig=A * .62 + B * .38 + (0, -4, -6.), eias=A, osso=G([-134.5, -120, 899]), pubis=G([-7.4, -135, 797]), art=G([-52, -140, 752]), vei=G([-38, -150, 746]), bolsa=G([-6, -150, 735]))
