"""Ossos e tendões da mão do atlas levados para a mão de qualquer pessoa, em qualquer pose: cada falange no seu dedo, metacarpos e carpo em bloco."""
import numpy as np, cena, maos
G = np.array; un = lambda v: G(v, float) / np.linalg.norm(v); DED = maos.DED
MC = dict(polegar='FJ3240', indicador='FJ3243', medio='FJ3246', anelar='FJ3249', minimo='FJ3252')
FA = dict(polegar=('FJ3318', 'FJ3188'), indicador=('FJ3313', 'FJ3296', 'FJ3183'), medio=('FJ3316', 'FJ3299', 'FJ3186'), anelar=('FJ3317', 'FJ3291', 'FJ3187'), minimo=('FJ3314', 'FJ3297', 'FJ3184'))
CARPO = dict(piramidal='FJ3285', pisiforme='FJ3276', hamato='FJ3261', semilunar='FJ3268', capitato='FJ3257', escafoide='FJ3278', trapezoide='FJ3284', trapezio='FJ3283'); ANTE = dict(radio='FJ3277', ulna='FJ3286')


def _pontas(v, ref=(0, 0, -1.)):
    v = v.astype(float); c = v.mean(0); V = np.linalg.eigh(np.cov((v - c).T))[1][:, 2]; V = V * (1 if V @ G(ref, float) > 0 else -1); t = (v - c) @ V; return c + V * t.min(), c + V * t.max()


def _quadro(e, n): e = un(e); n = G(n, float); n = un(n - (n @ e) * e); return np.stack([e, n, np.cross(e, n)], 1)


_at = {}
def atlas():
    """pontas e lado de trás (dorso) de cada osso da mão esquerda do atlas"""
    if _at: return _at
    Pm = {d: _pontas(cena.malha(k)[0], (.3, -.3, -1) if d != 'polegar' else (.4, -.5, -.8)) for d, k in MC.items()}; m = [Pm[d][1] for d in DED[1:]]; b = np.mean([Pm[d][0] for d in DED[1:]], 0); eixo = un(np.mean(m, 0) - b); w = un(m[0] - m[3]); nd = np.cross(eixo, w); nd = nd * (1 if nd[0] > 0 else -1)
    _at.update(mc=Pm, dorso=un(nd), eixo=eixo, base=b)
    for d in DED:
        J = [Pm[d][1]] + []; L = [_pontas(cena.malha(k)[0], (.2, -.6, -.8)) for k in FA[d]]; ex = np.cross(L[0][1] - L[0][0], L[-1][1] - L[-1][0]); fr = []
        for k, (a, c) in zip(FA[d], L):
            e = un(c - a); n = np.cross(ex, e); n = n * (1 if n @ (L[0][0] - L[-1][1] + 0) > -1e9 else 1); palm = un((L[-1][1] - L[0][0]) - ((L[-1][1] - L[0][0]) @ un(L[0][1] - L[0][0])) * un(L[0][1] - L[0][0])); ref = -palm; n = n * (1 if n @ ref > 0 else -1); fr.append((k, a, c, un(n - (n @ e) * e)))
        _at[d] = fr
    return _at


def _esp(l): return G([1. if l == 'L' else -1., 1, 1])


def meio(p, l, s):
    """centro e meia largura da pele no corte do antebraço a s mm do punho (negativo = para o cotovelo)"""
    v, _ = p.pele(); w = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('antebraco', 'mao')); jm = p.junta(f'mao.{l}'); jc = p.junta(f'antebraco.{l}'); jd = p.junta(f'medio1.{l}'); e = un(jm - jc) if s < -8 else un(un(jm - jc) + un(jd - jm)); q = v[w > .55] - jm; t = q @ e; a = q[np.abs(t - s) < 5]; a = a - np.outer(a @ e, e); R = un((p.junta(f'indicador1.{l}') - p.junta(f'minimo1.{l}'))); R = un(R - (R @ e) * e); n = np.cross(e, R); x, y = a @ R, a @ n; return jm + e * s + R * (x.max() + x.min()) / 2 + n * (y.max() + y.min()) / 2, (x.max() - x.min()) / 2, R, e


def pecas(p, l='L', ante=True, grosso=.94, curto=.985, carpo=.76):
    """[(nome, v, f)] na pose; nomes: mc-indicador, f1-medio, carpo-escafoide, radio..."""
    T = atlas(); Q = maos.quadros(p)[l]; A_, _ = p._fk(); s = _esp(l); r = []; mal = lambda k: (cena.malha(k)[0].astype(float) * s, cena.malha(k)[1] if l == 'L' else cena.malha(k)[1][:, ::-1]); jm = p.junta(f'mao.{l}')
    # bloco da palma: semelhança entre as cabeças dos metacarpos e o punho
    X = np.vstack([[T['mc'][d][1] * s for d in DED[1:]]]); pc_ = np.mean([cena.malha(k)[0].mean(0) for k in ('FJ3278', 'FJ3268', 'FJ3285')], 0) * s + (T['eixo'] * s) * -6; ce, ml, Rl, el = meio(p, l, 4.); X = np.vstack([X, pc_, pc_, pc_]); Y = np.vstack([[p.junta(f'{d}1.{l}') for d in DED[1:]], ce, ce, ce]); cx, cy = X.mean(0), Y.mean(0); U, D, Vt = np.linalg.svd((X - cx).T @ (Y - cy)); d_ = np.sign(np.linalg.det(U @ Vt)); R = (U @ np.diag([1, 1, d_]) @ Vt).T; esc = ml * 1.62 / 45. * carpo; leva = lambda v: (v - pc_) @ R.T * esc + ce
    for n, k in CARPO.items(): v, f = mal(k); r.append(('carpo-' + n, leva(v), f))
    for d in DED[1:]:
        v, f = mal(MC[d]); a, b = T['mc'][d]; a, b = a * s, b * s; t = np.clip((v - a) @ un(b - a) / np.linalg.norm(b - a), 0, 1.02)[:, None]; w = leva(v); r.append(('mc-' + d, w + (p.junta(f'{d}1.{l}') - un(p.junta(f'{d}1.{l}') - leva(a[None])[0]) * 1.0 - leva(b[None])[0]) * t, f))
    def poe(nome, k, a, b, n, h, t, N, enc=curto):
        v, f = mal(k); a, b, n = a * s, b * s, n * s; Ra, Rb = _quadro(b - a, n), _quadro(t - h, N); q = (v - a) @ Ra; L = np.linalg.norm(b - a); q = q * G([np.linalg.norm(t - h) * enc / L, esc * grosso, esc * grosso]); q[:, 0] += np.linalg.norm(t - h) * (1 - enc) / 2; q[:, 2] *= 1; r.append((nome, q @ Rb.T + h, f))
    o = {}
    for d in DED:
        J = [p.junta(f'{d}{i}.{l}') for i in (1, 2, 3)]; N = [A_[p.ix[f'{d}{i + 1}.{l}']] @ Q[d][i]['N'] for i in range(3)]; e3 = A_[p.ix[f'{d}3.{l}']] @ Q[d][2]['e']; J.append(J[2] + e3 * Q[d][2]['fim'] * .86); o[d] = (J, N)
        if d == 'polegar':
            a, b = T['mc'][d]; n = T[d][0][3]; poe('mc-polegar', MC[d], a, b, n, J[0], J[1], N[0]); [poe(f'f{i + 1}-polegar', k, a, b, n, J[i + 1], J[i + 2], N[i + 1]) for i, (k, a, b, n) in enumerate(T[d])]
        else: [poe(f'f{i + 1}-{d}', k, a, b, n, J[i], J[i + 1], N[i]) for i, (k, a, b, n) in enumerate(T[d])]
    if ante:
        ab = A_[p.ix[f'antebraco.{l}']]; cot = p.junta(f'antebraco.{l}'); T0 = {n: _pontas(cena.malha(k)[0], (0, 0, -1.)) for n, k in ANTE.items()}
        P0 = [T0['radio'][1] * s, T0['ulna'][1] * s, .5 * (T0['radio'][0] + T0['ulna'][0]) * s]; car = {n: v.mean(0) for n, v, _ in r if n.startswith('carpo')}; e = un(jm - cot); lado = Rl; e = un(ce - meio(p, l, -60.)[0]); e0 = un(.5 * (P0[0] + P0[1]) - P0[2]); l0 = un(P0[0] - P0[1]); l0 = un(l0 - (l0 @ e0) * e0); lado = un(lado - (lado @ e) * e); R1 = np.stack([e, lado, np.cross(e, lado)], 1) @ np.stack([e0, l0, np.cross(e0, l0)], 1).T; base = .5 * (car['carpo-escafoide'] + car['carpo-semilunar']) - e * 8.5 * esc
        pp = .5 * (P0[0] + P0[1]); [r.append((n, (mal(k)[0] - pp) @ R1.T * esc + ce - e * 9. * esc, mal(k)[1])) for n, k in ANTE.items()]
    return r, o, esc


def tendoes_dorso(p, l='L', raio=1.9):
    """tendões extensores: do punho à base da última falange de cada dedo, por cima do osso"""
    from gente import tubo; from scipy.interpolate import CubicSpline
    r, o, esc = pecas(p, l); D = {n: v for n, v, _ in r}; jm = p.junta(f'mao.{l}'); nd = un(np.mean([o[d][1][0] for d in DED[1:4]], 0)); cot = p.junta(f'antebraco.{l}'); e = un(jm - cot); lado = un(D['carpo-escafoide'].mean(0) - D['carpo-piramidal'].mean(0)); q = []
    def alto(v, c, n, r_=5.):                    # topo do osso perto de c
        d = v - c; t = d @ n; k = np.linalg.norm(d - np.outer(t, n), axis=1) < r_; return float(t[k].max()) if k.any() else 5.
    for i, d in enumerate(DED):
        J, N = o[d]; pts = []
        if d == 'polegar': cad = [('mc-polegar', J[0], J[1], N[0]), ('f1-polegar', J[1], J[2], N[1]), ('f2-polegar', J[2], J[3], N[2])]; ini = [jm - e * 46 + lado * 15 + nd * 9, jm - e * 14 + lado * 19 + nd * 9]
        else: b = D['mc-' + d]; a = J[0] + (jm - J[0]) * .66 + lado * (6 - 4.2 * i) * 1.0; cad = [('mc-' + d, a, J[0], nd)] + [(f'f{k + 1}-{d}', J[k], J[k + 1], N[k]) for k in range(3)]; ini = [jm - e * 48 + lado * (4 - 2.6 * i) + nd * 11, jm - e * 16 + lado * (6 - 3.4 * i) + nd * 11.5]
        pts += ini
        for k, (nome, a, b, n) in enumerate(cad):
            for t in ((.25, .6) if k == 0 else (.28, .62) if k < len(cad) - 1 else (.16,)): c = a + (b - a) * t; pts.append(c + n * (alto(D[nome], c, n) + raio * .55))
            if k < len(cad) - 1: n2 = un(n + cad[k + 1][3]); pts.append(b + n2 * (max(alto(D[nome], b - un(b - a) * 2, n2), alto(D[cad[k + 1][0]], b + un(cad[k + 1][2] - b) * 2, n2)) + raio * .5))
        pts = G(pts); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; c = CubicSpline(s / s[-1], pts)(np.linspace(0, 1, 90)); m = np.linspace(0, 1, 90); larg = np.interp(m, [0, .3, .55, .8, 1], [1.5, 1.6, 2.2, 2.1, 1.8]); q.append((f'tendao-{d}', *tubo(c, larg * raio / 1.9, np.full(90, raio * .72), n=90, lados=14)))
    return q
