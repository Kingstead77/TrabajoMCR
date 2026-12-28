# Genera MPosMontaje.mod de la fase 7 (ventosa con plato de 27,5 mm y puntos del cambiador)
import pickle,re,numpy as np
src=open('gen4.py').read()
from plan import *
from gen_ import conf,f
from scipy.spatial.transform import Rotation as Ro
PT,VIA,H2,dv,dg,PL=pickle.load(open('m7.pkl','rb'))
TO={'tVentosa':(0,0,148.0),'tGarraRep':(20.1,0,127.5),'tool0':(0,0,0)}
X='[9E9,9E9,9E9,9E9,9E9,9E9]'
exec(src[src.index('def rt('):src.index('cab=')])
L=['MODULE MPosMontaje','  ! Posiciones de trabajo, fase 7 (28/12/2026). Coordenadas respecto a la base del robot (wobj0).','  ! Todas las posturas son de frente (codo arriba). pXxxApr = aproximacion; jXxx = punto de paso.','  ! Generado por docs/Fase7_cambioHerramienta/calculo/gen7.py',td('tVentosa'),td('tGarraRep'),jt('jHomeMontaje',H2)]
tl=lambda n_:'tGarraRep' if 'Rep' in n_ else 'tVentosa'
old=open('MPosMontaje.mod').read() if False else None
for nm in ('Plancha','Cojin5','DepPlancha','DepCojin','Reposa','DepRep1','DepRep2','Caja','AGV1','AGV2','AGV3'):
    L+=[rt(f'p{nm}Apr',PT[nm][1],tl(nm)),rt(f'p{nm}',PT[nm][2],tl(nm))]
L.append('  ! Cambiador: Sube = encima del puesto, Atras = brida retirada sin herramienta')
for n_,d in (('CambVent',dv),('CambGarra',dg)):
    L+=[rt(f'p{n_}Sube',d[2],'tool0'),rt(f'p{n_}',d[1],'tool0'),rt(f'p{n_}Atras',d[3],'tool0')]
V=[('jPlancha_Dep','Plancha-DepPlancha',0),('jDep_Cojin','DepPlancha-Cojin5',0),('jCojin_Dep','Cojin5-DepCojin',0),('jDep_CambVent','DepCojin-Vsube',0),('jCamb_Rep','Gsube-Reposa',0),('jRep_DepA','Reposa-DepRep1',0),('jRep_DepB','Reposa-DepRep1',1),('jDep_Rep','DepRep1-Reposa',0),('jDep_CambGarra','DepRep2-Gsube',0),('jCaja_AGV','Caja-AGV3',0)]
L+=[jt(a,VIA[k][i]) for a,k,i in V]+['ENDMODULE']
open('f7/MPosMontaje.mod','w',newline='').write('\r\n'.join(L)+'\r\n')
