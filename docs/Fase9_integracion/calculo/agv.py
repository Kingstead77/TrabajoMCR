import sys
from glb import *
g=G(sys.argv[1])
for i,x in enumerate(g.N):
    if g.path(i).startswith('Flexley'):
        l=None;L=[]
        for t in np.arange(0,float(sys.argv[2]),.5):
            p=(g.world(i,t)[:3,3]).round(2).tolist()
            if p!=l: L.append((round(t,1),p[:2]))
            l=p
        print(g.path(i),L)
