"""Corte anatômico pintado: acha o que está dentro de cada peça num plano e pinta como prancha (fibras, borda, luz)."""
import numpy as np, cv2, cena, pintura as P
G = np.array


class Plano:
    """plano sagital x = x0, olhado do lado esquerdo do corpo: frente à esquerda da folha"""
    def __init__(s, y0, y1, z0, z1, ppm, x0=0.):
        s.y0, s.z1, s.ppm, s.x0 = y0, z1, ppm, x0; s.W, s.H = int((y1 - y0) * ppm), int((z1 - z0) * ppm); yy, zz = np.meshgrid(y0 + (np.arange(s.W) + .5) / ppm, z1 - (np.arange(s.H) + .5) / ppm); s.Y, s.Z_ = yy, zz

    def px(s, y, z): return ((y - s.y0) * s.ppm, (s.z1 - z) * s.ppm)

    def dentro(s, v, f, x0=None):
        """máscara do que está dentro da malha fechada no plano (conta quantas faces o raio atravessa)"""
        import trimesh
        x = s.x0 if x0 is None else x0; k = 2; o = np.stack([np.full(s.Y[::k, ::k].size, x), s.Y[::k, ::k].ravel(), s.Z_[::k, ::k].ravel()], 1); m = trimesh.Trimesh(v, f, process=False); d = np.tile(G([[1., 0, 0]]), (len(o), 1)); _, r = m.ray.intersects_id(o, d, multiple_hits=True); n = np.bincount(r, minlength=len(o)) % 2
        q = n.reshape(s.Y[::k, ::k].shape).astype(np.float32); q = cv2.medianBlur((q * 255).astype(np.uint8), 5); return cv2.resize(q, (s.W, s.H), interpolation=cv2.INTER_CUBIC) > 127
