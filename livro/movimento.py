"""Quadros de um desenho em movimento, feitos por deformação do quadro parado.

Cada função devolve o desenho deslocado de poucos pixels, para o filme curto das
aulas (`filme` no passo). Usado por livro/figuras-de-aula.py.
"""
import numpy as np
from PIL import Image


def puxar(im, dx, dy):
    """Desloca cada ponto por (dx, dy): o que estava em (x - dx, y - dy) aparece em (x, y)."""
    a = np.asarray(im, dtype=float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    x, y = np.clip(xx - dx, 0, w - 1.001), np.clip(yy - dy, 0, h - 1.001)
    x0, y0 = x.astype(int), y.astype(int)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    r = (a[y0, x0] * (1 - fx) + a[y0, x0 + 1] * fx) * (1 - fy) + (a[y0 + 1, x0] * (1 - fx) + a[y0 + 1, x0 + 1] * fx) * fy
    return Image.fromarray(r.round().astype('uint8'))


def malha(im):
    yy, xx = np.mgrid[0:im.height, 0:im.width].astype(float)
    return xx / im.width, yy / im.height


def suave(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def onda(im, fase):
    """Ondas que andam pela parede da barriga, vista de perfil (fig-24-2, quadro 1)."""
    x, y = malha(im)
    janela = suave((x - 0.27) / 0.07) * suave((0.545 - x) / 0.04)
    funda = suave((0.62 - y) / 0.4)
    sobe = 0.021 * im.height * np.sin(2 * np.pi * ((x - 0.27) / 0.085 - fase)) * janela * funda
    return puxar(im, 0, -sobe)


def expande(im, t, centro=(0.516, 0.615), raio=0.095):
    """A artéria se enche: tudo em volta dela se afasta do centro, as mãos inclusive (fig-26-4, quadro 0)."""
    x, y = malha(im)
    dx, dy = (x - centro[0]) * im.width, (y - centro[1]) * im.height
    r = np.hypot(dx, dy) + 1e-6
    R = raio * im.width
    forca = np.minimum(r / R, 1) * (1 - 0.8 * suave((r - 3.2 * R) / (2.6 * R))) * (1 - 0.85 * suave((dy / R + 0.1) / 1.1))
    a = 0.026 * im.width * t * forca
    return puxar(im, dx / r * a, dy / r * a)


def sobe(im, t, chao=0.66, topo=0.5):
    """A massa apoiada na artéria só sobe, e leva as duas mãos juntas (fig-26-4, quadro 1)."""
    x, y = malha(im)
    perto = 1 - 0.75 * suave((np.abs(x - 0.52) - 0.24) / 0.2)
    a = 0.032 * im.height * t * suave((chao - y) / (chao - topo)) * perto
    return puxar(im, 0, -a)


# A cova que a mão faz na parede (fig-27-1, quadro 0): x e profundidade, em frações.
COVA = ((0, 0.245, 0.285, 0.335, 0.37, 0.42, 0.50, 0.56, 0.59, 0.655, 0.70, 0.74, 1), (0, 0, 0.013, 0.06, 0.10, 0.123, 0.126, 0.115, 0.099, 0.049, 0.013, 0, 0))
# Logo abaixo da ponta dos dedos: o que está acima desta linha é a mão.
DEDOS = ((0, 0.25, 0.313, 0.36, 0.42, 0.47, 0.502, 0.545, 0.57, 0.583, 0.60, 0.618, 0.632, 0.642, 0.65, 1), (0.63, 0.64, 0.674, 0.70, 0.733, 0.765, 0.778, 0.762, 0.718, 0.736, 0.742, 0.728, 0.70, 0.655, 0.60, 0.60))


def afunda(im, t, solta):
    """A mão desce na parede, de t = 0 (só encosta) a t = 1 (fundo). `im` é a mão no fundo; `solta`, a parede livre."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    x, y = malha(im)
    # A parede livre ainda está ondulada do susto: primeiro fica reta, depois ganha a cova.
    b = np.asarray(solta).astype(float)
    escuro = b.sum(2) < 560
    escuro[:int(0.55 * h)] = False
    linha = np.where(escuro.any(0), escuro.argmax(0), 0.648 * h) / h
    beira = np.minimum(x[0], 1 - x[0])
    linha = np.where(beira < 0.03, 0.648, linha)
    nucleo = np.hanning(61) / np.hanning(61).sum()
    alisa = lambda v: np.convolve(np.pad(v, 30, mode='edge'), nucleo, mode='valid')
    desce = alisa(0.648 - linha) + t * alisa(np.interp(x[0], *COVA))
    parede = np.asarray(puxar(solta, 0, desce[None, :] * h * (1 - 0.35 * suave((y - 0.78) / 0.2)))).astype(float)
    # A mão livre do quadro solto sai; entra a do quadro fundo, mais alta.
    papel = np.median(b[int(0.56 * h):int(0.6 * h), int(0.05 * w):int(0.3 * w)], axis=(0, 1))
    parede = np.where((y < 0.56)[..., None], papel, parede)
    sobra = np.abs(a - papel).max(2)
    mao = np.clip((sobra - 6) / 18, 0, 1) * (y < np.interp(x[0], *DEDOS)[None, :])
    passo = round(0.126 * (1 - t) * h)
    camada, alfa = np.zeros_like(a), np.zeros((h, w))
    camada[:h - passo], alfa[:h - passo] = a[passo:], mao[passo:]
    return Image.fromarray((parede * (1 - alfa[..., None]) + camada * alfa[..., None]).round().clip(0, 255).astype('uint8'))


MOVIMENTOS = {'onda': onda, 'expande': expande, 'sobe': sobe, 'afunda': afunda}
