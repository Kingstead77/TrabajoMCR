# Fase 9: MPosTubos con salida mas alta y mas larga de la estanteria (las puntas de los ganchos quedaban por encima)
import re,numpy as np
from gen_ import conf
s=open('MPosTubos.mod',newline='').read()
P=lambda n:np.array([float(x) for x in re.search(r'robtarget '+n+r':=\[\[([^\]]*)\]',s).group(1).split(',')])
def put(n,p):
    global s
    t=','.join(f'{x:.2f}'.rstrip('0').rstrip('.') for x in p);s,k=re.subn(r'(robtarget '+n+r':=\[\[)[^\]]*',lambda m:m.group(1)+t,s);assert k==1
for n,L,r in (('pPickTubo',95,200),('pPickVarilla',95,220)):
    p=P(n);d=(P(n+'Apr')-p)/np.linalg.norm(P(n+'Apr')-p);print(n,np.linalg.norm(P(n+'Apr')-p),d)
    put(n+'Sube',p+[0,0,L]);put(n+'Sale',p+[0,0,L]+r*d)
for a,b in (('jPasoTubo:=[[15,30,30,0,30,4]','jPasoTubo:=[[15,15,45,0,30,4]'),('jPasoVarilla:=[[10,15,45,0,30,3]','jPasoVarilla:=[[10,0,60,0,30,3]')):
    assert s.count(a)==1;s=s.replace(a,b)
s=s.replace('fase 4 (28/12/2026)','fase 9 (29/12/2026)').replace('docs/Fase4_RAPID/calculo/gen4.py','docs/Fase4_RAPID/calculo/gen4.py; salida de la estanteria, docs/Fase9_integracion/calculo/gen11.py')
open('MPosTubos_9.mod','w',newline='').write(s)
