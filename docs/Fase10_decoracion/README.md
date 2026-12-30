# Fase 10 — Decoración, contadores y balizas

Estación: `proyectoAbastecimiento_F10_decoracion.rsstn` (copia de la 9), 1513503 bytes, SHA-256 `CDB315A0ACB49F0B90FE945CB4A0EB23DBD7D4DD21CFC8C28B6B07419E7A09B7`. Fecha: 30/12/2026.
Versión anterior: `proyectoAbastecimiento_F9_integracion.rsstn`, sin modificar.

No cambian el RAPID, los controladores ni las trayectorias: las dos estaciones usan los mismos programas.

## Decoración

| Pieza | Qué es |
|---|---|
| `deco_suelo` | Suelo pintado: pasillos de los AGV, franjas de aviso y rótulos |
| `deco_vallado` | Valla con paso para cada AGV, puerta, barreras fotoeléctricas, setas y carteles |
| `deco_empaquetado` y `mercedes_VITO` | Palés con cajas, mesa y furgoneta (ya estaba en la estación, oculta) |
| `deco_estanteria` | Estantería donde el AGV entrega los tubos |
| `deco_control` | Armarios, panel de contadores y mesa con pantalla |
| `deco_expositor` | Mueble terminado |
| `deco_operario` | Operario, fuera del vallado |
| `deco_baliza_tubos` y `deco_baliza_montaje` | Postes de las balizas |

Es solo aspecto: las barreras y las setas no paran la simulación. El recuadro «SALIDA» reserva el sitio del futuro puesto de montaje.

## Balizas y contadores (`CI_PanelControl`)

| Baliza | Verde | Ámbar | Apagada |
|---|---|---|---|
| Tubos | Bandeja en su sitio, el robot la llena | Esperando bandeja | Simulación parada |
| Montaje | Cinta parada, el robot trabaja | Cinta en marcha | Simulación parada |

El panel cuenta las bandejas de tubos entregadas, las bandejas de montaje terminadas y las cajas que hay en el AGV. Los dos primeros empiezan de cero en cada arranque y llegan hasta 99. El de cajas vuelve a cero cuando el AGV regresa.

Solo lee señales que ya existían; no manda nada a los robots, las cintas ni los AGV:

| Señal | Entrada del panel |
|---|---|
| `CI_CintaTubos.doEntregada` | `diBandejaTubos` |
| `CI_CintaMontaje.doBandejaFinal` | `diBandejaMontaje` |
| `VC_Montaje.doCajaEnAGV` | `diCajaAGV` |
| `CI_AGVMontaje.doEnPosicion` | `diAGVListo` |
| `CI_Sensores.sensorBandejaTubos` | `diTubosTrabaja` |
| `CI_CintaMontaje.doEnMarcha` | `diCintaMontaje` |

Cada cifra es un tambor con los números del 0 al 9 que gira 36°. Los tambores se colocan a cero al arrancar y otra vez un segundo después, porque un giro cortado al parar continúa en el arranque siguiente.

## Pruebas

| Prueba | Resultado |
|---|---|
| 232 s seguidos | Mismos tiempos que la fase 9 (63 s y 54 s). Contadores: 3 bandejas de tubos, 4 de montaje, cajas 1-2-3-0-1 |
| Choques de robots, herramientas, AGV y piezas con la decoración | Ninguno. Lo demás que aparece en la lista ya salía en la fase 9: roces al coger y soltar |
| Parar y volver a arrancar | Contadores a cero y luces apagadas al parar |
| Cerrar, reabrir y 232 s más | Igual que la primera toma |
| Comparación con la fase 9 | Ninguna conexión quitada ni objeto anterior movido, salvo la furgoneta |

**Sin comprobar:** el paso de 9 a 10 en los contadores. Ocurre a los 9 min en montaje y a los 10 min y medio en tubos; la toma larga se interrumpió antes.

Corregido durante las pruebas: la verde de tubos y la ámbar de montaje podían quedarse encendidas al parar. Ahora las cuatro luces pasan por `LogicSRLatch`, que las apaga (`LogicGate_6` y `LogicGate_8`).

## A tener en cuenta

- El suelo tiene 3 mm de grosor y los AGV y los pedestales entran esos 3 mm en él. No se ve y no afecta a nada.
- Las piezas decorativas siguen siendo detectables por los sensores, pero ninguna cruza un haz.
- Si se cambian conexiones de `CI_PanelControl` con una bandeja en la cinta, una luz puede quedarse encendida. Se arregla pulsando `Active` en su `Highlighter` y dejando pasar una bandeja.

## Archivos

- `modelos/`: piezas en COLLADA, en mm y ya en su posición; se importan con Importar geometría.
- `calculo/modelos.py`: genera los modelos. `calculo/comparar_estaciones.py`: compara dos estaciones sin modificarlas.
- `logica/`: conexiones del panel y de la estación, en Excel y en texto.
- `resultados/`: medidas y choques de las pruebas.
