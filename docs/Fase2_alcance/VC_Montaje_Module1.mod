MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de montaje (IRB1300)
  ! Variables de la fase F2 recuperadas. main: Home y, si se pide, validacion de alcance.

  VAR jointtarget jHomeMontaje := [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  PERS bool bValidarAlcance := TRUE;

  PERS num nCojines := 0;          ! 0..4 indice del cojin en la pila (recarga al 5)
  PERS num nCajasAGV := 0;         ! 0..3 cajas depositadas en el AGV
  PERS num nBandejasMontaje := 0;  ! KPI: bandejas de montaje completadas
  PERS num nCajasTotales := 0;     ! KPI: cajas totales depositadas
  PERS num herramientaMontaje := 0; ! 0 = ventosa, 1 = garra
  PERS bool bBandejaMontajeLista := FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaMontaje := 0; ! 0 parada, 1 marcha, 2 conBandeja, 3 conCaja, 4 desplazando
  PERS num estadoAGVMontaje := 0;  ! 0 enPosicion, 1 cargando, 2 saliendo, 3 regresando

  PROC main()
    MoveAbsJ jHomeMontaje\NoEOffs, v1000, fine, tool0;
    IF bValidarAlcance ValidarAlcance;
  ENDPROC
ENDMODULE
