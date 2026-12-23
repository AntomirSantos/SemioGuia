"""Pulso radial: punho da paciente de palma para cima, polpas do indicador e do médio na artéria, polegar apoiado por trás."""
from elenco import *
import cena, cv2
from arterias import OSSO, cadeia
from gente import tubo
from pessoa import _nat
NV = int(os.environ.get('NV', 3)); W, H = 1040, 800; larg = 292.; CX = 24.
p = mulher(NV); membro(p, 'L', braco=(.2, .6, -.3), antebraco=(1, 0, 0)); mao(p, 'L', (1, .02, .02), (0, -1, 0)); dedos(p, 'L', {'indicador': (-10, -12, -6), 'medio': (-6, -10, -6), 'anelar': (-2, -8, -4), 'minimo': (2, -6, -2)}, (4, 2, 2, 0), abre=5)
w = p.junta('mao.L'); p.base = (p.base[0], p.base[1] - w); p.T = None
S = Palco(int(W * ESC), int(H * ESC), (CX, 0., 42.), (1, 0, 0), (0, 0, 1), larg, 5); ela(S, p, (), cabelo=None, so=so_braco('L', 1.05))
# artéria, osso e tendão, levados para este antebraço
A = [G(OSSO[k], float) for k in ('cotovelo', 'punho', 'dedo')]; B = [p.junta('antebraco.L'), p.junta('mao.L'), p.junta('medio3.L', True)]; leva_ = lambda v: cadeia(v.astype(float), A, B)
OS = ['FJ3277', 'FJ3286', 'FJ3278', 'FJ3268', 'FJ3283', 'FJ3257', 'FJ3285', 'FJ3276', 'FJ3261', 'FJ3284', 'FJ3240', 'FJ3243', 'FJ3246', 'FJ3249', 'FJ3252']; ra = leva_(cena.malha('FJ2242')[0]); x0 = np.quantile(ra[:, 0], [0, .02, .5, .98, 1]); print('radial x', x0.round())
def centro(v, n=16): b = np.linspace(v[:, 0].min(), v[:, 0].max(), n + 1); return G([v[(v[:, 0] >= b[i]) & (v[:, 0] <= b[i + 1])].mean(0) for i in range(n) if ((v[:, 0] >= b[i]) & (v[:, 0] <= b[i + 1])).any()])
art = centro(ra); fcr = centro(leva_(cena.malha('FJ1496M')[0])); print('art', art[-3:].round(), 'fcr', fcr[-4:].round())
# mão do médico
frente_ = lambda x, z: (lambda v: v[np.argsort(np.hypot(v[:, 0] - x, v[:, 2] - z))[:60]][:, 1].min())(p.pele()[0]); xa = -44.; za = float(np.interp(xa, art[:, 0], art[:, 2])); alvo = G([xa, frente_(xa, za), za]); print('alvo', alvo.round(), 'dorso', p.pele()[0][np.abs(p.pele()[0][:, 0] - xa) < 6][:, 1].max().round())
if '-m' not in sys.argv:
    d = medico(NV); membro(d, 'R', braco=(-.3, .2, 1), antebraco=(-.24, -.70, -.62)); mao(d, 'R', (-.20, -.95, -.20), (.0, .20, -.95)); dedos(d, 'R', {'indicador': (0, 0, 0), 'medio': (0, 0, 0), 'anelar': (62, 80, 34), 'minimo': (70, 84, 36)}, None, abre=1)
    for dd, x_ in (('indicador', .02), ('medio', -.10)): [_nat(d, f'{dd}{i}.R', q) for i, q in ((1, (x_, -.80 if dd == 'medio' else -.70, -.60 if dd == 'medio' else -.72)), (2, (x_ * .6, .20, -.98)), (3, (x_ * .3, .52, -.85)))]
    d.T = None; c = .5 * (d.junta('indicador3.R', True) + d.junta('medio3.R', True)); d.base = (d.base[0], d.base[1] + alvo + G([-4, -5, -10]) - c); d.T = None
    for _ in range(3): c1 = d.junta('polegar1.R'); q = G([-62., 57, -22]) - c1; q /= np.linalg.norm(q); [_nat(d, f'polegar{i}.R', q + G([0, o, 0])) for i, o in ((1, .10), (2, .02), (3, -.16))]; d.T = None
    print('polegar', [d.junta(f'polegar{i}.R').round().tolist() for i in (1, 2, 3)], d.junta('polegar3.R', True).round()); so_antebraco(S, d, 'R', .9, peso=.12)
S.pinta(luz=LZ_, amostras=16)
u = Vista(*S.cfg, S.W, S.H); Zp, _, _ = u.raios(S.cam[0]['cam']); livre = np.isfinite(Zp) & (np.nan_to_num(Zp, nan=-1e9) > np.nan_to_num(S.Z, nan=-1e9) - .8); X = (np.arange(S.W) + .5 - S.W / 2)[None] * S.vi.mm + CX; meio = P.sobe(X, -118, -70) * (1 - P.sobe(X, 30, 78))
def camada_(pecas, cor, alfa, linha=.8, hach=.15, m=None): c = cena.Camada(); [c.junta(n, v, f, 0) for n, v, f in pecas]; c.fecha(); Z, N, I = cena.mapas(S.vi, c); a = (alfa * P.borra(livre.astype(np.float32), 1.2) * (meio if m is None else m) * (I >= 0)).astype(np.float32); cena.pinta(S.F, S.vi, Z, N, I, c.nomes, lambda n: cor, alfa=a, hachura=hach, linha=linha)
camada_([(k, leva_(cena.malha(k)[0]), cena.malha(k)[1]) for k in OS], 'osso', .42)
q = fcr[fcr[:, 0] > -120]; cz, cy_ = np.polyfit(q[:, 0], q[:, 2], 2), np.polyfit(q[:, 0], q[:, 1], 1); xs = np.linspace(-124, 16, 9); v, f = tubo(np.stack([xs, np.polyval(cy_, xs) - 2, np.polyval(cz, xs)], 1), [2.8] * 3, [2.2] * 3, n=120, lados=14); camada_([('tendao', v, f)], 'cartilagem', .80, m=P.sobe(X, -112, -74) * (1 - P.sobe(X, -2, 16)))
a_ = np.vstack([art[art[:, 0] < -2], G([[8., art[-1, 1], art[-1, 2] + 1.5]])]); v, f = tubo(a_, [2.9, 2.7, 2.5], [2.9, 2.7, 2.5], n=160, lados=16); camada_([('radial', v, f)], 'arteria', .97, 1., m=1 - P.sobe(X, -6, 8))
# polegar escondido atrás do punho: contorno tracejado
if '-m' not in sys.argv:
    t0 = d.junta('polegar3.R', True); r_ = 10.4; a1 = G([t0[0] + 1.5, 0, 36.]); b1 = G([t0[0] - 3.5, 0, 1.]); u1 = (b1 - a1) / np.linalg.norm(b1 - a1); v1 = G([-u1[2], 0, u1[0]]); arco = [b1 + r_ * (np.cos(t) * v1 + 1.12 * np.sin(t) * u1) for t in np.linspace(0, np.pi, 40)]; c_ = np.vstack([[a1 + r_ * v1], arco, [a1 - r_ * v1]]); c_ = np.vstack([np.linspace(c_[0], c_[1], 30)[:-1], c_[1:-1], np.linspace(c_[-2], c_[-1], 30)[1:]]); c_ = S.vi.pixel(c_).astype(np.float32); m = np.zeros((S.H, S.W), np.uint8); cv2.fillPoly(m, [np.round(c_ * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c_, axis=0), axis=1))]; L = np.zeros((S.H, S.W), np.uint8); e = S.W / 1040.
    for a0 in np.arange(0, s_[-1], 17 * e): k = (s_ >= a0) & (s_ <= a0 + 10 * e); (cv2.polylines(L, [np.round(c_[k] * 16).astype(np.int32)], False, 255, max(1, int(round(2.6 * e))), cv2.LINE_AA, 4) if k.sum() > 1 else None)
    on = P.borra(livre.astype(np.float32), 1.); t = (P.borra(m.astype(np.float32) / 255, 1.5) * on * .20)[..., None]; S.F.img = S.F.img * (1 - t * (1 - P.hexa('#A8623F'))); a = (L.astype(np.float32) / 255 * on * .92)[..., None]; S.F.img = S.F.img * (1 - a) + P.hexa('#7A2E1E') * a; yy, xx = np.nonzero((m > 0) & livre); k = xx.argmin() if len(xx) else 0; pol = S.vi.c + 0 if not len(xx) else None; print('polegar atras px', len(xx), xx.mean() / S.W if len(xx) else 0, yy.max() / S.H if len(xx) else 0); json.dump([float(xx.mean() / S.W), float(yy.max() / S.H)] if len(xx) else [0, 0], open(PL + '/pulso-pol.json', 'w'))
cena.moldura(S.F, lados='edcb', amp=.035); S.salva('pulso', reduz=int(W * ESC)); zt = lambda x: float(np.interp(x, art[:, 0], art[:, 2])); anota('pulso', artesq=G([-106, -40, zt(-106)]), alvo=alvo, dedo=d.junta('medio3.R', True), pol=G([t0[0] - 3, 0, 3.]), sulco=G([-12., -40, .5 * (zt(-12) + float(np.polyval(cz, -12)))]))
