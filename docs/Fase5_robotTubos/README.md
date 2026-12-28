# Fase 5 — Robot de tubos con piezas

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `22B05E151B6BBE49D5C7959DC09A16A8C8BAFBE5A9B9CF977B080C8450DD67FE`. Fecha: 28/12/2026.

## Cómo funciona

1. Al iniciar la simulación, `CI_CintaTubos` pone un tubo y una varilla nuevos en su punto de recogida (`Source_2` y `Source_3`, copias de `TuboMetal` y `Varilla`).
2. El robot coge la pieza y la deja en su hueco de la bandeja: 5 tubos y 3 varillas.
3. Al soltarla, `VC_Tubos` da un pulso (`doTuboColocado` o `doVarillaColocada`). La bandeja se queda con la pieza que ve el sensor de la garra, la pieza se apunta en una lista (`Queue`) y aparece otra en la estantería.
4. Las piezas viajan con la bandeja y se borran con ella cuando pasa al AGV.

`TuboMetal` y `Varilla` están ocultos porque son las plantillas. No borrarlos.

## Cambios en la estación

- `CI_CintaTubos`: `Attacher`, `Queue`, `Source_2`, `Source_3`, propiedad `Child`, entradas `diTuboColocado` y `diVarillaColocada`.
- `SmartComponent_3` (garra): propiedad `SensedPart`, enlazada en la estación con `CI_CintaTubos.Child`.
- `VC_Tubos`: dos salidas nuevas y programa con `bEnsayoSinPieza:=FALSE`, `nBandejasObjetivo:=2`.

## Error encontrado y corregido

En la primera versión, la bandeja tomaba la pieza de `Source.Copy`. Esa propiedad se queda vacía al borrar las piezas de la bandeja anterior, así que en la segunda bandeja no salía el segundo tubo y la garra daba "Tiempo de espera agotado". Ahora la pieza la da el sensor de la garra.

## Pruebas

| Prueba | Resultado |
|---|---|
| 2 bandejas seguidas (16 piezas) | Correcto, sin errores |
| Lo mismo tras guardar, cerrar y reabrir | Correcto |
| Las 8 piezas viajan con la bandeja y desaparecen con ella | Visto en pantalla |
| Duración | 107 s las dos bandejas |
| Choques en el recorrido real, con la pieza en la garra | Ninguno |
| Muñeca siempre por delante del robot | Mínimo 0,68 m |

Los choques se calculan fuera de RobotStudio, con un modelo simplificado del brazo. La traza (`resultados/traza_Tubos.txt`) es la de la prueba tras reabrir.

## Sin validar todavía

- Más de dos bandejas seguidas.
- AGV en movimiento: la bandeja se borra al llegar, no se ve sobre el AGV (fase 6).

## Archivos

- `VC_Tubos.pgf`, `VC_Tubos_Module1.mod`, `MPosTubos.mod`: programa cargado (posiciones iguales a las de la fase 4).
- `EIO_F5_Tubos_nuevas.cfg`: señales. `conexiones_*.xlsx`, `enlaces_*.xlsx`: conexiones y enlaces añadidos.
- `calculo/delta_*.xlsx`: importaciones parciales de la corrección; no hacen falta para reconstruir.
