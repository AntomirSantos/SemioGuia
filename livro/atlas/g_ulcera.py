"""Feridas da perna: arterial (pontas e apoios) e venosa (acima do tornozelo, por dentro)."""
from elenco import *
import cena, pe
q = sys.argv[1]; NV = int(os.environ.get('NV', 3)); W, H = 780, 700; larg = 330.; mm = larg / W; ho = q == 'arterial'
p = paciente(NV) if ho else mulher(NV); pe.esculpe(p); j = p.cab[p.ix['pe.R']]
if ho:
    S = cena_(W, H, (float(j[0]), float(j[1]) - 54, 122.), -90, 13, larg)
    mais = pe.junta(pe.detalhes(p, mm), pe.tinge('#EADBD6', .55, lambda A: 1 - P.sobe(A[..., 2], 40, 210)), pe.ferida((-223, -131, 17), (-.45, -.80, .30), (8.5, 7.5), 'arterial', 1.3, mm), pe.ferida((-275.5, -40, 21), (-1, .05, .15), (12.5, 9.), 'arterial', 2.1, mm), pe.ferida((-203, 86, 27), (-.86, .50, .05), (14, 12.), 'arterial', 4.4, mm)); ele(S, p, (), oculos=False, so=lambda p: p.a0[:, 0] < 0, mais=mais); pt = dict(dedos=(-223, -131, 17), borda=(-275, -40, 21), calcanhar=(-203, 86, 27))
else:
    S = cena_(W, H, (float(j[0]), float(j[1]) - 50, 122.), 90, 7, larg); c = (-93, 22, 150); nz = lambda A: P.ruido(*A.shape[:2], 34 / mm, 3, 21)
    mais = pe.junta(pe.detalhes(p, mm), pe.tinge('#A5694A', .62, lambda A: P.sobe(A[..., 0], -150, -112) * P.sobe(A[..., 2], 66, 118) * (1 - P.sobe(A[..., 2], 172, 232)) * np.clip(.35 + 1.15 * nz(A), 0, 1)), pe.tinge('#8A5136', .40, lambda A: np.exp(-(((A[..., 1] - 22) / 40) ** 2 + ((A[..., 2] - 146) / 34) ** 2)) * P.sobe(A[..., 0], -140, -110) * np.clip(1.5 * nz(A), 0, 1)), pe.ferida(c, (1, 0, .02), (25, 18.), 'venosa', 1.1, mm)); ela(S, p, (), cabelo=None, so=lambda p: p.a0[:, 0] < 0, mais=mais); pt = dict(ferida=c, escura=(-100, 52, 192), osso=(-96, 24, 82))
S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='c', amp=.045); S.salva('ulcera-' + q, reduz=int(W * ESC)); anota('ulcera-' + q, **{k: p.ponto('pe.R' if v[2] < 60 else 'perna.R', G(v, float)) for k, v in pt.items()})
