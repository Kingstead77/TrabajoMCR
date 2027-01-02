# compara el recorrido de la brida de los dos robots en dos tomas .glb: misma geometria y tiempos
import sys
from glb import *
def tr(f):
    g=G(f);R={}
    for i in range(len(g.N)):
        p=g.path(i)
        if p.startswith('IRB') and p.split('/')[1:2]==['Link6'] and len(p.split('/'))<=3 and i not in R:
            k='Montaje' if '__01_2' in p else 'Tubos'
            if k in R: continue
            T=np.arange(0,g.dur,.04);R[k]=(T,np.array([(g.world(i,t)[:3,3]) for t in T]),p)
    return g,R
a,A=tr(sys.argv[1]);b,B=tr(sys.argv[2])
print('dur',a.dur,b.dur)
from scipy.spatial import cKDTree
for k in A:
    Ta,Pa,n=A[k];Tb,Pb,_=B[k]
    n2=min(len(Pa),len(Pb))
    d1=cKDTree(Pa).query(Pb)[0]*1000;d2=cKDTree(Pb).query(Pa)[0]*1000
    print(k,n,'| distancia entre recorridos mm: p99 %.1f max %.1f / p99 %.1f max %.1f'%(np.percentile(d1,99),d1.max(),np.percentile(d2,99),d2.max()))
    # desfase temporal optimo por tramos de 20 s
    for s in range(20,int(min(a.dur,b.dur))-25,40):
        i0=int(s/.04);w=int(15/.04);best=min((np.linalg.norm(Pa[i0:i0+w]-Pb[i0+o:i0+o+w],axis=1).mean()*1000,o*.04) for o in range(-300,300,2) if i0+o>=0 and i0+o+w<=len(Pb) and i0+w<=len(Pa))
        print('   t=%d: desfase %.2f s, error medio %.1f mm'%(s,best[1],best[0]))
