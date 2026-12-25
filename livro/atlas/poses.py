"""Posições prontas para as cenas de consulta: cadeira, beira da maca, deitado, de pé, com o cenário e a sombra no chão."""
from elenco import *
from gente import veste, anel_membro
from instrumentos import *
import cena, cv2
NV = int(os.environ.get('NV', 2))
P.CORES.update({'papel': ['#FFFFFF', '#FBF8F0', '#E9E3D5', '#C2BAA9', '#8F8877'], 'preto': ['#6E777D', '#4A5257', '#30363A', '#1E2225', '#101214'], 'tela': ['#9FB4BC', '#7C929B', '#5C717A', '#3F5058', '#27343A'], 'parede2': ['#F5F7F5', '#E8EDEA', '#D5DDD8', '#AEBAB3', '#7E8C84'], 'blusa_v': ['#D9EBDD', '#B1D3BA', '#7FAE8C', '#517C5E', '#32503C']})


def leva_a(p, x=None, y=None, z=None, ref=None):
    """translada o corpo todo para que 'ref' (junta ou ponto) fique em x, y, z"""
    q = p.junta('pelve') if ref is None else p.junta(ref) if isinstance(ref, str) else G(ref, float); t = G([0 if a is None else a - b for a, b in zip((x, y, z), q)], float); p.base = (p.base[0], p.base[1] + t); p.T = None; return p


def tronco_(p, lombar=0., torax=0., pescoco=0., cabeca=0., gira=0., lado=0., torce=0.):
    """inclinações para a frente (graus); gira: rosto para a esquerda dele; lado: tomba para a esquerda dele; torce: tronco"""
    if lombar or lado or torce: p.dobra('lombar', ('x', lombar), ('y', lado), ('z', torce))
    if torax: p.dobra('torax', ('x', torax))
    if pescoco: p.dobra('pescoco', ('x', pescoco))
    if cabeca or gira: p.dobra('cabeca', ('x', cabeca), ('z', gira))
    return p


def na_cadeira(p, xy, frente, abre=.13, pes=-.02, incl=0., pescoco=0., cabeca=0., gira=0., cruza=0., tornoz=.03, **k):
    """sentado, pés no chão. Devolve a altura do assento"""
    R = vira(frente); corpo_em(p, R); tronco_(p, incl * .55, incl * .45, pescoco, cabeca, gira, **k)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=R @ G([s * abre, -1, pes]), perna=R @ G([s * .02, tornoz, -1]), pe=R @ G([s * .16, -1, -.30]))
    chao(p); leva_a(p, xy[0], xy[1]); return float(p.junta('coxa.L')[2]) - (88 if p.sexo == 'male' else 96)


def dir_(frente): R = vira(frente); return lambda *v: R @ G(v, float)          # vetor no referencial de quem olha para 'frente' (x = esquerda dele, y negativo = frente dele)


def braco_(p, l, D, br, an, eixo=None, palma=None, flex=16, pol=(8, 8, 8, 0), abre=0):
    """braço e mão com direções no referencial do corpo (D = dir_(frente))"""
    membro(p, l, braco=D(*br), antebraco=D(*an))
    if eixo is not None: mao(p, l, D(*eixo), D(*palma))
    dedos(p, l, flex, pol, abre=abre); return p


def mao_na_coxa(p, l, D, folga=15.):
    """mão pousada na coxa"""
    s = 1 if l == 'L' else -1; a = .42 * p.junta(f'coxa.{l}') + .58 * p.junta(f'perna.{l}'); r = 62 if p.sexo == 'male' else 64; return toca(p, l, a + G([0, 0, r]) + D(-s * 6, 0, 0), (0, 0, 1), D(-s * .22, -1, -.05), D(s * .8, .5, -.3), folga=folga, flex=20, polegar=(8, 8, 8, 0))


def maca_beira(z=800., x0=-420, x1=420, y=80, larg=640, degrau=True):
    r = maca(x0, x1, z, larg=larg, y=y, gros=96, chao_=0.)
    return r + ([('madeira', bloco((0, y - 500, 262), (420, 260, 34), 8, n=6)), ('madeira', bloco((0, y - 660, 128), (420, 200, 30), 8, n=6))] + [('madeira', bloco((s * 196, y - 500, 126), (26, 236, 250), 6, n=5)) for s in (-1, 1)] + [('madeira', bloco((s * 196, y - 668, 58), (26, 118, 114), 6, n=5)) for s in (-1, 1)] if degrau else [])


def na_beira(p, z=800., x=0., y=-210., incl=0., braco=True, abre=.14):
    """na beira da maca, pernas pendentes, olhando para -y"""
    if incl: p.dobra('lombar', ('x', incl * .55)); p.dobra('torax', ('x', incl * .35)); p.dobra('pescoco', ('x', -incl * .3))
    for l, s in (('L', 1), ('R', -1)):
        membro(p, l, coxa=(s * abre, -1, -.03), perna=(s * .02, -.05, -1), pe=(s * .16, -1, -.45))
        if braco: membro(p, l, braco=(s * .16, -.30 - incl * .006, -1), antebraco=(-s * .16, -1, -.42)); mao(p, l, (-s * .1, -1, -.25), (0, -.1, -1)); dedos(p, l, 12, (6, 6, 6, 0))
    p.base = (p.base[0], p.base[1] + G([x, y, z - p.junta('coxa.L')[2] + (92 if p.sexo == 'male' else 98)])); p.T = None; return p


def deita(p, ang=0., vira_=0., z=800., x=60., y=0.):
    """na maca, cabeça para -x; ang levanta o tronco, vira_ roda o corpo para a esquerda dele (graus)"""
    a, b = np.radians(ang), np.radians(vira_); up = G([-np.cos(a), 0, np.sin(a)]); l0, t0 = G([0, 1., 0]), G([-np.sin(a), 0, -np.cos(a)]); left = l0 * np.cos(b) + t0 * np.sin(b); back = np.cross(up, left); corpo_em(p, np.stack([left, back, up], 1))
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(1, s * .07, .02), perna=(1, s * .03, -.03), pe=(.42, s * .30, 1)); membro(p, l, braco=(1 if ang < 20 else .70, s * .22, -.05 if ang < 20 else -.72), antebraco=(1, s * .10, .02)); mao(p, l, (1, s * .05, -.05), (0, -s * .75, -.65)); dedos(p, l, 16, (8, 8, 8, 0))
    return poe(p, x, z, y)


def poe(p, x=60., z=800., y=0.):
    apoia(p, z); q = p.junta('coxa.L'); p.base = (p.base[0], p.base[1] + G([x - q[0], y - q[1] + (60 if p.sexo == 'male' else 56), 0])); p.T = None; return p


def leito(p, ang=0., z=800., x0=-930, x1=930, larg=640, chao_=0., y=0.):
    """maca com encosto levantado em 'ang' graus, já com a pessoa em cima"""
    pec = maca(x0, x1, z - 3, larg=larg, y=y, gros=96, chao_=chao_)
    if ang >= 20:
        pec[0] = maca(float(p.junta('lombar')[0]), x1, z - 3, larg=larg, y=y, gros=96)[0]; o = p.ponto('pelve', G([0, 118, 900.])); t = p.ponto('cabeca', G([0, 95, 1700.])); u = (t - o) / np.linalg.norm(t - o); m = .5 * (o + t); nb = np.cross([0, 1., 0], u); nb *= -np.sign(nb[2]); m[1] = o[1] = y
        pec += [('colchao', bloco(m + nb * 46, (float(np.linalg.norm(t - o)) + 60, larg, 90), 26, R=np.stack([u, G([0, 1., 0]), np.cross(u, [0, 1., 0])], 1), n=7))] + [('aco', cano([m + u * 120 + nb * 90 + G([0, s * 200, 0]), G([m[0] + 150, y + s * 200, z - 112])], 13, n=8)) for s in (-1, 1)]
    else: hx = p.ponto('cabeca', G([0, 30, 1560.])); pec += travesseiro(float(hx[0]) - 10, z - 3, y + 40 if y == 0 else y, tam=(330, 470, 130))
    return pec


def lado_direito(W, H, larg, cx, cz, e=9., cy=0.):
    """câmera do outro lado da maca (vê o lado direito do paciente, cabeça para a direita da folha)"""
    e = np.radians(e); return Palco(int(W * ESC), int(H * ESC), (float(cx), float(cy), float(cz)), (-1, 0, 0), (0, -np.sin(e), np.cos(e)), larg, 7)


def chao_som(S, gente=(), pontos=(), forca=.30, cor='#8C7A66'):
    """sombra leve no chão, para pés e móveis pousarem. pontos: (x, y, raio)"""
    a = np.zeros((S.H, S.W), np.float32)
    def mancha(c, rx, ry, f):
        nonlocal a
        q = np.stack(np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41)), -1).reshape(-1, 2); q = q[(q ** 2).sum(1) <= 1]; m = np.zeros((S.H, S.W), np.uint8); h = cv2.convexHull(np.round(S.vi.pixel(np.stack([c[0] + rx * q[:, 0], c[1] + ry * q[:, 1], np.zeros(len(q))], 1))).astype(np.int32)); cv2.fillPoly(m, [h], 255); a = np.maximum(a, f * P.borra(m.astype(np.float32) / 255, 16 / S.vi.mm))
    for g in gente:
        for l in 'LR': c = .5 * (g.junta(f'pe.{l}') + g.junta(f'artelhos.{l}')); mancha(c, 150, 150, forca)
    for q in pontos: mancha(q[:2], q[2], q[2], forca * .75)
    a = np.where(np.isfinite(S.Z), 0, a)[..., None]; S.F.img = S.F.img * (1 - a * (1 - P.hexa(cor))); return S


def pele_em(p, osso, r): return p.ponto(osso, G(r, float))


def pele_perto(p, osso, r, fora, passo=1., lim=230.):
    """ponto da pele na reta que passa por r (repouso do osso) na direção 'fora' (repouso). Devolve (ponto, normal) na pose"""
    import trimesh
    A, b = p._fk(); i = p.ix[osso]; o = A[i] @ G(r, float) + b[i]; n = A[i] @ (G(fora, float) / np.linalg.norm(fora)); v, f = p.pele()
    if not hasattr(p, '_tri') or p._tri[0] is not p.T: p._tri = (p.T, trimesh.Trimesh(v, f, process=False))
    m = p._tri[1]; loc, _, tri = m.ray.intersects_location([o - n * 0], [n], multiple_hits=True)
    if not len(loc): return o, n
    t = (loc - o) @ n; t = np.where(t < lim, t, -1); k = t.argmax() if t.max() > 0 else ((loc - o) @ n).argmin(); return loc[k], m.face_normals[tri[k]]


# ------------------------------------------------------------ por dentro do corpo, na pose
ATLAS = G([0, 0, 48.])          # o tronco do atlas 3D fica 48 mm mais baixo que o do personagem


def leva_por(p, osso, v): A_, b_ = p._fk(); k = p.ix[osso]; return G(v, float) @ A_[k].T + b_[k]


def interno(S, p, itens, alfa=.6, i=0, osso='torax', desl=ATLAS, esc=(1, 1, 1), onde=None, linha=.8, hachura=.14, leva=None, livre=None):
    """peças vistas através da pele, já na pose. itens: (lista de peças do atlas, material) ou (nome, material, v, f) já no corpo. i: ordem da pessoa na cena. Devolve (livre, A)"""
    import pe as _pe
    M, L = {}, []
    for it in itens:
        if len(it) == 4: L.append((it[0], it[2], it[3])); M[it[0]] = it[1]; continue
        for n in it[0]: v, f = cena.malha(n); v = v.astype(float) * G(esc, float) + G(desl, float); L.append((n, leva_por(p, osso, v) if leva is None else leva(v), f)); M[n] = it[1]
    lv, A = _pe.livre_de(S, i) if livre is None else livre; m = lv.astype(np.float32) * (1. if onde is None else onde(A)); _pe.por_dentro(S, L, lambda n: M[n], alfa, None, linha, hachura, m); return lv, A


def tubo_var(pts, rs, n=120, lados=16):
    from gente import tubo
    return tubo(G(pts, float), list(rs), list(rs), n=n, lados=lados)


def topo_em(p, xy, raio=9., pesos_=None):
    """ponto mais alto da pele em volta de (x, y), na pose"""
    v, _ = p.pele(); m = np.hypot(v[:, 0] - xy[0], v[:, 1] - xy[1]) < raio
    if pesos_: m &= sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in pesos_) > .4
    q = v[m]; return q[q[:, 2].argmax()].astype(float)


def afina(p, fator):
    """muda a grossura dos membros no repouso: {'perna': .85, 'coxa': .9}"""
    v = p.v0.astype(float); d = np.zeros_like(v)
    for i, n in enumerate(p.ossos):
        b = n.split('.')[0].rstrip('123')
        if b in fator: h, t = p.cab[i], p.cau[i]; u = (t - h) / np.linalg.norm(t - h); q = v - h; r = q - (q @ u)[:, None] * u; d += r * (fator[b] - 1) * (p.wp * (p.wi == i)).sum(1)[:, None]
    p.v0 = (v + d).astype(np.float32); return p


P.CORES['cab_idoso'] = ['#FFFFFF', '#E9E7E3', '#C6C2BB', '#96918A', '#66615B']


def idoso(S, p, roupas=('camiseta', 'calca'), **k):
    """o paciente homem mais velho: cabelo grisalho e rugas"""
    from personagens import _rugas
    k.setdefault('grisalho', lambda A: np.full(A.shape[:2], .80, np.float32)); k.setdefault('rugas', lambda A, sk, mm: np.clip(1.35 * _rugas(A, sk, mm), 0, 1)); k.setdefault('cor_cab', 'cab_idoso'); return ele(S, p, roupas, **k)
P.CORES['labio_azul'] = ['#CFCDE0', '#A9A4C8', '#827BA8', '#575080', '#352F55']


# ---- pinça: polegar e indicador se encontram num ponto; os outros dedos ficam soltos, meio dobrados
_PIN = {0: (G([38., 40, 14]), G([6., 12, 13, 15])), 1: (G([45., 34, 14]), G([2., 15, 15, 29]))}


def mao_solta(p, l, eixo, palma, ante):
    """mão e antebraço sem torção entre si (a pele do punho não se enrola): o antebraço aponta para 'ante' (do cotovelo ao punho). Só para mão solta, sem o ombro à vista"""
    from pessoa import _palma, _g, rot
    un = lambda v: G(v, float) / np.linalg.norm(v); a, n = _palma(p, l); A = un(eixo); N = G(palma, float); N = un(N - (N @ A) * A); alvo = np.stack([A, N, np.cross(A, N)], 1) @ np.stack([a, n, np.cross(a, n)], 1).T; fa, ma = 'antebraco.' + l, 'mao.' + l
    v = un(alvo @ p.eixo(fa)); F = un(ante)
    import articula as AR
    if AR.CORRIGE:
        r_ = np.cross(A, N) if l == 'R' else np.cross(N, A); fl_, dv_ = np.degrees(np.arctan2(-(F @ N), F @ A)), np.degrees(np.arctan2(-(F @ r_), F @ A))
        if not (AR.LIM['flexao'][0] <= fl_ <= AR.LIM['flexao'][1] and AR.LIM['desvio'][0] <= dv_ <= AR.LIM['desvio'][1]): F0 = F; F = AR.ante_bom(A, N, l, F); print('  CORRIGIDO mão solta', l, 'flexao', round(float(fl_)), 'desvio', round(float(dv_)), 'gira', round(float(np.degrees(np.arccos(np.clip(F @ F0, -1, 1))))))
    x = np.cross(v, F); s = np.linalg.norm(x); Q = np.eye(3) if s < 1e-6 else rot(x / s, np.degrees(np.arctan2(s, v @ F))); p.R[fa] = _g(p, fa).T @ (Q @ alvo); p.T = None; p.R[ma] = _g(p, ma).T @ alvo; p.T = None; return p


def pinca(p, l, alvo, ponta, eixo, aberta=0., antebraco=None, braco=None, cotovelo=(0, 0, -1), resto=((34, 30, 16), (44, 38, 20), (52, 44, 22)), abre=3, frente=None, divide=.7):
    """leva o meio da pinça a 'alvo'. ponta: para onde as pontas dos dedos olham; eixo: do polegar para o indicador. Com 'antebraco' (direção) a mão é posta solta no lugar; sem ele, o braço do corpo parado se estica até lá. Devolve quanto faltou (mm)"""
    from elenco import alcanca, vira
    if frente is not None: p.base = (vira(frente), G([0., 0, 0])); p.T = None
    un = lambda v: G(v, float) / np.linalg.norm(v); fi = _PIN[0][0] * (1 - aberta) + _PIN[1][0] * aberta; po = _PIN[0][1] * (1 - aberta) + _PIN[1][1] * aberta; fx = {'indicador': tuple(fi), 'medio': resto[0], 'anelar': resto[1], 'minimo': resto[2]}
    pontas = lambda: (p.junta(f'indicador3.{l}', True), p.junta(f'polegar3.{l}', True)); a0, n0 = G([0., -1, 0]), G([0., 0, -1]); membro(p, l, antebraco=a0); mao(p, l, a0, n0); dedos(p, l, fx, tuple(po), abre=abre); i, t = pontas(); w = un(un(i - p.junta(f'indicador3.{l}')) + un(t - p.junta(f'polegar3.{l}'))); m = p.junta(f'mao.{l}'); d = .5 * (i + t) - m

    def base(a, b): a = un(a); b = G(b, float); b = un(b - (b @ a) * a); return np.stack([a, b, np.cross(a, b)], 1)
    R = base(ponta, eixo) @ base(w, i - t).T; A, N = R @ a0, R @ n0; alvo = G(alvo, float)
    if antebraco is not None:
        membro(p, l, braco=(0, .2, -1) if braco is None else braco, antebraco=antebraco); mao_solta(p, l, A, N, antebraco); dedos(p, l, fx, tuple(po), abre=abre); p.base = (p.base[0], np.zeros(3)); p.T = None; i, t = pontas(); p.base = (p.base[0], alvo - .5 * (i + t)); p.T = None; return 0.
    falta = 0; k = alvo - R @ d
    for _ in range(4): falta = alcanca(p, l, k, cotovelo); mao(p, l, A, N); dedos(p, l, fx, tuple(po), abre=abre); i, t = pontas(); k = alvo - (.5 * (i + t) - p.junta(f'mao.{l}'))
    return round(float(falta), 1)


def polegar_em(d, l, alvo, eixo, dorso, ante, folga=7., flex=None, polegar=(4, 6, 4, 0), abre=1):
    """mão do examinador que aperta com a polpa do polegar. eixo: da base para a ponta do polegar; dorso: para onde a unha olha; ante: do cotovelo ao punho; folga: da pele ao meio da ponta"""
    import maos
    un = lambda v: G(v, float) / np.linalg.norm(v); fx = flex or {'indicador': (52, 62, 30), 'medio': (58, 68, 34), 'anelar': (62, 72, 36), 'minimo': (64, 74, 38)}
    def base(a, b): a = un(a); b = G(b, float); b = un(b - (b @ a) * a); return np.stack([a, b, np.cross(a, b)], 1)
    a0, n0 = G([0., -1, 0]), G([0., 0, -1]); membro(d, l, antebraco=a0); mao(d, l, a0, n0); dedos(d, l, fx, polegar, abre=abre); o = f'polegar3.{l}'; fr = maos.quadros(d)[l]['polegar'][2]; A = d._fk()[0][d.ix[o]]; R = base(eixo, dorso) @ base(A @ fr['e'], A @ fr['N']).T
    membro(d, l, braco=ante, antebraco=ante); mao_solta(d, l, R @ a0, R @ n0, ante); dedos(d, l, fx, polegar, abre=abre); d.base = (d.base[0], np.zeros(3)); d.T = None; q = d.junta(o); t = d.junta(o, True); d.base = (d.base[0], G(alvo, float) + un(dorso) * folga - (.45 * q + .55 * t)); d.T = None; return d


def na_pele(p, r):
    """vértice da pele mais perto de r (coordenadas de repouso), já na pose"""
    return p.pele()[0][((p.a0 - G(r, float)) ** 2).sum(1).argmin()]


def a_vista(p, q, o, folga=2.):
    """o ponto q da pele é visto da direção o (vetor para o observador)?"""
    import trimesh
    v, f = p.pele(); p._tri = (p.T, trimesh.Trimesh(v, f, process=False)) if not hasattr(p, '_tri') or p._tri[0] is not p.T else p._tri
    return not p._tri[1].ray.intersects_any([G(q, float) + G(o, float) * folga], [o])[0]
