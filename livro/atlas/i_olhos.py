"""Olhos do lote B: 50 (altura da pálpebra), 53 (olho vermelho). uso: i_olhos.py s50a | s50b | s50c | s53a | s53b"""
from olho import *
FI = float(os.environ.get('FINO', 2)) / 2.; XS = CIMA[0]
RETRAI = (XS, [-2.0, .2, 4.1, 7.0, 7.25, 5.85, 3.0, -.4]); BAIXA = (XS, [-2.6, -1.9, -.5, .6, .7, .2, -.8, -1.7]); FICA = (XS, [-2.2, -.7, 2.0, 4.0, 4.15, 3.1, 1.3, -.8])
DESCE = (BAIXO[0], [-2.6, -3.7, -5.3, -6.9, -7.2, -6.3, -4.2, -1.4])


def par(nome, cima, baixo=BAIXO, olha=None):
    W, H, mm = int(1240 * FI), int(440 * FI), .0952 / FI; o = Olhos(W, H, mm, (0, 3.4), 7); o.rosto()
    for l in (-1, 1): o.olho(l * 32.5, l, rp=2.3, cima=cima, baixo=baixo, olha=olha)
    o.tudo(); cena.moldura(o.F, lados='cbed', amp=.03); o.salva(nome, 1240)


def fios(s, b, caminhos, cor, forca, grosso=(90, 190), borra=.5):
    """vasos finos sobre a esclera; caminhos em (X, Y) do olho"""
    vz = np.zeros((s.H, s.W), np.uint8); r = np.random.default_rng(5)
    for q in caminhos: u, v = s.px(q[:, 0] * b['lado'] + b['cx'], q[:, 1] + b['dy']); cv2.polylines(vz, [np.round(np.stack([u, v], 1) * 16).astype(np.int32)], False, int(r.uniform(*grosso)), max(1, int(round(1.1 * FI))), cv2.LINE_AA, 4)
    return P.borra(vz.astype(np.float32) / 255, borra)


def conjuntivite(s, b, c, X, Y, rho, ri):
    n = P.ruido(s.H, s.W, 2.6 / s.mm, 3, 14) - .5; w = (P.sobe(rho + 1.6 * n, ri + 1.2, ri + 7.4) ** .8 * .74 * (rho > ri))[..., None]; c = c * (1 - w * (1 - P.hexa('#E4685A'))); r = np.random.default_rng(8); C = []
    for _ in range(150):
        a = r.uniform(0, 2 * np.pi); R0 = r.uniform(12., 15.5); q = G([R0 * np.cos(a), R0 * .74 * np.sin(a)]); al = r.uniform(ri + .9, ri + 4.5); d = -q / np.linalg.norm(q); pts = [q]
        for _ in range(60):
            d = .82 * d + .18 * (-q / np.linalg.norm(q)) + r.normal(0, .26, 2); d /= np.linalg.norm(d); q = q + d * .26; pts.append(q)
            if np.linalg.norm(q) < al: break
        C.append(G(pts))
    return c * (1 - (.74 * fios(s, b, C, None, 1, (110, 255)))[..., None] * (rho > ri + .6)[..., None] * (1 - P.hexa('#B32E28')))


def ciliar(s, b, c, X, Y, rho, ri):
    n = P.ruido(s.H, s.W, 1.6 / s.mm, 3, 14) - .5; w = (np.exp(-(np.clip(rho + .8 * n - ri, 0, None) / 2.9) ** 2.2) * .82 * (rho > ri - .1))[..., None]; c = c * (1 - w * (1 - P.hexa('#C33A50'))); r = np.random.default_rng(8); C = []
    for _ in range(260):
        a = r.uniform(0, 2 * np.pi); l = r.uniform(1.4, 4.4); t = np.linspace(0, 1, 9); rr = ri + .15 + l * t; aa = a + np.cumsum(r.normal(0, .010, 9)); C.append(np.stack([-.2 + rr * np.cos(aa), .1 + rr * np.sin(aa)], 1))
    return c * (1 - (.72 * fios(s, b, C, None, 1, (110, 235)))[..., None] * (rho > ri)[..., None] * (1 - P.hexa('#8E1E38')))


def um(nome, rp, extra):
    W, H, mm = int(840 * FI), int(640 * FI), .0612 / FI; o = Olhos(W, H, mm, (33., 1.2), 7); o.rosto(); o.olho(32.5, 1, rp=rp, extra=extra, nvasos=10); o.tudo(); cena.moldura(o.F, lados='cbed', amp=.03); o.salva(nome, 840)


if __name__ == '__main__':
    q = sys.argv[1]
    if q == 's50a': par('i50a', CIMA)
    if q == 's50b': par('i50b', RETRAI)
    if q == 's50c': par('i50c', FICA, DESCE, (-.2, -3.9))
    if q == 's53a': um('i53a', 2.5, conjuntivite)
    if q == 's53b': um('i53b', 1.15, ciliar)
