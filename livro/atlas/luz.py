"""Luz de estúdio no Blender: devolve um mapa de tom (0 escuro, 1 claro) da figura inteira, com sombra do cabelo, oclusão e a pele que deixa a luz passar."""
import os, tempfile, cv2, numpy as np, rende as cy
from raios import Vista


def _mat(bpy, nome, cor, sss=0., rug=.55, espec=.3):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = [n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]; b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = espec
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1., .42, .25); b.inputs['Subsurface Scale'].default_value = .42
    return m


def estudio(bpy, s, vi, ce, forca=1., sol=1., lado=-1, longe=1.):
    o = np.cross(vi.r, vi.u); L = longe; cy.mundo(bpy, s, .17); cy.luz(bpy, s, 'k', ce + (o * 620 + lado * vi.r * 640 + vi.u * 640) * L, ce, 300 * L, 30000 * forca); cy.luz(bpy, s, 'f', ce + (o * 900 - lado * vi.r * 760 - vi.u * 40) * L, ce, 800 * L, 6500 * forca); cy.luz(bpy, s, 't', ce + (-o * 420 - lado * vi.r * 260 + vi.u * 900) * L, ce, 600 * L, 6000 * forca)


def tom_do_render(bpy, s, vi, amostras=24, claro=.93):
    with tempfile.TemporaryDirectory() as d: im = cy.render(bpy, s, os.path.join(d, 'l.png'), amostras)
    L = im[..., :3].mean(-1); a = im[..., 3]; q = a > .5; ref = np.percentile(L[q], 97.5); T = np.where(q, np.clip(L / ref, 0, 1.2), 0); den = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 2.); T = np.where(q, T, cv2.GaussianBlur(T.astype(np.float32), (0, 0), 2.) / np.maximum(den, 1e-3)); return np.clip(cv2.resize(T.astype(np.float32), (vi.w, vi.h), interpolation=cv2.INTER_LINEAR) * claro, 0, 1).astype(np.float32)


def ilumina(vi, cam, fios=(), escala=.75, amostras=32, ce=None, claro=.93, meio=None, grupos=None, lado=-1):
    """fios: lista de (X, espessura). Devolve T alinhado à vista"""
    w, h = int(vi.w * escala), int(vi.h * escala); bpy, s = cy._limpa(); v2 = Vista(vi.c, vi.r, vi.u, vi.mm * vi.w, w, h); cy.camera(bpy, s, v2, w, h); ce = vi.c if ce is None else np.asarray(ce, float); estudio(bpy, s, vi, ce, lado=lado)
    pele = _mat(bpy, 'pele', (.80, .80, .80), .35, .5, .35); pano = _mat(bpy, 'pano', (.80, .80, .80), 0, .85, .1); olho = _mat(bpy, 'olho', (.86, .86, .86), 0, .15, .5); k0 = 0; f0 = 0
    for i, nm in enumerate(cam.nomes):
        v, f = cam.v[i], cam.f[i] - k0; cy.malha(bpy, s, nm, v, f, pele if nm == 'pele' else olho if nm.startswith('olho') else pano); k0 += len(v)
    for X, esp in fios: cy.fios(bpy, s, 'cab', X, .115, .035, _mat(bpy, 'fio', (.10, .07, .05), 0, .6, .2), None, esp)
    with tempfile.TemporaryDirectory() as d: im = cy.render(bpy, s, os.path.join(d, 'l.png'), amostras)
    L = im[..., :3].mean(-1); a = im[..., 3]; q = a > .5; ref = np.percentile(L[q], 97.5); T = np.clip(L / ref, 0, 1.2); T = np.where(q, T, 0); den = cv2.GaussianBlur(q.astype(np.float32), (0, 0), 2.); T = np.where(q, T, cv2.GaussianBlur(T.astype(np.float32), (0, 0), 2.) / np.maximum(den, 1e-3)); T = cv2.resize(T.astype(np.float32), (vi.w, vi.h), interpolation=cv2.INTER_LINEAR); return np.clip(T * claro, 0, 1).astype(np.float32)


def lado_da_luz(vi):
    """a luz vem de cima e da esquerda da folha; de perfil, vem do lado para onde a pessoa olha, para não apagar o rosto"""
    f = float(np.dot([0, -1., 0], vi.r)); return (1 if f > 0 else -1) if abs(f) > .85 else -1
