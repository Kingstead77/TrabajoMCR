# Fase 8 — Robot de montaje con piezas

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `4842DE6B1BD94B71F28D3BC4844634A8AB551BC9271913ABE2BBDC6624F094E4`. Fecha: 28/12/2026.

## Cómo funciona

1. Llega la bandeja. Con la ventosa, el robot pone la plancha y el cojín.
2. Cambia a la garra y pone los dos reposabrazos. Al salir del segundo arranca la cinta y vuelve a por la ventosa.
3. Las cuatro piezas viajan con la bandeja y se borran con ella al final de la cinta.
4. Llega la caja, la pasa al AGV y vuelve a empezar. Con 3 cajas sale el AGV.

Cada vuelta (bandeja y caja) dura unos 58 s.

**Suministro.** La plancha y el reposabrazos salen siempre en el mismo punto: al dejar uno en la bandeja aparece el siguiente. Los cojines se cogen de la pila de arriba abajo, 50 mm menos cada vez; al dejar el quinto aparecen otros cinco y la cuenta vuelve a empezar.

## Cambios en la estación

- `CI_CintaMontaje`: siete `Source` (`_3` plancha, `_4` reposabrazos, `_5` a `_9` cojines), dos `Attacher` y dos `Queue` (uno por herramienta), propiedades `Child` (ventosa) y `Child_2` (garra), entradas `diPlanchaColocada`, `diCojinColocado`, `diReposabrazosColocado`, `diReponerCojines`.
- `SmartComponent_5` (garra): propiedad `SensedPart`, como ya tenía la ventosa.
- `VC_Montaje`: cuatro salidas nuevas con esos nombres (`do...`). `bEnsayoSinPieza:=FALSE`, `nBandejasObjetivo:=6`.
- Ocultas por ser plantillas, no borrarlas: `cojin`, `cojin_4`, `cojin_6`, `cojin_7`, `cojin_8`, `planchaMadera_6`, `reposabrazos_1`. Con la simulación parada no se ve ningún cojín: es normal.
- Los puntos de trabajo no han cambiado.

## Pruebas

| Prueba | Resultado |
|---|---|
| 4 bandejas y 4 cajas | Correcto |
| 6 bandejas y 6 cajas tras cerrar y reabrir (351 s): pila agotada y repuesta, dos salidas del AGV | Correcto, sin errores |
| Parar con el cojín en el aire y volver a arrancar | Correcto, sin piezas sueltas |
| Parar con la bandeja llena y volver a arrancar | Correcto; llegó a la tercera bandeja, donde se detuvo a mano |
| Posición de las demás piezas, comparada con la fase 7 | Sin cambios |
| Choques con la traza de las 6 bandejas y las mallas reales | Uno, leve: ver limitaciones |

Reparto en la bandeja: 15 mm entre plancha y cojín, 66 mm entre cojín y reposabrazos, 49 mm entre reposabrazos.

Los choques se calculan fuera de RobotStudio, con un modelo simplificado del brazo; no incluyen el AGV en movimiento.

## Limitaciones

- Al levantar cada reposabrazos, roza hasta 1,8 mm el tope del soporte, que está algo inclinado. No se aprecia en pantalla. Corregirlo exige separar los seis reposabrazos del tope, porque el dedo de la garra solo tiene 1 mm libre hasta el siguiente.
- Los cojines miden 60 mm y la pila está hecha a pasos de 50 mm: en la pila se solapan 10 mm.
- Los dos robots no se han probado más de 6 bandejas de montaje y 2 de tubos seguidas (fase 9).

## Archivos

- `VC_Montaje.pgf`, `VC_Montaje_Module1.mod`, `MPosMontaje.mod`: programa cargado.
- `EIO_F8_Montaje_nuevas.cfg`, `conexiones_*.xlsx`, `enlaces_*.xlsx`: señales, conexiones y enlaces añadidos.
- `calculo/`: colocación de piezas (`f8a.py`), tope del soporte (`f8c.py`) y choques (`chk8.py`). Usan los módulos de `docs/Fase4_RAPID/calculo` y `docs/Fase7_cambioHerramienta/calculo`.
- `resultados/traza_Montaje.txt`: ejes de la prueba de 6 bandejas.
