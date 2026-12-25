"""Recém-nascido e lactente: preensão do dedo (205, 210b), Moro (210a), passada (210c), medida do comprimento e da cabeça (207), hidratado e desidratado (208).
uso: i_bebe.py s205 | s210a | s210b | s210c | s207a | s207b | s208a | s208b (Q=0 LUZ=0 FINO=1 para prévia)"""
import sys, os
from cria import *
from poses import anota, moveis, chao_som, cano, bloco
import articula as AR, pe, maos, expressao, boca3d
from pessoa import _nat
G = np.array; un = lambda v: G(v, float) / np.linalg.norm(v); NV = int(os.environ.get('NV', 3)); QK = dict(quadros=0) if os.environ.get('Q') == '0' else {}
DED = ('indicador', 'medio', 'anelar', 'minimo')


class Solido:
    """superfície qualquer (vértices e normais): quantos mm um ponto está dentro dela"""
    def __init__(s, v, n): s.v, s.n, s.K = G(v, float), G(n, float), cKDTree(v)
    def funda(s, q): d, j = s.K.query(q); return np.where(d < 14., -((G(q, float) - s.v[j]) * s.n[j]).sum(1), -9.)


def amostras(p, l, passo=2):
    dom = p.wi[np.arange(len(p.wi)), np.argmax(p.wp, 1)]; r = {}
    for o in ('mao',) + tuple(f'{k}{i}' for k in DED + ('polegar',) for i in (1, 2, 3)): i = np.nonzero(dom == p.ix[f'{o}.{l}'])[0][::passo]; r[o] = (p.v0[i], p.wi[i], p.wp[i])
    return r


def agarra(p, l, sol, n, entra=.35, polegar=((.10, .55, .83), (-.75, .35, .56), (-.95, .10, .28)), lim=(96, 112, 78), abre=1, ini=(-34., 0., 0.), po=(2, 2, 2, 0), solta=4):
    """a mão já orientada fecha em volta do sólido: encosta a palma e depois cada articulação, da base para a ponta, até a pele tocar. n = normal da palma (aponta para o sólido)"""
    am = amostras(p, l); n = un(n); f = {k: list(ini) for k in DED}
    def poe(): dedos(p, l, {k: tuple(v) for k, v in f.items()}, po, abre=abre); p.T = None
    def fun(o): return float(sol.funda(p.leva(*am[o])).max())
    poe()
    for _ in range(12):
        e = fun('mao') - entra
        if abs(e) < .08: break
        p.base = (p.base[0], p.base[1] - n * float(np.clip(e if e > -8 else -4., -4, 4))); p.T = None
    def fecha_():
        for k in DED: f[k][:] = list(ini)
        poe()
        for j in range(3):
            anda = set(DED)
            for passo in (6., 1.5):
                anda = set(DED)
                while anda:
                    for k in anda: f[k][j] += passo
                    poe()
                    for k in list(anda):
                        if max(fun(f'{k}{i}') for i in range(j + 1, 4)) > entra or f[k][j] >= lim[j]: f[k][j] -= passo; anda.discard(k)
                poe()
    fecha_()
    for _ in range(solta):
        e = max(fun(f'{k}{i}') for k in DED for i in (1, 2, 3))
        if e < 1.6: break
        p.base = (p.base[0], p.base[1] - n * .7 * e); p.T = None; fecha_()
    print('dedos', {k: [round(x) for x in v] for k, v in f.items()}, 'entra', {o: round(fun(o), 1) for o in am if fun(o) > .5}); return f, am, fun


def so_mao(l, desde=-.6):
    """para mostrar só o braço do bebê: como so_braco, nas medidas reais da criança"""
    def f(p):
        o = p.ix[f'braco.{l}']; h, t = p.cab[o], p.cau[o]; d = (t - h) / np.linalg.norm(t - h); r = (p.v0 - h) @ d / np.linalg.norm(t - h); return (pesos(p, 'braco', 'antebraco', 'mao', 'polegar', *DED) > .5) & (r > desde) & ((p.v0[:, 0] > 0) == (h[0] > 0))
    return f


def dedo_do_adulto(u, dorso, ponta, NV_=3, l='L', resto=((44, 58, 28), (54, 64, 30), (60, 66, 30)), polegar=(6, 10, 8, 0)):
    """médico com o indicador estendido: u = para onde aponta; dorso = para onde olha a unha. A mão esquerda, vista do lado do polegar, é a que mostra a mão inteira"""
    d = medico(NV_); u, dorso = un(u), un(dorso); an = un(u * .94 + G([0, .10, .22])); membro(d, l, braco=(0, .2, -1), antebraco=an); mao(d, l, u, -dorso)
    dedos(d, l, dict(indicador=(10, 12, 6), medio=resto[0], anelar=resto[1], minimo=resto[2]), polegar, abre=1); aponta_dedo(d, l, 'indicador', u, 9., 5.); d.base = (d.base[0], np.zeros(3)); d.T = None; d.base = (d.base[0], G(ponta, float) - d.junta(f'indicador3.{l}', True)); d.T = None; return d


def polegar_abraca(p, l, sols, n, f, ini=((.49, .39, .78), (.34, -.17, .93), (.77, -.29, .58))):
    """o polegar passa por baixo do dedo e fecha por cima dele: procura as três direções que encostam a polpa sem afundar"""
    from scipy.optimize import minimize
    n, f = un(n), un(f); r = np.cross(f, n) * (1 if l == 'R' else -1); fr = p.junta(f'indicador1.{l}') - p.junta(f'minimo1.{l}'); r = r if r @ fr > 0 else -r; B = np.stack([f, r, n]); am = {o: v for o, v in amostras(p, l, 3).items() if o.startswith('polegar')}
    d0 = [un(v) for v in ini]
    def dirs(x): return [un(d0[k] + G(x[3 * k:3 * k + 3])) for k in range(3)]
    def poe(x):
        for k, v in enumerate(dirs(x)): _nat(p, f'polegar{k + 1}.{l}', un(v @ B))
        p.T = None
    def custo(x):
        poe(x); c = .8 * float((G(x) ** 2).sum()); perto = []
        for o, q in am.items():
            z = p.leva(*q)
            for g, sol in enumerate(sols):
                e = sol.funda(z); m = float(e.max()); c += (3. if o != 'polegar1' else 1.) * max(m - .3, 0) ** 1.5
                if g == 0 and o == 'polegar3': perto.append(m)
        return c + .35 * abs(min(perto[0] - .2, 0))
    a = minimize(custo, np.zeros(9), method='Powell', options=dict(maxiter=6, maxfev=1100, xtol=.01, ftol=.01), bounds=[(-.6, .6)] * 9); poe(a.x); print('polegar custo', round(float(a.fun), 2), [np.round(v, 2).tolist() for v in dirs(a.x)]); return a.fun


def escala(p, k): p.v0 = (p.v0 * k).astype(np.float32); p.cab, p.cau = p.cab * k, p.cau * k; p.olho0 = {q: ((np.asarray(x[0]) * k).astype(np.float32), *x[1:]) for q, x in p.olho0.items()}; p.esc = p.esc * k; p.T = None; return p


def s_agarra(W, H, centro, az, el, larg, teta=25., passa=0., mcp=1.0, bebe=1.43, an=(-.56, -.30, .77), tomba=(-.42, .90)):
    """teta: quanto o conjunto da mão do bebê gira em volta do dedo do adulto; passa: quanto o dedo do adulto passa além da mão; mcp: 1 = dedo na base dos dedos do bebê"""
    from pessoa import rot
    u = un((.955, .02, .295)); dorso = un((-.10, -.42, .90)); dorso = un(dorso - (dorso @ u) * u); d = dedo_do_adulto(u, dorso, G([25., 0, 7.5])); dv, df = d.pele(); dn = normais(G(dv, float), df); w = sum((d.wp * (d.wi == d.ix[f'indicador{i}.L'])).sum(1) for i in (1, 2, 3)) > .5; sol = Solido(dv[w], dn[w])
    p = juntas0(cria('bebe', 3)); escala(p, bebe); R = rot(u, teta); n = R @ G([0, -1., 0]); n = un(n - (n @ u) * u); f = R @ un((tomba[0], .0, tomba[1])); f = un(f - (f @ n) * n); an = un(an); membro(p, 'R', braco=un((-.40, .25, .88)), antebraco=an); mao(p, 'R', f, n); p.base = (p.base[0], np.zeros(3)); p.T = None
    nos = .5 * (p.junta('indicador1.R') + p.junta('minimo1.R')); m = nos + f * 34.5 * bebe * (mcp - 1); c = d.junta('indicador3.L', True) - u * (14. + passa); p.base = (p.base[0], c - n * 18. - m); p.T = None; agarra(p, 'R', sol, n)
    bv, bf = p.pele(); bn = normais(G(bv, float), bf); k = sum((p.wp * (p.wi == p.ix[f'{o}{i}.R'])).sum(1) for o in DED for i in (1, 2, 3)) > .6; polegar_abraca(p, 'R', [sol, Solido(bv[k], bn[k])], n, f)
    S = cena_(W, H, centro, az, el, larg); so_antebraco(S, d, 'L', .30, **QK); poe_cria(S, p, roupinha(p, 'body', manga=1.50, folga=2.6), 0, so_mao('R', -.6), mais=maos.detalhes(p, mm=1.4)); return S, p, d


SUP = G([[1., 0, 0], [0, 0, 1.], [0, -1., 0]])      # deitado de costas, cabeça para +y, rosto para cima (+z), esquerda dele em +x


def pano_solido(p, peca): nm, y, g, a, wi, wp = peca; v = G(p.leva(y, wi, wp), float); return Solido(v, normais(v, g))


def colchao(cx=0., cy=0., larg=620, comp=560, z=-34., cor='manta', alto=66): return [(cor, bloco((cx, cy, z - alto / 2), (larg, comp, alto), 26, n=8))]


def deita_em(p, z=0., duro=None):
    """encosta o corpo no colchão (o ponto mais baixo entra 5 mm); em superfície dura, duro = mm que sobram para a roupa e nada entra"""
    v = p.pele()[0]; k = np.percentile(v[:, 2], .6) + 5. if duro is None else float(v[:, 2].min()) - duro; p.base = (p.base[0], p.base[1] + G([0, 0, z - k])); p.T = None


def tec_b(n): return 'body' if n == 'camiseta' else None


def camisa(p, manga=.60): return [por_fora(p, q, cintura(p)) if q[0] == 'camiseta' else q for q in roupinha(p, 'camiseta', manga=manga, folga=2.6)]


def sombra_em(S, zero=2., corte=10., forca=.34, raio=26., desl=(7., 11.), cor='#4E6E7C'):
    """sombra macia do corpo no colchão, para vistas de cima: tudo que está mais alto que o colchão projeta (raio e desl em mm)"""
    import cv2
    Z = S.Z.copy(); ok = np.isfinite(Z) & (Z > -1e7); vi = S.vi; H_, W_ = Z.shape; xx, yy = (np.arange(W_) + .5 - W_ / 2) * vi.mm, -(np.arange(H_) + .5 - H_ / 2)[:, None] * vi.mm; Z = vi.c[2] + xx * vi.r[2] + yy * vi.u[2] + np.where(ok, Z, 0) * vi.o[2]; base = zero; m = (ok & (Z > base + corte)).astype(np.float32); k = 1 / S.vi.mm; b = cv2.GaussianBlur(m, (0, 0), raio * k); M = np.float32([[1, 0, desl[0] * k], [0, 1, desl[1] * k]]); b = cv2.warpAffine(b, M, (m.shape[1], m.shape[0])); c = cv2.GaussianBlur(m, (0, 0), raio * .28 * k); a = np.clip(b * .9 + c * .55, 0, 1) * (1 - m) * ok; S.F.img = (S.F.img * (1 - (forca * a)[..., None] * (1 - P.hexa(cor)))).astype(np.float32)


def s210a():
    """Moro: braços e mãos abertos de repente, costas arqueadas"""
    from boca3d import abre as abre_boca, pinta_mucosa
    from expressao import palpebra
    p = juntas0(cria('bebe', NV)); p.base = (SUP, np.zeros(3)); p.T = None; abre_boca(p, 11.)
    p.dobra('lombar', ('x', -12)); p.dobra('torax', ('x', -10)); p.dobra('pescoco', ('x', -5)); p.dobra('cabeca', ('x', 3))
    for l, k in (('L', 1), ('R', -1)):
        membro(p, l, coxa=(k * .80, -.34, .46), perna=(-k * .50, -.78, -.30), pe=(k * .30, -.62, .70), braco=(k * .93, .22, .28), antebraco=(k * .70, .64, .30)); mao(p, l, (k * .60, .76, .24), (k * -.30, -.05, .95)); dedos(p, l, dict(indicador=(4, 16, 10), medio=(-4, 6, 5), anelar=(-5, 5, 4), minimo=(-6, 6, 5)), (4, 6, 4, 0), abre=-13)
    p.T = None; deita_em(p, 0.); W, H = 800, 1000; c = p.junta('torax'); t = np.radians(4); S = Palco(W, H, G([0, float(c[1]) - 10, 30]), (1, 0, 0), (0, np.cos(t), np.sin(t)), 500, 7)
    moveis(S, colchao(0, float(c[1]) - 4, 700, 860, z=2.)); poe_cria(S, p, camisa(p) + fralda_fofa(p), 0, tecido=tec_b, mais=maos.soma(pinta_mucosa(p), penugem(p), maos.detalhes(p, mm=2.))); return S, p


def segura_tronco(d, l, sol, alvo, n, f, an, ini=(-16., 0., 0.), lim=(62, 58, 34), entra=.6, polegar=None, abre=1):
    """mão do adulto espalmada na lateral do tronco do bebê: palma encosta e os dedos fecham até tocar a roupa"""
    n, f = un(n), un(f); f = un(f - (f @ n) * n); membro(d, l, braco=un(an), antebraco=un(an)); mao(d, l, f, n); d.base = (d.base[0], np.zeros(3)); d.T = None; m = .30 * d.junta(f'mao.{l}') + .70 * .5 * (d.junta(f'indicador1.{l}') + d.junta(f'minimo1.{l}')); d.base = (d.base[0], G(alvo, float) - n * 24. - m); d.T = None
    r = agarra(d, l, sol, n, entra=entra, lim=lim, abre=abre, ini=ini)
    if polegar is not None: polegar_abraca(d, l, [sol], n, f, ini=polegar)
    return r


def s210c():
    """passada: seguro em pé pelas axilas, uma perna dobrada e a outra esticada"""
    p = juntas0(cria('bebe', NV)); p.dobra('lombar', ('x', 6)); p.dobra('torax', ('x', 5)); p.dobra('pescoco', ('x', -6)); p.dobra('cabeca', ('x', 2))
    membro(p, 'R', coxa=(-.10, .16, -.98), perna=(-.04, .10, -.99), pe=(-.16, -.98, -.10)); membro(p, 'L', coxa=(.22, -.80, -.56), perna=(.04, .42, -.90), pe=(.16, -.90, -.40))
    for l, k in (('L', 1), ('R', -1)): membro(p, l, braco=(k * .72, -.52, -.12), antebraco=(-k * .22, -.80, .42)); mao(p, l, (-k * .30, -.74, .52), (-k * .40, .30, -.62)); dedos(p, l, dict(indicador=(34, 44, 24), medio=(40, 50, 26), anelar=(44, 52, 28), minimo=(46, 54, 28)), (14, 18, 14, 10), abre=2)
    p.T = None; chao(p); cam = camisa(p); sol = pano_solido(p, cam[0]); tx = p.junta('torax'); br = {l: p.junta(f'braco.{l}') for l in 'LR'}; ds = []
    for l, k in (('L', 1), ('R', -1)):
        d = medico(NV); al = G([k * 46., float(tx[1]) + 6., float(br[l][2]) - 44.]); segura_tronco(d, l, sol, al, (-k, .05, .10), (-k * .16, -.95, -.20), un((-k * .10 - .04, -.95, -.22)), polegar=((.30, .60, .30), (.52, .58, .34), (.60, .45, .42))); ds.append((d, l))
    W, H = 800, 1000; S = cena_(W, H, G([12, 0, 244.]), float(os.environ.get('AZ', 38)), 8, 462); moveis(S, [('madeira', bloco((0, 0, -20), (560, 460, 40), 12, n=6))])
    for d, l in ds: so_antebraco(S, d, l, .0, **QK)
    poe_cria(S, p, cam + fralda_fofa(p), 0, tecido=tec_b, mais=maos.soma(penugem(p), maos.detalhes(p, mm=2.))); return S, p


def mao_em(p, l, sol, alvo, fora, para, ini=(-12., 0., 0.), lim=(52, 50, 30), entra=.6, abre=1, po=(4, 6, 4, 0), fecha=True, polegar=None, **k):
    """mão de uma pessoa inteira pousada em qualquer superfície: acha a pose natural do braço, encosta a palma mudando só o braço e fecha cada dedo até tocar"""
    f = {d: list(ini) for d in DED}; am = amostras(p, l); fo = 24.
    def fx(): return {d: tuple(v) for d, v in f.items()}
    def fun(o): return float(sol.funda(p.leva(*am[o])).max())
    r = AR.pousa_bem(p, l, alvo, fora, para, folga=fo, flex=fx(), polegar=po, abre=abre, **k)
    for _ in range(9):
        e = fun('mao') - entra
        if abs(e) < .3: break
        fo += float(np.clip(e if e > -8 else -5., -5, 8)); AR.refaz(p, l, alvo, fora, para, r, folga=fo, flex=fx(), polegar=po, abre=abre)
    def fecha_():
        for q in DED: f[q][:] = list(ini)
        for j in range(3):
            for passo in (6., 1.5):
                anda = set(DED)
                while anda:
                    for q in anda: f[q][j] += passo
                    dedos(p, l, fx(), po, abre=abre); p.T = None
                    for q in list(anda):
                        if max(fun(f'{q}{i}') for i in range(j + 1, 4)) > entra or f[q][j] >= lim[j]: f[q][j] -= passo; anda.discard(q)
                dedos(p, l, fx(), po, abre=abre); p.T = None
    if fecha: fecha_()
    for _ in range(4 if fecha else 0):
        e = max(fun(f'{q}{i}') for q in DED for i in (1, 2, 3))
        if e < 1.6: break
        fo += .7 * e
        for q in DED: f[q][:] = list(ini)
        AR.refaz(p, l, alvo, fora, para, r, folga=fo, flex=fx(), polegar=po, abre=abre); fecha_()
    p.flexao = fx()
    if polegar is not None: polegar_abraca(p, l, [sol], -un(fora), para, ini=polegar)
    print('mão', l, 'custo', round(float(r[0]), 1), 'folga', round(fo, 1), 'entra', {o: round(fun(o), 1) for o in am if fun(o) > 1.}, {a: round(float(b), 1) for a, b in AR.mede(p, l).items()}); return r


def solido(*vf): V = np.vstack([v for v, f in vf]); N = np.vstack([normais(G(v, float), f) for v, f in vf]); return Solido(V, N)


def denso(centro, tam, passo=6.):
    """caixa com pontos nas seis faces, para medir contato"""
    c, t = G(centro, float), G(tam, float) / 2; V, N = [], []
    for e in range(3):
        a, b = [i for i in range(3) if i != e]; u, w = np.meshgrid(np.arange(-t[a], t[a] + .1, passo), np.arange(-t[b], t[b] + .1, passo))
        for sg in (-1, 1): q = np.zeros((u.size, 3)); q[:, a], q[:, b], q[:, e] = u.ravel(), w.ravel(), sg * t[e]; V.append(q + c); n = np.zeros((u.size, 3)); n[:, e] = sg; N.append(n)
    return Solido(np.vstack(V), np.vstack(N))


DEI = G([[0, 0, -1.], [1., 0, 0], [0, -1., 0]])      # deitado de costas com a cabeça para -x (esquerda da imagem), rosto para cima


def sem_olhos(cam):
    """tira os olhos de quem só aparece com as mãos"""
    ruim = [i for i, n in enumerate(cam.nomes) if n.startswith('olho')]; m = ~np.isin(cam.P, ruim); cam.F, cam.P = cam.F[m], cam.P[m]; return cam


def s207a():
    """comprimento deitado: cabeça na base fixa (ajudante), joelhos esticados e parte móvel nas plantas (médico)"""
    zt = 850.; zb = zt + 26; p = juntas0(cria('lactente', NV)); p.base = (DEI, np.zeros(3)); p.T = None; p.dobra('pescoco', ('x', 4)); p.dobra('cabeca', ('x', 4))
    for l, k in (('L', 1), ('R', -1)):
        membro(p, l, coxa=(.99, k * .11, .05), perna=(.995, -k * .02, -.03), pe=(.05, k * .10, .99), braco=(.88, k * .42, -.18), antebraco=(.62, -k * .34, .60)); mao(p, l, (.50, -k * .44, .60), (.44, -k * .70, -.40)); dedos(p, l, dict(indicador=(38, 46, 24), medio=(44, 50, 26), anelar=(46, 52, 28), minimo=(48, 54, 28)), (12, 16, 12, 8), abre=2)
    p.T = None; deita_em(p, zb, 3.4); v = p.pele()[0]; p.base = (p.base[0], p.base[1] - G([float(v[:, 0].min() + v[:, 0].max()) / 2, 0, 0])); p.T = None; v, fc = p.pele(); x0, x1 = float(v[:, 0].min()), float(v[:, 0].max()) + .4; bb = float(p.junta('torax')[1])
    BL = 280.; base = [((x0 + x1) / 2 + 40, bb, zb - 13), (x1 - x0 + 220, BL, 26)]; fixa = [(x0 - 11.4, bb, zb + 66), (22, 116, 132)]; movel = [(x1 + 11, bb - 10, zb + 66), (22, 112, 132)]
    tab = [('manta', bloco((40, bb + 10, zt - 40), (1500, 640, 80), 22, n=8)), ('madeira', bloco(*base, 5, n=5)), ('madeira', bloco(*fixa, 5, n=5)), ('madeira', bloco(*movel, 5, n=5)), ('madeira', bloco((x1 + 60, bb, zb + 7), (90, 110, 14), 4, n=4))]
    roupa = roupinha(p, 'body', manga=.55, folga=5., perna=.55); skin = solido((G(v, float), fc)); jo = .5 * (p.junta('perna.L') + p.junta('perna.R'))
    d = medico(NV); em_pe(d, (float(jo[0]) + 185, bb + 440), (0, -1), lombar=13, torax=9, pescoco=6, cabeca=8, abre=.07)
    AR.OLHO = None; tj = float(v[np.hypot(v[:, 0] - jo[0], v[:, 1] - jo[1]) < 60][:, 2].max()); mao_em(d, 'R', skin, G([float(jo[0]) + 4, float(jo[1]) + 12, tj]), (0, 0, 1), (-.22, -1, 0), cone=40, abre=1, polegar=((.40, .80, .10), (.62, .62, .12), (.72, .50, .12)))
    mao_em(d, 'L', denso(*movel), G([x1 + 22, bb + 6, zb + 100]), (1, 0, 0), (0, -1, -.25), cone=50, livre=AR.livre_caixa(movel, base), ini=(-22., -8., -4.), lim=(6, 16, 12), polegar=((.62, .72, .10), (.74, .62, .05), (.80, .52, .02)))
    a = mulher(NV); hc = p.junta('cabeca'); ds = []; skh = skin
    for l, k in (('R', -1), ('L', 1)):
        q = mulher(NV); lado = v[(np.abs(v[:, 0] - (x0 + 80)) < 14) & (np.abs(v[:, 2] - (zb + float(os.environ.get('ZH', 56)))) < 12)]; y = float(lado[:, 1].min() if k < 0 else lado[:, 1].max()); segura_tronco(q, l, skin, G([x0 + 60, y, zb + float(os.environ.get('ZH', 56))]), (0, -k * .95, .24), (.99, k * .03, float(os.environ.get('DZ', -.04))), un((.84, -k * .34, -.40)), ini=(-24., -6., -4.), lim=(26, 26, 16), polegar=((.62, .76, .16), (.80, .58, .12), (.90, .42, .12))); ds.append((q, l))
    W, H = 1000, 960; S = cena_(W, H, G([52, 0, 1190.]), 0, float(os.environ.get('EL', 30)), 1240); moveis(S, tab); dr(S, d, grosso=1.4, barra=640., **QK)
    for q, l in ds: ela(S, q, (), cabelo=None, so=so_braco(l, -.2)); S.cam[-1]['cam'] = sem_olhos(S.cam[-1]['cam'])
    poe_cria(S, p, roupa, 0, tecido=lambda n: 'body', mais=maos.soma(penugem(p), maos.detalhes(p, mm=2.))); [AR.no_tampo(S, *c, nome=n) for n, c in (('base', base), ('cabeceira', fixa), ('pedal', movel))]; [os._exit(0) for _ in '1' if os.environ.get('MEDE')]; return S, p, d, (x0, x1, zb, bb)


def fita_cabeca(p, meia=4.2, frente=1570., cauda=46., lado=1, folga=.9):
    """fita em volta da cabeça: passa logo acima das sobrancelhas e na parte mais saliente de trás, por cima das orelhas. Devolve as peças e a pintura das marcas"""
    from scipy.spatial import ConvexHull
    v = np.asarray(p.pele()[0], float); A = p.a0; w = pesos(p, 'cabeca') > .9; R = p._fk()[0][p.ix['cabeca']]; lat = un(R @ G([1., 0, 0])); alto = un(R @ G([0, 0, 1.]))
    m = np.nonzero(w & (np.abs(A[:, 0]) < 5) & (np.abs(A[:, 2] - frente) < 4) & (A[:, 1] < 0))[0]; a = v[m].mean(0); m = np.nonzero(w & (np.abs(A[:, 0]) < 8) & (A[:, 2] > 1500) & (A[:, 2] < 1605) & (A[:, 1] > 60))[0]; b = v[m[np.argmax(A[m][:, 1])]]
    u = b - a; u = un(u - (u @ lat) * lat); n = np.cross(lat, u); n = n if n @ alto > 0 else -n; c = .5 * (a + b); q = v[w] - c; ore = (np.abs(A[w][:, 0]) > 62) & (((A[w][:, 1] - 12) / 40) ** 2 + ((A[w][:, 2] - 1511) / 46) ** 2 < 1); q = q[~ore]; th = np.linspace(-np.pi, np.pi, 241); D = np.stack([np.sin(th), -np.cos(th)], 1)
    def raio(h):
        k = np.abs(q @ n - h) < 2.2; P2 = np.stack([q[k] @ lat, q[k] @ u], 1); H = P2[ConvexHull(P2).vertices]; H = np.r_[H, H[:1]]; H = np.concatenate([H[j] + (H[j + 1] - H[j]) * np.linspace(0, 1, 24, endpoint=False)[:, None] for j in range(len(H) - 1)]); t = np.arctan2(H[:, 0], -H[:, 1]); o = np.argsort(t); t, r = t[o], np.hypot(H[o, 0], H[o, 1]); return np.interp(th, np.r_[t - 2 * np.pi, t, t + 2 * np.pi], np.r_[r, r, r])
    hs = (meia, 0., -meia); rr = [raio(h) + folga for h in hs]; pt = lambda r, h: c + (D[:, :1] * lat + D[:, 1:] * u) * r[:, None] + h * n
    def tira(L, S_, esp=.7):
        """faixa fina e fechada a partir das três linhas (de cima, do meio e de baixo)"""
        k = len(L[0]); meio = L[1]; tg = np.gradient(meio, axis=0); fo = np.cross(tg, n); fo /= np.linalg.norm(fo, axis=1)[:, None] + 1e-9; fo = np.where(((meio - c) * fo).sum(1)[:, None] > 0, fo, -fo); V = np.concatenate([l + fo * esp for l in L] + [l for l in L]); F = []
        for e in range(2):
            for j in range(k - 1): F += [[e * k + j, (e + 1) * k + j, e * k + j + 1], [e * k + j + 1, (e + 1) * k + j, (e + 1) * k + j + 1]]
        F = np.array(F); Fi = F[:, ::-1] + 3 * k; bo = []
        for e, g in ((0, 3), (2, 5)):
            for j in range(k - 1): bo += [[e * k + j, e * k + j + 1, g * k + j], [e * k + j + 1, g * k + j + 1, g * k + j]]
        at = np.concatenate([np.c_[S_, np.zeros(k), np.full(k, h)] for h in hs] * 2).astype(np.float32); return ('fita', V.astype(np.float32), np.concatenate([F, Fi, np.array(bo)]), at)
    L = [pt(r, h) for r, h in zip(rr, hs)]; S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L[1], axis=0), axis=1))]; pec = [tira(L, S_)]; t0 = lado * np.radians(58); j = int(np.argmin(np.abs(th - t0))); g = np.linspace(0, 1, 40); tg = un(L[1][j + (1 if lado > 0 else -1)] - L[1][j]) * -1.; no = un(np.cross(n, tg)); no = no if no @ (L[1][j] - c) > 0 else -no
    if cauda:
        base = L[1][j] - tg * cauda * .30 + no * 1.3; cam = [base + tg * cauda * 1.3 * x + n * (cauda * .34 * x ** 1.5) + no * (.6 + 7. * x ** 2.2) for x in g]; cam = np.array(cam); tt = np.gradient(cam, axis=0); up = np.cross(no, tt); up /= np.linalg.norm(up, axis=1)[:, None]; up = np.where((up @ n)[:, None] > 0, up, -up); s0 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(cam, axis=0), axis=1))]; pec.append(tira([cam + up * h for h in hs], s0 + 3.))
    def marcas(mm):
        def f(C, T, A):
            x, h = A[..., 0], A[..., 2]; d = np.abs((x + 5) % 10 - 5); f_ = max(.35, .55 * mm); k = np.exp(-(d / f_) ** 2) * (h > meia * .05) * .62; return (C * (1 - np.nan_to_num(k)[..., None] * (1 - P.hexa('#3B2C08')))).astype(np.float32)
        return f
    return pec, marcas, (a, b, c, n)


def lente_cria(p, l, f, **k):
    """usa uma função de expressao feita nas medidas do adulto (ex.: palpebra) no olho da criança: aumenta, aplica e devolve ao tamanho"""
    o = p.olho0[l][0]; r = float(np.linalg.norm(o - o.mean(0), axis=1).max()) / 12.6; v0 = p.v0; p.v0 = (v0 / r).astype(np.float32); p.olho0 = {q: (np.asarray(x[0]) / r, *x[1:]) for q, x in p.olho0.items()}; s = f(p, l, **k); p.v0 = (p.v0 * r).astype(np.float32); p.olho0 = {q: (np.asarray(x[0]) * r, *x[1:]) for q, x in p.olho0.items()}; p.T = None; return s


def olho_fundo(p, mm=3.2, raio=(21., 16.)):
    """afunda os dois olhos na órbita (mm reais), deixando a sobrancelha e a maçã do rosto no lugar"""
    a = p.a0
    for l, x in (('L', 31.), ('R', -31.)):
        w = np.exp(-((((a[:, 0] - x) / raio[0]) ** 2 + ((a[:, 2] - 1533.) / raio[1]) ** 2) ** 1.6)) * (a[:, 1] < -40); p.v0 = p.v0.copy(); p.v0[:, 1] += (w * mm).astype(np.float32); o = p.olho0[l]; p.olho0[l] = (np.asarray(o[0]) + G([0, mm * .97, 0]), *o[1:])
    p.T = None


FONT = (0., -20.)      # centro da fontanela anterior (x, y do rosto da criança)


def fontanela(p, mm=0., larg=17., comp=24.):
    """fontanela anterior (losango): mm > 0 afunda"""
    a = p.a0; d = np.abs(a[:, 0] - FONT[0]) / larg + np.abs(a[:, 1] - FONT[1]) / comp; w = np.exp(-(d / .92) ** 2) * (a[:, 2] > 1590); p.v0 = p.v0.copy(); p.v0[:, 2] -= (w * mm).astype(np.float32); p.T = None


def tom_fontanela(forca, funda, larg=17., comp=24.):
    def f(c, T, A, sk):
        x, y = A[..., 0] - FONT[0], A[..., 1] - FONT[1]; m = sk & (A[..., 2] > 1595); d = np.abs(x) / larg + np.abs(y) / comp
        if funda: k = np.exp(-(d / .86) ** 2) * forca * (.70 + .30 * P.sobe(-y, -16, 16)); c = c * (1 - (k * m)[..., None] * (1 - P.hexa('#8E5A4C'))); b = np.exp(-((d - 1.38) / .22) ** 2) * m * .10 * P.sobe(y, -8, 14); return c + (1 - c) * b[..., None]
        k = np.exp(-((d - 1.) / .16) ** 2) * m * forca; return c * (1 - k[..., None] * (1 - P.hexa('#B98468')))
    return f


def olheira(forca=.5):
    """sombra em volta dos olhos fundos (rosto da criança)"""
    def f(c, T, A, sk):
        x, z = np.abs(A[..., 0]) - 31., A[..., 2] - 1533.; r = np.sqrt((x / 21.) ** 2 + (np.where(z > 0, z / 13., z / 16.)) ** 2); k = np.exp(-((r - .74) / .34) ** 2) * (.62 + .38 * P.sobe(-z, -6, 10) + .25 * P.sobe(-x, 4, 16)); m = sk & (A[..., 1] < -30); return c * (1 - np.clip(k * m * forca, 0, .9)[..., None] * (1 - P.hexa('#8A5148')))
    return f


def s207b(W=640, H=900):
    p = juntas0(cria('lactente', NV)); p.dobra('cabeca', ('x', float(os.environ.get('CX', 4)))); [membro(p, l, braco=(k * .22, .02, -1), antebraco=(k * .10, -.45, -1)) for l, k in (('L', 1), ('R', -1))]; p.T = None; pec, mk, (a, b, c, n) = fita_cabeca(p, lado=float(os.environ.get('LADO', 1))); S = cena_(W, H, c + G([0, 0., -34.]), float(os.environ.get('AZ', 78)), float(os.environ.get('EL', 14)), 172)
    poe_cria(S, p, roupinha(p, 'body', manga=.55, folga=3., perna=.5), 0, tecido=lambda q: 'body', mais=maos.soma(penugem(p), maos.detalhes(p, mm=2.))); S.objeto('fita', pec, None, 'fita', corfun=mk(S.vi.mm), hachura=.06, lapis=.05, linha=.9, quina=2.); return S, p, (a, b, c, n)


def s208(seco, W=900, H=940):
    p = juntas0(cria('lactente', NV)); fontanela(p, 4.6 if seco else 0.); e = p.esc
    if seco:
        olho_fundo(p, 3.6); [lente_cria(p, l, expressao.palpebra, fecha=.30, sobe=.06, dobra=14, bolsa=10) for l in 'LR']; [expressao.move(p, (s * 22, 1466), (11, 8), (0, 0, -2.2 * e)) for s in (1, -1)]; [expressao.move(p, (s * 12, 1556), (12, 8), (-s * .6 * e, 0, 2.6 * e)) for s in (1, -1)]
    else: [lente_cria(p, l, expressao.palpebra, fecha=0., sobe=0., dobra=12, abre=1.5) for l in 'LR']; [expressao.move(p, (s * 23, 1467), (12, 9), (s * 1.6 * e, .8 * e, 3.6 * e)) for s in (1, -1)]
    [membro(p, l, braco=(k * .24, -.02, -1), antebraco=(k * .10, -.45, -1)) for l, k in (('L', 1), ('R', -1))]; p.dobra('cabeca', ('x', float(os.environ.get('CX', 3)))); p.T = None; c = p.junta('cabeca'); az, el = float(os.environ.get('AZ', 20)), float(os.environ.get('EL', 22)); S = cena_(W, H, c + G([0, -6., 34.]), az, el, 176)
    mais = [penugem(p, forca=.46)] + ([tom_fontanela(.50, True), olheira(.30), boca3d.racha_labio(p, .34, sem=8, alto=.66, passo=8.5, fino=.60, lados=(-1,), casca=.62)] if seco else [boca3d.brilho_labio(p, .85)])
    poe_cria(S, p, roupinha(p, 'body', manga=.55, folga=3., perna=.5), 0, tecido=lambda q: 'body', mais=maos.soma(*mais), olhar=((3, 5, 6) if seco else (11, -6, 7)), bochecha=(.03 if seco else .18), cor_labio=(.34 if seco else .74)); return S, p


if __name__ == '__main__':
    q = sys.argv[1]; g = os.environ.get
    if q == 's205': S, p, d = s_agarra(1000, 1000, G([-27., 0, -17.]), 0, float(g('EL', 30)), float(g('LARG', 256)), float(g('TETA', 47)), float(g('PASSA', 10)), float(g('MCP', 1.04))); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i205' + g('SUF', ''), reduz=int(1000 * ESC))
    if q == 's210a': S, p = s210a(); S.pinta(luz=LZ_); sombra_em(S); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i210a', reduz=int(800 * ESC)); anota('i210a', maoL=p.junta('medio2.L'), maoR=p.junta('medio2.R'), cotL=p.junta('antebraco.L'), cotR=p.junta('antebraco.R'), torax=p.junta('torax'))
    if q == 's210c': S, p = s210c(); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i210c', reduz=int(800 * ESC)); anota('i210c', joelho=p.junta('perna.L'), pe=p.junta('pe.R'), axila=p.junta('braco.L'))
    if q == 's210b': S, p, d = s_agarra(800, 1000, G([-11., 0, -26.]), 0, 30, 172, 47, 10, 1.04); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i210b', reduz=int(800 * ESC)); anota('i210b', palma=p.junta('mao.R'), dedo=d.junta('indicador2.L'))
    if q == 's207a': S, p, d, (x0, x1, zb, bb) = s207a(); S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.02); S.salva('i207a', reduz=int(1000 * ESC)); anota('i207a', fixa=G([x0 - 12, bb - 125, zb + 120]), movel=G([x1 + 11, bb - 112, zb + 60]), joelho=p.junta('perna.R'), cabeca=p.junta('cabeca'))
    if q == 's207b': S, p, (a, b, c, n) = s207b(); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva('i207b', reduz=int(640 * ESC)); anota('i207b', frente=a, tras=b, meio=c)
    if q in ('s208a', 's208b'):
        S, p = s208(q == 's208b'); S.pinta(luz=LZ_); cena.moldura(S.F, lados='b', amp=.05); S.salva('i' + q[1:], reduz=int(900 * ESC)); A_, b_ = p._fk(); i = p.ix['cabeca']; pega = lambda x, y, z: (lambda k: p.pele()[0][k])(int(np.argmin(((p.a0 - G([x, y, z])) ** 2).sum(1)))); anota('i' + q[1:], font=pega(*FONT, 1637.), olho=pega(44, -80, 1518), labio=pega(12, -108, 1458), olhoR=pega(-30, -86, 1514))
