"""Linfonodos desenhados como grãos sob a pele."""
import numpy as np, pintura as P
G = np.array
P.CORES.update({'ganglio': ['#D8EBC4', '#A9CC8C', '#76A45A', '#4C7438', '#2C4721'], 'ganglio_alerta': ['#F9C2B4', '#EC8F7D', '#D35B48', '#9A3529', '#5F1C15']})


def graos(S, lista, some=None):
    """lista: (x, y em pixel de fração da largura e altura, raio em mm, giro, alongamento, cor). Desenha grão sob a pele: fundo translúcido, volume e contorno"""
    F, mm = S.F, S.vi.mm; H, W = S.H, S.W; Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    for (px, py), r, gi, al, cor in lista:
        a = np.radians(gi); u = ((X - px) * np.cos(a) + (Y - py) * np.sin(a)) * mm / (r * al); v = (-(X - px) * np.sin(a) + (Y - py) * np.cos(a)) * mm / r; q = np.sqrt(u ** 2 + v ** 2); m = P.sobe(1.06 - q, 0, .12); h = np.sqrt(np.clip(1 - q ** 2, 0, 1)); lz = np.clip(.30 + .55 * h + .28 * (-.5 * u - .75 * v), 0, 1); C = P.paleta(lz.astype(np.float32), cor); sb = P.sobe(1.5 - np.sqrt((u - .14) ** 2 + (v - .22) ** 2), 0, .6) * (1 - m) * .20; F.img = F.img * (1 - sb[..., None] * G([.45, .75, .8], np.float32)); F.img = F.img * (1 - .90 * m[..., None]) + C * .90 * m[..., None]; an = np.exp(-((q - 1) / (.8 * mm / r + .05)) ** 2) * .75; F.img = F.img * (1 - an[..., None] * (1 - P.hexa('#2F4A25' if cor == 'ganglio' else '#6B2219'))); bri = np.exp(-(((u + .35) / .32) ** 2 + ((v + .42) / .22) ** 2)) * .45; F.img = F.img + (1 - F.img) * bri[..., None]
