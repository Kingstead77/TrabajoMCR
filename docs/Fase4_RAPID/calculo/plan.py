import final as F, sys, pickle
from final import *
VMAX=np.array([250,220,300,450,400,700.])
ZD=np.array([0,0,-1.])
def allq(B,M):
    out=[]
    for q,ok in ik(np.linalg.inv(B)@M):
        d=np.degrees(q)
        if d[2]<-100 or not ok: continue
        # solo de frente: muneca delante del eje 1
        pw=fk(q,True)[3]
        if pw[0]*math.cos(q[0])+pw[1]*math.sin(q[0])<0: continue
        for w4 in (0,360,-360):
            for w6 in (0,360,-360):
                e=d+np.array([0,0,0,w4,0,w6])
                if abs(e[3])>200 or abs(e[5])>270 or abs(e[0])>178: continue
                out.append(e)
    return out
def t(a,b): return np.max(np.abs(a-b)/VMAX)
def cost(a,b): return t(a,b)+.15*np.sum(np.abs(a-b)/VMAX)
def line(B,M0,M1,q0,n_=12):
    q=np.array(q0,float);Q=[q]
    for s in np.linspace(0,1,n_+1)[1:]:
        M=M0.copy();M[:3,3]=(1-s)*M0[:3,3]+s*M1[:3,3]
        c=allq(B,M)
        if not c: return None
        q=min(c,key=lambda e:np.abs(e-q).sum())
        if np.abs(q-Q[-1]).max()>25: return None
        Q.append(q)
    return Q
def cm_of(d):
    c=CollisionManager()
    for k,m in d.items(): c.add_object(k,m)
    return c
def bx(c,e): m=trimesh.creation.box(extents=e);m.apply_translation(c);return m
def base(B): # columna propia
    o=B[:3,3]; return {'base':bx(o+[0,0,-.17],[.34,.34,.34]),'columna':cyl(.15,o,o+[0,0,.40])}
def links(B,q,tl,pay,inf=0):
    M=B@fk(np.radians(q)); d=robot_meshes(B,np.radians(q),M,tl)
    if pay is not None:
        g=pay.copy();g.apply_transform(M);d['pieza']=g
    return d
def free(B,q,tl,pay,E,own):
    d=links(B,q,tl,pay)
    for k,m in d.items():
        if E.in_collision_single(m): 
            return False,(k,E.in_collision_single(m,return_names=True)[1])
    for k in ('herr','pieza'):
        if k in d and own.in_collision_single(d[k]): return False,(k,'propio')
    if 'pieza' in d:
        c=CollisionManager();c.add_object('b',d['brazo']);
        if c.in_collision_single(d['pieza']): return False,('pieza','brazo')
    return True,None
def seg(B,a,b,tl,pay,E,own,step=4):
    n_=max(2,int(np.abs(b-a).max()/step))
    for s in np.linspace(0,1,n_+1):
        ok,w=free(B,a+(b-a)*s,tl,pay,E,own)
        if not ok: return False,w
    return True,None
def route(B,a,b,tl,pay,E,own):
    ok,w=seg(B,a,b,tl,pay,E,own)
    if ok: return [],t(a,b),None
    best=None;c=[]
    for f in (.1,.25,.4,.5,.6,.75,.9):
        for q2 in (-45,-30,-15,0,15,30):
            for q3 in (0,15,30,45):
                j5=90-q2-q3
                if not 25<=j5<=115: continue
                v=np.array([a[0]+f*(b[0]-a[0]),q2,q3,0,j5,a[5]+f*(b[5]-a[5])]);c.append((cost(a,v)+cost(v,b),v))
    c.sort(key=lambda x:x[0])
    for k,v in c:
        if seg(B,a,v,tl,pay,E,own,8)[0] and seg(B,v,b,tl,pay,E,own,8)[0] and seg(B,a,v,tl,pay,E,own)[0] and seg(B,v,b,tl,pay,E,own)[0]: return [v],t(a,v)+t(v,b),w
    # dos vias
    g=[]
    for q2,q3 in ((-30,15),(-30,30),(-15,15),(-45,30),(-15,30),(0,0),(-45,15)):
        for f1 in (0,.05,.1,.2):
            for f2 in (1,.95,.9,.8):
                v=[np.array([a[0]+f*(b[0]-a[0]),q2,q3,0,90-q2-q3,a[5]+f*(b[5]-a[5])]) for f in (f1,f2)]
                g.append((cost(a,v[0])+cost(*v)+cost(v[1],b),v))
    g.sort(key=lambda x:x[0])
    for k,v in g:
        if all(seg(B,x,y,tl,pay,E,own)[0] for x,y in ((a,v[0]),v,(v[1],b))): return v,t(a,v[0])+t(*v)+t(v[1],b),w
    return None,99,w
