MODULE Module1
  ! Prueba F3-F de E/S virtual SC3 - VC_Tubos
  PROC main()
    TPWrite "F3F_TUBOS_INICIO";
    SetDO doSensorTubos, 1;
    SetDO doGarraTubos, 0;
    WaitTime 1.0;
    IF diGarraAcoplada = 0 THEN
      TPWrite "F3F_REPOSO_OK";
    ELSE
      TPWrite "F3F_ERROR_REPOSO";
    ENDIF
    SetDO doGarraTubos, 1;
    WaitTime 4.0;
    IF diGarraAcoplada = 0 THEN
      TPWrite "F3F_SIN_PIEZA_REAL_OK";
    ELSE
      TPWrite "F3F_PIEZA_DETECTADA";
    ENDIF
    SetDO doGarraTubos, 0;
    WaitTime 2.0;
    SetDO doSensorTubos, 0;
    WaitTime 2.0;
    SetDO doSensorTubos, 1;
    WaitTime 1.0;
    TPWrite "F3F_TUBOS_FIN";
  ENDPROC
ENDMODULE
