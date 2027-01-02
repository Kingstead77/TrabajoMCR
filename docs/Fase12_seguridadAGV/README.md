# Fase 12 — Parada de seguridad del AGV de montaje

Estación: `proyectoAbastecimiento_F12_seguridadAGV.rsstn` (copia de la 11), 1245935 bytes, SHA-256 `20DE2BECB077268BD4AA6C27782BB019D36A161E227EB97F6FAC22120EF63F3C`. Fecha: 02/01/2027.
Versión anterior: `proyectoAbastecimiento_F11_contador.rsstn`, sin modificar.

No cambian el RAPID, los controladores ni las trayectorias de los robots.

## Qué ha cambiado

- **Parada de seguridad:** el AGV de las cajas se detiene si hay algo a menos de 1 m en el sentido de la marcha y sigue cuando se despeja. Mientras espera aparece el aviso «AGV DETENIDO: PEATON EN LA RUTA».
- **Peatón:** cruza por el paso pintado cuando sale el AGV y vuelve cuando el AGV llega al final, así que se ve una parada en la ida y otra en la vuelta.
- **Recta más larga:** el AGV recorre 5 m en lugar de 3, pensando en unir la estación con la de empaquetado. El suelo pintado llega hasta el nuevo final.
- **Furgoneta:** sigue oculta, pero apartada a y = 1700 mm porque quedaba encima del carril nuevo.

## Cómo funciona

| Componente | Qué hace |
|---|---|
| `CI_SeguridadAGV` | Dos `PlaneSensor` de 1 × 1,2 m a 600 mm de altura, delante y detrás. Va unido al AGV y se mueve con él |
| `CI_AGVMontaje` | Mueve el AGV. `LinearMover` (ida) y `LinearMover_2` (vuelta) avanzan a 750 mm/s solo mientras no haya nadie en su sentido |
| `CI_Peaton` | Mueve a `deco_peaton`: 3 m en 6 s en cada sentido |

- Los movimientos anteriores (`LinearMover2`) hacen una distancia fija y no se pueden detener a mitad. Por eso se han sustituido.
- El final del recorrido y la llegada a casa los detectan `LineSensor` (x = −4310) y `LineSensor_2` (x = 1955).
- `LineSensor_3`, en el hueco del vallado, anula el sensor trasero al entrar en la célula. Sin eso detectaría la base del robot.
- Los sensores están a la altura de las rodillas porque más abajo el hueco entre las piernas dejaba avanzar al AGV a tirones.

**Ajustes:** velocidad en los dos `LinearMover`; espera al final (2,5 s) en `LinearMover2_9`; distancia de seguridad en `Axis1` de los `PlaneSensor`. Para alargar más la recta hay que mover `LineSensor` y rehacer el suelo (`calculo/modelos.py`).

## Pruebas

| Prueba | Resultado |
|---|---|
| Dos ciclos de unos 220 s con la salida automática | Para en la ida y en la vuelta, entrega las cajas y vuelve. El segundo, con los sensores definitivos: cajas 1-2-3-0-1, tubos 3, montaje 4 |
| Duración del viaje | Unos 20 s. El AGV está en su sitio unos 20 s antes de la siguiente caja: el robot no espera |
| Distancia peatón-AGV | 0,9 m mientras cruza. Mínimo 0,32 m, con el peatón ya fuera del carril y el AGV en marcha |
| Choques del AGV en el viaje | Ninguno |
| Parar durante la ida y en el extremo, y volver a arrancar | AGV y peatón vuelven a su sitio; el viaje siguiente es correcto |
| Cerrar y reabrir | Correcto. Después solo se ajustaron los dos sensores |
| Comparación con la fase 11 | Solo cambia lo descrito |

## A tener en cuenta

- Es una simulación de la función. No es una seguridad certificada.
- El sensor detecta cualquier objeto, no solo al peatón.
- Si se para con el peatón cruzando, al arrancar termina ese paso y a los 8 s vuelve a su sitio. El AGV no sale antes de los 2 min 40 s.
- Solo el AGV de montaje tiene esta parada. El de tubos no.

## Archivos

- `modelos/`: suelo y peatón.
- `logica/`: conexiones y enlaces añadidos, y lista completa final.
- `calculo/`: generador de los modelos, comparador de estaciones y medida de distancias.
