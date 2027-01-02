MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de montaje (IRB1300)
  ! Monta cada bandeja (plancha, cojin y dos reposabrazos) y pasa las cajas de carton al AGV.

  VAR num nCojines;   ! cojines ya cogidos de la pila de 5
  VAR num nCajasAGV;  ! cajas en el AGV

  ! Velocidades
  CONST speeddata vVacio:=[1500,500,5000,1000];
  CONST speeddata vCarga:=[1000,300,5000,1000];
  CONST speeddata vFina:=[250,150,5000,1000];

  PROC main()
    Inicializar;
    WHILE TRUE DO
      ! Espera la bandeja en la cinta
      SetDO doCintaMontajeMarcha,1;
      WaitDI sensorBandejaPiezas,1;
      SetDO doCintaMontajeMarcha,0;

      ! Monta la bandeja
      CogerPlancha;
      DejarPlancha;
      CogerCojin;
      DejarCojin;
      CambiarAGarra;
      CogerReposabrazos;
      DejarReposabrazos1;
      CogerReposabrazos;
      DejarReposabrazos2; ! al salir arranca la cinta
      CambiarAVentosa;

      ! Espera la caja de carton y la pasa al AGV
      WaitDI sensorCajaCarton,1;
      SetDO doCintaMontajeMarcha,0;
      wobjAGV.oframe.trans.z:=250*nCajasAGV; ! cada caja, 250 mm mas arriba
      CogerCaja;
      DejarCaja;
      IF nCajasAGV=3 THEN
        PulseDO doAGVMontajeSalir; ! el AGV sale hacia empaquetado
        nCajasAGV:=0;
      ENDIF
    ENDWHILE
  ENDPROC

  PROC Inicializar()
    VAR jointtarget jInicio;
    SetDO doCintaMontajeMarcha,0;
    SetDO doVentosaMontaje,0;
    SetDO doSensorVentosa,0;
    SetDO doGarraMontaje,0;
    SetDO doSensorGarra,0;
    nCojines:=0;
    nCajasAGV:=0;
    WaitTime 0.5; ! deja que los sensores se actualicen
    WaitDI diVentosaMontada,1;
    ! Si se paro con el brazo estirado, lo recoge antes de girar
    jInicio:=CJointT();
    IF jInicio.robax.rax_2>0 THEN
      jInicio.robax.rax_2:=jHome.robax.rax_2;
      jInicio.robax.rax_3:=jHome.robax.rax_3;
      MoveAbsJ jInicio,vCarga,fine,tVentosa;
    ENDIF
    IrHome;
  ENDPROC

  PROC IrHome()
    MoveAbsJ jHome,vVacio,fine,tVentosa;
  ENDPROC

  ! Las rutinas Coger terminan encima del sitio donde se deja la pieza (reposabrazos: en el punto de paso).

  ! ---------- Plancha ----------
  PROC CogerPlancha()
    MoveJ pCogerPlanchaApr,vVacio,z10,tVentosa\WObj:=wobjPlanchas;
    MoveL pCogerPlancha,vFina,fine,tVentosa\WObj:=wobjPlanchas;
    ActivarVentosa;
    MoveL pCogerPlanchaApr,vFina,z20,tVentosa\WObj:=wobjPlanchas;
    MoveAbsJ jPasoPlancha1,vCarga,z50,tVentosa;
    MoveAbsJ jPasoPlancha2,vCarga,z100,tVentosa;
    MoveJ pDejarPlanchaApr,vCarga,z10,tVentosa\WObj:=wobjBandeja;
  ENDPROC

  PROC DejarPlancha()
    MoveL pDejarPlancha,vFina,fine,tVentosa\WObj:=wobjBandeja;
    SoltarVentosa doPlanchaColocada;
    MoveL pDejarPlanchaApr,vCarga,z20,tVentosa\WObj:=wobjBandeja;
    MoveAbsJ jPasoACojines,vVacio,z100,tVentosa;
  ENDPROC

  ! ---------- Cojin ----------
  PROC CogerCojin()
    MoveJ pCogerCojinApr,vVacio,z10,tVentosa\WObj:=wobjCojines;
    MoveL Offs(pCogerCojin,0,0,-50*nCojines),vFina,fine,tVentosa\WObj:=wobjCojines; ! la pila baja 50 mm por cojin
    ActivarVentosa;
    MoveL pCogerCojinApr,vCarga,z20,tVentosa\WObj:=wobjCojines;
    MoveAbsJ jPasoCojin,vCarga,z100,tVentosa;
    MoveJ pDejarCojinApr,vCarga,z10,tVentosa\WObj:=wobjBandeja;
  ENDPROC

  PROC DejarCojin()
    MoveL pDejarCojin,vFina,fine,tVentosa\WObj:=wobjBandeja;
    SoltarVentosa doCojinColocado;
    MoveL pDejarCojinApr,vCarga,z20,tVentosa\WObj:=wobjBandeja;
    nCojines:=nCojines+1;
    IF nCojines=5 THEN
      PulseDO doReponerCojines; ! pila agotada: salen otros 5
      nCojines:=0;
    ENDIF
  ENDPROC

  ! ---------- Reposabrazos ----------
  PROC CogerReposabrazos()
    MoveJ pCogerReposaApr,vVacio,z10,tGarraRep\WObj:=wobjReposabrazos;
    MoveL pCogerReposa,vFina,fine,tGarraRep\WObj:=wobjReposabrazos;
    CerrarGarra;
    MoveL pCogerReposaSale,vFina,z5,tGarraRep\WObj:=wobjReposabrazos; ! sale inclinado para no rozar el tope
    MoveL pCogerReposaApr,vFina,z10,tGarraRep\WObj:=wobjReposabrazos;
    MoveAbsJ jPasoReposa,vCarga,z100,tGarraRep;
  ENDPROC

  PROC DejarReposabrazos1()
    MoveJ pDejarReposa1Apr,vCarga,z10,tGarraRep\WObj:=wobjBandeja;
    MoveL pDejarReposa1,vFina,fine,tGarraRep\WObj:=wobjBandeja;
    AbrirGarra doReposabrazosColocado;
    MoveL pDejarReposa1Apr,vCarga,z20,tGarraRep\WObj:=wobjBandeja;
    MoveAbsJ jPasoAReposa2,vVacio,z100,tGarraRep;
  ENDPROC

  PROC DejarReposabrazos2()
    MoveJ pDejarReposa2Apr,vCarga,z10,tGarraRep\WObj:=wobjBandeja;
    MoveL pDejarReposa2,vFina,fine,tGarraRep\WObj:=wobjBandeja;
    AbrirGarra doReposabrazosColocado;
    MoveLDO pDejarReposa2Apr,vCarga,z20,tGarraRep\WObj:=wobjBandeja,doCintaMontajeMarcha,1;
  ENDPROC

  ! ---------- Caja de carton ----------
  PROC CogerCaja()
    MoveJ pCogerCajaApr,vVacio,z10,tVentosa\WObj:=wobjBandeja;
    MoveL pCogerCaja,vFina,fine,tVentosa\WObj:=wobjBandeja;
    ActivarVentosa;
    MoveL pCogerCajaApr,vCarga,z20,tVentosa\WObj:=wobjBandeja;
    MoveAbsJ jPasoCaja,vCarga,z100,tVentosa;
    WaitDI diAGVMontajeListo,1;
    MoveJ pDejarCajaApr,vCarga,z10,tVentosa\WObj:=wobjAGV;
  ENDPROC

  PROC DejarCaja()
    MoveL pDejarCaja,vFina,fine,tVentosa\WObj:=wobjAGV;
    SoltarVentosa doCajaEnAGV;
    MoveL pDejarCajaApr,vCarga,z20,tVentosa\WObj:=wobjAGV;
    nCajasAGV:=nCajasAGV+1;
    IrHome;
  ENDPROC

  ! ---------- Cambio de herramienta ----------
  ! Deja una herramienta en su horquilla, retira la brida en horizontal y sube con la otra.
  PROC CambiarAGarra()
    MoveAbsJ jPasoACambiador1,vVacio,z100,tool0;
    MoveJ pVentosaSube,vVacio,z10,tool0\WObj:=wobjCambiador;
    MoveL pVentosa,vFina,fine,tool0\WObj:=wobjCambiador;
    PulseDO doDesmontarVentosa;
    WaitDI diVentosaMontada,0\MaxTime:=3;
    WaitTime 0.3;
    MoveL pVentosaAtras,vFina,z5,tool0\WObj:=wobjCambiador;
    MoveJ pGarraAtras,vVacio,z5,tool0\WObj:=wobjCambiador;
    MoveL pGarra,vFina,fine,tool0\WObj:=wobjCambiador;
    PulseDO doMontarGarra;
    WaitDI diGarraMontada,1\MaxTime:=3;
    WaitTime 0.3;
    MoveL pGarraSube,vFina,z20,tool0\WObj:=wobjCambiador;
    MoveAbsJ jPasoAReposa1,vVacio,z50,tGarraRep;
  ENDPROC

  PROC CambiarAVentosa()
    MoveAbsJ jPasoACambiador2,vVacio,z100,tool0;
    MoveJ pGarraSube,vVacio,z10,tool0\WObj:=wobjCambiador;
    MoveL pGarra,vFina,fine,tool0\WObj:=wobjCambiador;
    PulseDO doDesmontarGarra;
    WaitDI diGarraMontada,0\MaxTime:=3;
    WaitTime 0.3;
    MoveL pGarraAtras,vFina,z5,tool0\WObj:=wobjCambiador;
    MoveJ pVentosaAtras,vVacio,z5,tool0\WObj:=wobjCambiador;
    MoveL pVentosa,vFina,fine,tool0\WObj:=wobjCambiador;
    PulseDO doMontarVentosa;
    WaitDI diVentosaMontada,1\MaxTime:=3;
    WaitTime 0.3;
    MoveL pVentosaSube,vFina,z20,tool0\WObj:=wobjCambiador;
    IrHome;
  ENDPROC

  ! ---------- Ventosa y garra ----------
  ! El sensor sigue activo hasta que la bandeja o el AGV se quedan con la pieza.
  PROC ActivarVentosa()
    SetDO doSensorVentosa,1;
    WaitTime 0.1;
    SetDO doVentosaMontaje,1;
    WaitDI diVentosaAcoplada,1\MaxTime:=3;
  ENDPROC

  PROC SoltarVentosa(VAR signaldo doPieza)
    SetDO doVentosaMontaje,0;
    WaitDI diVentosaAcoplada,0\MaxTime:=3;
    PulseDO doPieza;
    WaitTime 0.1;
    SetDO doSensorVentosa,0;
  ENDPROC

  PROC CerrarGarra()
    SetDO doSensorGarra,1;
    WaitTime 0.1;
    SetDO doGarraMontaje,1;
    WaitDI diGarraAcoplada,1\MaxTime:=3;
  ENDPROC

  PROC AbrirGarra(VAR signaldo doPieza)
    SetDO doGarraMontaje,0;
    WaitDI diGarraAcoplada,0\MaxTime:=3;
    PulseDO doPieza;
    WaitTime 0.1;
    SetDO doSensorGarra,0;
  ENDPROC
ENDMODULE
