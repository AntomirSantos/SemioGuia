"""Penteados da paciente: solto (atrás da orelha esquerda, na frente do ombro direito) e preso."""
from fios import *
import personagens as PG
import corpo_mulher as CM


def pente_solto(p, N, th, s, risca=4., zig=None, ry=None):
    """para onde o fio vai em cada ponto. Nasce como na anatomia: na testa sai para a frente e para cima, na têmpora para baixo, no alto em volta do redemoinho.
    Depois cai da risca para os lados e só recua na altura da orelha"""
    x, y, z = p.T; lado = np.tanh((x - risca - 5.5 * np.sin(y / 9.) * sobe(y, 10, 50) - 9 * np.sin(z / 13.) * sobe(1600 - z, 0, 60)) / 1.2); alto = sobe(z, 1545, 1632); atras = sobe(y, -24, 24); g = np.zeros_like(p); esq = np.where(sobe(y, 10, 50) > .5, th > 0, x > risca) if zig is None else zig; q = np.abs(th)
    fre = 1 - sobe(q, .85, 1.75) if ry is None else 1 - sobe(ry, -92, 24); nasce = 1 - sobe(s, 4, 26)   # fre: raízes da frente
    g[:, 2] = -1.05 + .62 * alto * (1 - atras); g[:, 0] += lado * (1.25 * (1 - atras) + .16 * atras) * alto; g[:, 1] += alto * (fre * (-.20 * nasce + .50 * (1 - nasce)) + (1 - fre) * .80 * (1 - .45 * sobe(s, 50, 140)))
    # têmpora: para baixo e um pouco para trás, deitado
    tp = sobe(q, .55, .75) * (1 - sobe(q, 1.45, 1.8)); g[:, 1] += tp * .34 * sobe(z, 1500, 1530) * (1 - alto)
    orel = sobe(z, 1500, 1532) * (1 - sobe(z, 1566, 1598))      # faixa em que o cabelo recua para a orelha
    # esquerda: desce pela têmpora, passa por cima da ponta da orelha, assenta atrás dela e abre nas costas; uma mecha estreita cai na frente do ombro
    fe = esq & (q > .42) & (q < 1.04); te = esq & ~fe
    g[:, 1] += np.where(te, 2.1 * np.maximum(orel, sobe(z, 1466, 1500) * (1 - sobe(z, 1532, 1566))) * (1 - sobe(y, -8, 18)), 0); g[:, 1] += np.where(te, .95 * (1 - sobe(y, 20, 60)) * sobe(1492 - z, 0, 40), 0); g[:, 0] += np.where(te, np.clip((88 * np.clip((np.pi - q) / (np.pi - 1.04), 0, 1) ** .8 - x) / 16., -.9, .9) * sobe(1512 - z, 0, 50), 0)   # atrás: reparte por igual da orelha até o meio, sem deixar vão
    g[:, 1] += np.where(fe, (1.15 * orel + .35 * sobe(z, 1532, 1566) * (1 - sobe(z, 1588, 1612))) * (1 - sobe(y, -52, -26)), 0); g[:, 1] += np.where(fe, -1.05 * sobe(1512 - z, 0, 46) * sobe(y, -74, -36), 0); g[:, 0] += np.where(fe, np.clip((58 + 62 * (q - .42) - x) / 16., -.95, .95) * sobe(1505 - z, 0, 60), 0)
    # direita: emoldura o rosto, cobre a orelha e cai na frente do ombro; a parte de trás fica atrás
    fr = ~esq & (q < 2.05); g[:, 1] += np.where(fr, (1.15 * orel + .35 * sobe(z, 1532, 1566) * (1 - sobe(z, 1588, 1612))) * (1 - sobe(y, -58, -30)), 0); g[:, 1] += np.where(fr, -(.45 + .75 * sobe(q, 1.0, 2.0)) * sobe(1500 - z, 0, 56) * sobe(y, -70, -34), 0); g[:, 0] += np.where(fr, np.clip((-(52 + 38 * q) - x) / 16., -.95, .95) * sobe(1505 - z, 0, 70), 0)
    tr = ~esq & (q >= 2.05); g[:, 1] += np.where(tr, .55 * sobe(1480 - z, 0, 60) * (1 - sobe(y, 40, 76)), 0); g[:, 0] += np.where(tr, np.clip((-86 * np.clip((np.pi - q) / (np.pi - 2.05), 0, 1) ** .9 - x) / 16., -.9, .9) * sobe(1512 - z, 0, 50), 0); return g


def cola_solto(p, th, s):
    """o cabelo assenta na cabeça até a altura da orelha; dali para baixo cai solto"""
    return 1.35 * sobe(p[:, 2], 1512, 1560)


def solto(p, malhas, n=42000, m=60, sem=5):
    t0 = time.time(); R = PG.Rosto.M['female']; ca = Campo(malhas); v = p.v0.astype(float); P0, N0, th, d, A = raizes(v, p.f, v, CM.linha_fem, R['topo'], n, sem, macio=6., orelha=CM.orelha_fem); r = np.random.default_rng(sem + 1); n = len(P0); q = np.abs(th)
    alt = sobe(A[:, 2], 1490, 1630); topete = sobe(A[:, 2], 1572, 1604) * (1 - sobe(A[:, 1], -78, 34)); db = cKDTree(P0[np.abs(d) < 2.5]).query(P0)[0]; cam = 2.4 + (15.5 + 1.5 * topete) * alt ** .75 * (1 - (1 - np.sqrt(r.random(n))) * (.62 - .34 * sobe(alt, .6, 1.))) * (.34 + .66 * sobe(db, 0, 40)) + 1.2 * r.random(n); frente = ((A[:, 0] < 4) & (q < 2.05)) | ((A[:, 0] > 4) & (q > .42) & (q < 1.04)); fim = np.where(frente, 1200, 1232) + 20 * np.sin(np.degrees(th) / 23.) + r.normal(0, 10, n); comp = np.clip((A[:, 2] - fim) * 1.04 + 66 * alt, 170, 620) * r.uniform(.92, 1., n)
    cost = (q > .60) & (q < 1.32) & (A[:, 2] < 1552); penug = (d < 3.2) & (q < 1.3); curto = cost | (penug & (r.random(n) < .45)); comp[cost] = r.uniform(10, 34, cost.sum()) * sobe(A[cost, 2], 1488, 1530) + 7; k = curto & ~cost; comp[k] = r.uniform(12, 46, k.sum()); cam[curto] = .8 + .9 * r.random(curto.sum())
    Nb = N0 * (1 - .62 * topete[:, None]) + G([0, .10, .62]) * topete[:, None]; Nb /= np.linalg.norm(Nb, axis=1, keepdims=True); X = penteia(ca, P0, Nb, th, lambda a, b, c, e: pente_solto(a, b, c, e, ry=A[:, 1]), comp, cam, cola=cola_solto, lev=.45 + .40 * topete, ergue=.55 + .20 * topete); print('penteado', X.shape, round(time.time() - t0, 1)); X = reamostra(X, comp, 6., m); X = amacia(X, vezes=8); L = ~curto; Y, dono = mechas(X[L], niveis=((120, .55, .16, 1.), (1000, .66, .10, .85), (8000, .58, .04, .7)), onda=8.); X[L] = Y; X = solta_fios(X, voa=.010); X = aperta(X, ca); X = tira_de_dentro(X, ca, folga=1.2); print('mechas', round(time.time() - t0, 1)); esp = np.where(curto, .42, 1.) * (.55 + .45 * sobe(d, 0, 9)); Q = X[:, ::6]; na = (np.abs(Q[..., 0]) > 64) & (((Q[..., 1] + 35) / 25) ** 2 + ((Q[..., 2] - 1517) / 35.) ** 2 < 1); esp = np.where(curto & na.any(1), 0., esp); esp = np.where(cost & (r.random(n) > .12 + .88 * sobe(A[:, 2], 1494, 1546)), 0., esp); return X.astype(np.float32), dict(th=th, d=d, alt=alt, esp=esp.astype(np.float32)), ca


if __name__ == '__main__':
    p = PG.mulher(2); cam = PG.roupa(p, 'camiseta'); k = p.a0[:, 2] > 1050; u, g = PG.parte(p.v0, p.f, k); X, info, ca = solto(p, [(p.v0[u], g), (cam[0][1], cam[0][2])], n=int(sys.argv[1]) if len(sys.argv) > 1 else 9000); np.savez_compressed('../rostos/fios_solto.npz', X=X, esp=info['esp']); print(X.shape, X.min((0, 1)).round(), X.max((0, 1)).round())
    import cv2
    ims = []
    for (rx, ry) in ((1, 0), (0, -1), (0, 1), (-1, 0)):
        q = X[::3]; h = q[..., 0] * rx + q[..., 1] * ry; W = 460; mm = .95; im = np.full((620, W, 3), 250, np.uint8); a = np.stack([(h / mm + W / 2), (1690 - q[..., 2]) / mm], -1); pr = np.argsort((q @ np.cross([rx, ry, 0], [0, 0, 1])).mean(1)); cs = np.random.default_rng(0).integers(40, 150, len(q))
        for i in pr: cv2.polylines(im, [np.round(a[i] * 8).astype(np.int32)], False, (int(cs[i] * .6), int(cs[i] * .75), int(cs[i])), 1, cv2.LINE_AA, 3)
        ims.append(im)
    cv2.imwrite('../fios0.png', np.hstack(ims))
