from tronco import *
import json
W=int(os.environ.get('PX',1150)); H=int(W*1.06); C=(28,-100,1218); L=330.
def deforma(k,v):
    if k not in FIG: return v
    b=np.array([10.,-100,1255]); a=np.array([80.,-140,1165]); d=(a-b)/np.linalg.norm(a-b); t=np.clip((v-b)@d/np.linalg.norm(a-b),-.3,1.3); w=P.sobe(t,-.1,1.15)[:,None]; q=v-b; return v+w*np.array([33.,2.,-25.])+.13*w*(q-(q@d)[:,None]*d)
def prancha(nome,dil):
    t=Tronco(W,H,C,L); t.pele(z0=1035,z1=1398,corte_braco=1180); J=t.janela_costal(); t.janela(J); t.orgaos([('pulmao','pulmao'),(['FJ3131'],'musculo')],some=J*np.where(t.zz<1050,P.sobe(t.zz-1020-30*t.r1,0,30),1),extra=.40); Zl=t.Zo_.copy()
    cim=P.sobe(1384-t.zz-26*t.ch,0,6)*P.sobe(78-np.abs(t.xx)-14*t.r2,0,8); fora=np.where(t.zz>1318,np.maximum(cim,J),J); Z,N,I,n=t.coracao(some=fora,deforma=deforma if dil else None)
    cl=t.camada(CLAV); a=t.transparencia(I,.52,largo=135); no=costelas()+list(NC)+ESTERNO; c=t.camada(no); _,_,Io=t.vi.raios(c); car=np.isin(Io,[no.index(k) for k in NC]); est=np.isin(Io,[no.index(k) for k in ESTERNO]); al=1-a*car-.8*a*est-.55*a*((~car)&(~est)) if dil else 1-a*car-.8*a*est
    al=al*np.where(t.zz>1322,P.sobe(1352-t.zz,0,16),1); t.ossos(no,alfa=al,atras=Zl,vis=(J>.02)); t.ossos(CLAV)
    q=np.array(t.F.img.shape[:2]); y0,x0=int(.30*H),int(.42*W); print('perto do risco:',[(n[i],IND.get(n[i],{}).get('n')) for i in np.unique(I[y0-25:y0+35,x0-25:x0+45]) if i>=0]); im=t.fim(f'../pl/{nome}.png',reduz=900); return t
os.makedirs('../pl',exist_ok=True); a=sys.argv[1]; t=prancha('precordio-'+a,a=='b')
f=json.load(open('focos.json')); print(t.frac((76.2,-200,1160-(638/1300-.5)*516)), t.frac((112,-190,1160-(638/1300-.5)*516-27)))
