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


def solto(p, l, abre=.17, frente=.05):
    """braço solto ao lado do corpo, mão meio fechada (de pé)"""
    s = 1 if l == 'L' else -1; membro(p, l, braco=(s * abre, frente, -1), antebraco=(s * abre * .6, frente - .21, -1)); mao(p, l, (s * .03, -.12, -1), (-s * .92, .30, 0)); dedos(p, l, {'indicador': (14, 20, 10), 'medio': (18, 26, 13), 'anelar': (22, 30, 15), 'minimo': (25, 32, 16)}, (10, 8, 8, 0)); return p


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
def ele(S, p, roupas=('calca',), oculos=True, so=None, **k): k.setdefault('tecido', lambda n: 'calca_ele' if n in ('calca', 'short') else 'camisa_ele' if n == 'camiseta' else None); return S.pessoa(p, veste_personagem(p, roupas, armacao=oculos, so=so), **k)


def ela(S, p, roupas=('regata', 'legging'), cabelo='preso', so=None, **k):
    cam, _ = veste_pano(p, list(roupas), so=so); fs = fios_de(p, cabelo) if cabelo else None; k.setdefault('tecido', lambda n: n if n in P.CORES else None); return S.pessoa(p, cam, 'mulher', fs, **k)


def dr(S, p, roupas=('pijama', 'calca'), so=None, **k): return S.pessoa(p, veste_personagem(p, roupas, so=so), **k)


def so_braco(l, desde=-.6):
    """para mostrar só o braço e a mão do examinador: corta acima do cotovelo"""
    def f(p):
        o = p.ix[f'braco.{l}']; h, t = p.cab[o], p.cau[o]; d = (t - h) / np.linalg.norm(t - h); s = (p.a0 - h) @ d / np.linalg.norm(t - h); w = np.zeros(len(p.a0))
        for i, n in enumerate(p.ossos):
            if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo'): w += (p.wp * (p.wi == i)).sum(1)
        return (w > .5) & (s > desde)
    return f


def anota(nome, **k): json.dump({a: (np.asarray(b, float).round(1).tolist()) for a, b in k.items()}, open(os.path.join(PL, nome + '-pts.json'), 'w'))


LZ_ = os.environ.get('LUZ', '1') == '1'; ESC = float(os.environ.get('ESC', 1.))


def cena_(W, H, centro, az, el, larg, semente=7): r, u = olha(az, el); return Palco(int(W * ESC), int(H * ESC), centro, r, u, larg, semente)
