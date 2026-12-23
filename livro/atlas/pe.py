"""Pé em close: ossos do tornozelo, tendão de Aquiles, arco (normal, plano, cavo), unhas, tendões, veias e feridas.
Tudo em coordenadas do corpo em repouso (acompanha qualquer pose). Medidas do pé direito em mm; o esquerdo é o espelho."""
import numpy as np, cv2, pintura as P
G = np.array
PES = {'male': dict(eixo=-176., lat=(64., 70.), med=(42., 86.), aq=94., calc=(-172., 88.), bola=(-200., -76.), lado=(-262., -30.), arco=9., nav=(8., 30.), dorso=(-10., 62.),
                    unhas=(((-221., -120.5), 12., 8.4, 7.6), ((-243.5, -113.), 14., 5.2, 4.8), ((-257., -100.), 14., 4.9, 4.4), ((-266., -85.), 12., 4.5, 4.0), ((-272.5, -69.), 10., 4.0, 3.5))),
       'female': dict(eixo=-124., lat=(44., 66.), med=(24., 82.), aq=76., calc=(-122., 70.), bola=(-120., -88.), lado=(-190., -45.), arco=8., nav=(-10., 30.), dorso=(-28., 60.),
                      unhas=(((-141., -132.5), 10., 7.6, 7.2), ((-164., -127.5), 14., 4.7, 4.5), ((-177.5, -116.), 13., 4.4, 4.0), ((-187.5, -103.), 11., 4.0, 3.6), ((-195.5, -92.), 9., 3.6, 3.2)))}


def _g(a, b, ca, cb, ra, rb): return np.exp(-(((a - ca) / ra) ** 2 + ((b - cb) / rb) ** 2))


def esculpe(p, lados='LR', arco=0., osso=1.):
    """arco: 0 = como está (normal), -1 = plano, 1 = cavo. osso: força dos ossos do tornozelo"""
    k = PES[p.sexo]; v = p.v0.astype(np.float64).copy(); a = p.a0
    for l in lados:
        s = 1. if l == 'R' else -1.; X, Y, Z = a[:, 0] * s, a[:, 1], a[:, 2]; m = (X < -40) & (Z < 330); dx, dy, dz = np.zeros(len(a)), np.zeros(len(a)), np.zeros(len(a)); fora = P.sobe(k['eixo'] - 10 - X, 0, 14); dentro = P.sobe(X - k['eixo'] - 8, 0, 14)
        dx -= osso * 6.8 * _g(Y, Z, k['lat'][0], k['lat'][1], 12.5, 17.) * fora; dx += osso * 4.6 * _g(Y, Z, k['lat'][0] + 21, k['lat'][1] + 14, 8.5, 26) * fora; dx += osso * 1.6 * _g(Y, Z, k['lat'][0] - 24, k['lat'][1] - 10, 12, 12) * fora
        dx += osso * 6.6 * _g(Y, Z, k['med'][0], k['med'][1], 14., 16.) * dentro; dx -= osso * 4.2 * _g(Y, Z, k['med'][0] + 27, k['med'][1] + 8, 10, 26) * dentro; dx -= osso * 1.6 * _g(Y, Z, k['med'][0] - 4, k['med'][1] - 26, 18, 9) * dentro
        w = P.sobe(Y - k['aq'], -26, -6) * P.sobe(Z, 46, 74) * (1 - P.sobe(Z, 175, 260)); dx -= osso * .26 * (X - k['eixo']) * w
        # arco de dentro
        c, b, la = G(k['calc']), G(k['bola']), G(k['lado']); d = b - c; L = np.linalg.norm(d); d /= L; t = ((X - c[0]) * d[0] + (Y - c[1]) * d[1]) / L; n_ = G([-d[1], d[0]]); n_ = n_ * np.sign(n_[0]); q = (X - c[0]) * n_[0] + (Y - c[1]) * n_[1]; borda = P.sobe(q, -46, 16); arc = np.sin(np.pi * np.clip((t - .10) / .82, 0, 1)) ** 1.25; baixo = np.exp(-(np.clip(Z, 0, None) / 30.) ** 2)
        if arco >= 0: dz += (k['arco'] + 19. * arco) * arc * borda * baixo * (1 - .0 * Z); dz += 9. * arco * arc * P.sobe(Z, 24, 60) * (1 - P.sobe(Z, 78, 112))
        else: dz += (k['arco'] * (1 + arco) + 8.5 * arco) * arc * borda * np.exp(-(np.clip(Z, 0, None) / 16.) ** 2); dx += -arco * 6.5 * _g(Y, Z, k['nav'][0] + 6, k['nav'][1] - 8, 26, 15) * dentro; dz += arco * 5. * arc * P.sobe(Z, 24, 60) * (1 - P.sobe(Z, 78, 112))
        v[:, 0] += np.where(m, dx * s, 0); v[:, 1] += np.where(m, dy, 0); v[:, 2] = np.where(m, np.maximum(v[:, 2] + dz, .0), v[:, 2])
    p.v0 = v.astype(np.float32); return p


def _reta(X, Y, pts):
    """distância no plano a uma linha quebrada suave, e a posição (0 a 1)"""
    from scipy.interpolate import CubicSpline
    q = G(pts, float); s = np.linspace(0, 1, len(q)); c = CubicSpline(s, q)(np.linspace(0, 1, 30)); d = np.full(X.shape, 99., np.float32); t = np.zeros(X.shape, np.float32)
    for i in range(29): a, b = c[i], c[i + 1]; ab = b - a; u = np.clip(((X - a[0]) * ab[0] + (Y - a[1]) * ab[1]) / (ab @ ab + 1e-9), 0, 1); e = np.hypot(X - a[0] - u * ab[0], Y - a[1] - u * ab[1]); m = e < d; d = np.where(m, e, d); t = np.where(m, (i + u) / 29, t)
    return d, t


def detalhes(p, mm=.35, unha=1., veia=1., tendao=1., cor_unha='#F6D6C8'):
    """unhas, pregas dos dedos, tendões do dorso e veias finas"""
    k = PES[p.sexo]; top = {}
    for i, ((x, y), *_) in enumerate(k['unhas']): m = np.hypot(p.a0[:, 0] - x, p.a0[:, 1] - y) < 4.5; m &= p.a0[:, 2] < 60; top[i] = float(p.a0[m][:, 2].max()) if m.any() else 18.
    def f(c, T, A, sk):
        C = c.copy(); fino = max(.45, .9 * mm)
        for s in (1., -1.):
            X, Y, Z = A[..., 0] * s, A[..., 1], A[..., 2]; m = sk & (X < -40) & (Z < 170)
            if m.sum() < 80: continue
            esc = np.zeros(X.shape, np.float32); alto = m & (Z > 9); aa = np.radians(12); dorso = P.sobe(Z, 14, 22) * m
            bx, by = k['dorso']; o = (k['eixo'] - 2, by - 60 + 74)
            for i, ((x, y), g_, hw, hl) in enumerate(k['unhas']):
                g = np.radians(g_); e = G([-np.sin(g), -np.cos(g)]); w = (X - x) * e[1] * -1 + (Y - y) * e[0]; u = (X - x) * e[0] + (Y - y) * e[1]; q = np.abs(w / hw) ** 2.7 + np.abs(u / hl) ** np.where(u < 0, 2.5, 3.6); on = alto & (np.hypot(u, w) < 26) & (Z > top[i] - 8.5 - .5 * hw); dq = max(.12, .6 * mm / hw)
                verm = np.exp(-((np.clip(q, 0, None) - 1.4) / 1.3) ** 2) * on * .10; C = C * (1 - verm[..., None] * (1 - P.hexa('#E58E7E'))); n = (P.sobe(1 + dq - q, 0, 2 * dq) * on * unha)[..., None]; base = C * .35 + P.hexa(cor_unha) * .65; lua = (P.sobe(-hl * .45 - u + .02 * w * w, -.8, .8) * .5)[..., None]; base = base * (1 - lua) + P.hexa('#FBECE4') * lua; bl = (P.sobe(u - hl * .74 + .015 * w * w, -.4, .4) * .8)[..., None]; base = base * (1 - bl) + P.hexa('#FDF7EE') * bl; br = (np.exp(-((w + hw * .3) / (hw * .2)) ** 2) * P.sobe(u, -hl * .6, 0) * P.sobe(hl * .7 - u, 0, hl * .3) * .42)[..., None]; base = base * (1 - br) + br; C = C * (1 - n) + base * n
                esc = np.maximum(esc * (1 - n[..., 0]), np.exp(-((q - 1) / (dq * 1.2 + .10)) ** 2) * on * (.74 - .34 * P.sobe(u, hl * .2, hl)) * unha)
                for off, fo in ((-hl - 7.5, .30), (-hl - 9.4, .22)): esc = np.maximum(esc, np.exp(-((u - off) / fino) ** 2) * P.sobe(hw * .85 - np.abs(w), 0, 2) * on * fo)
                if tendao: d, t = _reta(X, Y, [o, (o[0] * .45 + (x - e[0] * 40) * .55, o[1] * .45 + (y - e[1] * 46) * .55), (x - e[0] * 24, y - e[1] * 24)]); r = tendao * dorso * (1 - P.sobe(Z, 58, 84)) * P.sobe(t, .03, .3) * (1 - P.sobe(t, .72, .98)) * (1. if i < 4 else .6); C = C * (1 + .055 * (np.exp(-((d) / 1.7) ** 2) * r)[..., None]) * (1 - .060 * (np.exp(-((d - 3.6) / 1.7) ** 2) * r)[..., None])
            if veia:
                for pts in ([(k['bola'][0] - 20, -58), (k['bola'][0] - 26, -30), (k['bola'][0] - 14, 0), (k['eixo'] + 14, 22)], [(k['lado'][0] + 14, -36), (k['lado'][0] + 26, -10), (k['eixo'] - 26, 10)] ): d, t = _reta(X, Y, pts); C = C * (1 - (.15 * veia * np.exp(-(d / 1.6) ** 2) * dorso * (1 - P.sobe(Z, 60, 88)) * np.sin(np.pi * np.clip(t, .02, .98)) ** .5)[..., None] * (1 - P.hexa('#6F8FA8')))
            C = C * (1 - esc[..., None] * (1 - P.hexa('#7C4A35')))
            fora, dentro = P.sobe(k['eixo'] - 6 - X, 0, 12), P.sobe(X - k['eixo'] - 4, 0, 12); hh = (8. * _g(Y, Z, k['lat'][0], k['lat'][1], 11., 15.) - 4.5 * _g(Y, Z, k['lat'][0] + 21, k['lat'][1] + 12, 8, 26)) * fora + (8. * _g(Y, Z, k['med'][0], k['med'][1], 12., 14.) - 4. * _g(Y, Z, k['med'][0] + 26, k['med'][1] + 8, 9, 26)) * dentro; C = np.where(m[..., None], _relevo(C, hh * m / mm, .40), C)
        return np.clip(C, 0, 1).astype(np.float32)
    return f


# ------------------------------------------------------------ joelho e fita
def _pat(p, l):
    """centro da patela e da tuberosidade da tíbia (repouso) e linha da canela"""
    j = p.cab[p.ix[f'perna.{l}']]; return j[0], j[2] + 14, j[2] - 42, j[1]


def joelho(p, lados='LR', forca=1.):
    """patela, tendão, tuberosidade e covas ao lado: só relevo suave, em repouso"""
    v = p.v0.astype(np.float64).copy(); a = p.a0
    for l in lados:
        x0, zp, zt, y0 = _pat(p, l); X, Z = a[:, 0] - x0, a[:, 2]; m = (a[:, 1] < y0 - 5) & (np.abs(X) < 70) & (np.abs(Z - zp) < 120)
        d = 4.6 * np.exp(-((X / 23) ** 2 + ((Z - zp) / 27) ** 2) ** 1.6) + 4.6 * np.exp(-((X / 12) ** 2 + ((Z - zt) / 14) ** 2)) - 3.2 * (np.exp(-(((X - 27) / 11) ** 2 + ((Z - zp + 22) / 17) ** 2)) + np.exp(-(((X + 27) / 11) ** 2 + ((Z - zp + 22) / 17) ** 2))); v[:, 1] -= np.where(m, forca * d, 0)
    p.v0 = v.astype(np.float32); return p


def relevo_joelho(p, mm=.6, lados='LR', forca=.27):
    """sombra pintada da patela, do tendão, da tuberosidade e da borda da canela"""
    def f(C, T, A, sk):
        for l in lados:
            x0, zp, zt, y0 = _pat(p, l); X, Z = A[..., 0] - x0, A[..., 2]; m = sk & (A[..., 1] < y0 - 5) & (np.abs(X) < 80) & (np.abs(Z - zp) < 420)
            if not m.any(): continue
            tj = p.cab[p.ix[f'pe.{l}']]; t = np.clip((zt - Z) / (zt - tj[2]), 0, 1); xc = (tj[0] - x0) * t + (9 if l == 'R' else -9) * t; r = np.sqrt((X / 24) ** 2 + ((Z - zp) / 29) ** 2)
            h = 9. * (1 - P.sobe(r, .35, 1.45)) + 4. * np.exp(-(X / 9) ** 2) * P.sobe(Z, zt - 6, zt + 10) * (1 - P.sobe(Z, zp - 30, zp - 12)) + 6. * np.exp(-((X / 11) ** 2 + ((Z - zt) / 13) ** 2)) + 3.2 * np.exp(-((X - xc) / 9) ** 2) * P.sobe(t, .02, .12) * (1 - P.sobe(t, .72, .95))
            C = np.where(m[..., None], _relevo(C, P.borra(np.where(m, h, 0).astype(np.float32), 2.2 / mm) / mm, forca), C)
        return np.clip(C, 0, 1).astype(np.float32)
    return f


def corte_membro(p, osso, z, meia=6., n=181, folga=1.6):
    """anel de pele do membro na altura z (repouso): centro, ângulos, raios e comprimento acumulado"""
    from scipy.ndimage import gaussian_filter1d as gf
    l = osso[-1]; a = p.a0; lado = (a[:, 0] > 5) if l == 'L' else (a[:, 0] < -5); i = [p.ix[o] for o in p.ossos if o.split('.')[0] in ('coxa', 'perna', 'pe') and o.endswith(l)]; w = sum((p.wp * (p.wi == j)).sum(1) for j in i); m = lado & (np.abs(a[:, 2] - z) < meia) & (w > .5); q = p.v0[m]; c = .5 * (q.min(0) + q.max(0)); th = np.arctan2(q[:, 0] - c[0], -(q[:, 1] - c[1])); r = np.hypot(q[:, 0] - c[0], q[:, 1] - c[1]); t = np.linspace(-np.pi, np.pi, n); R = np.array([np.percentile(r[np.abs((th - b + np.pi) % (2 * np.pi) - np.pi) < .12], 85) for b in t]); R = gf(R, 3, mode='wrap') + folga; s = np.r_[0, np.cumsum(np.hypot(np.diff(R * np.sin(t)), np.diff(R * np.cos(t))))]; return c, t, R, s


def fita(p, osso, z, meia=7., folga=1.6, cauda=0., sobe=0.):
    """fita métrica em volta do membro. cauda: quanto sobra solto para fora, a partir da frente (+ = esquerda do paciente). Devolve peças e a tinta das marcas"""
    c, t, R, s = corte_membro(p, osso, z, folga=folga); n = len(t); i = p.ix[osso]; A_, b_ = p._fk(); leva = lambda V: (V @ A_[i].T + b_[i]).astype(np.float32); an = lambda th, r: np.stack([c[0] + r * np.sin(th), c[1] - r * np.cos(th)], -1); k = n // 2
    V = np.concatenate([np.c_[an(t, R), np.full(n, z + h)] for h in (meia, -meia)]); F = np.concatenate([[[j, j + n, j + 1], [j + 1, j + n, j + n + 1]] for j in range(n - 1)]); at = np.concatenate([np.c_[s, np.full(n, 0.), np.full(n, h)] for h in (meia, -meia)]).astype(np.float32); pec = [('fita', leva(V), F, at)]
    if cauda:
        sg = np.sign(cauda); g = np.linspace(0, .55, 14); B = an(sg * g, np.interp(sg * g, t, R) + .9 + 2.5 * g); d = B[-1] - B[-2]; d /= np.linalg.norm(d); d = np.array([d[0], min(d[1], .06)]); d /= np.linalg.norm(d); L = abs(cauda); e = np.linspace(0, 1, 16)[1:, None]; dz = np.r_[np.zeros(14), sobe * np.linspace(0, 1, 15) ** 1.6]; B = np.r_[B, B[-1] + d * L * e + np.array([0., -1.]) * 7 * np.sin(np.pi * e)]; m_ = len(B); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(B, axis=0), axis=1))]; V = np.concatenate([np.c_[B, z + h + dz] for h in (meia, -meia)]); F = np.concatenate([[[j, j + m_, j + 1], [j + 1, j + m_, j + m_ + 1]] for j in range(m_ - 1)]); pec.append(('fita2', leva(V), F, np.concatenate([np.c_[u, np.full(m_, 1.), np.full(m_, h)] for h in (meia, -meia)]).astype(np.float32))); ponta = leva(np.r_[B[-1], z + dz[-1]][None])[0]
    else: ponta = None
    def marcas(mm):
        def f(C, T, A):
            u, h = A[..., 0], A[..., 2]; d = np.abs((u + 5) % 10 - 5); g = np.abs((u + 25) % 50 - 25); fino = max(.45, .62 * mm); k = np.maximum(np.exp(-(d / fino) ** 2) * (h > meia * .15) * .62, np.exp(-(g / (fino * 1.25)) ** 2) * (h > -meia * .45) * .9); return (C * (1 - np.nan_to_num(k)[..., None] * (1 - P.hexa('#3B2C08')))).astype(np.float32)
        return f
    return pec, marcas, float(s[-1]), ponta


# ------------------------------------------------------------ feridas
def _campo(A, c, n, r, sem, torto=.20):
    """distância normalizada (1 = borda) a uma ferida de contorno irregular; c, n no repouso"""
    n = G(n, float); n /= np.linalg.norm(n); a = np.cross(n, [0, 0, 1.]); a = a / np.linalg.norm(a) if np.linalg.norm(a) > .1 else G([1., 0, 0]); b = np.cross(n, a); d = A - G(c, np.float32); u, v, w = d @ a.astype(np.float32), d @ b.astype(np.float32), d @ n.astype(np.float32); rr = r if np.ndim(r) else (r, r); th = np.arctan2(v / rr[1], u / rr[0]); R = 1 + torto * (.55 * np.sin(2 * th + sem) + .6 * np.sin(3 * th + 1.7 * sem) + .35 * np.sin(5 * th + 2.3 * sem) + .25 * np.sin(8 * th + .7 * sem)); return np.sqrt((u / rr[0]) ** 2 + (v / rr[1]) ** 2 + (np.maximum(np.abs(w) - 9, 0) / (.5 * min(rr))) ** 2) / R, u, v


def _relevo(c, h, forca):
    """luz de cima e da esquerda sobre uma altura pintada na tela"""
    gy, gx = np.gradient(P.borra(h.astype(np.float32), 1.)); t = np.clip(forca * (gx * .50 + gy * .85), -.55, .55)[..., None]; e = np.minimum(t, 0); return c * (1 + e * G([.80, 1.05, 1.12], np.float32)) + (1 - c) * np.maximum(t, 0) * .62


def ferida(c, n, r, tipo='arterial', sem=1., mm=.35):
    """arterial: funda, borda reta, fundo escuro e pálido em volta. venosa: rasa, borda irregular, fundo vermelho úmido"""
    def f(C, T, A, sk):
        q, u, v = _campo(A, c, n, r, sem, .13 if tipo == 'arterial' else .30); m = sk & (q < 3.2)
        if not m.any(): return C
        g = P.ruido(*q.shape, 5.5 / mm, 3, int(sem * 7)) ; g2 = P.ruido(*q.shape, 1.8 / mm, 2, int(sem * 11)); px = mm / (r if not np.ndim(r) else min(r)); bo = max(.05, 1.6 * px); den = (P.sobe(1 - q, -bo, bo) * m)[..., None]
        if tipo == 'arterial':
            hal = (np.exp(-((q - 1.18) / .22) ** 2) * m * .52)[..., None]; C = C * (1 - hal * (1 - P.hexa('#C9655C'))); pal = (np.exp(-((q - 1.75) / .45) ** 2) * m * .30)[..., None]; C = C * (1 - pal) + pal * P.hexa('#F6E9DC') * C.max(-1, keepdims=True)
            esc = P.sobe(g + .55 * (1 - q), .52, .78)[..., None]; fundo = P.hexa('#B9786A') * (1 - esc) + P.hexa('#2E211F') * esc; am = (P.sobe(g2, .60, .78) * .55)[..., None] * (1 - esc); fundo = fundo * (1 - am) + P.hexa('#D9C089') * am; fundo = fundo * (.86 + .28 * g2[..., None]); C = C * (1 - den) + fundo * den; C = _relevo(C, np.where(m, np.clip(q, 0, 1.12) ** 4 * 3.2, 3.2 * 1.12 ** 4) / max(mm, .1) * .36, 1.2); bd = (np.exp(-((q - 1) / (bo * 1.15)) ** 2) * m * .72)[..., None]; return np.clip(C * (1 - bd * (1 - P.hexa('#5A2A24'))), 0, 1).astype(np.float32)
        g3 = P.ruido(*q.shape, 9. / mm, 2, int(sem * 17)); a_ = P.sobe(g, .38, .72)[..., None]; fundo = P.hexa('#B8433D') * (1 - a_) + P.hexa('#D9705F') * a_; fb = (P.sobe(g3 + .22 * g2, .66, .90) * .60)[..., None]; fundo = fundo * (1 - fb) + P.hexa('#EACF98') * fb; gr = P.ruido(*q.shape, 1.5 / mm, 2, 5)[..., None]; fundo = fundo * (.92 + .16 * gr); ros = (np.exp(-((q - .99) / .10) ** 2) * m * .45)[..., None]; hal = (np.exp(-((q - 1.16) / .20) ** 2) * m * .34)[..., None]; C = C * (1 - hal * (1 - P.hexa('#B4574C')))
        C = C * (1 - den) + fundo * den; C = C * (1 - ros) + ros * P.hexa('#EBA79A'); C = _relevo(C, np.where(m, np.clip(q, 0, 1.05) ** 4 * 1.6, 1.6 * 1.05 ** 4) / max(mm, .1) * .36, 1.); bd = (np.exp(-((q - 1.03) / (bo * 1.3)) ** 2) * m * .40)[..., None]; C = C * (1 - bd * (1 - P.hexa('#8F3B32'))); br = (den[..., 0] * P.sobe(gr[..., 0] + .3 * g, .80, .98) * .45)[..., None]; return np.clip(C + (1 - C) * br, 0, 1).astype(np.float32)
    return f


def tinge(cor, forca, onde):
    """muda a cor da pele numa região: onde(A) devolve 0 a 1"""
    return lambda C, T, A, sk: (C * (1 - (forca * onde(A) * sk)[..., None] * (1 - P.hexa(cor)))).astype(np.float32)


def marmore(cor, forca, onde, passo=17., larg=.20, sem=3, giro=1.):
    """livedo: rede arroxeada, em malha irregular"""
    from scipy.spatial import cKDTree
    def f(C, T, A, sk):
        w = onde(A) * sk; m = w > .02
        if not m.any(): return C
        q = A[m]; lo, hi = q.min(0) - 20, q.max(0) + 20; r = np.random.default_rng(sem); n = int(np.prod(np.ceil((hi - lo) / passo))) + 8; s = lo + r.random((min(n, 60000), 3)) * (hi - lo); d, _ = cKDTree(s).query(q + 1.6 * np.sin(q[:, [1, 2, 0]] / 6.), k=2); e = (d[:, 1] - d[:, 0]) / passo; rede = np.exp(-(e / larg) ** 2); X = np.zeros(m.shape, np.float32); X[m] = rede; X = X * (.65 + .7 * P.ruido(*m.shape, 40, 2, sem)); return (C * (1 - (forca * np.clip(X, 0, 1) * w)[..., None] * (1 - P.hexa(cor)))).astype(np.float32)
    return f


def junta(*fs):
    def g(c, T, A, sk):
        for f in fs: c = f(c, T, A, sk) if f is not None else c
        return c
    return g


def de_pe_reto(p):
    """em pé com a planta inteira no chão, como no corpo em repouso"""
    for l, s in (('L', 1), ('R', -1)):
        for o in (f'pe.{l}', f'artelhos.{l}'): p.R.pop(o, None)
    p.T = None; return p


def anel(n, d0, cor, zmax, esp=1.2, passo=11.):
    """linha tracejada em volta do membro, no plano n·x = d0 (repouso), com traços do mesmo comprimento"""
    n = G(n, float); n /= np.linalg.norm(n); a = np.cross(n, [1., 0, 0]); a /= np.linalg.norm(a); b = np.cross(n, a)
    def f(C, T, A, sk):
        d = (A @ n.astype(np.float32)) - d0; m = sk & (A[..., 2] < zmax); c = A[m & (np.abs(d) < 1.5)]
        if len(c) < 20: return C
        c0 = c.mean(0); u = (A - c0) @ a.astype(np.float32); w = (A - c0) @ b.astype(np.float32); th = np.arctan2(w, u); tc = np.arctan2((c - c0) @ b, (c - c0) @ a); g = np.linspace(-np.pi, np.pi, 121); r = np.hypot((c - c0) @ a, (c - c0) @ b); k = np.digitize(tc, g) - 1; R = np.array([np.median(r[k == i]) if (k == i).sum() > 2 else np.nan for i in range(120)]); ok = np.isfinite(R); gm = .5 * (g[1:] + g[:-1]); R = np.interp(gm, gm[ok], R[ok]); x, y = R * np.cos(gm), R * np.sin(gm); s_ = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]; L = np.interp(th, gm, s_); on = 1 - P.sobe(np.abs((L % passo) / passo - .5) * 2, .56, .66); return (C * (1 - (np.exp(-(d / esp) ** 4) * on * m)[..., None] * (1 - P.hexa(cor)))).astype(np.float32)
    return f


# ------------------------------------------------------------ ossos da perna dentro da pele
OSSOS_L = {'femur': 'FJ3259', 'patela': 'FJ3275', 'tibia': 'FJ3282', 'fibula': 'FJ3260', 'talus': 'FJ3280', 'calcaneo': 'FJ3256'}


def ossos(p, l, nomes=('femur', 'patela', 'tibia', 'fibula'), fino=1.):
    """ossos do BodyParts3D levados para a perna do personagem (o lado direito é o espelho do esquerdo)"""
    import cena; from arterias import OSSO, cadeia, giro_perna
    M = giro_perna(p, l); s = 1 if l == 'L' else -1; A = [G(OSSO[k], float) * (s, 1, 1) for k in ('quadril', 'joelho', 'tornozelo', 'ponta')]; B = [p.junta(f'coxa.{l}'), p.junta(f'perna.{l}'), p.junta(f'pe.{l}'), p.junta(f'artelhos.{l}', True)]; r = []
    for n in nomes: v, f = cena.malha(OSSOS_L[n]); v = v.astype(float) * (s, 1, 1) + (0, 0, 13. if n == 'patela' else 0.); r.append((n, cadeia(v, A, B, M), f if s > 0 else f[:, ::-1]))
    return r


def por_dentro(S, pecas, cor='osso', alfa=.45, onde=None, linha=.8, hachura=.14, livre=None):
    """peças vistas em transparência através da pele"""
    import cena
    c = cena.Camada(); [c.junta(n, v, f, 0) for n, v, f in pecas]; c.fecha(); Z, N, I = cena.mapas(S.vi, c); a = (I >= 0).astype(np.float32) * alfa
    if livre is not None: a = a * P.borra(livre.astype(np.float32), 1.2)
    if onde is not None: a = a * onde
    cena.pinta(S.F, S.vi, Z, N, I, c.nomes, cor if callable(cor) else (lambda n: cor), alfa=a.astype(np.float32), hachura=hachura, linha=linha); return I >= 0


def livre_de(S, i=0):
    """onde a pessoa i está na frente de tudo, e as coordenadas de repouso dela em cada ponto da tela"""
    from raios import Vista
    u = Vista(*S.cfg, S.W, S.H); Z = u.raios(S.cam[i]['cam'])[0]; return np.isfinite(Z) & (np.nan_to_num(Z, nan=-1e9) > np.nan_to_num(S.Z, nan=-1e9) - .8), u.A


def dedo_em(d, l, alvo, eixo, palma, antebraco, dedo='indicador', aponta=None, polegar=(18, 20, 16, 0), folga=(0, 0, 0), pip=3., dip=2.):
    """mão do examinador com um dedo só estendido, com a ponta em 'alvo'"""
    from pessoa import membro, mao, dedos
    membro(d, l, braco=(0, .2, -1), antebraco=antebraco); mao(d, l, eixo, palma); q = {'indicador': (10, 12, 6), 'medio': (52, 66, 30), 'anelar': (60, 74, 34), 'minimo': (64, 78, 36)}; dedos(d, l, q, polegar, abre=1); from elenco import aponta_dedo; aponta_dedo(d, l, dedo, eixo if aponta is None else aponta, pip, dip); d.base = (d.base[0], np.zeros(3)); d.T = None; d.base = (d.base[0], G(alvo, float) + G(folga, float) - d.junta(f'{dedo}3.{l}', True)); d.T = None; return d


def na_pele(p, x, z, osso=None, y=1):
    """vértice da pele na frente (ou atrás, y=-1) do membro, dado em x e z de repouso, já na pose"""
    a = p.a0; m = np.hypot(a[:, 0] - x, a[:, 2] - z) < 14; i = np.nonzero(m)[0]; v = p.pele()[0]; k = i[np.argsort(y * a[i, 1])[:max(3, len(i) // 5)]]; j = k[np.argsort(np.hypot(a[k, 0] - x, a[k, 2] - z))[:3]]; return v[j].mean(0).astype(float)


def ossos_pose(p, l, nomes=('femur', 'patela', 'tibia', 'fibula'), gaveta=0.):
    """ossos inteiros (sem entortar na junta) para o joelho dobrado. gaveta: quanto a tíbia vem para a frente, em mm"""
    import cena; from arterias import OSSO, cadeia; from scipy.spatial.transform import Rotation as Ro, Slerp
    s = 1 if l == 'L' else -1; A = [G(OSSO[k], float) * (s, 1, 1) for k in ('quadril', 'joelho', 'tornozelo', 'ponta')]; B = [p.cab[p.ix[f'{o}.{l}']] for o in ('coxa', 'perna', 'pe')] + [p.cau[p.ix[f'artelhos.{l}']]]; M, t = p._fk(); ic, ip = p.ix[f'coxa.{l}'], p.ix[f'perna.{l}']; J = p.junta(f'perna.{l}'); j0 = p.cab[ip]; r = []
    meio = Slerp([0, 1], Ro.from_matrix(np.stack([M[ic], M[ip]])))(.55).as_matrix(); frente = M[ip] @ G([0, -1., 0])
    for n in nomes:
        v, f = cena.malha(OSSOS_L[n]); u = cadeia(v.astype(float) * (s, 1, 1) + (0, 0, 13. if n == 'patela' else 0.), A, B); f = f if s > 0 else f[:, ::-1]
        w = u @ M[ic].T + t[ic] if n == 'femur' else (u - j0) @ meio.T + J + frente * gaveta * .5 if n == 'patela' else u @ M[ip].T + t[ip] + frente * gaveta; r.append((n, w, f))
    return r
