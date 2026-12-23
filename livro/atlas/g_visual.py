"""Via da visão vista de cima: olhos, nervo óptico, quiasma, trato, mesencéfalo e o terceiro nervo. A frente do rosto fica em cima; o lado esquerdo do paciente, à esquerda."""
from elenco import *
import cena, pe
from gente import tubo
so = len(sys.argv) > 1   # 'campo': só olhos, nervos, quiasma e tratos
W, H = (900, 880) if so else (900, 960); larg = 112. if so else 118.; m = cena.malha
P.CORES['nervo'] = ['#FFFDF3', '#F8EFCF', '#E9D59C', '#B89A58', '#6E5628']; P.CORES['mesencefalo'] = ['#FFF6EE', '#F6E3D6', '#E3BFAE', '#AF8271', '#6C4A3E']; P.CORES['verde3'] = ['#E3F6EA', '#A9DFC0', '#5DBB88', '#2E8659', '#14502F']; P.CORES['olho'] = ['#FFFFFF', '#FAF8F5', '#E6E0DB', '#B5A9A3', '#6D605B']; P.CORES['cornea'] = ['#F2FAFC', '#CFE6EC', '#9CC3CE', '#5F8C99', '#2F5560']
def cano_(pts, r): return tubo(pts, list(r), list(r), eixo=(0., 900.), n=70, lados=22)
def une(*ms): o = np.cumsum([0] + [len(v) for v, _ in ms])[:-1]; return np.concatenate([v for v, _ in ms]).astype(np.float32), np.concatenate([f + k for (_, f), k in zip(ms, o)])
def grosso(k, d):
    """engorda uma peça fina para ela aparecer na prancha"""
    import trimesh
    v, f = m(k); t = trimesh.Trimesh(v, f, process=True); return (t.vertices + t.vertex_normals * d).astype(np.float32), np.asarray(t.faces)
S = Palco(int(W * ESC), int(H * ESC), (0., -114. if so else -117.5, 1535.), (-1, 0, 0), (0, -1, 0), larg, 5)
S.objeto('olho', [('oe', *m('FJ1317')), ('od', *m('FJ1368'))], None, 'olho', hachura=.22)
if not so: S.objeto('mesencefalo', [('mes', *une(*[m(k) for k in ('FJ1770', 'FJ1817', 'FJ1774', 'FJ1821', 'FJ1779', 'FJ1826')]))], None, 'mesencefalo', hachura=.26)
S.objeto('nervo', [('via', *une(*[m(k) for k in ('FJ1772', 'FJ1819', 'FJ1771', 'FJ1818', 'FJ1773', 'FJ1820', 'FJ1766', 'FJ1813')]))], None, 'nervo', hachura=.28)
if not so: S.objeto('terceiro', [('t', *une(*[grosso(k, .38) for k in ('FJ1321', 'FJ1293', 'FJ1372', 'FJ1344')], *[cano_([(s * 3., -89, 1531), (s * 8, -99, 1531), (s * 14., -109, 1530), (s * 17.2, -118, 1529), (s * 18.6, -126, 1528.5)], [1.3, 1.3, 1.25, 1.1, .5]) for s in (-1, 1)]))], None, 'verde3')
S.pinta(luz=LZ_, amostras=16); pe.por_dentro(S, [('iris', *une(m('FJ1297'), m('FJ1348')))], cor='iris', alfa=.8, linha=.5) if 'iris' in P.CORES else None
def cupula(c, r=6.9, h=3.6, n=20):
    th, ph = np.meshgrid(np.linspace(0, np.pi / 2, n), np.linspace(0, 2 * np.pi, 3 * n, endpoint=False), indexing='ij'); q = np.stack([r * np.sin(th) * np.cos(ph), -h * np.cos(th), r * np.sin(th) * np.sin(ph)], -1).reshape(-1, 3) + np.array(c); a = np.arange(n * 3 * n).reshape(n, 3 * n); b = np.roll(a, -1, 1); return q.astype(np.float32), np.concatenate([np.stack([a[:-1], b[:-1], a[1:]], -1).reshape(-1, 3), np.stack([b[:-1], b[1:], a[1:]], -1).reshape(-1, 3)])
pe.por_dentro(S, [('cor', *une(cupula((30, -162.2, 1518)), cupula((-31, -162.2, 1518))))], cor='cornea', alfa=.72, linha=.8, hachura=.1)
nome = 'visual' + ('-campo' if so else ''); S.salva(nome, reduz=int(W * ESC))
anota(nome, oe=G([30, -166, 1518]), od=G([-31, -166, 1518]), ne=G([14, -121, 1535]), nd=G([-14, -121, 1535]), ce=G([29, -151, 1518]), cd=G([-30, -151, 1518]), quiasma=G([0, -105, 1540]), te=G([19.5, -92, 1540]), td=G([-19.5, -92, 1540]), mes=G([0, -78, 1540]), t3e=G([12.5, -106, 1530]), t3d=G([-12.5, -106, 1530]), p3e=G([24, -134, 1530]), p3d=G([-24, -134, 1530]))
