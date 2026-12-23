"""Isquemia aguda: pé pálido que ainda se move (dormente além dos dedos) e perna perdida (livedo fixo, dedos escuros, imóvel)."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 780, 860; larg = 420.; mm = larg / W; AZ, EL = -52, 13
def pessoa(ang): p = paciente(NV); pe.esculpe(p); pe.joelho(p); [membro(p, l, coxa=(-s * .012, -.02, -1), perna=(s * .008, .035, -1), pe=(s * .16, -1, -.42)) for l, s in (('L', 1), ('R', -1))]; p.dobra('pe.R', ('x', ang)) if ang else None; return p
anel = pe.anel; baixo = lambda z0, z1: (lambda A: 1 - P.sobe(A[..., 2], z0, z1)); p = pessoa(0 if q == 'salva' else -7); so = lambda p: (p.a0[:, 0] < 0) & (p.a0[:, 2] < 520); C0 = (-186., -26., 178.); S = cena_(W, H, C0, AZ, EL, larg)
if q == 'salva': mais = pe.junta(pe.detalhes(p, mm, cor_unha='#E9E3E6', veia=.6), pe.tinge('#E6E2E6', .95, baixo(150, 400)), lambda C, T, A, sk: C + (1 - C) * (.34 * baixo(150, 380)(A) * sk)[..., None], anel((0, 1, -.35), -32., '#1F4FA3', 78))
else:
    dedo = lambda A: 1 - P.sobe(A[..., 1] + .25 * (A[..., 0] + 200), -84, -40); mais = pe.junta(pe.detalhes(p, mm, cor_unha='#8C7A8C', veia=0), pe.tinge('#D3CAD6', .95, baixo(170, 400)), pe.marmore('#6E4A82', .52, baixo(230, 380), 21., .24, 4), pe.marmore('#8E5478', .26, baixo(200, 360), 12., .22, 9), pe.tinge('#6B5674', .62, dedo), pe.tinge('#4A3A4E', .42, lambda A: 1 - P.sobe(A[..., 1] + .25 * (A[..., 0] + 200), -112, -84)), anel((0, .05, 1), 318., '#B93526', 380))
ele(S, p, (), oculos=False, so=so, mais=mais); S.pinta(luz=LZ_, amostras=16)
if q == 'salva':
    dono = np.isfinite(S.Z)
    for ang in (17, -21):
        g = pessoa(ang); v, f = g.pele(); m = (g.a0[:, 0] < 0) & (g.a0[:, 2] < 150); f2 = f[m[f].all(1)]; c = Camada().junta('pele', v, f2, 0, g.a0).fecha(); vi = S.vi; Z, N, I = cena.mapas(vi, c); al = np.where(dono, 0, .34) * (1 - P.sobe(vi.A[..., 2], 95, 140)); cena.pinta(S.F, vi, Z, N, I, c.nomes, 'pele', alfa=np.nan_to_num(al).astype(np.float32), hachura=.10, lapis=.05, linha=.7);
cena.moldura(S.F, lados='c', amp=.03); S.salva('isq-' + q, reduz=int(W * ESC)); anota('isq-' + q, tor=p.junta('pe.R'), lat=p.ponto('pe.R', G([-212, 60, 76])), ponta=p.junta('artelhos.R', True), dorso=p.ponto('pe.R', G([-215, -50, 46])), canela=p.ponto('perna.R', G([-190, 0, 250])), anel=p.ponto('perna.R', G([-215, 40, 318])))
