"""Rosto no exame neurológico: territórios do trigêmeo (182), língua com desvio (184b). uso: i_face_n.py s182a | s182b | s184b"""
import sys, os
from poses import *
from elenco import *
import cena, maos
P.CORES.update({'lingua_f': ['#F6CFC3', '#E7A89C', '#CE8078', '#A25652', '#6A3033']})
NV = 3


def territorios(cores=('#7F9DBB', '#EFD587', '#D27A62'), forca=.78):
    """V1, V2 e V3 pintados na pele, em ângulo em volta da cabeça e altura (repouso do homem)"""
    e = 4; g = np.zeros((3, 300 * e, 130 * e), np.uint8); at = lambda q: np.int32([[t * e, (1700 - z) * e] for t, z in q]); olho = [(4.6, 1577), (10., 1573), (15, 1575), (22, 1576), (28, 1574.5), (38, 1583), (50, 1603), (58, 1628), (62, 1655), (63, 1700)]
    boca = [(0, 1508.5), (12, 1508), (17, 1508), (26, 1512), (40, 1527), (54, 1552), (63, 1584), (66, 1618), (67, 1655), (68, 1700)]; baixo = [(88, 1700), (87, 1640), (86.5, 1596), (84, 1566), (79.5, 1548), (74, 1528), (67, 1504), (58, 1484), (46, 1470), (30, 1457), (14, 1448), (0, 1446)]
    cv2.fillPoly(g[0], [at([(0, 1700), (0, 1540.5), (3.4, 1541.5), (4.9, 1548), (4.0, 1560)] + olho)], 255); cv2.fillPoly(g[1], [at([(0, 1540.5), (3.4, 1541.5), (4.9, 1548), (4.0, 1560)] + olho + boca[::-1])], 255); cv2.fillPoly(g[2], [at(boca + baixo)], 255); K = [cv2.GaussianBlur(x.astype(np.float32) / 255, (0, 0), 2.2) for x in g]
    def f(c, T, A, sk):
        x, y, z = (np.nan_to_num(A[..., i], nan=1e4) for i in range(3)); th = np.degrees(np.arctan2(np.abs(x), -(y + 40.))); u, v = (np.clip(th, 0, 129.) * e).astype(np.float32), (np.clip(1700 - z, 0, 299) * e).astype(np.float32); ok = sk * ((z > 1440) & (z < 1700)) * P.sobe(z - (1458.5 + .30 * (y + 135)), -.6, .8)
        for k, h in zip(K, cores):
            m = cv2.remap(k, u, v, cv2.INTER_LINEAR); borda = np.clip(4 * m * (1 - m), 0, 1) * (m > .5); a = (np.clip(m * 1.0, 0, 1) * ok * forca)[..., None]; q = P.hexa(h); c = c * (1 - a) + (.42 * c * q * 1.16 + .58 * q * (.80 + .24 * T[..., None])) * a; c = c * (1 - .26 * (borda * ok)[..., None] * (1 - q * .6))
        return np.clip(c, 0, 1).astype(np.float32)
    return f


def s182(q):
    p = paciente(NV); de_pe(p, .14); a = q == 'a'; S = cena_(560, 700, (0, -44 if a else -34, 1556), 0 if a else 90, 0, 232 if a else 270); ele(S, p, ('camiseta',), oculos=False, bochecha=0.); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), territorios())
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.05); S.salva('i182' + q, reduz=int(560 * ESC)); s = 1; at = (lambda x, z: na_pele(p, (x, -120, z), (0, -1, 0))) if a else (lambda y, z: na_pele(p, (60, y, z), (1, 0, 0)))
    anota('i182' + q, **(dict(v1=G([10, -140, 1618]), v2=G([36, -130, 1540]), v3=G([14, -140, 1474]), nariz=G([0, -170, 1550])) if a else dict(v1=G([60, -112, 1612]), v2=G([60, -112, 1540]), v3=G([60, -104, 1486]), angulo=G([60, -54, 1484]), nariz=G([0, -168, 1552]), temp=G([70, -56, 1590]))))


def s182a(): s182('a')
def s182b(): s182('b')


def s184b():
    from boca3d import abre, lingua, dentes, pinta_lingua, pinta_mucosa; W, H = 620, 620; p = paciente(NV); de_pe(p, .14); abre(p, 15); S = cena_(W, H, (0, -60, 1487), 0, 0, 150); ele(S, p, ('camiseta',), oculos=False); S.cam[0]['k']['mais'] = maos.soma(S.cam[0]['k'].get('mais'), pinta_mucosa(p))
    v, f, A = lingua(p, desvio=-13., larg=17.6); u, s = A[:, 0], A[:, 1]; w = P.sobe(-u, -.10, .30) * P.sobe(s, .22, .5)      # metade direita do paciente (esquerda da imagem): fina e enrugada
    eixo = -13. * P.sobe(s, .3, 1.) ** 1.3; v = v.astype(float); v[:, 0] += (eixo - v[:, 0]) * .34 * w; sulcos = -np.abs(np.sin(17 * s + 3.2 * u + 1.3 * np.sin(9 * s))) ** .6 + .5 * np.sin(8 * u + 4 * s); N = cena.gente.normais(v, f) if hasattr(cena, 'gente') else __import__('gente').normais(v, f); v = v + N * ((-.6 + 1.5 * sulcos) * w * P.sobe(A[:, 2], .0, .5))[:, None]
    base = pinta_lingua(False, molhada=.45)
    def cor(c, T, A):
        c = base(c, T, A); u, s, k = (np.nan_to_num(A[..., i]) for i in range(3)); w = P.sobe(-u, -.10, .30) * P.sobe(s, .22, .5) * (k > 0); r = np.abs(np.sin(17 * s + 3.2 * u + 1.3 * np.sin(9 * s))); return (c * (1 - (w * (.08 + .62 * (1 - P.sobe(r, .0, .42))))[..., None] * (1 - P.hexa('#7A3C3C')))).astype(np.float32)
    S.objeto('lingua', [('lingua', v, f, A)], None, 'lingua', corfun=cor); S.objeto('dentes', *dentes(p), 'dente'); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cbed', amp=.04); S.salva('i184b', reduz=int(W * ESC)); t = lambda a, b: v[np.argmin((u - a) ** 2 + (s - b) ** 2 + (A[:, 2] < .2) * 9)]; anota('i184b', ponta=t(0, .98), fina=t(-.55, .72), boa=t(.55, .72), meio=t(0, .5))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
