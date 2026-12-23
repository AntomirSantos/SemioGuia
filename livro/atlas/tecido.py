"""Roupa com caimento: o molde veste o corpo em repouso e o Blender solta o tecido (gravidade, atrito, dobras)."""
import time, numpy as np
from gente import *
import corpo_mulher as CM


def _molde(p, tipo):
    """recorte e forma inicial. regata: justa, mas passa reta entre os seios; camiseta: reta do busto ao quadril"""
    v = p.v0.astype(np.float64); a0 = p.a0; x, y, z = np.abs(v[:, 0]), v[:, 1], v[:, 2]; ib = p.ossos; mao = np.zeros(len(v)); bra = np.zeros(len(v))
    for i, n in enumerate(ib):
        b = n.split('.')[0].rstrip('123')
        if b in ('antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'): mao += (p.wp * (p.wi == i)).sum(1)
        if b == 'braco': bra += (p.wp * (p.wi == i)).sum(1)
    fora = (.25 - mao) * 90; mi = np.minimum.reduce; om = p.cab[p.ix['braco.L']]; co = p.cau[p.ix['braco.L']]; L = np.linalg.norm(co - om); d = (co - om) / L; q = v.copy(); q[:, 0] = np.abs(q[:, 0]); r = (q - om) @ d / L
    if tipo == 'legging': s = mi([z - 92, 1002 - z, fora, 300 - x]); return s, 1.6, 2
    if tipo == 'regata':
        gola = (np.sqrt((x / 78) ** 2 + ((z - 1428) / (64 + 50 * P.sobe(-y, -30, 45))) ** 2) - 1) * 60; gola = np.where(z > 1428, np.minimum(gola, x - 78), gola); cava = (np.sqrt(((x - 176) / 46.) ** 2 + ((z - 1352) / 82.) ** 2) - 1) * 44 + np.where(x < 176, 0, -60 * P.sobe(x, 176, 186)); s = mi([z - 905, 1475 - z, gola, cava, np.maximum(165 - x, z - 1050), fora, (.55 - bra) * 60]); return s, 3.2, 5
    bz = 40 + 20 * P.sobe(-y, -30, 45); gola = (np.sqrt((x / 74) ** 2 + ((z - 1436) / bz) ** 2) - 1) * 60; gola = np.where(z > 1436, np.minimum(gola, x - 74), gola); s = mi([z - 872, 1476 - z, gola, np.where(x > 140, (.56 - r) * L, 99), np.maximum(225 - x, z - 1050), fora]); return s, 6.5, 8


def veste_solto(p, tipo='camiseta', quadros=18, folga=None, reto=None, sim=True):
    s, fo, n = _molde(p, tipo); y_, g, (a0, wi, wp, v0) = corta(p.v0.astype(np.float64), p.f, s, p.a0, p.wi, p.wp, p.v0); e = np.sort(np.vstack([g[:, [0, 1]], g[:, [1, 2]], g[:, [2, 0]]]), 1); u, c_ = np.unique(e, axis=0, return_counts=True); bd = np.unique(u[c_ == 1]); y_ = alisa_l(y_, g, n, prende=bd); nn = normais(y_, g); y_ = y_ + nn * (fo if folga is None else folga)
    if tipo != 'legging':  # o pano não entra nas curvas: vai reto do busto ao quadril
        reto = {'regata': .10, 'camiseta': .80}[tipo] if reto is None else reto; bra = np.zeros(len(y_))
        for i, nm in enumerate(p.ossos):
            if nm.split('.')[0] in ('braco', 'antebraco'): bra += (wp * (wi == i)).sum(1)
        c = G([0., 4.]); an = np.arctan2(y_[:, 0] - c[0], -(y_[:, 1] - c[1])); ra = np.hypot(y_[:, 0] - c[0], y_[:, 1] - c[1]); B = np.linspace(-np.pi, np.pi, 73)
        def anel(z0, dz):
            k = (np.abs(y_[:, 2] - z0) < dz) & (bra < .25); o = np.argsort(an[k]); a, r_ = an[k][o], ra[k][o]; b = np.interp(B, a, r_, period=2 * np.pi); f = np.convolve(np.r_[b[-7:-1], b, b[1:7]], np.ones(5) / 5, 'same')[6:-6]; return lambda q: np.interp(q, B, f, period=2 * np.pi)
        zb = max(892., y_[:, 2].min() + 14); rb, rh = anel(1238, 9), anel(zb, 10); t = np.clip((1238 - y_[:, 2]) / (1238 - zb), 0, 1); alvo = rb(an) * (1 - t) + rh(an) * t; w = reto * P.sobe(1252 - y_[:, 2], 0, 40) * (1 - P.sobe(bra, .1, .4)); novo = np.maximum(ra, ra + (alvo - ra) * w); k = novo / np.maximum(ra, 1e-6); y_[:, 0] = c[0] + (y_[:, 0] - c[0]) * k; y_[:, 1] = c[1] + (y_[:, 1] - c[1]) * k; y_ = alisa_l(y_, g, 4, prende=bd)
    if sim and tipo != 'legging': y_ = _solta(p, y_, g, quadros, .5 if tipo == 'regata' else 1.)
    return tipo, y_.astype(np.float32), g, a0.astype(np.float32), wi, wp


def _solta(p, y, g, quadros, peso):
    import bpy; t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.gravity = (0, 0, -9.8 * peso); s.frame_start, s.frame_end = 1, quadros
    def poe(nm, v, f):
        m = bpy.data.meshes.new(nm); m.from_pydata((v / 1000.).tolist(), [], f.tolist()); m.update(); o = bpy.data.objects.new(nm, m); s.collection.objects.link(o); return o
    k = (p.v0[:, 2] > 760); u, f = parte(p.v0, p.f, k); c = poe('corpo', p.v0[u].astype(float), f); de = c.modifiers.new('d', 'DECIMATE'); de.ratio = .22; c.modifiers.new('c', 'COLLISION'); c.collision.thickness_outer = .0022; c.collision.cloth_friction = 12.; c.collision.damping = .6
    o = poe('pano', y, g); m = o.modifiers.new('p', 'CLOTH'); q = m.settings; q.quality = 4; q.mass = .18; q.air_damping = 3.; q.tension_stiffness = q.compression_stiffness = 18.; q.shear_stiffness = 6.; q.bending_stiffness = .35; q.tension_damping = q.compression_damping = 12.; q.shear_damping = 6.; q.bending_damping = .8; m.collision_settings.distance_min = .0024; m.collision_settings.collision_quality = 2; m.point_cache.frame_end = quadros
    for i in range(1, quadros + 1): s.frame_set(i)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.empty(len(e.vertices) * 3, np.float32); e.vertices.foreach_get('co', v); print('tecido', len(y), 'pontos', round(time.time() - t0, 1), 's', flush=True); return v.reshape(-1, 3).astype(np.float64) * 1000.


if __name__ == '__main__':
    from personagens import *
    p = mulher(2); r = {}
    for tp in sys.argv[1].split(','):
        nm, v, f, a, wi, wp = veste_solto(p, tp); np.savez_compressed(f'../rostos/pano_{tp}.npz', v=v, f=f, a=a, wi=wi, wp=wp); print(tp, v.shape, v.min(0).round(), v.max(0).round())
