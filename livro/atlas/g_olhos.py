"""Pupilas: os dois olhos no escuro e com luz em um olho só (lanterna no olho direito do paciente)."""
import sys, os
from olho import *
from raios import Camada, Vista
from gente import cano
qual = sys.argv[1]; W = 1360; mm = .1; H = 316 if qual == 'escuro' else 452; HB = 316; o = Olhos(W, H, mm, (0, -.6 - (H - HB) * mm / 2)); o.rosto(); rp = 3.65 if qual == 'escuro' else 3.1 if qual == 'troca' else 1.45   # troca: luz no olho doente, as duas abrem
for l in (-1, 1): o.olho(l * 32.5, l, rp=rp, sob=False)
o.tudo(); F = o.F; X, Y = o.x, o.y
def borda():
    """a faixa de pele termina em marcas de pincel"""
    ch = .35 * cena.cerdas(HB, W, 7, 16, 31) + .65 * cena.cerdas(HB, W, 22, 5, 32); cv = .35 * cena.cerdas(HB, W, 7, 16, 41, True) + .65 * cena.cerdas(HB, W, 22, 5, 42, True); u = np.linspace(0, 1, HB)[:, None]; w = np.linspace(0, 1, W)[None]
    al = np.zeros((H, W), np.float32); al[:HB] = P.sobe(u - .015 - .07 * ch, 0, .035) * P.sobe(1 - u - .015 - .07 * ch, 0, .035) * P.sobe(w - .004 - .018 * cv, 0, .010) * P.sobe(1 - w - .004 - .018 * cv, 0, .010); F.img = P.Folha(W, H, 7).img * (1 - al[..., None]) + F.img * al[..., None]


if qual == 'escuro': v = 1 - .16 * P.sobe(np.abs(X), 30, 70); F.img = F.img * G([.60, .66, .76], np.float32) * v[..., None]; borda()
else:
    iris = np.maximum(*[P.sobe(6.4 - np.sqrt((X - l * 32.5 + .2 * l) ** 2 + (Y - .1) ** 2), 0, .8) for l in (-1, 1)]); e = G([-32.5, 0.]); ponta = G([-44.5, -13.4]); d = (e - ponta) / np.linalg.norm(e - ponta); q = np.stack([X - ponta[0], Y - ponta[1]], -1); a = q @ d; b = np.abs(q @ G([-d[1], d[0]])); g = (np.exp(-(((X - e[0]) / 18) ** 2 + ((Y - e[1]) / 13) ** 2)) * .26 * (1 - .85 * iris))[..., None]; F.img = F.img + (1 - F.img) * g * G([1., .97, .84]); borda()
    raio = 3.4 + a * .30; f = (P.sobe(a, -.2, 1.0) * (1 - P.sobe(a, 11, 24)) * (1 - P.sobe(b / np.maximum(raio, .1), .60, 1.05)) * .80 * (1 - .92 * iris)).astype(np.float32); f = P.borra(f, 3)[..., None]; F.img = F.img * (1 - f) + f * (F.img * .30 + .70 * P.hexa('#FFF1B0'))
    vi = Vista((0, 0, o.c[1]), (1, 0, 0), (0, 0, 1), W * mm, W, H); D = G([d[0], 0., d[1]]); t = G([ponta[0], -40., ponta[1]]); c = Camada(); pc = lambda n, s0, s1, r0, m: c.junta(n, *cano(np.stack([t - D * s0, t - D * (s0 * .5 + s1 * .5), t - D * s1]), r0, 24, 40), 0)
    pc('metal', 0, 6.5, 4.4, 0); pc('metal ', 6.5, 9.5, 3.9, 0); pc('manguito', 9, 60, 3.4, 0); c.fecha(); Z, N, I = cena.mapas(vi, c); Zs = cena.sombra_projetada(np.where(I >= 0, 9., 0.).astype(np.float32), mm, macio=3.); F.img = F.img * (1 - (.26 * Zs * (I < 0))[..., None] * (1 - P.hexa('#8A5A40')))
    som = P.sobe(1 - np.linspace(0, 1, H)[:, None] - .012 - .03 * cena.cerdas(H, W, 7, 16, 51), 0, .03).astype(np.float32); cena.pinta(F, vi, Z, N, I, c.nomes, lambda n: n.strip(), hachura=.25, linha=1.1, some=som); lx = (P.sobe(1.2 - np.abs(a) / .8, 0, 1) * (b < 4.2) * .9)[..., None].astype(np.float32); F.img = F.img * (1 - lx) + lx * P.hexa('#FFF6C8')
if qual == 'troca': F.img = F.img[:, ::-1].copy()   # a lanterna passa para o outro olho
o.salva('olhos-' + qual, 1360)
