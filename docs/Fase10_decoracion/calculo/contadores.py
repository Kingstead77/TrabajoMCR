import sys;sys.path.insert(0,'/home/claude/f9')
from glb import *
g=G(sys.argv[1])
I={g.path(i):i for i in range(len(g.N))}
for n in ('tambor_T10','tambor_T1','tambor_M10','tambor_M1','tambor_C1'):
    k=[p for p in I if n in p.split('/') and 'mesh' in g.N[I[p]]]
    i=I[k[0]];L=[];l=None
    for t in np.arange(0,g.dur,.5):
        R=g.world(i,t)[:3,:3];a=round(np.degrees(np.arctan2(R[2,1],R[1,1])))%360
        if l is None or a!=l: L.append((round(float(t),1),a/36))
        l=a
    print(n,[x for x in L if abs(x[1]-round(x[1]))<.03])
print([p for p in I if 'luz' in p]);print(g.g.get('animations')[0]['channels'][0]); print(len(g.g['materials']))
