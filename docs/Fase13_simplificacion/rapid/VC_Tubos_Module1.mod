MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de tubos (IRB1300)
  ! Llena cada bandeja con 5 tubos y 3 varillas y la envia al AGV.

  ! Velocidades
  CONST speeddata vVacio:=[1500,500,5000,1000];
  CONST speeddata vCarga:=[1000,300,5000,1000];
  CONST speeddata vFina:=[250,150,5000,1000];

  PROC main()
    Inicializar;
    WHILE TRUE DO
      WaitDI sensorBandejaTubos,1;
      FOR i FROM 0 TO 4 DO
        wobjBandeja.oframe.trans.y:=37.5*i; ! un hueco cada 37,5 mm
        CogerTubo;
        DejarTubo;
      ENDFOR
      FOR i FROM 0 TO 2 DO
        wobjBandeja.oframe.trans.y:=30.5*i; ! un hueco cada 30,5 mm
        CogerVarilla;
        DejarVarilla;
      ENDFOR
      EnviarBandeja;
    ENDWHILE
  ENDPROC

  PROC Inicializar()
    VAR jointtarget jInicio;
    SetDO doCintaTubosMarcha,0;
    SetDO doGarraTubos,0;
    SetDO doSensorTubos,0;
    WaitTime 0.5; ! deja que los sensores se actualicen
    ! Si se paro con el brazo estirado, lo recoge antes de girar
    jInicio:=CJointT();
    IF jInicio.robax.rax_2>0 THEN
      jInicio.robax.rax_2:=jHome.robax.rax_2;
      jInicio.robax.rax_3:=jHome.robax.rax_3;
      MoveAbsJ jInicio,vCarga,fine,tGarraTubo;
    ENDIF
    IrHome;
  ENDPROC

  PROC IrHome()
    MoveAbsJ jHome,vVacio,fine,tGarraTubo;
  ENDPROC

  ! ---------- Tubos ----------
  ! Entra de frente a la estanteria, sube para librar el gancho, retrocede y va encima del hueco
  PROC CogerTubo()
    MoveJ pCogerTuboApr,vVacio,z10,tGarraTubo\WObj:=wobjEstanteria;
    MoveL pCogerTubo,vFina,fine,tGarraTubo\WObj:=wobjEstanteria;
    CerrarGarra;
    MoveL pCogerTuboSube,vFina,z5,tGarraTubo\WObj:=wobjEstanteria;
    MoveL pCogerTuboSale,vCarga,z20,tGarraTubo\WObj:=wobjEstanteria;
    MoveAbsJ jPasoTubo,vCarga,z100,tGarraTubo;
    MoveJ pDejarTuboApr,vCarga,z10,tGarraTubo\WObj:=wobjBandeja;
  ENDPROC

  PROC DejarTubo()
    MoveL pDejarTubo,vFina,fine,tGarraTubo\WObj:=wobjBandeja;
    AbrirGarra doTuboColocado;
    MoveL pDejarTuboApr,vCarga,z20,tGarraTubo\WObj:=wobjBandeja;
  ENDPROC

  ! ---------- Varillas ----------
  PROC CogerVarilla()
    MoveJ pCogerVarillaApr,vVacio,z10,tGarraVarilla\WObj:=wobjEstanteria;
    MoveL pCogerVarilla,vFina,fine,tGarraVarilla\WObj:=wobjEstanteria;
    CerrarGarra;
    MoveL pCogerVarillaSube,vFina,z5,tGarraVarilla\WObj:=wobjEstanteria;
    MoveL pCogerVarillaSale,vCarga,z20,tGarraVarilla\WObj:=wobjEstanteria;
    MoveAbsJ jPasoVarilla,vCarga,z100,tGarraVarilla;
    MoveJ pDejarVarillaApr,vCarga,z10,tGarraVarilla\WObj:=wobjBandeja;
  ENDPROC

  PROC DejarVarilla()
    MoveL pDejarVarilla,vFina,fine,tGarraVarilla\WObj:=wobjBandeja;
    AbrirGarra doVarillaColocada;
    MoveL pDejarVarillaApr,vCarga,z20,tGarraVarilla\WObj:=wobjBandeja;
  ENDPROC

  ! ---------- Cinta y AGV ----------
  PROC EnviarBandeja()
    ! La cinta arranca con la garra ya fuera de la bandeja
    MoveLDO Offs(pDejarVarillaApr,0,0,50),vCarga,z20,tGarraVarilla\WObj:=wobjBandeja,doCintaTubosMarcha,1;
    IrHome;
    WaitDI sensorBandejaTubosFin,1;
    SetDO doCintaTubosMarcha,0;
    WaitDI sensorAGVTubos,1; ! sin AGV no se carga la bandeja
    PulseDO doAutorizarCargaAGVTubos;
    WaitDI sensorBandejaTubosFin,0;
  ENDPROC

  ! ---------- Garra ----------
  ! El sensor sigue activo hasta que la bandeja se queda con la pieza.
  PROC CerrarGarra()
    SetDO doSensorTubos,1;
    WaitTime 0.1;
    SetDO doGarraTubos,1;
    WaitDI diGarraAcoplada,1\MaxTime:=3;
  ENDPROC

  PROC AbrirGarra(VAR signaldo doPieza)
    SetDO doGarraTubos,0;
    WaitDI diGarraAcoplada,0\MaxTime:=3;
    PulseDO doPieza;
    WaitTime 0.1;
    SetDO doSensorTubos,0;
  ENDPROC
ENDMODULE
