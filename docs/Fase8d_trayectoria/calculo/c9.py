import os
os.environ['XC']='2.518';os.environ['SW']='1'
exec(open('p9.py').read().split("if __name__=='__main__' and")[0])
XC,SW,q,VIA,H2,dv,dg,PT7,VIA7=pickle.load(open('m9.pkl','rb'))
park=lambda m,x,y:(lambda g:(g.apply_transform(cam(x,y,1)),g)[1])(m.copy())
pv={'ventosa_ap':park(ven7,XV,YV)};pg={'garra_ap':park(tool,XG,YG)}
up_=lambda k:PAY0[k].copy().apply_translation([0,0,PLATO])
EV=cm_of({**fix,**box2(2),**pg});EG=cm_of({**fix,**box2(2),**pv})
A=lambda n:q[n][1]
def clr(P,tl,pay,E,step=3):
    m=(9,);
    for a,b in zip(P,P[1:]):
        k=max(2,int(np.abs(b-a).max()/step))
        for s in np.linspace(0,1,k+1):
            x=a+(b-a)*s
            for n_,g in links(B2,x,tl,pay).items():
                if n_ in('base',): continue
                d,nm=E.min_distance_single(g,return_name=True)
                if d<m[0]: m=(d,n_,nm,x.round(0).tolist())
    return m
def dyn(P): return sum(t(a,b) for a,b in zip(P,P[1:])),
if __name__=='__main__':
    J={k:[np.array(x) for x in v] for k,v in VIA.items()}
    R=[('Plancha-Dep',A('Plancha'),A('DepPlancha'),ven7,up_('pl'),EV),('Dep-Cojin',A('DepPlancha'),A('Cojin5'),ven7,None,EV),('Cojin-Dep',A('Cojin5'),A('DepCojin'),ven7,up_('co'),EV),('Dep-CambVent',A('DepCojin'),dv[2],ven7,None,EV),
     ('CambG-Repos',dg[2],A('Reposa'),tool,None,EG),('Repos-Dep1',A('Reposa'),A('DepRep1'),tool,PAY0['rp'],EG),('Dep1-Repos',A('DepRep1'),A('Reposa'),tool,None,EG),('Repos-Dep2',A('Reposa'),A('DepRep2'),tool,PAY0['rp'],EG),('Dep2-CambG',A('DepRep2'),dg[2],tool,None,EG)]
    for n_,a,b,tl,p,E in R:
        m=clr([a,*J[n_],b],tl,p,E); print(n_,'holgura %.0f mm'%(m[0]*1000),m[1:])
        # alternativas con mas holgura
        if m[0]<.05:
            best=[]
            for f in (.15,.3,.4,.5,.6,.7,.85):
                for q2 in (-30,-15,0,15):
                    for q3 in (0,15,30):
                        v=np.array([a[0]+f*(b[0]-a[0]),q2,q3,0,90-q2-q3,a[5]+f*(b[5]-a[5])])
                        c=cost(a,v)+cost(v,b)
                        if c<1.6*(cost(a,J[n_][0])+cost(J[n_][0],b) if J[n_] else cost(a,b)+.3): best.append((c,v))
            best.sort(key=lambda x:x[0]);res=[]
            for c,v in best[:28]:
                if not(seg(B2,a,v,tl,p,E,own,8)[0] and seg(B2,v,b,tl,p,E,own,8)[0]): continue
                d=clr([a,v,b],tl,p,E,6)[0]; res.append((round(d*1000),round(t(a,v)+t(v,b),2),v.round(0).tolist()))
                if d>.06: break
            print('   alt',sorted(res,key=lambda x:-x[0])[:3])
