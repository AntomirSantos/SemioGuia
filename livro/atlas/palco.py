"""Palco: uma cena com uma ou mais pessoas, objetos e cabelo de fios, com a mesma luz para todos (sombra de um sobre o outro) e o mesmo traço."""
import sys, os, time, json; from vestir import *; import cena, luz as LZ, cabelo_pinta as CP, corpo_mulher as CM, rende as cy
from pelos import pelos
AT = os.path.dirname(os.path.abspath(__file__)); FI = os.path.join(AT, '..', 'rostos'); PL = os.path.join(AT, '..', 'pl')


FINO = float(os.environ.get('FINO', 2))      # pinta maior e reduz no fim: contorno sem serrilha, cabelo e barba fio a fio


class Palco:
    def __init__(s, W, H, centro, direita, cima, larg, semente=7, fino=None):
        s.k = FINO if fino is None else fino; W, H = int(round(W * s.k)), int(round(H * s.k)); s.W, s.H, s.cfg = W, H, (centro, direita, cima, larg); s.vi = Vista(centro, direita, cima, larg, W, H); s.F = P.Folha(W, H, semente); s.cam, s.fios, s.t0 = [], [], time.time(); s.e = W / 1300

    def pessoa(s, p, cam, cor_fio=None, fios=None, **k):
        """fios: (X, esp, pelo) já na pose. k vai para a pintura (some, corpele, tecido...)"""
        s.cam.append(dict(p=p, cam=cam, k=k)); 
        if fios is not None: s.fios.append((len(s.cam) - 1, fios, cor_fio or 'mulher')); p.fio = True
        return s

    def objeto(s, nome, v, f, cor, suave=0, **k):
        """mesa, maca, cadeira, régua: cor é o nome de uma paleta"""
        c = Camada(); [c.junta(q[0], q[1], q[2], suave, *q[3:4]) for q in (v if isinstance(v, list) else [(nome, v, f)])]; s.cam.append(dict(p=None, cam=c.fecha(), cor=cor, k=k)); return s

    def pinta(s, luz=True, amostras=16, peso=.5, lado=None, foco=None, some=None, escala=.6, am_fio=18, lapis=.07, hachura=.13):
        if os.environ.get('FURO'): s.furos(); sys.exit()
        vs = [Vista(*s.cfg, s.W, s.H) for _ in s.cam]; Zs = [np.where(np.isfinite(z), z, -1e9) for z in (v.raios(c['cam'])[0] for v, c in zip(vs, s.cam))]; topo = np.max(Zs, 0); lado = LZ.lado_da_luz(s.vi) if lado is None else lado; T = None
        if luz: T = s._luz(amostras, lado, foco, escala)
        s.Z = np.where(topo > -1e8, topo, np.nan)
        for i, (v, c, z) in enumerate(zip(vs, s.cam, Zs)):
            vis = (z > topo - .6) & (z > -1e8); k = dict(c['k']); so = k.pop('some', some); cena.TOM.clear(); cena.TOM['lado'] = lado
            if T is not None: cena.TOM.update(T=T, peso=k.pop('peso', peso))
            if c['p'] is not None:
                p = c['p']; k.setdefault('lapis', lapis); k.setdefault('hachura', hachura); k.setdefault('sombra', 0. if luz else .2)
                if p.tipo == 'mulher': v.frente = float(-(p._fk()[0][p.ix['cabeca']].T @ v.o)[1])      # 1 = rosto de frente para quem olha
                if p.tipo == 'mulher': k.setdefault('corpele', (CM.couro_preso if getattr(p, 'cabelo', '') == 'preso' else CM.couro)(v))
                mais, onde = k.pop('mais', None), k.pop('couro_onde', None)
                if onde is not None and k.get('corpele') is not None: k['corpele'] = (lambda g: lambda c, T, A, sk: (lambda w: c * (1 - w) + g(c, T, A, sk) * w)(onde(A)[..., None]))(k['corpele'])
                if mais is not None: import maos; k['corpele'] = maos.soma(k.get('corpele'), mais)
                pinta(s.F, v, p, c['cam'], vis=vis, some=so, **k)
            else:
                Z, N, I = cena.mapas(v, c['cam'], max(1, int(1.6 * s.e))); cor = c['cor']
                if (I >= 0).any(): cena.pinta(s.F, v, Z, N, I, c['cam'].nomes, cor if callable(cor) else (lambda n, cor=cor: cor), vis=vis, some=so, lapis=k.get('lapis', .10), hachura=k.get('hachura', .16), linha=k.get('linha', .75), quina=k.get('quina', .5), forca_oc=.5, corfun=(lambda c, T, A=v.A, g=k['corfun']: g(c, T, A)) if 'corfun' in k else None)
        cena.TOM.clear(); ms = [(c['cam'].v[j], c['cam'].f[j] - o) for c in s.cam for j, o in enumerate(np.cumsum([0] + [len(x) for x in c['cam'].v])[:-1])]
        for i, (X, esp, pelo), cor in s.fios:
            im = CP.renderiza(s.vi, X, ms, esp, cor=cor, lado=lado, pelo=pelo, amostras=am_fio); s.vi.A = vs[i].A; so = s.cam[i]['k'].get('some', some); so = so if getattr(s.cam[i]['p'], 'cabelo', '') != 'preso' else (1. if so is None else so) * CM.fora_da_orelha(vs[i]); CP.poe(s.F, s.vi, im, some=so, sombra=.14, tinta=.34 if getattr(s.cam[i]['p'], 'cabelo', '') == 'preso' else .62, raiz=CM.raiz_presa(vs[i], s.cam[i]['cam']) if getattr(s.cam[i]['p'], 'cabelo', '') == 'preso' else None, fios=X[:len(X) - pelo] if pelo < len(X) else None, cor=cor)
        return s

    def furos(s, fundo=70.):
        """só mede: em quantos mm² a roupa de baixo do médico aparece na frente do jaleco que devia cobri-la"""
        w, h = int(s.W / s.k), int(s.H / s.k); tudo = np.max([np.where(np.isfinite(z), z, -1e9) for z in (Vista(*s.cfg, w, h).raios(c['cam'])[0] for c in s.cam)], 0)
        for q, c in enumerate(s.cam):
            cam = c['cam']; no = np.array([n.split('.')[0] for n in cam.nomes])
            if 'jaleco' not in no: continue
            so = lambda k: (lambda m: Vista(*s.cfg, w, h).raios(m))(type('M', (), dict(V=cam.V, F=cam.F[np.isin(no[cam.P], k)], N=cam.N, A=cam.A, B=cam.B, P=cam.P[np.isin(no[cam.P], k)]))()); z1 = so(['pijama', 'calca'])[0]; z2, n2, _ = so(['jaleco']); m = np.isfinite(z1) & np.isfinite(z2) & (z1 > tudo - .6) & (z2 > z1 - fundo) & (z2 < z1) & (n2[..., 2] > .15); mm = s.cfg[3] / w
            print('FURO', ' '.join(sys.argv), 'camada', q, 'px', int(m.sum()), 'mm2', round(float(m.sum()) * mm * mm), 'onde', [tuple(np.round(np.array(np.nonzero(m))[::-1].mean(1) / (w, h), 2).tolist())] if m.any() else '', flush=True)
            if os.environ.get('FURO') != '1': import cv2; im = np.full((h, w, 3), 255, np.uint8); im[tudo > -1e8] = 205; im[np.isfinite(z2) & (z2 > tudo - .6)] = (240, 225, 210); im[np.isfinite(z1) & (z1 > tudo - .6)] = (170, 110, 70); im[m] = (0, 0, 255); cv2.imwrite(os.path.join(PL, f"furo-{'_'.join(sys.argv[1:])}.png"), im)

    def _luz(s, amostras, lado, foco, escala):
        nomes, vv, ff = [], [], []; escala = escala / max(1., s.k); w, h = int(s.W * escala), int(s.H * escala); bpy, sc = cy._limpa(); v2 = Vista(*s.cfg, w, h); cy.camera(bpy, sc, v2, w, h); ce = s.vi.c if foco is None else np.asarray(foco, float); k = max(1., s.vi.mm * s.W / 900.); LZ.estudio(bpy, sc, s.vi, ce, lado=lado, forca=k ** 2, longe=k)
        pele = LZ._mat(bpy, 'pele', (.80, .80, .80), .35, .5, .35); pano = LZ._mat(bpy, 'pano', (.80, .80, .80), 0, .85, .1); olho = LZ._mat(bpy, 'olho', (.86, .86, .86), 0, .15, .5)
        for q, c in enumerate(s.cam):
            o = 0
            for i, nm in enumerate(c['cam'].nomes): v, f = c['cam'].v[i], c['cam'].f[i] - o; cy.malha(bpy, sc, f'{q}{nm}', v, f, pele if nm == 'pele' else olho if nm.startswith('olho') else pano); o += len(v)
        for i, (X, esp, pelo), cor in s.fios: n = len(X) - pelo; cy.fios(bpy, sc, f'cab{i}', X[:n:2], max(.115, .27 * s.vi.mm), .035, LZ._mat(bpy, f'fio{i}', (.10, .07, .05) if cor != 'medico' else (.35, .34, .33), 0, .6, .2), None, esp[:n:2] * 1.4) if n > 0 else None
        return LZ.tom_do_render(bpy, sc, s.vi, amostras)

    def salva(s, nome, reduz=900):
        c = nome if '/' in nome else os.path.join(PL, nome + os.environ.get('SUFP', '') + '.png'); im = acaba(s.F, c, reduz=reduz); grava_camera(c, s.vi); print(os.path.basename(c), im.shape[1], im.shape[0], round(time.time() - s.t0, 1), 's', flush=True); return im


def leva_osso(p, X, osso='cabeca'):
    """leva fios (repouso) junto com um osso"""
    A, b = p._fk(); i = p.ix[osso]; return (X.reshape(-1, 3) @ A[i].T + b[i]).reshape(X.shape).astype(np.float32)


def fios_de(p, qual='solto', osso='cabeca'):
    """cabelo guardado + sobrancelhas e cílios, na pose"""
    p.cabelo = qual; q = np.load(os.path.join(FI, f'fios_{qual}.npz')); X, esp = q['X'], q['esp']; k_ = int(q['soltos']) if 'soltos' in q.files and getattr(p, 'sem_penugem', False) else 0; X, esp = X[:len(X) - k_], esp[:len(X) - k_]; Xp, ep = pelos(p, tipo='perfil' if getattr(p, 'perfil', 0) else p.tipo, n=620 if getattr(p, 'perfil', 0) else 460); return np.concatenate([leva_osso(p, X, osso), leva_osso(p, Xp)]), np.concatenate([esp, ep]), len(Xp)
