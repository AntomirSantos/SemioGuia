"""Acabamento das mãos: unhas, pregas dos dedos, linhas da palma e nós dos dedos, pintados por coordenada do corpo em repouso (acompanham qualquer pose)."""
import numpy as np, pintura as P; from pessoa import _palma
DED = ('polegar', 'indicador', 'medio', 'anelar', 'minimo'); _m = {}


def _cb(p): return getattr(p, 'cab0', p.cab)      # juntas no mesmo sistema de p.a0 (a mulher teve os braços aproximados do corpo)
def _cu(p): return getattr(p, 'cau0', p.cau)


def _un(v): return v / (np.linalg.norm(v) + 1e-9)


def quadros(p):
    k = (p.sexo, len(p.a0), id(p.__class__))
    if k in _m: return _m[k]
    r = {}
    for l in 'LR':
        a, n = _palma(p, l); rad = _cb(p)[p.ix[f'indicador1.{l}']] - _cb(p)[p.ix[f'minimo1.{l}']]; rad = _un(rad - (rad @ a) * a - (rad @ n) * n); ds = {}
        for d in DED:
            fr = []
            for i in (1, 2, 3):
                o = p.ix[f'{d}{i}.{l}']; h, t = _cb(p)[o], _cu(p)[o]; e = _un(t - h)
                if d == 'polegar':
                    w3 = p.ix[f'polegar3.{l}']; h3, t3 = _cb(p)[w3], _cu(p)[w3]; e3 = _un(t3 - h3); m = (p.wp * (p.wi == w3)).sum(1) > .6; q = p.a0[m] - h3; u = q @ e3; s = q[(u > 5) & (u < .75 * u.max())]; s = s - (s @ e3)[:, None] * e3; s = s - s.mean(0); V = np.linalg.eigh(s.T @ s)[1][:, 1]; N = V * np.sign(V @ (rad - .15 * n))
                else: N = -n
                N = _un(N - (N @ e) * e); o3 = (p.wp * (p.wi == o)).sum(1) > .6; q = p.a0[o3] - h; fr.append(dict(h=h, e=e, N=N, W=np.cross(e, N), L=float(np.linalg.norm(t - h)), fim=float((q @ e).max()), r=float(np.percentile(np.abs(q @ np.cross(e, N)), 80))))
            ds[d] = fr
        pu = _cb(p)[p.ix[f'mao.{l}']]; ds['palma'] = dict(o=pu, a=a, n=n, rad=rad, L=float((_cb(p)[p.ix[f'medio1.{l}']] - pu) @ a), larg=float(np.linalg.norm(_cb(p)[p.ix[f'indicador1.{l}']] - _cb(p)[p.ix[f'minimo1.{l}']]))); r[l] = ds
    _m[k] = r; return r


def _linha(U, R, pts, esp):
    """distância até uma linha curva (plano da palma, em mm)"""
    from scipy.interpolate import CubicSpline
    pts = np.asarray(pts, float); s = np.linspace(0, 1, len(pts)); c = CubicSpline(s, pts)(np.linspace(0, 1, 40)); d = np.full(U.shape, 99., np.float32); t = np.zeros(U.shape, np.float32)
    for i in range(39):
        a, b = c[i], c[i + 1]; ab = b - a; q = np.clip(((U - a[0]) * ab[0] + (R - a[1]) * ab[1]) / (ab @ ab + 1e-9), 0, 1); e = np.hypot(U - a[0] - q * ab[0], R - a[1] - q * ab[1]); m = e < d; d = np.where(m, e, d); t = np.where(m, (i + q) / 39, t)
    return np.exp(-(d / esp) ** 2) * (.35 + .65 * np.sin(np.pi * np.clip(t, .03, .97)) ** .5)


def detalhes(p, mm=.4, unha=1., forca=1.):
    Q = quadros(p); fem = p.sexo == 'female'
    def f(c, T, A, sk):
        for l in 'LR':
            pm = Q[l]['palma']; d0 = A - pm['o'].astype(np.float32); U0 = d0 @ pm['a'].astype(np.float32); m = sk & (np.abs(d0).max(-1) < 230) & (U0 > -40)
            if m.sum() < 60: continue
            ys, xs = np.nonzero(m); B = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)); a = A[B].astype(np.float32); s = m[B]; C = c[B].copy(); esc = np.zeros(s.shape, np.float32); fino = max(.42, .85 * mm)
            U = (a - pm['o']) @ pm['a']; R = (a - pm['o']) @ pm['rad']; V = (a - pm['o']) @ pm['n']; Lp, W = pm['L'], pm['larg'] / 2 + 8; cen = float((.5 * (_cb(p)[p.ix[f'indicador1.{l}']] + _cb(p)[p.ix[f'minimo1.{l}']]) - pm['o']) @ pm['rad'])
            # palma
            nd = V > np.interp(U, [0, Lp], [0, float((_cb(p)[p.ix[f'medio1.{l}']] - pm['o']) @ pm['n'])]); pal = s & nd & (U < Lp * 1.12) & (U > -30)
            if pal.any():
                g = lambda q: [(u_ * Lp, cen + r_ * W) for u_, r_ in q]; li = np.maximum.reduce([_linha(U, R, g(q), e_) for q, e_ in ((((.74, -.98), (.80, -.45), (.90, .05), (1.02, .36)), fino * 1.25), (((.80, .92), (.76, .45), (.66, -.10), (.50, -.62)), fino * 1.2), (((.80, .92), (.70, .52), (.44, .22), (.10, .16)), fino * 1.3), (((-.02, -.72), (-.045, 0), (-.02, .66)), fino), (((-.10, -.66), (-.125, 0), (-.10, .62)), fino * .9))]); esc = np.maximum(esc, li * pal * .40)
            tinta = np.zeros(s.shape, np.float32)
            for d in DED:
                fr = Q[l][d]
                for i in (0, 1, 2):
                    q = fr[i]; u, v, w = ((a - q['h']) @ q[k_] for k_ in ('e', 'N', 'W')); k_ = q['r'] / 6.6; perto = s & (np.abs(w) < 13.5 * k_) & (np.abs(v) < 17 * k_)
                    if i and d != 'polegar' or (d == 'polegar' and i == 2):      # pregas nas juntas: atrás três riscos, na frente um ou dois
                        tr = perto & (v > 0) & (np.abs(u) < 7); 
                        for off, fo in ((-2.4, .6), (-.2, 1.), (2.1, .7)): esc = np.maximum(esc, np.exp(-((u - off - .035 * w * w * np.sign(off + .1)) / fino) ** 2) * P.sobe(5.6 * k_ - np.abs(w), 0, 2.) * tr * .40 * fo)
                        fe = perto * P.sobe(-v / k_, 1., 4.5) * (np.abs(u) < 7); esc = np.maximum(esc, np.exp(-((u + .4) / (fino * 1.15)) ** 2) * P.sobe(7.5 * k_ - np.abs(w), 0, 2.) * fe * .50); esc = np.maximum(esc, np.exp(-((u - 1.9) / fino) ** 2) * P.sobe(6.5 * k_ - np.abs(w), 0, 2.) * fe * .28) if i == 1 else esc
                        tinta = np.maximum(tinta, np.exp(-(u / 6.5) ** 2) * tr * .30)
                    if i == 0 and d != 'polegar': fe = perto * P.sobe(-v / k_, 2.5, 6.); esc = np.maximum(esc, np.exp(-((u - .50 * q['L']) / (fino * 1.15)) ** 2) * P.sobe(8.2 * k_ - np.abs(w), 0, 2.) * fe * .46); tinta = np.maximum(tinta, np.exp(-(((u + 2) / 8) ** 2 + (w / 8) ** 2)) * (v > 0) * s * .26)
                    if i == 2:
                        tinta = np.maximum(tinta, P.sobe(u, q['fim'] - 15, q['fim'] - 3) * perto * (v < 2) * .38); hl, hw = (6.6 if not fem else 7.0) * k_, (5.5 if not fem else 5.0) * k_; uc = q['fim'] - hl - 1.6 * k_ + (1.2 if fem else 0); e = np.abs(w / hw) ** 2.8 + np.abs((u - uc) / hl) ** np.where(u < uc, 2.6, 3.4); on = perto & (v > .4)
                        if not on.any(): continue
                        dq = max(.10, .55 * mm / hw); n_ = (P.sobe(1 + dq - e, 0, 2 * dq) * on * unha)[..., None]; base = C * .42 + P.hexa('#F7D3C4') * .58; lv = (P.sobe(uc - hl * .52 - u + .02 * w * w, -.8, .8) * .45)[..., None]; base = base * (1 - lv) + P.hexa('#FBEBE2') * lv; bl = (P.sobe(u - uc - hl * (.70 if fem else .78) + .03 * w * w, -.5, .5) * .75)[..., None]; base = base * (1 - bl) + P.hexa('#FDF6EC') * bl; br = (np.exp(-((w + hw * .32) / (hw * .20)) ** 2) * P.sobe(u, uc - hl * .7, uc - hl * .2) * P.sobe(uc + hl * .75 - u, 0, hl * .4) * .40)[..., None]; base = base * (1 - br) + br; C = C * (1 - n_) + base * n_
                        an = np.exp(-((e - 1) / (dq * 1.1 + .10)) ** 2) * on * (.72 - .30 * P.sobe(u, uc + hl * .3, uc + hl)) * unha; esc = np.maximum(esc * (1 - n_[..., 0]), an * .70)
            C = C * (1 - (tinta * forca)[..., None] * np.array([.02, .20, .20], np.float32)); C = C * (1 - (esc * forca)[..., None] * (1 - P.hexa('#7C4A35'))); r = c.copy(); r[B] = C; c = r
        return c.astype(np.float32)
    return f


def pontas(p, cor='#7F8DB8', forca=.7, alcance=26., so_unha=False, nome=None):
    """tinge a ponta dos dedos (ou só as unhas): cianose, palidez, embolia. nome: só um dedo, ex. 'minimo'"""
    Q = quadros(p); fem = p.sexo == 'female'; K = P.hexa(cor)
    def f(c, T, A, sk):
        g = np.zeros(sk.shape, np.float32)
        for l in 'LR':
            for d in DED:
                if nome and d != nome: continue
                q = Q[l][d][2]; a = A - q['h'].astype(np.float32); u, v, w = (a @ q[k].astype(np.float32) for k in ('e', 'N', 'W')); k_ = q['r'] / 6.6; m = sk & (np.abs(w) < 13.5 * k_) & (np.abs(v) < 17 * k_)
                if not m.any(): continue
                if so_unha: hl, hw = (6.6 if not fem else 7.0) * k_, (5.5 if not fem else 5.0) * k_; uc = q['fim'] - hl - 1.6 * k_ + (1.2 if fem else 0); e = np.abs(w / hw) ** 2.8 + np.abs((u - uc) / hl) ** np.where(u < uc, 2.6, 3.4); z = P.sobe(1.05 - e, 0, .15) * (v > .4) * P.sobe(uc + hl * .92 - u, 0, hl * .16)
                else: z = P.sobe(u, q['fim'] - alcance, q['fim'] - alcance * .25)
                g = np.maximum(g, z * m)
        return (c * (1 - (forca * g)[..., None] * (1 - K))).astype(np.float32)
    return f


def soma(*fs):
    fs = [f for f in fs if f is not None]
    if not fs: return None
    def g(c, T, A, sk):
        for f in fs: c = f(c, T, A, sk)
        return c
    return g
