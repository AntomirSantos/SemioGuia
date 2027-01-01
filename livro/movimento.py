"""Quadros de um desenho em movimento, feitos por deformação do quadro parado.

Cada função devolve o desenho deslocado de poucos pixels, para o filme curto das
aulas (`filme` no passo). Usado por livro/figuras-de-aula.py.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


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


def engole_fora(im, t):
    """Um gole de água, de perfil: o bócio e a laringe sobem juntos (tireoide-e-pescoco-1, quadro 2)."""
    x, y = malha(im)
    w = suave((y - 0.27) / 0.15) * (1 - suave((y - 0.54) / 0.18)) * suave((x - 0.24) / 0.13)
    return puxar(im, 0, -0.082 * im.height * t * w)


# A janela na pele por onde se vê a tireoide (tireoide-e-pescoco-1, quadro 0): ângulo e raio a partir do centro.
JANELA = [(0.5, 0.288), (0.60, 0.315), (0.655, 0.385), (0.69, 0.48), (0.713, 0.62), (0.70, 0.735), (0.625, 0.825), (0.5, 0.848), (0.385, 0.828), (0.305, 0.745), (0.288, 0.62), (0.312, 0.48), (0.35, 0.385), (0.40, 0.315)]


def janela(w, h):
    cx, cy = 0.5, 0.56
    ang = np.array([np.arctan2(b - cy, a - cx) for a, b in JANELA])
    raio = np.array([np.hypot(a - cx, b - cy) for a, b in JANELA])
    o = np.argsort(ang)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = xx / w - cx, yy / h - cy
    r = np.interp(np.arctan2(dy, dx), ang[o], raio[o], period=2 * np.pi)
    return np.clip((r - np.hypot(dx, dy)) * w / 2, 0, 1)


def caroco(im, centro, raio):
    """Um nódulo redondo pintado sobre o lobo, com a textura que já estava ali."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = (xx - centro[0] * w) / (raio * w), (yy - centro[1] * h) / (raio * w)
    r = np.hypot(dx, dy)
    dentro = np.clip((1 - r) * raio * w / 1.5, 0, 1)[..., None]
    sombra = np.clip((1.16 - np.hypot(dx - 0.07, dy - 0.1)) * 4, 0, 1)[..., None] * (1 - dentro)
    z = np.sqrt(np.clip(1 - r * r, 0, 1))
    luz = np.clip(0.52 * z - 0.42 * dx - 0.52 * dy, 0, 1)[..., None]
    cor = np.array([196, 84, 70]) * (1 - luz) + np.array([255, 190, 165]) * luz
    lum = a.mean(2)
    grao = (lum - np.asarray(Image.fromarray(lum.clip(0, 255).astype('uint8')).resize((w // 12, h // 12), Image.BILINEAR).resize((w, h), Image.BILINEAR)).astype(float))[..., None]
    cor = cor + np.clip(grao, -14, 14) * 0.5
    beira = np.clip(1 - np.abs(r - 0.965) * raio * w / 1.3, 0, 1)[..., None]
    cor = cor * (1 - 0.55 * beira) + np.array([110, 40, 34]) * 0.55 * beira
    a = a * (1 - 0.34 * sombra)
    return Image.fromarray((a * (1 - dentro) + cor * dentro).round().clip(0, 255).astype('uint8'))


def engole_dentro(im, t):
    """O mesmo gole por dentro: a tireoide sobe presa à laringe, com o nódulo (quadro 0)."""
    im = caroco(im, (0.603, 0.575), 0.037)
    x, y = malha(im)
    d = 0.082 * t
    w = (1 - suave((np.abs(x - 0.5) - 0.145) / 0.06)) * (1 - suave((y - 0.665 + d) / 0.15))
    dentro = janela(im.width, im.height)[..., None]
    mexido = np.asarray(puxar(im, 0, -d * im.height * w)).astype(float)
    parado = np.asarray(im).astype(float)
    return Image.fromarray((mexido * dentro + parado * (1 - dentro)).round().astype('uint8'))


def mudar_pupilas(im, olhos):
    """Muda o tamanho das pupilas: cada olho é (x, y, raio da íris, raio de agora, raio novo[, borda da pálpebra]), em pixels."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    for cx, cy, iris, antes, depois, *teto in olhos:
        r = np.hypot(xx - cx, yy - cy)
        perto = (r < iris) & (yy > (teto[0] if teto else 0))
        # O brilho branco sai antes de esticar e volta depois, do mesmo tamanho.
        brilho = (a.min(2) > 205) & (r < 0.6 * iris) & perto
        alfa = np.asarray(Image.fromarray((brilho * 255).astype('uint8')).resize((w, h))).astype(float) / 255
        alfa = np.maximum.reduce([np.roll(np.roll(alfa, i, 0), j, 1) for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2)])
        outro = a[:, np.clip((2 * cx - np.arange(w)).round().astype(int), 0, w - 1)]
        limpo = Image.fromarray(np.where((alfa > 0)[..., None] & perto[..., None], outro, a).round().astype('uint8'))
        de = np.where(r < depois, r * antes / depois, antes + (r - depois) * (iris - antes) / (iris - depois))
        k = np.where(perto, de / np.maximum(r, 1e-6), 1)
        novo = np.asarray(puxar(limpo, (xx - cx) * (1 - k), (yy - cy) * (1 - k))).astype(float)
        m = (alfa * perto)[..., None]
        a = np.where(perto[..., None], novo * (1 - m) + a * m, a)
    return Image.fromarray(a.round().clip(0, 255).astype('uint8'))


def espelhar_metade(im):
    """Repete a metade esquerda do outro lado: os dois olhos ficam iguais."""
    meia = im.crop((0, 0, im.width // 2, im.height))
    novo = im.copy()
    novo.paste(meia.transpose(Image.FLIP_LEFT_RIGHT), (im.width - meia.width, 0))
    return novo


def avermelhar(im, cx, cy, iris):
    """O anel vermelho em volta da íris, com vasos em raio, só no branco do olho."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    dx, dy = xx - cx, yy - cy
    r, ang = np.hypot(dx, dy), np.arctan2(dy, dx)
    # Branco do olho: claro e quase sem cor, colado na íris. A pele é clara, mas alaranjada.
    branco = (a.min(2) > 120) & (a.max(2) - a.min(2) < 42) & (r < 2.1 * iris) & (r > 0.9 * iris)
    m = np.asarray(Image.fromarray((branco * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.6))) / 255
    raios = 0.5 + 0.5 * np.sin(ang * 46 + 1.7 * np.sin(ang * 9) + 0.05 * r)
    forca = np.clip(1.25 - (r / iris - 1) / 0.62, 0, 1) ** 1.15
    k = (m * forca * (0.62 + 0.34 * raios ** 2))[..., None]
    return Image.fromarray((a * (1 - k) + np.array([196, 52, 74]) * k).round().clip(0, 255).astype('uint8'))


# A placa da difteria: as duas amígdalas, os arcos e a úvula (frações da boca aberta de `fig-14-3`).
PLACA = [(.265, .62), (.25, .52), (.295, .45), (.37, .415), (.45, .425), (.5, .435), (.55, .425), (.63, .415), (.705, .45), (.75, .52), (.735, .62),
         (.66, .65), (.625, .6), (.605, .52), (.575, .475), (.545, .48), (.528, .555), (.5, .585), (.472, .555), (.455, .48), (.425, .475),
         (.395, .52), (.375, .6), (.34, .65)]


def placa(im):
    """Cobre a garganta com uma membrana acinzentada, de borda irregular, que passa da amígdala."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    nuvem = lambda raio, semente: np.asarray(Image.fromarray((np.random.default_rng(semente).random((h, w)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(raio))).astype(float)
    def ruido(raio, semente):
        n = nuvem(raio, semente)
        return (n - n.mean()) / n.std()
    forma = Image.new('L', (w, h), 0)
    ImageDraw.Draw(forma).polygon([(x * w, y * h) for x, y in PLACA], fill=255)
    perto = np.asarray(forma.filter(ImageFilter.GaussianBlur(w * .008))) / 255
    campo = perto + (.1 * ruido(w * .011, 3) + .04 * ruido(w * .004, 5)) * (perto > .08)
    dentro = Image.fromarray(((campo > .5) * 255).astype('uint8'))
    suave = lambda raio, m=dentro: np.asarray(m.filter(ImageFilter.GaussianBlur(w * raio)))[..., None] / 255
    macia, miolo = suave(.0014), suave(.006)
    luz = np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(w * .006))).astype(float)
    cor = np.array([222, 214, 192]) + (5 * ruido(w * .014, 7) + 2.5 * ruido(w * .002, 9) + .16 * (luz - 120))[..., None]
    cor -= np.clip(1.02 - miolo, 0, 1) * np.array([70, 84, 84])
    # Traço escuro na borda, como no resto do desenho, e uma sombra curta em volta.
    grosso = round(w * .0022) * 2 + 1
    traco = suave(.0008, Image.fromarray(np.asarray(dentro.filter(ImageFilter.MaxFilter(grosso))) - np.asarray(dentro.filter(ImageFilter.MinFilter(grosso)))))
    a = a * (1 - .35 * suave(.009) * (1 - macia))
    a = a * (1 - macia) + cor * macia
    a = a * (1 - .62 * traco) + np.array([112, 66, 58]) * .62 * traco
    return Image.fromarray(a.round().clip(0, 255).astype('uint8'))


def fechar_janela(im):
    """O mesmo pescoço sem a janela: só a pele, com o relevo do pomo de Adão, dos músculos e da fúrcula."""
    a = np.asarray(im).astype(float)
    h, w = a.shape[:2]
    borrar = lambda m, raio: np.asarray(Image.fromarray(m.round().clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(w * raio))).astype(float)
    # A janela e uma folga em volta, para levar junto o contorno dela.
    dentro = (borrar(janela(w, h) * 255, .012) > 6).astype(float)
    pele = a
    for raio in (.11, .035):
        peso = borrar((1 - dentro if raio == .11 else np.ones((h, w))) * 255, raio)[..., None]
        fundo = borrar(pele * ((1 - dentro)[..., None] if raio == .11 else 1), raio) / np.maximum(peso / 255, .004)
        pele = a * (1 - dentro[..., None]) + fundo * dentro[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    x, y = xx / w, yy / h
    mancha = lambda cx, cy, rx, ry: np.exp(-(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2))
    relevo = 13 * mancha(.5, .41, .03, .05) - 19 * mancha(.5, .475, .05, .016) - 8 * mancha(.455, .42, .014, .06) - 8 * mancha(.545, .42, .014, .06) - 30 * mancha(.5, .79, .045, .03)
    for lado in (-1, 1):
        # Esternocleidomastóideo: do canto de cima da janela até a fúrcula. Clavícula: dali para o ombro.
        t = np.clip((y - .24) / (.77 - .24), 0, 1)
        fio = .5 + lado * (.19 - .145 * t ** .85)
        relevo += (7 * np.exp(-((x - fio - lado * .018) / .016) ** 2) - 13 * np.exp(-((x - fio) / .0075) ** 2)) * np.exp(-((y - .55) / .2) ** 4)
        osso = .8 - .1 * np.abs(x - .5) / .3
        longe = np.clip((lado * (x - .5) - .05) / .03, 0, 1) * np.clip((.36 - lado * (x - .5)) / .12, 0, 1)
        relevo += (9 * np.exp(-((y - osso) / .014) ** 2) - 15 * np.exp(-((y - osso - .027) / .01) ** 2)) * longe
    grao = np.random.default_rng(4).normal(0, 1, (h, w))
    grao = borrar(grao * 30 + 128, .0012) - 128
    pele = pele + (grao * .14 * dentro)[..., None] + relevo[..., None] * np.array([.75, 1, 1.05])
    return Image.fromarray(pele.round().clip(0, 255).astype('uint8'))


def escurecer(im):
    """A sala escura: a pele e o branco dos olhos ficam azulados, e o papel em volta continua claro."""
    a = np.asarray(im).astype(float)
    fora = Image.fromarray(((np.abs(a - np.array([255, 252, 247])).max(2) > 9) * 255).astype('uint8')).copy()
    for canto in ((0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)):
        ImageDraw.floodfill(fora, canto, 128)
    dentro = Image.fromarray(((np.asarray(fora) != 128) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    dentro = (np.asarray(dentro) / 255)[..., None]
    cinza = a.mean(2, keepdims=True)
    escuro = (0.55 * a + 0.45 * cinza) * np.array([0.56, 0.60, 0.72])
    return Image.fromarray((a * (1 - dentro) + escuro * dentro).round().astype('uint8'))


MOVIMENTOS = {'onda': onda, 'expande': expande, 'sobe': sobe, 'afunda': afunda, 'engole-fora': engole_fora, 'engole-dentro': engole_dentro}
