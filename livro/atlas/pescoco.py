"""Leva a anatomia do BodyParts3D (pescoço e alto do tórax) para o paciente em pose: altura, profundidade por nível e pesos da pele mais próxima."""
import numpy as np
from cena import malha
from gente import tubo
G = np.array


def _perfil(q, zs, x=8., meia=7.):
    f, b = [], []
    for z in zs: m = (np.abs(q[:, 0]) < x) & (np.abs(q[:, 2] - z) < meia); f.append(q[m, 1].min()); b.append(q[m, 1].max())
    return G(f), G(b)


class Alinha:
    """correspondência de pele a pele: a mesma fração de profundidade em cada nível. sobe: quanto o pescoço dele é mais alto (mm)"""
    def __init__(s, p, sobe=40., topo=49.):
        zb = np.arange(1180., 1401., 10.); s.zb = zb; s.sobe, s.topo = sobe, topo; s.p = p; bp, _ = malha('FJ2810'); s.fb, s.bb = _perfil(bp, zb); s.fm, s.bm = _perfil(p.a0, zb + sobe)
        k = np.ones(3) / 3; s.fb, s.bb, s.fm, s.bm = (np.r_[a[0], np.convolve(a, k, 'valid'), a[-1]] for a in (s.fb, s.bb, s.fm, s.bm))
    def __call__(s, v):
        v = np.asarray(v, float); z = np.clip(v[:, 2], 1180, 1400); fb, bb, fm, bm = (np.interp(z, s.zb, a) for a in (s.fb, s.bb, s.fm, s.bm)); t = (v[:, 1] - fb) / (bb - fb); y = fm + t * (bm - fm)
        dz = np.interp(v[:, 2], [1180, 1400, 1640], [s.sobe, s.sobe, s.topo]); return np.stack([v[:, 0], y, v[:, 2] + dz], 1)
    def pose(s, v):
        """do BodyParts3D para o espaço da cena"""
        r = s(v); wi, wp = s.p.perto(r); return s.p.leva(r, wi, wp)


def lado(v, f, cond):
    m = cond(v)[f].all(1); f = f[m]; u, i = np.unique(f, return_inverse=True); return v[u], i.reshape(f.shape)


JUG = [(-19, -121, 1318), (-24, -119, 1338), (-28, -114, 1360), (-32, -107, 1388), (-36, -100, 1418), (-39, -92, 1450), (-39, -86, 1482)]


def pecas(al):
    """clavículas, esterno, esternocleidomastóideo direito, átrio direito, veia cava superior e jugular interna direita, já na pose"""
    P = lambda k, c=None: (lambda v, f: (al.pose(v), f))(*(lado(*malha(k), c) if c else malha(k)))
    return dict(clav=P('FJ3362'), clavE=P('FJ3237'), manu=P('FJ3290'), corpo=P('FJ3178'), mus=P('FJ1595', lambda v: v[:, 0] < 4), atrio=P('FJ2439'), vcs=P('FJ3645'), bra=P('FJ3583'), jug=(lambda v, f: (al.pose(v), f))(*tubo(JUG, [6.2, 6.4, 6.6, 6.4, 6.2, 6., 5.6], [6.2, 6.4, 6.6, 6.4, 6.2, 6., 5.6], eixo=(0., 900.), n=70, lados=22)))
