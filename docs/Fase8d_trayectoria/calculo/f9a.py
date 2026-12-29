import os;os.environ['XC']='2.518'
exec(open('p7a.py').read())
PT,VIA,H2,dv,dg,PL=pickle.load(open('m7.pkl','rb'))
_q=pickle.load(open('m9f.pkl','rb'))[1]
PT={**PT,**{k:_q[k] for k in ('DepPlancha','DepCojin','DepRep1','DepRep2')}}
def L(f):
    m=trimesh.load(D+f); m.apply_scale(.001); return m
def P(X,Y,Z,t): return fr(X,Y,Z,t)
PL6=P([.8984552,-.4390652,0],[.3596744,.7359984,-.5735335],[.2518186,.5152942,.8191821],[1.7164,-4.0257,.6042])
CJ=lambda k:P([1,0,0],[0,1,0],[0,0,1],[2.2138,-4.1109,.4755+.05*(k-1)])
R1_=P([-.4431667,.7525347,-.4871291],[-.8616843,-.5074447,0],[-.2471911,.4197515,.87333],[2.995116,-4.005299,.5485875])
for nm,f in (('plancha','planchaMadera.stl'),('cojin','cojin.stl'),('rep','reposabrazos.stl'),('bandeja','bandejaMotaje.stl')):
    print(nm,L(f).bounds.round(4).tolist())
F=lambda n:B2@fk(np.radians(PT[n][2]))      # brida en mundo en el punto
dep={}
def place(nm,mesh,Mp,pick,drop,dz=0):
    pk=F(pick).copy(); pk[2,3]+=dz
    M=F(drop)@np.linalg.inv(pk)@Mp
    m=mesh.copy();m.apply_transform(M);dep[nm]=m
    e=(np.linalg.inv(pk)@Mp)
    print(nm,'mundo',m.bounds.round(4).tolist(),'giro z',round(math.degrees(math.atan2(M[1,0],M[0,0])),2),'inclin',round(math.degrees(math.acos(min(1,abs(M[2,2])))),3))
place('plancha',L('planchaMadera.stl'),PL6,'Plancha','DepPlancha')
for k in (5,1): place(f'cojin{k}',L('cojin.stl'),CJ(k),'Cojin5','DepCojin',-.05*(5-k))
place('rep1',L('reposabrazos.stl'),R1_,'Reposa','DepRep1');place('rep2',L('reposabrazos.stl'),R1_,'Reposa','DepRep2')
b=Ms('bandejaMotaje.stl',BM);print('bandeja',b.bounds.round(4).tolist())
dep.pop('cojin1')
from trimesh.collision import CollisionManager
C=CollisionManager()
for k,m in {**dep,'bandeja':b}.items(): C.add_object(k,m)
ks=list(dep)+['bandeja']
for i,a in enumerate(ks):
    A=CollisionManager();A.add_object(a,{**dep,'bandeja':b}[a])
    for c in ks[i+1:]:
        d,_=A.in_collision_single({**dep,'bandeja':b}[c],return_names=True)
        print(a,c,'CHOCA' if d else '%.1f mm'%(1000*A.min_distance_single({**dep,'bandeja':b}[c])))
