# Fase 1: quita de los programas de la fase 9 las pruebas, el registro de ejes y los estados sin uso. No toca movimientos.
import re,sys
src,dst=sys.argv[1:3]
DEL={'ProbarAgarre','DevolverBarra','ProbarCambio','IniciarTraza','CerrarTraza','trTraza','ArrancarCinta','PararCinta'}
VARS=r'(bEnsayoSinPieza|bProbar\w+|bTraza|sPaso|bAgarreReal|nCiclosCambio|nBandejasObjetivo|estado\w+|nBandejas\w+|nCajasTotales|bBandeja\w+|herramientaMontaje|nPiezasBandeja|nTubosMetal|nVarillas|fTraza|itTraza|ckTraza)'
for f in ('VC_Tubos_Module1','VC_Montaje_Module1'):
    L=open(f'{src}/{f}.mod',encoding='ascii').read().replace('\r','').split('\n');o=[];i=0
    while i<len(L):
        l=L[i];m=re.match(r'\s*(PROC|TRAP) (\w+)',l)
        if m and m[2] in DEL:
            while not re.match(r'\s*END(PROC|TRAP)',L[i]): i+=1
            i+=1
            while o and o[-1].strip().startswith('!') : o.pop()
            if i<len(L) and not L[i].strip(): i+=1
            continue
        if re.search(r'IF (bEnsayoSinPieza AND|bProbar)',l):
            while not re.match(r'\s*ENDIF',L[i]): i+=1
            i+=1;continue
        i+=1
        if 'WHILE nBandejasObjetivo=0' in l: l='    WHILE TRUE DO'
        elif 'p:=Offs(pCojin5' in l: l='    p:=Offs(pCojin5,0,0,-50*nCojines);'
        elif l.strip()=='p:=pCojin5;': continue
        elif 'doReponerCojines;' in l and 'PulseDO' in l: l='    IF nCojines=0 PulseDO\\PLength:=0.2,doReponerCojines; ! pila agotada: salen otros 5'
        elif l.strip()=='ArrancarCinta;': l='      SetDO doCintaMontajeMarcha,1;'
        elif re.match(r'\s*PararCinta \d;',l): l='      SetDO doCintaMontajeMarcha,0;'
        elif 'EsperarDI' not in l and re.search(r'IF bEnsayoSinPieza RETURN|^\s*(PERS \w+|VAR \w+)?\s*'+VARS+r'\b.*;|(Iniciar|Cerrar)Traza|ErrWrite.I,"CICLO',l): continue
        o.append(l)
    s='\n'.join(o);s=re.sub(r'\n{3,}','\n\n',s)
    open(f'{dst}/{f}.mod','w',encoding='ascii',newline='').write(s.replace('\n','\r\n'))

# Cabeceras y comentarios que hablaban de lo eliminado
CAMBIOS={'VC_Tubos_Module1':[
 ('  ! Fase 9: ciclo continuo con piezas. Con bEnsayoSinPieza:=TRUE recorre el ciclo sin coger nada.\n\n  ! ---------- Configuracion ----------\n\n  ! ---------- Estado (fase F2) ----------\n\n','  ! Llena cada bandeja con 5 tubos y 3 varillas y la envia al AGV.\n\n'),
 ('sube 60 mm para librar','sube para librar'),
 ('! La cinta ya va en marcha (DejarBarra 8) mientras','! La cinta ya va en marcha desde la ultima pieza, mientras'),
 ('  ENDPROC\n\nENDMODULE','  ENDPROC\nENDMODULE')],
'VC_Montaje_Module1':[
 ('  ! Fase 9: ciclo continuo con piezas reales. Con bEnsayoSinPieza no coge las piezas de la bandeja.\n\n  ! ---------- Configuracion ----------\n\n  ! ---------- Estado (fase F2) ----------\n','  ! Monta cada bandeja (plancha, cojin y dos reposabrazos) y pasa las cajas de carton al AGV.\n\n'),
 ('nCojines:=0;              ! 0..4 cojines ya cogidos de la pila (recarga al 5)','nCojines:=0;   ! cojines ya cogidos de la pila (se repone al llegar a 5)'),
 ('nCajasAGV:=0;             ! 0..3 cajas en el AGV','nCajasAGV:=0;  ! cajas en el AGV (sale con 3)'),
 ('    WHILE TRUE DO\n','    WHILE TRUE DO\n      ! La cinta arranca con el flanco de subida: al parar se deja siempre a 0\n'),
 ('  ENDPROC\n\nENDMODULE','  ENDPROC\nENDMODULE')]}
mov=lambda s:re.findall(r'^\s*(Move\w+ .*?;)',s,re.M)
for f,C in CAMBIOS.items():
    s=open(f'{dst}/{f}.mod',encoding='ascii').read()
    for a,b in C:
        assert s.count(a)==1,(f,a[:50],s.count(a));s=s.replace(a,b)
    open(f'{dst}/{f}.mod','w',encoding='ascii',newline='').write(s.replace('\n','\r\n'))
    v=open(f'{src}/{f}.mod',encoding='ascii').read()
    for p in ('ProbarAgarre','DevolverBarra','ProbarCambio'): v=re.sub(r'  PROC '+p+r'\(.*?ENDPROC','',v,flags=re.S)
    print(f,'movimientos iguales:',mov(v)==mov(s),len(mov(s)),'lineas',s.count('\n')+1)
