"""Cinco formas de tórax (82): a mesma pessoa, com a caixa deformada por fórmula; costelas e coluna em transparência. uso: i_formas.py normal | tonel | escavado | quilha | cifo"""
import sys, os
from elenco import *
from poses import *
from tronco import costelas, ESTERNO, NC, CLAV, VERT, DISCO
import cena, pe, maos
ESC = float(os.environ.get('ESC', 1.)); YB = 104.; so_ = lambda a, b, x: P.sobe(x, a, b)


def deforma(tipo, q, peso=1.):
    q = np.array(q, float); x, y, z = q.T; w = so_(1040, 1120, z) * (1 - so_(1392, 1446, z)) * peso
    if tipo == 'tonel':
        d = YB - y; q[:, 1] = y - w * .46 * d + w * 14; q[:, 0] = x * (1 + .05 * w); q[:, 2] = z + w * (.20 * d - 8); return q
    if tipo == 'escavado':
        f = np.clip((10 - y) / 50., 0, 1); a = np.where(z > 1226, 80., 44.); q[:, 1] = y + w * f * 74 * np.exp(-np.abs(x / 44.) ** 2.4) * np.exp(-((z - 1226) / a) ** 2); return q
    if tipo == 'quilha':
        f = np.clip((10 - y) / 50., 0, 1); q[:, 1] = y - w * f * (84 * np.exp(-np.abs(x / 38.) ** 1.35) * np.exp(-((z - 1256) / 88.) ** 2) - 18 * np.exp(-((np.abs(x) - 78) / 26.) ** 2) * np.exp(-((z - 1240) / 80.) ** 2)); return q
    if tipo == 'cifo':
        u = np.clip((z - 1010) / 420., 0, 1); s = np.sin(np.pi * u) ** 1.3; th = np.radians(17.) * s * peso; X, Y = x, y - 60; q[:, 0] = X * np.cos(th) - Y * np.sin(th) + peso * (54 * np.sin(np.pi * u) - 16 * u); q[:, 1] = 60 + X * np.sin(th) + Y * np.cos(th) + peso * 34 * np.sin(np.pi * np.clip((z - 1100) / 330., 0, 1)); q[:, 2] = z - peso * (18 * u + .17 * X * s); return q
    return q


def fundo(tipo):
    """sombra pintada no fundo do peito escavado"""
    def cor(c, T, A, sk): A = np.nan_to_num(A); k = .42 * np.exp(-np.abs(A[..., 0] / 34.) ** 2.4) * np.exp(-((A[..., 2] - 1218) / np.where(A[..., 2] > 1218, 74., 34.)) ** 2) * (A[..., 1] < 10); return (c * (1 - k[..., None] * np.float32([.42, .62, .70]))).astype(np.float32)
    return cor


def cenario(nome, W=560, H=640):
    tipo = nome; tras = tipo == 'cifo'; p = paciente(3); v = p.v0.astype(float); br = sum((p.wp * (p.wi == p.ix[f'{o}.{l}'])).sum(1) for o in ('braco', 'antebraco', 'mao') for l in 'LR'); br = br + (np.abs(v[:, 0]) > 230)
    p.v0 = deforma(tipo, v, np.ones(len(v))).astype(p.v0.dtype)
    if tipo == 'escavado' or tipo == 'quilha': pass
    if 'CORTE' in os.environ:
        import trimesh, json
        q = trimesh.Trimesh(p.v0, p.f, process=False).section(plane_origin=[0, 0, 1236], plane_normal=[0, 0, 1]); ls = [c for c in q.discrete if np.abs(c[:, 0].mean()) < 60]; c = max(ls, key=len); arq = '../pl/i82-cortes.json'; d = json.load(open(arq)) if os.path.exists(arq) else {}; d[tipo] = c[:, :2].round(1).tolist(); json.dump(d, open(arq, 'w')); print(tipo, len(ls), c.min(0).round(), c.max(0).round()); return
    de_pe(p, .14)
    for l, s in (('L', 1), ('R', -1)): membro(p, l, braco=G([s * .42, .62 if not tras else -.55, -1.]), antebraco=G([s * .35, .30 if not tras else -.3, -1.]))
    az = 57 if not tras else 180 - 10; e = np.radians(az); c = G([0 if not tras else 44, 10, 1240]) + G([np.cos(e), np.sin(e), 0]) * ({'tonel': 0, 'cifo': 6}.get(tipo, 26)); S = cena_(W, H, tuple(c), az, 4, 452); ele(S, p, (), oculos=False, cabelo=False, **({'mais': fundo(tipo)} if tipo == 'escavado' else {}))
    S.pinta(luz=LZ_); lv, A = pe.livre_de(S, 0)
    PC = [(costelas(12), 'osso'), (NC, 'cartilagem'), (ESTERNO, 'osso'), (VERT, 'osso'), (DISCO, 'cartilagem')] + ([(CLAV, 'osso')] if not tras else []); itens = []
    for ks, m in PC:
        for k in ks:
            try: vv, f = cena.malha(k)
            except Exception: continue
            vv = vv.astype(float) * G([1, .925, 1.]) + G([0, 70.8, 48.]); itens.append((k, m, leva_por(p, 'torax', deforma(tipo, vv)), f))
    fora = lambda A_: (1 - P.sobe(np.abs(np.nan_to_num(A_[..., 0])), 150, 172)); interno(S, p, itens, .40, onde=lambda A_: fora(A_).astype(np.float32), livre=(lv, A), linha=.8)
    cena.moldura(S.F, lados='cbed', amp=.03); S.salva('i82-' + nome, reduz=int(W * ESC))


if __name__ == '__main__':
    for n in sys.argv[1:]: cenario(n)
