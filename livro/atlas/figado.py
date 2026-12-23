"""Junta os segmentos do fígado do acervo numa peça só, sem rachaduras."""
from tronco import *
import trimesh
from scipy import ndimage as nd
from skimage.measure import marching_cubes
ms=[trimesh.Trimesh(*malha(k),process=True) for k in FIGADO]; lo=np.min([m.bounds[0] for m in ms],0)-9; hi=np.max([m.bounds[1] for m in ms],0)+9; p=2.6; n=np.ceil((hi-lo)/p).astype(int); g=np.stack(np.meshgrid(*[np.arange(k) for k in n],indexing='ij'),-1).reshape(-1,3)*p+lo; oc=np.zeros(len(g),bool)
for m in ms:
    q=((g>m.bounds[0])&(g<m.bounds[1])).all(1); oc[np.nonzero(q)[0]]|=m.contains(g[q])
v=oc.reshape(n); v=nd.binary_closing(v,nd.generate_binary_structure(3,1),iterations=3); v=nd.binary_fill_holes(v); s=nd.gaussian_filter(v.astype(np.float32),1.0); V,F,_,_=marching_cubes(s,.5); V=V*p+lo; V=alisa(V,F[:,::-1],14); np.savez_compressed('figado.npz',v=V.astype(np.float32),f=F[:,::-1].astype(np.int32)); print('volume ml',v.sum()*p**3/1000,len(V))
