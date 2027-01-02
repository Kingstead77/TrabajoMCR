# Rearranque desde cualquier punto del ciclo: ir directo a Home, o recoger el brazo (ejes 2-6) y despues girar (eje 1)
import sys,re,collections
from glb import *
import fcl
g=G(sys.argv[1]);paso=float(sys.argv[2]) if len(sys.argv)>2 else .5
ROB={'Tubos':('IRB1300A_7_140__01',58.,('CI_GarraTubos',)),'Montaje':('IRB1300A_7_140__01_2',46.,('CI_Ventosa',))}
def rot(ax,a):
    x,y,z=ax;c,s=np.cos(a),np.sin(a);C=1-c;M=np.eye(4)
    M[:3,:3]=[[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]];return M
lg=lambda R:np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])/2
def bvh(m):
    b=fcl.BVHModel();b.beginModel(len(m.vertices),len(m.faces));b.addSubModel(m.vertices,m.faces);b.endModel();return b
ids=[i for i,x in enumerate(g.N) if 'mesh' in x and '_sensorPart_' not in g.path(i)]
M={i:g.mesh(i) for i in ids};ids=[i for i in ids if M[i] is not None and len(M[i].faces)]
GEO={i:bvh(M[i]) for i in ids};top=lambda i:g.path(i).split('/')[0]
for name,(rb,th,tools) in ROB.items():
    L={g.path(i).split('/')[1]:i for i in range(len(g.N)) if g.path(i).count('/')==1 and g.path(i).startswith(rb+'/')}
    nod=[L['Base']]+[L['Link%d'%k] for k in range(1,7)];T=np.arange(5,g.dur-1,.1)
    W=np.array([[g.world(n,t,m) for n in nod] for t in T for m in [{}]]) if False else []
    for t in T:
        m={};W.append([g.world(n,t,m).copy() for n in nod])
    W=np.array(W);rel=np.linalg.inv(W[:,:-1])@W[:,1:];h=int(round((th-5)/.1));q=[];ax=[]
    for k in range(6):
        D=np.linalg.inv(rel[h,k])@rel[:,k];v=np.array([lg(x) for x in D]);a=v[np.argmax(np.linalg.norm(v,axis=1))];a=a/np.linalg.norm(a)
        u=np.unwrap([np.arctan2(lg(x)@a,(np.trace(x[:3,:3])-1)/2) for x in D]);q.append(u-u[h]);ax.append(a)
    q=np.array(q).T;B0=W[h,0]
    def pose(d):
        w=[B0]
        for k in range(6): w.append(w[-1]@rel[h,k]@rot(ax[k],d[k]))
        return w
    print(name,'error de reconstruccion mm %.2f'%(1000*max(np.abs(pose(q[j])[6][:3,3]-W[j,6][:3,3]).max() for j in range(0,len(T),37))), 'giros max',np.degrees(np.abs(q).max(0)).round())
    # piezas moviles del robot: eslabones y herramienta tal como queda al arrancar
    th_={};m={}
    for i in ids:
        p=g.path(i).split('/')
        if p[0]==rb and p[1]!='Base': th_[i]=(int(p[1][4]),np.linalg.inv(g.world(nod[int(p[1][4])],th,m))@g.world(i,th,m))
        elif p[0] in tools: th_[i]=(6,np.linalg.inv(g.world(nod[6],th,m))@g.world(i,th,m))
    m={};env=[]
    for i in ids:
        if i in th_ or top(i) in(rb,) or re.search(r'_\d+$',top(i)) and i in g.ch and not top(i).startswith('Flexley') or top(i).startswith('deco_peaton'): continue
        w=g.world(i,0.1,m)
        if abs(np.linalg.det(w[:3,:3]))<.1: continue
        if top(i).startswith('IRB'): continue
        env.append((i,fcl.CollisionObject(GEO[i],fcl.Transform(w[:3,:3],w[:3,3]))))
    mg=fcl.DynamicAABBTreeCollisionManager();mg.registerObjects([o for _,o in env]);mg.setup()
    nom={id(GEO[i]):top(i) for i,_ in env}
    def choca(d):
        w=pose(d);R=set()
        for i,(k,r) in th_.items():
            x=w[k]@r;o=fcl.CollisionObject(GEO[i],fcl.Transform(x[:3,:3],x[:3,3]))
            for e,oe in env:
                if k<=1 and 'base' in top(e): continue
                rs=fcl.CollisionResult()
                if fcl.collide(o,oe,fcl.CollisionRequest(),rs): R.add(('herr' if k==6 and not g.path(i).startswith('IRB') else 'L%d'%k)+'-'+top(e))
        return R
    res=collections.defaultdict(collections.Counter);ej={}
    nT=0
    for j in range(0,len(T),int(round(paso/.1))):
        q0=q[j]
        if np.abs(q0).max()<.02: continue
        nT+=1;c0=choca(q0)
        H=np.zeros(6)
        def v(*k):
            x=q0.copy()
            for i in k: x[i-1]=0
            return x
        e2=abs(np.degrees(q0[1]))
        for nm,pts in (('directo',[q0,H]),('siempre',[q0,v(2,3),H]),('si eje2>-10',[q0,v(2,3),H] if e2>5 else [q0,H]),('si eje2>0',[q0,v(2,3),H] if e2>15 else [q0,H])):
            S=set()
            for a,b in zip(pts,pts[1:]):
                n=max(2,int(np.degrees(np.abs(b-a).max())/3))
                for s in np.linspace(0,1,n+1)[1:]: S|=choca(a+(b-a)*s)
            S-=c0
            for x in S: res[nm][x]+=1;ej.setdefault((nm,x),[]).append(round(T[j],1))
            res[nm]['ALGUNO']+=bool(S)
    print(name,'puntos de parada',nT)
    for nm in res: print('  ',nm,dict(res[nm]))
    for k,v in ej.items():
        if k[0]!='directo': k[0]!='siempre' and print('     ',k,[float(x) for x in v[:14]])
