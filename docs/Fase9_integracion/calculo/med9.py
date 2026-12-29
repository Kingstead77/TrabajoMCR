# Mide el ciclo en la exportacion: vueltas, paradas, sitio de cada pieza, cajas, AGV y retardos
import sys,re,numpy as np,collections
from glb import *
g=G(sys.argv[1]);dt=.1;T=np.arange(0,g.dur,dt)
N={}
for i,x in enumerate(g.N):
    p=g.path(i)
    if 'mesh' in x and i in g.ch and re.match(r'(TuboMetal|Varilla|planchaMadera_6|reposabrazos_1|cojin(_[4678])?|cajaMontaje|bandejaTubos|bandejaMotaje)_\d+$',p): N[i]=p
A={i:g.path(i) for i,x in enumerate(g.N) if g.path(i).startswith('Flexley')}
tr={}
for i in list(N)+list(A):
    P=np.full((len(T),3),np.nan)
    for k,t in enumerate(T):
        w=g.world(i,t)
        if abs(np.linalg.det(w[:3,:3]))>.1: P[k]=w[:3,3]*1000
    tr[i]=P
def life(i): 
    a=~np.isnan(tr[i][:,0]);return (T[a][0],T[a][-1]) if a.any() else (None,None)
def stop(i,lo,hi):
    P=tr[i];d=np.abs(np.diff(P[:,0]))<.05;k=np.where(d&(P[:-1,0]>lo)&(P[:-1,0]<hi))[0];return (T[k[0]],T[k[-1]+1],P[k[-1]]) if len(k) else None
def fam(f): return sorted([i for i in N if re.sub(r'_\d+$','',N[i])==f],key=lambda i:life(i)[0] or 0)
print('duracion',round(g.dur,1))
for f,lo,hi,z in (('bandejaMotaje',1500,4000,1),('bandejaTubos',2000,2200,1)):
    ini=[];off=collections.Counter()
    for i in fam(f):
        s=stop(i,lo,hi);l=life(i);
        if not s: continue
        k=int(round(s[1]/dt))-1;pz=[]
        for j in N:
            if N[j].startswith(('bandeja','caja')): continue
            q=tr[j][k]
            if not np.isnan(q[0]) and abs(q[1]-s[2][1])<700 and (q[1]>-2700) and abs(q[0]-s[2][0])<700 and abs(q[2]-430)<40: pz.append((re.sub(r'_\d+$','',N[j]),tuple((q-s[2]).round(1).tolist())))
        ini.append((round(float(s[0]),1),round(float(s[1]),1),s[2].round(1).tolist(),len(pz),l[1]));
        for a in pz: off[(('cojin' if a[0].startswith('cojin') else a[0]),a[1])]+=1
    print(f,len(ini));[print('  para',a) for a in ini];print('  intervalos entre llegadas',np.diff([a[0] for a in ini]).round(1).tolist())
    for k,v in sorted(off.items()): print('   ',k,v)
print('cajas')
for i in fam('cajaMontaje'):
    l=life(i);s=stop(i,2000,2400);P=tr[i];q=np.where(np.abs(P[:,0]-1324)<8)[0]
    ant=[life(j) for j in fam('bandejaMotaje')]
    print('  aparece',round(float(l[0]),1),'fin',round(float(l[1]),1),'para',None if not s else s[2].round(1).tolist(),'en AGV',None if not len(q) else (round(float(T[q[0]]),1),P[q[len(q)//2]].round(1).tolist()))
for i in A:
    P=tr[i];h=P[0];o=np.linalg.norm(P-h,axis=1)>5;e=np.diff(o.astype(int));print(A[i],'salidas',(e==1).sum(),'vueltas',(e==-1).sum(),'t',T[:-1][e==1].round(1).tolist(),T[:-1][e==-1].round(1).tolist(),'error al volver mm',round(float(np.nanmax([np.linalg.norm(P[k+1]-h) for k in np.where(e==-1)[0]] or [0])),2))
viv=[sum(~np.isnan(tr[i][int(t/dt),0]) for i in N) for t in np.arange(5,g.dur,54.4)];print('objetos vivos',viv)
