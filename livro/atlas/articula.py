"""Articulações do braço: mede cotovelo, antebraço (pronação) e punho, avisa quando passam do que um braço de verdade alcança e escolhe a pose mais natural"""
import numpy as np
from pessoa import _palma
G = np.asarray; un = lambda v: G(v, float) / np.linalg.norm(v)
# limites (graus) usados no aviso; o confortável é o que a escolha da pose procura
LIM = dict(cotovelo=(0, 145), prono=(-92, 92), flexao=(-72, 78), desvio=(-36, 24)); BOM = dict(cotovelo=(18, 105), prono=(-55, 75), flexao=(-38, 34), desvio=(-20, 12))


def mede(p, l):
    """graus: cotovelo (0 = esticado), prono (+ palma para baixo com o cotovelo dobrado, - palma para cima, 0 = polegar para cima), flexao do punho (+ para a palma, - para o dorso), desvio (+ para o polegar, - para o mínimo); alto = quantos mm o cotovelo passa da linha entre o ombro e o punho; alca = fração do braço usada"""
    A, _ = p._fk(); s, c, w = (p.junta(f'{k}.{l}') for k in ('braco', 'antebraco', 'mao')); m = A[p.ix[f'mao.{l}']]; a, n = _palma(p, l); a, n = m @ a, m @ n; r = np.cross(a, n) if l == 'R' else np.cross(n, a)
    f, u = un(w - c), un(s - c); cot = 180 - np.degrees(np.arccos(np.clip(f @ u, -1, 1))); q = u - (u @ f) * f; k = np.linalg.norm(q); up = q / k if k > 1e-3 else r; pr = np.degrees(np.arctan2(-(n @ up), r @ up))
    x = (s + w) / 2; return dict(cotovelo=cot, prono=pr, flexao=np.degrees(np.arctan2(-(f @ n), f @ a)), desvio=np.degrees(np.arctan2(-(f @ r), f @ a)), alto=float((c - x)[2]), alca=float(np.linalg.norm(w - s) / (np.linalg.norm(c - s) + np.linalg.norm(w - c))))


def fora_do_limite(m):
    r = []
    for k, (a, b) in LIM.items():
        if k == 'prono' and m['cotovelo'] < 22: continue      # com o braço esticado o ombro ajuda a girar a mão
        if not a - 1 <= m[k] <= b + 1: r.append(f'{k} {m[k]:.0f}')
    return r


def confere(p, quem=''):
    """imprime só os braços fora do que é possível"""
    for l in 'LR':
        r = fora_do_limite(mede(p, l))
        if r: print('ARTICULAÇÃO', quem or p.tipo, l, ', '.join(r))


CORRIGE = True      # as poses antigas (toca, pousa, pinca) passam por aqui: só muda o que está fora do que um braço de verdade alcança
_dentro = False


def ante_bom(a, n, l, ante, folga=(-46, 42, -26, 17)):
    """direção do antebraço (cotovelo -> punho) mais perto de 'ante' que deixa o punho natural, para uma mão com dedos em 'a' e palma em 'n'"""
    a, n, f = un(a), un(n), un(ante); r = np.cross(a, n) if l == 'R' else np.cross(n, a); fa = f @ a; fl = np.degrees(np.arctan2(-(f @ n), fa)); dv = np.degrees(np.arctan2(-(f @ r), fa)); x = np.clip(fl if abs(fl) < 90 else np.sign(fl) * 80, folga[0], folga[1]); y = np.clip(dv if abs(dv) < 90 else np.sign(dv) * 80, folga[2], folga[3]); return un(a - np.tan(np.radians(x)) * n - np.tan(np.radians(y)) * r)


def ruim(p, l, parte=False):
    """está fora do possível?"""
    return bool([k for k in fora_do_limite(mede(p, l)) if not (parte and k.startswith(('cotovelo', 'prono')))])


BAIXO = .10         # peso para o cotovelo ficar abaixo da linha ombro-punho


def custo(m):
    c = 0.
    for k, (a, b) in BOM.items():
        x = m[k]; e = max(a - x, x - b, 0); w = dict(cotovelo=1., prono=.8 if m['cotovelo'] > 22 else .15, flexao=1.3, desvio=1.9)[k]; c += w * e + (400 if k in str(fora_do_limite(m)) else 0)
    return c + .25 * max(m['alto'], 0) + BAIXO * max(m['alto'] + 80, 0) + 260 * max(m['alca'] - .93, 0) + 120 * max(.55 - m['alca'], 0)


def pousa_bem(p, l, alvo, fora, dedos_para, cone=70, passo=14, cot=None, livre=None, conta=False, inclina=0., **k):
    """como elenco.toca, mas testa direções dos dedos (até 'cone' graus em volta de dedos_para) e lugares do cotovelo, e fica com a pose mais natural. livre(cotovelo xyz, punho xyz) -> mm de multa"""
    from elenco import _toca as toca
    n = un(fora); f = G(dedos_para, float); f = un(f - (f @ n) * n); t = np.cross(n, f); s = p.junta(f'braco.{l}'); v = un(G(alvo, float) - s); b = un(np.cross(v, [0, 0, 1.])) if abs(v[2]) < .98 else G([1., 0, 0]); z = np.cross(b, v); z = z if z[2] < 0 else -z; best = None; R0 = {o: p.R.get(o) for o in p.ossos if o.endswith('.' + l)}
    def tenta(g, h):
        q = np.cos(np.radians(g)) * f + np.sin(np.radians(g)) * t; q = q * np.sqrt(1 - inclina ** 2) + n * inclina; e = np.cos(np.radians(h)) * z + np.sin(np.radians(h)) * b
        falta = toca(p, l, alvo, n, q, e, **k); m = mede(p, l); c = custo(m) + .20 * abs(g) + 8 * max(falta, 0) + .10 * abs(h) + multa_escorco(p, l) + multa_tronco(p, l) + (0 if livre is None else livre(p.junta(f'antebraco.{l}'), p.junta(f'mao.{l}'))); return c, g, h, falta, m
    H = range(-80, 81, 20) if cot is None else [cot]
    L = sorted((tenta(g, h) for g in range(-int(cone), int(cone) + 1, passo) for h in H), key=lambda x: x[0]); c, g, h, _, _ = L[0]
    L2 = sorted((tenta(g + i, h + j) for i in (-7, 0, 7) for j in ((-10, 0, 10) if cot is None else (0,))), key=lambda x: x[0]); r = tenta(*L2[0][1:3])
    print('braço', l, 'custo', round(r[0], 1), 'dedos', r[1], 'cotovelo para', r[2], 'falta', r[3], {a: round(float(b), 2 if a == 'alca' else 0) for a, b in r[4].items()}); return r


def pinca_bem(p, l, alvo, eixo, palma, flex=None, polegar=(6., 12, 13, 15), giros=(range(-40, 41, 20), range(-20, 21, 20), range(-30, 31, 30)), extra=None, abre=2):
    """segura uma haste fina (lápis, caneta) com polegar e indicador em 'alvo'. eixo: do punho para os dedos; palma: para onde a palma olha; testa giros em volta disso e fica com o braço mais natural. Devolve (ponto da pinça, direção da haste até a base do indicador)"""
    from elenco import alcanca
    from pessoa import mao, dedos, rot
    flex = flex or {'indicador': (38, 40, 14), 'medio': (50, 52, 22), 'anelar': (60, 62, 30), 'minimo': (64, 66, 34)}; alvo = G(alvo, float); A0 = un(eixo); N0 = G(palma, float); N0 = un(N0 - (N0 @ A0) * A0); T0 = np.cross(A0, N0); s = p.junta(f'braco.{l}'); v = un(alvo - s); b = un(np.cross(v, [0, 0, 1.])); z = np.cross(b, v); z = z if z[2] < 0 else -z
    def tenta(y, t, r, h):
        M = rot((0, 0, 1), y) @ rot(T0, t) @ rot(A0, r); A, N = M @ A0, M @ N0; k = alvo - A * 120 - N * 30; e = np.cos(np.radians(h)) * z + np.sin(np.radians(h)) * b
        for _ in range(3): falta = alcanca(p, l, k, e); mao(p, l, A, N); dedos(p, l, flex, polegar, abre=abre); i, q = p.junta(f'indicador3.{l}', True), p.junta(f'polegar3.{l}', True); c = .5 * (i + q); k = alvo - (c - p.junta(f'mao.{l}'))
        web = .55 * p.junta(f'indicador1.{l}') + .45 * p.junta(f'polegar2.{l}') + (p.junta(f'indicador1.{l}') - p.junta(f'medio1.{l}')) * .45; d = un(web - c); m = mede(p, l)
        return custo(m) + .12 * abs(y) + .10 * abs(t) + .08 * abs(r) + .10 * abs(h) + multa_tronco(p, l) + 8 * max(falta, 0) + 90 * max(.62 - d[2], 0) + 60 * max(d[2] - .92, 0) + multa_escorco(p, l) + (0 if extra is None else extra(p)), (y, t, r, h), falta, m, c, d
    L = sorted((tenta(y, t, r, h) for y in giros[0] for t in giros[1] for r in giros[2] for h in (-50, -20, 10, 40)), key=lambda x: x[0]); q = tenta(*L[0][1])
    print('pinça', l, 'custo', round(q[0], 1), 'giros', q[1], 'falta', round(float(q[2]), 1), {a: round(float(b), 2 if a == 'alca' else 0) for a, b in q[3].items()}, 'haste', q[5].round(2)); return q[4], q[5]


def multa_tronco(p, l):
    """mm de braço dentro do próprio tronco, e cotovelo do lado de quem olha escondido atrás dele: os dois fazem a manga parecer cortada"""
    J = p.junta; E = [J(k) for k in ('pelve', 'lombar', 'torax', 'torax2', 'pescoco')]; k = .88 if p.sexo == 'female' else 1.; ra, rb = 200. * k, 164. * k; lat = un(J('braco.L') - J('braco.R')); s, c, w = J(f'braco.{l}'), J(f'antebraco.{l}'), J(f'mao.{l}'); m = 0.
    for q, pe_ in [(s + (c - s) * t, .8) for t in (.6, .8, 1.)] + [(c + (w - c) * t, 1.) for t in (.25, .5, .75, 1.)]:
        b = 9.
        for i, (x, y) in enumerate(zip(E[:-1], E[1:])):
            u = y - x; t = float((q - x) @ u / (u @ u))
            if (i == 0 and t < -.6) or (i == 3 and t > 1.): continue
            d = q - x - u * np.clip(t, 0, 1); ax = un(u); la = un(lat - (lat @ ax) * ax); b = min(b, float(np.hypot(d @ la / ra, d @ np.cross(ax, la) / rb)))
        m += pe_ * 130 * max(1 - b, 0)
    if OLHO is not None and (s - J('braco.R' if l == 'L' else 'braco.L')) @ OLHO > 90:
        g = c - J('torax'); fora = np.linalg.norm(g - (g @ OLHO) * OLHO - un(E[4] - E[1]) * (g @ un(E[4] - E[1]))); m += .9 * max(60 - g @ OLHO, 0) * float(np.clip((210 * k - fora) / 60, 0, 1))
    return m


def nao_tapa(p, l, pts, raio=95., peso=1.3):
    """para livre=: o braço não passa na frente destes pontos (rosto, foco do exame)"""
    def g(c, w):
        s = p.junta(f'braco.{l}'); m = 0.
        for q in pts:
            for a, b in ((s, c), (c, w)):
                A, B, Q = (v - (v @ OLHO) * OLHO for v in (a, b, G(q, float))); t = float(np.clip((Q - A) @ (B - A) / max((B - A) @ (B - A), 1.), 0, 1)); d = np.linalg.norm(A + (B - A) * t - Q); m += peso * max(raio - d, 0) * ((a + (b - a) * t - q) @ OLHO > -20)
        return m
    return g


def fora_de(sol, raio=40., peso=1.2):
    """para livre=: o antebraço não entra neste corpo (Solido do paciente)"""
    def g(c, w):
        u = un(w - c); a = un(np.cross(u, [0, 0, 1.]) if abs(u[2]) < .95 else np.cross(u, [1., 0, 0])); b = np.cross(u, a); P_ = [c + (w - c) * t + raio * (np.cos(h) * a + np.sin(h) * b) for t in (.0, .2, .4, .6, .8) for h in np.linspace(0, 2 * np.pi, 7)[:-1]]
        P_ = G(P_); _, j = sol.K.query(P_); return peso * float(np.clip(-((P_ - sol.v[j]) * sol.n[j]).sum(1), 0, 60).sum())
    return g


def junto(*fs): return lambda c, w: sum(f(c, w) for f in fs)


# ---------------------------------------------------------------- corpo inteiro: pernas, pescoço e escorço
OLHO = None          # direção de quem olha; com ela, a escolha da pose evita antebraço apontado para o leitor (vira um toco)


def olha(S):
    """avisa a câmera da cena para pousa_bem e pinca_bem"""
    global OLHO; OLHO = un(S.vi.o)


def escorco(p, l, o=None):
    """fração do comprimento que aparece no desenho: braço, antebraço, mão (1 = de lado inteiro, 0 = apontado para quem olha)"""
    o = OLHO if o is None else o; s, c, w = (p.junta(f'{k}.{l}') for k in ('braco', 'antebraco', 'mao')); m = p.junta(f'medio2.{l}'); return tuple(float(np.sqrt(max(1 - (un(b - a) @ o) ** 2, 0))) for a, b in ((s, c), (c, w), (w, m)))


def multa_escorco(p, l):
    if OLHO is None: return 0.
    b, f, m = escorco(p, l); return 170 * max(.80 - f, 0) + 60 * max(.55 - m, 0) + 60 * max(.50 - b, 0)


def mede_perna(p, l):
    """graus: quadril (flexão +), abre (+ para fora), joelho (0 = esticado), torto = desvio do plano de dobra do joelho, pe (90 = neutro)"""
    A, _ = p._fk(); h, k, t = (p.junta(f'{n}.{l}') for n in ('coxa', 'perna', 'pe')); B = A[p.ix['pelve']]; C = A[p.ix[f'coxa.{l}']]; s = 1 if l == 'L' else -1; u = B.T @ un(k - h); c = un(k - h); f = un(t - k); q = f - (f @ c) * c; jo = np.degrees(np.arccos(np.clip(c @ f, -1, 1))); post = C @ G([0, 1., 0]); post = un(post - (post @ c) * c)
    to = np.degrees(np.arccos(np.clip(un(q) @ post, -1, 1))) if jo > 14 else 0.; a = un(A[p.ix[f'pe.{l}']] @ un(G([s * .30, -.955, 0]))); return dict(quadril=np.degrees(np.arctan2(-u[1], -u[2])), abre=np.degrees(np.arcsin(np.clip(s * u[0], -1, 1))), joelho=jo, torto=to, pe=np.degrees(np.arccos(np.clip(a @ -f, -1, 1))))


def mede_pescoco(p):
    """graus da cabeça em relação ao tórax: gira, tomba, dobra (+ para a frente)"""
    A, _ = p._fk(); R = A[p.ix['torax2']].T @ A[p.ix['cabeca']]; f = R @ G([0, -1., 0]); u = R @ G([0, 0, 1.]); return dict(gira=np.degrees(np.arctan2(f[0], -f[1])), tomba=np.degrees(np.arcsin(np.clip(u[0], -1, 1))), dobra=np.degrees(np.arctan2(-u[1], u[2])))


LIMP = dict(quadril=(-28, 128), abre=(-38, 52), joelho=(-4, 145), torto=(0, 38), pe=(62, 152)); LIMC = dict(gira=(-82, 82), tomba=(-44, 44), dobra=(-68, 62))


def relatorio(p, o=None, parte=False):
    """lista de avisos de uma pessoa (vazia = tudo dentro do natural). parte: só um antebraço ou uma perna no quadro"""
    r = []
    for l in 'LR':
        m = mede(p, l); x = [t for t in fora_do_limite(m) if not (parte and t.startswith(('cotovelo', 'prono')))]
        if o is not None and not parte: b, f, h = escorco(p, l, un(o)); x += [f'antebraço encurtado {f:.2f}'] * (f < .45)
        if m['alto'] > 60 and not parte: x.append(f"cotovelo alto {m['alto']:.0f} mm")
        if x: r.append(f'braço {l}: ' + ', '.join(x))
        if not parte:
            m = mede_perna(p, l); x = [f'{k} {m[k]:.0f}' for k, (a, b) in LIMP.items() if not a - 1 <= m[k] <= b + 1]
            if x: r.append(f'perna {l}: ' + ', '.join(x))
    if not parte:
        m = mede_pescoco(p); x = [f'{k} {m[k]:.0f}' for k, (a, b) in LIMC.items() if not a - 1 <= m[k] <= b + 1]
        if x: r.append('pescoço: ' + ', '.join(x))
    return r


def assenta(p, l, z, alvo, fora, dedos_para, sobra=.8, volta=5, **k):
    """mão aberta pousada em um tampo plano na altura z: a mesma pousa_bem, e depois sobe ou desce até o ponto mais baixo da mão encostar, sem afundar. Devolve quantos mm a mão ainda entra (0 = nada)"""
    w = sum((p.wp * (p.wi == i)).sum(1) for n, i in p.ix.items() if n.endswith('.' + l) and n.split('.')[0].rstrip('123') in ('mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')) > .6; f0 = k.pop('folga', 16); r = pousa_bem(p, l, alvo, fora, dedos_para, folga=f0, **k)
    from elenco import _toca as toca
    n = un(fora); f = G(dedos_para, float); f = un(f - (f @ n) * n); t = np.cross(n, f); s = p.junta(f'braco.{l}'); v = un(G(alvo, float) - s); b = un(np.cross(v, [0, 0, 1.])) if abs(v[2]) < .98 else G([1., 0, 0]); zz = np.cross(b, v); zz = zz if zz[2] < 0 else -zz; q = np.cos(np.radians(r[1])) * f + np.sin(np.radians(r[1])) * t; e = np.cos(np.radians(r[2])) * zz + np.sin(np.radians(r[2])) * b; fo = f0
    for _ in range(volta):
        d = z + sobra - float(np.asarray(p.pele()[0])[w][:, 2].min())
        if abs(d) < .4: break
        fo += d; toca(p, l, alvo, n, q, e, folga=fo, **{a: c for a, c in k.items() if a in ('flex', 'polegar', 'abre', 'ponta')})
    print('  assentada: folga', round(fo, 1), 'sobra', round(-d + sobra, 1)); return max(d - sobra, 0)


def no_tampo(S, centro, tam, folga=1., nome='TAMPO', pele=True):
    """quem atravessa um tampo (caixa centro, tamanho): por pessoa e osso, quantos pontos estão dentro e quantos mm o mais fundo entra a partir de cima"""
    c, t = G(centro, float), G(tam, float) / 2; r = 0
    for k in S.cam:
        p = k['p']
        if p is None: continue
        cam = k['cam']; V, N = np.asarray(cam.V), cam.nomes; F, I = np.asarray(cam.F), np.asarray(cam.P); B = np.asarray(p.pele()[0]); from scipy.spatial import cKDTree; T = cKDTree(B); ossos = [n for n, i in sorted(p.ix.items(), key=lambda x: x[1])]
        for j, nm in enumerate(N):
            v = np.unique(F[I == j]); q = V[v]; d = np.abs(q - c); m = (d < t - folga).all(1)
            if not m.any(): continue
            fundo = (c[2] + t[2] - q[m][:, 2]).max(); _, i = T.query(q[m]); w = p.wi[i, p.wp[i].argmax(1)]; o = sorted({[n for n, x in p.ix.items() if x == a][0] for a in np.unique(w)}); print('NO', nome, p.tipo, nm, m.sum(), 'pontos, até', round(float(fundo), 1), 'mm:', ' '.join(o)[:160]); r += int(m.sum())
    if not r: print('livre:', nome)
    return r


def manga_no_tampo(S, centro, tam, folga=1.2, fundo=95.):
    """a manga e o antebraço pousam no tampo: o pano que passaria por dentro da mesa fica achatado em cima dela, como na vida real"""
    from scipy.spatial import cKDTree
    c, t = G(centro, float), G(tam, float) / 2; topo = c[2] + t[2]
    for k in S.cam:
        p = k['p']
        if p is None or 'mao.L' not in p.ix: continue
        cam = k['cam']; V = np.asarray(cam.V); m = (np.abs(V[:, 0] - c[0]) < t[0] + 2) & (np.abs(V[:, 1] - c[1]) < t[1] + 2) & (V[:, 2] < topo + folga) & (V[:, 2] > topo - fundo); i = np.nonzero(m)[0]
        if not len(i): continue
        B = np.asarray(p.pele()[0]); _, j = cKDTree(B).query(V[i]); w = p.wi[j, p.wp[j].argmax(1)]; br = {x for n, x in p.ix.items() if n.split('.')[0].rstrip('123') in ('braco', 'antebraco', 'mao', 'polegar', 'indicador', 'medio', 'anelar', 'minimo')}; i = i[np.isin(w, list(br))]; cam.V[i, 2] = topo + folga


def refaz(p, l, alvo, fora, dedos_para, r, **k):
    """repete a pose achada por pousa_bem (r) mudando só a folga ou os dedos"""
    from elenco import _toca as toca
    n = un(fora); f = G(dedos_para, float); f = un(f - (f @ n) * n); t = np.cross(n, f); s = p.junta(f'braco.{l}'); v = un(G(alvo, float) - s); b = un(np.cross(v, [0, 0, 1.])) if abs(v[2]) < .98 else G([1., 0, 0]); zz = np.cross(b, v); zz = zz if zz[2] < 0 else -zz
    return toca(p, l, alvo, n, np.cos(np.radians(r[1])) * f + np.sin(np.radians(r[1])) * t, np.cos(np.radians(r[2])) * zz + np.sin(np.radians(r[2])) * b, **k)


def livre_caixa(*caixas, raio=46., peso=.9):
    """para pousa_bem(livre=): multa o antebraço (com a manga, raio em mm) que passa perto demais de uma caixa (centro, tamanho)"""
    cx = [(G(c, float), G(t, float) / 2) for c, t in caixas]
    def f(cot, pun):
        q = G(cot, float) + (G(pun, float) - G(cot, float)) * np.linspace(0, 1.0, 14)[:, None]; m = 0.
        for c, t in cx: d = np.abs(q - c) - t; r = np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(d.max(1), 0); m = max(m, float((raio - r).max()))
        return peso * max(m, 0.)
    return f
