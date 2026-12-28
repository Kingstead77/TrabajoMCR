exec(open('p7a.py').read())
UP=np.array([0,0,.17]);BK=np.array([-.12,0,0])
# --- puntos de trabajo con la ventosa nueva: misma TCP
def sh7(M): N=M.copy(); N[:3,3]-=N[:3,2]*PLATO; return N   # brida mas atras
PT=dict(PT0); 
for nm in ('Plancha','Cojin5','DepPlancha','DepCojin','Caja','AGV1','AGV2','AGV3'):
    y,q,e,A,M,v=PT0[nm]; dz=np.array([0,0,-.010 if nm.startswith('AGV') else 0])
    A=sh7(A);M=sh7(M);A[:3,3]+=dz;M[:3,3]+=dz
    best=None
    for c in allq(B2,A):
        L=line(B2,A,M,c)
        if L is None: continue
        d=np.abs(c-q).max()
        if best is None or d<best[0]: best=(d,c,L[-1])
    print(nm,'giro max',None if best is None else round(best[0],1),best and best[1].round(1),best and best[2].round(1),'margen eje %.1f'%marg(np.radians(best[2])))
    PT[nm]=(y,best[1],best[2],A,M,v)
def dock(x,y,cs=(1,-1)):
    o=[]
    for c in cs:
        M=cam(x,y,c)
        for q in allq(B2,M):
            u=line(B2,M,sh(M,UP),q);b=line(B2,M,sh(M,BK),q)
            if u is not None and b is not None: o.append((c,q,u[-1],b[-1]))
    return o
DV=dock(XV,YV,(1,-1));DG=dock(XG,YG,(1,-1))
best=None
for v in DV:
    for g in DG:
        k=cost(PT['DepCojin'][1],v[2])+cost(v[3],g[3])+cost(g[2],PT['Reposa'][1])+cost(PT['DepRep2'][1],g[2])+cost(v[2],H2)
        if best is None or k<best[0]: best=(k,v,g)
_,dv,dg=best
for n_,d in (('V',dv),('G',dg)): print(n_,'roll',d[0],'pto',d[1].round(1),'sube',d[2].round(1),'atras',d[3].round(1))
park=lambda m,x,y,c:(lambda g:(g.apply_transform(cam(x,y,c)),g)[1])(m.copy())
pv={'ventosa_ap':park(ven7,XV,YV,dv[0])};pg={'garra_ap':park(tool,XG,YG,dg[0])}
print('aparcadas libres', not C.in_collision_single(pv['ventosa_ap']), not C.in_collision_single(pg['garra_ap']))
EV=lambda k,fx=fix:cm_of({**fx,**box2(k),**pg}); EG=lambda k:cm_of({**fix,**box2(k),**pv}); EN=lambda k:cm_of({**fix,**box2(k),**pv,**pg})
noc=dict(fix);noc.pop('bandeja')
VIA={}
def go(nm,a,b,tl,pay,E,old=None):
    if old is not None:
        P=[a,*old,b]; r=[seg(B2,u,v,tl,pay,E,own) for u,v in zip(P,P[1:])]
        if all(x[0] for x in r): VIA[nm]=list(old); print(nm,'reutiliza',len(old),'%.2f s'%sum(t(u,v) for u,v in zip(P,P[1:]))); return
        print(nm,'antiguo no vale',[x[1] for x in r if not x[0]])
    v,tt,w=route(B2,a,b,tl,pay,E,own); VIA[nm]=v
    print(nm,'%.2f s'%tt,None if v is None else [x.round(0).tolist() for x in v],w or '')
p=lambda n_:PT[n_][1]
E2=EV(2);G2=EG(2);N2=EN(2)
go('Home-Plancha',H2,p('Plancha'),ven7,None,E2,VIA0.get(('Home','Plancha')))
go('Plancha-DepPlancha',p('Plancha'),p('DepPlancha'),ven7,PAY0['pl'].copy().apply_translation([0,0,PLATO]),E2,VIA0.get(('Plancha','DepPlancha')))
go('DepPlancha-Cojin5',p('DepPlancha'),p('Cojin5'),ven7,None,E2,VIA0.get(('DepPlancha','Cojin5')))
go('Cojin5-DepCojin',p('Cojin5'),p('DepCojin'),ven7,PAY0['co'].copy().apply_translation([0,0,PLATO]),E2,VIA0.get(('Cojin5','DepCojin')))
go('DepCojin-Vsube',p('DepCojin'),dv[2],ven7,None,E2)
go('Vatras-Gatras',dv[3],dg[3],None,None,N2)
go('Gsube-Reposa',dg[2],p('Reposa'),tool,None,G2)
for a,b,pay in (('Reposa','DepRep1','rp'),('DepRep1','Reposa',None),('Reposa','DepRep2','rp')): go(a+'-'+b,p(a),p(b),tool,PAY0.get(pay),G2,VIA0.get((a,b)))
go('DepRep2-Gsube',p('DepRep2'),dg[2],tool,None,G2)
go('Gatras-Vatras',dg[3],dv[3],None,None,N2)
go('Vsube-Home',dv[2],H2,ven7,None,E2)
Ec=EV(2,noc)
go('Home-Caja',H2,p('Caja'),ven7,None,Ec,VIA0.get(('Home','Caja')))
for k in (1,2,3):
    e=EV(k-1,noc); go(f'Caja-AGV{k}',p('Caja'),p(f'AGV{k}'),ven7,PAY0['cj'].copy().apply_translation([0,0,PLATO]),e,VIA0.get(('Caja','AGV3')))
    go(f'AGV{k}-Home',p(f'AGV{k}'),H2,ven7,None,e,VIA0.get((f'AGV{k}','Home')))
# tramos rectos del soporte con choque de brida/muneca/herramienta
def lin(nm,M,A,q,tl,E,skip):
    L=line(B2,M,A,q,40);bad=set()
    for i,x in enumerate(L):
        ok,w=free(B2,x,tl,None,E,own)
        if not ok: bad.add((round(i*1000*np.linalg.norm(A[:3,3]-M[:3,3])/40),str(w)))
    print('recta',nm,'libre' if not bad else sorted(bad)[:6])
Mv=cam(XV,YV,dv[0]);Mg=cam(XG,YG,dg[0])
sg={**fix,**box2(2)}
lin('ventosa sube',Mv,sh(Mv,UP),dv[1],ven7,cm_of({**sg,**pg}),0)
lin('garra sube',Mg,sh(Mg,UP),dg[1],tool,cm_of({**sg,**pv}),0)
lin('ventosa atras (sin herr.)',Mv,sh(Mv,BK),dv[1],None,cm_of({**sg,**pg}),0)
lin('garra atras (sin herr.)',Mg,sh(Mg,BK),dg[1],None,cm_of({**sg,**pv}),0)
pickle.dump((PT,VIA,H2,dv,dg,PLATO),open('m7.pkl','wb'))
