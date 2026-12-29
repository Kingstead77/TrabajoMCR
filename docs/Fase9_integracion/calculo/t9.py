# Fase 9: salida de tubos y varillas de la estanteria con los eslabones reales del robot
import sys;F='/mnt/user-data/uploads/Trabajo/docs/videos/_to_delete/tomas_f8/proyectoAbastecimiento_F9_integracion.glb'
A_=sys.argv[1:];sys.argv=['x',F]
import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()): exec(open('chg.py').read().split('if __name__==')[0])
from plan import allq,line,ik
from model import B1,fk,R,A1,H1,A2,A3,L4,LIM
import math
def TL(q):
    T=[np.eye(4)]
    def ad(M,r,p):
        N=np.eye(4);N[:3,:3]=r;N[:3,3]=p;return M@N
    a=ad(np.eye(4),R('z',q[0]),[0,0,0]);T.append(a);a=ad(a,R('y',q[1]),[A1,0,H1]);T.append(a);a=ad(a,R('y',q[2]),[0,0,A2]);T.append(a)
    a=ad(a,R('x',q[3]),[0,0,A3]);T.append(a);a=ad(a,R('y',q[4]),[L4,0,0]);T.append(a);a=ad(a,R('x',q[5]),[0,0,0]);T.append(a);return T
def find(p): return [o for o in O if o[1].startswith(p)]
rob=[o for o in O if o[2].startswith('R1/Link')];gar=[o for o in O if o[2]=='R1/garra']
q0=None
te=g.dur-.01
qe=np.radians([x['extras']['ABB_ro_int_jointvalues'] for x in g.N if x.get('name')=='IRB1300A_7_140__01'][0]);qe=np.array(qe) if False else np.array([x['extras']['ABB_ro_int_jointvalues'] for x in g.N if x.get('name')=='IRB1300A_7_140__01'][0])
T0=TL(qe);L0={}
for o in rob:
    k=int(o[2][-1]);L0[o[0]]=(k,np.linalg.inv(B1@T0[k])@g.world(o[0],te))
for o in gar: L0[o[0]]=(6,np.linalg.inv(B1@T0[6])@g.world(o[0],te))
# comprobacion: brida del modelo frente a garra real
fl=np.linalg.inv(B1@fk(qe))@g.world([i for i,x in enumerate(g.N) if x.get('name')=='garra'][0],te);print('garra en la brida (debe ser identidad)',np.abs(fl-np.eye(4)).max().round(5))
est=[o for o in O if o[2].startswith('fijo') and not o[1].startswith(('baseRobot','Fence'))]
SC=[(o[1],fcl.CollisionObject(o[3],fcl.Transform(g.world(o[0],0)[:3,:3],g.world(o[0],0)[:3,3]))) for o in est]
tubo=[o for o in O if o[1]=='TuboMetal_2' and o[2].startswith('pieza')][0];vari=[o for o in O if re.match(r'Varilla_\d+$',o[1]) and o[2].startswith('pieza') and abs(np.linalg.det(g.world(o[0],1.)[:3,:3]))>.1][0];print('barras',tubo[1],tubo[2],vari[1],vari[2])
def poses(q,bar,rel):
    T=TL(np.radians(q));r=[(o[2],o[3],B1@T[L0[o[0]][0]]@L0[o[0]][1]) for o in rob+gar if not o[1].endswith('dedo1')]
    if bar is not None: r.append(('barra',bar[3],B1@T[6]@rel))
    return r
def dist(q,bar,rel,solo=None):
    best=(9,)
    for n_,ge,W in poses(q,bar,rel):
        a=fcl.CollisionObject(ge,fcl.Transform(W[:3,:3],W[:3,3]))
        for m_,b in SC:
            if 'rack' not in m_ and 'Tubo' not in m_ and 'Vari' not in m_: continue
            rs=fcl.CollisionResult()
            if fcl.collide(a,b,fcl.CollisionRequest(),rs): return (-1,n_,m_)
            d=fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
            if d<best[0]: best=(d,n_,m_)
    return best
Xr=np.array([.7117757,-.7024068,0]);up=np.array([0,0,1.])
def sh(M,v): N=M.copy();N[:3,3]+=v;return N
names,path,_=pickle.load(open('t.pkl','rb'))
JP={'PickTubo':np.array([15,30,30,0,30,4.]),'PickVarilla':np.array([10,15,45,0,30,3.])}
if __name__=='__main__':
    import itertools
    for n_,bar,Ls in (('PickTubo',tubo,(.06,.08,.085,.09,.095,.105)),('PickVarilla',vari,(.075,.085,.09,.095,.1))):
        p=path[names.index(n_)];qp=np.array(p[2]);M=B1@fk(np.radians(qp))
        # barra apoyada: pose de la pieza al aparecer
        t0=[t for t in np.arange(0,60,.1) if abs(np.linalg.det(g.world(bar[0],t)[:3,:3]))>.1][0];rel=np.linalg.inv(B1@TL(np.radians(qp))[6])@g.world(bar[0],t0)
        print(n_,'reposo',g.world(bar[0],t0)[:3,3].round(4))
        for L in Ls:
            l2=line(B1,M,sh(M,L*up),qp,12);l3=line(B1,sh(M,L*up),sh(M,L*up+.15*Xr),l2[-1],15) if l2 else None
            if not l3: print(n_,L,'sin alcance');continue
            jp=JP[n_];l4=[l3[-1]+(jp-l3[-1])*s for s in np.linspace(0,1,40)]
            D=[dist(q,bar,rel) for q in l2[2:]];E=[dist(q,bar,rel) for q in l3];Fv=[dist(q,bar,rel) for q in l4[1:]]
            f=lambda D:(lambda m:(round(m[0]*1000,1),*m[1:]))(min(D,key=lambda x:x[0]))
            print(n_,'sube %d mm'%round(L*1000),'| subida',f(D),'| retirada',f(E),'| hacia la bandeja',f(Fv),l2[-1].round(1),l3[-1].round(1))
