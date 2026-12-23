"""Mucosas: o mesmo olho em três situações, com a pálpebra de baixo virada pelo polegar do médico."""
import sys, os
from olho import *
CASO = {'normal': (None, None), 'palidez': (None, ('#FBDCCE', '#F7D2C3', '#E4B0A0')), 'ictericia': ('#F7DF86', None)}
qual = sys.argv[1]; W, H, mm = 640, 660, .098; esc, conj = CASO[qual]; o = Olhos(W, H, mm, (32.5, -5.5), 7); o.rosto(); b = o.olho(32.5, 1, rp=2.5, desce=9.2, conj_cor=conj or ('#F3B7A8', '#CC4A40', '#A8332C'), cor_esclera=esc); o.tudo(); F = o.F
# polegar do médico, por baixo da pálpebra
q = np.load('../pl/polegar.npz'); im, al = q['img'].astype(np.float32) / 255, q['a'].astype(np.float32) / 255; k = float(q['mm']) / mm; an = np.radians(-9); px, py = o.px(33.6, -19.3); h0, w0 = al.shape; tx, ty = w0 * .47, 52.
M = np.float32([[k * np.cos(an), k * np.sin(an), 0], [-k * np.sin(an), k * np.cos(an), 0]]); M[:, 2] = np.float32([px, py]) - M[:, :2] @ np.float32([tx, ty]); I2 = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); A = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR)
so = P.borra(cv2.warpAffine(A, np.float32([[1, 0, 1.6 / mm], [0, 1, .3 / mm]]), (W, H)), 1.5 / mm) * (1 - A); F.img = F.img * (1 - (.42 * so)[..., None] * (1 - P.hexa('#8A5038'))); F.img = F.img * (1 - A[..., None]) + I2 * A[..., None]
# a tinta termina em marcas de pincel
hh, ww = H, W; ch = .4 * cena.cerdas(hh, ww, 6, 15, 31) + .6 * cena.cerdas(hh, ww, 18, 5, 32); cv = .4 * cena.cerdas(hh, ww, 6, 15, 41, True) + .6 * cena.cerdas(hh, ww, 18, 5, 42, True); u = np.linspace(0, 1, hh)[:, None]; w = np.linspace(0, 1, ww)[None]; f = lambda t, c: P.sobe(t - .006 - .042 * c, 0, .016)
bo = f(u, ch) * f(1 - u, ch) * f(w, cv) * f(1 - w, cv); F.img = P.Folha(W, H, 7).img * (1 - bo[..., None]) + F.img * bo[..., None]; o.salva('mucosa-' + qual, W)
