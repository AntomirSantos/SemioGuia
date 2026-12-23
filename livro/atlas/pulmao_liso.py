"""Pulmões com superfície lisa, sem as marcas das costelas: enche a peça em cubos de 3 mm, borra e refaz a pele. Gera pulmoes_lisos.npz"""
import numpy as np, trimesh
from scipy import ndimage as nd
from skimage import measure
L = np.load('pulmoes.npz'); o = {}
for e in 'ed':
    v, f = np.asarray(L['v' + e], float), np.asarray(L['f' + e]); g = trimesh.Trimesh(v, f, process=False).voxelized(3.).fill(); m = np.pad(g.matrix.astype(np.float32), 8); org = g.transform[:3, 3] - 8 * 3.
    m = nd.binary_closing(m > .5, iterations=5).astype(np.float32); b = nd.gaussian_filter(m, 2.6); V, F, _, _ = measure.marching_cubes(b, .44); V = V * 3. + org; o['v' + e] = V.astype(np.float32); o['f' + e] = F[:, ::-1].astype(np.int32); print(e, V.min(0).round(), V.max(0).round(), len(V), 'antes', v.min(0).round(), v.max(0).round())
np.savez('pulmoes_lisos.npz', **o)
