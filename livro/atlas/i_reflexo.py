"""Reflexo patelar por dentro (187): perna sentada, quadríceps, patela e ligamento em transparência, martelo e o contorno da perna chutando. uso: i_reflexo.py s187"""
import sys, os, json, cv2
from poses import *
from elenco import *
import pe, cena, objetos as O
from tronco import malha
from arterias import cadeia
from i_vasc import leva
from barriga import sem_bracos
un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'osso_v': ['#FFFBF0', '#F4E8CE', '#D9C39A', '#A88B62', '#604A31'], 'quad_c': ['#F4A694', '#DB7462', '#B64E40', '#7E2D24', '#4A1812'], 'lig_c': ['#FFFDF4', '#F6EFDC', '#DFD3B8', '#AB9E81', '#685C46']})


def pose(chute=0.):
    p = paciente(2); de_pe(p, .14); a = np.radians(chute)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(s * .10, -1, -.03), perna=(s * .02, -np.sin(a if l == 'L' else 0.) - .04, -np.cos(a if l == 'L' else 0.)), pe=(s * .10, -1, -.16 if l == 'L' else -.10))
    p.base = (p.base[0], G([0., 0., 900.]) - p.junta('coxa.L')); p.T = None; return p


def s187():
    W, H = 1000, 900; larg = 880.; p = pose(); jo = p.junta('perna.L'); C = (0, jo[1] + 118., jo[2] - 168.); S = cena_(W, H, C, 90, 0, larg)
    moveis(S, maca(-300, 300, p.junta('coxa.L')[2] - 82., larg=640, gros=70, y=jo[1] + 90 + 320 + 28., chao_=C[2] - 620)); ele(S, p, ('short',), cabelo=False, so=lambda q: sem_bracos(q) > .5)
    # martelo na direção do ligamento
    os_ = {n: (v, f) for n, v, f in pe.ossos_pose(p, 'L')}; pat = os_['patela'][0]; ti = os_['tibia'][0]; pc = pat.mean(0); R_, b_ = p._fk(); eixo = p.junta('pe.L') - jo; eixo /= np.linalg.norm(eixo); frente = G([0, -1., 0]) - eixo * (G([0, -1., 0]) @ eixo); frente /= np.linalg.norm(frente)
    infp = pat[np.argmax(pat @ eixo)]; sup = pat[np.argmin(pat @ eixo)]; k = np.abs((ti - jo) @ eixo - 62) < 9; tub = ti[k][np.argmax(ti[k] @ frente)]; meio = (infp + tub) / 2
    ini = meio + frente * 200; v, f = p.pele(); d = np.linalg.norm(np.cross(v - ini, -frente), axis=1); m = (d < 10) & ((v - ini) @ -frente > 0); alvo = v[m][np.argmin((v[m] - ini) @ -frente)]
    d_ = un(eixo * .90 - frente * .40); Rm = O.quadro(d_, (1., 0, 0)); sg = np.sign(Rm[:, 1] @ -frente); moveis(S, O.martelo(alvo + frente * 1.5 - Rm @ G([102., 33.5 * sg, 9.]), d_, (1., 0, 0)))
    S.pinta(luz=LZ_, amostras=16); lv = pe.livre_de(S, next(k for k, c in enumerate(S.cam) if c['p'] is not None))[0]; por = lambda pcs, cor, al, h=.14: pe.por_dentro(S, pcs, cor, al, hachura=h, livre=lv)
    por([(n, *os_[n]) for n in ('femur', 'tibia', 'fibula')], 'osso', .66)
    L = leva(p, 'L')
    cx = un(jo - p.junta('coxa.L')); lim = (sup - cx * 26.) @ cx
    def musc(k):      # só até perto da patela: dali em diante é tendão
        v, f = malha(k); v = L(v); return (k, v, f[((v @ cx)[f] < lim).all(1)])
    por([musc(k) for k in ('FJ1441M', 'FJ1442M', 'FJ1443M')], 'quad_c', .60, .2); por([musc('FJ1433M')], 'quad_c', .86, .24)
    v = musc('FJ1433M')[1]; fim = v[np.abs(v @ cx - lim + 8.) < 9].mean(0); sobe = un(sup - infp)
    por([('tq', *tubo_var([fim - cx * 16., fim * .45 + sup * .55 + frente * 2.5, sup - sobe * 9.], [13.5, 11.5, 11.], 40, 20)), ('lp', *tubo_var([infp + sobe * 14., infp * .75 + tub * .25 + frente * 2., meio * .5 + tub * .5 + frente * 2., tub + frente * 1.], [9., 8.6, 8., 6.6], 40, 20))], 'lig_c', .94, .2); cp = os_['patela'][0].mean(0); por([('patela', (os_['patela'][0] - cp) * 1.12 + cp + frente * 1.5, os_['patela'][1])], 'osso_v', 1.)
    cena.moldura(S.F, lados='cd', amp=.04); S.salva('i187', reduz=int(W * ESC)); w = L(malha('FJ1433M')[0]); bar = w[np.abs(w[:, 1] - (jo[1] + 175)) < 20].mean(0)
    anota('i187', patela=pc, lig=meio + frente * 3, quad=bar, quadc=w[np.abs(w[:, 1] - (jo[1] + 260)) < 20].mean(0), martelo=alvo, femur=(jo + p.junta('coxa.L')) / 2, tibia=(jo + p.junta('pe.L')) / 2, joelho=jo, pe=p.junta('artelhos.L'))
    # contorno da perna que chuta
    from raios import Vista; q = pose(38.); c = cena.Camada(); v, f = q.pele(); c.junta('pele', v, f, 0); c.fecha(); u = Vista(*S.cfg, 500, 450); Z = u.raios(c)[0]; u0 = Vista(*S.cfg, 500, 450); c0 = cena.Camada(); v, f = p.pele(); c0.junta('pele', v, f, 0); c0.fecha(); Z0 = u0.raios(c0)[0]; m = np.isfinite(Z).astype(np.uint8); cs = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0]; fora = cv2.distanceTransform((~np.isfinite(Z0)).astype(np.uint8), cv2.DIST_L2, 5)[cs[:, 1], cs[:, 0]] > 3; bo = (cs[:, 0] > 2) & (cs[:, 0] < 497) & (cs[:, 1] > 2) & (cs[:, 1] < 447)
    json.dump([[float(x / 500), float(y / 450), int(a and b)] for (x, y), a, b in zip(cs, fora, bo)], open(os.path.join(PL, 'i187-chute.json'), 'w'))



def chute():
    """contorno da perna que chuta, com folga além da moldura da prancha (frações podem ser negativas)"""
    from raios import Vista; W, H, larg = 1000, 900, 880.; p = pose(); jo = p.junta('perna.L'); S = cena_(W, H, (0, jo[1] + 118., jo[2] - 168.), 90, 0, larg); cfg = list(S.cfg); k = [i for i, c in enumerate(cfg) if np.isscalar(c) and abs(float(c) - larg) < 1][0]; cfg[k] = larg * 1.6; M = []
    for g in (34., 0.):
        q = pose(g); v, f = q.pele(); c = cena.Camada(); c.junta('pele', v, f, 0); c.fecha(); M.append(np.isfinite(Vista(*cfg, 960, 864).raios(c)[0]))
    cs = max(cv2.findContours(M[0].astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0]; fora = cv2.distanceTransform((~M[1]).astype(np.uint8), cv2.DIST_L2, 5)[cs[:, 1], cs[:, 0]] > 3; bo = (cs[:, 0] > 3) & (cs[:, 1] > 3)
    q = [[.5 + 1.6 * (float(x) / 960 - .5), .5 + 1.6 * (float(y) / 864 - .5), int(a and b)] for (x, y), a, b in zip(cs, fora, bo)]; json.dump(q, open(os.path.join(PL, 'i187-chute.json'), 'w')); r = [a for a in q if a[2]]; print(len(r), min(a[0] for a in r), max(a[0] for a in r), min(a[1] for a in r), max(a[1] for a in r))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
