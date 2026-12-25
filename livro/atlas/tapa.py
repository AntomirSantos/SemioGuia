"""Confere todas as figuras: nome (cartão), fio, seta ou imagem em cima de uma legenda ou título; texto sobre texto; texto fora da folha; texto solto em cima do desenho.
uso: tapa.py [figuras…]   (sem nomes: todas). Saída: uma linha por problema; no fim, a contagem."""
import re, sys, os, glob, io, base64, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFont
RAIZ = os.environ.get('LIVRO', os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); FON = RAIZ + '/fontes'; _f = {}
import xml.etree.ElementTree as ET


def larg(t, tam, peso, fam='Nunito'):
    k = (fam, max(200, min(1000, int(round(float(peso) / 100) * 100))))
    if k not in _f:
        c = [x for x in glob.glob(FON + ('/Nunito_%d*.ttf' % k[1] if 'Nunito' in fam else '/SourceSerif*')) if 'Italic' not in x] or [x for x in glob.glob(FON + '/Nunito_700*.ttf') if 'Italic' not in x]; _f[k] = ImageFont.truetype(c[0], 100)
    return _f[k].getlength(t) * tam / 100


def num(s): return [float(x) for x in re.findall(r'-?\d*\.?\d+(?:e-?\d+)?', s)]


def caminho(d):
    """path → lista de polilinhas (curvas amostradas)"""
    tk = re.findall(r'[MLHVCQSTAZmlhvcqstaz]|-?\d*\.?\d+(?:e-?\d+)?', d); i = 0; L = []; cur = []; p = np.zeros(2); ini = p; c = 'M'; ult = None
    def n(k):
        nonlocal i
        r = [float(x) for x in tk[i:i + k]]; i += k; return r
    while i < len(tk):
        if re.match('[A-Za-z]', tk[i]): c = tk[i]; i += 1
        r = c.islower(); C = c.upper()
        if C == 'Z':
            if cur: cur.append(ini.copy()); p = ini.copy()
            continue
        if C == 'M':
            if len(cur) > 1: L.append(np.array(cur))
            q = np.array(n(2)); p = p + q if r else q; ini = p.copy(); cur = [p.copy()]; c = 'l' if r else 'L'
        elif C == 'L': q = np.array(n(2)); p = p + q if r else q; cur.append(p.copy())
        elif C == 'H': q = n(1)[0]; p = np.array([p[0] + q if r else q, p[1]]); cur.append(p.copy())
        elif C == 'V': q = n(1)[0]; p = np.array([p[0], p[1] + q if r else q]); cur.append(p.copy())
        elif C in 'CSQT':
            k = dict(C=6, S=4, Q=4, T=2)[C]
            if len(tk) - i < k: print('caminho incompleto:', d[:90]); break
            q = np.array(n(k)).reshape(-1, 2); q = q + p if r else q
            if C == 'S': a = 2 * p - ult if ult is not None else p; q = np.vstack([a, q])
            if C == 'T': a = 2 * p - ult if ult is not None else p; q = np.vstack([a, q])
            t = np.linspace(0, 1, 14)[1:, None]
            if len(q) == 3: pts = (1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * q[0] + 3 * (1 - t) * t ** 2 * q[1] + t ** 3 * q[2]; ult = q[1]
            else: pts = (1 - t) ** 2 * p + 2 * (1 - t) * t * q[0] + t ** 2 * q[1]; ult = q[0]
            cur += list(pts); p = q[-1].copy(); continue
        elif C == 'A': q = np.array(n(7)); e = q[5:]; p = p + e if r else e; cur.append(p.copy())
        ult = None
    if len(cur) > 1: L.append(np.array(cur))
    return L


def corta(poli, b):
    """algum trecho da linha passa dentro da caixa b?"""
    for a, c in zip(poli[:-1], poli[1:]):
        n = max(2, int(np.hypot(*(c - a)) / 1.5)); t = np.linspace(0, 1, n)[:, None]; q = a + (c - a) * t
        if ((q[:, 0] > b[0]) & (q[:, 0] < b[2]) & (q[:, 1] > b[1]) & (q[:, 1] < b[3])).any(): return True
    return False


def trecho(poli, b):
    q = np.vstack([a + (c - a) * np.linspace(0, 1, max(2, int(np.hypot(*(c - a)) / 1.5)))[:, None] for a, c in zip(poli[:-1], poli[1:])]); return q[(q[:, 0] > b[0]) & (q[:, 0] < b[2]) & (q[:, 1] > b[1]) & (q[:, 1] < b[3])]


def dentro(poli, b):
    """fração da caixa b coberta pelo polígono"""
    from matplotlib.path import Path as MP  # noqa
    return 0


def cobre(poli, b):
    import cv2; H, W = max(2, int((b[3] - b[1]) * 2)), max(2, int((b[2] - b[0]) * 2)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round((poli - [b[0], b[1]]) * 2).astype(np.int32)], 1); return m.mean()


def le(f):
    r = ET.parse(f).getroot(); vb = num(r.get('viewBox') or f'0 0 {r.get("width")} {r.get("height")}'); E = []
    def anda(e, dx, dy, op, ok):
        for x in e:
            t = x.tag.split('}')[-1]; a = x.attrib
            if t in ('clipPath', 'defs', 'style', 'title'): continue
            tx, ty = dx, dy
            m = re.search(r'translate\(([^)]*)\)', a.get('transform', ''))
            if m: q = num(m.group(1)); tx, ty = dx + q[0], dy + (q[1] if len(q) > 1 else 0)
            if t == 'g': anda(x, tx, ty, op * float(a.get('opacity', 1)), ok and 'scale' not in a.get('transform', '') and 'rotate' not in a.get('transform', '')); continue
            E.append((t, a, (x.text or '') + ''.join((y.text or '') + (y.tail or '') for y in x), tx, ty, op * float(a.get('opacity', 1)), ok and 'rotate' not in a.get('transform', '')))
    anda(r, 0, 0, 1., True); return vb, E


def confere(f, desenho=True):
    vb, E = le(f); nome = os.path.basename(f)[:-4]; R = []; T = []; W, H = vb[2], vb[3]
    for i, (t, a, s, dx, dy, op, ok) in enumerate(E):
        if t != 'text' or not s.strip() or not ok: continue
        tam = num(a.get('font-size', '12'))[0]; l = larg(s.strip(), tam, a.get('font-weight', 700), a.get('font-family', 'Nunito')); x, y = float(a.get('x', 0)) + dx, float(a.get('y', 0)) + dy; an = a.get('text-anchor', 'start'); x0 = x if an == 'start' else x - l / 2 if an == 'middle' else x - l; halo = 'stroke' in a and a.get('stroke') != 'none'; b = (x0, y - tam * .70, x0 + l, y + (tam * .20 if re.search('[gjpqyçQ,;()]', s) else tam * .02)); T.append((i, b, s.strip(), halo, tam, a))
    vis = [q for q in T if not q[3]]
    for n, (i, b, s, _, tam, a) in enumerate(vis):
        if b[0] < -1 or b[1] < -1 or b[2] > W + 1 or b[3] > H + 1: R.append(('FORA DA FOLHA', s, ''))
        for j, c, s2, _, tam2, _a in vis[n + 1:]:
            ox, oy = min(b[2], c[2]) - max(b[0], c[0]), min(b[3], c[3]) - max(b[1], c[1])
            if ox > 1 and oy > 1 and not (s == s2 and ox > .9 * (b[2] - b[0])): R.append(('TEXTO SOBRE TEXTO', s, s2))
        bi = (b[0] + .6, b[1] + .8, b[2] - .6, b[3] - .6)
        for j, (t, q, s2, dx, dy, op, ok) in enumerate(E):
            if j == i or t == 'text' or not ok: continue
            fo = float(q.get('fill-opacity', 1)) * op; cheio = q.get('fill', '#000') not in ('none', '') and fo >= .35; so = float(q.get('stroke-opacity', 1)) * op; risca = q.get('stroke', 'none') != 'none' and so > .4
            if t in ('rect', 'image'):
                x, y, w, h = (float(num(q.get(k, '0'))[0]) for k in ('x', 'y', 'width', 'height')); x += dx; y += dy; ox, oy = min(b[2], x + w) - max(b[0], x), min(b[3], y + h) - max(b[1], y)
                if j > i and (t == 'image' or cheio) and ox > 1 and oy > 1: R.append(('TAPADO POR ' + ('CARTÃO' if t == 'rect' else 'IMAGEM'), s, f'{ox:.0f}x{oy:.0f}'))
                elif t == 'rect' and cheio and risca and w < .7 * W and ox > -3 and oy > -3 and not (ox > .9 * (b[2] - b[0]) and oy > .9 * (b[3] - b[1])) and not (ox > 1 and oy > 1): R.append(('CARTÃO COLADO NO TEXTO', s, f'folga {max(-ox, -oy):.1f}'))
                elif t == 'rect' and ox > 1 and oy > 1 and risca and (b[0] < x - 1 or b[2] > x + w + 1 or b[1] < y - 1 or b[3] > y + h + 1): R.append(('SAI DO CARTÃO', s, f'caixa {x:.0f},{y:.0f},{x + w:.0f},{y + h:.0f}'))
                continue
            if t in ('circle', 'ellipse'):
                cx, cy = float(q.get('cx', 0)) + dx, float(q.get('cy', 0)) + dy; rx = float(q.get('r', q.get('rx', 0))); ry = float(q.get('r', q.get('ry', 0))); an_ = np.linspace(0, 2 * np.pi, 40); P = [np.c_[cx + rx * np.cos(an_), cy + ry * np.sin(an_)]]
            elif t == 'line': P = [np.array([[float(q['x1']) + dx, float(q['y1']) + dy], [float(q['x2']) + dx, float(q['y2']) + dy]])]; cheio = False
            elif t in ('polyline', 'polygon'): v = np.array(num(q['points'])).reshape(-1, 2) + [dx, dy]; P = [np.vstack([v, v[:1]]) if t == 'polygon' else v]
            elif t == 'path': P = [v + [dx, dy] for v in caminho(q.get('d', ''))]
            else: continue
            for v in P:
                if v[:, 0].max() < b[0] or v[:, 0].min() > b[2] or v[:, 1].max() < b[1] or v[:, 1].min() > b[3]: continue
                if cheio and j > i and cobre(v, b) > .03: R.append(('TAPADO POR FORMA', s, t)); continue
                if risca and corta(v, bi):
                    if j < i:      # por baixo: só conta se nenhum cartão cobre a linha antes do texto
                        z = trecho(v, bi); tampa = np.zeros(len(z), bool)
                        for t3, q3, _s, dx3, dy3, op3, _o in E[j + 1:i]:
                            if t3 == 'rect' and q3.get('fill', 'none') != 'none' and float(q3.get('fill-opacity', 1)) * op3 > .8: x, y, w, h = (float(num(q3.get(k, '0'))[0]) for k in ('x', 'y', 'width', 'height')); x += dx3; y += dy3; tampa |= (z[:, 0] >= x - .5) & (z[:, 0] <= x + w + .5) & (z[:, 1] >= y - .5) & (z[:, 1] <= y + h + .5)
                            if t3 == 'circle' and q3.get('fill', 'none') != 'none': tampa |= np.hypot(z[:, 0] - float(q3['cx']) - dx3, z[:, 1] - float(q3['cy']) - dy3) <= float(q3['r'])
                        if tampa.all(): continue
                    R.append(('LINHA CRUZA O TEXTO', s, ('por cima' if j > i else 'por baixo') + ' ' + str(q.get('stroke')))); break
        if desenho:
            for j in range(i - 1, -1, -1):      # o que está logo atrás do texto?
                t, q, _s, dx, dy, op, ok = E[j]
                if t in ('circle', 'ellipse') and q.get('fill', '#000') != 'none' and float(q.get('fill-opacity', 1)) * op > .6 and abs(float(q.get('cx', 0)) + dx - (b[0] + b[2]) / 2) < float(q.get('r', q.get('rx', 0))) * .5 and abs(float(q.get('cy', 0)) + dy - (b[1] + b[3]) / 2) < float(q.get('r', q.get('ry', 0))) * .6: break
                if t not in ('rect', 'image') or (t == 'rect' and (q.get('fill', '#000') == 'none' or float(q.get('fill-opacity', 1)) * op < .7)): continue
                x, y, w, h = (float(num(q.get(k, '0'))[0]) for k in ('x', 'y', 'width', 'height')); x += dx; y += dy
                if min(b[2], x + w) - max(b[0], x) < 1.5 or min(b[3], y + h) - max(b[1], y) < 1.5: continue
                if t == 'rect': break
                u = q.get('{http://www.w3.org/1999/xlink}href') or q.get('href', ''); im = np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGB')).astype(float); kx, ky = im.shape[1] / w, im.shape[0] / h; c = im[max(0, int((b[1] - y) * ky)):max(1, int((b[3] - y) * ky)), max(0, int((b[0] - x) * kx)):max(1, int((b[2] - x) * kx))]
                if c.size:
                    sujo = (np.abs(c - [255, 251, 247]).max(-1) > 34).mean()
                    if sujo > .05: R.append(('SOLTO SOBRE O DESENHO', s, f'{sujo * 100:.0f}%' + (' com contorno claro' if any(h_[3] and h_[2] == s for h_ in T) else '')))
                break
    return nome, sorted(set(R), key=lambda r: r[0])


if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if not a.startswith('-')]; F = [f'{RAIZ}/figuras/{a}.svg' for a in A] or sorted(glob.glob(RAIZ + '/figuras/*.svg')); import collections; C = collections.Counter(); so = '-s' in sys.argv
    with ProcessPoolExecutor(4) as ex:
        for nome, R in ex.map(confere, F, chunksize=4):
            for k, s, x in R:
                C[k] += 1
                if not (so and k.startswith('SOLTO')): print(f'{nome:52s} {k:24s} {s[:44]:46s} {x}')
    print(len(F), 'figuras;', dict(C) or 'nenhum problema')
