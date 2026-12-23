"""Polegar do médico visto pelo lado da unha, com fundo transparente, para compor nas figuras de olho."""
from elenco import *
import maos, cena, cv2
from maos import quadros
mm = float(sys.argv[1]) if len(sys.argv) > 1 else .095; d = medico(3); l = 'R'; membro(d, l, braco=(-.2, 0, -1), antebraco=(0, 0, 1)); mao(d, l, (0, 0, 1), (0, 1, 0)); dedos(d, l, 34, (6, 4, 2, 0)); q = quadros(d)[l]['polegar'][2]; A, b = d._fk(); i = d.ix['polegar3.' + l]; R = A[i]; u = R @ q['e']; u /= np.linalg.norm(u); n = R @ q['N']; n = n - (n @ u) * u; n /= np.linalg.norm(n)
gira = np.radians(float(os.environ.get('GIRA', 28))); n = n * np.cos(gira) + np.cross(u, n) * np.sin(gira); r = np.cross(u, n); ponta = R @ (q['h'] + q['e'] * q['fim']) + b[i]; W, H = int(44 / mm), int(56 / mm); C = ponta - u * 23
def so_dedo(p): return sum((p.wp * (p.wi == p.ix[f'polegar{k}.{l}'])).sum(1) for k in (1, 2, 3)) > .5
S = Palco(W, H, C, r, u, W * mm, 7); S.pessoa(d, veste_personagem(d, ('pijama',), so=so_dedo)); S.pinta(luz=LZ_, amostras=16, peso=.35); Z = S.Z; a = P.borra(np.isfinite(Z).astype(np.float32), .6); im = np.clip(S.F.img, 0, 1); np.savez_compressed('../pl/polegar.npz', img=(im * 255).astype(np.uint8), a=(a * 255).astype(np.uint8), Z=np.where(np.isfinite(Z), Z, -999).astype(np.float32), mm=mm); S.salva('polegar', reduz=W)
