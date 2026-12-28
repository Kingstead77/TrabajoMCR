import re
s=open('seqm.py').read()
s=s.split("H=np.array([-60")[0]
exec(s)
print('postes cojin z max',sc2['stCoj'].bounds, 'rep',sc2['stRepo'].bounds,'resp',sc2['stResp'].bounds,'camb',sc2['cambiador'].bounds)
zt=sc2['stCoj'].bounds[1][2]+.06+.05   # base del cojin por encima de los postes
for k in (5,4,3,2,1):
    p=pc(k); T[f'Cojin{k}']=(vs(p,up,yv),(max(zt-p[2],.10))*up)
H=np.array([-60,-15,15,0,90,0.])
REP=None
def pick(nm,prev,fixq=None):
    c=cand(nm)
    if nm=='Reposa': c=[x for x in c if x[1][3]<0]
    if fixq is not None: return min(c,key=lambda x:np.abs(x[1]-fixq).sum())
    return min(c,key=lambda x:cost(prev,x[1])+(x[5]/VMAX).sum()*.3+abs(x[1][5])*2e-4+abs(x[1][3])*2e-4)
SEQ=[('Home',ven,None),('Plancha',ven,'pl'),('DepPlancha',ven,None),('Cojin5',ven,'co'),('DepCojin',ven,None),('CambVent',None,None),('CambGarra',tool,None),
 ('Reposa',tool,'rp'),('DepRep1',tool,None),('Reposa',tool,'rp'),('DepRep2',tool,None),('CambGarra',None,None),('CambVent',ven,None),('Home',ven,None)]
def run(SEQ,nbox,PT,VIA,fx=fix):
    E=cm_of({**fx,**box2(nbox)}); prev=None
    for i,(nm,tl,pay) in enumerate(SEQ):
        if nm=='Home': x=(0,H,H,None,None,None)
        else: x=PT.get(nm) or pick(nm,prev[1]); PT[nm]=x
        if prev is not None:
            key=(pn,nm); pp=PAY.get(ppay)
            if key not in VIA:
                v,tt,w=route(B2,prev[1],x[1],ptl,pp,E,own); 
                if v is None and pp is not None: v,tt,w=route(B2,prev[1],x[1],ptl,PAY0[ppay],E,own); print('sin holgura')
                VIA[key]=v; print(f'{pn}->{nm}',f'{tt:.2f}','directo' if v==[] else None if v is None else [a.round(0).tolist() for a in v],w or '')
            else:
                a=[prev[1],*VIA[key],x[1]]; print(f'{pn}->{nm} reutiliza',[seg(B2,u,v,ptl,pp,E,own) for u,v in zip(a,a[1:])])
        print('   ',nm,x[1].round(1),x[2].round(1)); prev=x;pn,ptl,ppay=nm,tl,pay
PAY0={'pl':pb([.475,.272,.02]),'co':pb([.43,.40,.06]),'cj':pb([.65,.65,.25]),'rp':bx([.0201,0,.1275],[.041,.534,.026])}
PT={};VIA={}
if __name__=='__main__':
    run(SEQ,2,PT,VIA)
    for k in (4,3,2,1): run([('DepPlancha',ven,None),(f'Cojin{k}',ven,'co'),('DepCojin',ven,None)],2,PT,VIA,{a:b for a,b in fix.items() if not a.startswith('coj') or int(a[3:])<k})
    cinta_caja=dict(fix);cinta_caja.pop('bandeja')
    for k in (1,2,3): run([('Home',ven,None),('Caja',ven,'cj'),(f'AGV{k}',ven,None),('Home',ven,None)],k-1,PT,VIA,cinta_caja)
    pickle.dump((PT,VIA,H),open('m2.pkl','wb'))
