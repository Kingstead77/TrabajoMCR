import re
R=dict(pPickTubo='pCogerTubo',pPickVarilla='pCogerVarilla',pPlancha='pCogerPlancha',pCojin5='pCogerCojin',pDepPlancha='pDejarPlancha',pDepCojin='pDejarCojin',pReposa='pCogerReposa',pDepRep1='pDejarReposa1',pDepRep2='pDejarReposa2',pCaja='pCogerCaja',pAGV='pDejarCaja',pCambVent='pVentosa',pCambGarra='pGarra')
J={'jPlancha_DepA':'jPasoPlancha1','jPlancha_DepB':'jPasoPlancha2','jDep_Cojin':'jPasoACojines','jCojin_Dep':'jPasoCojin','jDep_CambVent':'jPasoACambiador1','jCamb_Rep':'jPasoAReposa1','jRep_Dep':'jPasoReposa','jDep_Rep':'jPasoAReposa2','jDep_CambGarra':'jPasoACambiador2','jCaja_AGV':'jPasoCaja','jHomeMontaje':'jHome','jHomeTubos':'jHome'}
WB={}
for r in('Tubos','Montaje'):
    k=None
    for l in open(f'MPos{r}.mod'):
        m=re.match(r'  ! (wobj\w+)\s*$',l)
        if m:k=m[1]
        m=re.search(r'robtarget (\w+)',l)
        if m: WB[r,m[1]]=k
def conv(s,r):
    for a,b in sorted(R.items(),key=lambda x:-len(x[0])): s=re.sub(r'\b'+a+r'(Apr|Sube|Sale|Atras)?\b',lambda m:b+(m[1] or ''),s)
    for a,b in J.items(): s=re.sub(r'\b'+a+r'\b',b,s)
    return s
def wob(s,r):
    o=[]
    for l in s.split('\n'):
        m=re.match(r'\s*Move[JL]\w* (?:Offs\()?(p\w+)',l)
        if m: l=re.sub(r',(tool0|t[GV]\w+)([;,])',lambda x:f',{x[1]}\\WObj:={WB[r,m[1]]}{x[2]}',l,count=1)
        o.append(l)
    return '\n'.join(o)
M=conv(open('paso2/VC_Montaje_Module1.mod').read().replace('\r',''),'Montaje')
T=conv(open('paso2/VC_Tubos_Module1.mod').read().replace('\r',''),'Tubos')
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a);return s.replace(a,b)
# --- Montaje: cada "Coger" termina encima del sitio donde se deja
for a,b in [
 ('    MoveAbsJ jPasoPlancha2,vCarga,z100,tVentosa;\n','    MoveAbsJ jPasoPlancha2,vCarga,z100,tVentosa;\n    MoveJ pDejarPlanchaApr,vCarga,z10,tVentosa;\n'),
 ('  PROC DejarPlancha()\n    MoveJ pDejarPlanchaApr,vCarga,z10,tVentosa;\n','  PROC DejarPlancha()\n'),
 ('    MoveAbsJ jPasoCojin,vCarga,z100,tVentosa;\n','    MoveAbsJ jPasoCojin,vCarga,z100,tVentosa;\n    MoveJ pDejarCojinApr,vCarga,z10,tVentosa;\n'),
 ('  PROC DejarCojin()\n    MoveJ pDejarCojinApr,vCarga,z10,tVentosa;\n','  PROC DejarCojin()\n'),
 ('    MoveAbsJ jPasoCaja,vCarga,z100,tVentosa;\n','    MoveAbsJ jPasoCaja,vCarga,z100,tVentosa;\n    WaitDI diAGVMontajeListo,1;\n    MoveJ pDejarCajaApr,vCarga,z10,tVentosa;\n'),
 ('    WaitDI diAGVMontajeListo,1;\n    MoveJ Offs(pDejarCajaApr,0,0,250*nCajasAGV),vCarga,z10,tVentosa; ! cada caja, 250 mm mas arriba\n    MoveL Offs(pDejarCaja,0,0,250*nCajasAGV),vFina,fine,tVentosa;\n','    MoveL pDejarCaja,vFina,fine,tVentosa;\n'),
 ('    MoveL Offs(pDejarCajaApr,0,0,250*nCajasAGV),vCarga,z20,tVentosa;\n','    MoveL pDejarCajaApr,vCarga,z20,tVentosa;\n'),
 ('      SetDO doCintaMontajeMarcha,0;\n      CogerCaja;\n','      SetDO doCintaMontajeMarcha,0;\n      wobjAGV.oframe.trans.z:=250*nCajasAGV; ! cada caja, 250 mm mas arriba\n      CogerCaja;\n'),
 ('  ! ---------- Plancha ----------\n','  ! Las rutinas Coger terminan encima del sitio donde se deja la pieza (reposabrazos: en el punto de paso).\n\n  ! ---------- Plancha ----------\n')]: M=rep(M,a,b)
# tubos
for a,b in [('  VAR robtarget pSlot{8};\n  VAR robtarget pSlotApr{8};\n\n',''),
 ('      FOR i FROM 1 TO 5 DO\n        CogerTubo;\n        DejarTubo i;\n','      FOR i FROM 0 TO 4 DO\n        wobjBandeja.oframe.trans.y:=37.5*i; ! un hueco cada 37,5 mm\n        CogerTubo;\n        DejarTubo;\n'),
 ('      FOR i FROM 6 TO 8 DO\n        CogerVarilla;\n        DejarVarilla i;\n','      FOR i FROM 0 TO 2 DO\n        wobjBandeja.oframe.trans.y:=30.5*i; ! un hueco cada 30,5 mm\n        CogerVarilla;\n        DejarVarilla;\n'),
 ('    pSlot:=[pSlot1,pSlot2,pSlot3,pSlot4,pSlot5,pSlot6,pSlot7,pSlot8];\n    pSlotApr:=[pSlot1Apr,pSlot2Apr,pSlot3Apr,pSlot4Apr,pSlot5Apr,pSlot6Apr,pSlot7Apr,pSlot8Apr];\n',''),
 ('  PROC DejarTubo(num i)\n    MoveJ pSlotApr{i},vCarga,z10,tGarraTubo;\n    MoveL pSlot{i},','  PROC DejarTubo()\n    MoveL pDejarTubo,'),
 ('    MoveL pSlotApr{i},vCarga,z20,tGarraTubo;','    MoveL pDejarTuboApr,vCarga,z20,tGarraTubo;'),
 ('  PROC DejarVarilla(num i)\n    MoveJ pSlotApr{i},vCarga,z10,tGarraVarilla;\n    MoveL pSlot{i},','  PROC DejarVarilla()\n    MoveL pDejarVarilla,'),
 ('    MoveL pSlotApr{i},vCarga,z20,tGarraVarilla;','    MoveL pDejarVarillaApr,vCarga,z20,tGarraVarilla;'),
 ('Offs(pSlot8Apr,0,0,50)','Offs(pDejarVarillaApr,0,0,50)'),
 ('    MoveAbsJ jPasoTubo,vCarga,z100,tGarraTubo;\n','    MoveAbsJ jPasoTubo,vCarga,z100,tGarraTubo;\n    MoveJ pDejarTuboApr,vCarga,z10,tGarraTubo;\n'),
 ('    MoveAbsJ jPasoVarilla,vCarga,z100,tGarraVarilla;\n','    MoveAbsJ jPasoVarilla,vCarga,z100,tGarraVarilla;\n    MoveJ pDejarVarillaApr,vCarga,z10,tGarraVarilla;\n'),
 ('  ! Entra de frente a la estanteria, sube para librar el gancho y retrocede\n','  ! Entra de frente a la estanteria, sube para librar el gancho, retrocede y va encima del hueco\n')]: T=rep(T,a,b)
# reposabrazos: CogerReposabrazos sirve para los dos, asi que termina en el punto de paso
M=wob(M,'Montaje');T=wob(T,'Tubos')
for r,s in(('Montaje',M),('Tubos',T)):
    s='\n'.join(x.rstrip() for x in s.rstrip().split('\n'))
    open(f'VC_{r}_Module1.mod','w',newline='').write(s.replace('\n','\r\n')+'\r\n')
    d=set(re.findall(r'(?:CONST|PERS|VAR) \w+ (\w+)',s+open(f'MPos{r}.mod').read()));u=set(re.findall(r'\b(p[A-Z]\w+|j[A-Z]\w+|t[VG]\w+|wobj\w+)\b',s))
    print(r,s.count('\n')+1,'sin definir',u-d,'sin usar',d-set(re.findall(r'\w+',s)))
