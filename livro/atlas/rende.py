"""Render de fios (e, se pedido, da pessoa inteira) no Cycles, com a mesma câmera das pranchas. Unidade: 1 = 10 mm."""
import os, sys, time
import numpy as np
E = .1


def _limpa():
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.render.threads_mode = 'AUTO'; return bpy, s


def camera(bpy, s, vi, w, h):
    import mathutils
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = vi.mm * vi.w * E * (max(w, h) / w); c.clip_end = 1000; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); z = np.cross(vi.r, vi.u); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2] = vi.r, vi.u, z; M[:3, 3] = (vi.c + z * 1500) * E; o.matrix_world = mathutils.Matrix(M.tolist()); s.camera = o; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100


def malha(bpy, s, nome, v, f, mat=None, holdout=False, liso=True):
    m = bpy.data.meshes.new(nome); m.vertices.add(len(v)); m.vertices.foreach_set('co', (np.asarray(v, np.float32) * E).ravel()); m.loops.add(len(f) * 3); m.loops.foreach_set('vertex_index', np.asarray(f, np.int32).ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(len(f), dtype=np.int32) * 3); m.update(calc_edges=True)
    if liso: m.shade_smooth()
    o = bpy.data.objects.new(nome, m); s.collection.objects.link(o); o.is_holdout = holdout
    if mat: m.materials.append(mat)
    return o


def fios(bpy, s, nome, X, r0, r1, mat, cor=None, esp=None):
    c = bpy.data.hair_curves.new(nome); n, m, _ = X.shape; c.add_curves([m] * n); c.attributes['position'].data.foreach_set('vector', (X * E).astype(np.float32).ravel()) if 'position' in c.attributes else c.points.foreach_set('position', (X * E).astype(np.float32).ravel())
    t = np.linspace(0, 1, m); r = (r0 + (r1 - r0) * t ** 1.6) * np.minimum(1, .55 + t * 9); a = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', (np.tile(r * E, n) if esp is None else (np.asarray(esp)[:, None] * (r * E)[None]).ravel()).astype(np.float32))
    if cor is not None: a = c.attributes.new('tom', 'FLOAT', 'POINT'); a.data.foreach_set('value', cor.astype(np.float32).ravel())
    o = bpy.data.objects.new(nome, c); s.collection.objects.link(o); c.materials.append(mat); return o


def mat_fio(bpy, escuro=(.030, .0135, .0065), claro=(.215, .098, .040), rug=.24, rad=.36):
    """fio de cabelo: cor da raiz para a ponta pelo atributo 'tom'"""
    m = bpy.data.materials.new('fio'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); o = t.nodes.new('ShaderNodeOutputMaterial'); b = t.nodes.new('ShaderNodeBsdfHairPrincipled'); b.model = 'CHIANG'; b.parametrization = 'COLOR'; a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'tom'; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; ci = [i for i in x.inputs if i.type == 'RGBA']; ci[0].default_value = (*escuro, 1); ci[1].default_value = (*claro, 1); t.links.new(a.outputs['Fac'], x.inputs[0]); t.links.new([q for q in x.outputs if q.type == 'RGBA'][0], b.inputs['Color']); b.inputs['Roughness'].default_value = rug; b.inputs['Radial Roughness'].default_value = rad; b.inputs['Random Roughness'].default_value = .2; b.inputs['Coat'].default_value = 0.
    t.links.new(b.outputs[0], o.inputs[0]); return m


def luz(bpy, s, nome, de, para, tam, forca, cor=(1, 1, 1)):
    import mathutils
    l = bpy.data.lights.new(nome, 'AREA'); l.size = tam * E; l.energy = forca; l.color = cor; o = bpy.data.objects.new(nome, l); s.collection.objects.link(o); d = mathutils.Vector(((np.asarray(para, float) - np.asarray(de, float)) * E).tolist()); o.location = (np.asarray(de, float) * E).tolist(); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); return o


def mundo(bpy, s, forca=.5, cor=(1, .985, .96)):
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (*cor, 1); b.inputs[1].default_value = forca


def render(bpy, s, caminho, amostras=48, z=True):
    """escreve EXR de várias camadas e devolve dicionário de mapas"""
    import cv2
    s.render.film_transparent = True; c = s.cycles; c.samples = amostras; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 4; c.transmission_bounces = 5; c.transparent_max_bounces = 8; s.cycles_curves.shape = 'RIBBONS'; s.cycles_curves.subdivisions = 1; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.color_depth = '16'; s.render.filepath = caminho; t = time.time(); bpy.ops.render.render(write_still=True); print('render', round(time.time() - t, 1), 's', flush=True); return cv2.imread(caminho, cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535.
