from tronco import *
import json
PX=int(os.environ.get('PX',1150)); qual=sys.argv[1]
def frente(z0=1010,z1=1398,larg=470,cz=1204,h=.86,**k):
    t=Tronco(PX,int(PX*h),(0,-100,cz),larg); return t
def monta_torax(t,extra_org=(),alfa_osso=1.,cor=True,fig=False):
    J=t.janela_costal(); t.janela(J); t.orgaos([('pulmao','pulmao'),(['FJ3131'],'musculo')]+list(extra_org),some=J*np.where(t.zz<1050,P.sobe(t.zz-1012-30*t.r1,0,30),1),extra=.40); Zl=t.Zo_.copy(); fora=np.where(t.zz>1318,np.maximum(P.sobe(1384-t.zz-26*t.ch,0,6)*P.sobe(78-np.abs(t.xx)-14*t.r2,0,8),J),J)
    Z,N,I,n=t.coracao(some=fora); no=costelas()+list(NC)+ESTERNO; c=t.camada(no); _,_,Io=t.vi.raios(c); a=t.transparencia(I,.50); car=np.isin(Io,[no.index(k) for k in NC]); est=np.isin(Io,[no.index(k) for k in ESTERNO]); al=(1-a*car-.8*a*est)*np.where(t.zz>1322,P.sobe(1352-t.zz,0,16),1)*alfa_osso; t.ossos(no,alfa=al,atras=Zl,vis=J>.02); t.ossos(CLAV,alfa=alfa_osso if np.ndim(alfa_osso)==0 else 1.); return J
def lim_pulmao(t):
    L=np.load('pulmoes.npz'); return L
if qual=='inspf':
    t=frente(); t.pele(z0=1022,z1=1398,corte_braco=1180); monta_torax(t); t.fim('../pl/insp-frente.png',900)
    L=np.load('pulmoes.npz'); print('apice',L['ve'][np.argmax(L['ve'][:,2])],L['vd'][np.argmax(L['vd'][:,2])])
elif qual in('inspc','palpc'):
    t=Tronco(PX,int(PX*.86),(0,60,1204),470,costas=True); t.pele(z0=1022,z1=1398,corte_braco=1180); V=[k for k in VERT]; fad=P.sobe(t.zz-1034-8*t.ch,0,14)*P.sobe(1376-t.zz-10*t.ch,0,12)
    if qual=='inspc':
        J=t.janela_costal(); J=J*P.sobe(t.zz-1040-10*t.r1,0,10); t.janela(J); t.orgaos([('pulmao','pulmao'),(['FJ3131'],'musculo')],some=J,extra=.40); Zl=t.Zo_.copy(); t.ossos(costelas(12)+V,some=(np.maximum(J,(np.abs(t.xx)<34)*1.)*fad).astype(np.float32),atras=np.minimum(np.nan_to_num(Zl,nan=-118.),-118.)); t.ossos(ESCAP,some=fad.astype(np.float32),alfa=.90)
        t.fim('../pl/insp-costas.png',900)
    else:
        L=np.load('pulmoes.npz'); lu=Camada().junta('E',L['ve'],L['fe'],0).junta('D',L['vd'],L['fd'],0).junta('d',*malha('FJ3131'),0).fecha(); Zl,_,_=t.vi.raios(lu); t.ossos(costelas(12)+V,atras=np.minimum(np.nan_to_num(Zl,nan=-118.),-118.),alfa=.34,some=fad.astype(np.float32),linha=.7,lapis=.12,hachura=.2); t.ossos(ESCAP,alfa=.52,some=fad.astype(np.float32),linha=.8,lapis=.14,hachura=.24); t.fim('../pl/palp-costas.png',900)
elif qual=='perct':
    t=Tronco(PX,int(PX*.98),(0,-100,1176),470); t.pele(z0=950,z1=1398,corte_braco=1180); J=t.janela_costal(); c=Camada()
    for k in FIGADO+ESTOMAGO+BACO: c.junta(k,*malha(k),4)
    _,_,Iv=t.vi.raios(c.fecha()); J=np.maximum(J,P.sobe(P.borra((Iv>=0).astype(np.float32),2/t.mm)+(t.r1-.5)*.1,.2,.5)); t.janela(J); t.orgaos([(['FJ3131'],'musculo')],some=J,extra=.2)
    t.orgaos([('pulmao','pulmao')]+[(FIGADO,'figado'),(ESTOMAGO,'viscera'),(BACO,'veia')],some=J,extra=.36); Zl=t.Zo_.copy(); fora=np.where(t.zz>1318,np.maximum(P.sobe(1384-t.zz-26*t.ch,0,6)*P.sobe(78-np.abs(t.xx)-14*t.r2,0,8),J),J); Z,N,I,n=t.coracao(some=fora)
    no=costelas()+list(NC)+ESTERNO; al=.50*np.where(t.zz>1322,P.sobe(1352-t.zz,0,16),1); t.ossos(no,alfa=al,atras=Zl,vis=J>.02,linha=.7,lapis=.14); t.ossos(CLAV); t.fim('../pl/percussao.png',900)
elif qual=='abd9':
    t=Tronco(PX,int(PX*.98),(0,-100,985),420); t.pele(z0=800,z1=1172,corte_braco=1180,bracos=False); V=DELGADO+COLON+RETO; c=Camada()
    for k in V+FIGADO+ESTOMAGO+BEXIGA: c.junta(k,*malha(k),3)
    Z,N,I=t.vi.raios(c.fecha()); J=P.sobe(P.borra(cv2.morphologyEx((I>=0).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((int(14/t.mm)|1,)*2)).astype(np.float32),4/t.mm)+(t.r1-.5)*.12,.18,.46)*P.sobe(1158-t.zz-10*t.ch,0,8); t.janela(J)
    t.orgaos([(FIGADO,'figado'),(ESTOMAGO,'viscera'),(BACO,'veia'),(COLON,'intestino'),(DELGADO,'delgado'),(RETO,'intestino'),(APENDICE,'intestino'),(BEXIGA,'gordura'),(VESICULA,'vesicula'),(['FJ3131'],'musculo')],some=J,extra=.45,lobos=False,quina=.5)
    no=costelas(12)+list(NC)+['FJ3178']+ach('xiphoid'); t.ossos(no,alfa=.42,atras=t.Zo_,some=P.sobe(1158-t.zz-10*t.ch,0,8).astype(np.float32),linha=.7,lapis=.12); t.ossos(PELVE[:2],alfa=.40,some=P.sobe(t.zz-812-10*t.ch,0,8).astype(np.float32),linha=.7,lapis=.12); t.fim('../pl/abdome9.png',900)
elif qual=='hepat':
    t=Tronco(PX,int(PX*1.0),(-52,-100,1112),300); t.pele(z0=968,z1=1398,corte_braco=1180,bracos=False); J=t.janela_costal(); c=Camada()
    for k in FIGADO+ESTOMAGO: c.junta(k,*malha(k),4)
    _,_,Iv=t.vi.raios(c.fecha()); J=np.maximum(J,P.sobe(P.borra((Iv>=0).astype(np.float32),2/t.mm)+(t.r1-.5)*.1,.2,.5)); t.janela(J); t.orgaos([(['FJ3131'],'musculo')],some=J,extra=.2); t.orgaos([('pulmao','pulmao'),(FIGADO,'figado'),(ESTOMAGO,'viscera')],some=J,extra=.36); Zl=t.Zo_.copy(); Z,N,I,n=t.coracao(some=J)
    no=costelas()+list(NC)+ESTERNO; t.ossos(no,alfa=.46,atras=Zl,vis=J>.02,linha=.7,lapis=.14); t.fim('../pl/hepatimetria.png',900)
    v=malha(FIGADO[0])[0]; w=v[np.abs(v[:,0]+76)<4]; print('figado na hemiclavicular z',w[:,2].min(),w[:,2].max()); w=v[np.abs(v[:,0]+0)<4]; print('no esterno',w[:,2].min(),w[:,2].max())
elif qual=='agudo':
    t=Tronco(PX,int(PX*.96),(0,-100,1000),370); t.pele(z0=835,z1=1186,corte_braco=1180,bracos=False); sf=P.sobe(1172-t.zz-10*t.ch,0,8)*P.sobe(t.zz-846-10*t.ch,0,8); 
    t.orgaos([(FIGADO,'figado'),(['FJ3131'],'pele')][:1],alfa=.55,some=sf,extra=.2,lobos=False); t.orgaos([(DELGADO,'delgado')],alfa=.50,some=sf,extra=.24,lobos=False,linha=.6); t.orgaos([(COLON,'intestino')],alfa=.80,some=sf,extra=.24,lobos=False); t.orgaos([(APENDICE,'coracao'),(VESICULA,'vesicula')],alfa=.95,some=sf,extra=.2)
    no=costelas(12)+list(NC)+ach('xiphoid')+['FJ3178']; L=np.load('pulmoes.npz'); lu=Camada().junta('d',*malha('FJ3131'),0).fecha(); Zl,_,_=t.vi.raios(lu); t.ossos(no,alfa=.36,some=sf,atras=np.fmax(np.nan_to_num(Zl,nan=-40.),-40.),linha=.7,lapis=.12); t.ossos(PELVE[:2],alfa=.44,some=sf,linha=.75,lapis=.12); t.fim('../pl/agudo.png',900)
    for k in VESICULA+APENDICE: v=malha(k)[0]; print(k,v.min(0).round(),v.max(0).round(),v.mean(0).round())
    print('ASIS',ASIS,'crista',CRISTA)

elif qual=='cintura':
    lc=[malha(k)[0] for k in costelas(10,10)+[CARTIL[q] for q in CARTIL if q[1]==10]]; w=np.vstack(lc); w=w[np.abs(w[:,0])>92]; zc=float(w[:,2].min()); pl=w[np.argmin(w[:,2])]; zm=(zc+CRISTA)/2; print('ultima costela',pl,'crista',CRISTA,'meio',zm)
    t=Tronco(PX,int(PX*1.02),(0,-100,1010),372); t.pele(z0=846,z1=1192,corte_braco=1180,bracos=False); sf=(P.sobe(1178-t.zz-10*t.ch,0,8)*P.sobe(t.zz-858-10*t.ch,0,8)).astype(np.float32)
    no=costelas(10)+list(NC)+ach('xiphoid')+['FJ3178']; lu=Camada().junta('d',*malha('FJ3131'),0).fecha(); Zl,_,_=t.vi.raios(lu); t.ossos(no,alfa=.50,some=sf,atras=np.fmax(np.nan_to_num(Zl,nan=-40.),-40.),linha=.75,lapis=.12); t.ossos(PELVE[:2],alfa=.56,some=sf,linha=.8,lapis=.12)
    # fita: contorno da cintura na altura média, com 20 mm de largura
    v,f=casca_externa(); m=(np.abs(v[:,2]-zm)<9)&(np.abs(v[:,0])<172); q=v[m]; c0=np.array([0,q[:,1].mean()]); th=np.arctan2(q[:,0],-(q[:,1]-c0[1])); r=np.hypot(q[:,0],q[:,1]-c0[1]); a=np.linspace(-np.pi,np.pi,241); R=np.array([np.percentile(r[np.abs((th-b+np.pi)%(2*np.pi)-np.pi)<.10],92) for b in a]); from scipy.ndimage import gaussian_filter1d as gf; R=gf(R,4,mode='wrap')+3.; V=np.concatenate([np.stack([R*np.sin(a),c0[1]-R*np.cos(a),np.full(len(a),z)],1) for z in (zm-11,zm+11)]); n=len(a); F_=np.concatenate([np.array([[i,i+1,n+i],[i+1,n+i+1,n+i]]) for i in range(n-1)]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(V[:n],axis=0),axis=1))]; at=np.stack([np.r_[s_,s_],np.zeros(2*n),V[:,2]],1); cf=Camada().junta('fita',V.astype(np.float32),F_,0,at.astype(np.float32)).fecha(); Z,N,I=mapas(t.vi,cf,2); A=t.vi.A.copy(); M=I>=0
    sm=P.borra(np.roll(M.astype(np.float32),int(5/t.mm),0),4/t.mm)*(~M)*.34; t.F.img*=(1-sm*(t.F.img.min(-1)<.95))[...,None]
    def marcas(c,T): u=A[...,0]; h=A[...,2]-zm; d=np.abs((u+5)%10-5); g=np.abs((u+25)%50-25); k=np.maximum(P.sobe(.75-d,0,.5)*(h>2),P.sobe(1.-g,0,.6)*(h>-5))*.8; return c*(1-k[...,None]*(1-P.hexa('#3B2C08')))
    P.CORES['fita']=['#FFE9A6','#FFD766','#F0B92E','#B98612','#7A5607']; pinta(t.F,t.vi,Z,N,I,['fita'],'fita',corfun=marcas,lapis=.05,hachura=.08,linha=.9); t.fim('../pl/cintura.png',900); json.dump(dict(costela=pl.tolist(),crista=float(CRISTA),meio=zm),open('../pl/cintura-pts.json','w'))

elif qual=='cintura0':  # a mesma cintura, sem a fita (aula)
    lc=[malha(k)[0] for k in costelas(10,10)+[CARTIL[q] for q in CARTIL if q[1]==10]]; w=np.vstack(lc); w=w[np.abs(w[:,0])>92]; zc=float(w[:,2].min()); pl=w[np.argmin(w[:,2])]; zm=(zc+CRISTA)/2; print('ultima costela',pl,'crista',CRISTA,'meio',zm)
    t=Tronco(PX,int(PX*1.02),(0,-100,1010),372); t.pele(z0=846,z1=1192,corte_braco=1180,bracos=False); sf=(P.sobe(1178-t.zz-10*t.ch,0,8)*P.sobe(t.zz-858-10*t.ch,0,8)).astype(np.float32)
    no=costelas(10)+list(NC)+ach('xiphoid')+['FJ3178']; lu=Camada().junta('d',*malha('FJ3131'),0).fecha(); Zl,_,_=t.vi.raios(lu); t.ossos(no,alfa=.50,some=sf,atras=np.fmax(np.nan_to_num(Zl,nan=-40.),-40.),linha=.75,lapis=.12); t.ossos(PELVE[:2],alfa=.56,some=sf,linha=.8,lapis=.12)
    t.fim('../pl/cintura0.png',900)

elif qual=='palpfig':
    from elenco import *
    t=Tronco(PX,int(PX*1.28),(-6,-100,959.7),372); t.pele(z0=836,z1=1192,corte_braco=1204,bracos=False); sf=(P.sobe(1178-t.zz-10*t.ch,0,8)*P.sobe(t.zz-848-10*t.ch,0,8)).astype(np.float32)
    t.orgaos([(FIGADO,'figado')],alfa=.80,some=sf,extra=.16,lobos=False); lu=Camada().junta('d',*malha('FJ3131'),0).fecha(); Zl,_,_=t.vi.raios(lu); no=costelas(10)+list(NC)+ach('xiphoid')+['FJ3178']; t.ossos(no,alfa=.40,some=sf,atras=np.fmax(np.nan_to_num(Zl,nan=-40.),-40.),linha=.7,lapis=.12); t.ossos(PELVE[:2],alfa=.42,some=sf,linha=.75,lapis=.12)
    d=medico(3); alvo=G([-84.,0,938.]); q=t.vi.pixel(alvo); y=t.vi.c[1]+t.vi.o[1]*t.Zp[int(q[1]),int(q[0])]; alvo[1]=y-6.; membro(d,'R',braco=(.62,-.30,.55),antebraco=(.40,.06,.91)); mao(d,'R',(.10,.07,.99),(.02,1,-.05)); dedos(d,'R',{'indicador':(6,8,5),'medio':(7,9,5),'anelar':(8,10,6),'minimo':(10,12,7)},(4,6,4,0),abre=9.); d.base=(d.base[0],d.base[1]+alvo-d.junta('medio3.R',True)); d.T=None
    from jaleco import veste_medico, tecido_medico, costura; cst=costura(); cam=veste_medico(d,so_braco('R',.35),False,roupas=(),manga=('R',.35),armacao=False,cabelo_=False); vm=Vista(t.vi.c,(1,0,0),(0,0,1),372,t.W,t.H); Zm,_,_=vm.raios(cam); M=np.isfinite(Zm); sh=lambda k,b: P.borra(np.roll(np.roll(M.astype(np.float32),int(k/t.mm),0),int(k*.6/t.mm),1),b/t.mm); w=(np.clip(.38*sh(3,3.)+.30*sh(9,9.),0,1)*(~M)*(t.F.img.min(-1)<.955))[...,None]; t.F.img=t.F.img*(1-w*(1-P.hexa('#7A4B38')))
    pinta(t.F,vm,d,cam,some=(P.sobe(t.zz-746-10*t.ch,0,10)).astype(np.float32),lapis=.08,hachura=.15,ganho=1.06,tecido=tecido_medico,corpele=lambda C,T,A,sk: cst(C,T,A,sk,t.mm)); t.fim('../pl/palpfigado.png',900); print('ponta dos dedos',d.junta('medio3.R',True))
