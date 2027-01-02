# Fase 13, pasos 3 y 4: objetos de trabajo y puntos con nombres claros. Comprueba cada punto contra los del paso 2.
from mundo import *
def fr(t,x,z):
    x=np.array(x,float)/np.linalg.norm(x);z=np.array(z,float)/np.linalg.norm(z);M=np.eye(4)
    M[:3,0]=x;M[:3,2]=z;M[:3,1]=np.cross(z,x);M[:3,3]=np.array(t)/1000;return M
old={r:leer(f'paso2/MPos{r}.mod') for r in('Tubos','Montaje')};B={'Tubos':model.B1,'Montaje':model.B2}
W=lambda r,k:B[r]@old[r][k][0]
def eje(r,k):M=W(r,k);return M[:3,3]*1000,M[:3,0],-M[:3,2]
t0,_,zt=eje('Tubos','pPickTubo')
WO={'Tubos':{'wobjEstanteria':fr(t0,zt,[0,0,1]),'wobjBandeja':fr([2084.6,-106.2,415],[-1,0,0],[0,0,1])},
 'Montaje':{'wobjPlanchas':fr(*eje('Montaje','pPlancha')),'wobjCojines':fr([*eje('Montaje','pCojin5')[0][:2],W('Montaje','pCojin5')[2,3]*1000],[1,0,0],[0,0,1]),
  'wobjReposabrazos':fr(*eje('Montaje','pReposa')),'wobjBandeja':fr([2518,-2054,415],[1,0,0],[0,0,1]),'wobjAGV':fr([1324,-3247,360],[1,0,0],[0,0,1]),'wobjCambiador':fr(eje('Montaje','pCambVent')[0],[1,0,0],[0,0,1])}}
P={'Tubos':[('wobjEstanteria',[('pPickTuboApr','pCogerTuboApr'),('pPickTubo','pCogerTubo'),('pPickTuboSube','pCogerTuboSube'),('pPickTuboSale','pCogerTuboSale'),('pPickVarillaApr','pCogerVarillaApr'),('pPickVarilla','pCogerVarilla'),('pPickVarillaSube','pCogerVarillaSube'),('pPickVarillaSale','pCogerVarillaSale')]),
  ('wobjBandeja',[('pSlot1Apr','pDejarTuboApr'),('pSlot1','pDejarTubo'),('pSlot6Apr','pDejarVarillaApr'),('pSlot6','pDejarVarilla')])],
 'Montaje':[('wobjPlanchas',[('pPlanchaApr','pCogerPlanchaApr'),('pPlancha','pCogerPlancha')]),('wobjCojines',[('pCojin5Apr','pCogerCojinApr'),('pCojin5','pCogerCojin')]),
  ('wobjReposabrazos',[('pReposaApr','pCogerReposaApr'),('pReposa','pCogerReposa'),('pReposaSale','pCogerReposaSale')]),
  ('wobjBandeja',[('pDepPlanchaApr','pDejarPlanchaApr'),('pDepPlancha','pDejarPlancha'),('pDepCojinApr','pDejarCojinApr'),('pDepCojin','pDejarCojin'),('pDepRep1Apr','pDejarReposa1Apr'),('pDepRep1','pDejarReposa1'),('pDepRep2Apr','pDejarReposa2Apr'),('pDepRep2','pDejarReposa2'),('pCajaApr','pCogerCajaApr'),('pCaja','pCogerCaja')]),
  ('wobjAGV',[('pAGVApr','pDejarCajaApr'),('pAGV','pDejarCaja')]),
  ('wobjCambiador',[('pCambVentSube','pVentosaSube'),('pCambVent','pVentosa'),('pCambVentAtras','pVentosaAtras'),('pCambGarraSube','pGarraSube'),('pCambGarra','pGarra'),('pCambGarraAtras','pGarraAtras')])]}
COM={'wobjEstanteria':'X hacia el robot, Z arriba','wobjBandeja':'centro de la bandeja, sobre la cinta','wobjPlanchas':'plancha de arriba; Z sale de la rampa','wobjCojines':'cojin mas alto de la pila','wobjReposabrazos':'reposabrazos de arriba; Z sale del soporte','wobjAGV':'centro de la plataforma','wobjCambiador':'posicion de la ventosa colgada'}
COM_T=dict(COM,wobjBandeja='primer hueco, sobre la cinta; Y avanza por los huecos',wobjEstanteria='tubo de delante; X hacia el robot')
J={'jPlancha_DepA':'jPasoPlancha1','jPlancha_DepB':'jPasoPlancha2','jDep_Cojin':'jPasoACojines','jCojin_Dep':'jPasoCojin','jDep_CambVent':'jPasoACambiador1','jCamb_Rep':'jPasoAReposa1','jRep_Dep':'jPasoReposa','jDep_Rep':'jPasoAReposa2','jDep_CambGarra':'jPasoACambiador2','jCaja_AGV':'jPasoCaja','jHomeMontaje':'jHome','jHomeTubos':'jHome','jPasoTubo':'jPasoTubo','jPasoVarilla':'jPasoVarilla'}
def n(v,d):
    s=f'{round(float(v),d)+0:.{d}f}';return s.rstrip('0').rstrip('.') if '.' in s else s
def q(M,d=6):
    w=R2q(M[:3,:3]);return '['+','.join(n(x,d) for x in w)+']'
EXT='[9E9,9E9,9E9,9E9,9E9,9E9]'
peor=0
for r in P:
    o=[f'MODULE MPos{r}','  ! Puntos de trabajo, cada uno respecto al objeto de trabajo de su puesto.','  ! pXxxApr: aproximacion. jPasoXxx: punto de paso.','']
    src=open(f'paso2/MPos{r}.mod').read().replace('\r','')
    o+=['  ! Herramientas']+[l.replace('TASK ','') for l in src.split('\n') if 'tooldata' in l]+['','  ! Objetos de trabajo']
    for k,_ in P[r]:
        M=np.linalg.inv(B[r])@WO[r][k];tr='['+','.join(n(x*1000,2) for x in M[:3,3])+']'
        o.append(f'  PERS wobjdata {k}:=[FALSE,TRUE,"",[{tr},{q(M)}],[[0,0,0],[1,0,0,0]]]; ! {(COM_T if r=="Tubos" else COM)[k]}')
    o+=['','  ! Home y puntos de paso'];
    for l in src.split('\n'):
        m=re.search(r'jointtarget (\w+)',l)
        if m: o.append(l.replace(m[1],J[m[1]]))
    usados=0
    for k,L in P[r]:
        o+=['',f'  ! {k}'];F=eval('None')
        for a,b in L:
            M=np.linalg.inv(WO[r][k])@W(r,a);p=[round(float(x)*1000,1)+0 for x in M[:3,3]]
            o.append(f'  CONST robtarget {b}:=[[{",".join(n(x,1) for x in p)}],{q(M)},[{old[r][a][1]}],{EXT}];');usados+=1
    o.append('ENDMODULE')
    open(f'MPos{r}.mod','w',newline='').write('\r\n'.join(o)+'\r\n')
    # comprobacion releyendo el fichero
    s=open(f'MPos{r}.mod').read();wo={}
    for m in re.finditer(r'wobjdata (\w+):=\[FALSE,TRUE,"",\[\[([^\]]+)\],\[([^\]]+)\]\]',s):
        M=np.eye(4);M[:3,3]=[float(x)/1000 for x in m[2].split(',')];M[:3,:3]=q2R([float(x) for x in m[3].split(',')]);wo[m[1]]=M
    new=leer(f'MPos{r}.mod')
    ex=lambda a,M:np.array([np.linalg.norm(M[:3,3]-old[r][a][0][:3,3])*1000,np.degrees(np.arccos(np.clip((np.trace(M[:3,:3].T@old[r][a][0][:3,:3])-1)/2,-1,1)))])
    E=[(b,ex(a,wo[k]@new[b][0])) for k,L in P[r] for a,b in L]
    if r=='Tubos':
        for i in range(1,9):
            D=np.eye(4);D[1,3]=.0375*(i-1) if i<6 else .0305*(i-6);b='pDejarTubo' if i<6 else 'pDejarVarilla'
            for s_ in('','Apr'): E.append((f'{b}{s_} hueco {i}',ex(f'pSlot{i}{s_}',wo['wobjBandeja']@D@new[b+s_][0])))
    print(r,'puntos',usados,'| diferencia maxima %.3f mm, %.4f grados'%(max(e[1][0] for e in E),max(e[1][1] for e in E)),max(E,key=lambda e:e[1][0])[0])
