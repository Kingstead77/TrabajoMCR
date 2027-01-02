import sys,re;sys.path.insert(0,'/home/claude/f9')
from glb import *
def pos(f,dt,T):
    g=G(f);R={}
    for nom,t in T.items():
        m={};L=[]
        for i in range(len(g.N)):
            p=g.path(i)
            if '/' in p.rstrip('/') or not re.match(r'(TuboMetal|Varilla|planchaMadera_6|cojin(_[4678])?|reposabrazos_1|bandejaTubos|bandejaMotaje|cajaMontaje)_\d+$',p): continue
            W=g.world(i,t+dt,m)
            if abs(np.linalg.det(W[:3,:3]))<.1: continue
            L.append((re.sub(r'_\d+$','',p),W[:3,3]*1000))
        R[nom]=sorted(L,key=lambda x:(x[0],*x[1].round(0)))
    return R
D='/mnt/user-data/uploads/Trabajo/docs/videos/_to_delete/tomas_f8/'
T={'fin bandeja tubos 1':54.0,'fin bandeja tubos 2':116.5,'fin montaje':38.0,'tercera caja':162.0}
a=pos(D+'f13_2.glb',0,T);b=pos(D+'f13_5.glb',1.6,T)
for k in T:
    mx=0;n=0
    for s in set(x[0] for x in a[k]):
        A=[x[1] for x in a[k] if x[0]==s];Bq=[x[1] for x in b[k] if x[0]==s]
        for p in A:
            d=min([np.linalg.norm(p-q) for q in Bq] or [999])
            n+=1
            if d<60: mx=max(mx,d)
            else: print('   sin pareja',k,s,p.round(0),round(d))
    print(k,'piezas',n,'diferencia maxima %.2f mm'%mx)
print('--- respecto a su bandeja')
def relb(f,t,tray,pat):
    g=G(f);m={};B=None;L=[]
    for i in range(len(g.N)):
        p=g.path(i).rstrip('/')
        if '/' in p or i not in g.ch and not re.match(tray+r'_\d+$',p): continue
        W=g.world(i,t,m)
        if abs(np.linalg.det(W[:3,:3]))<.1: continue
        if re.match(tray+r'_\d+$',p): L.append(('B',W,p))
        elif re.match(pat,p): L.append((re.sub(r'_\d+$','',p),W,p))
    out=[]
    for _,Wb,pb in [x for x in L if x[0]=='B']:
        I=np.linalg.inv(Wb);Q=sorted([(s,tuple((I@W)[:3,3]*1000)) for s,W,_ in L if s!='B' and np.linalg.norm((I@W)[:3,3])<.6],key=lambda x:(x[0],round(x[1][0]),round(x[1][1])))
        out.append((len(Q),Q))
    return sorted(out,key=lambda x:-x[0])
for tray,pat,ts in(('bandejaTubos',r'(TuboMetal|Varilla)_\d+$',(57,120,183,246)),('bandejaMotaje',r'(planchaMadera_6|cojin(_[4678])?|reposabrazos_1)_\d+$',(41,95,149,203,257))):
    for t in ts:
        A=relb(D+'f13_2.glb',t,tray,pat)[0];C=relb(D+'f13_5.glb',t+1.5,tray,pat)[0]
        d=[np.linalg.norm(np.subtract(x[1],y[1])) for x,y in zip(A[1],C[1]) if x[0]==y[0] or 'cojin' in x[0]]
        print(tray,t,'piezas',A[0],C[0],'max %.2f mm'%max(d or [0]))
