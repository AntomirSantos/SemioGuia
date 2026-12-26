"""Pressão arterial: sentado, braço apoiado na altura do coração, manguito acima da dobra, estetoscópio sobre a artéria."""
from elenco import *
import cena, cv2
from gente import veste, anel_membro
from instrumentos import *
NV = int(os.environ.get('NV', 3)); W, H = 800, 1000
p = paciente(NV)
for l, s in (('L', 1), ('R', -1)): membro(p, l, coxa=(s * .13, -1, -.02), perna=(s * .02, .03, -1), pe=(s * .16, -1, -.30))
membro(p, 'L', braco=(.42, -.74, -.50), antebraco=(.16, -1, -.02)); mao(p, 'L', (.10, -1, -.03), (-.50, -.05, .87)); dedos(p, 'L', {'indicador': (0, 10, 6), 'medio': (4, 14, 8), 'anelar': (8, 18, 10), 'minimo': (12, 22, 12)}, (2, 3, 5, 0), abre=2)
membro(p, 'R', braco=(-.30, -.10, -1), antebraco=(.28, -.95, -.28)); mao(p, 'R', (.22, -1, -.22), (.25, -.1, -1)); dedos(p, 'R', 16, (6, 6, 6, 0)); chao(p)
cot, pun, qua, omb = p.junta('antebraco.L'), p.junta('mao.L'), p.junta('coxa.L'), p.junta('braco.L'); ass = qua[2] - 88; mesa = min(cot[2], pun[2]) - 42; v, _ = p.pele(); d_ant = (pun - cot) / np.linalg.norm(pun - cot); alvo = cot + d_ant * 14 + G([-10, 0, 0]); m = np.hypot(v[:, 0] - alvo[0], v[:, 1] - alvo[1]) < 13; fossa = v[m][v[m][:, 2].argmax()]; print('cot', cot.round(), 'pun', pun.round(), 'fossa', fossa.round(), 'mesa', round(mesa))
S = cena_(W, H, (143, -273, 868), 50, 11, 748); cam = veste_personagem(p, ('calca',)); veste(cam, p, 'manguito', anel_membro(p, 'braco.L', .27, .78, 6.5)); cam.fecha(); S.pessoa(p, cam, tecido=lambda n: 'manguito' if n == 'manguito' else 'calca_ele' if n == 'calca' else None)
moveis(S, cadeira(0, 28, ass, encosto=520)); moveis(S, [('madeira', bloco((345, -455, mesa - 17), (500, 430, 34), 10, n=6))] + [('madeira', cano([(345 + sx * 215, -455 + sy * 182, mesa - 30), (345 + sx * 215, -455 + sy * 182, 0)], 19, n=8)) for sx, sy in ((-1, -1), (1, -1), (1, 1))])
# aparelho sobre a mesa
b0 = omb + (cot - omb) * .78 + G([22, -34, 6]); gm = G([505., -480., mesa + 14]); nm = G([.18, -.25, .95]); pe_ = G([535., -330., mesa + 23]); moveis(S, manometro(gm, nm, (-.6, .5, .3)) + pera(pe_, (-.55, -.8, .02)))
moveis(S, [('tubo_pa', curva([b0, b0 + G([38, -22, -52]), (390, -300, mesa + 12), (440, -400, mesa + 7), gm + G([-18, 26, -4])], 4.6)), ('tubo_pa', curva([b0 + G([12, 8, -2]), b0 + G([58, 0, -58]), (430, -270, mesa + 10), (440, -330, mesa + 9), pe_ + G([-55, -80, 0])], 4.6))])
# estetoscópio e mão do médico
nf = G([.12, -.30, .95]); nf /= np.linalg.norm(nf); moveis(S, peca_esteto(fossa - nf * 2.5, nf))
if '-m' not in sys.argv:
    rr, uu = olha(50, 0); rr = G(rr); oh = G([np.sin(np.radians(50)), -np.cos(np.radians(50)), 0]); ei = -(rr * .74 + oh * .66); d = medico(NV); membro(d, 'L', braco=(.1, .1, -1), antebraco=ei + G([0, 0, .24])); mao(d, 'L', ei + G([0, 0, .16]), (0, 0, -1)); dedos(d, 'L', {'indicador': (20, 12, 4), 'medio': (22, 14, 4), 'anelar': (26, 26, 12), 'minimo': (28, 32, 14)}, (8, 6, 6, 0), abre=2)
    ponta = .5 * (d.junta('indicador3.L', True) + d.junta('medio3.L', True)); d.base = (d.base[0], d.base[1] + fossa + nf * 26 - ponta); d.T = None; print('pulso medico', d.junta('mao.L').round(), 'cot', d.junta('antebraco.L').round()); so_antebraco(S, d, 'L', .55)
    moveis(S, [('esteto', curva([fossa + nf * 11 + G([-6, -9, 0]), fossa + G([-6, -44, 13]), fossa + G([52, -112, 6]), fossa + G([150, -170, -30]), fossa + G([300, -130, -70]), fossa + G([420, 60, -80]), fossa + G([560, 330, -60])], 5.4))])
S.pinta(luz=LZ_, amostras=16); marca_manometro(S, gm, nm, (-.6, .5, .3))
# coração em transparência, na altura do manguito
from tronco import CORACAO, CORON
sobe_ = p.junta('braco.L')[2] - p.cab[p.ix['braco.L']][2] + 48; c = cena.Camada()
for k in CORACAO + CORON: v_, f_ = cena.malha(k); c.junta(k, v_ + G([0, 0, sobe_]), f_, 0)
c.fecha(); v2 = Vista(*S.cfg, S.W, S.H); Z2, N2, I2 = v2.raios(S.cam[0]['cam']); A2 = v2.A; tor = (I2 == S.cam[0]['cam'].nomes.index('pele')) & (np.abs(A2[..., 0]) < 135) & (A2[..., 2] > 1090) & (A2[..., 2] < 1400) & (Z2 > S.Z - 1); Z, N, I = cena.mapas(S.vi, c); a = P.borra((.50 * tor).astype(np.float32), 1.5 * S.e); cor_ = [('arteria' if n in CORON else 'coracao') for n in c.nomes]
cena.pinta(S.F, S.vi, Z, N, I, c.nomes, lambda n: 'arteria' if n in CORON else 'coracao', alfa=a, hachura=.2, linha=.8); m = (I >= 0) & tor; yy_, xx_ = np.nonzero(m); print('coracao px', xx_.mean() / S.W, yy_.mean() / S.H)
cena.moldura(S.F, lados='bd', amp=.035); S.salva('pa', reduz=int(W * ESC)); anota('pa', fossa=fossa, cuff=.5 * (omb + (cot - omb) * .27 + omb + (cot - omb) * .78), cot=cot, pun=pun, mao=p.junta('medio2.L'), coracao=G([14, -70, 862]), linhaA=G([-150, -70, 862]), linhaB=G([330, -120, 862]), mesa=G([420, -330, mesa]))
