# F3-F — E/S virtual de controladores y estación lógica

Fecha: 28/12/2026. Estado: **implementado y probado en la copia de trabajo**. El proyecto principal `proyectoAbastecimiento.rsstn` no se modificó.

## Archivos

- `../proyectoAbastecimiento_F_en_curso.rsstn`: copia de trabajo recuperada y guardada, 424323 bytes, actualizada tras limpieza, SHA-256 `4A7EFBDD266508EEE65081C0342D8F38E02C38751C2D02D90041FF0BFAEE4124`. Es el archivo versionado en la raíz del proyecto; no se duplica aquí.
- `EIO_VC_Tubos.cfg` y `EIO_VC_Montaje.cfg`: configuración EIO v8 cargada con RobotStudio → Controlador → Cargar parámetros. Los archivos de los controladores virtuales se guardaron también en `%TEMP%\opencode\rs_work\VC_backup_20261228` antes de modificarlos.
- `conexiones_estacion_F3F.xlsx`: libro nativo de Station Logic exportado/importado con las 14 conexiones.
- `VC_Tubos_Module1_F3F.mod` y `VC_Montaje_Module1_F3F.mod`: programas RAPID de prueba aplicados en los controladores virtuales. Sustituyen al `Module1` de tipo Home placeholder que solo contenía `MoveAbsJ` a Home y las variables persistentes F2.
- `evidencias/`: capturas tomadas durante la simulación.

## Mapa de E/S

### VC_Tubos

| Origen | Señal origen | Destino | Señal destino | Comprobación |
|---|---|---|---|---|
| VC_Tubos | `doGarraTubos` (DO) | SmartComponent_3 | `diAttach` | RAPID `SetDO` 0→1→0; en vivo `diAttach` pasó a 1 |
| VC_Tubos | `doSensorTubos` (DO) | SmartComponent_3 | `activo` | En vivo `activo` pasó a 1 |
| SmartComponent_3 | `doAttached` | VC_Tubos | `diGarraAcoplada` (DI) | Conectada; en las pruebas sin pieza sometida el retorno real fue 0 y el programa lo comprobó |
| SmartComponent_2 | `sensorBandejaTubos` | VC_Tubos | `sensorBandejaTubos` (DI) | Conectada; el valor estático observado en la tarjeta del controlador fue 1 |
| SmartComponent_2 | `sensorBandejaTubosFin` | VC_Tubos | `sensorBandejaTubosFin` (DI) | Conectada; valor observado 0 |
| SmartComponent_2 | `sensorAGVTubos` | VC_Tubos | `sensorAGVTubos` (DI) | Conectada; valor observado 1 |

### VC_Montaje

| Origen | Señal origen | Destino | Señal destino | Comprobación |
|---|---|---|---|---|
| VC_Montaje | `doVentosaMontaje` (DO) | SmartComponent_4 | `diAttach` | En vivo pasó a 1 durante la fase de ventosa y volvió a 0 al cambiar a garra |
| VC_Montaje | `doSensorVentosa` (DO) | SmartComponent_4 | `activo` | En vivo `activo` pasó a 1 |
| SmartComponent_4 | `doAttached` | VC_Montaje | `diVentosaAcoplada` (DI) | Conectada; retorno real 0 sin pieza en el haz |
| VC_Montaje | `doGarraMontaje` (DO) | SmartComponent_5 | `diAttach` | En vivo pasó a 0→1 mientras ventosa volvió a 0 |
| VC_Montaje | `doSensorGarra` (DO) | SmartComponent_5 | `activo` | En vivo `activo` pasó a 1 |
| SmartComponent_5 | `doAttached` | VC_Montaje | `diGarraAcoplada` (DI) | Conectada; retorno real 0 sin pieza en el haz |
| SmartComponent_2 | `sensorBandejaPiezas` | VC_Montaje | `sensorBandejaPiezas` (DI) | Conectada |
| SmartComponent_2 | `sensorCajaCarton` | VC_Montaje | `sensorCajaCarton` (DI) | Conectada |

## Pruebas realizadas

- RobotStudio cargó ambos EIO v8 sin los avisos de formato anteriores y los controladores se reiniciaron en caliente.
- El editor RAPID verificó y aplicó los dos módulos: `Comprobado: sin errores`.
- Simulación registró `Programa iniciado` en VC_Tubos y VC_Montaje y ambos programas finalizaron.
- Prueba en vivo con VC_Tubos: a tiempo de simulación 1,2 s, `SmartComponent_3.diAttach = 1` y `activo = 1` bajo `SetDO`.
- Prueba en vivo con VC_Montaje: a 2,6 s, `SmartComponent_4.diAttach = 1`, `SmartComponent_5.diAttach = 0`; a 8,1 s, `SmartComponent_4.diAttach = 0`, `SmartComponent_5.diAttach = 1`. Ambos `activo=1`.
- El PIM guardado contiene las 14 conexiones. La lectura de socio de RobotStudio falló temporalmente por bloqueo del archivo abierto; se verificó y copió la estación con RobotStudio cerrado.

## Limitaciones y restos de prueba

- Los canales de **retorno** `doAttached → di…Acoplada` están cableados, pero no se llevó una pieza real al haz durante esta prueba RAPID. La comprobación en alto de esos tres retornos corresponde a la aceptación específica con pieza; no se afirma aquí.
- El visionado de valores de las tarjetas de controlador en las capturas es limitado por el ancho; la evidencia principal son los bits de las tarjetas de los Smart Components bajo `SetDO`.
- La señal de estación `pruebaEstacion` fue eliminada el 28/12/2026; el PIM guardado ya no la contiene y conserva las 14 conexiones.
- Los programas RAPID son pruebas de E/S; no son el programa final de producción ni mueven piezas.
- RobotStudio 2026 registró cierres inesperados durante la sesión; los avances se recuperaron con autoguardado y se guardó la copia final. El proyecto principal permanece intacto.

## F4

Intentado en `proyectoAbastecimiento_F4_lab.rsstn`; no operativo. Solo sobrevive un `CI_CintaSpike` parcial con Source sin referencia v?lida. El intento y su punto de continuaci?n est?n en WORKFLOW. Las cintas existentes son nativas. El intento de configurar la ruta f?sica del compa?ero qued? pendiente: el men? obtenido mediante teclado sobre la instancia del ?rbol solo mostr? colisiones; debe repetirse con el contexto correcto sobre la cinta o su subparte.
