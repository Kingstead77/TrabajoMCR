exec(open('p9.py').read().split("if __name__=='__main__' and")[0])
park=lambda m,x,y:(lambda g:(g.apply_transform(cam(x,y,1)),g)[1])(m.copy())
pv={'ventosa_ap':park(ven7,XV,YV)};pg={'garra_ap':park(tool,XG,YG)}
# piezas ya puestas
up_=lambda k:PAY0[k].copy().apply_translation([0,0,PLATO])
EV=cm_of({**fix,**box2(2),**pg});EG=cm_of({**fix,**box2(2),**pv})
q={};
for s,x in zip(S,P): q.setdefault(s,x)
VIA={}
def go(nm,a,b,tl,pay,E):
    v,tt,w=route(B2,a,b,tl,pay,E,own);VIA[nm]=v
    print(f'{nm:16s} {tt:.2f}s eje1 {a[0]:.0f}->{b[0]:.0f}',None if v is None else [x.round(0).tolist() for x in v],w or '')
A=lambda n:q[n][1]
go('Plancha-Dep',A('Plancha'),A('DepPlancha'),ven7,up_('pl'),EV)
go('Dep-Cojin',A('DepPlancha'),A('Cojin5'),ven7,None,EV)
go('Cojin-Dep',A('Cojin5'),A('DepCojin'),ven7,up_('co'),EV)
go('Dep-CambVent',A('DepCojin'),dv[2],ven7,None,EV)
go('CambG-Repos',dg[2],A('Reposa'),tool,None,EG)
go('Repos-Dep1',A('Reposa'),A('DepRep1'),tool,PAY0['rp'],EG)
go('Dep1-Repos',A('DepRep1'),A('Reposa'),tool,None,EG)
go('Repos-Dep2',A('Reposa'),A('DepRep2'),tool,PAY0['rp'],EG)
go('Dep2-CambG',A('DepRep2'),dg[2],tool,None,EG)
for n_ in ('Plancha','DepPlancha','Cojin5','DepCojin','Reposa','DepRep1','DepRep2'): print(n_,q[n_][1].round(1),q[n_][2].round(1), 'margen %.0f'%min(marg(np.radians(q[n_][1])),marg(np.radians(q[n_][2]))))
print('CV',dv[2].round(1),'CG',dg[2].round(1))
pickle.dump((XC,SW,q,VIA,H2,dv,dg,PT7,VIA7),open('m9.pkl','wb'))
