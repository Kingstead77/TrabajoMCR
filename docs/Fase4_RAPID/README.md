# Fase 4 — E/S y RAPID base

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `EF9DC8F03469E97FBDB1BE882928CF5F81E9546B363A1231974DB74C4B43105E`. Fecha: 28/12/2026. Vídeo: `docs/videos/fase4_ciclo_en_vacio.mp4`.

## Señales nuevas

| Controlador | Señal | Va a | Función |
|---|---|---|---|
| VC_Tubos | `doCintaTubosMarcha` | `CI_CintaTubos.diMarcha` | Arranca y para la cinta |
| VC_Tubos | `doAutorizarCargaAGVTubos` | `CI_CintaTubos.diRetirar` | Pulso: pasa la bandeja al AGV |
| VC_Montaje | `doCintaMontajeMarcha` | `CI_CintaMontaje.diMarcha` | Arranca (flanco) y para la cinta |
| VC_Montaje | `doCajaEnAGV` | `CI_CintaMontaje.diCajaRetirada` | Pulso: pide bandeja nueva |
| VC_Montaje | `doBorrarCaja` | `CI_CintaMontaje.diBorrarCaja` | Solo en ensayo: borra la caja |

## Ajustes (principio de cada `Module1`)

| Variable | Valor guardado | Efecto |
|---|---|---|
| `bEnsayoSinPieza` | TRUE | Recorre el ciclo sin activar herramientas |
| `nBandejasObjetivo` | 1 | Bandejas por ejecución; 0 = sin fin |
| `bProbarAgarre` | FALSE | TRUE: solo prueba las herramientas con piezas reales |
| `bCambioReal` (montaje) | FALSE | TRUE: baja al soporte de herramientas |
| `bTraza` | TRUE | Guarda los ejes cada 0,1 s en `HOME/traza_*.txt` |

## Movimientos

- Todas las posturas son de frente, con el codo arriba. Se eligió la secuencia con menos giro de ejes.
- Entre zonas, el robot recoge el brazo y pasa por puntos `j...` calculados para librar estanterías, pilas y cajas ya apiladas, con 20 mm de margen alrededor de la pieza.
- El giro más largo es de la bandeja de montaje al soporte de herramientas (255 grados del eje 1). Lo impone la distribución: están en lados opuestos y el eje no puede cruzar los 180 grados.

## Pruebas

| Prueba | Resultado |
|---|---|
| 2 bandejas de tubos + 3 de montaje + 3 cajas, sin tocar señales | Correcto, sin avisos |
| Muñeca siempre por delante del robot (registro real) | Mínimo 0,66 m |
| Choques en el recorrido real | Solo la garra superpuesta con el soporte (fase 7) |
| Coger, levantar y soltar: tubo, varilla, plancha, cojín, reposabrazos | Correcto; retorno a 1 y a 0 |
| Ciclo completo tras cerrar y reabrir | Correcto |

Los choques se calculan fuera de RobotStudio, con un modelo simplificado del brazo.

## Sin validar todavía

- Ciclo con piezas de principio a fin (fases 5 y 8).
- Salida y retorno de los AGV (fase 6).
- Cambio de herramienta (fase 7).

## Archivos

- `VC_*.pgf`, `VC_*_Module1.mod`, `MPos*.mod`: programas cargados.
- `EIO_F4_*_nuevas.cfg`, `conexiones_estacion_F4.xlsx`: señales y conexiones.
- `resultados/traza_*.txt`: ejes de la prueba larga.
- `calculo/`: planificador (rutas del entorno de cálculo, a adaptar).
