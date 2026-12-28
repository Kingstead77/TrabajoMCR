MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de tubos (IRB1300)
  ! Fase 1: Home placeholder. Fase 2: variables y contadores.

  VAR jointtarget jHomeTubos := [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! --- Variables persistentes del robot de tubos (Fase 2) ---
  PERS num nTubosMetal := 0;       ! 0..4 tubos de metal colocados
  PERS num nVarillas := 0;         ! 0..2 varillas colocadas
  PERS num nPiezasBandeja := 0;    ! 0..7 piezas totales en la bandeja actual
  PERS num nBandejasTubos := 0;    ! KPI: bandejas de tubos completadas
  PERS bool bBandejaTubosLista := FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaTubos := 0;  ! 0 parada, 1 marcha, 2 fin
  PERS num estadoAGVTubos := 0;    ! 0 ausente, 1 en posicion, 2 cargando, 3 saliendo, 4 regresando

  PROC main()
    ! Ir a la posicion neutral (Home) en movimiento de ejes
    MoveAbsJ jHomeTubos\NoEOffs, v100, fine, tool0;
  ENDPROC
ENDMODULE
