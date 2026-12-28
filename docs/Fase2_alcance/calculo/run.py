from pts import *
import re,json
from trimesh.collision import CollisionManager
np.set_printoptions(suppress=True,precision=0,linewidth=170)
tool=trimesh.load(D+'garra.stl');tool.apply_scale(.001)
ven=trimesh.load(D+'ventosa_4brazos.stl');ven.apply_scale(.001)
def cyl(r,a,b):
    a,b=np.array(a),np.array(b);return trimesh.creation.cylinder(radius=r,segment=[a,b])
def env(ms):
    c=CollisionManager()
    for k,m in ms.items(): c.add_object(k,m)
    return c
def Ms(f,M):
    m=trimesh.load(D+f);m.apply_scale(.001);m.apply_transform(M);return m
E1=env({'rack':Ms('rackTuberiasV2.stl',rack),'bandejaT':Ms('bandejaTubos.stl',fr([0,-1,0],[1,0,0],[0,0,1],[2.0846,-.2572,.412]))})
E2=env({'stCoj':Ms('stackCojines.stl',fr([1,0,0],[0,1,0],[0,0,1],[2.363349,-4.26522,0])),
 'stResp':Ms('stackRespaldos.stl',fr([-.89884,.438277,0],[-.438277,-.89884,0],[0,0,1],[1.697774,-4.064084,0])),
 'stRepo':Ms('stackReposabrazos.stl',fr([.5165333,-.856267,0],[.856267,.5165333,0],[0,0,1],[3.103,-4.18,0])),
 'cambiador':Ms('cambioHerramienta.stl',fr([0,-1,0],[1,0,0],[0,0,1],[3.351241,-3.378584,0])),
 'bandejaM':Ms('bandejaMotaje.stl',fr([0,-1,0],[1,0,0],[0,0,1],[2.5094,-1.9793,.415]))})
def robot_meshes(B,q,M,t):
    _,p2,p3,pw=fk(q,True); w=lambda p:(B@np.append(p,1))[:3]
    z=M[:3,2]; f=M[:3,3]
    d=dict(muneca=cyl(.05,f-.005*z,f-.12*z),antebrazo=cyl(.065,w(p3)+ (w(pw)-w(p3))*.25,w(pw)),brazo=cyl(.08,w(p2),w(p3)))
    if t is not None: g=t.copy();g.apply_transform(M);d['herr']=g
    return d
def ev(P,B,E,tl):
    g={}
    for k,M in P.items():
        base=re.sub(r'_[af]-?\d+$','',k);sols=[]
        Mb=np.linalg.inv(B)@M
        for q,ok in ik(Mb):
            if not ok: continue
            t=tl(k); cm=robot_meshes(B,q,M,t); hit=set(); dist=9
            for nn,m in cm.items():
                h,names=E.in_collision_single(m,return_names=True)
                hit|={f'{nn}-{x}' for x in names}
            sols.append((len(hit),-marg(q),abs(np.degrees(q[4]))<8,k,np.degrees(q),hit))
        g.setdefault(base,[]).extend(sols); g[base+'#r']=min(g.get(base+'#r',9),reach(Mb))
    for b in [x for x in g if not x.endswith('#r')]:
        s=sorted(g[b],key=lambda a:(a[0],a[2],a[1]))
        if not s: print(f'{b:22s} SIN SOLUCION  alcance {g[b+"#r"]*100:.0f}%');continue
        x=s[0];print(f'{b:22s} alc {g[b+"#r"]*100:3.0f}%  marg {-x[1]:4.0f}  n={len([a for a in s if a[0]==0]):2d}  {x[3].rsplit("_",1)[1]:5s} q={x[4]} {x[5] or ""}')
    return g
if __name__=='__main__':
    ev(P1,B1,E1,lambda k:tool); print()
    ev(P2,B2,E2,lambda k:None if k.startswith('camb') else tool if 'reposa' in k else ven)
