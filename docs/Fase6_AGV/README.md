# Fase 6 — AGV

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `C1A5D29219ABC18C31C35A46DCDCAF388B6D5028B07D3610872112D733CAE678`. Fecha: 28/12/2026.

## AGV de tubos (`CI_AGVTubos`)

1. Con la bandeja al final de la cinta y el AGV en su puesto, el robot autoriza la carga.
2. La cinta eleva la bandeja 20 mm (para librar el travesaño final), la pasa al AGV y la posa en la plataforma (z = 360 mm).
3. Con la bandeja ya en el AGV aparece la siguiente en la cinta.
4. El AGV avanza 0,8 m, gira 90° a la izquierda (radio 1 m) y sale 2,5 m. Se descarga y vuelve vacío por el mismo camino. Unos 15 s en total.

## AGV de montaje (`CI_AGVMontaje`)

1. El robot coge cada caja con la ventosa y la apila en el AGV, que se queda con ella.
2. Con 3 cajas y el robot en Home, `VC_Montaje` da el pulso `doAGVMontajeSalir`. El AGV sale 3 m en línea recta, se vacía y vuelve. Unos 9,5 s.
3. Si el AGV no ha vuelto, el robot espera (`diAGVMontajeListo`) antes de entrar en su zona.

## Cambios en la estación

- Componentes nuevos: `CI_AGVTubos`, `CI_AGVMontaje`.
- `CI_CintaTubos`: la bandeja la identifica un sensor a lo largo de la cinta (`LineSensor_2`, filtrado por `Etiqueta_1`), no `Source.Copy`. El traspaso sustituye al `Sink`, que queda sin uso. `Repeater` borra las 8 piezas de la bandeja descargada sin tocar las de la siguiente: **si cambia el número de piezas, cambiar su `Count`**.
- `sensorAGVTubos` de `VC_Tubos` y `diAGVPresente` de la cinta vienen ahora de `CI_AGVTubos.doEnPosicion` (sensor activo y AGV sin viaje en curso). El sensor por sí solo se activa antes de que el AGV termine de aparcar.
- `SmartComponent_4` (ventosa): propiedad `SensedPart`.
- `cajaCarton`, una lámina de 10 mm, está oculta: la sustituyen las cajas reales y se quedaba en el aire al salir el AGV.
- Posiciones `pAGV1..3`: 10 mm más bajas, para que las cajas apoyen en la plataforma.
- `VC_Montaje`: señales `doAGVMontajeSalir` y `diAGVMontajeListo`; `bCajaReal:=TRUE`, `nBandejasObjetivo:=4`. La bandeja de montaje sigue sin piezas (`bEnsayoSinPieza:=TRUE`).

## Problemas encontrados y corregidos

| Problema | Solución |
|---|---|
| El sensor de la cinta veía el travesaño final y desplazó la cinta 190 mm | Filtro por etiqueta; cinta devuelta a su posición original |
| La bandeja atravesaba el travesaño (sobresale 18 mm) | Elevación de 20 mm antes de pasarla |
| Al reabrir, el robot no sabía que el AGV estaba en su puesto (solo se transmiten cambios) | En cada arranque el AGV se marca ocupado, se recoloca y avisa |
| Tras parar en pleno giro, el viaje siguiente acababa fuera de sitio | Cada viaje termina recolocando el AGV en su puesto exacto; también al parar |

## Pruebas

| Prueba | Resultado |
|---|---|
| 2 bandejas de tubos y 4 cajas (una salida con 3), sin errores | Correcto |
| Lo mismo tras cerrar y reabrir la versión final | Correcto |
| Parar durante el traspaso, la carga y el giro, y volver a arrancar | Correcto |
| Posición de las 150 piezas anteriores comparada con la fase 5 | Sin cambios |
| Choques en el recorrido real | Tubos: ninguno. Montaje: solo la garra superpuesta con el soporte (fase 7) |

Los choques se calculan fuera de RobotStudio, con un modelo simplificado del brazo; no incluyen los AGV en movimiento.

## Sin validar todavía

- Más de una salida del AGV de montaje y más de dos del de tubos en la misma ejecución.
- Espera del robot con un AGV retrasado: programada, pero no se ha dado el caso.

## Archivos

- `VC_Montaje.pgf`, `VC_Montaje_Module1.mod`, `MPosMontaje.mod`: programa cargado. El de tubos es el de la fase 5.
- `EIO_F6_Montaje_nuevas.cfg`, `conexiones_*.xlsx`, `enlaces_*.xlsx`: señales, conexiones y enlaces.
- `resultados/traza_*.txt`: ejes de la prueba. `calculo/agv.stl`: geometría del AGV.
