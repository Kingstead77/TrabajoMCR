# Fase 2 — Alcance y posiciones de trabajo

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `544BFAB94E1405E2C2F94B26BDF604FA7AFC2C9C4CAB279F0D0ED7EE54BF9C21`. Fecha: 28/12/2026.

## Resultado

| Robot | Puntos | Error máximo | Margen mínimo de eje |
|---|---|---|---|
| Tubos | 22 de 22 | 0,002 mm | 24,8 grados (`pPickTuboApr`) |
| Montaje | 28 de 28 | 0,004 mm | 4,9 grados (`pDepPlancha`, eje 1) |

Medido con `CRobT` y `CJointT` en los controladores virtuales. Los datos completos están en `HOME/alcance_*.txt` de cada controlador.

## Slots de la bandeja de tubos

Distancia desde la pared interior más cercana al robot. Interior: 350 x 1100 mm.

| Slot | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Pieza | tubo | tubo | tubo | tubo | tubo | varilla | varilla | varilla |
| mm | 24 | 61,5 | 99 | 136,5 | 174 | 208 | 238,5 | 269 |

La pinza abre 80 mm y sus dedos miden 10. Con la barra centrada, un dedo pisaría las ya colocadas; por eso la barra va apoyada en el dedo del lado ocupado (`tGarraTubo`, `tGarraVarilla`).

## Bandeja de montaje (parada con centro en x=2,05 m)

| Pieza | Centro en mundo (mm) | Herramienta |
|---|---|---|
| Plancha | 2295, -2054 | `tVentosa` |
| Cojín | 1827,5, -2054 | `tVentosa` |
| Reposabrazos 1 | 2050, -2429 | `tGarraRep` |
| Reposabrazos 2 | 2050, -2340 | `tGarraRep` |

Caja: 650x650x250 mm, centro en x=2175. En el AGV se apilan tres; el robot llega a la tercera.

## Archivos

- `MPos*.mod`: herramientas y posiciones, para las fases 5 y 8.
- `MVal*.mod`: rutina de validación. No es del ciclo de producción.
- `VC_*_Module1.mod`: variables de F2, Home y llamada a la validación.
- `calculo/`: scripts de cinemática y choques que generan los módulos (rutas del entorno de cálculo, a adaptar).

## Límites de esta validación

- Los puntos están probados sin pieza cogida. Los recorridos entre puntos con pieza se prueban en las fases 5 y 8.
- Los choques se han calculado con los STL y un brazo simplificado, no con un conjunto de colisión de RobotStudio.
- Los puntos del cambiador suponen un adaptador de 40 mm que todavía no existe (fase 7).
- El sensor de las garras debe subir a z=128 mm antes de coger piezas a esta profundidad.
