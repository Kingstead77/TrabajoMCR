# Fase 9 — Integración

Estación: `proyectoAbastecimiento_F9_integracion.rsstn` (copia de la 8d), 458452 bytes, SHA-256 `F8B22F950501B4460F1E7D30940FAE14E3D81E4D6C3D06B3DFB06D8E47FE6B32`. Fecha: 29/12/2026.
Versión anterior: `proyectoAbastecimiento_F8d_trayectoria.rsstn`, sin modificar.

Los dos flujos trabajan a la vez y sin fin. Instrucciones de uso: `README.md` de la carpeta principal.

## Qué ha cambiado

**Programas**
- Los dos robots trabajan sin límite de bandejas (`nBandejasObjetivo` a 0) y sin guardar la traza de ejes.
- **Robot de tubos:** levanta cada barra 95 mm antes de separarla del rack (antes 60). Las barras atravesaban las puntas de los ganchos; las comprobaciones anteriores no lo vieron porque dejaban fuera la zona de recogida.
- **Robot de montaje:** el reposabrazos sale con una ligera inclinación y ya no roza el tope de su soporte (rozaba 1,8 mm).

**Paradas a mitad de ciclo**
- **AGV en viaje:** al volver a arrancar, el AGV terminaba en vacío el viaje interrumpido y atravesaba la cinta. Ahora cada AGV se engancha a un soporte oculto (`portaAGVTubos`, `portaAGVMontaje`) solo durante el viaje, y se suelta al parar. Es el mismo método que en la cinta curva.
- **Bandeja pasando al AGV:** al volver a arrancar, la bandeja nueva salía sin llenar. Ahora el traspaso solo se mueve y se confirma si hay una bandeja en el extremo de la cinta (`LineSensor_3` y `LogicGate_5` en `CI_CintaTubos`; `LogicGate_7` en `CI_AGVTubos`).

**Bandeja de tubos:** se eleva 25 mm para pasar el travesaño final (antes 20) y ya no lo toca.

**Limpieza**
- Nombres: `CI_Sensores`, `CI_GarraTubos`, `CI_Ventosa` y `CI_GarraMontaje` (antes `SmartComponent_2` a `_5`).
- Eliminados, tras comprobar que no se usaban: `SmartComponent_1`, el `Sink` suelto de `CI_CintaTubos`, y el borrado manual de cajas (`Sink_2` y `diBorrarCaja`).
- La señal `doBorrarCaja` sigue en `VC_Montaje` porque los programas antiguos la necesitan.

## Pruebas

| Prueba | Resultado |
|---|---|
| Versión final, 370 s seguidos | 6 vueltas completas de montaje y 5 bandejas de tubos entregadas, sin errores |
| Posición de las piezas en todas las bandejas | Idéntica en todas |
| AGV: 5 viajes de tubos y 2 de montaje | Vuelven a su sitio exacto (0,0 mm) |
| Choques, con las mallas reales, cada 0,05 s | Ninguno. Solo contactos de apoyo, agarre y suelta |
| Parar con el AGV de tubos girando (66 s) y volver a arrancar | Correcto, sin viaje sobrante |
| Parar con el AGV de montaje en marcha (164 s) y volver a arrancar | Correcto, sin viaje sobrante |
| Parar con una bandeja en la curva y la bandeja de tubos en marcha (370 s) y volver a arrancar | Correcto |
| Parar durante el traspaso de la bandeja al AGV (62 s) y volver a arrancar | Correcto; probado antes de cambiar el movimiento de los AGV |
| Cerrar, reabrir y volver a ejecutar | Correcto: 210 s con 3 vueltas completas de cada flujo y una salida del AGV de montaje, sin choques |
| Posición de las 217 piezas fijas, comparada con la fase 8b | Sin cambios, salvo la postura del robot de tubos al guardar |

Antes de los últimos cambios de lógica hubo otras dos tomas largas: 626 s y 488 s, sin errores.

**Tiempos:** bandeja de tubos cada 62,8 s; vuelta de montaje cada 54,3 s; reposición de caja y bandeja a los 2 s.

## Limitaciones

- La bandeja de tubos queda hundida 2-3 mm en los rodillos. No se nota y no afecta a nada; ya era así.
- Los cojines de la pila se solapan 10 mm, como los cojines blandos comprimidos.
- El movimiento es cinemático: no hay gravedad ni choques físicos. Los choques se han buscado con un comprobador externo sobre la animación exportada.
- `mercedes_VITO` sigue en la estación, oculto. No interviene en nada.

## Importante: los controladores son compartidos

Todas las copias de la estación usan los mismos `VC_Tubos` y `VC_Montaje`. Antes de abrir otra versión, cargar sus programas:

| Estación | `VC_Montaje` | `VC_Tubos` |
|---|---|---|
| **F9** | `docs/Fase9_integracion/VC_Montaje.pgf` | `docs/Fase9_integracion/VC_Tubos.pgf` |
| F8d | `docs/Fase8d_trayectoria/VC_Montaje.pgf` | `docs/Fase5_robotTubos/VC_Tubos.pgf` |
| F8c, F8b, F4_cintas (fase 8) | `docs/Fase8_robotMontaje/VC_Montaje.pgf` | `docs/Fase5_robotTubos/VC_Tubos.pgf` |

## Archivos

- `VC_*.pgf`, `VC_*_Module1.mod`, `MPos*.mod`: programas cargados.
- `logica/`: conexiones y enlaces importados. `conexiones_finales.txt` tiene la lista completa de la versión final.
- `calculo/`: `gen10.py` y `gen11.py` generan los puntos; `med9.py` mide la toma; `agv.py` sigue a los AGV; `chg.py` busca choques.
- `resultados/`: medidas y choques de la toma larga y de los rearranques.
- Copias: `backups/20261229_fase9_integracion/`, `backups/VC_Montaje_BACKUP_2026-12-29_F9_integracion/` y `backups/VC_Tubos_BACKUP_2026-12-29_F9_integracion/`.
