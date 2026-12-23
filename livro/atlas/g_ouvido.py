"""Ouvido: puxar a orelha, apertar o trago, palpar a mastoide (osso temporal em transparência)."""
from elenco import *
import cena, orelha, pickle
GU = '../pl/_ouvido.pkl'; W, H = 900, 860; CO, ES = (-47.5, 1503.), .94; C = (0, -33, 1504); p = mulher(3); de_pe(p, .14); S = cena_(W, H, C, 90, 0, 122); vi, F = S.vi, S.F
xx = (np.arange(S.W) + .5 - S.W / 2)[None] * vi.mm * np.ones((S.H, 1)); yy = C[1] + xx; zz = C[2] - (np.arange(S.H) + .5 - S.H / 2)[:, None] * vi.mm * np.ones((1, S.W))
if '-g' in sys.argv: F.img = pickle.load(open(GU, 'rb'))
else:
    p.sem_penugem = True; ela(S, p, ('camiseta',), 'preso'); c = S.cam[0]; c['cam'], X, FA = orelha.encaixa(p, c['cam'], 'L', centro=CO, esc=ES); c['k']['mais'] = orelha.cor(CO, esc=ES)
    def onde(A): y, z = A[..., 1], A[..., 2]; e = np.sqrt(((y + 36) / 25.) ** 2 + ((z - 1506) / 36.) ** 2); return (P.sobe(e, 1.02, 1.5) * np.maximum(P.sobe(y, -52, -36), P.sobe(z, 1546, 1562))).astype(np.float32)
    c['k']['couro_onde'] = onde; S.pinta(luz=LZ_, amostras=18, peso=.6); pickle.dump(F.img, open(GU, 'wb'))
# osso temporal: a mastoide atrás da orelha
leva = lambda v: (v * G([.93, .922, .983]) + G([0, 32.2, 25.6])).astype(np.float32); co, se = np.cos(np.radians(14)), np.sin(np.radians(14)); a = ((yy - CO[0]) * co - (zz - CO[1]) * se) / ES; b = ((yy - CO[0]) * se + (zz - CO[1]) * co) / ES; d2 = orelha._dist2(orelha.CONTORNO, a, b)
lum = P.borra(F.img.mean(2), 6 * S.e); pele = P.sobe(lum, .52, .68) * P.sobe(d2, .8, 3.) ; c = cena.Camada(); v, f = cena.malha('FJ3281'); v = v.copy(); v[:, 2] -= 10. * np.exp(-((v[:, 1] + 67) / 9.5) ** 2) * P.sobe(1508 - v[:, 2], 0, 20); c.junta('t', leva(v), f, 5); c.fecha(); Z, N, I = cena.mapas(vi, c); zona = P.sobe(1.28 - np.sqrt(((yy + 30) / 18.) ** 2 + ((zz - 1496) / 26.) ** 2), 0, .42); alf = P.borra((.70 * pele * zona).astype(np.float32), 2 * S.e)
cena.pinta(F, vi, Z, N, I, c.nomes, lambda n: 'osso', alfa=alf, hachura=.22, linha=.95, quina=.6); cena.moldura(F); S.salva('ouvido', reduz=int(W * ESC))
