"""Elenco e cenário das figuras: personagens vestidos, móveis e posições prontas (em mm; x = esquerda do paciente quando ele está de pé, y negativo = frente, z = altura)."""
from palco import *
P.CORES.update({
    'colchao':  ['#A9C3CB', '#7FA1AC', '#587E8B', '#3A5B67', '#223A43'],
    'travesseiro': ['#FFFFFF', '#F5F3EE', '#E1DDD4', '#BBB5A9', '#8A8478'],
    'aco':      ['#EEF1F2', '#CDD5D8', '#A0ACB1', '#6E7B81', '#444E53'],
    'parede':   ['#EEF3F3', '#DDE7E8', '#C5D4D6', '#9DB1B4', '#6F8488'],
    'fita':     ['#FFE9A6', '#FFD766', '#F0B92E', '#B98612', '#7A5607'],
    'calca_ele': ['#D3DCE3', '#AEBDC8', '#8497A5', '#5B6E7C', '#3A4954'],
    'camisa_ele': ['#FBF3E4', '#EFDFC4', '#D8BF99', '#A88C66', '#725C40'],
    'vermelhao': ['#F6B7A8', '#E7836F', '#D1523F', '#9A3125', '#5E1A13'],
    'verdinho': ['#D9EBC8', '#AFCF94', '#7FA963', '#567D40', '#345227'],
    'ferida':   ['#E9948A', '#CF5F57', '#A93A38', '#742223', '#431314'],
    'necrose':  ['#6B4B45', '#4A3230', '#322122', '#221617', '#150E0F'],
})
DIR = {'f': (1, 0, 0), 'c': (-1, 0, 0), 'l': (0, -1, 0), 'd': (0, 1, 0), 't': (.80, -.60, 0), 'e': (.80, .60, 0)}   # l: mostra o lado direito dele, rosto para a direita da folha


def olha(az, el=0.):
    """câmera: azimute 0 = de frente, 90 = vê o lado esquerdo dele, -90 = o lado direito; el = graus acima do horizonte. Devolve (direita, cima)"""
    a, e = np.radians(az), np.radians(el); o = G([np.sin(a) * np.cos(e), -np.cos(a) * np.cos(e), np.sin(e)]); r = G([np.cos(a), np.sin(a), 0.]); return r, np.cross(o, r)


# ------------------------------------------------------------ posições de base
SUPINO = G([[0, 0, -1.], [1., 0, 0], [0, -1., 0]])          # cabeça para -x, barriga para cima, lado direito dele para quem olha de frente
LATERAL_E = None


def corpo_em(p, R, em=(0, 0, 0), osso='bacia'):
    """gira o corpo todo e põe a raiz em 'em'"""
    R = G(R, float); p.base = (R, np.zeros(3)); p.T = None; return p


def apoia(p, z=0., x=None, y=None):
    """encosta o ponto mais baixo em z; centra em x e y se pedido"""
    v, _ = p.pele(); t = np.zeros(3); t[2] = z - v[:, 2].min()
    if x is not None: t[0] = x - .5 * (v[:, 0].min() + v[:, 0].max())
    if y is not None: t[1] = y - .5 * (v[:, 1].min() + v[:, 1].max())
    p.base = (p.base[0], p.base[1] + t); p.T = None; return p


LIVRA = True      # braço solto abre sozinho até a mão sair da coxa e da roupa
FLEX_SOLTA = {'indicador': (8, 14, 8), 'medio': (12, 18, 10), 'anelar': (16, 22, 12), 'minimo': (18, 24, 13)}      # dedos meio dobrados, de mão relaxada


def livra(p, l, poe, a0, folga=None, passo=.02, lim=.50):
    """braço solto: abre só o necessário para a mão e o antebraço não afundarem na coxa, no quadril nem na roupa. poe(a): põe o braço com abertura a"""
    if not LIVRA: poe(a0); return a0
    from scipy.spatial import cKDTree
    folga = ({'medico': 24., 'mulher': 6.}.get(getattr(p, 'tipo', ''), 11.) * float(getattr(p, 'esc', 1.) or 1.)) if folga is None else folga; dom = p.wi[np.arange(len(p.wi)), np.argmax(p.wp, 1)]; R_ = ('antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')
    m = np.isin(dom, [i for n, i in p.ix.items() if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in R_]); c = np.isin(dom, [p.ix[n] for n in ('pelve', 'lombar', 'torax', 'coxa.L', 'coxa.R')]); a = a0; K = None
    while True:
        poe(a); p.T = None; v, f_ = p.pele(); v = np.asarray(v, float)
        if K is None: n = normais(v, f_)[c]; B = v[c]; K = cKDTree(B)
        P = v[m][::3]; d, j = K.query(P); e = float((-((P - B[j]) * n[j]).sum(1))[d < 95].max(initial=-95.))
        if e < -folga or a >= lim:
            if os.environ.get('LOGLIVRA') and a > a0 + .045: open(os.environ['LOGLIVRA'], 'a').write(f'{" ".join(sys.argv[-2:])} | {getattr(p, "tipo", "")} {l} {a0:.2f} -> {a:.2f}\n')      # para saber quais cenas mudaram
            return a
        a += passo


def solto(p, l, abre=.17, frente=.05):
    """braço solto ao lado do corpo, mão meio fechada (de pé)"""
    s = 1 if l == 'L' else -1
    def poe(a): membro(p, l, braco=(s * a, frente, -1), antebraco=(s * a * .8, frente - .19, -1)); mao(p, l, (s * a * .45, -.13, -1), (-s * .80, .60, 0)); dedos(p, l, FLEX_SOLTA, (8, 8, 8, 0))
    livra(p, l, poe, min(abre, .12) if LIVRA else abre); return p


def de_pe(p, abre=.17):
    for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(-s * .012, -.02, -1), perna=(s * .008, .055, -1), pe=(s * .16, -1, -.42)); solto(p, l, abre)
    return chao(p)


def deitado(p, bracos=True, abre=.16):
    """de costas na maca, cabeça para a esquerda da folha"""
    corpo_em(p, SUPINO)
    for l, s in (('L', 1), ('R', -1)):
        membro(p, l, coxa=(1, s * .07, .02), perna=(1, s * .03, -.03), pe=(.42, s * .30, 1))
        if bracos: membro(p, l, braco=(1, s * abre * 1.5, -.05), antebraco=(1, s * abre * .8, .02)); mao(p, l, (1, s * .05, -.05), (0, -s * .75, -.65)); dedos(p, l, 16, (8, 8, 8, 0))
    return p


# ------------------------------------------------------------ móveis
def maca(x0, x1, z, larg=640, y=0., gros=92, pes=True, chao_=None):
    """colchão com a face de cima em z; pés finos se pedido. Lista de peças para Palco.objeto"""
    r = [('colchao', bloco(((x0 + x1) / 2, y, z - gros / 2), (x1 - x0, larg, gros), 26, n=7))]
    if pes: r.append(('aco', bloco(((x0 + x1) / 2, y, z - gros - 16), (x1 - x0 - 60, larg - 60, 30), 8)))
    if chao_ is not None:
        for x in (x0 + 90, x1 - 90):
            for s in (-1, 1): r.append(('aco', cano([(x, y + s * (larg / 2 - 60), z - gros - 20), (x, y + s * (larg / 2 - 60), chao_)], 15, n=8)))
    return r


def travesseiro(x, z, y=0., tam=(330, 470, 105), R=None): 
    v, f = bloco((0, 0, 0), tam, min(tam) * .49, n=9); q = np.abs(v / (G(tam) / 2)); v = v.copy(); v[:, 2] *= 1 - .45 * np.clip(q[:, 0], 0, 1) ** 3 - .25 * np.clip(q[:, 1], 0, 1) ** 4 * (1 - .4 * q[:, 0]); v[:, 2] -= 26 * np.exp(-(v[:, 0] / 95) ** 2 - (v[:, 1] / 105) ** 2) * (v[:, 2] > 0)
    if R is not None: v = v @ G(R).T
    return [('travesseiro', (v + G([x, y, z + tam[2] * .40]), f))]


def cadeira(x, y, z, frente=(0, -1, 0), larg=430, fundo=430, encosto=470, chao_=0., cor='madeira'):
    """assento com a face de cima em z; 'frente' é para onde a pessoa olha"""
    f = G(frente, float); f /= np.linalg.norm(f); l = np.cross(f, [0, 0, 1.]); R = np.stack([l, f, [0, 0, 1.]], 1); c = G([x, y, 0.]); r = [(cor, bloco(c + G([0, 0, z - 17]), (larg, fundo, 34), 12, R=R, n=6))]
    for sx in (-1, 1):
        for sy in (-1, 1): a = c + R @ G([sx * (larg / 2 - 24), sy * (fundo / 2 - 24), 0]); r.append((cor, cano([a + G([0, 0, z - 30]), a + G([0, 0, chao_])], 14, n=8)))
        if encosto: a = c + R @ G([sx * (larg / 2 - 24), -fundo / 2 + 18, 0]); r.append((cor, cano([a + G([0, 0, z - 10]), a + G([0, 0, z + encosto]) - f * 45], 14, n=8)))
    if encosto: r.append((cor, bloco(c + R @ G([0, -fundo / 2 + 18 - 36, 0]) + G([0, 0, z + encosto - 95]), (larg - 10, 26, 190), 11, R=R, n=6)))
    return r


def moveis(S, pecas, **k):
    """junta as peças de mesmo material numa camada"""
    for m in dict.fromkeys(q[0] for q in pecas): S.objeto(m, [(f'{m}{i}', *q[1]) for i, q in enumerate(pecas) if q[0] == m], None, m, **k)
    return S


# ------------------------------------------------------------ elenco vestido
def ele(S, p, roupas=('calca',), oculos=True, so=None, cabelo=None, **k):
    import expressao; expressao.nivela(p, S); cabelo = (so is None or bool(so(p)[p.a0[:, 2] > p.cab[p.ix['cabeca']][2]].any())) if cabelo is None else cabelo; k.setdefault('tecido', lambda n: 'calca_ele' if n in ('calca', 'short') else 'camisa_ele' if n == 'camiseta' else None); return S.pessoa(p, veste_personagem(p, roupas, armacao=oculos and cabelo, so=so, cabelo_=cabelo), **k)


def ela(S, p, roupas=('regata', 'legging'), cabelo='preso', so=None, **k):
    import expressao; expressao.nivela(p, S); expressao.serena(p); cam, _ = veste_pano(p, list(roupas), so=so); fs = fios_de(p, cabelo) if cabelo else None; k.setdefault('tecido', lambda n: n if n in P.CORES else None); return S.pessoa(p, cam, 'mulher', fs, **k)


LEVANTA = float(os.environ.get('LEVANTA', 15.)) if 'os' in globals() else 15.


def levanta(p, S, lim=None, maximo=26.):
    """cabeça muito baixa, vista de frente, faz a boca parecer riso e esconde os olhos atrás dos óculos: ergue a cabeça (pescoço e crânio) até o leitor ver o rosto a 'lim' graus; quem desce é o olhar"""
    lim = LEVANTA if lim is None else lim; R = np.asarray(p._fk()[0][p.ix['cabeca']], float); o = R.T @ np.asarray(S.vi.o, float); o = o / np.linalg.norm(o); e = float(np.degrees(np.arctan2(o[2], np.hypot(o[0], o[1])))); fr = -o[1] / max(float(np.hypot(o[0], o[1])), 1e-6)
    if e <= lim or fr < .30: return 0.
    g = min(e - lim, maximo) * min((fr - .30) / .25, 1.); p.dobra('pescoco', ('x', -.45 * g)); p.dobra('cabeca', ('x', -.55 * g)); p.T = None; return g


def dr(S, p, roupas=('pijama', 'calca'), so=None, esteto=True, h=8, quadros=24, grosso=1., manga=None, armacao=True, cabelo_=True, luva=None, peso=1., barra=None, corte=None, **k):
    """o médico: pijama azul, jaleco branco aberto e estetoscópio no pescoço (esteto=False quando ele está em uso). manga=(lado, desde): só o braço dele"""
    from jaleco import veste_medico, tecido_medico, costura; import expressao; g_ = levanta(p, S) if esteto else 0.; e_ = expressao.nivela(p, S)
    if g_ > 3 and 'olhar' not in k: k['olhar'] = (0, 20.); [expressao.palpebra(p, l, fecha=.34, sobe=.10, dobra=12.) for l in 'LR']; p.T = None
    if e_ > 12: k.setdefault('olhar', (0, min(.45 * e_, 13)))      # cabeça baixa: ele olha para o que as mãos fazem, e não para o leitor
    f = costura(); mm = S.vi.mm; m0 = k.pop('mais', None); k.setdefault('tecido', tecido_medico)
    if luva: m0 = lambda C, T, A, sk: np.where(sk[..., None], P.paleta(np.clip(T, 0, 1), luva), C)
    k['mais'] = lambda C, T, A, sk: f(C if m0 is None else m0(C, T, A, sk), T, A, sk, mm); return S.pessoa(p, veste_medico(p, so, esteto, h, quadros, roupas, manga, peso, grosso=grosso, barra=barra, corte=corte, armacao=armacao, cabelo_=cabelo_), **k)


def so_braco(l, desde=-.6):
    """para mostrar só o braço e a mão do examinador: corta acima do cotovelo"""
    def f(p):
        o = p.ix[f'braco.{l}']; h, t = p.cab[o], p.cau[o]; d = (t - h) / np.linalg.norm(t - h); s = (p.a0 - h) @ d / np.linalg.norm(t - h); w = np.zeros(len(p.a0))
        for i, n in enumerate(p.ossos):
            if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'): w += (p.wp * (p.wi == i)).sum(1)
        return (w > .5) & (s > desde)
    return f


def anota(nome, **k): json.dump({a: (np.asarray(b, float).round(1).tolist()) for a, b in k.items()}, open(os.path.join(PL, nome + os.environ.get('SUFP', '') + '-pts.json'), 'w'))


LZ_ = os.environ.get('LUZ', '1') == '1'; ESC = float(os.environ.get('ESC', 1.))


def cena_(W, H, centro, az, el, larg, semente=7): r, u = olha(az, el); return Palco(int(W * ESC), int(H * ESC), centro, r, u, larg, semente)


# ------------------------------------------------------------ mão do examinador
def pousa(d, l, alvo, fora, dedos_para, antebraco, folga=16., flex=14, polegar=(14, 10, 8, 0), abre=2, ponta=False, braco=None):
    """encosta a palma (ou as polpas dos dedos) do examinador em 'alvo'; 'fora' é a normal da pele do paciente; 'dedos_para' a direção dos dedos"""
    n = G(fora, float); n /= np.linalg.norm(n); f = G(dedos_para, float); f = f - (f @ n) * n * (0 if ponta else 1); f /= np.linalg.norm(f); a = G(antebraco, float)
    import articula as AR
    if AR.CORRIGE:
        r_ = np.cross(f, -n) if l == 'R' else np.cross(-n, f); u_ = a / np.linalg.norm(a); fl_, dv_ = np.degrees(np.arctan2(u_ @ n, u_ @ f)), np.degrees(np.arctan2(-(u_ @ r_), u_ @ f))
        if not (AR.LIM['flexao'][0] <= fl_ <= AR.LIM['flexao'][1] and AR.LIM['desvio'][0] <= dv_ <= AR.LIM['desvio'][1]):
            a1 = AR.ante_bom(f, -n, l, a); print('  CORRIGIDO antebraço', l, 'flexao', round(float(fl_)), 'desvio', round(float(dv_)), 'gira', round(float(np.degrees(np.arccos(np.clip(a1 @ u_, -1, 1)))))); braco = a1 if braco is not None and G(braco, float) @ u_ / np.linalg.norm(braco) > .95 else braco; a = a1
    membro(d, l, braco=(0, .2, -1) if braco is None else braco, antebraco=a); mao(d, l, f, -n); dedos(d, l, flex, polegar, abre=abre); d.base = (d.base[0], np.zeros(3)); d.T = None
    c = .5 * (d.junta(f'indicador3.{l}', True) + d.junta(f'medio3.{l}', True)) if ponta else .45 * d.junta(f'mao.{l}') + .55 * d.junta(f'medio1.{l}'); d.base = (d.base[0], G(alvo, float) + n * folga - c); d.T = None; return d


def so_antebraco(S, d, l, desde=.55, **k):
    """só o antebraço e a mão do médico: a manga branca do jaleco diz de quem é a mão"""
    return dr(S, d, (), so_braco(l, desde), esteto=False, manga=(l, desde), armacao=False, cabelo_=False, **k)


def aponta_dedo(p, l, nome, alvo, pip=4., dip=3.):
    """acerta a junta da base do dedo para ele apontar na direção 'alvo' (o repouso da mão já é meio dobrado)"""
    from pessoa import _palma, rot
    a, n = _palma(p, l); t = G(alvo, float) / np.linalg.norm(alvo); os_ = [f'{nome}{i + 1}.{l}' for i in range(3)]; ex = []
    for o in os_: e = p.eixo(o); x = np.cross(e, n); ex.append(x / np.linalg.norm(x))
    p.R[os_[1]] = rot(ex[1], pip); p.R[os_[2]] = rot(ex[2], dip); m = (9, 0, 0)
    for ab in range(-16, 17, 4):
        for g in range(-80, 60, 4):
            p.R[os_[0]] = rot(n, ab) @ rot(ex[0], g); p.T = None; d = p.junta(os_[2], True) - p.junta(os_[0]); e = 1 - d @ t / np.linalg.norm(d)
            if e < m[0]: m = (e, g, ab)
    p.R[os_[0]] = rot(n, m[2]) @ rot(ex[0], m[1]); p.T = None; return m


# ------------------------------------------------------------ examinador de corpo inteiro
def vira(frente):
    """rotação do corpo para a pessoa em pé ou sentada olhar para 'frente' (no chão)"""
    f = G(list(frente)[:2] + [0.], float); f /= np.linalg.norm(f); u = G([0, 0, 1.]); return np.stack([np.cross(u, f), -f, u], 1)


def em_pe(p, xy, frente, lombar=0., torax=0., pescoco=0., cabeca=0., gira=0., abre=.05, z=0., passo=0.):
    """de pé no chão, olhando para 'frente', com o tronco inclinado"""
    R = vira(frente); corpo_em(p, R)
    if lombar: p.dobra('lombar', ('x', lombar))
    if torax: p.dobra('torax', ('x', torax))
    if pescoco: p.dobra('pescoco', ('x', pescoco))
    if cabeca or gira: p.dobra('cabeca', ('x', cabeca), ('z', gira))
    for l, s in (('L', 1), ('R', -1)):
        membro(p, l, coxa=R @ G([s * abre, -.02 - s * passo, -1]), perna=R @ G([s * abre * .5, .055 - s * passo * .4, -1]), pe=R @ G([s * .18, -1, -.42]))
        def poe(a, l=l, s=s): membro(p, l, braco=R @ G([s * a, .06, -1]), antebraco=R @ G([s * a * .8, -.18, -1])); mao(p, l, R @ G([s * a * .45, -.13, -1]), R @ G([-s * .80, .60, 0])); dedos(p, l, FLEX_SOLTA, (8, 8, 8, 0))
        livra(p, l, poe, .12)
    chao(p, z); m = .5 * (p.junta('pe.L') + p.junta('pe.R')); p.base = (p.base[0], p.base[1] + G([xy[0] - m[0], xy[1] - m[1], 0])); p.T = None; return p


def alcanca(p, l, punho, cotovelo=(0, 0, -1)):
    """acha o cotovelo para o punho chegar em 'punho' (duas barras); 'cotovelo' diz para que lado ele aponta"""
    s, e, w = p.junta(f'braco.{l}'), p.junta(f'antebraco.{l}'), p.junta(f'mao.{l}'); a, b = np.linalg.norm(e - s), np.linalg.norm(w - e); v = G(punho, float) - s; D0 = np.linalg.norm(v); D = np.clip(D0, abs(a - b) + 5, .996 * (a + b)); u = v / D0; x = (a * a - b * b + D * D) / (2 * D); h = np.sqrt(max(a * a - x * x, 0)); k = G(cotovelo, float); k = k - (k @ u) * u; k /= np.linalg.norm(k); E = s + u * x + k * h; membro(p, l, braco=E - s, antebraco=s + u * D - E); return D0 - D


def toca(p, l, alvo, fora, dedos_para, cotovelo=(0, 0, -1), folga=16., flex=14, polegar=(14, 10, 8, 0), abre=2, ponta=False):
    """sem sair do lugar, estende o braço e pousa a palma (ou as polpas) em 'alvo'. Se a pose passa do que um braço de verdade alcança, procura a mais natural com o mesmo toque. Devolve quanto faltou de braço (mm)"""
    import articula as AR
    k = dict(folga=folga, flex=flex, polegar=polegar, abre=abre, ponta=ponta); falta = _toca(p, l, alvo, fora, dedos_para, cotovelo, **k)
    if not AR.CORRIGE or AR._dentro or not AR.ruim(p, l): return falta
    n = G(fora, float); n /= np.linalg.norm(n); f = G(dedos_para, float); f /= np.linalg.norm(f); AR._dentro = True; m0 = AR.fora_do_limite(AR.mede(p, l))
    try: r = AR.pousa_bem(p, l, alvo, n, f, cone=56, inclina=float(np.clip(f @ n, -.9, .9)) if ponta else 0., **k)
    finally: AR._dentro = False
    print('  CORRIGIDO', p.tipo, l, m0, '->', AR.fora_do_limite(AR.mede(p, l)) or 'natural'); return round(float(r[3]), 1)


def _toca(p, l, alvo, fora, dedos_para, cotovelo=(0, 0, -1), folga=16., flex=14, polegar=(14, 10, 8, 0), abre=2, ponta=False):
    """sem sair do lugar, estende o braço e pousa a palma (ou as polpas) em 'alvo'. Devolve quanto faltou de braço (mm)"""
    n = G(fora, float); n /= np.linalg.norm(n); f = G(dedos_para, float); f = f - (f @ n) * n * (0 if ponta else 1); f /= np.linalg.norm(f); P_ = G(alvo, float) + n * folga; w = P_ - f * 80; falta = 0
    for _ in range(4):
        falta = alcanca(p, l, w, cotovelo); mao(p, l, f, -n); dedos(p, l, flex, polegar, abre=abre); c = .5 * (p.junta(f'indicador3.{l}', True) + p.junta(f'medio3.{l}', True)) if ponta else .45 * p.junta(f'mao.{l}') + .55 * p.junta(f'medio1.{l}'); w = P_ - (c - p.junta(f'mao.{l}'))
    return round(float(falta), 1)


def esteto_ouvidos(d, alvo, n, barriga=(0, 0, -90), grosso=1.):
    """estetoscópio em uso: peça na pele, tubo até as orelhas do médico"""
    from instrumentos import peca_esteto, curva
    n = G(n, float); n /= np.linalg.norm(n); oe, od = d.ponto('cabeca', G([80., -44, 1558])), d.ponto('cabeca', G([-80., -44, 1558])); fr = d.ponto('cabeca', G([0, -150., 1420])); y = d.ponto('torax2', G([0, -150., 1330])); a = G(alvo, float) + n * 11
    m = .5 * (a + n * 60 + y) + G(barriga, float); return peca_esteto(alvo, n) + [('esteto', curva([a, a + n * 34, m, y, fr], 6. * grosso)), ('metal', curva([fr, .5 * (fr + oe) + (oe - od) * .16, oe], 4.2 * grosso)), ('metal', curva([fr, .5 * (fr + od) + (od - oe) * .16, od], 4.2 * grosso))]


def sapatos(p, sola=26., folga=7.):
    """sapato fechado: casca convexa do pé, um pouco maior, com sola"""
    import trimesh
    v, f = p.pele(); r = []
    for l in 'LR':
        w = sum((p.wp * (p.wi == p.ix[o])).sum(1) for o in (f'pe.{l}', f'artelhos.{l}')); q = v[(w > .5) & (p.a0[:, 2] < 92)]; c = q.mean(0); q = c + (q - c) * (1 + folga / 60.); q = np.vstack([q, q - G([0, 0, 1.]) * 4]); m = trimesh.convex.convex_hull(q); m = m.subdivide_to_size(16.); trimesh.smoothing.filter_laplacian(m, iterations=6); r.append(('sapato', (np.asarray(m.vertices, float), np.asarray(m.faces))))
    return r
P.CORES['sapato'] = ['#7C8790', '#525C66', '#363E47', '#23292F', '#121519']
