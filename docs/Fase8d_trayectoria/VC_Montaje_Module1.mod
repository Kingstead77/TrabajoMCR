MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de montaje (IRB1300)
  ! Fase 8d: ciclo completo con piezas reales; la bandeja se atiende por el lado del cambiador. Con bEnsayoSinPieza no coge las piezas de la bandeja.

  ! ---------- Configuracion ----------
  PERS bool bEnsayoSinPieza:=FALSE;  ! TRUE: no coge plancha, cojin ni reposabrazos
  PERS bool bCajaReal:=TRUE;         ! TRUE: coge la caja y la deja en el AGV; FALSE: la borra con doBorrarCaja
  PERS num nBandejasObjetivo:=6;     ! 0 = sin fin
  PERS bool bProbarAgarre:=FALSE;    ! TRUE: solo prueba ventosa y garra con piezas reales
  PERS bool bProbarCambio:=FALSE;    ! TRUE: solo prueba el cambio ventosa-garra-ventosa
  PERS num nCiclosCambio:=3;         ! ciclos de la prueba de cambio
  PERS bool bTraza:=TRUE;            ! registra los ejes en HOME

  ! ---------- Estado (fase F2) ----------
  PERS num nCojines:=0;              ! 0..4 cojines ya cogidos de la pila (recarga al 5)
  PERS num nCajasAGV:=0;             ! 0..3 cajas en el AGV
  PERS num nBandejasMontaje:=0;      ! KPI: bandejas completadas
  PERS num nCajasTotales:=0;         ! KPI: cajas depositadas
  PERS num herramientaMontaje:=0;    ! 0 = ventosa, 1 = garra, 2 = ninguna (cambiando)
  PERS bool bBandejaMontajeLista:=FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaMontaje:=0;    ! 0 parada, 1 marcha, 2 conBandeja, 3 conCaja, 4 desplazando
  PERS num estadoAGVMontaje:=0;      ! 0 enPosicion, 1 cargando, 2 saliendo, 3 regresando

  ! Velocidades
  CONST speeddata vVacio:=[1500,500,5000,1000];
  CONST speeddata vCarga:=[1000,300,5000,1000];
  CONST speeddata vFina:=[250,150,5000,1000];

  VAR iodev fTraza;
  VAR intnum itTraza;
  VAR clock ckTraza;
  VAR string sPaso:="Inicio";
  VAR bool bAgarreReal:=FALSE;       ! lo activa ProbarAgarre

  PROC main()
    Inicializar;
    IF bProbarAgarre THEN
      ProbarAgarre;
      CerrarTraza;
      RETURN;
    ENDIF
    IF bProbarCambio THEN
      ProbarCambio;
      CerrarTraza;
      RETURN;
    ENDIF
    WHILE nBandejasObjetivo=0 OR nBandejasMontaje<nBandejasObjetivo DO
      ArrancarCinta;
      EsperarDI sensorBandejaPiezas,1,60,"No llega bandeja de montaje";
      PararCinta 2;
      MontarBandeja; ! al salir de la ultima pieza arranca la cinta
      CambiarAVentosa;
      EsperarDI sensorCajaCarton,1,60,"No llega caja de carton";
      PararCinta 3;
      PasarCajaAlAGV;
    ENDWHILE
    CerrarTraza;
    ErrWrite\I,"CICLO Montaje terminado","Bandejas="+NumToStr(nBandejasMontaje,0)+" Cajas="+NumToStr(nCajasTotales,0);
  ENDPROC

  PROC Inicializar()
    bAgarreReal:=FALSE;
    SetDO doCintaMontajeMarcha,0;
    SetDO doCajaEnAGV,0;
    SetDO doBorrarCaja,0;
    SetDO doAGVMontajeSalir,0;
    SetDO doVentosaMontaje,0;
    SetDO doSensorVentosa,0;
    SetDO doGarraMontaje,0;
    SetDO doSensorGarra,0;
    SetDO doMontarVentosa,0;
    SetDO doDesmontarVentosa,0;
    SetDO doMontarGarra,0;
    SetDO doDesmontarGarra,0;
    SetDO doPlanchaColocada,0;
    SetDO doCojinColocado,0;
    SetDO doReposabrazosColocado,0;
    SetDO doReponerCojines,0;
    nCojines:=0;
    nCajasAGV:=0;
    nBandejasMontaje:=0;
    nCajasTotales:=0;
    herramientaMontaje:=0;
    bBandejaMontajeLista:=FALSE;
    estadoCintaMontaje:=0;
    estadoAGVMontaje:=0;
    WaitTime 0.5; ! deja que los sensores se actualicen al arrancar
    ! La estacion arranca siempre con la ventosa puesta y la garra en el cambiador
    EsperarDI diVentosaMontada,1,5,"Al arrancar falta la ventosa en el robot";
    EsperarDI diGarraMontada,0,5,"Al arrancar la garra no esta en el cambiador";
    IniciarTraza "traza_Montaje.txt";
    IrHome;
  ENDPROC

  PROC IrHome()
    sPaso:="Home";
    MoveAbsJ jHomeMontaje\NoEOffs,vVacio,fine,tVentosa;
  ENDPROC

  ! ---------- Cinta ----------
  ! La cinta arranca con el flanco de subida: PararCinta la deja siempre a 0.
  ! Llamar solo con el robot parado; en movimiento se usa MoveLDO.
  PROC ArrancarCinta()
    SetDO doCintaMontajeMarcha,1;
    estadoCintaMontaje:=1;
  ENDPROC

  PROC PararCinta(num estado)
    SetDO doCintaMontajeMarcha,0;
    estadoCintaMontaje:=estado;
  ENDPROC

  ! ---------- Bandeja ----------
  PROC MontarBandeja()
    bBandejaMontajeLista:=FALSE;
    PonerPlancha;
    PonerCojin;
    CambiarAGarra;
    PonerReposabrazos 1;
    PonerReposabrazos 2;
    bBandejaMontajeLista:=TRUE;
    nBandejasMontaje:=nBandejasMontaje+1;
  ENDPROC

  PROC PonerPlancha()
    sPaso:="Plancha";
    MoveJ pPlanchaApr,vVacio,z10,tVentosa;
    MoveL pPlancha,vFina,fine,tVentosa;
    AgarrarVentosa "plancha";
    MoveL pPlanchaApr,vFina,z20,tVentosa;
    sPaso:="DepPlancha";
    MoveAbsJ jPlancha_DepA\NoEOffs,vCarga,z50,tVentosa;
    MoveAbsJ jPlancha_DepB\NoEOffs,vCarga,z100,tVentosa;
    MoveJ pDepPlanchaApr,vCarga,z10,tVentosa;
    MoveL pDepPlancha,vFina,fine,tVentosa;
    SoltarVentosa;
    UnirABandeja doPlanchaColocada; ! y sale otra plancha en la rampa
    SetDO doSensorVentosa,0;
    MoveL pDepPlanchaApr,vCarga,z20,tVentosa;
  ENDPROC

  PROC PonerCojin()
    VAR robtarget p;
    ! La pila baja 50 mm por cojin
    p:=pCojin5;
    IF NOT bEnsayoSinPieza p:=Offs(pCojin5,0,0,-50*nCojines);
    sPaso:="Cojin";
    MoveAbsJ jDep_Cojin\NoEOffs,vVacio,z100,tVentosa;
    MoveJ pCojin5Apr,vVacio,z10,tVentosa;
    MoveL p,vFina,fine,tVentosa;
    AgarrarVentosa "cojin";
    MoveL pCojin5Apr,vCarga,z20,tVentosa;
    nCojines:=nCojines+1;
    IF nCojines>=5 nCojines:=0;
    sPaso:="DepCojin";
    MoveAbsJ jCojin_Dep\NoEOffs,vCarga,z100,tVentosa;
    MoveJ pDepCojinApr,vCarga,z10,tVentosa;
    MoveL pDepCojin,vFina,fine,tVentosa;
    SoltarVentosa;
    UnirABandeja doCojinColocado;
    SetDO doSensorVentosa,0;
    MoveL pDepCojinApr,vCarga,z20,tVentosa;
    IF nCojines=0 AND (NOT bEnsayoSinPieza) PulseDO\PLength:=0.2,doReponerCojines; ! pila agotada: salen otros 5
  ENDPROC

  PROC PonerReposabrazos(num i)
    sPaso:="Repos"+NumToStr(i,0);
    IF i=1 THEN
      MoveAbsJ jCamb_Rep\NoEOffs,vVacio,z50,tGarraRep;
    ELSE
      MoveAbsJ jDep_Rep\NoEOffs,vVacio,z100,tGarraRep;
    ENDIF
    MoveJ pReposaApr,vVacio,z10,tGarraRep;
    MoveL pReposa,vFina,fine,tGarraRep;
    AgarrarGarra;
    MoveL pReposaApr,vFina,z10,tGarraRep;
    sPaso:="DepRep"+NumToStr(i,0);
    ! Gira por el lado del cambiador (eje 1 de +39 a +172)
    MoveAbsJ jRep_Dep\NoEOffs,vCarga,z100,tGarraRep;
    IF i=1 THEN
      MoveJ pDepRep1Apr,vCarga,z10,tGarraRep;
      MoveL pDepRep1,vFina,fine,tGarraRep;
      SoltarGarra;
      UnirABandeja doReposabrazosColocado; ! y sale otro reposabrazos
      SetDO doSensorGarra,0;
      MoveL pDepRep1Apr,vCarga,z20,tGarraRep;
    ELSE
      MoveJ pDepRep2Apr,vCarga,z10,tGarraRep;
      MoveL pDepRep2,vFina,fine,tGarraRep;
      SoltarGarra;
      UnirABandeja doReposabrazosColocado;
      SetDO doSensorGarra,0;
      ! La cinta arranca cuando la garra ya esta fuera de la bandeja
      MoveLDO pDepRep2Apr,vCarga,z20,tGarraRep,doCintaMontajeMarcha,1;
      estadoCintaMontaje:=1;
    ENDIF
  ENDPROC

  ! ---------- Cambio de herramienta ----------
  ! Cada herramienta cuelga de su horquilla: se entra y se sale por arriba con ella puesta,
  ! y la brida se retira en horizontal cuando ya la ha soltado.
  PROC CambiarAGarra()
    sPaso:="CambGarra";
    MoveAbsJ jDep_CambVent\NoEOffs,vVacio,z100,tool0;
    MoveJ pCambVentSube,vVacio,z10,tool0;
    DejarVentosa;
    CogerGarra;
  ENDPROC

  PROC CambiarAVentosa()
    sPaso:="CambVent";
    MoveAbsJ jDep_CambGarra\NoEOffs,vVacio,z100,tool0;
    MoveJ pCambGarraSube,vVacio,z10,tool0;
    DejarGarra;
    CogerVentosa;
    IrHome;
  ENDPROC

  PROC DejarVentosa()
    MoveL pCambVent,vFina,fine,tool0;
    herramientaMontaje:=2;
    PulseDO\PLength:=0.2,doDesmontarVentosa;
    EsperarDI diVentosaMontada,0,3,"La ventosa no se ha soltado del robot";
    WaitTime 0.3;
    MoveL pCambVentAtras,vFina,z5,tool0;
  ENDPROC

  PROC CogerGarra()
    MoveJ pCambGarraAtras,vVacio,z5,tool0;
    ComprobarBridaLibre;
    MoveL pCambGarra,vFina,fine,tool0;
    PulseDO\PLength:=0.2,doMontarGarra;
    EsperarDI diGarraMontada,1,3,"La garra no se ha montado";
    WaitTime 0.3;
    herramientaMontaje:=1;
    MoveL pCambGarraSube,vFina,z20,tool0;
  ENDPROC

  PROC DejarGarra()
    MoveL pCambGarra,vFina,fine,tool0;
    herramientaMontaje:=2;
    PulseDO\PLength:=0.2,doDesmontarGarra;
    EsperarDI diGarraMontada,0,3,"La garra no se ha soltado del robot";
    WaitTime 0.3;
    MoveL pCambGarraAtras,vFina,z5,tool0;
  ENDPROC

  PROC CogerVentosa()
    MoveJ pCambVentAtras,vVacio,z5,tool0;
    ComprobarBridaLibre;
    MoveL pCambVent,vFina,fine,tool0;
    PulseDO\PLength:=0.2,doMontarVentosa;
    EsperarDI diVentosaMontada,1,3,"La ventosa no se ha montado";
    WaitTime 0.3;
    herramientaMontaje:=0;
    MoveL pCambVentSube,vFina,z20,tool0;
  ENDPROC

  ! No se puede coger una herramienta si queda otra puesta
  PROC ComprobarBridaLibre()
    IF diVentosaMontada=1 OR diGarraMontada=1 THEN
      ErrWrite "Cambio de herramienta","La brida no esta libre";
      Stop;
    ENDIF
  ENDPROC

  ! Prueba: ventosa - garra - ventosa sin piezas
  PROC ProbarCambio()
    FOR i FROM 1 TO nCiclosCambio DO
      sPaso:="Cambio"+NumToStr(i,0);
      MoveJ pCambVentSube,vVacio,z10,tool0;
      DejarVentosa;
      CogerGarra;
      DejarGarra;
      CogerVentosa;
      IrHome;
      ErrWrite\I,"CAMBIO correcto: ciclo "+NumToStr(i,0),"Ventosa="+NumToStr(diVentosaMontada,0)+" Garra="+NumToStr(diGarraMontada,0);
    ENDFOR
  ENDPROC

  ! ---------- Caja ----------
  PROC PasarCajaAlAGV()
    VAR robtarget pApr;
    VAR robtarget p;
    sPaso:="Caja";
    MoveJ pCajaApr,vVacio,z10,tVentosa;
    MoveL pCaja,vFina,fine,tVentosa;
    bAgarreReal:=bCajaReal;
    AgarrarVentosa "caja";
    IF NOT bCajaReal PulseDO\PLength:=0.2,doBorrarCaja;
    MoveL pCajaApr,vCarga,z20,tVentosa;
    TEST nCajasAGV
    CASE 0:
      pApr:=pAGV1Apr;
      p:=pAGV1;
    CASE 1:
      pApr:=pAGV2Apr;
      p:=pAGV2;
    DEFAULT:
      pApr:=pAGV3Apr;
      p:=pAGV3;
    ENDTEST
    sPaso:="AGV"+NumToStr(nCajasAGV+1,0);
    MoveAbsJ jCaja_AGV\NoEOffs,vCarga,z100,tVentosa;
    IF diAGVMontajeListo=0 THEN
      ! El AGV aun no ha vuelto: espera antes de entrar en su zona
      EsperarDI diAGVMontajeListo,1,60,"El AGV de montaje no ha vuelto";
    ENDIF
    MoveJ pApr,vCarga,z10,tVentosa;
    MoveL p,vFina,fine,tVentosa;
    estadoAGVMontaje:=1;
    SoltarVentosa;
    ! El AGV se queda con la caja que ve el sensor: se apaga despues de unirla. Tambien pide bandeja nueva
    PulseDO\PLength:=0.2,doCajaEnAGV;
    WaitTime 0.1;
    SetDO doSensorVentosa,0;
    bAgarreReal:=FALSE;
    nCajasAGV:=nCajasAGV+1;
    nCajasTotales:=nCajasTotales+1;
    MoveL pApr,vCarga,z20,tVentosa;
    IrHome;
    IF nCajasAGV>=3 THEN
      ! Con el robot ya en Home, el AGV sale a empaquetado y vuelve vacio
      PulseDO\PLength:=0.2,doAGVMontajeSalir;
      nCajasAGV:=0;
      estadoAGVMontaje:=2;
    ENDIF
  ENDPROC

  ! Prueba con pieza real: coge, levanta, devuelve y suelta
  PROC ProbarAgarre()
    bAgarreReal:=TRUE;
    MoveJ pPlanchaApr,vVacio,z10,tVentosa;
    MoveL pPlancha,vFina,fine,tVentosa;
    AgarrarVentosa "plancha";
    MoveL pPlanchaApr,vFina,fine,tVentosa;
    WaitTime 1;
    MoveL pPlancha,vFina,fine,tVentosa;
    SoltarVentosa;
    SetDO doSensorVentosa,0;
    ErrWrite\I,"AGARRE correcto: plancha","diVentosaAcoplada paso a 1 al coger y a 0 al soltar";
    MoveL pPlanchaApr,vCarga,z20,tVentosa;
    MoveJ pCojin5Apr,vVacio,z10,tVentosa;
    MoveL pCojin5,vFina,fine,tVentosa;
    AgarrarVentosa "cojin";
    MoveL pCojin5Apr,vCarga,fine,tVentosa;
    WaitTime 1;
    MoveL pCojin5,vFina,fine,tVentosa;
    SoltarVentosa;
    SetDO doSensorVentosa,0;
    ErrWrite\I,"AGARRE correcto: cojin","diVentosaAcoplada paso a 1 al coger y a 0 al soltar";
    MoveL pCojin5Apr,vCarga,z20,tVentosa;
    IrHome;
    MoveJ pCambVentSube,vVacio,z10,tool0;
    DejarVentosa;
    CogerGarra;
    MoveAbsJ jCamb_Rep\NoEOffs,vVacio,z50,tGarraRep;
    MoveJ pReposaApr,vVacio,z10,tGarraRep;
    MoveL pReposa,vFina,fine,tGarraRep;
    AgarrarGarra;
    MoveL pReposaApr,vFina,fine,tGarraRep;
    WaitTime 1;
    MoveL pReposa,vFina,fine,tGarraRep;
    SoltarGarra;
    SetDO doSensorGarra,0;
    ErrWrite\I,"AGARRE correcto: reposabrazos","diGarraAcoplada paso a 1 al coger y a 0 al soltar";
    MoveL pReposaApr,vFina,z10,tGarraRep;
    MoveAbsJ jCamb_Rep\NoEOffs,vVacio,z50,tGarraRep;
    MoveJ pCambGarraSube,vVacio,z10,tool0;
    DejarGarra;
    CogerVentosa;
    bAgarreReal:=FALSE;
    IrHome;
  ENDPROC

  ! ---------- Herramientas ----------
  PROC AgarrarVentosa(string pieza)
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doSensorVentosa,1;
    WaitTime 0.1;
    SetDO doVentosaMontaje,1;
    EsperarDI diVentosaAcoplada,1,3,"La ventosa no ha cogido: "+pieza;
    ! El sensor sigue activo mientras lleva la pieza: el Detacher suelta lo que ve el sensor
  ENDPROC

  PROC SoltarVentosa()
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doVentosaMontaje,0;
    EsperarDI diVentosaAcoplada,0,3,"La ventosa no ha soltado la pieza";
  ENDPROC

  PROC AgarrarGarra()
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doSensorGarra,1;
    WaitTime 0.1;
    SetDO doGarraMontaje,1;
    EsperarDI diGarraAcoplada,1,3,"La garra no ha cogido el reposabrazos";
    ! El sensor sigue activo mientras lleva la pieza: el Detacher suelta lo que ve el sensor
  ENDPROC

  PROC SoltarGarra()
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doGarraMontaje,0;
    EsperarDI diGarraAcoplada,0,3,"La garra no ha soltado el reposabrazos";
  ENDPROC

  ! La bandeja se queda con la pieza que ve el sensor de la herramienta: apagarlo despues
  PROC UnirABandeja(VAR signaldo s)
    IF bEnsayoSinPieza RETURN;
    PulseDO\PLength:=0.2,s;
    WaitTime 0.1;
  ENDPROC

  ! ---------- Utilidades ----------
  ! Espera una entrada. Si no llega a tiempo, lo escribe en el registro y se para.
  PROC EsperarDI(VAR signaldi s,dionum valor,num tMax,string texto)
    VAR bool bTarde;
    WaitDI s,valor\MaxTime:=tMax\TimeFlag:=bTarde;
    IF bTarde THEN
      ErrWrite "Tiempo de espera agotado",texto;
      Stop;
    ENDIF
  ENDPROC

  ! ---------- Registro de ejes (solo pruebas) ----------
  PROC IniciarTraza(string nombre)
    IF NOT bTraza RETURN;
    Open "HOME:"\File:=nombre,fTraza\Write;
    ClkReset ckTraza;
    ClkStart ckTraza;
    IDelete itTraza;
    CONNECT itTraza WITH trTraza;
    ITimer 0.1,itTraza;
  ENDPROC

  PROC CerrarTraza()
    IF NOT bTraza RETURN;
    IDelete itTraza;
    Close fTraza;
  ENDPROC

  TRAP trTraza
    VAR jointtarget j;
    j:=CJointT();
    Write fTraza,NumToStr(ClkRead(ckTraza),2)+";"+sPaso+";"\NoNewLine;
    Write fTraza,NumToStr(j.robax.rax_1,1)+";"+NumToStr(j.robax.rax_2,1)+";"+NumToStr(j.robax.rax_3,1)+";"\NoNewLine;
    Write fTraza,NumToStr(j.robax.rax_4,1)+";"+NumToStr(j.robax.rax_5,1)+";"+NumToStr(j.robax.rax_6,1);
  ENDTRAP
ENDMODULE
