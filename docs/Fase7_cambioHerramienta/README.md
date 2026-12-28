# Fase 7 — Cambio de herramienta

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `28D89342A27AFBD3C19F9017870BCDD69F7A91EDB4280F2D1873524F2C7D829D`. Fecha: 28/12/2026.

## Cómo funciona

1. El robot entra por arriba con la ventosa puesta, la apoya en su horquilla, la suelta y retira la brida 120 mm en horizontal.
2. Pasa al otro puesto, entra en horizontal, coge la garra y sale por arriba. Para volver, al revés.
3. Cada paso espera la confirmación de la estación (`diVentosaMontada`, `diGarraMontada`). Si no llega en 3 s, o si la brida no está libre, el robot se para y lo escribe en el registro.

Cada cambio dura unos 6 s, con la aproximación incluida. La herramienta se mueve entera, con su sensor y su lógica de agarre.

## Cambios en la estación

- `CI_CambioHerramienta` (nuevo): monta y desmonta las dos herramientas en la brida del robot de montaje. En cada arranque deja la ventosa puesta y la garra en su horquilla.
- `SmartComponent_4` (ventosa): lleva un plato de 27,5 mm entre la brida y la ventosa (`platoVentosa`), sin el cual el cuerpo de la ventosa atravesaba la horquilla. La ventosa y su sensor están 27,5 mm más lejos de la brida. Se ha quitado la unión directa de `ventosa_4brazos` al robot.
- `SmartComponent_5` (garra): ya no está superpuesta a la ventosa; espera en el soporte (x=3297, y=-3659, z=945,5 mm, giro Y 90°).
- `VC_Montaje`: salidas `doMontarVentosa`, `doDesmontarVentosa`, `doMontarGarra`, `doDesmontarGarra`; entradas `diVentosaMontada`, `diGarraMontada`. `tVentosa` pasa de z=120,5 a z=148. Los puntos de trabajo no cambian.
- No hace falta el adaptador de 40 mm ni los portaherramientas que preveía el plan D2.

## Pruebas

| Prueba | Resultado |
|---|---|
| Ensayo previo con una pieza desechable, en una copia | Correcto: sigue al robot, se queda quieta al soltarla y se vuelve a coger |
| Tres ciclos ventosa-garra-ventosa | Correcto; la garra queda a menos de 0,01 mm de su puesto |
| Ciclo completo: 4 bandejas, 4 cajas reales, una salida del AGV | Correcto, también tras cerrar y reabrir |
| Coger y soltar plancha, cojín y reposabrazos reales con cada herramienta montada | Correcto |
| Parar con la garra puesta y volver a arrancar | Correcto |
| Reiniciar `VC_Montaje` | Las referencias se conservan |
| Posición de las demás piezas, comparada con la fase 6 | Sin cambios |
| Choques en el recorrido real | Ninguno. El cálculo externo marcaba la muñeca junto al soporte; el detector de RobotStudio, con la geometría exacta, no da colisión en ninguno de los dos puestos |

El detector de RobotStudio se usó en un ciclo de cambio, mirando los dos puestos; no se dejó en la estación.

## Problemas encontrados y corregidos

| Problema | Solución |
|---|---|
| La ventosa aparecía en el origen del mundo al arrancar | El `Parent` del Attacher estaba mal puesto. Corregido; además, en cada arranque se desmonta antes de montar |
| El robot no recibía la confirmación de soltar | El `Child` del Detacher no se había guardado: tras elegir en una lista, el primer clic en Aplicar solo quita el foco |

## Limitaciones

- La holgura entre las herramientas apoyadas y el soporte es de 0,5 mm. Vale para la simulación; en una célula real haría falta un soporte con guía.
- La bandeja de montaje sigue sin piezas en el ciclo (`bEnsayoSinPieza:=TRUE`): es la fase 8.

## Archivos

- `VC_Montaje.pgf`, `VC_Montaje_Module1.mod`, `MPosMontaje.mod`: programa cargado. Para probar solo el cambio: `bProbarCambio:=TRUE` y `nCiclosCambio`.
- `EIO_F7_Montaje_nuevas.cfg`, `conexiones_*.xlsx`: señales y conexiones.
- `calculo/`: geometría del plato, planificación (`p7a.py`, `p7b.py`), generador de puntos (`gen7.py`) y chequeo de choques (`chk7.py`). Usan los módulos de `docs/Fase4_RAPID/calculo`.
- `resultados/traza_Montaje.txt`: ejes del ciclo completo.
- `_to_delete/`: copia de ensayo, pieza desechable y programa de la prueba de agarre. Se puede borrar.
