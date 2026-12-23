"""Três desenhos de perda de sensibilidade sobre o mesmo corpo: bota e luva, linha no tronco, meio corpo."""
from elenco import *
import cena, cv2
NV = int(os.environ.get('NV', 3)); W, H = 520, 900; p = paciente(NV); de_pe(p, .30)
for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .30, .02, -1), antebraco=(s * .26, -.16, -1)); mao(p, l, (s * .14, -.16, -1), (-s * .10, -1, .16)); dedos(p, l, 10, (8, 8, 6, 0), abre=0)
S = cena_(W, H, (0, -60, 852), 0, 2, 1010); ele(S, p, ('short',), oculos=False); S.pinta(luz=LZ_, amostras=16)
c = S.cam[0]['cam']; vi = Vista(*S.cfg, S.W, S.H); Z, N, I = vi.raios(c); A = vi.A; cheio = (I >= 0) & (Z > S.Z - 1.5); x, y, z = A[..., 0], A[..., 1], A[..., 2]
R0 = {q: p.cab[p.ix[q]] for q in ('braco.L', 'antebraco.L', 'mao.L', 'pe.L', 'perna.L')}; print({k: v.round().tolist() for k, v in R0.items()})
def seg(a, b):   # distância ao osso e fração ao longo dele, espelhando para o lado esquerdo
    q = np.stack([np.abs(x), y, z], -1) - a; d = b - a; t = (q @ d) / (d @ d); return np.linalg.norm(q - np.clip(t, 0, 1)[..., None] * d, axis=-1), t
eb, om, pu = R0['antebraco.L'], R0['braco.L'], R0['mao.L']; d1, t1 = seg(om, eb); d2, t2 = seg(eb, pu); ponta = p.cab[p.ix['medio3.L']]; d3, t3 = seg(pu, ponta); braco_ = (np.minimum(np.minimum(d1, d2), d3) < 78) & (np.abs(x) > 175)
r = P.ruido(S.H, S.W, 40 * S.e, 3) if hasattr(P, 'ruido') else 0
suave = lambda f, w=5.: P.sobe(f + 0 * r, -w, w)
AL = {'bota': np.maximum(suave(318 - z) * ~braco_, suave((t2 - .93) * 250) * (braco_ & (t2 > .5))), 'linha': suave(1078 - z) * ~braco_, 'meio': suave((np.arange(S.W)[None] + .5 - S.W / 2) * vi.mm * np.ones((S.H, 1)), 2.)}
base = S.F.img.copy(); cor_ = P.hexa('#D8483A')
for k, a in AL.items():
    a = np.where(cheio, np.clip(a, 0, 1), 0).astype(np.float32); a = a * np.where(np.isin(I, [i for i, n in enumerate(c.nomes) if n in ('cabelo', 'fios')]), 0, 1); a = cv2.GaussianBlur(a, (0, 0), .8 * S.e); lum = base.mean(2, keepdims=True) / 235.; lum = lum if base.max() > 2 else base.mean(2, keepdims=True) / .92
    al = .54 * a[..., None]; S.F.img = base * (1 - al) + (cor_ * np.clip(lum, .25, 1.05)) * al; S.salva('sens-' + k, reduz=int(W * ESC))
dz = float(p.junta('torax')[2] - p.cab[p.ix['torax']][2]); dp = float(p.junta('perna.L')[2] - p.cab[p.ix['perna.L']][2]); anota('sens', linha=G([0, -118, 1078 + dz]), bota=G([75, -40, 318 + dp]))
