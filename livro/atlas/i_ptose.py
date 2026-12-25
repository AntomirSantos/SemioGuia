"""Duas pálpebras caídas (figura 179). uso: i_ptose.py s179a | s179b | s179c"""
from olho import *
FI = float(os.environ.get('FINO', 2)) / 2.; XS = CIMA[0]; XB = BAIXO[0]
HORNER = (XS, [-2.35, -1.5, .35, 1.95, 2.1, 1.35, .15, -.95]); SOBE_B = (XB, [-2.2, -2.75, -3.6, -4.6, -4.85, -4.3, -2.8, -.6]); CAIDA = (XS, [-2.5, -2.75, -3.35, -4.15, -4.45, -4.0, -2.75, -1.1]); ERGUIDA = (XS, [-2.0, .2, 4.2, 6.9, 7.2, 6.0, 3.2, -.2])


def cola_polegar(o, ponto, giro, mm, esc=1.):
    """polegar do médico (com unha) colado com a ponta em 'ponto' (mm do rosto); giro em graus, 0 = aponta para cima"""
    q = np.load('../pl/polegar.npz'); im, al = q['img'].astype(np.float32) / 255, q['a'].astype(np.float32) / 255; k = esc * float(q['mm']) / mm; an = np.radians(giro); px, py = o.px(*ponto); h0, w0 = al.shape; W, H = o.W, o.H; F = o.F
    M = np.float32([[k * np.cos(an), k * np.sin(an), 0], [-k * np.sin(an), k * np.cos(an), 0]]); M[:, 2] = np.float32([px, py]) - M[:, :2] @ np.float32([w0 * .47, 52.]); I2 = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); A = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR)
    so = P.borra(cv2.warpAffine(A, np.float32([[1, 0, 1.4 / mm], [0, 1, 1.0 / mm]]), (W, H)), 1.5 / mm) * (1 - A); F.img = F.img * (1 - (.42 * so)[..., None] * (1 - P.hexa('#8A5038'))); F.img = (F.img * (1 - A[..., None]) + I2 * A[..., None]).astype(np.float32)


def cena_olhos(nome, **doente):
    W, H, mm = int(1240 * FI), int(500 * FI), .0952 / FI; o = Olhos(W, H, mm, (0, 5.2), 7); o.rosto(); o.olho(-32.5, -1, **doente); o.olho(32.5, 1, rp=2.3); o.tudo()
    if nome[-1] == 'c': cola_polegar(o, (-33.0, 9.4), 226, mm)
    cena.moldura(o.F, lados='cbed', amp=.03); o.salva(nome, 1240)


def s179a(): cena_olhos('i179a', rp=1.05, cima=HORNER, baixo=SOBE_B, prega=CIMA)
def s179b(): cena_olhos('i179b', rp=3.6, cima=CAIDA, prega=CIMA, cil=-1, olha=(5., -1.4))
def s179c(): cena_olhos('i179c', rp=3.75, cima=ERGUIDA, olha=(5.6, -1.7))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
