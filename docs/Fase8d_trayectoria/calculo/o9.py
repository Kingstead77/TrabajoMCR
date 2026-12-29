import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('c9.py').read().split("if __name__=='__main__':\n    J=")[0])
Z=[(-15,0),(0,0),(0,15),(15,0),(-15,30),(0,30),(-30,30),(-15,15)]
def V(a,b,f,z,f6=None):
    f6=f if f6 is None else f6
    return np.array([a[0]+f*(b[0]-a[0]),z[0],z[1],0,90-sum(z),a[5]+f6*(b[5]-a[5])])
def opt(nm,a,b,tl,p,E,goal=.045,fs=(0,.05,.1,.2,.35,.5,.65,.8,.9,1),two=True):
    c=[]
    for f in fs:
        for z in Z: v=V(a,b,f,z);c.append((sum(cost(x,y) for x,y in ((a,v),(v,b))),[v]))
    if two:
        for f1 in (0,.05,.1,.2,.3):
            for f2 in (.6,.7,.8,.9,1):
                for z in Z[:6]:
                    v=[V(a,b,f1,z),V(a,b,f2,z)];c.append((cost(a,v[0])+cost(*v)+cost(v[1],b)+.05,v))
    c.sort(key=lambda x:x[0]);best=(-1,);n_=0
    for k,v in c:
        PP=[a,*v,b]
        if not all(seg(B2,x,y,tl,p,E,own,10)[0] for x,y in zip(PP,PP[1:])): continue
        if not all(seg(B2,x,y,tl,p,E,own,3)[0] for x,y in zip(PP,PP[1:])): continue
        m=clr(PP,tl,p,E,5);n_+=1
        if m[0]>best[0]: best=(m[0],k,v,m[1:])
        if m[0]>goal or n_>30: break
    tt=sum(t(x,y) for x,y in zip([a,*best[2]],[*best[2],b]))
    print(f'{nm:13s} holgura {best[0]*1000:.0f} mm {tt:.2f}s',[x.round(1).tolist() for x in best[2]],best[3],flush=True)
    return best[2]
R=[('Plancha-Dep',A('Plancha'),A('DepPlancha'),ven7,up_('pl'),EV),('Dep-Cojin',A('DepPlancha'),A('Cojin5'),ven7,None,EV),('CambG-Repos',dg[2],A('Reposa'),tool,None,EG),('Repos-Dep1',A('Reposa'),A('DepRep1'),tool,PAY0['rp'],EG),('Dep1-Repos',A('DepRep1'),A('Reposa'),tool,None,EG),('Dep2-CambG',A('DepRep2'),dg[2],tool,None,EG),('Dep-CambVent',A('DepCojin'),dv[2],ven7,None,EV)]
O={r[0]:opt(*r) for r in R}
O['Cojin-Dep']=VIA['Cojin-Dep']
O['Repos-Dep2']=O['Repos-Dep1'];print('Dep2 con la misma via',clr([A('Reposa'),*O['Repos-Dep1'],A('DepRep2')],tool,PAY0['rp'],EG))
pickle.dump(O,open('o9.pkl','wb'))
