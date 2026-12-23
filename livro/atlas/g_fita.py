"""Circunferência das panturrilhas: fita 10 cm abaixo da tuberosidade da tíbia, nos dois lados; perna esquerda inchada; o médico fecha a fita."""
from elenco import *
import cena, pe
from scipy.ndimage import gaussian_filter1d as gf
NV = int(os.environ.get('NV', 3)); W, H = 1020, 940; larg = 634.; mm = larg / W; p = mulher(NV); kn = {l: p.cab[p.ix[f'perna.{l}']] for l in 'LR'}; ZT = float(kn['L'][2]) - 42; ZF = ZT - 100
# inchaço: afasta a pele do eixo da perna esquerda (39 contra 36 cm)
zs = np.arange(60, 470, 10.); ex = np.array([pe.corte_membro(p, 'perna.L', z)[0][:2] for z in zs]); v = p.v0.astype(np.float64); m = (v[:, 0] > 10) & (v[:, 2] < 470) & (np.abs(v[:, 0]) < 200); cx, cy = np.interp(v[:, 2], zs, gf(ex[:, 0], 2)), np.interp(v[:, 2], zs, gf(ex[:, 1], 2)); g_ = P.sobe(v[:, 2], 62, 150) * (1 - P.sobe(v[:, 2], 395, 465)); fa = .088 + .035 * np.exp(-((v[:, 2] - 150) / 60) ** 2); v[:, 0] += np.where(m, (v[:, 0] - cx) * fa * g_, 0); v[:, 1] += np.where(m, (v[:, 1] - cy) * fa * g_, 0); p.v0 = v.astype(np.float32)
pe.esculpe(p, 'R', osso=.9); pe.esculpe(p, 'L', osso=.35); pe.joelho(p); de_pe(p, .30); quente = lambda A: P.sobe(A[..., 0], 5, 30) * P.sobe(A[..., 2], 50, 170) * (1 - P.sobe(A[..., 2], 370, 470))
S = cena_(W, H, (34., float(kn['L'][1]), 262.), 0, 4, larg); ela(S, p, (), cabelo=None, so=lambda q: (q.a0[:, 2] < 720) & (np.abs(q.a0[:, 0]) < 230), mais=pe.junta(pe.detalhes(p, mm), pe.relevo_joelho(p, mm), pe.tinge('#D8776A', .30, quente))); AN = {}
for l in 'LR':
    pc, mk, AN[l], pt = pe.fita(p, f'perna.{l}', ZF, cauda=118. if l == 'L' else 0., sobe=5.); S.objeto('fita' + l, pc, None, 'fita', corfun=mk(mm), hachura=.08, lapis=.05, linha=.9)
    if l == 'L': cau = pt
print('circunferências (mm):', {l: round(x) for l, x in AN.items()}, 'cauda', cau.round())
d = medico(NV); pousa(d, 'L', cau + G([-6, -3, 0]), (.25, -1, .12), (-1, .10, .02), (-1, .22, .42), folga=9, flex={'indicador': (30, 34, 12), 'medio': (38, 44, 16), 'anelar': (48, 54, 22), 'minimo': (54, 58, 24)}, polegar=(26, 14, 16, 8), ponta=True); so_antebraco(S, d, 'L', .55)
S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cd', amp=.03); S.salva('fita', reduz=int(W * ESC)); q = lambda l, z, i=90: p.ponto(f'perna.{l}', (lambda c, t, R, s: G([c[0] + R[i] * np.sin(t[i]), c[1] - R[i] * np.cos(t[i]), z]))(*pe.corte_membro(p, f'perna.{l}', z)))
anota('fita', cauda=cau, **{f'tub{l}': q(l, ZT) for l in 'LR'}, **{f'fita{l}': q(l, ZF) for l in 'LR'}, **{f'est{l}': q(l, ZF, 135) for l in 'LR'}, **{f'dir{l}': q(l, ZF, 45) for l in 'LR'}, **{f'panL{l}': q(l, 250, 135) for l in 'LR'})
