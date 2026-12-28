# Fase 3 — Cinta de montaje (`CI_CintaMontaje`)

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, SHA-256 `B6A6812F12FD7886BE832C421F112E4ED4920466D227F843C17438CFB7DA0C8C`. Fecha: 28/12/2026.

## Señales

| Señal | Tipo | Función | Origen actual |
|---|---|---|---|
| `diMarcha` | DI | El flanco de subida arranca; 0 para | Manual; en la fase 4, `doCintaMontajeMarcha` |
| `diSensorBandeja` | DI | Para la cinta | `SmartComponent_2.sensorBandejaPiezas` (x=2598) |
| `diSensorCaja` | DI | Para la cinta | `SmartComponent_2.sensorCajaCarton` (x=2500) |
| `diCajaRetirada` | DI, pulso | La caja ya está en el AGV; pide otra bandeja | Manual; en la fase 4, VC_Montaje |
| `diBorrarCaja` | DI, pulso | Borra la caja. Solo para pruebas sin robot | Manual |
| `doEnMarcha` | DO | Cinta moviéndose | Lógica interna |

## Lógica

- Inicio de simulación -> sale una bandeja.
- La bandeja llega al final (sensor interno, x=4200) -> Sink -> 2 s -> sale una caja.
- `diCajaRetirada` con una caja en curso -> 2 s -> sale una bandeja. Sin caja se ignora.
- Velocidad: 300 mm/s en +X.

## Pruebas

| Prueba | Resultado | Evidencia |
|---|---|---|
| La bandeja avanza y para sola en su sensor | Correcto | 01 |
| Espera entre bandeja y caja | 4,0 s acumulados en 2 ciclos | 04 |
| La caja avanza y para sola en su sensor | Correcto | 02, 03 |
| Espera entre caja y bandeja | 4,0 s acumulados en 2 ciclos | 05 |
| Parada en marcha y reanudación | Correcto | - |
| `diCajaRetirada` sin caja | Fallaba (doble bandeja); corregido, se ignora | 06, 01 |
| Posición de parada tras reabrir | Bandeja 2150,0 (dos veces); caja 2176,0 | 07, 08 |
| Cinta de tubos después de los cambios | Correcto | - |

## Sin validar todavía

- Mando desde RAPID.
- Retirada real de la caja con la ventosa: en las pruebas se borra con `diBorrarCaja`.
- Bandeja con piezas: `LinearMover` y `Sink` solo actúan sobre la bandeja, así que habrá que unir las piezas a ella.

## Cómo probarla

Escenario `Prueba_Cintas` -> propiedades de `CI_CintaMontaje` -> Reproducir -> `diMarcha`. Al parar, `diMarcha` a 0 y a 1 para seguir. Con la caja parada: `diBorrarCaja`, `diCajaRetirada` y `diMarcha` a 0 y a 1.

Los `.xlsx` contienen la lógica final. En `parciales/` están los dos libros que se importaron después, ya incluidos en los finales.
