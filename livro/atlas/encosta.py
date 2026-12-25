"""Mão do examinador que só encosta: mede quanto cada osso da mão entra numa superfície (pele e cabelo) e abre ou fecha cada dedo até tocar."""
import numpy as np
from scipy.spatial import cKDTree
from pessoa import dedos, rot
G = np.array; DEDOS = ('indicador', 'medio', 'anelar', 'minimo')
un = lambda v: G(v, float) / np.linalg.norm(v)


class Casca:
    """superfície vista do centro: para cada direção, o raio até a pele ou o cabelo"""
    def __init__(s, pontos, centro, abre=.035, q=97): s.c = G(centro, float); w = G(pontos, float) - s.c; s.r = np.linalg.norm(w, axis=1); s.K = cKDTree(w / s.r[:, None]); s.a, s.q = abre, q
    def funda(s, pts): w = G(pts, float) - s.c; rr = np.linalg.norm(w, axis=1); ix = s.K.query_ball_point(w / rr[:, None], s.a); return G([(np.percentile(s.r[i], s.q) if len(i) else 0.) for i in ix]) - rr      # positivo = dentro


def amostra(d, l, n=70):
    dom = d.wi[np.arange(len(d.wi)), np.argmax(d.wp, 1)]; ix = {}
    for o in ('mao',) + tuple(f'{k}{i}' for k in DEDOS + ('polegar',) for i in (1, 2, 3)): k = np.nonzero(dom == d.ix[f'{o}.{l}'])[0]; ix[o] = k[::max(1, len(k) // n)]
    return ix


def entra(d, l, casca, ix=None): ix = ix or amostra(d, l); V = d.pele()[0]; return {o: float(casca.funda(V[k]).max()) for o, k in ix.items()}


def encosta(d, l, casca, fora, polegar=(4, 6, 6, 4), abre=2, sobra=.6, ks=np.arange(-1.6, 2.01, .2), base=(9, 13, 8), solta=True):
    """a mão já orientada por 'pousa': 1) palma até a superfície; 2) cada dedo fecha até tocar. Devolve (flexões, polegar, deslocamento, quanto entra)"""
    ix = amostra(d, l); n = un(fora); desl = 0.; f = {k: tuple(-1.6 * b for b in base) for k in DEDOS}; dedos(d, l, f, tuple(-1.2 * v for v in polegar[:3]) + (polegar[3],), abre=abre); d.T = None
    palma = ('mao',) + tuple(k + '1' for k in DEDOS)
    for _ in range(4): e = entra(d, l, casca, {o: ix[o] for o in palma}); m = max(e.values()) - sobra; d.base = (d.base[0], d.base[1] + n * m); d.T = None; desl += m
    ult = {k: ks[0] for k in DEDOS}; para = set()
    for k in ks:
        dedos(d, l, {q: tuple((ult[q] if q in para else k) * b for b in base) for q in DEDOS}, tuple(-1.2 * v for v in polegar[:3]) + (polegar[3],), abre=abre); d.T = None; e = entra(d, l, casca, {q + str(i): ix[q + str(i)] for q in DEDOS for i in (2, 3)})
        for q in DEDOS:
            if q in para: continue
            if max(e[q + '2'], e[q + '3']) > sobra: para.add(q)
            else: ult[q] = k
    f = {q: tuple(round(float(ult[q] * b), 1) for b in base) for q in DEDOS}; dedos(d, l, f, polegar, abre=abre); d.T = None; w = polegar_encosta(d, l, casca, n, ix, sobra) if solta else None
    return f, w, round(float(desl), 1), {o: round(x, 1) for o, x in entra(d, l, casca, ix).items()}


def polegar_em(d, l, n, w, lado=.62):
    """polegar aberto ao lado da palma; w: quanto ele se afasta da superfície (n é a normal para fora)"""
    from pessoa import _nat
    f = d.junta(f'medio1.{l}', True) - d.junta(f'mao.{l}'); f = un(f - (f @ n) * n); fr = d.junta(f'indicador1.{l}') - d.junta(f'minimo1.{l}'); fr = un(fr - (fr @ n) * n - (fr @ f) * f)
    for o, a, b, c in (('polegar1', .74, lado, w * .8 + .10), ('polegar2', .88, lado * .62, w * .8), ('polegar3', .92, lado * .50, w * .8 - .06)): _nat(d, f'{o}.{l}', un(a * f + b * fr + c * n))
    d.T = None


def polegar_encosta(d, l, casca, n, ix, sobra=.6, lado=.62):
    u = 1.2
    for w in np.arange(1.2, -.61, -.1):
        polegar_em(d, l, n, w, lado); e = entra(d, l, casca, {'polegar' + str(i): ix['polegar' + str(i)] for i in (1, 2, 3)})
        if max(e['polegar2'], e['polegar3']) > sobra: break
        u = w
    polegar_em(d, l, n, u, lado); return round(float(u), 2)
