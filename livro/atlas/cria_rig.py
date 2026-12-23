"""Monta corpos de recém-nascido, lactente e criança (malha do MakeHuman, CC0) no mesmo formato de esqueleto dos outros personagens.
uso: python cria_rig.py  (lê mh/x/data, grava 3d/rigs_<nome>.npz)"""
import gzip, json, os, numpy as np
from scipy.sparse import coo_matrix
B='../'; D=B+'mh/x/data/'
V=[]; F=[]; J={}; g=None; H={}
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '):
        i=[int(x.split('/')[0])-1 for x in l.split()[1:]]
        if g=='body': F.append(i)
        else: H.setdefault(g,set()).update(i)
V=np.array(V); F=np.array([f if len(f)==4 else f+[f[-1]] for f in F]); print(V.shape,F.shape,len(H))
def alvo(n,p):
    q=D+'targets/'+n+'.target.gz'; d=np.zeros_like(V)
    for l in gzip.open(q,'rt'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); d[int(a[0])]=[float(x) for x in a[1:4]]
    return d*p
def corpo(sexo,idade,peso='averageweight',mus='averagemuscle',alt=None,prop=None,mais=()):
    X=V+0
    for a,w in idade.items():
        X+=alvo(f'macrodetails/caucasian-{sexo}-{a}',w)+alvo(f'macrodetails/universal-{sexo}-{a}-{mus}-{peso}',w)
        if alt: X+=alvo(f'macrodetails/height/{sexo}-{a}-{mus}-{peso}-{alt[0]}',w*alt[1])
        if prop: X+=alvo(f'macrodetails/proportions/{sexo}-{a}-{mus}-{peso}-{prop[0]}',w*prop[1])
    for n,w in mais: X+=alvo(n,w)
    return X
R=json.load(open(D+'rigs/standard/rig.default.json')); W=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def cubo(X,n): i=list(H[n]); return X[i].mean(0)
def ponta(X,o,q): z=R[o][q]; return cubo(X,z['cube_name']) if z['strategy']=='CUBE' else X[z['vertex_indices']].mean(0) if z['strategy']=='MEAN' else X[z['vertex_index']]
de={}   # osso do MakeHuman -> meu
for b in R:
    s=b[-2:] if b[-2:] in('.L','.R') else ''; q=b[:-2] if s else b
    if q in('root','pelvis','spine05'): m='pelve'
    elif q in('spine04','spine03'): m='lombar'
    elif q=='spine02': m='torax'
    elif q in('spine01','breast'): m='torax2'
    elif q.startswith('neck'): m='pescoco'
    elif q in('clavicle','shoulder01'): m='clav'+s
    elif q.startswith('upperarm'): m='braco'+s
    elif q.startswith('lowerarm'): m='antebraco'+s
    elif q=='wrist' or q.startswith('metacarpal'): m='mao'+s
    elif q.startswith('finger'): m=dict(zip('12345',('polegar','indicador','medio','anelar','minimo')))[q[6]]+q[8]+s
    elif q.startswith('upperleg'): m='coxa'+s
    elif q.startswith('lowerleg'): m='perna'+s
    elif q=='foot': m='pe'+s
    elif q.startswith('toe'): m='artelhos'+s
    else: m='cabeca'
    de[b]=m
m0=np.load(B+'3d/rigs_male.npz'); ossos=[str(x) for x in m0['ossos']]; pai=m0['pai']; ix={n:i for i,n in enumerate(ossos)}; faltam=set(de.values())^set(ossos); assert not faltam,faltam
ini={'pelve':('spine05','head'),'lombar':('spine04','head'),'torax':('spine02','head'),'torax2':('spine01','head'),'pescoco':('neck01','head'),'cabeca':('head','head')}; fim={'pelve':('spine05','tail'),'lombar':('spine03','tail'),'torax':('spine02','tail'),'torax2':('spine01','tail'),'pescoco':('neck03','tail'),'cabeca':('head','tail')}
for s in('.L','.R'):
    for a,(b,c) in {'clav':('clavicle','shoulder01'),'braco':('upperarm01','upperarm02'),'antebraco':('lowerarm01','lowerarm02'),'mao':('wrist','metacarpal2'),'coxa':('upperleg01','upperleg02'),'perna':('lowerleg01','lowerleg02'),'pe':('foot','foot'),'artelhos':('toe2-1','toe2-3')}.items(): ini[a+s]=(b+s,'head'); fim[a+s]=(c+s,'tail')
    for k,d in zip('12345',('polegar','indicador','medio','anelar','minimo')):
        for i in '123': ini[d+i+s]=(f'finger{k}-{i}{s}','head'); fim[d+i+s]=(f'finger{k}-{i}{s}','tail')
nv=F.max()+1; WW=np.zeros((len(V),len(ossos)))
for b,l in W.items():
    if b not in de: print('sem osso',b); continue
    for i,w in l: WW[i,ix[de[b]]]+=w
def catmull(X,F,at):
    """subdivide quadriláteros (triângulo = último índice repetido)"""
    n=len(X); q=np.stack([F,np.roll(F,-1,1)],-1).reshape(-1,2); viva=q[:,0]!=q[:,1]; e=np.sort(q,1); u,inv=np.unique(e[viva],axis=0,return_inverse=True); inv=inv.ravel(); ie=np.full(len(q),-1); ie[viva]=inv; ie=ie.reshape(-1,4); fi=np.repeat(np.arange(len(F)),4)[viva]
    A=np.concatenate([X,at],1); tri=F[:,2]==F[:,3]; fp=np.where(tri[:,None],(A[F[:,0]]+A[F[:,1]]+A[F[:,2]])/3,A[F].mean(1)); cont=np.bincount(inv,minlength=len(u)); sf=np.zeros((len(u),A.shape[1])); np.add.at(sf,inv,fp[fi]); mid=A[u].mean(1); ep=np.where((cont==2)[:,None],(A[u].sum(1)+sf)/4,mid)
    val=np.zeros(n); np.add.at(val,u.ravel(),1); R_=np.zeros_like(A); np.add.at(R_,u[:,0],mid); np.add.at(R_,u[:,1],mid); R_/=np.maximum(val,1)[:,None]; nf=np.zeros(n); Q=np.zeros_like(A); viv=np.ones_like(F,bool); viv[tri,3]=False
    for k in range(4): np.add.at(Q,F[viv[:,k],k],fp[viv[:,k]]); np.add.at(nf,F[viv[:,k],k],1)
    Q/=np.maximum(nf,1)[:,None]; m=np.maximum(val,1)[:,None]; vp=(Q+2*R_+(m-3)*A)/m; bd=np.unique(u[cont==1]); be=u[cont==1]; sb=np.zeros_like(A); np.add.at(sb,be[:,0],A[be[:,1]]); np.add.at(sb,be[:,1],A[be[:,0]]); vp[bd]=.75*A[bd]+.125*sb[bd]; vp=np.where((val>0)[:,None],vp,A)
    N=np.vstack([vp,ep,fp]); oe,of=n,n+len(u); G=[]
    for k in range(4):
        ok=viv[:,k]; a=F[ok,k]; e1=ie[ok,k]; ant=np.where(ok&tri&(k==0),2,(k-1)%4)[ok] if k==0 else np.full(ok.sum(),k-1); e0=ie[np.nonzero(ok)[0],ant]; e1=np.where(tri[ok]&(k==2),ie[ok,3],e1) if k==2 else e1; G.append(np.stack([a,oe+e1,of+np.nonzero(ok)[0],oe+e0],1))
    return N[:,:3],np.vstack(G),N[:,3:]
def grava(nome,X,altura,canon,eixo=None):
    """altura em mm; canon: malha adulta (mesma topologia) já nas medidas do rosto usadas na pintura"""
    s=altura/(X[:nv,1].max()-X[:nv,1].min()); base=X[:nv,1].min(); cz=X[list(H['joint-pelvis'])].mean(0)[2]
    P_=lambda p:(lambda q:np.stack([q[:,0],-(q[:,2]-cz),q[:,1]-base],1)*s)(np.atleast_2d(np.asarray(p,float))); cab=np.array([P_(ponta(X,*ini[o]))[0] for o in ossos]); cau=np.array([P_(ponta(X,*fim[o]))[0] for o in ossos]); d=dict(ossos=np.array(ossos),pai=pai,cab=cab,cau=cau); x=P_(X[:nv]); f=F; at=np.concatenate([canon[:nv],WW[:nv]],1)
    for n in (1,2,3):
        if n>1: x,f,at=catmull(x,f,at)
        t=np.vstack([f[:,[0,1,2]],f[f[:,2]!=f[:,3]][:,[0,2,3]]]); w=np.clip(at[:,3:],0,None); i=np.argsort(-w,1)[:,:6]; p=np.take_along_axis(w,i,1); p/=np.maximum(p.sum(1,keepdims=True),1e-9); us=np.unique(t); mp=np.full(len(x),-1); mp[us]=np.arange(len(us)); t=mp[t]
        d.update({f'v{n}':x[us].astype(np.float32),f'f{n}':t.astype(np.int64),f'i{n}':i[us].astype(np.uint8),f'p{n}':p[us].astype(np.float32),f'a{n}':at[us,:3].astype(np.float32)})
    for l,q in(('L','l'),('R','r')):
        o=P_(X[list(H[f'helper-{q}-eye'])]); lo,hi=o.min(0),o.max(0); r=(hi[0]-lo[0])/2; c=(lo+hi)/2; c[1]=hi[1]-r if hi[1]-lo[1]>1.2*r else c[1]; e0=m0['olho_'+l]; c0=(e0.min(0)+e0.max(0))/2; r0=(e0.max(0)-e0.min(0))[0]/2; d['olho_'+l]=((e0-c0)*(r/r0)+c).astype(np.float32); d['olhof_'+l]=m0['olhof_'+l]; d['c_'+l]=c; d['r_'+l]=r
    np.savez_compressed(B+f'3d/rigs_{nome}.npz',**d); print(nome,'altura',altura,'olho',d['c_L'].round(1),round(d['r_L'],1),'cabeca',cab[ix['cabeca']].round(),'vert',[len(d[f'v{n}']) for n in(1,2,3)],flush=True)
# referência adulta: as coordenadas canônicas do rosto feminino usadas na pintura (olho 1534, boca 1465,5, topo 1639, meia distância 33)
A=corpo('female',{'young':1.}); s=1639/(A[:nv,1].max()-A[:nv,1].min()); b=A[:nv,1].min(); cz=A[list(H['joint-pelvis'])].mean(0)[2]; C=np.stack([A[:,0],-(A[:,2]-cz),A[:,1]-b],1)*s
ol=C[list(H['helper-l-eye'])]; ol=(ol.min(0)+ol.max(0))/2; bo=np.array([ponta(A,'oris05','head'),ponta(A,'oris01','head')]); bo=(np.stack([bo[:,0],-(bo[:,2]-cz),bo[:,1]-b],1)*s); print('olho adulto',ol.round(1),'boca',bo.round(1),'queixo',C[:nv][np.abs(C[:nv,0])<3][:,2].max())
json.dump(dict(olho=ol.tolist(),boca=bo.tolist()),open(B+'mh/marcos.json','w')); np.save(B+'mh/canon.npy',C)
if __name__=='__main__':
    import sys
    # alinhamento vertical do rosto com as medidas da pintura: linhas de olho, boca e topo
    zo,zb,zt=ol[2],bo[:,2].mean(),C[:nv,2].max(); z=C[:,2]; c2=C.copy(); c2[:,2]=np.interp(z,[0,1000,zb-60,zb,zo,zt],[0,1000,1405.,1465.5,1534.,1639.]); cab=np.clip((z-(zb-90))/60,0,1); c2[:,0]=C[:,0]*(1-cab)+C[:,0]*33/ol[0]*cab; c2[:,1]=C[:,1]+cab*(-88.-C[:nv][(np.abs(C[:nv,0])<4)&(np.abs(z[:nv]-zo)<6)][:,1].min())
    print('frente do rosto em y', C[:nv][(np.abs(C[:nv,0])<4)&(np.abs(z[:nv]-zo)<6)][:,1].min())
    grava('bebe',corpo('female',{'baby':1.},'averageweight',mais=[('head/head-round',.3)]),505.,c2)
    grava('lactente',corpo('male',{'baby':.72,'child':.28},'averageweight'),690.,c2)
    grava('crianca',corpo('male',{'child':1.},'averageweight'),1230.,c2)
