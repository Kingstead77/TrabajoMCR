# Distancia entre el peaton y el AGV en una toma .glb: python3 separacion_peaton.py toma.glb t_inicial t_final
import sys;sys.path.insert(0,sys.path[0])
from glb import *
g=G(sys.argv[1]);print('dur',g.dur)
P=[i for i in range(len(g.N)) if 'mesh' in g.N[i] and g.path(i).startswith('deco_peaton')]
A=[i for i in range(len(g.N)) if 'mesh' in g.N[i] and g.path(i).startswith('Flexley') and '__01_2' in g.path(i).split('/')[0]]
print(len(P),len(A),set(g.path(i).split('/')[0] for i in P+A))
MP={i:g.mesh(i) for i in P+A}
def box(L,t):
    m={};V=[]
    for i in L:
        if MP[i] is None: continue
        W=g.world(i,t,m);V.append((MP[i].vertices@W[:3,:3].T+W[:3,3]))
    V=np.vstack(V);return V.min(0),V.max(0)
pv=None;mi=(9,)
for t in np.arange(float(sys.argv[2]),min(float(sys.argv[3]),g.dur),.1):
    a=box(A,t);p=box(P,t)
    gx=max(p[0][0]-a[1][0],a[0][0]-p[1][0]);gy=max(p[0][1]-a[1][1],a[0][1]-p[1][1])
    # separacion de cajas
    s=max(gx,gy) if (gx<0 or gy<0) else float(np.hypot(gx,gy))
    if s<mi[0]: mi=(s,t,gx,gy)
    if int(round(t*10))%5==0: print('%.1f agv x %.2f..%.2f  peaton y %.2f..%.2f  sep %.2f'%(t,a[0][0],a[1][0],p[0][1],p[1][1],s))
print('min',mi)
