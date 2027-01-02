import sys,re,numpy as np,collections
from glb import *
import fcl
g=G(sys.argv[1]);t0=float(sys.argv[2]) if len(sys.argv)>2 else 0;t1=min(g.dur,float(sys.argv[3])) if len(sys.argv)>3 else g.dur;dt=float(sys.argv[4]) if len(sys.argv)>4 else .1
B=[]
for i,x in enumerate(g.N):
    if 'mesh' not in x: continue
    p=g.path(i)
    if '_sensorPart_' in p or p.startswith(('portabandeja',)): continue
    m=g.mesh(i)
    if m is None or len(m.faces)==0: continue
    B.append((i,p,m))
def geo(m):
    b=fcl.BVHModel();b.beginModel(len(m.vertices),len(m.faces));b.addSubModel(m.vertices,m.faces);b.endModel();return b
def cls(p,i):
    if p.startswith('IRB') : return ('R2/' if '__01_2' in p else 'R1/')+p.split('/')[1]
    for a,b in (('SmartComponent_3','R1/garra'),('CI_GarraTubos','R1/garra'),('SmartComponent_4','V'),('CI_Ventosa','V'),('SmartComponent_5','GM'),('CI_GarraMontaje','GM')):
        if p.startswith(a): return b
    if re.match(r'(TuboMetal|Varilla|planchaMadera_6|reposabrazos_1|cojin(_[4678])?|cajaMontaje|bandejaTubos|bandejaMotaje)_\d+$',p) and i in g.ch: return 'pieza/'+re.sub(r'_\d+$','',p)
    if p.startswith('Flexley'): return 'AGV'+('T' if p.endswith('__01') else 'M')
    return 'fijo/'+p
ix={p:i for i,p,m in B}
O=[(i,p,cls(p,i),geo(m),m) for i,p,m in B]
if __name__=='__main__':
    print(collections.Counter(o[2].split('/')[0] for o in O),'dur',g.dur)
    for i,p,c,_,m in O: 
        if not c.startswith(('pieza','fijo')): print(p,'->',c,len(m.faces),m.extents.round(2))
    import itertools,time
    bmin=np.array([o[4].bounds[0] for o in O]);bmax=np.array([o[4].bounds[1] for o in O])
    C8=np.array(list(itertools.product((0,1),repeat=3)))
    cor=[np.c_[bmin[k]+C8*(bmax[k]-bmin[k]),np.ones(8)] for k in range(len(O))]
    n=len(O);cl=[o[2] for o in O];fcs=[fcl.CollisionObject(o[3]) for o in O]
    top=lambda c:c.split('/')[0]
    mov=[k for k in range(n) if top(cl[k]) in('R1','R2','V','GM','AGVT','AGVM','pieza')]
    def skip(a,b):
        A,Bq=top(cl[a]),top(cl[b])
        if A==Bq and A in('R1','R2','V','GM'): return True
        if {A,Bq}=={'pieza'} : return False
        s={cl[a],cl[b]}
        # base sobre su pedestal, herramienta en la brida
        if any(x.endswith('/Base') for x in s): return True
        if ({A,Bq}<={'R2','V'} or {A,Bq}<={'R2','GM'}) and any(x in('R2/Link6','R2/Link5') for x in s): return True
        return False
    log=collections.OrderedDict();last=[None]*n;pw=None;T=np.arange(t0,t1,dt);t_=time.time()
    prevrel={};BBX={}
    for t in T:
        m={};W=[g.world(o[0],t,m) for o in O]
        al=np.array([abs(np.linalg.det(w[:3,:3]))>.1 for w in W])
        lo=np.empty((n,3));hi=np.empty((n,3));mv=np.zeros(n,bool)
        for k,w in enumerate(W):
            if not al[k]: lo[k]=1e9;hi[k]=1e9;continue
            if last[k] is None or np.abs(w-last[k]).max()>1e-7:
                mv[k]=last[k] is not None;fcs[k].setTransform(fcl.Transform(w[:3,:3],w[:3,3]));q=(cor[k]@w.T)[:,:3];BBX[k]=(q.min(0),q.max(0));last[k]=w
            lo[k],hi[k]=BBX[k]
        for a in mov:
            if not al[a] or not mv[a]: continue
            cand=np.where(((lo[a]<hi)&(hi[a]>lo)).all(1))[0]
            for b in cand:
                if b==a or skip(a,b) or (mv[b] and b in mov and b<a): continue
                # se mueven juntos (pieza en la garra, carga en el AGV, piezas en la bandeja)
                R=np.linalg.inv(W[a])@W[b];key=(a,b);j=key in prevrel and np.abs(prevrel[key]-R).max()<3e-4;prevrel[key]=R
                if j and mv[b]: continue
                rq=fcl.CollisionRequest(num_max_contacts=50,enable_contact=True);rs=fcl.CollisionResult()
                if fcl.collide(fcs[a],fcs[b],rq,rs):
                    d=max(abs(c.penetration_depth) for c in rs.contacts);P=np.mean([c.pos for c in rs.contacts],0)
                    k=(cl[a],cl[b]);L=log.setdefault(k,[]);L.append((round(float(t),2),round(d*1000,1),P.round(3).tolist(),g.path(O[b][0])))
    print('instantes',len(T),'%.0f s'%(time.time()-t_))
    for k,L in log.items():
        # tramos
        s=[];
        for x in L:
            if s and x[0]-s[-1][1]<=dt*2.1: s[-1][1]=x[0]
            else: s.append([x[0],x[0],x[2]])
        print(k,'n',len(L),'tramos',len(s),[(a,b,c) for a,b,c in s[:3]])
