# Fase 8c — Dedos de las garras que se abren y cierran

Estación: `proyectoAbastecimiento_F8c_dedos.rsstn` (copia de la fase 8b), SHA-256 `EE78E04569C17EDBE2EE43D4CE4AA6A848C9AF668B41F8664718D6BB33B3A2A7`. Fecha: 29/12/2026.
Versión anterior, con los dedos fijos: `proyectoAbastecimiento_F8b_curva.rsstn`, sin modificar.

## Qué hace

1. La garra baja abierta (80 mm).
2. El robot pide coger: `dedo1` cierra hasta la pieza en 0,25 s y solo entonces se engancha. El robot no se mueve hasta recibir la confirmación.
3. Al dejar: suelta la pieza, `dedo1` abre en 0,25 s y después el robot se retira.

| Garra | Pieza | Recorrido | Holgura medida |
|---|---|---|---|
| Tubos (`SmartComponent_3`) | Tubo | 53,7 mm | 0,1 mm |
| Tubos (`SmartComponent_3`) | Varilla | 60,5 mm | 0,1 mm |
| Montaje (`SmartComponent_5`) | Reposabrazos | 39,9 mm | 0,2 mm |

**Solo se mueve `dedo1`.** El programa apoya cada pieza en `dedo2` para no pisar las ya colocadas en la bandeja (fase 2), así que ese dedo ya está en contacto y hace de tope fijo. Cerrar los dos obligaría a centrar la pieza y a recalcular todos los puntos.

El RAPID, las señales de los controladores y los puntos no han cambiado.

## Lógica (igual en las dos garras)

- `diAttach` ya no engancha directamente: mueve el dedo, y al terminar se engancha.
- `doAttached` pasa a 1 al enganchar y a 0 cuando el dedo ha terminado de abrir.
- `Positioner` deja el dedo abierto al arrancar, al parar, al terminar de abrir y cada vez que se activa el sensor. Así una parada a medias no deja el dedo desplazado.
- `dedo1` está marcado como no detectable por sensores, porque cruza el haz que identifica la pieza.
- Los movimientos usan la garra como referencia (`Reference = Object`).

Solo en la de tubos: `LineSensor_7`, un haz vertical que corta los tubos pero no las varillas, más `Converter` y `Expression` = `(605-68*tubo)/10000` (metros), que fija el recorrido.

**Si cambia el tamaño de una pieza, hay que cambiar el recorrido:** `Expression` en la garra de tubos, `Distance` de `LinearMover2` y `LinearMover2_2` en la de montaje.

Quitadas en cada garra: `diAttach → puerta AND` y `LogicSRLatch → doAttached`.

## Tiempos

| | Antes | Ahora |
|---|---|---|
| Vuelta de montaje | 58 s | 59 s |
| Bandeja de tubos | 58,5 s | 62,5 s |

## Pruebas

| Prueba | Resultado |
|---|---|
| Antes de tocar nada: recorrido de `dedo1` contra todas las piezas, al coger y al dejar | Libre en todos los casos |
| 2 bandejas de tubos y 3 de montaje, con salida del AGV con 3 cajas (221 s) | Correcto, sin errores |
| 42 cierres y aperturas medidos: recorrido, holgura y vuelta a cero | Correcto |
| La garra está quieta mientras se mueve el dedo | Correcto |
| Parar con las dos garras cerradas y sujetando pieza, y volver a arrancar | Correcto, mismas medidas |
| Cerrar y reabrir el archivo guardado | 2 bandejas de tubos y 3 de montaje más (211 s): correcto |
| Posición de las demás piezas, comparada con la fase 8b | Sin cambios |

## Sin validar todavía

- Parar justo durante los 0,25 s en que se mueve el dedo.
- Más de 3 bandejas de montaje seguidas.

## Archivos

`conexiones_*.xlsx` y `enlaces_garraTubos.xlsx`: conexiones y enlaces añadidos.
