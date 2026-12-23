"""Vista rápida de malhas: cinza por normal, de vários lados. espia([(v,f,cor)...], saida, azs, centro, larg)"""
from elenco import *
def espia(ms, saida, azs=(0, 35, 90, 180), centro=(0, 0, 1010.), larg=1000., H=900, el=4):
    W = int(H * .72); ims = []
    for az in azs:
        r, u = olha(az, el); c = Camada(); [c.junta(f'm{i}', np.asarray(v, np.float32), f, 0) for i, (v, f, _) in enumerate(ms)]; vi = Vista(G(centro, float), r, u, larg * .72, W, H); Z, N, I = vi.raios(c.fecha()); im = np.ones((H, W, 3), np.float32) * .97; l = G([-.45, .55, .70]); l /= np.linalg.norm(l); s = np.clip(np.abs(N[..., 2]) * .25 + np.clip(N @ l, 0, 1) * .75, 0, 1)
        for i, (_, _, cor) in enumerate(ms): m = I == i; im[m] = P.hexa(cor) * (.25 + .75 * s[m][:, None])
        ims.append(im)
    cv2.imwrite(saida, (np.hstack(ims)[..., ::-1] * 255).astype(np.uint8)); print(saida, np.hstack(ims).shape)
