MODULE Module1
  ! CELULA DE ABASTECIMIENTO - Robot de montaje (IRB1300)
  ! Fase 1: Home placeholder. Fase 2: variables y contadores.

  VAR jointtarget jHomeMontaje := [[0,0,0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

  ! --- Variables persistentes del robot de montaje (Fase 2) ---
  PERS num nCojines := 0;          ! 0..4 indice del cojin en la pila (recarga al 5)
  PERS num nCajasAGV := 0;         ! 0..3 cajas depositadas en el AGV
  PERS num nBandejasMontaje := 0;  ! KPI: bandejas de montaje completadas
  PERS num nCajasTotales := 0;     ! KPI: cajas totales depositadas
  PERS num herramientaMontaje := 0; ! 0 = ventosa, 1 = garra
  PERS bool bBandejaMontajeLista := FALSE; ! bandeja completa -> arrancar cinta
  PERS num estadoCintaMontaje := 0; ! 0 parada, 1 marcha, 2 conBandeja, 3 conCaja, 4 desplazando
  PERS num estadoAGVMontaje := 0;  ! 0 enPosicion, 1 cargando, 2 saliendo, 3 regresando

  PROC main()
    ! Ir a la posicion neutral (Home) en movimiento de ejes
    MoveAbsJ jHomeMontaje\NoEOffs, v100, fine, tool0;
  ENDPROC
ENDMODULE
