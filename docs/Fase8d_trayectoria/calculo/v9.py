import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('c9.py').read().split("if __name__=='__main__':\n    J=")[0])
O=pickle.load(open('o9.pkl','rb'))
r1=lambda a:np.round(a,0)+0.
G=lambda *v:np.array(v,float)
# puntos de paso redondeados
VIA9={'jPlancha_DepA':G(-58,15,0,0,75,-72),'jPlancha_DepB':G(-122,15,0,0,75,-28),'jDep_Cojin':G(-113,15,0,0,75,4),'jCojin_Dep':G(98,0,0,0,90,-10),'jDep_CambVent':G(150,0,0,0,90,-15),
 'jCamb_Rep':G(44,0,15,0,75,-48),'jRep_Dep':G(86,-15,0,0,105,-47),'jDep_Rep':G(106,-15,30,0,75,-38),'jDep_CambGarra':G(135,0,0,0,90,8)}
R=[('Plancha',['jPlancha_DepA','jPlancha_DepB'],'DepPlancha',ven7,up_('pl'),EV),('DepPlancha',['jDep_Cojin'],'Cojin5',ven7,None,EV),('Cojin5',['jCojin_Dep'],'DepCojin',ven7,up_('co'),EV),('DepCojin',['jDep_CambVent'],'V',ven7,None,EV),
 ('G',['jCamb_Rep'],'Reposa',tool,None,EG),('Reposa',['jRep_Dep'],'DepRep1',tool,PAY0['rp'],EG),('DepRep1',['jDep_Rep'],'Reposa',tool,None,EG),('Reposa',['jRep_Dep'],'DepRep2',tool,PAY0['rp'],EG),('DepRep2',['jDep_CambGarra'],'G',tool,None,EG)]
ap=lambda n:dv[2] if n=='V' else dg[2] if n=='G' else A(n)
for a,v,b,tl,p,E in R:
    PP=[ap(a),*[VIA9[x] for x in v],ap(b)]
    m=clr(PP,tl,p,E,2);own_=all(seg(B2,x,y,tl,p,E,own,2)[0] for x,y in zip(PP,PP[1:]))
    print(a,b,'holgura %.0f mm'%(m[0]*1000),m[1:],own_,'giro1 %.0f'%sum(abs(y[0]-x[0]) for x,y in zip(PP,PP[1:])))
# bajadas a la bandeja con las piezas ya puestas
TR={'pl':bx([XC-.245,-2.054,.435],[.475,.272,.02]),'co':bx([XC+.2225,-2.054,.455],[.43,.40,.06]),'r1':bx([XC,-2.429,.4375],[.534,.040,.025]),'r2':bx([XC,-2.34,.4375],[.534,.040,.025])}
from trimesh.collision import CollisionManager
for n_,pay,tl,prev in (('DepPlancha',up_('pl'),ven7,[]),('DepCojin',up_('co'),ven7,['pl']),('DepRep1',PAY0['rp'],tool,['pl','co']),('DepRep2',PAY0['rp'],tool,['pl','co','r1'])):
    E=cm_of({**{k:v for k,v in fix.items()},**box2(2),**(pg if tl is ven7 else pv),**{k:TR[k] for k in prev}})
    L=line(B2,PT9[n_][0],PT9[n_][1],A(n_),30) if 'PT9' in globals() else line(B2,q[n_][3],q[n_][4],A(n_),30)
    mm=9
    for i,x in enumerate(L[:-1]):
        for k,g in links(B2,x,tl,pay).items():
            if k=='base':continue
            if k=='pieza' and i>26: continue
            d,nm=E.min_distance_single(g,return_name=True)
            if d<mm: mm=d;w=(k,nm,i)
    print('bajada',n_,'%.0f mm'%(mm*1000),w)
pickle.dump((XC,q,VIA9,H2,dv,dg,PT7,VIA7),open('m9f.pkl','wb'))
