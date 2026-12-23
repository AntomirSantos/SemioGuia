"""Leva as artérias do BodyParts3D para um personagem posado: cada membro segue o próprio osso, o tronco segue ombros e quadris."""
import numpy as np, cena, pintura as P
G = np.array
OSSO = {'ombro': (163, -79, 1314), 'cotovelo': (214, -72, 1040), 'punho': (254, -113, 806), 'dedo': (276, -187, 653), 'quadril': (79, -79, 813), 'joelho': (75, -76, 378), 'tornozelo': (70, -78, -2), 'ponta': (118, -205, -58)}
TRONCO = ['FJ3411', 'FJ3427', 'FJ3417', 'FJ3564', 'FJ3483', 'FJ3464', 'FJ3565', 'FJ3468', 'FJ3569']
BRACO = {'L': ['FJ3479', 'FJ2216', 'FJ2219', 'FJ2242', 'FJ2258', 'FJ2248'], 'R': ['FJ3579', 'FJ2268', 'FJ2271', 'FJ2294', 'FJ2310', 'FJ2300']}
PERNA = {'L': ['FJ3466', 'FJ2074', 'FJ2086', 'FJ2087', 'FJ2065', 'FJ2073'], 'R': ['FJ3567', 'FJ2143', 'FJ2170', 'FJ2172', 'FJ2130', 'FJ2055']}


def quadro(d, frente=(0, -1, 0)):
    d = d / np.linalg.norm(d); f = G(frente, float); f = f - (f @ d) * d; f /= np.linalg.norm(f); return np.stack([np.cross(d, f), d, f], 1)


def giro_perna(p, l):
    """quadros dos três ossos da perna na pose, com a rotação de verdade do osso (vale para quem está deitado)"""
    A_, _ = p._fk(); r = [(p.cab[p.ix[f'{a}.{l}']], p.cab[p.ix[f'{b}.{l}']]) for a, b in (('coxa', 'perna'), ('perna', 'pe'))] + [(p.cab[p.ix[f'pe.{l}']], p.cau[p.ix[f'artelhos.{l}']])]; return [A_[p.ix[f'{o}.{l}']] @ quadro(G(b, float) - G(a, float)) for o, (a, b) in zip(('coxa', 'perna', 'pe'), r)]


def cadeia(v, A, B, M=None):
    """leva v da cadeia de pontos A (repouso) para a cadeia B (posada), misturando nas juntas. M: quadros dos ossos na pose (giro_perna)"""
    n = len(A) - 1; W = np.zeros((len(v), n)); X = np.zeros((n, len(v), 3)); 
    for i in range(n):
        d = A[i + 1] - A[i]; L = np.linalg.norm(d); t = (v - A[i]) @ d / L ** 2; o = v - A[i] - t[:, None] * d; e = B[i + 1] - B[i]; R = (quadro(e) if M is None else M[i]) @ quadro(d).T; X[i] = B[i] + t[:, None] * e + o @ R.T * (np.linalg.norm(e) / L) ** .35
        ini = P.sobe(t * L, -35, 35) if i else np.ones(len(v)); fim = 1 - P.sobe((t - 1) * L, -35, 35) if i < n - 1 else np.ones(len(v)); W[:, i] = ini * fim + 1e-6
    W /= W.sum(1, keepdims=True); return np.einsum('ij,jik->ik', W, X)


def arvore(p, engorda=1.3, pecas=None, so_lado=None):
    """lista de (nome, vértices, faces) já no corpo do personagem p"""
    J = {l: dict(ombro=p.junta('braco.' + l), cotovelo=p.junta('antebraco.' + l), punho=p.junta('mao.' + l), dedo=p.junta('medio3.' + l, True), quadril=p.junta('coxa.' + l), joelho=p.junta('perna.' + l), tornozelo=p.junta('pe.' + l), ponta=p.junta('artelhos.' + l, True)) for l in 'LR'}
    O = {l: {k: G(v, float) * (1 if l == 'L' else -1, 1, 1) for k, v in OSSO.items()} for l in 'LR'}; cab = p.junta('cabeca'); 
    zq, zo = .5 * (J['L']['quadril'] + J['R']['quadril']), .5 * (J['L']['ombro'] + J['R']['ombro'])
    def tronco(v):
        t = (v[:, 2] - 813) / (1314 - 813); e = zo - zq; lq = np.linalg.norm(J['L']['quadril'] - J['R']['quadril']) / 158.; lo = np.linalg.norm(J['L']['ombro'] - J['R']['ombro']) / 326.; s = lq + (min(lo, 1.12) - lq) * np.clip(t, 0, 1); r = zq + np.clip(t, None, 1)[:, None] * e; u = J['L']['ombro'] - J['R']['ombro']; u /= np.linalg.norm(u); r = r + (v[:, 0] * s)[:, None] * u; ty = np.clip(t, 0, 1)[:, None]; r = r + (v[:, 1] + 79)[:, None] * ((1 - ty) * p._fk()[0][p.ix['pelve']][:, 1] + ty * p._fk()[0][p.ix['torax']][:, 1])
        c = v[:, 2] > 1314; pc = cab - zo; r[c] += (v[c, 2] - 1314)[:, None] / (1470. - 1314) * pc; return r
    s = []
    def poe(k, fn):
        v, f = cena.malha(k); from_ = v.astype(float); nn = np.zeros_like(from_); q = np.cross(from_[f[:, 1]] - from_[f[:, 0]], from_[f[:, 2]] - from_[f[:, 0]]); [np.add.at(nn, f[:, i], q) for i in range(3)]; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; s.append((k, fn(from_ + nn * engorda), f))
    from gente import tubo
    def linha(k, ax=2, n=9, inv=False):
        """linha do centro de uma artéria: fatias ao longo de um eixo, do maior para o menor"""
        v = cena.malha(k)[0].astype(float); a = v[:, ax]; b = np.linspace(a.max(), a.min(), n + 1); q = G([v[(a <= b[i]) & (a >= b[i + 1])].mean(0) for i in range(n) if ((a <= b[i]) & (a >= b[i + 1])).any()]); return q[::-1] if inv else q
    def alisa(q, k=2, voltas=3):
        for _ in range(voltas): r = q.copy(); r[1:-1] = .25 * q[:-2] + .5 * q[1:-1] + .25 * q[2:]; q = r
        return q
    def fio(nome, q, raios, fn): v, f = tubo(G(fn(alisa(G(q, float)))), [r + engorda for r in raios], [r + engorda for r in raios], n=150, lados=14); s.append((nome, v, f))
    for l in 'LR':
        A, B = O[l], J[l]; sg = 1 if l == 'L' else -1; X = PERNA[l]; Y = BRACO[l]; ci = {'L': 'FJ3464', 'R': 'FJ3565'}[l]
        fio('carotida' + l, [(sg * 16, -104, 1330), (sg * 18, -104, 1360), (sg * 23, -103, 1390), (sg * 29, -101, 1420), (sg * 33, -98, 1450), (sg * 36, -94, 1480)], (3.6, 3.2, 3.), tronco)
        def fb(v, sg=sg, A=A, B=B): w = P.sobe(sg * v[:, 0], 95, 165)[:, None]; return tronco(v) * (1 - w) + cadeia(v, [A[k] for k in ('ombro', 'cotovelo', 'punho', 'dedo')], [B[k] for k in ('ombro', 'cotovelo', 'punho', 'dedo')]) * w
        def fp(v, sg=sg, A=A, B=B, l=l): w = P.sobe(-v[:, 2], -860, -770)[:, None]; return tronco(v) * (1 - w) + cadeia(v, [A[k] for k in ('quadril', 'joelho', 'tornozelo', 'ponta')], [B[k] for k in ('quadril', 'joelho', 'tornozelo', 'ponta')], giro_perna(p, l)) * w
        sub = linha(Y[0], 0, 7, inv=(sg == 1)); axi = linha(Y[1], 0, 7, inv=(sg == 1)); sub = sub[np.abs(sub[:, 0]) > 24]; sub = np.vstack([G([[13., -94, 1304], [18., -96, 1324]]) if l == 'L' else G([[-14., -106, 1336]]), sub]); bra = linha(Y[2], 2, 9); ra = linha(Y[3], 2, 10); ul = linha(Y[4], 2, 10); fim = bra[-1]
        fio('subclavia' + l, np.vstack([sub, axi[1:], bra[1:]]), (4.2, 3.6, 3., 2.7), fb); fio('radial' + l, np.vstack([bra[-2:], ra[1:], ra[-1] + G([sg * 3, -7, -14])]), (2.6, 2.2, 2.), fb); fio('ulnar' + l, np.vstack([bra[-2:], ul[1:], ul[-1] + G([sg * 2, -9, -16])]), (2.6, 2.2, 2.), fb)
        il = linha(ci, 2, 6); ie = linha(X[0], 2, 7); fe = linha(X[1], 2, 10); po = linha(X[2], 2, 7); tp = linha(X[3], 2, 12); ta = linha(X[4], 2, 10); pe = linha(X[5], 1, 6)
        fio('femoral' + l, np.vstack([il, ie[1:-1], fe[1:], po[1:]]), (6., 5., 4.4, 4., 3.4), fp); fio('tibial' + l, np.vstack([po[-2:], tp[1:]]), (3., 2.6, 2.3), fp); fio('pedioso' + l, np.vstack([po[-2:], ta[1:], pe]), (3., 2.4, 2.2), fp)
    for k in ('FJ3411', 'FJ3427', 'FJ3417'): poe(k, tronco)
    return s


def por_cima(S, pecas, alfa=.86, cor='arteria', onde=None, **k):
    """pinta as artérias por cima da pessoa, em transparência"""
    c = cena.Camada(); junta_ = lambda q: (np.vstack([v for _, v, f in q]), np.vstack([f + o for (_, v, f), o in zip(q, np.cumsum([0] + [len(v) for _, v, f in q[:-1]]))])); c.junta('arvore', *junta_(pecas), 0); c.fecha(); Z, N, I = cena.mapas(S.vi, c); m = (I >= 0).astype(np.float32) * alfa
    if onde is not None: m = m * onde
    cena.pinta(S.F, S.vi, Z, N, I, c.nomes, (lambda n: cor) if isinstance(cor, str) else cor, alfa=m, hachura=.06, linha=.75, **k); return I >= 0
