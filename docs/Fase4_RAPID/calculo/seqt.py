from plan import *
up=np.array([0,0,1.])
P={}
for nm,pf,c,off,gg in (('Tubo',tubo,cT,.0268,.128),('Varilla',vari,cV,.0302,.1314)):
    p=rot(pf(0),c);L=[]
    for f in (1,-1):
        z=-Xr;y=f*Yb;x=np.cross(y,z)
        if -np.sign(x[2])>0: L.append(tcp(z,y,p,(off,0,gg)))
    P['Pick'+nm]=(L,.15*Xr)
slots=[24,61.5,99,136.5,174,208,238.5,269]
for i,s in enumerate(slots):
    r,of=((.013,.0268) if i<5 else (.0096,.0302));c=np.array([2.0846,-.2572+.175-s/1000,.422+r]);L=[]
    for f in (1,-1):
        y=np.array([f,0,0]);x=np.cross(y,-up)
        if np.sign(np.dot(x,[0,-1,0]))*-1>0: L.append(tcp(-up,y,c,(of,0,.141-r)))
    P[f'Slot{i+1}']=(L,.15*up)
def sh(M,v): N=M.copy();N[:3,3]+=v;return N
def cand(nm):
    L,v=P[nm];o=[]
    for y,M in enumerate(L):
        A=sh(M,v)
        for q in allq(B1,A):
            l=line(B1,A,M,q)
            if l is None: continue
            e=l[-1];r=e
            if nm.startswith('Pick'):  # sale subiendo 60 y retrocediendo 150
                l2=line(B1,M,sh(M,.06*up),e)
                l3=line(B1,sh(M,.06*up),sh(M,.06*up+.15*Xr),l2[-1]) if l2 else None
                if l3 is None: continue
                r=l3[-1]
            else: r=q
            o.append((y,q,e,r,np.abs(np.array(l)-l[0]).max(0)))
    return o
H=np.array([25,-15,15,0,90,0.])
fix={**sc1,'cinta':bx([2.29,-.25,.2],[4.0,.95,.40]),'suelo':bx([2,1,-.05],[8,8,.1]),
 **{f'tubo{k}':bar(tubo(k),BT) for k in range(1,6)},**{f'var{k}':bar(vari(k),BV) for k in range(1,6)}}
E=cm_of(fix);own=cm_of(base(B1))
PAY={'t':cyl(.028,[.0268,-.47,.128],[.0268,.47,.128]),'v':cyl(.025,[.0302,-.53,.1314],[.0302,.53,.1314])}
names=['Home']
for i in range(8): names+=['PickTubo' if i<5 else 'PickVarilla',f'Slot{i+1}']
names.append('Home')
C=[[(0,H,H,H,np.zeros(6))] if x=='Home' else cand(x) for x in names]
best=[[0]];bk=[[None]]
for i in range(1,len(C)):
    b=[];p=[]
    for c in C[i]:
        v=[best[-1][j]+cost(a[3],c[1]) for j,a in enumerate(C[i-1])];j=int(np.argmin(v));b.append(v[j]+abs(c[1][5])*2e-4+abs(c[1][3])*2e-4);p.append(j)
    best.append(b);bk.append(p)
j=int(np.argmin(best[-1]));path=[]
for i in range(len(C)-1,-1,-1): path.append(C[i][j]);j=bk[i][j] if i else 0
path=path[::-1];out=[];tot=0
for i in range(len(names)):
    print(f'{names[i]:11s} apr {path[i][1].round(1)}  pto {path[i][2].round(1)}  sale {path[i][3].round(1)}')
    if i+1<len(names):
        pay='t' if names[i]=='PickTubo' else 'v' if names[i]=='PickVarilla' else None
        v,tt,w=route(B1,path[i][3],path[i+1][1],tool,PAY.get(pay),E,own)
        print('    ->',f'{tt:.2f}s','directo' if v==[] else (None if v is None else [x.round(0).tolist() for x in v]),w or '');out.append(v);tot+=tt
print('total',tot);pickle.dump((names,path,out),open('t.pkl','wb'))
