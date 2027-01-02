# Fase 13 — Simplificación del programa y trayectorias visibles

Estación: `proyectoAbastecimiento_F13_simplificada.rsstn` (copia de la 12), 1276434 bytes, SHA-256 `925CD699728F8504EDB8FD87D2DFE2172FE516ED7EF5E89B36ECCA8E98494E44`. Hecha el 02/01/2027.
Versión anterior: `proyectoAbastecimiento_F12_seguridadAGV.rsstn`, sin modificar.

**Objetivo:** un RAPID más corto y fácil de explicar, y trayectorias que se vean en «Trayectorias y puntos» y que sean las que ejecuta el robot.

| Paso | Estado |
|---|---|
| 1. Limpieza: pruebas, registro de ejes y variables sin uso | **Hecho** |
| 2. Lógica: unir rutinas casi iguales y simplificar esperas | **Hecho** |
| 3. Puntos: objetos de trabajo y menos puntos | **Hecho** |
| 4. Trayectorias visibles en la estación | **Hecho** |
| 5. Cierre: comentarios, choques y documentación | **Hecho** |

## Paso 1: limpieza

Líneas de programa, posiciones incluidas:

| Robot | Antes | Ahora |
|---|---|---|
| Tubos | 267 | 157 |
| Montaje | 510 | 330 |
| **Total** | **777** | **487** |

- **Eliminado:** las pruebas de agarre y de cambio de herramienta, el ensayo sin piezas, el límite de bandejas, el registro de ejes y las variables de estado que nadie leía.
- **Sin cambios:** movimientos, posiciones, señales y conexiones.

| Prueba | Resultado |
|---|---|
| Instrucciones de movimiento antes y después | Las mismas y en el mismo orden |
| Ciclo de 214 s grabado y comparado con la fase 12 | Mismo recorrido y mismos tiempos de ciclo. Tubos 3, montaje 4, cajas 1-2-3-0 |
| Choques | Ninguno nuevo |
| Parar con una caja en la ventosa y volver a arrancar | Correcto |
| Cerrar, reabrir y 63 s más | Correcto |

## Paso 2: lógica

| Robot | Original | Paso 1 | Paso 2 |
|---|---|---|---|
| Tubos | 267 | 157 | 148 |
| Montaje | 510 | 330 | 267 |
| **Total** | **777** | **487** | **415** |

- **`main` se lee como la secuencia del proceso:** coger y dejar plancha, cojín y reposabrazos, cambio de herramienta, caja al AGV. Cada pieza tiene su rutina de coger y su rutina de dejar.
- **Cambio de herramienta:** dos rutinas completas (`CambiarAGarra`, `CambiarAVentosa`) en lugar de seis.
- **Ventosa y garra:** una rutina para coger y otra para soltar. La de soltar une además la pieza a la bandeja o al AGV.
- **Esperas:** `WaitDI` directo. Solo los agarres y el cambio de herramienta tienen límite de 3 s; si se agota, el controlador se para con su propio mensaje de error.
- **Cajas en el AGV:** un solo punto con desplazamiento de 250 mm por caja, en lugar de tres.
- **Rearranque:** si se paró con el brazo estirado, recoge los ejes 2 y 3 antes de girar a Home. Antes iba directo y podía rozar el cambiador o las pilas.
- **Salida de la última varilla:** la garra sube 50 mm más y ahí arranca la cinta. Es el único cambio de recorrido del ciclo.

| Prueba | Resultado |
|---|---|
| 315 s grabados y comparados con el paso 1 | Mismo recorrido y tiempos de ciclo. Tubos 5, montaje 6, cajas 1-2-3-0-1-2, con una reposición de la pila de cojines |
| Choques | Ninguno nuevo (`resultados/choques_paso2.txt`) |
| Parar en mitad del ciclo y volver a arrancar | Correcto y sin roces |
| Parar junto al cambiador, cerrar, reabrir y volver a arrancar (59 s) | Correcto y sin roces |
| Rearranque calculado desde muchos puntos del ciclo | Montaje: toca algo en 2 de 339 (antes 109). Tubos: 20 de 366 (antes 55) |

Las paradas que siguen dando roce al rearrancar son con la garra metida en la estantería o la brida dentro del cambiador. El ciclo sigue igual después.

La toma larga es anterior al último ajuste (recoger el brazo solo si está estirado), que solo afecta al arranque.

## Paso 3: objetos de trabajo y puntos

Cada puesto tiene su objeto de trabajo y sus puntos se dan respecto a él, con coordenadas redondas. De 53 puntos se pasa a 37.

| Robot | Objeto de trabajo | Origen |
|---|---|---|
| Tubos | `wobjEstanteria` | Tubo de delante; X hacia el robot |
| Tubos | `wobjBandeja` | Primer hueco, sobre la cinta; Y avanza por los huecos |
| Montaje | `wobjBandeja` | Centro de la bandeja, sobre la cinta |
| Montaje | `wobjPlanchas`, `wobjCojines`, `wobjReposabrazos` | Primera pieza de cada pila |
| Montaje | `wobjAGV` | Centro de la plataforma |
| Montaje | `wobjCambiador` | Ventosa colgada |

- **Repeticiones:** los tubos (37,5 mm), las varillas (30,5 mm) y las cajas (250 mm) usan un solo punto y desplazan el objeto de trabajo con `oframe.trans`. El cojín usa `Offs`, 50 mm menos cada vez.
- **Nombres:** `pCogerXxx`, `pDejarXxx`; `Apr` es la aproximación y `jPasoXxx` un punto de paso.
- **Si se mueve un puesto:** basta con cambiar su objeto de trabajo.

## Paso 4: trayectorias visibles

En **Trayectorias y puntos** están los dos robots con sus objetos de trabajo, 37 puntos y las rutinas. Las trayectorias en amarillo son las que ejecuta el programa. Al seleccionar una se resalta.

- Cada rutina de coger termina encima del sitio donde se deja la pieza, para que el recorrido con la pieza se vea seguido. La de reposabrazos termina en el punto de paso, porque sirve para los dos.
- En tubos, varillas y cajas se dibuja la primera posición.
- **Después de cambiar el RAPID:** pestaña RAPID, **Sincronizar**, **Sincronizar con estación**, marcar todo.
- **No usar «Sincronizar con RAPID»:** la estación no guarda las llamadas con parámetro (`SoltarVentosa doPlanchaColocada`), las asignaciones ni los `IF`, y podrían perderse en el programa.

## Resultado final

| Robot | Original | Final |
|---|---|---|
| Tubos | 267 | 144 |
| Montaje | 510 | 289 |
| **Total** | **777** | **433** |

Son líneas con posiciones, comentarios y líneas en blanco. Sin comentarios ni blancos, 340. Los pasos 3 y 4 suben 18 líneas respecto al paso 2 por los objetos de trabajo y las cabeceras de cada grupo de puntos.

| Prueba | Resultado |
|---|---|
| Cada punto frente a su posición anterior, calculado | Diferencia máxima 0,04 mm |
| 305 s grabados y comparados con el paso 2 | Mismo recorrido y mismos tiempos de ciclo. Tubos 4, montaje 5, cajas 1-2-3-0-1-2, con una reposición de cojines |
| Posición de las piezas en 9 bandejas | Diferencia máxima 0,1 mm |
| Choques | Ninguno nuevo; solo piezas apoyadas (`resultados/choques_ciclo_final.txt`) |
| Parar en mitad del ciclo, cerrar, reabrir y volver a arrancar (54 s) | Correcto, sin roces y con las trayectorias conservadas |
| Comparación con la estación de la fase 12 | Sin cambios en conexiones ni objetos |

## Programas

En `rapid/`. Se cargan desde **RAPID**, **Programa**, **Cargar programa** (`VC_Montaje.pgf` y `VC_Tubos.pgf`); si pregunta por sincronizar con la estación, cancelar: ya está sincronizada.

Los controladores son comunes a todas las copias. Estos programas usan las mismas señales que los de la fase 9, así que deberían valer también para F9 a F12 (no probado). Los de la fase 9 siguen en `docs/Fase9_integracion/`.

- `calculo/limpiar.py`: generó los programas del paso 1. El paso 2 está escrito a mano.
- `calculo/generar.py`, `rutinas.py`: puntos y rutinas de los pasos 3 y 4, con la comprobación de posiciones.
- `calculo/comparar_tomas.py`, `piezas.py`, `chg.py`, `rearranque.py`: comparación de recorridos, piezas, choques y rearranques sobre tomas `.glb`.
