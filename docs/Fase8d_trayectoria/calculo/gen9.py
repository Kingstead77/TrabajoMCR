# Genera MPosMontaje.mod de la fase 8d: bandeja 468 mm mas adelante, plancha y cojin intercambiados
import os;os.environ['XC']='2.518';os.environ['SW']='1'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('c9.py').read().split("if __name__=='__main__':\n    J=")[0])
from gen_ import conf,f
from scipy.spatial.transform import Rotation as Ro
XC,q,VIA9,H2,dv,dg,PT7,VIA7=pickle.load(open('m9f.pkl','rb'))
TO={'tVentosa':(0,0,148.0),'tGarraRep':(20.1,0,127.5),'tool0':(0,0,0)}
X='[9E9,9E9,9E9,9E9,9E9,9E9]'
src=open('gen4.py').read();exec(src[src.index('def rt('):src.index('cab=')])
L=['MODULE MPosMontaje','  ! Posiciones de trabajo, fase 8d (29/12/2026). Coordenadas respecto a la base del robot (wobj0).','  ! Bandeja parada con el centro en x=2518 de la estacion: se deja por el lado del cambiador, sin cruzar los 180 grados.','  ! Todas las posturas son de frente (codo arriba). pXxxApr = aproximacion; jXxx = punto de paso.','  ! Generado por docs/Fase8d_trayectoria/calculo/gen9.py',td('tVentosa'),td('tGarraRep'),jt('jHomeMontaje',H2)]
tl=lambda n_:'tGarraRep' if 'Rep' in n_ else 'tVentosa'
for nm in ('Plancha','Cojin5','DepPlancha','DepCojin','Reposa','DepRep1','DepRep2','Caja','AGV1','AGV2','AGV3'):
    a,b=(q[nm][1],q[nm][2]) if nm in q else (PT7[nm][1],PT7[nm][2])
    L+=[rt(f'p{nm}Apr',a,tl(nm)),rt(f'p{nm}',b,tl(nm))]
L.append('  ! Cambiador: Sube = encima del puesto, Atras = brida retirada sin herramienta')
for n_,d in (('CambVent',dv),('CambGarra',dg)): L+=[rt(f'p{n_}Sube',d[2],'tool0'),rt(f'p{n_}',d[1],'tool0'),rt(f'p{n_}Atras',d[3],'tool0')]
L.append('  ! Puntos de paso')
L+=[jt(a,v) for a,v in VIA9.items()]+[jt('jCaja_AGV',VIA7['Caja-AGV3'][0]),'ENDMODULE']
open('MPosMontaje_8d.mod','w',newline='').write('\r\n'.join(L)+'\r\n')
