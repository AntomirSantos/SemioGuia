"""Prancha final: a pintura (imagem) com rótulos em vetor, no mesmo formato .svg que o livro já usa. Confere sozinha se algum texto encosta em outro ou sai da folha."""
import base64, cv2, glob, os, re, numpy as np
from PIL import ImageFont
PET, NAN, CINZA, COR, CREME, VERDE, AZUL, OCRE = '#0F4C5C', '#5C3C2A', '#4A5A60', '#B93526', '#FFFBF7', '#1C7A4A', '#2F62B5', '#8A5F00'
FONTES = '/home/user/SemioGuia/livro/fontes'; _f = {}


def mai(t):
    """todo rótulo começa com maiúscula; '~' no começo marca linha que continua a de cima; nome de onda (a, c, v, x′, y) fica como é"""
    if t.startswith('~'): return t[1:]
    m = re.match(r'(\d+\. )?(\S+)', t)
    if not m or len(t.strip()) <= 2 or m.group(2) in ('mmHg', 'mm', 'cm'): return t
    i = m.start(2); return t[:i] + t[i].upper() + t[i + 1:]


def largura(t, tam, peso):
    t = mai(t); k = (round(peso, -2),)
    if k not in _f: _f[k] = ImageFont.truetype([x for x in glob.glob(FONTES + '/Nunito_%d*.ttf' % k[0]) if 'Italic' not in x][0], 100)
    return _f[k].getlength(t) * tam / 100


class Placa:
    def __init__(self, w, h, nome=''): self.w, self.h, self.b, self.cx, self.nome, self.kb = w, h, [], [], nome, 0
    def imagem(self, img, x, y, w, corte=(0, 0, 1, 1), q=87, px=None):
        """img: caminho ou matriz BGR; corte em frações (x0, y0, x1, y1). Devolve a função que leva frações da imagem inteira para a folha."""
        im = cv2.imread(img) if isinstance(img, str) else img; H, W = im.shape[:2]; x0, y0, x1, y1 = corte; r = im[int(y0 * H):int(round(y1 * H)), int(x0 * W):int(round(x1 * W))]; alvo = px or int(w * 2.9)
        if r.shape[1] > alvo: r = cv2.resize(r, (alvo, int(round(r.shape[0] * alvo / r.shape[1]))), interpolation=cv2.INTER_AREA)
        h = w * r.shape[0] / r.shape[1]; j = cv2.imencode('.jpg', r, [cv2.IMWRITE_JPEG_QUALITY, q])[1]; d = base64.b64encode(j.tobytes()).decode(); self.kb += len(j) // 1024
        self.b.append(f'<image x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" href="data:image/jpeg;base64,{d}" xlink:href="data:image/jpeg;base64,{d}" preserveAspectRatio="none"/>'); self.ult = (x, y, w, h)
        return lambda p: (x + (p[0] - x0) / (x1 - x0) * w, y + (p[1] - y0) / (y1 - y0) * h)
    def prancha(self, nome, x, y, w, corte=(0, 0, 1, 1), pasta='../pl', **k):
        """põe uma prancha pronta e devolve a função ponto 3D (mm) -> folha"""
        import json
        import os; f = self.imagem(f'{pasta}/{nome}.png', x, y, w, corte, **k)
        if not os.path.exists(f'{pasta}/{nome}.json'): return f
        c = json.load(open(f'{pasta}/{nome}.json')); C, R, U = (np.array(c[q]) for q in 'cru')
        def g(p): p = np.asarray(p, float); d = (np.r_[p, 0.] if len(p) == 2 else p) - C; return f((d @ R / c['mm'] / c['w'] + .5, -(d @ U) / c['mm'] / c['h'] + .5))
        return g
    def lente(self, nome, cx, cy, r, centro=(.5, .5), larg=1., alvo=None, ra=12., fio=True, cor=PET, esp=2.6, pasta='../pl', **k):
        """recorte redondo ampliado: 'larg' é a fração da largura da imagem que cabe no diâmetro; alvo: ponto da folha que a lente amplia"""
        import json, math
        if alvo is not None:
            ax, ay = alvo; d = math.hypot(cx - ax, cy - ay); t = math.atan2(cy - ay, cx - ax); b = math.acos(max(-1, min(1, (ra - r) / d)))
            for sn in ((1, -1) if fio else ()):
                u = t + sn * b; a = (ax + ra * math.cos(u), ay + ra * math.sin(u)); e = (cx + r * math.cos(u), cy + r * math.sin(u)); self.traco([a, e], CREME, 3.2, alfa=.8); self.traco([a, e], cor, 1.2)
            self.b.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="{ra}" fill="none" stroke="{CREME}" stroke-width="4" stroke-opacity=".85"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="{ra}" fill="none" stroke="{cor}" stroke-width="1.8"/>')
        c = json.load(open(f'{pasta}/{nome}.json')); q = c['w'] / c['h']; n = len(self.b); g = self.prancha(nome, cx - r, cy - r, 2 * r, (centro[0] - larg / 2, centro[1] - larg / 2 * q, centro[0] + larg / 2, centro[1] + larg / 2 * q), pasta, **k); i = f'L{n}'
        self.b[n] = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r + 2.4:.1f}" fill="{CREME}"/><clipPath id="{i}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath><g clip-path="url(#{i})">' + self.b[n] + f'</g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{cor}" stroke-width="{esp}"/>'; return g
    def texto(self, x, y, t, tam=12.6, cor=PET, peso=700, ancora='start', halo=False, livre=False):
        l = largura(t, tam, peso); t = mai(t); a = x if ancora == 'start' else x - l / 2 if ancora == 'middle' else x - l
        if not livre: self.cx.append((a, y - tam * .74, a + l, y + tam * .22, t))
        if halo: self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Nunito" font-size="{tam}" font-weight="{peso}" fill="{CREME}" fill-opacity=".92" text-anchor="{ancora}" stroke="{CREME}" stroke-opacity=".88" stroke-width="{tam * .34:.1f}" stroke-linejoin="round">{t}</text>')
        self.b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Nunito" font-size="{tam}" font-weight="{peso}" fill="{cor}" text-anchor="{ancora}">{t}</text>'); return self
    def linhas(self, x, y, ls, tam=12.4, cor=CINZA, peso=600, ancora='start', passo=1.18, halo=False):
        for i, l in enumerate(ls): self.texto(x, y + i * tam * passo, l if i == 0 else '~' + l, tam, cor, peso, ancora, halo)
        return y + len(ls) * tam * passo
    def disco(self, p, n, r=9.6, cor=PET, alfa=.86):
        x, y = p; self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#FFFFFF" fill-opacity="{alfa}" stroke="{cor}" stroke-width="{r * .16:.2f}"/>')
        if n != '': self.b.append(f'<text x="{x:.1f}" y="{y + r * .38:.1f}" font-family="Nunito" font-size="{r * 1.2:.1f}" font-weight="900" fill="{cor}" text-anchor="middle">{n}</text>')
        return self
    def cheio(self, p, n, r=10.2, cor=PET):
        x, y = p; self.b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{cor}"/><text x="{x:.1f}" y="{y + r * .38:.1f}" font-family="Nunito" font-size="{r * 1.18:.1f}" font-weight="900" fill="#FFFFFF" text-anchor="middle">{n}</text>'); return self
    def item(self, x, y, n, nome, ls=(), cor=PET, tam=14.6, tl=12.4):
        self.cheio((x + 10.2, y - 4.8), n, cor=cor); self.texto(x + 27, y, nome, tam, cor, 900); return self.linhas(x + 27, y + 16, ls, tl)
    def titulo(self, x, y, w, t, cor=PET, sub=None, tam=15.4):
        self.texto(x + 1, y, t, tam, cor, 900)
        if sub: self.texto(x + w - 1, y, sub, 12, CINZA, 700, 'end')
        self.b.append(f'<path d="M{x:.1f} {y + 7:.1f} H{x + w:.1f}" stroke="{cor}" stroke-width="2" stroke-linecap="round" fill="none"/>'); return self
    def traco(self, pts, cor=NAN, esp=.9, trac=None, curva=False, alfa=1):
        if curva and len(pts) == 3: d = 'M%.1f %.1f Q%.1f %.1f %.1f %.1f' % (*pts[0], *pts[1], *pts[2])
        else: d = ' '.join(f'{"M" if i == 0 else "L"}{x:.1f} {y:.1f}' for i, (x, y) in enumerate(pts))
        self.b.append(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{esp}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{trac}"' if trac else '') + (f' stroke-opacity="{alfa}"' if alfa < 1 else '') + '/>'); return self
    def bezier(self, a, c1, c2, b, cor=PET, esp=2., halo=True, trac=None):
        """curva suave entre a e b, com contorno creme"""
        d = 'M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f' % (*a, *c1, *c2, *b)
        if halo: self.b.append(f'<path d="{d}" fill="none" stroke="{CREME}" stroke-width="{esp + 2.6}" stroke-linecap="round" stroke-opacity=".85"/>')
        self.b.append(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{esp}" stroke-linecap="round"' + (f' stroke-dasharray="{trac}"' if trac else '') + '/>'); return self
    def seta(self, pts, cor=COR, esp=2.4, curva=False, duas=False, cab=None, trac=None):
        """seta com ponta cheia; o traço para antes da ponta"""
        pts = [np.array(p, float) for p in pts]; c = cab or esp * 3.4
        def ponta(a, b):
            d = (b - a) / (np.linalg.norm(b - a) + 1e-9); n = np.array([-d[1], d[0]]); q = [b, b - d * c + n * c * .46, b - d * c * .78, b - d * c - n * c * .46]; self.b.append('<path d="M' + ' L'.join('%.1f %.1f' % tuple(z) for z in q) + f' Z" fill="{cor}"/>'); return b - d * c * .8
        q = list(pts); q[-1] = ponta(pts[-2], pts[-1])
        if duas: q[0] = ponta(pts[1], pts[0])
        return self.traco(q, cor, esp, trac, curva)
    def chamada(self, x, y, ls, alvo, ancora='start', cor=NAN, tam=12.4, peso=700, saida=None, corl=NAN, ponto=1.9, halo=False):
        """rótulo com fio até o ponto da imagem"""
        self.linhas(x, y, ls, tam, cor, peso, ancora, halo=halo); w = max(largura(l, tam, peso) for l in ls); ym = y - tam * .32 + (len(ls) - 1) * tam * .59; sx = saida[0] if saida else (x + w + 5 if ancora == 'start' and alvo[0] > x + w else x - 5 if ancora == 'start' else x - w - 5 if ancora == 'end' and alvo[0] < x - w else x + 5 if ancora == 'end' else x); sy = saida[1] if saida else ym
        if not saida:      # o fio nunca passa por cima do próprio nome: se passaria, sai da borda mais próxima do alvo
            x0 = x if ancora == 'start' else x - w / 2 if ancora == 'middle' else x - w; bx = (x0, y - tam * .74, x0 + w, y + tam * .22 + (len(ls) - 1) * tam * 1.18); t_ = np.linspace(0, 1, 60)[:, None]; q_ = np.array([sx, sy]) + (np.array(alvo[:2], float) - [sx, sy]) * t_
            if ((q_[:, 0] > bx[0]) & (q_[:, 0] < bx[2]) & (q_[:, 1] > bx[1]) & (q_[:, 1] < bx[3])).any(): sx, sy = min(max(alvo[0], bx[0] - 4), bx[2] + 4), min(max(alvo[1], bx[1] - 3), bx[3] + 3)
        self.traco([(sx, sy), alvo], corl, .9); self.b.append(f'<circle cx="{alvo[0]:.1f}" cy="{alvo[1]:.1f}" r="{ponto}" fill="{corl}"/>'); return self
    def livre(self, s): self.b.append(s); return self
    def confere(self):
        ruim = [f'fora da folha: {c[4]}' for c in self.cx if c[0] < 0 or c[1] < 0 or c[2] > self.w or c[3] > self.h]
        for i, a in enumerate(self.cx):
            for b in self.cx[i + 1:]:
                if min(a[2], b[2]) - max(a[0], b[0]) > 1 and min(a[3], b[3]) - max(a[1], b[1]) > 1: ruim.append(f'encosta: {a[4]} x {b[4]}')
        return ruim
    def salva(self, pasta='/home/user/SemioGuia/livro/figuras'):
        r = self.confere(); open(f'{pasta}/{self.nome}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">' + ''.join(self.b) + '</svg>\n'); import tapa; r = r + [' '.join(q) for q in tapa.confere(f'{pasta}/{self.nome}.svg', False)[1]]; print(self.nome, f'{self.w}x{self.h}', self.kb, 'KB', 'OK' if not r else r)
