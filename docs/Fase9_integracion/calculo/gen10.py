# Fase 9: anade pReposaSale (sale del soporte inclinado 7,5 % para no rozar el tope) a MPosMontaje
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('f9a.py').read())
from gen_ import conf,f
from scipy.spatial.transform import Rotation as Ro
TO={'tGarraRep':(20.1,0,127.5)};X='[9E9,9E9,9E9,9E9,9E9,9E9]'
src=open('gen4.py').read();exec(src[src.index('def rt('):src.index('def jt(')])
M=F('Reposa');v=.035*(R1_[:3,2]-.075*R1_[:3,0]);Q_=line(B2,M,sh(M,v),PT['Reposa'][2],20)
q1=Q_[-1];print(q1.round(1),'desde',PT['Reposa'][2].round(1),'a',PT['Reposa'][1].round(1))
l=rt('pReposaSale',q1,'tGarraRep');print(l)
s=open('MPosMontaje_8d.mod',newline='').read()
s=s.replace('fase 8d (29/12/2026)','fase 9 (29/12/2026)').replace('docs/Fase8d_trayectoria/calculo/gen9.py','docs/Fase9_integracion/calculo/gen10.py')
a='  CONST robtarget pDepRep1Apr';assert s.count(a)==1
s=s.replace(a,'  ! Salida del soporte: algo inclinada para no rozar el tope\r\n'+l+'\r\n'+a)
open('MPosMontaje_9.mod','w',newline='').write(s)
