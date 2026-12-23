"""Reflexos: corpo de frente (pontos de percussão) e coluna vista de trás, com os andares coloridos."""
from elenco import *
import cena
P.CORES.update({'n_azul': ['#DCE8FA', '#9FBDEC', '#5C89D3', '#2F62B5', '#1B3E7C'], 'n_verde': ['#D6EFDF', '#93CFAC', '#4BA377', '#1C7A4A', '#0E4A2B'], 'n_cor': ['#FBD9D2', '#EFA094', '#D8604F', '#B93526', '#741C12'], 'n_ocre': ['#F7E6B8', '#E3C06A', '#B98A22', '#8A5F00', '#543A00']})
qual = sys.argv[1]; NV = int(os.environ.get('NV', 3))
if qual == 'corpo':
    W, H = 480, 1040; p = mulher(NV); de_pe(p, .20); S = cena_(W, H, (0, -60, 822), 0, 2, 780); ela(S, p, ('regata', 'legging')); S.pinta(luz=LZ_, amostras=16); S.salva('reflexos-corpo', reduz=int(W * ESC))
    anota('reflexos-corpo', bicR=p.junta('antebraco.R'), rad=p.junta('mao.R'), triL=p.junta('antebraco.L'), joeL=p.junta('perna.L'), calL=p.junta('pe.L'))
else:
    W, H = 260, 1040; S = cena_(W, H, (0, -50, 1142), 180, 0, 182); V = ['FJ3176', 'FJ3177', 'FJ3161', 'FJ3164', 'FJ3167', 'FJ3170', 'FJ3172', 'FJ3158', 'FJ3160', 'FJ3163', 'FJ3166', 'FJ3169', 'FJ3171', 'FJ3173', 'FJ3174', 'FJ3175', 'FJ3154', 'FJ3155', 'FJ3156', 'FJ3157', 'FJ3159', 'FJ3162', 'FJ3165', 'FJ3168']
    N = {'FJ3167': 'n_azul', 'FJ3170': 'n_azul', 'FJ3172': 'n_verde', 'FJ3159': 'n_cor', 'FJ3162': 'n_cor', 'FJ3165': 'n_cor'}; grupos = {}
    for k in V: grupos.setdefault(N.get(k, 'osso'), []).append((k, *cena.malha(k)))
    v, f = cena.malha('FJ3393'); z = v[f][:, :, 2].mean(1); grupos['osso'].append(('sacro', v, f[z <= 892])); grupos.setdefault('n_ocre', []).append(('S1', v, f[z > 892]))
    for i in range(3202, 3225): grupos.setdefault('cartilagem', []).append((f'FJ{i}', *cena.malha(f'FJ{i}')))
    for c, l in grupos.items(): S.objeto(c, l, None, c)
    S.pinta(luz=LZ_, amostras=16); S.salva('reflexos-coluna', reduz=int(W * ESC)); anota('reflexos-coluna', **{n: G([0, 0, cena.malha(k)[0][:, 2].mean()]) for n, k in (('C5', 'FJ3167'), ('C6', 'FJ3170'), ('C7', 'FJ3172'), ('T6', 'FJ3171'), ('L2', 'FJ3159'), ('L3', 'FJ3162'), ('L4', 'FJ3165'))}, S1=G([0, 0, 908]))
