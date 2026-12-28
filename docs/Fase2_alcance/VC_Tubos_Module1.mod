MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de tubos (IRB1300)
  ! Variables de la fase F2 recuperadas. main: Home y, si se pide, validacion de alcance.

  VAR jointtarget jHomeTubos := [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
  PERS bool bValidarAlcance := TRUE;

  PERS num nTubosMetal := 0;       ! 0..4 tubos de metal colocados
  PERS num nVarillas := 0;         ! 0..2 varillas colocadas
  PERS num nPiezasBandeja := 0;    ! 0..7 piezas totales en la bandeja actual
  PERS num nBandejasTubos := 0;    ! KPI: bandejas de tubos completadas
  PERS bool bBandejaTubosLista := FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaTubos := 0;  ! 0 parada, 1 marcha, 2 fin
  PERS num estadoAGVTubos := 0;    ! 0 ausente, 1 en posicion, 2 cargando, 3 saliendo, 4 regresando

  PROC main()
    MoveAbsJ jHomeTubos\NoEOffs, v1000, fine, tool0;
    IF bValidarAlcance ValidarAlcance;
  ENDPROC
ENDMODULE
