"""Constrói os dois pulmões: espaço dentro das costelas, acima do diafragma e fora do mediastino.
Limites: ápice acima da clavícula; borda inferior na 6ª costela (hemiclavicular), 8ª (axilar média), 10ª (paravertebral);
incisura cardíaca à esquerda entre a 4ª e a 6ª cartilagem."""
import sys, json, numpy as np, time
sys.path.insert(0, '.')
from raios import *
from scipy import ndimage as nd
from scipy.spatial import ConvexHull
from skimage.measure import marching_cubes
from skimage.draw import polygon2mask
d = json.load(open('indice.json')); el, _ = listas(); P = 2.0
lo = np.array([-152., -222., 1000.]); hi = np.array([152., 10., 1372.]); n = np.ceil((hi - lo) / P).astype(int)
def V(f): return le_obj(f'{OBJ}/{f}.obj')
def ach(*ks): return [k for k, v in d.items() if all(q in v['n'].lower() for q in ks)]
def acha1(nome): return [k for k, v in d.items() if v['n'].lower() == nome.lower()][0]
ordn = ['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
cost = {(l, i + 1): acha1(f'{l} {o} rib') for l in ('left', 'right') for i, o in enumerate(ordn)}
cart = {(l, i + 1): acha1(f'{l} {o} costal cartilage') for l in ('left', 'right') for i, o in enumerate(ordn[:7])}
def pontos(fs, passo=1.6):
    """amostra a superfície das peças"""
    out = []
    for f in fs:
        v, t = V(f); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; out.append(v)
        ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; k = np.repeat(np.arange(len(t)), np.minimum(np.ceil(ar / passo ** 2).astype(int), 60))
        r = np.random.default_rng(0); u, w = r.random(len(k)), r.random(len(k)); s = u + w > 1; u[s], w[s] = 1 - u[s], 1 - w[s]
        out.append(a[k] + (b[k] - a[k]) * u[:, None] + (c[k] - a[k]) * w[:, None])
    return np.vstack(out)
gaiola = pontos(list(cost.values()) + list(cart.values()) + ['FJ3178'] + ach('manubrium') + ach('thoracic vertebra'))
dentro = np.zeros(n, bool)
for k in range(n[2]):
    z = lo[2] + (k + .5) * P; q = gaiola[np.abs(gaiola[:, 2] - z) < 8][:, :2]
    if len(q) < 20: continue
    h = q[ConvexHull(q).vertices]; dentro[:, :, k] = polygon2mask(n[:2], (h - lo[:2]) / P - .5)
# encolhe a espessura da parede (costela + pleura) no plano horizontal
raio = int(round(6 / P)); yy, xx = np.mgrid[-raio:raio + 1, -raio:raio + 1]; disco = (yy ** 2 + xx ** 2 <= raio ** 2)[:, :, None]
dentro = nd.binary_erosion(dentro, disco)
def ocupa(pts, folga, enche=True):
    m = np.zeros(n, bool); i = np.floor((pts - lo) / P).astype(int); ok = ((i >= 0) & (i < n)).all(1); i = i[ok]; m[i[:, 0], i[:, 1], i[:, 2]] = True
    m = nd.binary_closing(np.pad(m, 4), iterations=3)[4:-4, 4:-4, 4:-4]
    if enche:
        for k in range(n[2]): m[:, :, k] = nd.binary_fill_holes(m[:, :, k])
    return nd.binary_dilation(m, iterations=max(1, int(round(folga / P))))
cor = ocupa(pontos([f for f in el['heart'] if 'arter' not in d[f]['n'].lower() and 'vein' not in d[f]['n'].lower()] + ['FJ2428']), 4)
vasos = ocupa(pontos(['FJ3413', 'FJ3411', 'FJ2966', 'FJ3645', 'FJ3482', 'FJ3583', 'FJ3417', 'FJ3483', 'FJ3564', 'FJ3441', 'FJ1931'] + ach('trachea') + ach('esophagus')), 3)
col = ocupa(pontos(ach('thoracic vertebra')), 2)
X, Y, Z = np.meshgrid(*[lo[i] + (np.arange(n[i]) + .5) * P for i in range(3)], indexing='ij')
# diafragma: só acima da cúpula
dv = pontos(['FJ3131'], 1.2); teto = np.full(n[:2], -1e9); i = np.floor((dv[:, :2] - lo[:2]) / P).astype(int); ok = ((i >= 0) & (i < n[:2])).all(1)
np.maximum.at(teto, (i[ok, 0], i[ok, 1]), dv[ok, 2]); teto = nd.grey_closing(teto, size=(5, 5))
acima = Z > teto[:, :, None] + 1
# plano da borda inferior: 6ª costela na hemiclavicular, 8ª na axilar média, 10ª paravertebral
def em(fs, cond):
    q = pontos(fs); q = q[cond(q)]; return q.mean(0)
hc = 76.
a = em([cart['left', 6], cost['left', 6]], lambda q: (np.abs(q[:, 0] - hc) < 5) & (q[:, 1] < -130))
yax = -100.
b = em([cost['left', 8]], lambda q: np.abs(q[:, 1] - yax) < 6); c = em([cost['left', 10]], lambda q: q[:, 0] < 45)
print('6ª na hemiclavicular', a.round(), '| 8ª na axilar', b.round(), '| 10ª paravertebral', c.round())
nv = np.cross(b - a, c - a); nv /= nv[2]
inf = lambda x, y: a[2] - (nv[0] * (np.abs(x) - a[0]) + nv[1] * (y - a[1]))
borda = Z > inf(X, Y)
livre = dentro & acima & borda & ~cor & ~vasos & ~col
# o pulmão fica sempre atrás dos ossos da frente: superfície interna deles, interpolada nos espaços intercostais
fr = pontos(list(cart.values()) + list(cost.values()) + ['FJ3178'] + ach('manubrium') + ach('clavicle'), 1.2); fr = fr[fr[:, 1] < -92]
yf = np.full((n[0], n[2]), -1e9); i = np.floor((fr[:, [0, 2]] - lo[[0, 2]]) / P).astype(int); ok = ((i >= 0) & (i < n[[0, 2]])).all(1); np.maximum.at(yf, (i[ok, 0], i[ok, 1]), fr[ok, 1])
tem = yf > -1e8; peso = nd.gaussian_filter(tem.astype(float), 5); media = nd.gaussian_filter(np.where(tem, yf, 0), 5) / np.maximum(peso, 1e-6); yf = np.where(tem, np.maximum(yf, media - 2), media); yf[peso < 1e-4] = -1e9
yf = nd.gaussian_filter(np.maximum(yf, -230), 1.2); livre &= Y > yf[:, None, :] + 2
# mediastino: reflexão anterior quase na linha média entre a 2ª e a 4ª cartilagem e abrindo acima e abaixo
z2 = em([cart['left', 2]], lambda q: q[:, 0] < 22)[2]; z4 = em([cart['left', 4]], lambda q: q[:, 0] < 24)[2]; z6 = em([cart['left', 6]], lambda q: q[:, 0] < 40)[2]
print('z das cartilagens junto ao esterno: 2ª', round(z2), '4ª', round(z4), '6ª', round(z6))
frente = Y < -125
esq = np.interp(Z, [z6 - 12, z6 + 6, (z4 + z6) / 2, z4 - 4, z4 + 6, z2, z2 + 25, z2 + 60, z2 + 85], [50, 52, 44, 24, 6, 4, 14, 26, 30])
dirt = np.interp(Z, [z6 - 12, z6, z4, z2, z2 + 25, z2 + 60, z2 + 85], [18, 8, 5, 4, 14, 26, 30])
livre &= np.where(frente, (X > esq) | (X < -dirt), np.abs(X) > 11)
out = {}
for nome, lado in (('esquerdo', X > 0), ('direito', X < 0)):
    m = nd.binary_opening(livre & lado, iterations=1); r, k = nd.label(m); m = r == (1 + np.argmax(nd.sum(m, r, range(1, k + 1))))
    g = nd.gaussian_filter(np.pad(m, 6).astype(np.float32), 1.6); v, f, _, _ = marching_cubes(g, .5); v = (v - 6 + .5) * P + lo
    v = alisa(v, f, 12); out[nome] = (v, f); print(nome, 'volume', round(m.sum() * P ** 3 / 1e6, 2), 'L', 'z', v[:, 2].min().round(), v[:, 2].max().round(), 'faces', len(f))
np.savez_compressed('pulmoes.npz', ve=out['esquerdo'][0], fe=out['esquerdo'][1], vd=out['direito'][0], fd=out['direito'][1])
