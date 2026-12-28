import sys; sys.argv=['x','.08']
from pm import *
pls={f'pl{k}':box([[-.225,-.12189,0],[.25,.15,.02]],pl(k),.0003) for k in range(5)}
cj={f'coj{k}':box([[-.0584,-.3527,.0004],[.3716,.0473,.0604]],fr([1,0,0],[0,1,0],[0,0,1],[2.2138,-4.11094,.47546+.05*(k)]),.0003) for k in range(5)}
rs={f'rep{k}':box(RBx,part(xR,yR,nR,[3.0232451+.02*(k-1),-4.0432250-.04*(k-1),.5692643+.02*(k-1)]),.0003) for k in range(1,6)}
fix={**sc2,**pls,**cj,**rs,'cinta':bx([2.29,-2.09,.2],[4.0,.95,.40]),'agv':bx([1.324,-3.247,.185],[.72,1.0,.366]),'suelo':bx([2,-3,-.05],[8,8,.1])}
fix['bandeja']=Ms('bandejaMotaje.stl',BM)
box2=lambda k:{f'caja{i}':bx([1.324,-3.247,.370+hb*(i-.5)],[.65,.65,hb-.002]) for i in range(1,k+1)}
own=cm_of(base(B2))
g=.004
def pb(e): return bx([0,0,.1205+e[2]/2+.004],e)
PAY={'pl':pb([.515,.312,.04]),'co':pb([.47,.44,.08]),'cj':pb([.69,.69,.27]),'rp':bx([.0201,0,.1275],[.075,.574,.06])}
H=np.array([-60,-15,15,0,90,0.])
# herramienta y pieza al salir de cada punto
S=[('Home',ven,None),('Plancha',ven,'pl'),('DepPlancha',ven,None),('Cojin5',ven,'co'),('DepCojin',ven,None),('CambVent',None,None),('CambGarra',tool,None),
 ('Reposa',tool,'rp'),('DepRep1',tool,None),('Reposa',tool,'rp'),('DepRep2',tool,None),('CambGarra',None,None),('CambVent',ven,None),('Home',ven,None),
 ('Caja',ven,'cj'),('AGV3',ven,None),('Home',ven,None)]
C=[[(0,H,H,None,None,np.zeros(6))] if s[0]=='Home' else cand(s[0]) for s in S]
# DP: se llega y se sale por la aproximacion q
best=[[0 for _ in C[0]]];bk=[[None]]
for i in range(1,len(C)):
    b=[];p=[]
    for c in C[i]:
        v=[best[-1][j]+cost(a[1],c[1]) for j,a in enumerate(C[i-1])];j=int(np.argmin(v));b.append(v[j]+ (c[5]/VMAX).sum()*.3+abs(c[1][5])*2e-4+abs(c[1][3])*2e-4);p.append(j)
    best.append(b);bk.append(p)
j=int(np.argmin(best[-1]));path=[]
for i in range(len(C)-1,-1,-1): path.append(C[i][j]);j=bk[i][j] if i else 0
path=path[::-1]
E={k:cm_of({**fix,**box2(k)}) for k in (0,2)}
out=[];tot=0
for i in range(len(S)):
    print(f'{S[i][0]:11s} apr {path[i][1].round(1)}  pto {path[i][2].round(1)}')
    if i+1<len(S):
        v,tt,w=route(B2,path[i][1],path[i+1][1],S[i][1],PAY.get(S[i][2]),E[2],own)
        print('    ->',f'{tt:.2f}s','directo' if v==[] else (None if v is None else [x.round(0).tolist() for x in v]),w or '');out.append(v);tot+=tt
print('total viaje',tot)
pickle.dump((S,path,out),open('m.pkl','wb'))
