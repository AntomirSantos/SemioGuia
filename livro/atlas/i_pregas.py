"""Pregas de pele em close: 29 (a prega que demora a voltar), 46 (sinal de Stemmer). uso: i_pregas.py i29a i29b i46a i46b"""
from poses import *
import pe
q = sys.argv[1]; un = lambda v: G(v, float) / np.linalg.norm(v)


def prega(p, c, n, u, T, H, comp, puxa=42., lim=26.):
    """levanta uma prega de pele: c e n em repouso, u = do polegar para o indicador, T = espessura, H = altura, comp = comprimento da crista"""
    n = un(n); u = G(u, float); u = un(u - (u @ n) * n); w = np.cross(n, u); r = p.a0.astype(float) - c; du, dw, dn = r @ u, r @ w, r @ n; m = (np.abs(du) < puxa * 2.6) & (np.abs(dw) < comp * 1.6) & (np.abs(dn) < lim)
    s = np.abs(du[m]); sg = np.sign(du[m]); R = T / 2; q1 = np.pi * R / 2; s1 = q1 + H - R; x = np.where(s < q1, R * np.sin(s / R), np.where(s < s1, R, R + (s - s1))); y = np.where(s < q1, H - R + R * np.cos(s / R), np.where(s < s1, H - (s - q1) - R, 0.)); y = np.maximum(y, 0)
    fora = s - x; fora = np.where(s > s1, (s1 - R) * np.exp(-(s - s1) / puxa), fora); x = s - fora; base = np.exp(-((s - s1) / (R * .9)) ** 2); x = x + base * R * .22 * (s < s1); y = y + base * R * .20
    f = 1 - P.sobe(np.abs(dw[m]), comp * .22, comp * .78); f = f * f * (3 - 2 * f) if True else f; v = p.v0.astype(float); d = (sg * x - du[m])[:, None] * u + y[:, None] * n; v[m] += d * f[:, None]; p.v0 = v.astype(np.float32); p.T = None; return p


def osso_dir(p, osso, d): A, b = p._fk(); return un(A[p.ix[osso]] @ G(d, float))


if q in ('i29a', 'i29b', 'i29z'):      # z: a cena com a pessoa; a: a prega na pinça; b: a prega solta que ainda está de pé
    p = paciente(NV); de_pe(p, 0); z0 = 1352.; m = (np.hypot(p.a0[:, 0] + 78, p.a0[:, 2] - z0) < 5) & (p.a0[:, 1] < 0); c = p.a0[m].mean(0).astype(float); n = un(G([-.30, -.92, .26])); H = 21. if q == 'i29b' else 26.; prega(p, c, n, (0, 0, 1), 15., H, 46.)
    topo = na_pele(p, c); N = osso_dir(p, 'torax2', n); U = osso_dir(p, 'torax2', (0, -.1, 1)); S = cena_(520, 760, topo + G([40, 60, 40]), -48, 4, 560) if q == 'i29z' else cena_(560, 560, topo - N * 14 + U * 4, -66, 6, 176)
    idoso(S, p, (), oculos=False)
    d = medico(NV); al = topo - N * (10 if q != 'i29b' else -40); pinca(d, 'R', al, -N * 1. + U * -.10, U, aberta=1.10 if q != 'i29b' else 1.75, antebraco=(.05, .90, .42), braco=(.05, .85, -.2), frente=(0, 1)); so_antebraco(S, d, 'R', .0)
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.045); anota(q, prega=topo, base=topo - N * H, clav=na_pele(p, G([-80, -38, 1392]))); S.salva(q, reduz=520 if q == 'i29z' else 560)

def pe_stemmer(normal):
    """pé esquerdo com a prega no dorso do segundo dedo, ou inchado como no linfedema"""
    p = paciente(NV); k = pe.PES['male']; ed = un(G([.335, -.942, 0])); base = G([243.5, -113., 0]) - ed * 25.; m = (np.hypot(p.a0[:, 0] - base[0], p.a0[:, 1] - base[1]) < 2.2); z = p.a0[m]; z = z[z[:, 2] > z[:, 2].max() - 3]; c = z.mean(0).astype(float); n = un(G([0, -.30, 1.])); pe.esculpe(p, 'L')
    if normal: prega(p, c, n, -ed, 4.8, 11., 15., puxa=8., lim=9.)
    else:
        from gente import normais
        a = p.a0.astype(float); v = p.v0.astype(float); X, Y, Z = a[:, 0], a[:, 1], a[:, 2]; mm_ = (X > 40) & (Z < 420); t = (X + k['eixo']) * .335 - Y * .942; N_ = normais(v, p.f); peito = P.sobe(Z, 14, 40) * np.exp(-((t - 34) / 46.) ** 2); dedos_ = P.sobe(t, 78, 100) * P.sobe(Z, 3, 13); perna = P.sobe(Z, 60, 130); v += np.where(mm_, 19. * peito + 3.4 * dedos_ + 13. * perna + 4. * P.sobe(Z, 8, 30) * (1 - P.sobe(Z, 60, 130)), 0)[:, None] * N_; p.v0 = v.astype(np.float32)
    de_pe(p, .10); apoia(p, 0); return p, c, n, ed, k


if q in ('i46a', 'i46b'):
    p, c, n, ed, k = pe_stemmer(q == 'i46a'); topo = na_pele(p, c); N = osso_dir(p, 'artelhos.L', n); D_ = osso_dir(p, 'artelhos.L', ed); lat = un(np.cross(N, D_)); lat = lat * np.sign(lat[0]); S = cena_(620, 560, topo + G([0, 74, 26]), -72, 34, 292); ele(S, p, (), oculos=False, so=lambda p: (p.a0[:, 0] > 0) & (p.a0[:, 2] < 460), mais=pe.detalhes(p, S.vi.mm))
    d = medico(NV); al = topo - N * (4.5 if q == 'i46a' else -3.); pinca(d, 'R', al, -N * 1. - lat * .30, -D_, aberta=.32 if q == 'i46a' else 1.0, antebraco=(-.62, .10, -.72), braco=(-.5, .1, -.8), frente=(-1, 0)); so_antebraco(S, d, 'R', .0)
    S.pinta(luz=LZ_); chao_som(S, [p], [tuple(p.junta('pe.L')[:2]) + (70,), tuple(topo[:2]) + (60,)]); cena.moldura(S.F, lados='cbed', amp=.045); anota(q, dedo=topo, dorso=p.junta('pe.L')); S.salva(q, reduz=620)

if q in ('p29a', 'p29b'):              # de perto: as duas polpas levantam a prega; soltas, ela continua de pé
    from ponta import *
    a = q == 'p29a'; T, H = (13., 27.) if a else (15., 21.); S = Palco(560, 560, G([0, -6., 17.]), G([1., 0, 0]), un(G([0, .36, .93])), 122); S.objeto('pele', [('pele', *pano_pele(T, H, 34., larg=(200., 330.), passo=.8))], None, 'pele', corfun=manchas_idade())
    for s, nome in ((-1, 'indicador'), (1, 'polegar')):
        ang = (.24 if s < 0 else .34) + (0 if a else .16); e = un(G([-s * np.sin(ang), .22, -np.cos(ang)])); do = G([s * .80, -.62, 0]); al = G([s * (T / 2 - .4), -5., H * .52]) if a else G([s * 27., -5., H * .52 + 26.]); poe_na_cena(S, nome, al, e, do, esc=1.04 if s < 0 else 1.20, atras=80., curva_=14.)
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva(q, reduz=560)

if q in ('p46a', 'p46b'):              # de perto, o segundo dedo do pé de lado: a pele sobe na pinça (normal) ou não se deixa pegar (linfedema)
    from ponta import *
    a = q == 'p46a'; V, F, A = dedo_longo(46., 420, 170); U0 = UN = unha('normal'); k = np.array([.98, 1., 1.02]) if a else np.array([1.46, 1.0, 1.62]); Vn, Fn, An = U0; T, H, u0 = 8.4, 17., 10.
    if a:                              # prega no dorso, atravessada
        c_ = A[:, 2] / np.maximum(np.hypot(A[:, 0], A[:, 2]), 1e-6); f = P.sobe(c_, .10, .62); du = A[:, 1] - u0; s = np.abs(du); R = T / 2; q1 = np.pi * R / 2; s1 = q1 + H - R; x = np.where(s < q1, R * np.sin(s / R), np.where(s < s1, R, R + (s1 - R) * 0 + (s - s1) + 0)); z = np.where(s < q1, H - R + R * np.cos(np.minimum(s, q1) / R), np.where(s < s1, H - (s - q1) - R, 0)); z = np.maximum(z, 0); fora = np.where(s >= s1, s - x, 0) * np.exp(-(s - s1) / 9.); x = np.where(s >= s1, s - fora, x); b = np.exp(-((s - s1) / (R * 1.1)) ** 2); z = z + b * R * .3; V = V.copy(); V[:, 1] += (np.sign(du) * x - du) * f * (np.abs(du) < 34); V[:, 2] += z * f
    else: V = V.copy(); V[:, 2] += 2.2 * np.exp(-((A[:, 1] - 4) / 26.) ** 2) * (A[:, 2] > 0); V[:, 0] *= 1 + .10 * P.sobe(A[:, 1], 30, 52)
    S = Palco(560, 560, G([0, 14., 13.]), G([0, 1., 0]), un(G([-.24, 0, .97])), 92); S.objeto('pele', [('dedo', V * k, F, A)], None, 'pele', corfun=pinta_pele_dedo('normal')); S.objeto('unha', [('unha', Vn * k, Fn, An)], None, 'unha', corfun=pinta_unha('normal')); dz = 7.0 * k[2] + (0 if a else 2.0)
    for s_, nome in ((-1, 'indicador'), (1, 'polegar')):
        ang = .10 if s_ < 0 else .16; e = un(G([-.16, -s_ * np.sin(ang), -np.cos(ang)])); do = G([.46, s_ * .89, 0]); al = G([-1.5, u0 + s_ * (T / 2 + .9), dz + H * .50]) if a else G([1.5, u0 + s_ * 8.6, dz + 4.6]); poe_na_cena(S, nome, al, e, do, esc=1.0 if s_ < 0 else 1.16, atras=80., curva_=14.)
    S.pinta(luz=LZ_); cena.moldura(S.F, lados='cbed', amp=.03); S.salva(q, reduz=560)
