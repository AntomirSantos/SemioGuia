"""O ouvido direito em corte frontal: da orelha à cóclea (figura 56). O fundo do ouvido está ampliado em relação à orelha."""
import sys
from fatia import *
import orelha
from raios import Camada
P.CORES.update({'ouvido_i': ['#E3DDF0', '#C3B8DC', '#9D8FC0', '#6F6292', '#453B60'], 'cavum': ['#F6DCD2', '#E6BDAF', '#C79384', '#8F6256', '#573A33'], 'martelo': ['#FFFAEC', '#F6EACC', '#E2CFA2', '#B59D6C', '#756340'], 'timpano': ['#FBEDE6', '#EFD3CB', '#D8ABA3', '#A3766F', '#664641'], 'pele_o': ['#FCE3D2', '#F6CDB3', '#E6AD8D', '#BC8063', '#7F523C']})


def ouvido(nome='i56', W=1000, H=660):
    s = Fatia(W, H, 150., (36., 1.)); s.lob = 2.2; g = s.ruido(9, 3, 4)
    # osso temporal em corte
    O = s.poli([(9.5, 48), (15, 48), (17.5, 32), (23, 26.5), (34, 26.5), (47, 28), (57, 33.5), (68, 31.5), (82, 25.5), (99, 21), (112, 19), (112, -13), (98, -17), (88, -15.5), (79, -20), (66, -21), (54, -24), (42, -21), (31, -14.5), (22, -10.5), (15.5, -10), (14, -5), (14.5, 6), (12, 12), (9.5, 26)]); O = O & (s.X < 109 + 3 * g)
    can = [(-3, -1.4), (6, .4), (14, 2.4), (24, 2.2), (34.4, .2)]; rc = [5.6, 4.5, 4.2, 3.9, 5.6]; T = [(31.6, 7.4), (35.8, 2.6), (38.2, -1.6), (38.6, -4.4), (39.4, -7.4)]
    conduto = s.tubo(can, rc) & (s.X < 33 + 7.8 * np.clip((7.4 - s.Y) / 14.8, 0, 1)); media = s.poli([(31.8, 8), (30.4, 13), (32.6, 19.4), (39, 22), (46.5, 20.6), (50.4, 14.6), (49.6, 6), (50.2, -2), (49.6, -8.4), (44.8, -11.4), (40, -8.6), (39, -4), (36.6, 2)]) | s.tubo([(46, -7), (55, -14.5), (68, -24), (84, -33), (100, -40)], [4.4, 3., 2.0, 2.4, 3.8])
    # partes moles: pele, gordura e músculo entre a orelha e o osso, e em volta da tuba
    mole = s.poli([(9.6, 48), (3.5, 46), (2, 30), (1, 16), (2, 8), (14.6, 8), (14.6, -10), (22, -11), (24, -20), (15, -33), (4, -40), (0, -30), (1.6, -16), (0, -9), (-2, -5), (-2, 8), (6, 30)], True); mole = s.poli([(9.6, 49), (3.4, 47), (1.4, 32), (.4, 16), (-1.5, 8), (-1.5, -7), (1.5, -16), (1, -30), (4.5, -41), (15, -36), (26, -24), (30, -13), (15, -9), (15, 6), (12, 20)])
    fundo = s.poli([(40, -18), (54, -18), (66, -15), (80, -12), (99, -9), (112, -8), (112, -30), (108, -46), (94, -44), (76, -36), (60, -28), (46, -24)]) & (s.X < 109 + 3 * g)
    s.peca('gordura2', mole, 0, 2.5, 4); s.peca('musculo', s.poli([(9.2, 49), (5.6, 47), (4.4, 32), (5.6, 20), (9.6, 13), (9.8, 26)]) & mole, .4, 1.6, 2, direc=(.12, 1.)); s.peca('musculo', fundo, -.5, 2.5, 4, direc=(.86, -.5)); s.peca('pele_o', mole & ~s.engorda(~mole & (s.X < 12) & ~O, 0) & (s.fora(~(mole | O | (s.X > 12))) > 0) & (s.dentro(mole | O | (s.X > 14)) < 1.7) & (s.X < 13), .6, 1, 1.2, linha=.5)
    s.peca('osso_e', O, 1.2, 3.4, 5, linha=1.1)
    # osso esponjoso: células de ar longe das cavidades
    livre = s.fora(conduto | media | s.elip((67, 1), 24, 18)) ; l, t, b = s.celulas(3.4, 21); buraco = (b > .52 + .5 * s.ruido(6, 2, 8)) & s.encolhe(O, 1.8) & (livre > 3.2) & (s.Y < 25.5) & (s.X < 107); s.peca('osso_e', cv2.morphologyEx(buraco.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))) > 0, 1, -1.6, 1, tom=-.30, linha=.45)
    # cartilagem do conduto e pele que o reveste
    for sg in (1, -1): s.peca('cartil', s.tubo([(-1.5, sg * 8.2 - 1.2), (5, sg * 7.3 + .4), (12.2, sg * 6.6 + 2.2)], [1.3, 1.7, 1.2]), 2, 1.4, 1.2, linha=.7)
    s.peca('pele_o', s.tubo(can, [r + 1.5 for r in rc]) & (s.X < 34.2 + 7.8 * np.clip((7.4 - s.Y) / 14.8, 0, 1)) & (s.X > -3), 1.6, 1.2, 1.2, linha=.6); s.peca('cavum', conduto & (s.X > -4), 1, -5, 4, linha=.55, tom=-.06)
    s.peca('mucosa', s.engorda(media, .9) & ~conduto, 1.8, .8, .8, linha=.55); s.peca('cavum', media, 1.2, -5, 4, linha=.5)
    # canal do nervo e nervo vestibulococlear
    s.peca('cavum', s.poli([(74, 11), (88, 14.5), (112, 17), (114, 3), (90, 1.6), (76, .5)]) & O, 1.2, -4, 4, linha=.5)
    s.peca('nervo', s.tubo([(71, 7.6), (84, 8.4), (98, 9.6), (116, 10.4)], [2.6, 4., 4.6, 4.9]) & (s.X < 109 + 3 * g), 2, 3.2, 3, direc=(.99, .1), linha=.9)
    for a in (-1.7, .1, 1.9): s.sobre = 0
    # labirinto: canais semicirculares, vestíbulo e cóclea
    for pts, r in (([(61, 9), (71, 16), (76, 24), (69, 26.8), (62.5, 19), (60, 10)], 1.75), ([(57, 10), (53.4, 18), (54, 27), (60.4, 29.6), (64.6, 23), (62, 11)], 1.75), ([(56, 8), (52.6, 12.4), (57, 17.2), (65.6, 15.8), (66.4, 11), (61, 8)], 1.75)): s.peca('ouvido_i', s.tubo(pts, r), 2.2, 2.2, 1.5, linha=.85)
    s.peca('ouvido_i', s.poli([(53.6, 8), (57, 12), (62.4, 11.6), (65, 7), (63.4, 1), (58, -1.6), (54, 2)]), 2.6, 3, 3, linha=.85)
    u = np.linspace(0, 1, 60); an = np.radians(118 + 0) + u * 2 * np.pi * 2.55; rr = 11.2 * (1 - u) ** .86 + .9; esp = np.c_[73 + rr * np.cos(an), -4.4 + rr * .92 * np.sin(an)]
    c = s.curva(esp, 420); cr = np.interp(np.linspace(0, 1, 420), [0, .35, 1], [3.7, 2.9, 1.5]); q = s.px(c); H_ = np.full(s.X.shape, -99., np.float32); k = np.zeros(s.X.shape, bool)
    s.peca('ouvido_i', s.tubo([(59, 2), (64, 1.6), tuple(esp[0])], [3.4, 3.4, 3.7]), 2.4, 3, 2.4, linha=.85)
    for i0 in range(0, 420, 6):                                      # a espiral em trechos: cada volta encosta na anterior
        t_ = c[i0:i0 + 9]; m = s.tubo(t_, [cr[i0], cr[min(i0 + 8, 419)]], 12); s.peca('ouvido_i', m & ~k if i0 > 170 and False else m, 2.6 + .006 * i0, 3.2, 2.2, linha=0)
    # janela oval, ossículos e tímpano
    s.peca('mucosa', s.elip((52.4, 4.4), 1.3, 3.6), 2.4, .8, 1, linha=.6)
    def osso(m, a=2.6, r=1.8, nome=None): s.peca('martelo', m, 4, a, r, linha=1., nome=nome)
    osso(s.tubo([(44.6, 4.6), (47.2, 6.6), (51.2, 7)], .85) | s.tubo([(44.6, 4.2), (47.2, 2.2), (51.2, 1.6)], .85) | s.elip((44.4, 4.4), 1.5, 1.3) | s.elip((51.5, 4.3), .9, 3.5), 1.6, 1.)
    osso(s.poli([(40.4, 17.2), (43.4, 18.2), (46.4, 16.4), (46.2, 13), (44.8, 10.4), (44.6, 6.2), (43.4, 4.0), (42.2, 5.2), (42.4, 10), (40.4, 12.6)]))
    osso(s.poli([(37.6, 18.6), (40.6, 17.6), (41.2, 14.4), (39.4, 11.2), (38.2, 7.6), (38.8, 2), (38.2, -2.6), (37, -2.2), (36.4, 3), (35.8, 8), (34.8, 11.6), (34.6, 15.4)]))
    s.peca('timpano', s.tubo(T, .75), 3, 1, .8, linha=.85)
    # orelha, por fora: a superfície esculpida, vista de lado e um pouco de frente
    V, F_, *_ = orelha.esculpe(lambda y, z: np.zeros_like(y), (0, 0), gira=0., passo=.5); t = np.radians(28); a, b, w = V.T; x = -(a * np.cos(t) + w * np.sin(t)); z = np.cos(t) * w - np.sin(t) * a; k = 1.02; U = np.c_[x * k + 2.2, b * k - .6, z * k].astype(np.float32); d2 = orelha._dist2(CubicSpline(np.arange(len(orelha.CONTORNO) + 1), np.vstack([orelha.CONTORNO, orelha.CONTORNO[:1]]), bc_type='periodic')(np.linspace(0, len(orelha.CONTORNO), 180, endpoint=False)), a, b); F_ = F_[(d2[F_] < 1.6).all(1)]
    cam = Camada().junta('o', U, F_[:, ::-1]).fecha(); from embreex import rtcore_scene as rs
    import trimesh; tm = trimesh.Trimesh(U, F_, process=False); org = np.stack([s.X.ravel(), s.Y.ravel(), np.full(s.X.size, 200.)], 1); perto = (org[:, 0] < 12) & (org[:, 0] > -46) & (np.abs(org[:, 1]) < 46); from trimesh.ray.ray_pyembree import RayMeshIntersector
    R = RayMeshIntersector(tm); D = np.zeros((perto.sum(), 3)); D[:, 2] = -1; it = R.intersects_first(org[perto], D); Zp = np.full(s.X.size, np.nan); ids = np.nonzero(perto)[0]; ok = it >= 0; tri = U[F_[it[ok]]].astype(np.float64); nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); o = org[ids[ok]]; Zp[ids[ok]] = tri[:, 0, 2] - ((o[:, 0] - tri[:, 0, 0]) * nn[:, 0] + (o[:, 1] - tri[:, 0, 1]) * nn[:, 1]) / np.where(np.abs(nn[:, 2]) < 1e-6, 1e-6, nn[:, 2])
    Zp = Zp.reshape(s.X.shape); m = np.isfinite(Zp); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(1.6 / s.mm) + 1,) * 2)) > 0; Zq = np.nan_to_num(Zp); Zq = np.where(np.isfinite(Zp), Zq, P.borra(Zq * np.isfinite(Zp), 1.2 / s.mm) / np.maximum(P.borra(np.isfinite(Zp).astype(np.float32), 1.2 / s.mm), .05)) * m; fundo_ = P.sobe(-Zq, 0, 9)
    s.peca('pele_o', m, 6, 0, 1, rel=np.clip(Zq, -14, 40), linha=1.15, cor=lambda C, T: C * (1 - .30 * fundo_[..., None] * (1 - P.hexa('#C9705E'))))
    some = P.sobe(49.5 + 1.6 * g - s.Y, 0, 5) * P.sobe(110 + 3 * g - s.X, 0, 7) * P.sobe(s.Y + 42 + 3 * g, 0, 7); s.pinta(hachura=.26, lapis=.13, borra=.30, some=some.astype(np.float32)); s.risco(c[:396], .4, None, .0)
    # linhas da espiral, fibras do nervo e brilho
    n_ = np.gradient(c, axis=0); n_ /= np.linalg.norm(n_, axis=1, keepdims=True); n_ = np.c_[-n_[:, 1], n_[:, 0]]; s.risco((c - n_ * cr[:, None])[8:], .5, None, .9, .7, liso=False, n=300); s.risco((c + n_ * cr[:, None])[150:], .42, None, .85, .7, liso=False, n=220)
    for a_ in (-2.2, -.6, 1., 2.6): s.risco([(76, 8 + a_ * .7), (90, 9 + a_), (107, 10 + a_)], .35, '#8A6A2C', .7)
    s.salva(nome, reduz=None, cx=0) if False else s.salva(nome)
    return s


if __name__ == '__main__': ouvido()
