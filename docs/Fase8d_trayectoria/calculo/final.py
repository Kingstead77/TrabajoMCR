from pts import *
from run import Ms,robot_meshes,cyl,tool,ven,rack
from trimesh.collision import CollisionManager
import json
np.set_printoptions(suppress=True,precision=1,linewidth=170)
up=np.array([0,0,1.])
def box(b,M,sh=0):
    b=np.array(b);m=trimesh.creation.box(extents=b[1]-b[0]-2*sh);m.apply_translation((b[0]+b[1])/2);m.apply_transform(M);return m
BT=[[-.0247,-.405,-.003],[.0013,.495,.023]];BV=[[-.00234,-.5025,-.00514],[.01686,.5205,.01406]]
def bar(M,b): # cilindro
    b=np.array(b);c=(b[0]+b[1])/2;r=(b[1][0]-b[0][0])/2
    w=lambda p:(M@np.append(p,1))[:3];return cyl(r-.0002,w([c[0],b[0][1],c[2]]),w([c[0],b[1][1],c[2]]))
sc1={'rack':Ms('rackTuberiasV2.stl',rack),'bandeja':Ms('bandejaTubos.stl',fr([0,-1,0],[1,0,0],[0,0,1],[2.0846,-.2572,.412]))}
import os
XC=float(os.environ.get("XC","2.05"))
BM=fr([0,-1,0],[1,0,0],[0,0,1],[XC+.1,-1.9793,.415])
sc2={'stCoj':Ms('stackCojines.stl',fr([1,0,0],[0,1,0],[0,0,1],[2.363349,-4.26522,0])),
 'stResp':Ms('stackRespaldos.stl',fr([-.89884,.438277,0],[-.438277,-.89884,0],[0,0,1],[1.697774,-4.064084,0])),
 'stRepo':Ms('stackReposabrazos.stl',fr([.5165333,-.856267,0],[.856267,.5165333,0],[0,0,1],[3.103,-4.18,0])),
 'cambiador':Ms('cambioHerramienta.stl',fr([0,-1,0],[1,0,0],[0,0,1],[3.351241,-3.378584,0])),'bandeja':Ms('bandejaMotaje.stl',BM)}
def solve(B,Ms_,tl,objs,lim=(-179,179),prev=None):
    out=[]
    cm=CollisionManager()
    for k,m in objs.items(): cm.add_object(k,m)
    for M in Ms_:
        for q,ok in ik(np.linalg.inv(B)@M):
            d=np.degrees(q)
            if not ok or not lim[0]<=d[0]<=lim[1]: continue
            hit={}
            for nn,m in robot_meshes(B,q,M,tl).items():
                h,nm,dat=cm.in_collision_single(m,return_names=True,return_data=True)
                for x in dat:
                    k=nn+'-'+[a for a in x.names if a!='__external'][0]; hit[k]=max(hit.get(k,0),x.depth*1000)
            hit={k:round(v,1) for k,v in hit.items() if v>.3}
            out.append((len(hit),abs(d[4])<8,-marg(q),d,M,hit))
    global REF
    w=np.array([1,1,1,.5,1,.2])
    return sorted(out,key=lambda a:(a[0],a[1],np.abs((a[3]-REF)*w).sum()))
def show(nm,s,B):
    if not s: print(f'{nm:18s} NO ALCANZABLE');return None
    x=s[0];print(f'{nm:18s} alc {reach(np.linalg.inv(B)@x[4])*100:3.0f}% marg {-x[2]:3.0f} lib {sum(a[0]==0 for a in s):2d} q={x[3]} {x[5] or ""}');return x
RES={'T':[],'M':[]}
PEND={}
def add(r,nm,s,B,save=True):
    if nm.endswith('Apr'): PEND['a']=(nm,s); return
    if 'a' in PEND:
        na,sa=PEND.pop('a'); t=s[0]
        same=[a for a in sa if np.abs(a[4][:3,:3]-t[4][:3,:3]).max()<1e-6]
        same.sort(key=lambda a:(a[0],np.abs(a[3]-t[3]).sum())); _put(r,na,same,B,save)
    _put(r,nm,s,B,save)
def _put(r,nm,s,B,save=True):
    x=show(nm,s,B)
    if x and save: RES[r].append((nm,(np.linalg.inv(B)@x[4]).tolist(),x[3].tolist(),x[0]))
if __name__=='__main__':
    REF=np.array([-47,30,22,0,-55,2.])
    # --- robot tubos
    tubs={f'tubo{k}':bar(tubo(k),BT) for k in range(6)}; vs={f'var{k}':bar(vari(k),BV) for k in range(6)}
    for nm,pf,c,off,g,me in (('Tubo',tubo,cT,.0268,.128,'tubo0'),('Varilla',vari,cV,.0302,.1314,'var0')):
        p=rot(pf(0),c)
        def mk(p):
            L=[]
            for f in (1,-1):
                z=-Xr;y=f*Yb;x=np.cross(y,z);s=-np.sign(x[2])
                if s>0: L.append(tcp(z,y,p,(off,0,g)))
            return L
        o={**sc1,**tubs,**vs};o.pop(me)
        for sfx,d in (('Apr',.15*Xr),('',0*Xr),('Sube',.06*up)): add('T',f'pPick{nm}{sfx}',solve(B1,mk(p+d),tool,o),B1)
    REF=np.array([95,45,10,0,35,5.]);slots=[24,61.5,99,136.5,174,208,238.5,269];placed={}
    for i,s in enumerate(slots):
        r,of,L=((.013,.0268,.45) if i<5 else (.0096,.0302,.5115)); o=-1
        c=np.array([2.0846,-.2572+.175-s/1000,.422+r])
        def mk(p):
            LL=[]
            for f in (1,-1):
                y=np.array([f,0,0]);x=np.cross(y,-up);sg=np.sign(np.dot(x,[0,-1,0]))*o
                if sg>0: LL.append(tcp(-up,y,p,(of,0,.141-r)))
            return LL
        for sfx,d in (('Apr',.15),('',0)): add('T',f'pSlot{i+1}{sfx}',solve(B1,mk(c+d*up),tool,{**sc1,**placed}),B1)
        placed[f'b{i+1}']=cyl(r-.0002,c-[L,0,0],c+[L,0,0])
    REF=np.array([-2,35,5,0,50,0.])
    print()
    def vs_(p,nv,yaws=(0,180)):
        nv=np.array(nv,float);t=n(np.cross([0,0,1],nv)) if abs(nv[2])<.999 else np.array([1.,0,0]);b=np.cross(nv,t)
        return [tcp(-nv,math.cos(math.radians(a))*t+math.sin(math.radians(a))*b,p,(0,0,.1205)) for a in yaws]
    PB=[[-.225,-.12189,0],[.25,.15,.02]];CB=[[-.0584,-.3527,.0004],[.3716,.0473,.0604]];RB=[[-.0197,-.2596,.0005],[.0203,.2744,.0255]]
    pls={f'pl{k}':box(PB,pl(k),.0003) for k in range(5)}; cj={f'coj{k}':box(CB,fr([1,0,0],[0,1,0],[0,0,1],[2.2138,-4.11094,.47546+.05*k]),.0003) for k in range(5)}
    def rp(k,ex=0): return part(xR,yR,nR,np.array([2.995116,-4.005299,.5485875]) if k==0 else np.array([3.0232451+.02*(k-1),-4.0432250-.04*(k-1),.5692643+.02*(k-1)])-ex*k*xR)
    al={**sc2,**pls,**cj}
    c1=rot(pl(4),[.0125,.014,.020]);
    for sfx,d in (('Apr',.15),('',0)): add('M',f'pPlancha{sfx}',solve(B2,vs_(c1+d*nP,nP),ven,al),B2)
    for k in (5,1):
        p=np.array([2.3704,-4.26364,.47546+.05*(k-1)+.0604]);o={a:b for a,b in al.items() if not a.startswith('coj') or int(a[3:])<k}
        for sfx,d in (('Apr',.15),('',0)): add('M',f'pCojin{k}{sfx}',solve(B2,vs_(p+d*up,up),ven,o),B2)
    REF=np.array([-140,-50,-165,0,-20,0.])
    for ex in (0,):
        rs={f'rep{k}':box(RB,rp(k,ex),.0003) for k in range(1,6)}
        p=rot(rp(0),[.0003,.0074,.013])
        for sfx,d in (('Apr',.15),('',0)): add('M',f'pReposa{sfx}',solve(B2,[tcp(-nR,f*yR,p+d*nR,(.0201,0,.1275)) for f in (1,-1) if np.dot(np.cross(f*yR,-nR),-xR)>0],tool,{**sc2,**rs}),B2)
    dep={};lim=(-179,-60);REF=np.array([-160,50,0,0,40,-160.])
    pcs=[('DepPlancha',[XC+.245,-2.054,.425+.020],(.475,.272,.02)),('DepCojin',[XC-.2225,-2.054,.425+.060],(.43,.40,.06))]
    for nm,p,e in pcs:
        for sfx,d in (('Apr',.15),('',0)): add('M',f'p{nm}{sfx}',solve(B2,vs_(np.array(p)+d*up,up),ven,{**sc2,**dep},lim),B2)
        dep[nm]=box([[-e[0]/2,-e[1]/2,-e[2]],[e[0]/2,e[1]/2,0]],fr([1,0,0],[0,1,0],[0,0,1],p),.0005)
    for i,yy in enumerate((-2.429,-2.340)):
        for sfx,d in (('Apr',.15),('',0)):
            add('M',f'pDepRep{i+1}{sfx}',solve(B2,[tcp(-up,np.array([f,0,0]),np.array([XC,yy,.4375+d]),(.0201,0,.1275)) for f in (1,-1) if np.cross([f,0,0],-up)[1]<0],tool,{**sc2,**dep},lim),B2)
        dep[f'r{i+1}']=box([[-.267,-.02,-.0125],[.267,.02,.0125]],fr([1,0,0],[0,1,0],[0,0,1],[XC,yy,.4375]),.0005)
    h=.250
    for sfx,d in (('Apr',.15),('',0)): add('M',f'pCaja{sfx}',solve(B2,vs_([2.175,-2.154,.415+h+d],up),ven,sc2,lim),B2)
    REF=np.array([-90,35,-5,0,60,-90.])
    for k in (1,2,3):
        for sfx,d in (('Apr',.10),('',0)): add('M',f'pAGV{k}{sfx}',solve(B2,vs_([1.324,-3.247,.370+h*k+d],up),ven,sc2),B2)
    REF=np.array([-100,-40,-165,0,30,0.])
    for nm,yy in (('Vent',-3.1088),('Garra',-3.6586)):
        for sfx,d in (('Apr',.15),('',0)):
            L=[tcp([1,0,0],[0,math.cos(a),math.sin(a)],[3.293,yy,.946+d],(0,0,.040)) for a in (0.0,)]
            add('M',f'pCamb{nm}{sfx}',solve(B2,L,cyl(.025,[0,0,0],[0,0,.105]),sc2),B2)
    json.dump(RES,open('res.json','w'))
