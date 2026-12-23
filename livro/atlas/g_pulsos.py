"""Pulsos arteriais: homem de frente com as artérias em transparência."""
from elenco import *
import cena
from arterias import arvore, por_cima
NV = int(os.environ.get('NV', 3)); W, H = 600, 1080; p = paciente(NV); de_pe(p, .30)
for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=(s * .27, .02, -1), antebraco=(s * .25, -.14, -1)); mao(p, l, (s * .14, -.14, -1), (-s * .10, -1, .16)); dedos(p, l, 10, (8, 8, 6, 0), abre=0)
S = cena_(W, H, (0, -60, 856), 0, 2, 972); ele(S, p, ('short',), oculos=True); S.pinta(luz=LZ_, amostras=16); a = arvore(p, 1.5); u = Vista(*S.cfg, S.W, S.H); u.raios(S.cam[0]['cam']); por_cima(S, a, .88, onde=(~((u.A[..., 2] > 1462) & (np.abs(u.A[..., 0]) < 90))).astype(np.float32)); S.salva('pulsos', reduz=int(W * ESC)); M = {k: v for k, v, f in a}
def perto(k, z=None, f=None): v = M[k]; q = np.quantile(v[:, 2], f) if z is None else z; return v[np.abs(v[:, 2] - q) < 14].mean(0)
anota('pulsos', carotida=perto('carotidaL', f=.50), braquial=perto('subclaviaR', f=.03), aorta=perto('FJ3427', f=.30), radial=perto('radialR', f=.15), ulnar=perto('ulnarR', f=.075), femoral=perto('femoralL', f=.765), popliteo=perto('femoralR', f=.09), tibial=perto('tibialL', f=.10), pedioso=perto('pediosoR', f=.02))
