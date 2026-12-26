"""Pessoa articulada: carrega o corpo, dobra as juntas (graus) e devolve malhas em mm. x>0 = esquerda do paciente, y<0 = frente, z = altura."""
import os, numpy as np
AQ=os.path.dirname(os.path.abspath(__file__)); _C={}


def rot(eixo, graus):
    e=np.asarray(eixo,float); e=e/np.linalg.norm(e); a=np.radians(graus); K=np.array([[0,-e[2],e[1]],[e[2],0,-e[0]],[-e[1],e[0],0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K


class Pessoa:
    def __init__(self, sexo='male', nivel=2):
        k=(sexo,nivel)
        if k not in _C:
            d=np.load(os.path.join(AQ,'..','3d',f'rigs_{sexo}.npz')); _C[k]={q:d[q] for q in ('ossos','pai','cab','cau',f'v{nivel}',f'f{nivel}',f'i{nivel}',f'p{nivel}','olho_L','olho_R','olhof_L','olhof_R')}; _C[k].update({f'a{nivel}':d[f'a{nivel}']} if f'a{nivel}' in d.files else {})
        d=_C[k]; self.sexo,self.ossos=sexo,[str(x) for x in d['ossos']]; self.ix={n:i for i,n in enumerate(self.ossos)}; self.pai,self.cab,self.cau=d['pai'],d['cab'].astype(float),d['cau'].astype(float)
        self.v0,self.f,self.wi,self.wp=d[f'v{nivel}'],d[f'f{nivel}'],d[f'i{nivel}'],d[f'p{nivel}']; self.a0=d.get(f'a{nivel}',self.v0); self.olho0={l:(d['olho_'+l],d['olhof_'+l]) for l in 'LR'}; self.R={}; self.T=None; self.base=(np.eye(3),np.zeros(3)); self.k=self.a0[:,2].max()/1690
    def dobra(self, osso, *giros):
        """giros: (eixo, graus) no espaço do corpo em repouso; vários se somam em ordem."""
        M=self.R.get(osso,np.eye(3))
        for e,g in giros: M=rot({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}.get(e,e) if isinstance(e,str) else e,g)@M
        self.R[osso]=M; self.T=None; return self
    def eixo(self, osso): d=self.cau[self.ix[osso]]-self.cab[self.ix[osso]]; return d/np.linalg.norm(d)
    def aponta(self, osso, alvo, torce=0):
        """Gira o osso para que fique na direção alvo (no referencial do pai em repouso)."""
        a=self.eixo(osso); b=np.asarray(alvo,float); b=b/np.linalg.norm(b); c=np.cross(a,b); s=np.linalg.norm(c); M=np.eye(3) if s<1e-6 else rot(c/s,np.degrees(np.arctan2(s,a@b))); self.R[osso]=rot(b,torce)@M; self.T=None; return self
    def _fk(self):
        if self.T is not None: return self.T
        A,b=[],[]
        for i,n in enumerate(self.ossos):
            p=self.pai[i]; Ap,bp=(A[p],b[p]) if p>=0 else self.base; R=self.R.get(n,np.eye(3)); h=self.cab[i]; A.append(Ap@R); b.append(bp+Ap@(h-R@h))
        self.T=(np.array(A),np.array(b)); return self.T
    def leva(self, pts, wi, wp):
        A,b=self._fk(); pts=np.asarray(pts,np.float64); out=np.zeros_like(pts)
        for j in range(wi.shape[1]): out+=wp[:,j:j+1]*(np.einsum('nij,nj->ni',A[wi[:,j]],pts)+b[wi[:,j]])
        return out.astype(np.float32)
    def pele(self): return self.leva(self.v0,self.wi,self.wp), self.f
    def olhos(self):
        A,b=self._fk(); i=self.ix['cabeca']; return {l:((self.olho0[l][0]@A[i].T+b[i]).astype(np.float32),self.olho0[l][1]) for l in 'LR'}
    def junta(self, osso, ponta=False):
        A,b=self._fk(); i=self.ix[osso]; return A[i]@(self.cau if ponta else self.cab)[i]+b[i]
    def ponto(self, osso, p): A,b=self._fk(); i=self.ix[osso]; return A[i]@np.asarray(p,float)+b[i]
    def deita(self, R, t=(0,0,0)): self.base=(np.asarray(R,float),np.asarray(t,float)); self.T=None; return self
    def perto(self, pts, osso=None, k=4):
        """Pesos dos vértices mais próximos (para vestir roupa, manguito, fita)."""
        from scipy.spatial import cKDTree
        t=cKDTree(self.v0); _,j=t.query(pts,k=1); return self.wi[j],self.wp[j]


_F={}


def firma_rosto(p, L=55.):
    """a pele do rosto e do crânio passa a seguir a cabeça por inteiro; a passagem para o pescoço fica toda abaixo da mandíbula e do occipital (L mm). Sem isso, ao virar a cabeça, boca, queixo e pálpebras ficavam para trás dos olhos, dos óculos e da barba"""
    if os.environ.get('FIRMA')=='0' or p.sexo not in ('male','female'): return p
    k=(p.sexo,len(p.wp))
    if k not in _F:
        a=p.a0.astype(float); z0=1458.5 if p.sexo=='male' else 1420.; s=a[:,2]-(z0+.30*(np.clip(a[:,1],-150,60)+135)); t=np.clip((s+L)/L,0,1); alvo=t*t*(3-2*t); c=p.ix['cabeca']; wi,wp=p.wi.copy(),p.wp.astype(np.float64).copy(); w=(wp*(wi==c)).sum(1); novo=np.maximum(w,alvo); m=np.nonzero(novo>w+1e-4)[0]
        for i in m:
            q=np.nonzero(wi[i]==c)[0]; j=q[0] if len(q) else int(np.argmin(wp[i])); wp[i,j]=0; wp[i,wi[i]==c]=0; r=wp[i].sum(); wp[i]*=(1-novo[i])/r if r>1e-9 else 0; wi[i,j]=c; wp[i,j]=novo[i] if r>1e-9 else 1.
        _F[k]=(wi,wp.astype(np.float32))
    p.wi,p.wp=_F[k]; return p


def senta(p, tronco=0, coxa=88, joelho=88, abre=6):
    for l,s in (('L',1),('R',-1)):
        q=p.eixo('coxa.'+l); p.aponta('coxa.'+l,(s*np.sin(np.radians(abre)),-np.sin(np.radians(coxa)),-np.cos(np.radians(coxa)))); p.dobra('perna.'+l)
    return p


# ------------------------------------------------------------ posar por direções no espaço (x = esquerda, y = trás, z = cima)
def _g(p, osso):
    A, b = p._fk(); i = p.pai[p.ix[osso]]; return A[i] if i >= 0 else p.base[0]


def _nat(p, osso, alvo, torce=0):
    """osso aponta para 'alvo' (direção global)"""
    p.aponta(osso, _g(p, osso).T @ np.asarray(alvo, float), torce); return p


def _palma(p, l):
    a = p.cab[p.ix[f'medio1.{l}']] - p.cab[p.ix[f'mao.{l}']]; a /= np.linalg.norm(a); w = p.cab[p.ix[f'indicador1.{l}']] - p.cab[p.ix[f'minimo1.{l}']]; n = np.cross(a, w) * (1 if l == 'L' else -1); n -= (n @ a) * a; return a, n / np.linalg.norm(n)


def mao(p, l, eixo, palma, divide=.5):
    """mão com os dedos na direção 'eixo' e a palma virada para 'palma' (globais); o antebraço divide a torção"""
    a, n = _palma(p, l); A = np.asarray(eixo, float); A = A / np.linalg.norm(A); N = np.asarray(palma, float); N = N - (N @ A) * A; N /= np.linalg.norm(N)
    alvo = np.stack([A, N, np.cross(A, N)], 1) @ np.stack([a, n, np.cross(a, n)], 1).T; fa = 'antebraco.' + l; ma = 'mao.' + l
    if divide:
        R = _g(p, ma).T @ alvo; d = p.eixo(fa); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u); q = R @ u; q -= (q @ d) * d; ang = np.degrees(np.arctan2(np.cross(u, q) @ d, u @ q)); p.R[fa] = p.R.get(fa, np.eye(3)) @ rot(d, ang * divide); p.T = None
    p.R[ma] = _g(p, ma).T @ alvo; p.T = None; return p


def dedos(p, l, flex, polegar=None, abre=0):
    """flex: um número, ou {dedo: (mcp, pip, dip)}. polegar: (flexão1, flexão2, flexão3, oposição)"""
    a, n = _palma(p, l)
    for q, nome in enumerate(('indicador', 'medio', 'anelar', 'minimo')):
        f = flex if not isinstance(flex, dict) else flex.get(nome, flex.get('todos', 0)); f = (f, f * 1.1, f * .7) if np.ndim(f) == 0 else f
        for i in range(3):
            o = f'{nome}{i + 1}.{l}'; e = p.eixo(o); x = np.cross(e, n); x /= np.linalg.norm(x); M = rot(x, f[i])
            if i == 0 and abre: M = rot(n, (q - 1.5) * abre * (1 if l == 'L' else -1)) @ M
            p.R[o] = M
    if polegar is not None:
        w = np.cross(n, a); 
        for i in range(3):
            o = f'polegar{i + 1}.{l}'; e = p.eixo(o); alvo = n * .55 - (np.cross(a, n) * (1 if l == 'L' else -1)) * -.8; x = np.cross(e, alvo); x /= np.linalg.norm(x); M = rot(x, polegar[i])
            if i == 0 and len(polegar) > 3: M = rot(a, polegar[3] * (1 if l == 'L' else -1)) @ M
            p.R[o] = M
    p.T = None; return p


COTOVELO = False      # True: o úmero gira para o cotovelo dobrar sempre no plano da dobradiça (puxa um pouco o peito)


def _dobradica(p, l):
    """para onde o cotovelo dobra, no corpo em repouso (perpendicular ao úmero)"""
    h, f = p.eixo('braco.' + l), p.eixo('antebraco.' + l); q = f - (f @ h) * h; return q / np.linalg.norm(q)


def giro_umero(p, l):
    """graus que o úmero ainda precisa girar no próprio eixo para o cotovelo dobrar no plano da dobradiça, e o seno da flexão"""
    A, _ = p._fk(); B = A[p.ix['braco.' + l]]; h = B @ p.eixo('braco.' + l); e = B @ _dobradica(p, l); f = A[p.ix['antebraco.' + l]] @ p.eixo('antebraco.' + l); q = f - (f @ h) * h; s = float(np.linalg.norm(q))
    return (0. if s < 1e-3 else float(np.degrees(np.arctan2(np.cross(e, q) @ h, e @ q)))), s


def acerta_cotovelo(p, l, limite=95.):
    """o cotovelo é uma dobradiça: quem vira o antebraço para o lado é o úmero, girando no ombro"""
    g, s = giro_umero(p, l); A, _ = p._fk(); f = A[p.ix['antebraco.' + l]] @ p.eixo('antebraco.' + l); k = np.clip((s - .10) / .25, 0, 1); g = float(np.clip(g * k * k * (3 - 2 * k), -limite, limite)); o = 'braco.' + l; p.R[o] = p.R.get(o, np.eye(3)) @ rot(p.eixo(o), g); p.T = None; _nat(p, 'antebraco.' + l, f); return g


def membro(p, l, coxa=None, perna=None, pe=None, braco=None, antebraco=None):
    """direções globais dos ossos longos"""
    for o, d in (('coxa', coxa), ('perna', perna), ('pe', pe), ('braco', braco), ('antebraco', antebraco)):
        if d is not None: _nat(p, f'{o}.{l}', d)
    if COTOVELO and antebraco is not None: acerta_cotovelo(p, l)
    return p


def chao(p, z=0.):
    """desce ou sobe a pessoa para encostar o ponto mais baixo em z"""
    v, _ = p.pele(); p.base = (p.base[0], p.base[1] + np.array([0, 0, z - v[:, 2].min()])); p.T = None; return p
