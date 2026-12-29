# Fase 8b — Cinta curva a la salida de montaje

Estación: `proyectoAbastecimiento_F8b_curva.rsstn` (copia de la fase 8), SHA-256 `B4D6F1B6DCB185E8856798FF569A5911349FEC0936709032B6F7D18A6C02A20C`. Fecha: 28/12/2026.
Versión anterior, sin curva: `proyectoAbastecimiento_F4_cintas.rsstn`, sin modificar.

## Qué hace

1. La bandeja llena llega al sensor final de la cinta recta (x = 4200), como antes. En ese momento se piden las dos cosas: la caja (sale 2 s después, igual que antes) y el paso a la curva.
2. La curva toma la bandeja con sus cuatro piezas: la eleva 22 mm para librar el travesaño de la cinta recta, la avanza hasta la entrada, la gira 90° a la derecha y la lleva al final.
3. Al llegar al final desaparecen la bandeja y sus piezas.

Todo a 300 mm/s; unos 9,5 s desde el sensor. La vuelta completa sigue en 58 s: la curva no retrasa al robot. Entre que una bandeja sale de la curva y aparece la siguiente pasan unos 4 s.

## Geometría

La biblioteca de RobotStudio solo tiene transportadores rectos, así que la curva está modelada con `calculo/curva.py`: radio 1200 mm, ancho de bastidor 1070 mm (como la recta) y salida recta de 750 mm. Holgura mínima de la bandeja con el lateral: 47 mm (calculada).

- `modelosRobotStudio/cintaCurva_estructura.stl` y `cintaCurva_rodillos.stl`, en (4450; -2133,3; 0).
- `modelosRobotStudio/portabandejaCurva.stl`: placa oculta que mueve la curva. **No borrarla.**
- Las tres están marcadas como no detectables por sensores.

Para usar otra cinta curva basta con sustituir los dos primeros modelos y ajustar los movimientos si cambia el radio.

## Lógica

`CI_CintaCurva` (nuevo): entrada `diEntrada`, salida `doSalida`, propiedades `Object` (portabandejas) y `Child` (bandeja).

| Bloque | Valores |
|---|---|
| LinearMover2 | (130; 0; 22), 131,85 mm, 0,44 s |
| LinearMover2_2 | +X, 671 mm, 2,24 s |
| Rotator2 | centro (4450; -3333,3), -90°, 6,17 s |
| LinearMover2_3 | -Y, 195 mm, 0,65 s |
| Positioner | (3650; -2154,3; 200): puesto del portabandejas |

`CI_CintaMontaje`:

- Señales nuevas `doBandejaFinal` y `diBandejaFuera`; propiedad `Copy` (bandeja en curso).
- El borrado de bandeja y piezas ya no lo da el sensor final, sino `diBandejaFuera`.
- La cinta recta deja de empujar la bandeja cuando la toma la curva (`LogicSRLatch_5`, `LogicGate_6`).
- Quitadas: `LogicSRLatch → LinearMover`, `LineSensor → Sink`, `LineSensor → Queue` y `Queue_2`, `Sink → LogicSRLatch_2`.

El RAPID, las señales de los controladores y los puntos no han cambiado.

## Fallo encontrado y corregido

Al parar con la bandeja a mitad de curva y volver a arrancar, la vuelta siguiente se quedaba sin bandeja y el robot agotaba la espera. Causa más probable: el giro interrumpido seguía al arrancar, ya sobre la bandeja nueva. Ahora la curva mueve el portabandejas, no la bandeja; este vuelve a su puesto en cada arranque, y la salida solo cuenta si había una bandeja dentro.

## Pruebas

| Prueba | Resultado |
|---|---|
| 3 bandejas seguidas y salida del AGV con 3 cajas (218 s) | Correcto |
| Trayectoria medida: arco a velocidad constante, giro de 90° y mismo punto final en las tres | Correcto |
| Las piezas viajan con la bandeja y desaparecen con ella | Correcto |
| Parar en pleno giro y volver a arrancar | Fallaba; corregido y repetido |
| Guardar, cerrar, reabrir y 3 bandejas más | Correcto |
| Posición de las piezas fijas, comparada con la fase 8 | Sin cambios |

## Sin validar todavía

- Más de 3 bandejas seguidas con la curva.
- Choques de la bandeja en la curva con el detector de RobotStudio: solo está calculada la holgura.

## Archivos

`conexiones_*.xlsx` y `enlaces_*.xlsx`: lógica final. Vídeo: `docs/videos/fase8b_curva.mp4`.
