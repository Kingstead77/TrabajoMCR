import pickle,sys
sys.argv=['x','.08']
import seqm2 as Q
from plan import *
from gen_ import conf,f
from scipy.spatial.transform import Rotation as Ro
PT,VIA,H2=pickle.load(open('m2.pkl','rb')); 
names,path,out=pickle.load(open('t.pkl','rb'))
TO={'tGarraTubo':(26.8,0,128),'tGarraVarilla':(30.2,0,131.4),'tVentosa':(0,0,120.5),'tGarraRep':(20.1,0,127.5),'tool0':(0,0,0)}
X='[9E9,9E9,9E9,9E9,9E9,9E9]'
def rt(nm,q,tl):
    M=fk(np.radians(q)); p=M[:3,:3]@np.array(TO[tl])+M[:3,3]*1000; x,y,z,w=Ro.from_matrix(M[:3,:3]).as_quat()
    return f'  CONST robtarget {nm}:=[[{f(p,2)}],[{f([w,x,y,z],6)}],[{",".join(map(str,conf(q)))}],{X}];'
def jt(nm,q): return f'  CONST jointtarget {nm}:=[[{f(q,1)}],{X}];'
def td(t): return f'  PERS tooldata {t}:=[TRUE,[[{f(TO[t],1)}],[1,0,0,0]],[1,[0,0,60],[1,0,0,0],0,0,0]];'
cab=lambda r:[f'MODULE MPos{r}','  ! Posiciones de trabajo, fase 4 (28/12/2026). Coordenadas respecto a la base del robot (wobj0).','  ! Todas las posturas son de frente (codo arriba). pXxxApr = aproximacion; jXxx = punto de paso.','  ! Generado por docs/Fase4_RAPID/calculo/gen4.py']
# ---- tubos
L=cab('Tubos')+[td('tGarraTubo'),td('tGarraVarilla'),jt('jHomeTubos',path[0][1])]
ix={n_:i for i,n_ in enumerate(names)}
B=B1
for nm,t in (('PickTubo','tGarraTubo'),('PickVarilla','tGarraVarilla')):
    p=path[ix[nm]]; up_=line(B1,B1@fk(np.radians(p[2])),(lambda M:(M.__setitem__((slice(0,3),3),M[:3,3]+[0,0,.06]),M)[1])(B1@fk(np.radians(p[2]))),p[2])[-1]
    L+=[rt(f'p{nm}Apr',p[1],t),rt(f'p{nm}',p[2],t),rt(f'p{nm}Sube',up_,t),rt(f'p{nm}Sale',p[3],t)]
for i in range(8):
    p=path[ix[f'Slot{i+1}']];t='tGarraTubo' if i<5 else 'tGarraVarilla'
    L+=[rt(f'pSlot{i+1}Apr',p[1],t),rt(f'pSlot{i+1}',p[2],t)]
JT=np.array([15,30,30,0,30,4.]);JV=np.array([10,15,45,0,30,3.])
L+=[jt('jPasoTubo',JT),jt('jPasoVarilla',JV),'ENDMODULE']
open('/mnt/user-data/outputs/f4/MPosTubos.mod','w',newline='').write('\r\n'.join(L)+'\r\n')
# ---- montaje
L=cab('Montaje')+[td('tVentosa'),td('tGarraRep'),jt('jHomeMontaje',H2)]
tl=lambda n_:'tGarraRep' if 'Rep' in n_ else 'tool0' if 'Camb' in n_ else 'tVentosa'
for nm in ('Plancha','Cojin5','Cojin1','DepPlancha','DepCojin','CambVent','CambGarra','Reposa','DepRep1','DepRep2','Caja','AGV1','AGV2','AGV3'):
    L+=[rt(f'p{nm}Apr',PT[nm][1],tl(nm)),rt(f'p{nm}',PT[nm][2],tl(nm))]
V=[('jPlancha_Dep',('Plancha','DepPlancha'),0),('jDep_Cojin',('DepPlancha','Cojin5'),0),('jCojin_Dep',('Cojin5','DepCojin'),0),('jDep_CambVent',('DepCojin','CambVent'),0),('jCamb_Rep',('CambGarra','Reposa'),0),
 ('jRep_DepA',('Reposa','DepRep1'),0),('jRep_DepB',('Reposa','DepRep1'),1),('jDep_Rep',('DepRep1','Reposa'),0),('jDep_CambGarra',('DepRep2','CambGarra'),0),('jCaja_AGV',('Caja','AGV3'),0)]
L+=[jt(a,VIA[k][i]) for a,k,i in V]+['ENDMODULE']
open('/mnt/user-data/outputs/f4/MPosMontaje.mod','w',newline='').write('\r\n'.join(L)+'\r\n')
# comprobar puntos de paso compartidos
E=cm_of(__import__('seqm2').fix)
import io,contextlib
print('ok montaje escrito')
b=[Q.seg(B2,PT['Caja'][1],VIA[('Caja','AGV3')][0],ven,Q.PAY['cj'],cm_of({**{k:v for k,v in Q.fix.items() if k!='bandeja'},**Q.box2(k)}),Q.own) for k in (0,1,2)]; print('caja->paso',b)
print([Q.seg(B2,VIA[('Caja','AGV3')][0],PT[f'AGV{k}'][1],ven,Q.PAY['cj'],cm_of({**{a:v for a,v in Q.fix.items() if a!='bandeja'},**Q.box2(k-1)}),Q.own) for k in (1,2,3)])
v=VIA[('Reposa','DepRep1')]
print('rep2',Q.seg(B2,v[1],PT['DepRep2'][1],tool,Q.PAY['rp'],cm_of({**Q.fix,**Q.box2(2)}),Q.own))
