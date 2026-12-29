MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de tubos (IRB1300)
  ! Fase 9: ciclo continuo con piezas. Con bEnsayoSinPieza:=TRUE recorre el ciclo sin coger nada.

  ! ---------- Configuracion ----------
  PERS bool bEnsayoSinPieza:=FALSE;  ! TRUE: no activa la garra
  PERS num nBandejasObjetivo:=0;     ! 0 = sin fin
  PERS bool bProbarAgarre:=FALSE;    ! TRUE: solo prueba la garra con un tubo y una varilla
  PERS bool bTraza:=FALSE;           ! registra los ejes en HOME

  ! ---------- Estado (fase F2) ----------
  PERS num nTubosMetal:=0;           ! 0..5 tubos colocados
  PERS num nVarillas:=0;             ! 0..3 varillas colocadas
  PERS num nPiezasBandeja:=0;        ! 0..8 piezas en la bandeja actual
  PERS num nBandejasTubos:=0;        ! KPI: bandejas completadas
  PERS bool bBandejaTubosLista:=FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaTubos:=0;      ! 0 parada, 1 marcha, 2 fin
  PERS num estadoAGVTubos:=0;        ! 0 ausente, 1 en posicion, 2 cargando, 3 saliendo, 4 regresando

  ! Velocidades
  CONST speeddata vVacio:=[1500,500,5000,1000];
  CONST speeddata vCarga:=[1000,300,5000,1000];
  CONST speeddata vFina:=[250,150,5000,1000];

  VAR iodev fTraza;
  VAR intnum itTraza;
  VAR clock ckTraza;
  VAR string sPaso:="Inicio";
  VAR bool bAgarreReal:=FALSE;       ! lo activa ProbarAgarre
  VAR robtarget pSlot{8};
  VAR robtarget pSlotApr{8};

  PROC main()
    Inicializar;
    IF bProbarAgarre THEN
      ProbarAgarre;
      CerrarTraza;
      RETURN;
    ENDIF
    WHILE nBandejasObjetivo=0 OR nBandejasTubos<nBandejasObjetivo DO
      LlenarBandeja;
      EnviarBandeja;
    ENDWHILE
    CerrarTraza;
    ErrWrite\I,"CICLO Tubos terminado","Bandejas="+NumToStr(nBandejasTubos,0);
  ENDPROC

  PROC Inicializar()
    bAgarreReal:=FALSE;
    SetDO doCintaTubosMarcha,0;
    SetDO doAutorizarCargaAGVTubos,0;
    SetDO doGarraTubos,0;
    SetDO doSensorTubos,0;
    SetDO doTuboColocado,0;
    SetDO doVarillaColocada,0;
    nTubosMetal:=0;
    nVarillas:=0;
    nPiezasBandeja:=0;
    nBandejasTubos:=0;
    bBandejaTubosLista:=FALSE;
    estadoCintaTubos:=0;
    pSlot:=[pSlot1,pSlot2,pSlot3,pSlot4,pSlot5,pSlot6,pSlot7,pSlot8];
    pSlotApr:=[pSlot1Apr,pSlot2Apr,pSlot3Apr,pSlot4Apr,pSlot5Apr,pSlot6Apr,pSlot7Apr,pSlot8Apr];
    WaitTime 0.5; ! deja que los sensores se actualicen al arrancar
    IniciarTraza "traza_Tubos.txt";
    IrHome;
  ENDPROC

  PROC IrHome()
    sPaso:="Home";
    MoveAbsJ jHomeTubos\NoEOffs,vVacio,fine,tGarraTubo;
  ENDPROC

  ! ---------- Bandeja ----------
  PROC LlenarBandeja()
    EsperarDI sensorBandejaTubos,1,60,"No llega bandeja vacia de tubos";
    nTubosMetal:=0;
    nVarillas:=0;
    nPiezasBandeja:=0;
    bBandejaTubosLista:=FALSE;
    FOR i FROM 1 TO 5 DO
      CogerBarra pPickTuboApr,pPickTubo,pPickTuboSube,pPickTuboSale,tGarraTubo;
      MoveAbsJ jPasoTubo\NoEOffs,vCarga,z100,tGarraTubo;
      DejarBarra i,tGarraTubo;
      nTubosMetal:=nTubosMetal+1;
      nPiezasBandeja:=nPiezasBandeja+1;
    ENDFOR
    FOR i FROM 6 TO 8 DO
      CogerBarra pPickVarillaApr,pPickVarilla,pPickVarillaSube,pPickVarillaSale,tGarraVarilla;
      MoveAbsJ jPasoVarilla\NoEOffs,vCarga,z100,tGarraVarilla;
      DejarBarra i,tGarraVarilla;
      nVarillas:=nVarillas+1;
      nPiezasBandeja:=nPiezasBandeja+1;
    ENDFOR
    bBandejaTubosLista:=TRUE;
  ENDPROC

  ! Entra de frente a la estanteria, sube 60 mm para librar el apoyo y retrocede
  PROC CogerBarra(robtarget pApr,robtarget p,robtarget pSube,robtarget pSale,PERS tooldata t)
    sPaso:="Coger";
    MoveJ pApr,vVacio,z10,t;
    MoveL p,vFina,fine,t;
    Agarrar;
    MoveL pSube,vFina,z5,t;
    MoveL pSale,vCarga,z20,t;
  ENDPROC

  PROC DejarBarra(num i,PERS tooldata t)
    sPaso:="Dejar"+NumToStr(i,0);
    MoveJ pSlotApr{i},vCarga,z10,t;
    MoveL pSlot{i},vFina,fine,t;
    Soltar;
    ! La bandeja se queda con la pieza que ve el sensor: se apaga despues de unirla
    UnirABandeja i;
    SetDO doSensorTubos,0;
    IF i<8 THEN
      MoveL pSlotApr{i},vCarga,z20,t;
    ELSE
      ! Ultima pieza: la cinta arranca cuando la garra ya esta fuera de la bandeja
      MoveLDO pSlotApr{i},vCarga,z20,t,doCintaTubosMarcha,1;
    ENDIF
  ENDPROC

  ! Une la barra a la bandeja y pide la siguiente en la estanteria
  PROC UnirABandeja(num i)
    IF bEnsayoSinPieza RETURN;
    IF i<=5 THEN
      PulseDO\PLength:=0.2,doTuboColocado;
    ELSE
      PulseDO\PLength:=0.2,doVarillaColocada;
    ENDIF
    WaitTime 0.1;
  ENDPROC

  ! ---------- Garra ----------
  PROC Agarrar()
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doSensorTubos,1;
    WaitTime 0.1;
    SetDO doGarraTubos,1;
    EsperarDI diGarraAcoplada,1,3,"La garra no ha cogido la barra";
    ! El sensor sigue activo mientras lleva la pieza: el Detacher suelta lo que ve el sensor
  ENDPROC

  PROC Soltar()
    IF bEnsayoSinPieza AND (NOT bAgarreReal) THEN
      WaitTime 0.2;
      RETURN;
    ENDIF
    SetDO doGarraTubos,0;
    EsperarDI diGarraAcoplada,0,3,"La garra no ha soltado la barra";
  ENDPROC

  ! Prueba con pieza real: coge, saca de la estanteria, devuelve y suelta
  PROC ProbarAgarre()
    bAgarreReal:=TRUE;
    CogerBarra pPickTuboApr,pPickTubo,pPickTuboSube,pPickTuboSale,tGarraTubo;
    DevolverBarra pPickTuboApr,pPickTubo,pPickTuboSube,pPickTuboSale,tGarraTubo,"tubo";
    CogerBarra pPickVarillaApr,pPickVarilla,pPickVarillaSube,pPickVarillaSale,tGarraVarilla;
    DevolverBarra pPickVarillaApr,pPickVarilla,pPickVarillaSube,pPickVarillaSale,tGarraVarilla,"varilla";
    bAgarreReal:=FALSE;
    IrHome;
  ENDPROC

  PROC DevolverBarra(robtarget pApr,robtarget p,robtarget pSube,robtarget pSale,PERS tooldata t,string n)
    MoveL pSale,vCarga,fine,t;
    WaitTime 1;
    MoveL pSube,vCarga,z5,t;
    MoveL p,vFina,fine,t;
    Soltar;
    SetDO doSensorTubos,0;
    ErrWrite\I,"AGARRE correcto: "+n,"diGarraAcoplada paso a 1 al coger y a 0 al soltar";
    MoveL pApr,vCarga,z20,t;
  ENDPROC

  ! ---------- Cinta y AGV ----------
  PROC EnviarBandeja()
    ! La cinta ya va en marcha (DejarBarra 8) mientras el robot vuelve a Home
    estadoCintaTubos:=1;
    IrHome;
    EsperarDI sensorBandejaTubosFin,1,30,"La bandeja no llega al final de la cinta";
    SetDO doCintaTubosMarcha,0;
    estadoCintaTubos:=2;
    ! Sin AGV en posicion no se autoriza la carga
    WaitDI sensorAGVTubos,1;
    estadoAGVTubos:=2;
    PulseDO\PLength:=0.2,doAutorizarCargaAGVTubos;
    EsperarDI sensorBandejaTubosFin,0,10,"La bandeja no se ha cargado en el AGV";
    nBandejasTubos:=nBandejasTubos+1;
    bBandejaTubosLista:=FALSE;
    estadoCintaTubos:=0;
    estadoAGVTubos:=1;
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
