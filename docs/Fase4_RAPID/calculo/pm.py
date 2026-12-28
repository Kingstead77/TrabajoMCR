from plan import *
hb=.25
up=np.array([0,0,1.])
def vs(p,nv,yaws):
    nv=np.array(nv,float);tt=n(np.cross([0,0,1],nv)) if abs(nv[2])<.999 else np.array([1.,0,0]);b=np.cross(nv,tt)
    return [tcp(-nv,math.cos(math.radians(a))*tt+math.sin(math.radians(a))*b,p,(0,0,.1205)) for a in yaws]
RBx=[[-.0197,-.2596,.0005],[.0203,.2744,.0255]]
def sh(M,v): N=M.copy();N[:3,3]+=v;return N
# (nombre, [poses], vector aproximacion)
c1=rot(pl(4),[.0125,.014,.020]); pc=lambda k:np.array([2.3704,-4.26364,.47546+.05*(k-1)+.0604]); pr=None
prr=rot(part(xR,yR,nR,[2.995116,-4.005299,.5485875]),[.0003,.0074,.013])
yv=(0,180)
T={'Plancha':(vs(c1,nP,yv),.15*nP),'Cojin5':(vs(pc(5),up,yv),.15*up),'Cojin1':(vs(pc(1),up,yv),.15*up),
 'DepPlancha':(vs(np.array([XC+.245,-2.054,.445]),up,yv),.15*up),'DepCojin':(vs(np.array([XC-.2225,-2.054,.485]),up,yv),.15*up),
 'Caja':(vs(np.array([2.175,-2.154,.415+hb]),up,(0,90,180,270)),.15*up)}
for k in (1,2,3): T[f'AGV{k}']=(vs(np.array([1.324,-3.247,.370+hb*k]),up,(0,90,180,270)),.10*up)
for s in (1,): 
    T['Reposa']=([tcp(-nR,f*yR,prr,(.0201,0,.1275)) for f in (1,-1) if np.dot(np.cross(f*yR,-nR),-xR)>0],float(sys.argv[1] if len(sys.argv)>1 else .10)*nR)
for i,yy in enumerate((-2.429,-2.340)): T[f'DepRep{i+1}']=([tcp(-up,np.array([f,0,0]),np.array([XC,yy,.4375]),(.0201,0,.1275)) for f in (1,-1) if np.cross([f,0,0],-up)[1]<0],.15*up)
for nm,yy in (('CambVent',-3.1088),('CambGarra',-3.6586)): T[nm]=([tcp([1,0,0],[0,c,0],[3.293,yy,.946],(0,0,.040)) for c in (1,-1)],.15*up)
def cand(nm):
    Ms_,v=T[nm];o=[]
    for y,M in enumerate(Ms_):
        A=sh(M,v)
        for q in allq(B2,A):
            L=line(B2,A,M,q)
            if L is not None: o.append((y,q,L[-1],A,M,np.abs(np.array(L)-L[0]).max(0)))
    return o
if __name__=='__main__':
    for nm in T:
        c=cand(nm);print('==',nm,len(c))
        for y,q,e,_,_,m in c[:4]: print(y,q.round(1),e.round(1),'var',m.round(0))
