# compara por donde pasa cada pieza, AGV, portabandeja y peaton en dos tomas .glb (recorrido geometrico, sin depender del desfase)
import sys,re,collections
from glb import *
from scipy.spatial import cKDTree
def tr(f):
    g=G(f);R={};T=np.arange(0,g.dur,.05)
    for i,x in enumerate(g.N):
        if 'mesh' not in x: continue
        j=i;mov=False
        while j is not None: mov|=j in g.ch;j=g.par.get(j)
        p=g.path(i)
        if not mov or p.startswith(('IRB','CI_')) : continue
        V=g.mesh(i)
        if V is None: continue
        c=np.r_[V.bounds.mean(0),1];W=[g.world(i,t) for t in T]
        P=np.array([(w@c)[:3] for w in W if abs(np.linalg.det(w[:3,:3]))>.1])
        R.setdefault(re.sub(r'_\d+$','',p) if i in g.ch else p,[]).append(P)
    return {k:np.vstack([q for q in v if len(q)]) for k,v in R.items() if any(len(q) for q in v)}
A,B=tr(sys.argv[1]),tr(sys.argv[2])
print('solo en la primera',sorted(set(A)-set(B)),'| solo en la segunda',sorted(set(B)-set(A)))
for k in sorted(set(A)&set(B)):
    a,b=A[k],B[k];d=cKDTree(a).query(b)[0]*1000;e=cKDTree(b).query(a)[0]*1000
    ra=np.unique(a.round(4),axis=0,return_counts=True);rb=np.unique(b.round(4),axis=0,return_counts=True)
    qa=ra[0][ra[1]>40];qb=rb[0][rb[1]>40]
    r=cKDTree(qa).query(qb)[0].max()*1000 if len(qa) and len(qb) else float('nan')
    print('%-34s recorrido p99 %.1f / %.1f mm | sitios de reposo %d y %d, dif max %.2f mm'%(k,np.percentile(d,99),np.percentile(e,99),len(qa),len(qb),r))
