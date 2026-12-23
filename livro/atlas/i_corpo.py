"""Corpo inteiro transparente: 9 (interrogatório, sistema por sistema). Silhueta neutra do acervo, com calção; ossos de um lado, músculos do outro."""
from tronco import *
from poses import anota
import pe
PX = int(os.environ.get('PX', 1000)); t = Tronco(PX, 2 * PX, (0, -100, 790), 900); t.pele(z0=-200, z1=1800, corte_braco=300, bracos=True); zz, xx = t.zz, t.xx; M = t.Ip >= 0
n_ = lambda k: IND[k]['n'].lower(); NUM = lambda k: int(k[2:6])
P.CORES.update({'calcao': ['#F4F7F8', '#D5E0E4', '#A9BCC4', '#74909B', '#47606B'], 'corpo_n': ['#FFF6EC', '#FBE8D6', '#F2D3B8', '#D3A583', '#9A6E52']})
# silhueta: pele quase lisa, sem detalhe do rosto nem do corpo
lisa = P.hexa('#FAE3CF'); a = P.borra(M.astype(np.float32), 1.) * .52; t.F.img = t.F.img * (1 - a[..., None]) + lisa * a[..., None]
# calção: cobre do quadril ao meio da coxa
Q = M & (zz < 902) & (zz > 640 + 10 * np.cos(xx / 60.)) & (np.abs(xx) < 196); Q |= (np.abs(xx) < 60) & (zz < 840) & (zz > 706); Q = cv2.morphologyEx(Q.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) > 0
u = np.clip(np.abs(xx) / 175., 0, 1); tom = .24 + .42 * u ** 3 + .10 * np.exp(-((np.abs(xx) - 4) / 9.) ** 2) * (zz < 800) + .04 * np.sin(zz / 9. + xx / 22.) * P.sobe(700 - zz, -60, 20); C = P.paleta(np.clip(tom, 0, 1), 'calcao'); b = P.borra(Q.astype(np.float32), .7)[..., None]; t.F.img = t.F.img * (1 - b) + C * b
bo = cv2.morphologyEx(Q.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)).astype(np.float32); bo = np.maximum(bo, (np.abs(xx) < 1.1) & (zz < 770) & (zz > 706)); bo = np.maximum(bo, (np.abs(zz - 888) < 1.0) & Q); t.F.img = t.F.img * (1 - (.62 * P.borra(bo.astype(np.float32), .7))[..., None] * (1 - P.hexa('#3E5661')))
tudo = np.ones_like(zz, np.float32)
# ossos do lado direito do paciente (esquerda da folha), músculos do outro
NAO = ('artery', 'vein', 'muscle', 'nerve', 'kidney', 'adrenal', 'ureter', 'testis', 'epididym', 'gland', 'eyeball', 'lens', 'tendon', 'cartilage', 'lung', 'bronch', 'rib', 'costal', 'atrium', 'ventricle', 'gyrus', 'zygomatic', 'parietal', 'temporal', 'maxilla', 'nasal', 'lacrimal', 'palatine', 'concha', 'tooth', 'molar', 'incisor', 'canine', 'stapes', 'incus', 'malleus')
OD = [k for k in IND if k[:2] == 'FJ' and 3152 <= NUM(k) <= 3400 and 'right' in n_(k) and not any(x in n_(k) for x in NAO)]
ME = [k for k in IND if k.endswith('M') and 1393 <= NUM(k) <= 1530 and 'left' in n_(k) and (IND[k]['a'][2] < 760 or IND[k]['a'][0] > 120 or 'deltoid' in n_(k))]
print(len(OD), 'ossos', len(ME), 'músculos')
if __name__ == '__main__':
    t.ossos(OD, .92, tudo, longe=False); t.orgaos([(ME, 'musculo')], .90, tudo, cisco=420)
    # vísceras
    G_ = [k for k in IND if 'gyrus' in n_(k)] + ['FJ1781', 'FJ1830']; t.orgaos([(G_, 'cerebro')] if 'cerebro' in P.CORES else [(G_, 'viscera')], .86, tudo)
    t.orgaos([(COLON, 'intestino'), (DELGADO, 'delgado'), (RETO, 'intestino')], .92, tudo); t.orgaos([(['FJ3149'], 'pulmao')], .96, tudo)
    P.CORES.update({'rim': ['#EFB7A4', '#D07F6B', '#A34E3E', '#6F2C22', '#431711'], 'esclera_c': ['#FFFFFF', '#F7F4EE', '#DEDAD0', '#A7A196', '#6B655C'], 'iris_c': ['#A98255', '#7C5630', '#573A1E', '#3A2512', '#201307'], 'tireo': ['#F6B3A2', '#E08A76', '#B95A49', '#82352A', '#511C15']})
    pe.por_dentro(t, [(k, *malha(k)) for k in ('FJ3145', 'FJ3147')], 'rim', .60, tudo)
    t.orgaos([(ESTOMAGO, 'viscera'), (BACO, 'veia')], .95, tudo); t.orgaos([(FIGADO, 'figado'), (VESICULA, 'vesicula')], .95, tudo)
    t.orgaos([(['FJ2541', 'FJ2440', 'FJ2808', 'FJ2772', 'FJ3201'], 'traqueia'), ('pulmao', 'pulmao')], .90, tudo); t.coracao(vasos=False)
    from g_tireo import glandula
    g = glandula(); pe.por_dentro(t, [('tireoide', *g[:2])], 'tireo', .97, tudo)
    ax = np.minimum(np.abs(xx - 30), np.abs(xx + 31)); amend = P.sobe(7.2 * (1 - (ax / 14.) ** 2) - np.abs(zz - 1518 + 1.0 * (ax / 14.)), -.4, .6).astype(np.float32)
    E = [(k, *malha(k)) for k in ('FJ1317', 'FJ1297')]; E += [(k + 'e', v * G([-1., 1, 1]) + G([-1., 0, 0]), f[:, ::-1]) for k, v, f in E]; pe.por_dentro(t, E, lambda n: 'iris_c' if '1297' in n else 'esclera_c', .98, amend); 
    for s_ in (30, -31): r = np.hypot(xx - s_, zz - 1518); q = P.borra((r < 3.1).astype(np.float32), .6)[..., None]; t.F.img = t.F.img * (1 - q) + P.hexa('#1C120A') * q
    anota('i9', encefalo=(0, -150, 1585), olho=(30, -165, 1518), laringe=(0, -120, 1412), tireoide=(20, -110, 1382), pulmao=(-72, -120, 1262), coracao=(34, -120, 1218), figado=(-60, -120, 1096), estomago=(48, -120, 1092), intestino=(20, -120, 960), colon=(-76, -120, 985), rim=(-62, -90, 1010), bexiga=(0, -120, 812), ombro=(-168, -60, 1322), cotovelo=(-222, -60, 1022), mao=(-290, -60, 710), quadril=(-108, -60, 806), joelho=(-88, -60, 432), tornozelo=(-88, -60, 62), coxa=(110, -60, 620), perna=(92, -60, 250), pele=(200, -60, 1240), mama=(-100, -120, 1210))
t.fim('../pl/i9.png', 900)
