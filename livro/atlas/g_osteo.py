"""Joelho direito: inchaço dentro da junta (borda nítida, em ferradura) e ao redor dela (passa da margem e some aos poucos)."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 780, 740; larg = 330.; mm = larg / W; p = paciente(NV); pe.joelho(p, 'R', .8 if q == 'dentro' else 1.); x0, zp, zt, y0 = pe._pat(p, 'R'); ZJ = zp - 23
def suave(*r): r = np.stack(r); return -np.log(np.exp(-r * 9).sum(0)) / 9
def campo(X, Z):
    if q == 'dentro': return suave(np.sqrt((X / 47) ** 2 + ((Z - zp - 50) / 38) ** 2), np.sqrt(((X - 37) / 17) ** 2 + ((Z - zp - 4) / 36) ** 2), np.sqrt(((X + 37) / 17) ** 2 + ((Z - zp - 4) / 36) ** 2), np.sqrt((X / 36) ** 2 + ((Z - zp - 10) / 27) ** 2))
    u, w = X - 12, Z - (ZJ - 58); return np.sqrt(((u - .12 * w) / 38) ** 2 + (w / 84) ** 2)
v = p.v0.astype(np.float64); a = p.a0; m = (a[:, 0] < -20) & (a[:, 1] < y0 + 12); r = campo(a[:, 0] - x0, a[:, 2]); alt = (9.5 * (1 - P.sobe(r, .55, 1.08)) if q == 'dentro' else 10. * np.exp(-(r / .72) ** 2)); v[:, 1] -= np.where(m, alt, 0); p.v0 = v.astype(np.float32)
[membro(p, l, coxa=(-s * .012, -.02, -1), perna=(s * .008, .02, -1), pe=(s * .16, -1, -.42)) for l, s in (('L', 1), ('R', -1))]
def tinta(C, T, A, sk):
    C_ = C
    X, Z = A[..., 0] - x0, A[..., 2]; m = sk & (A[..., 1] < y0 + 6); r = campo(X, Z)
    if q == 'dentro': r = r + .05 * (P.ruido(*r.shape, 26 / mm, 2, 3) - .5); w = (1 - P.sobe(r, .90, 1.0)) * m; pat = 1 - P.sobe(np.sqrt((X / 23) ** 2 + ((Z - zp) / 24) ** 2), .82, 1.05); w = w * (1 - .92 * pat); C = C * (1 - (.50 * w)[..., None] * (1 - P.hexa('#DA6E5F'))); b = np.exp(-((r - .985) / .030) ** 2) * m * .62; C = C * (1 - b[..., None] * (1 - P.hexa('#A33A30'))); C = pe._relevo(C, P.borra(np.where(m, 9 * (1 - P.sobe(r, .55, 1.05)), 0).astype(np.float32), 1.6 / mm) / mm, .20)
    else: w = np.exp(-(r / .78) ** 2) * m; C = C * (1 - (.66 * w)[..., None] * (1 - P.hexa('#DA6E5F'))); C = pe._relevo(C, P.borra(np.where(m, 9 * np.exp(-(r / .75) ** 2), 0).astype(np.float32), 3 / mm) / mm, .24)
    return np.where(sk[..., None], np.clip(C, 0, 1), C_).astype(np.float32)
C0 = (float(x0) - 18, float(y0), float(ZJ) + (12 if q == 'dentro' else -52)); S = cena_(W, H, C0, 0, 5, larg); ele(S, p, (), oculos=False, so=lambda p: (p.a0[:, 0] < 0) & (p.a0[:, 2] < 760) & (p.a0[:, 2] > 230), mais=pe.junta(pe.relevo_joelho(p, mm, 'R', .20), pe.anel((0, 0, 1), ZJ, '#0F4C5C', 900, esp=.8, passo=8.)))
d = medico(NV); K = lambda x, z: pe.na_pele(p, x, z)
if q == 'dentro': t = K(x0 - 40, zp + 72); pe.dedo_em(d, 'R', t, (.80, .10, .28), (.10, .92, -.36), (.90, .10, .34), aponta=(.90, .34, .06), folga=(-2, -7, 0))
else: t = K(x0 - 8, ZJ - 128); pe.dedo_em(d, 'R', t, (.80, .10, .34), (.10, .92, -.36), (.90, .10, .24), aponta=(.88, .34, .16), folga=(-2, -7, 0))
so_antebraco(S, d, 'R', .8); S.pinta(luz=LZ_, amostras=16); lv, A = pe.livre_de(S); pe.por_dentro(S, pe.ossos(p, 'R'), alfa=.36, livre=lv); S.F.img = tinta(S.F.img, None, np.nan_to_num(A), lv).astype(S.F.img.dtype)
cena.moldura(S.F, lados='cbe', amp=.035); S.salva('osteo-' + q, reduz=int(W * ESC)); anota('osteo-' + q, junta=K(x0 + 44, ZJ), juntaE=K(x0 - 44, ZJ), dedo=d.junta('indicador3.R', True), borda=K(x0 + 40, zp + 72) if q == 'dentro' else K(x0 + 40, ZJ - 130), topo=K(x0, zp + 88) if q == 'dentro' else K(x0 + 12, ZJ - 30), meio=K(x0 + 24, zp + 58) if q == 'dentro' else K(x0 + 18, ZJ - 60))
