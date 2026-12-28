MODULE Module1
  ! Prueba F3-F de E/S virtuales SC4 y SC5 - VC_Montaje
  PROC main()
    TPWrite "F3F_MONTAJE_INICIO";
    SetDO doSensorVentosa, 1;
    SetDO doSensorGarra, 1;
    SetDO doVentosaMontaje, 0;
    SetDO doGarraMontaje, 0;
    WaitTime 1.0;
    TPWrite "F3F_MONTAJE_REPOSO";
    SetDO doVentosaMontaje, 1;
    WaitTime 4.0;
    IF diVentosaAcoplada = 0 THEN
      TPWrite "F3F_VENTOSA_SIN_PIEZA_OK";
    ELSE
      TPWrite "F3F_VENTOSA_PIEZA_DETECTADA";
    ENDIF
    SetDO doVentosaMontaje, 0;
    SetDO doGarraMontaje, 1;
    WaitTime 4.0;
    IF diGarraAcoplada = 0 THEN
      TPWrite "F3F_GARRA_SIN_PIEZA_OK";
    ELSE
      TPWrite "F3F_GARRA_PIEZA_DETECTADA";
    ENDIF
    SetDO doGarraMontaje, 0;
    WaitTime 2.0;
    SetDO doSensorVentosa, 0;
    SetDO doSensorGarra, 0;
    WaitTime 1.0;
    SetDO doSensorVentosa, 1;
    SetDO doSensorGarra, 1;
    WaitTime 1.0;
    TPWrite "F3F_MONTAJE_FIN";
  ENDPROC
ENDMODULE
