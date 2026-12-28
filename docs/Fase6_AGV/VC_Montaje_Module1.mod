MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de montaje (IRB1300)
  ! Fase 6: cajas reales y salida del AGV. Con bEnsayoSinPieza no coge las piezas de la bandeja (fase 8).

  ! ---------- Configuracion ----------
  PERS bool bEnsayoSinPieza:=TRUE;   ! TRUE: no coge plancha, cojin ni reposabrazos
  PERS bool bCajaReal:=TRUE;         ! TRUE: coge la caja y la deja en el AGV; FALSE: la borra con doBorrarCaja
  PERS bool bCambioReal:=FALSE;      ! FALSE: solo se acerca al cambiador (cambio real en la fase 7)
  PERS num nBandejasObjetivo:=4;     ! 0 = sin fin
  PERS bool bProbarAgarre:=FALSE;    ! TRUE: solo prueba ventosa y garra con piezas reales
  PERS bool bTraza:=TRUE;            ! registra los ejes en HOME

  ! ---------- Estado (fase F2) ----------
  PERS num nCojines:=0;              ! 0..4 cojines ya cogidos de la pila (recarga al 5)
  PERS num nCajasAGV:=0;             ! 0..3 cajas en el AGV
  PERS num nBandejasMontaje:=0;      ! KPI: bandejas completadas
  PERS num nCajasTotales:=0;         ! KPI: cajas depositadas
  PERS num herramientaMontaje:=0;    ! 0 = ventosa, 1 = garra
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
    nCojines:=0;
    nCajasAGV:=0;
    nBandejasMontaje:=0;
    nCajasTotales:=0;
    herramientaMontaje:=0;
    bBandejaMontajeLista:=FALSE;
    estadoCintaMontaje:=0;
    estadoAGVMontaje:=0;
    WaitTime 0.5; ! deja que los sensores se actualicen al arrancar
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
    MoveAbsJ jPlancha_Dep\NoEOffs,vCarga,z100,tVentosa;
    MoveJ pDepPlanchaApr,vCarga,z10,tVentosa;
    MoveL pDepPlancha,vFina,fine,tVentosa;
    SoltarVentosa;
    SetDO doSensorVentosa,0;
    MoveL pDepPlanchaApr,vCarga,z20,tVentosa;
  ENDPROC

  PROC PonerCojin()
    VAR robtarget p;
    ! La pila baja 50 mm por cojin. En el ensayo la pila no baja.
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
    SetDO doSensorVentosa,0;
    MoveL pDepCojinApr,vCarga,z20,tVentosa;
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
    MoveAbsJ jRep_DepA\NoEOffs,vCarga,z100,tGarraRep;
    MoveAbsJ jRep_DepB\NoEOffs,vCarga,z100,tGarraRep;
    IF i=1 THEN
      MoveJ pDepRep1Apr,vCarga,z10,tGarraRep;
      MoveL pDepRep1,vFina,fine,tGarraRep;
      SoltarGarra;
      MoveL pDepRep1Apr,vCarga,z20,tGarraRep;
    ELSE
      MoveJ pDepRep2Apr,vCarga,z10,tGarraRep;
      MoveL pDepRep2,vFina,fine,tGarraRep;
      SoltarGarra;
      ! La cinta arranca cuando la garra ya esta fuera de la bandeja
      MoveLDO pDepRep2Apr,vCarga,z20,tGarraRep,doCintaMontajeMarcha,1;
      estadoCintaMontaje:=1;
    ENDIF
  ENDPROC

  ! ---------- Cambio de herramienta ----------
  ! Fase 4: solo el recorrido. La logica de soltar y coger se hace en la fase 7.
  PROC CambiarAGarra()
    sPaso:="CambGarra";
    MoveAbsJ jDep_CambVent\NoEOffs,vVacio,z100,tool0;
    BajarACambiador pCambVentApr,pCambVent;
    BajarACambiador pCambGarraApr,pCambGarra;
    herramientaMontaje:=1;
  ENDPROC

  PROC CambiarAVentosa()
    sPaso:="CambVent";
    MoveAbsJ jDep_CambGarra\NoEOffs,vVacio,z100,tool0;
    BajarACambiador pCambGarraApr,pCambGarra;
    BajarACambiador pCambVentApr,pCambVent;
    herramientaMontaje:=0;
    IrHome;
  ENDPROC

  PROC BajarACambiador(robtarget pApr,robtarget p)
    MoveJ pApr,vVacio,fine,tool0;
    IF bCambioReal THEN
      MoveL p,vFina,fine,tool0;
      WaitTime 0.3;
      MoveL pApr,vFina,z5,tool0;
    ENDIF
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
    MoveAbsJ jCamb_Rep\NoEOffs,vVacio,z50,tGarraRep;
    MoveJ pReposaApr,vVacio,z10,tGarraRep;
    MoveL pReposa,vFina,fine,tGarraRep;
    AgarrarGarra;
    MoveL pReposaApr,vFina,fine,tGarraRep;
    WaitTime 1;
    MoveL pReposa,vFina,fine,tGarraRep;
    SoltarGarra;
    ErrWrite\I,"AGARRE correcto: reposabrazos","diGarraAcoplada paso a 1 al coger y a 0 al soltar";
    MoveL pReposaApr,vFina,z10,tGarraRep;
    MoveAbsJ jCamb_Rep\NoEOffs,vVacio,z50,tGarraRep;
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
    SetDO doSensorGarra,0;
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
