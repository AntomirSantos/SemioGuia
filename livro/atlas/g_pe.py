"""Arco do pé com o peso do corpo em cima: normal, plano e cavo. Pé direito visto pelo lado de dentro."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 640, 352; larg = 300.; mm = larg / W; p = paciente(NV)
pe.esculpe(p, 'R', arco={'normal': 0, 'plano': -1, 'cavo': 1.75}[q]); de_pe(p, .16); apoia(p, 0)
v = p.pele()[0]; m = (p.a0[:, 0] < 0) & (p.a0[:, 2] < 60); lo, hi = v[m].min(0), v[m].max(0); c = .5 * (lo + hi); r, u = olha(90, 0); S = Palco(int(W * ESC), int(H * ESC), (float(c[0]), float(c[1]), 56.), r, u, larg, 5)
ele(S, p, (), oculos=False, so=lambda p: (p.a0[:, 0] < 0) & (p.a0[:, 2] < 420), mais=pe.detalhes(p, mm)); S.pinta(luz=LZ_, amostras=16)
# chão: linha e lavado claro, com a sombra do contato
F = S.F.img; h, w = F.shape[:2]; k = w / W; y0 = int(round(h / 2 + 56 / mm * k)); yy = np.arange(h)[:, None] * np.ones((1, w)); on = np.isfinite(S.Z); nz = P.ruido(h, w, 60 * k, 3, 4); d = (yy - y0) * mm / k
a = np.where(d >= 0, .62 * np.exp(-(d / 13.) ** 1.6) * (.75 + .5 * nz), 0) * ~on; F[:] = F * (1 - a[..., None]) + P.hexa('#D9BE97') * a[..., None]
col = P.borra(on[max(y0 - int(16 * k / mm), 0):y0].any(0).astype(np.float32)[None], 9 * k)[0]; s = np.where(d >= 0, .55 * np.exp(-(d / 5.5) ** 1.5), 0) * col * ~on; F[:] = F * (1 - s[..., None] * (1 - P.hexa('#8A6A4C')))
l = np.exp(-((d + .1) / (.55 + .35 * nz)) ** 2) * ~on * .85; F[:] = F * (1 - l[..., None]) + P.hexa('#6B4A34') * l[..., None]
cena.moldura(S.F, lados='c', amp=.035); S.salva('pe-' + q, reduz=int(W * ESC))
# borda do arco: o canto de dentro e de baixo de cada fatia do pé
ys = np.linspace(hi[1] - .13 * (hi[1] - lo[1]), hi[1] - .70 * (hi[1] - lo[1]), 26); arco = []
for y in ys: z = v[m & (np.abs(v[:, 1] - y) < 5) & (v[:, 2] < 60)]; z = z[z[:, 0] > np.median(z[:, 0])]; b = z[np.argmax(z[:, 0] - 1.15 * z[:, 2])]; arco.append([float(b[0]), float(y), float(b[2])])
arco = np.array(arco); arco[:, 2] = np.convolve(np.pad(arco[:, 2], 2, mode='edge'), np.ones(5) / 5, 'valid'); print('altura do arco', arco[:, 2].max().round(1), 'pontas', arco[[0, -1], 2].round(1)); anota('pe-' + q, c=c, calc=G([c[0], hi[1], 0]), ponta=G([c[0], lo[1], 0]), arco=arco)
