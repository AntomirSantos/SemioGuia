"""Pessoas idosas: o papel antes do relógio (203) e as duas caras do delirium (204). uso: i_idosos.py s203 | s204a | s204b"""
import os, sys
from poses import *
from elenco import *
from i_psi import tec, esfera_, cabelo_da_moca
import cena, maos, pe, expressao as EX, boca3d as B3, articula as AR, acama as AC
QK = {} if os.environ.get('Q', '') == '' else dict(quadros=0); NV = int(os.environ.get('NV', 2)); un = lambda v: G(v, float) / np.linalg.norm(v)
P.CORES.update({'ouro': ['#FFF3C2', '#F0CF72', '#CB9C36', '#8F6A1E', '#57400F'], 'hosp': ['#F1F6F2', '#D6E4DC', '#AEC6BA', '#7F9A8D', '#566E63'], 'hosp_c': ['#E3ECE7', '#C2D5CB', '#98B2A5', '#6D877A', '#4A5F55'], 'leito_a': ['#F4F8F9', '#D9E5E8', '#B1C6CC', '#7F989F', '#556A70'], 'malha_l': ['#F0E3F0', '#D9BEDA', '#B391B8', '#836589', '#573F5D'], 'comida1': ['#FFFDF4', '#F6EFD8', '#E2D6B2', '#B9A97E', '#857650'], 'comida2': ['#F3B27A', '#DC8444', '#B5602A', '#80401B', '#552A12'], 'comida3': ['#BBD68A', '#8DB45A', '#648A3A', '#446226', '#2C4018'], 'agua_c': ['#F3FAFC', '#DCEEF3', '#B7D6DF', '#86AEBA', '#5C828E'], 'branco_p': ['#FFFFFF', '#F7F7F4', '#E4E4DE', '#BFC0B8', '#8E9088']})


def ondula(X, pelo, eixo, comp=255., amp=6.5, onda=52., volume=9.):
    """corta os fios soltos na altura dos ombros e faz ondas; fios vizinhos ondulam juntos (mechas). eixo: (centro da cabeça, para cima, para a esquerda, para trás), já na pose"""
    N = len(X) - int(pelo); Y = np.asarray(X[:N], float); rg = np.random.default_rng(4); c, up, le, ba = eixo; L = np.concatenate([np.zeros((N, 1)), np.linalg.norm(np.diff(Y, axis=1), axis=2).cumsum(1)], 1); q0 = Y[:, 0] - c; az = np.arctan2(q0 @ le, q0 @ ba); alt = q0 @ up
    alvo = np.minimum(L[:, -1], comp * (1 + .07 * np.sin(az * 5 + alt / 23.) + .06 * rg.normal(size=N))); t = np.linspace(0, 1, Y.shape[1]); Z = np.empty_like(Y)
    for k in range(N): u = t * alvo[k]; Z[k] = np.stack([np.interp(u, L[k], Y[k, :, m]) for m in range(3)], 1)
    s_ = t[None, :] * alvo[:, None]; tg = np.gradient(Z, axis=1); tg /= np.linalg.norm(tg, axis=2, keepdims=True) + 1e-9; r = Z - c; r = r - (r @ up)[..., None] * up; r /= np.linalg.norm(r, axis=2, keepdims=True) + 1e-9; lado = np.cross(tg, r); lado /= np.linalg.norm(lado, axis=2, keepdims=True) + 1e-9
    fase = 2 * np.pi * s_ / onda + (2.4 * np.sin(az * 6) + 1.9 * np.sin(alt / 15.) + .30 * rg.normal(size=N))[:, None]; a = amp * P.sobe(s_, 24, 120); Z += (a * np.sin(fase))[..., None] * lado + (.6 * a * np.cos(fase) + volume * P.sobe(s_, 30, 130))[..., None] * r
    return np.concatenate([Z.astype(np.float32), X[N:]])


def idosa(S, p, roupas=('camiseta', 'legging'), cabelo='solto', colar=True, **k):
    """paciente idosa, de rosto inventado: cabelo grisalho ondulado repartido ao meio, pele morena, rugas (as mesmas do homem, levadas para as medidas do rosto dela) e um colar fino"""
    from personagens import _rugas
    cabelo_da_moca((.27, .26, .25), (.74, .73, .71), ['#F1EFEB', '#CFCCC7', '#A29E99', '#75716D', '#4B4846'], '#B9A79C', '#8B837D')
    from personagens import ALTURAS_ELA as zf, ALTURAS_ELE as zm
    def rugas(A, sk, mm): B = np.stack([A[..., 0] * 1.04, A[..., 1] - 2., np.interp(A[..., 2], zf, zm)], -1); return np.clip(1.25 * _rugas(B, sk, mm), 0, 1)
    if 'pele_morena' not in P.CORES: P.CORES['pele_morena'] = ['#%02X%02X%02X' % tuple(int(round((.58 * a + .42 * b) * 255)) for a, b in zip(P.hexa(x), P.hexa(y))) for x, y in zip(P.CORES['pele_mulher'], P.CORES['pele_medico'])]
    k.setdefault('rugas', rugas); k.setdefault('tom_pele', 'pele_morena'); r = ela(S, p, roupas, cabelo=cabelo, **k)
    if cabelo == 'solto': A = p._fk()[0][p.ix['cabeca']]; i, (X, esp, pelo), cor = S.fios[-1]; S.fios[-1] = (i, (ondula(X, pelo, (p.ponto('cabeca', G([0, -34, 1540.])), A @ G([0, 0, 1.]), A @ G([1., 0, 0]), A @ G([0, 1., 0]))), esp, pelo), cor)
    if colar:       # a corrente pousa por fora da blusa
        import gente; pv, pf = p.pele(); Nv = gente.normais(pv, pf); Q = []
        for a in np.linspace(-1.75, 1.75, 70): q = p.ponto('torax2', G([np.sin(a) * 60, -52 - 40 * np.cos(a), 1378 - 74 * np.cos(a) ** 1.15 if np.cos(a) > 0 else 1378 - 20 * np.cos(a)])); j = ((pv - q) ** 2).sum(1).argmin(); Q.append(q + Nv[j] * (8. - (q - pv[j]) @ Nv[j]))
        Q = G(Q); Q[1:-1] = .25 * Q[:-2] + .5 * Q[1:-1] + .25 * Q[2:]; moveis(S, [('ouro', cano(list(Q), 1.35, n=70)), ('ouro', esfera_(Q[35] + G([0, -1., -5.]), 4.6))])
    return r


def velhinho(p, k=1.):
    """bochechas e cantos da boca um pouco caídos, sobrancelha rala"""
    Y = (1508.5, 1595., 28.) if p.sexo == 'male' else (1465.5, 1553., 25.)
    for s in (-1, 1): EX.move(p, (s * (Y[2] + 6), Y[0] - 8), (12, 12), (s * 1.2 * k, -1.2 * k, -2.0 * k)); EX.move(p, (s * Y[2], Y[0]), (10, 8), (0, .3, -1.2 * k)); EX.move(p, (s * 40, Y[1] - 2), (15, 10), (0, 0, -1.4 * k))


def anel(c, r, u, w, esp, n=90): t = np.linspace(0, 2 * np.pi, n); return cano([G(c, float) + r * (np.cos(a) * G(u) + np.sin(a) * G(w)) for a in t], esp, n=n)


def lapis(ponta, dire, comp=172, r=3.6):
    """lápis de madeira: grafite, cone, corpo e borracha"""
    a = G(ponta, float); d = un(dire); return [('preto', tubo_var([a, a + d * 5], [.6, 1.5], 6, 10)), ('madeira', tubo_var([a + d * 4.6, a + d * 20], [1.4, r], 6, 12)), ('comida2', cano([a + d * 20, a + d * (comp - 12)], r, n=8)), ('labio', cano([a + d * (comp - 12), a + d * comp], r * .98, n=10))]


def s203():
    """a idosa hesita com o lápis no ar; na folha, só um círculo grande e vazio; o médico espera do outro lado"""
    W, H = 1200, 800; S = cena_(W, H, (-46, -70, 985), 0, 27, 1590); p, d = mulher(NV), medico(NV); fp, fd = (-1, -.62), (1, -.50); Dp, Dd = dir_(fp), dir_(fd); velhinho(p)
    for s in (-1, 1): EX.move(p, (s * 13, 1553), (14, 10), (0, 0, 2.6)); EX.move(d, (s * 28, 1508.5), (10, 8), (s * 1.4, .4, 2.2))
    z = na_cadeira(p, (500, 90), fp, incl=11, pescoco=7, cabeca=4, gira=0); zd = na_cadeira(d, (-628, 116), fd, incl=8, pescoco=2, cabeca=6, gira=0); zt = zd + 268; zd += 20; d.base = (d.base[0], d.base[1] + G([0, 0, 20.])); d.T = None; TX, TL = (-430., 300.), 640.; tc = G([sum(TX) / 2, -70, zt - 13]); tt = (TX[1] - TX[0], TL, 26)
    mesa = [('madeira', bloco(tc, tt, 10, n=6))] + [('madeira', cano([(tc[0] + a * (tt[0] / 2 - 50), -70 + b * 270, zt - 30), (tc[0] + a * (tt[0] / 2 - 50), -70 + b * 270, 0)], 20, n=8)) for a in (-1, 1) for b in (-1, 1)]
    cf = G([128., -142, zt]); fx, fy = Dp(1, 0, 0), Dp(0, -1, 0); R = np.stack([fx, fy, G([0, 0, 1.])], 1); R = R if np.linalg.det(R) > 0 else np.stack([-fx, fy, G([0, 0, 1.])], 1)
    pec = mesa + [('papel', bloco(cf + G([0, 0, 2.]), (290, 236, 3), 2, R=R, n=4)), ('preto', anel(cf + G([0, 0, 4.4]), 92, fx, fy, 1.7))]
    AR.olha(S); AR.BAIXO = 0.; alvo = cf + Dp(-44, 40, 0) + G([0, 0, 92.]); ct, di = AR.pinca_bem(p, 'R', alvo, Dp(.42, -.88, -.12), Dp(.70, .20, -.68), flex={'indicador': (44, 46, 16), 'medio': (54, 56, 24), 'anelar': (62, 66, 32), 'minimo': (66, 70, 36)}, giros=(range(-40, 61, 20), range(-20, 21, 20), range(-30, 31, 30)), extra=lambda q: 6 * max(zt + 52 - float(q.junta('antebraco.R')[2]), 0) + 4 * max(zt + 44 - float(q.junta('mao.R')[2]), 0)); pec += lapis(ct - di * 58, di)
    AR.OLHO = None; AR.BAIXO = .10; RETA = {'indicador': (-21, -9, -3), 'medio': (-18, -8, -4), 'anelar': (-19, -8, -3), 'minimo': (-14, -4, 0)}; AR.assenta(p, 'L', zt + 3.5, cf + Dp(186, 66, 2.), (0, 0, 1), Dp(-.25, -1, 0), cone=28, flex=RETA, polegar=(4, 4, 4, -8), abre=-1)
    for l, q in (('L', 88), ('R', -88)): AR.assenta(d, l, zt, G([-318, -62, zt]) + Dd(q, 10, 0), (0, 0, 1), Dd(-.55 if l == 'L' else .55, -.8, 0), cone=28, flex=RETA, polegar=(4, 4, 4, -4), cot=-52 if l == 'L' else 40)
    AR.confere(p); AR.confere(d)
    idosa(S, p, ('camiseta', 'legging'), tecido=tec('malha_l', 'calca_ele'), olhar=(0, -14)); dr(S, d, grosso=1.4, corte=915., olhar=(0, -4), **QK); moveis(S, cadeira(500, 90, z, frente=(*fp, 0)) + cadeira(-628, 116, zd, frente=(*fd, 0)) + pec); AR.manga_no_tampo(S, tc, tt); AR.no_tampo(S, tc, tt); [os._exit(0) for _ in '1' if os.environ.get('MEDE')]; S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('i203', reduz=int(W * ESC)); anota('i203', circulo=cf, lapis=ct, idosa=p.junta('cabeca', True), medico=d.junta('cabeca', True), folha=cf + Dp(0, -118, 0))


# ------------------------------------------------------------ 204
ANG, XB, ZL, LC = 48., -60., 620., 860.      # encosto (graus), dobra da cama, altura do colchão, largura


PLANO = AC.Plano(G([XB, 0, ZL]), G([-np.cos(np.radians(ANG)), 0, np.sin(np.radians(ANG))]), G([np.sin(np.radians(ANG)), 0, np.cos(np.radians(ANG))]))


def fofo(p, larg=(310, 520), marca=20., desce=0., gira=0.):
    """travesseiro já afundado pela cabeça e pelos ombros de quem está na cama. Devolve ([peça], face de cima, limites)"""
    s_, y_, h_ = PLANO.vai(p.ponto('cabeca', G([0, 0, p.cab[p.ix['cabeca']][2] + 82.]))); pv, pf = p.pele(); q = np.abs(p.a0[:, 0]) < 70; q &= p.a0[:, 2] > p.cab[p.ix['cabeca']][2] + 30; hc = float(PLANO.vai(pv[q])[2].min()); tam = (*larg, max(hc + marca, 52.)); v, f_ = travesseiro(0, 0, 0, tam=tam)[0][1]; v = G(v, float); v = v - G([0, 0, v[:, 2].min()]); c_, s2 = np.cos(np.radians(gira)), np.sin(np.radians(gira)); a, b = v[:, 0] * c_ - v[:, 1] * s2, v[:, 0] * s2 + v[:, 1] * c_
    v = PLANO.volta(a + s_ + 14 - desce, b + y_ * .55, v[:, 2]); lim = (s_ - 420, s_ + 330, y_ - 420, y_ + 420); m = AC.altura(PLANO, AC.denso(G(pv, float), pf), lim); tz = AC.afunda(v, f_, PLANO, m); print('cabeça a %.0f mm do colchão, travesseiro de %.0f' % (hc, tam[2]))
    return [('leito_a', (tz[0].astype(np.float32), tz[1]))], AC.topo(PLANO, lim, tz), lim


def cama(u_=None, travesseiro_=True):
    """cama de hospital, igual nos dois quadros: cabeça em -x. Devolve as peças"""
    a = np.radians(ANG); u = G([-np.cos(a), 0, np.sin(a)]); nb = G([-np.sin(a), 0, -np.cos(a)]); g = 120.; o = G([XB, 0, ZL]); r = [('lencol', bloco((XB + 520, 0, ZL - g / 2), (1100, LC, g), 34, n=8)), ('lencol', bloco(o + u * 400 + nb * (g / 2), (880, LC, g), 34, R=np.stack([u, G([0, 1., 0]), np.cross(u, [0, 1., 0])], 1), n=8))]
    r += [('leito_a', bloco((XB + 110, 0, ZL - g - 24), (1960, LC - 30, 46), 12, n=6)), ('leito_a', bloco((-900, 0, ZL + 130), (46, LC + 40, 620), 40, n=8)), ('leito_a', bloco((1110, 0, ZL - 30), (46, LC + 40, 330), 34, n=8))]
    r += [('aco', cano([(x, s * (LC / 2 - 70), ZL - g - 40), (x, s * (LC / 2 - 70), 60)], 22, n=10)) for x in (-760, 960) for s in (-1, 1)] + [('preto', cilindro_((x, s * (LC / 2 - 70), 52), (0, 1, 0), 34, 52)) for x in (-760, 960) for s in (-1, 1)]
    y = LC / 2 + 26; r += [('aco', tubo_var([(-640, y, ZL - 60), (-640, y, ZL + 190), (-590, y, ZL + 236), (-120, y, ZL + 236), (-70, y, ZL + 190), (-70, y, ZL - 60)], [13] * 6, 80, 12))] + [('aco', cano([(x, y, ZL - 60), (x, y, ZL + 232)], 8, n=8)) for x in (-520, -400, -280, -160)]
    if not travesseiro_: return r
    pt = o + u * 700; R = np.stack([u, G([0, 1., 0]), np.cross(u, [0, 1., 0])], 1); R = R if R[2, 2] > 0 else R * G([1, -1, -1.]); q = travesseiro(0, 0, 0, tam=(330, 560, 130)); r += [('leito_a', ((v - G([0, 0, 52.])) @ R.T + pt - nb * 40, f)) for _, (v, f) in q]
    return r


def cilindro_(c, e, larg, r): e = un(e); return cano([G(c, float) - e * larg / 2, G(c, float) + e * larg / 2], r, n=6)


def lencol_puxado(H, borda, dobras=9, amp=26., queda=60., sobra=70.):
    """pano preso no punho H e aberto em leque até a borda (lista de pontos); com pregas que nascem na mão"""
    B = np.stack([np.interp(np.linspace(0, 1, 150), np.linspace(0, 1, len(borda)), G(borda, float)[:, i]) for i in range(3)], 1); nv = 60; V = []
    for j in range(nv + 1):
        t = j / nv; k = t ** .85; w = 10 + 0 * t; C = (1 - k) * G(H, float) + k * B; nrm = np.cross(np.gradient(B, axis=0), B - G(H, float)); nrm /= np.linalg.norm(nrm, axis=1)[:, None] + 1e-9; s = np.linspace(0, 1, 150); on = np.sin(s * dobras * 2 * np.pi + 1.3 * np.sin(s * 5)) * amp * np.sin(np.pi * min(t * .86 + .06, 1)) * (.6 + .4 * np.sin(s * 11 + 1)); V.append(C + nrm * on[:, None] - G([0, 0, 1.]) * (queda * 4 * t * (1 - t)))
    V = np.concatenate(V); F_ = []; n = 150
    for j in range(nv):
        a = np.arange(n - 1) + j * n; F_ += [np.stack([a, a + 1, a + n + 1], 1), np.stack([a, a + n + 1, a + n], 1)]
    return V.astype(np.float32), np.concatenate(F_)


def sobre(p, pano, folga=9., passo=10.):
    """levanta o pano onde ele passaria por dentro do corpo (visto de cima)"""
    import cv2
    V, F_ = pano; v, _ = p.pele(); x0, y0 = V[:, 0].min() - 60, V[:, 1].min() - 60; n, m = int((V[:, 1].max() - y0) / passo) + 8, int((V[:, 0].max() - x0) / passo) + 8; Z = np.full((n, m), -1e4, np.float32); c = (p.wp * np.isin(p.wi, [p.ix[k] for k in ('coxa.L', 'coxa.R', 'perna.L', 'perna.R', 'pelve')])).sum(1) > .5; q = v[c]; i = ((q[:, 1] - y0) / passo).astype(int); j = ((q[:, 0] - x0) / passo).astype(int); ok = (i >= 0) & (i < n) & (j >= 0) & (j < m); np.maximum.at(Z, (i[ok], j[ok]), q[ok, 2]); Z = cv2.morphologyEx(Z, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); B = Z < -1e3; Z = np.where(B, 0, Z); W = cv2.GaussianBlur((~B).astype(np.float32), (0, 0), 2.); Z = np.where(W > .3, cv2.GaussianBlur(Z, (0, 0), 2.) / np.maximum(W, .3), -1e4)
    i = ((V[:, 1] - y0) / passo).astype(int); j = ((V[:, 0] - x0) / passo).astype(int); V = V.copy(); V[:, 2] = np.maximum(V[:, 2], Z[i, j] + folga); return V, F_


def s204a(zoom=False):
    """hiperativo: quer sair da cama, puxa o lençol, olhos arregalados"""
    W, H = 780, 780; p = paciente(3 if zoom else NV); velhinho(p, 1.2)
    for l, s in (('L', 1), ('R', -1)): EX.palpebra(p, l, fecha=0., abre=1.7); EX.move(p, (s * 30, 1595), (22, 11), (0, 0, 4.2)); EX.move(p, (s * 12, 1595), (12, 10), (-s * 1.6, 0, 1.0))
    na_beira(p, z=ZL, x=150, y=-LC / 2 + 90, incl=20, braco=False, abre=.12); membro(p, 'R', coxa=(-.26, -1, -.05), perna=(-.05, -.34, -1), pe=(-.2, -1, -.35)); membro(p, 'L', coxa=(.42, -1, .02), perna=(.10, .12, -1), pe=(.25, -1, -.4))
    p.dobra('torax', ('z', 4)); p.dobra('pescoco', ('z', 5)); p.dobra('cabeca', ('z', 8), ('x', -8)); B3.abre(p, 5.5)
    hx = p.junta('coxa.R'); alcanca(p, 'R', G([float(hx[0]) - 172, -LC / 2 + 22, ZL + 44]), (-.55, .75, .1)); mao(p, 'R', un((-.36, -.90, -.22)), (0, -.12, -1)); dedos(p, 'R', {'indicador': (30, 34, 16), 'medio': (32, 36, 18), 'anelar': (32, 38, 18), 'minimo': (30, 40, 20)}, (6, 10, 10, 0), abre=-2)
    b = p.junta('braco.L'); Hm = b + G([318, -172, -176]); alcanca(p, 'L', Hm, (.35, .45, -1)); f = un(Hm - p.junta('antebraco.L')); mao(p, 'L', un(f + G([.05, -.10, .05])), un(G([.10, .30, -.95]))); dedos(p, 'L', {'indicador': (62, 84, 44), 'medio': (66, 88, 46), 'anelar': (68, 90, 48), 'minimo': (70, 90, 48)}, (24, 30, 26, 14)); print(AR.mede(p, 'L')); AR.confere(p)
    ro = p.ponto('cabeca', G([0, -100, 1560.])); S = cena_(420, 420, ro, 14, 6, 330) if zoom else cena_(W, H, (0, -130, 880), 24, 17, 1880); c = .5 * (p.junta('medio2.L') + p.junta('polegar3.L')); borda = [(float(c[0]) - 60, -LC / 2 - 16, ZL - 50), (float(c[0]) + 40, -LC / 2 + 10, ZL + 12), (640, -LC / 2 + 70, ZL + 10), (820, -LC / 2 + 230, ZL + 9), (960, -40, ZL + 8), (980, 210, ZL + 8), (900, LC / 2 - 60, ZL + 6)]; k = dict(mais=B3.pinta_mucosa(p))
    idoso(S, p, ('pijama', 'calca'), tecido=tec_h, oculos=False, olhar=(12, 4), **k)
    if not zoom: S.objeto('pano', [('pano', *sobre(p, lencol_puxado(c, borda, dobras=8, amp=24., queda=46.)))], None, 'leito_a', quina=2.); moveis(S, cama())
    S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i204c' if zoom else 'i204a', reduz=420 if zoom else int(W * ESC))
    if not zoom: anota('i204a', rosto=ro, mao=c, pe=p.junta('pe.R', True))


def s204c(): s204a(True)


def coberta(p, x0, x1=1086., folga=15., passo=12.):
    """cobertor como campo de altura sobre as pernas já na pose, com a borda dobrada na cintura e a beira caindo dos lados"""
    import cv2
    v, f = p.pele(); br = (p.wp * np.isin(p.wi, [i for i, n in enumerate(p.ix) if n.split('.')[0] in ('braco', 'antebraco', 'mao') or n[:-3] in ('polegar', 'indicador', 'medio', 'anelar', 'minimo')])).sum(1) if hasattr(p, 'wp') else np.zeros(len(v)); q = v[(br < .3) & (v[:, 0] > x0 - 40)]
    xs = np.arange(x0, x1 + 1, passo); ys = np.arange(-LC / 2 - 50, LC / 2 + 51, passo); Z = np.full((len(ys), len(xs)), ZL + 4., np.float32); i = np.round((q[:, 1] - ys[0]) / passo).astype(int); j = np.round((q[:, 0] - xs[0]) / passo).astype(int); ok = (i >= 0) & (i < len(ys)) & (j >= 0) & (j < len(xs)); np.maximum.at(Z, (i[ok], j[ok]), q[ok, 2])
    from scipy.ndimage import grey_dilation; rr = 26; gx, gy = np.meshgrid(np.arange(-rr, rr + 1), np.arange(-rr, rr + 1)); Z = np.maximum(grey_dilation(Z, structure=-passo * np.hypot(gx * .62, gy * .50)), ZL + 4.); Z0 = Z.copy(); Z = cv2.GaussianBlur(Z, (0, 0), 2.6); Z = np.maximum(Z, cv2.GaussianBlur(Z0, (0, 0), 1.2) - 3) + folga
    X, Y = np.meshgrid(xs, ys); r = P.ruido(len(ys), len(xs), 9, 3, 5); Z += 7. * np.sin((Y * .9 + 26 * np.sin(X / 130.)) / 26. + 2.2 * r) * P.sobe(Z - ZL - folga, 6, 50) * .7 + 5 * r
    d = np.maximum(np.abs(Y) - (LC / 2 + 8), 0); Z = np.where(d > 0, ZL + folga - 3 - d * 4.4 + 6 * np.sin(X / 34.) * (d > 24), Z); ab = LC / 2 + 20 + 6 * np.sin(X / 34. + .8) * np.clip(d / 30, 0, 1); V = np.stack([X, np.clip(Y, -ab, ab), Z], -1).reshape(-1, 3); n, m = Z.shape
    a, b = np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing='ij'); k = (a * m + b).ravel(); F_ = np.concatenate([np.stack([k, k + 1, k + m + 1], 1), np.stack([k, k + m + 1, k + m], 1)])
    # dobra virada na cintura: a mesma superfície, mais alta, só na faixa de cima
    w = xs < x0 + 150; W_ = np.stack([X[:, w], np.clip(Y[:, w], -LC / 2 - 30, LC / 2 + 30), Z[:, w] + 13 - 9 * P.sobe(X[:, w], x0 + 118, x0 + 150) - 9 * P.sobe(-X[:, w], -x0 - 14, -x0)], -1); n2, m2 = W_.shape[:2]; a, b = np.meshgrid(np.arange(n2 - 1), np.arange(m2 - 1), indexing='ij'); k = (a * m2 + b).ravel(); F2 = np.concatenate([np.stack([k, k + 1, k + m2 + 1], 1), np.stack([k, k + m2 + 1, k + m2], 1)])
    alt = lambda x, y: float(Z[int(np.clip(round((y - ys[0]) / passo), 0, n - 1)), int(np.clip(round((x - xs[0]) / passo), 0, m - 1))]) + (12 if x < x0 + 130 else 0)
    return (V.astype(np.float32), F_), (W_.reshape(-1, 3).astype(np.float32), F2), alt


def bandeja(x, zt):
    """mesa de cabeceira sobre os joelhos, com o prato cheio, o copo e a colher sem uso"""
    r = [('leito_a', bloco((x, 0, zt - 13), (430, 800, 26), 11, n=6)), ('aco', cano([(x + 60, LC / 2 + 74, zt - 26), (x + 60, LC / 2 + 74, 70)], 19, n=8)), ('aco', cano([(x + 60, LC / 2 + 74, zt - 34), (x + 60, 40, zt - 34)], 15, n=8)), ('aco', bloco((x + 60, LC / 2 + 40, 60), (460, 70, 36), 14, n=5)), ('branco_p', bloco((x, -90, zt + 6), (330, 470, 10), 5, n=5))]
    c = G([x + 4, -110, zt + 11.]); t = np.linspace(0, 2 * np.pi, 73); V = []
    for rr, zz in ((0, 4), (62, 4), (84, 9), (112, 20), (116, 21.5), (112, 17), (70, 0)): V.append(np.stack([c[0] + rr * np.cos(t), c[1] + rr * np.sin(t), np.full(73, c[2] + zz)], 1))
    V = np.concatenate(V); F_ = np.concatenate([np.concatenate([np.stack([np.arange(72) + j * 73, np.arange(72) + j * 73 + 1, np.arange(72) + (j + 1) * 73 + 1], 1), np.stack([np.arange(72) + j * 73, np.arange(72) + (j + 1) * 73 + 1, np.arange(72) + (j + 1) * 73], 1)]) for j in range(6)]); r.append(('branco_p', (V.astype(np.float32), F_)))
    def monte(cx, cy, a, b, h, sem):
        import barriga; v, f = barriga.esfera(4); v = np.asarray(v, float); g = 1 + .10 * np.sin(v[:, 0] * 7 + sem) * np.sin(v[:, 1] * 8 + 2 * sem) + .05 * np.sin(v[:, 2] * 19 + v[:, 0] * 15 + sem); v = v * g[:, None]; return (v * G([a, b, h]) + c + G([cx, cy, 8.])).astype(np.float32), f
    r += [('comida1', monte(-30, 26, 46, 44, 26, 1)), ('comida3', monte(40, 34, 38, 34, 20, 4)), ('comida2', monte(14, -46, 52, 32, 21, 7))]
    g = G([x - 30, 78, zt + 11.]); r += [('agua_c', cano([g + G([0, 0, h]) for h in (0, 60, 118)], 33, n=8))]; k = c + G([0, -168, 3.]); r += [('aco', cano([k + G([-95, 0, 0]), k + G([40, 0, 3])], 4.2, n=8))]; import barriga; v, f = barriga.esfera(3); r.append(('aco', ((np.asarray(v) * G([27, 17, 6]) + k + G([66, 0, 3.])).astype(np.float32), f))); return r


def s204b(zoom=False):
    """hipoativo: quieta, afundada no travesseiro, olhar perdido, prato intocado"""
    W, H = 780, 780; p = mulher(3 if zoom else NV); velhinho(p, 1.3)
    for l, s in (('L', 1), ('R', -1)): EX.palpebra(p, l, fecha=float(os.environ.get('FE', .62)), sobe=.10, dobra=11., bolsa=6.); EX.move(p, (s * 12, 1554), (13, 10), (0, 0, 4.0)); EX.move(p, (s * 47, 1552), (15, 10), (0, 0, -3.0)); EX.move(p, (s * 25, 1465), (9, 8), (0, .3, -.8))
    B3.abre(p, float(os.environ.get('AB', 1.2))); deita(p, ANG, z=ZL + 4); a = np.radians(ANG); nb = G([-np.sin(a), 0, -np.cos(a)]); AC.sobe(p, PLANO, (1, 0, 0), entra=2.)
    p.dobra('torax', ('x', 2)); p.dobra('pescoco', ('x', 9), ('z', -12), ('y', -5)); p.dobra('cabeca', ('x', 4), ('z', -20), ('y', -9)); hq = p.junta('coxa.L')[0]; (cb, fc), (dv, fd), alt = coberta(p, float(hq) + 34)
    for l, s, x, y in (('R', -1, 96, -196), ('L', 1, 104, 96)): X = float(hq) + x; q = G([X, y, alt(X, y)]); AR.pousa_bem(p, l, q, un((.05, s * .10, 1)), (1, -s * .35, 0), cone=56, folga=17, flex={'indicador': (6, 10, 6), 'medio': (8, 12, 6), 'anelar': (10, 14, 7), 'minimo': (13, 18, 9)}, polegar=(4, 6, 8, 0), abre=3, livre=lambda co, pu: 5 * sum(max(float((x_ - G([XB, 0, ZL])) @ nb) + 48, 0) for x_ in (co, .5 * (co + pu), .5 * (co + p.junta(f'braco.{l}')))))
    AR.confere(p); trav, sup, lim = fofo(p); ro = p.ponto('cabeca', G([0, -100, 1510.])); S = cena_(420, 420, ro, 30, 12, 330) if zoom else cena_(W, H, (0, -130, 880), 24, 17, 1880); idosa(S, p, ('camiseta', 'legging'), tecido=tec_h, colar=False, olhar=(float(os.environ.get('OH', -12)), float(os.environ.get('OV', 8))), mais=B3.pinta_mucosa(p)); print('fios levantados até %.0f mm' % AC.cabelo(S, PLANO, sup, lim))
    if not zoom: S.objeto('manta', [('manta', cb, fc), ('manta2', dv, fd)], None, 'malha_l', quina=2.)
    moveis(S, cama(travesseiro_=False) + trav + ([] if zoom else bandeja(float(hq) + 440, ZL + 330))); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i204d' if zoom else 'i204b', reduz=420 if zoom else int(W * ESC))
    if not zoom: anota('i204b', rosto=ro, mao=p.junta('medio1.R'), prato=(float(hq) + 444, -110, ZL + 360))


def s204d(): s204b(True)


tec_h = lambda n: 'hosp' if n in ('pijama', 'camiseta') else 'hosp_c' if n in ('calca', 'legging') else None


def rosto_i():
    p = mulher(int(os.environ.get('NV', 2))); velhinho(p); de_pe(p, .14); S = cena_(560, 700, (0, -60, 1450), float(os.environ.get('AZ', 0)), 2, 460); idosa(S, p, ('camiseta',), tecido=tec('malha_l', 'calca_ele')); S.pinta(luz=LZ_, amostras=16); cena.moldura(S.F, lados='b', amp=.03); S.salva('rosto-i' + os.environ.get('SUF', ''), reduz=int(560 * ESC))


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
