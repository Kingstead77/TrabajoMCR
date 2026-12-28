# Fase 1 — Cinta de tubos (`CI_CintaTubos`)

Estación: `proyectoAbastecimiento_F4_cintas.rsstn`, 427095 bytes, SHA-256 `F078399A520CB11CA746166C45A0C005355E89F6C4F70ADC7254BF93B3665EDB`. Fecha: 28/12/2026.

## Señales

| Señal | Tipo | Función | Origen actual |
|---|---|---|---|
| `diMarcha` | DI | 1 = avanza, 0 = para | Manual; en la fase 4, `doCintaTubosMarcha` de VC_Tubos |
| `diBandejaFin` | DI | Para la cinta al llegar | `SmartComponent_2.sensorBandejaTubosFin` |
| `diAGVPresente` | DI | Autoriza la retirada | `SmartComponent_2.sensorAGVTubos` |
| `diRetirar` | DI, pulso | Pide retirar la bandeja | Manual; en las fases 4 y 6, robot y AGV |
| `doEnMarcha` | DO | Cinta moviéndose | Lógica interna |

## Lógica

- Movimiento = `diMarcha` AND NOT `diBandejaFin` -> LinearMover (+X, 300 mm/s).
- Retirada = `diRetirar` AND `diAGVPresente` AND `diBandejaFin` -> Sink.
- Bandeja nueva = inicio de simulación o fin de la retirada -> Source (copia temporal de `bandejaTubos`, oculta).

## Pruebas

| Prueba | Resultado | Evidencia |
|---|---|---|
| Aparece en carga y espera con `diMarcha=0` | Correcto | 02 |
| Avanza y para sola en el sensor final | Correcto, 6 recorridos | 01 |
| Sensores con bandeja al final | carga 0, fin 1, AGV 1 | 04 |
| Parada a mitad (3 s inmóvil) y reanudación | Correcto | 03 |
| Retirar sin AGV | Ignorado | 05 |
| Retirar con AGV: desaparece y sale otra | Correcto | 06 |
| Cerrar, reabrir y repetir dos ciclos | Correcto | - |

## Sin validar todavía

- Mando desde RAPID.
- AGV ausente de verdad: en la prueba 05 la señal estaba a 0 por no haberse propagado, no porque el AGV se hubiera movido.
- Velocidad cronometrada.
- La bandeja se retira con Sink; el traspaso físico al AGV corresponde a la fase 6.

## Cómo probarla

Simulación con el escenario `Prueba_Cintas` -> propiedades de `CI_CintaTubos` -> Reproducir -> `diMarcha`. Al parar en el final: `diMarcha` a 0 y `diRetirar`.

Los `.xlsx` son los libros importados. En `conexiones_CI_CintaTubos.xlsx`, la fila `diRetirar -> Sink` se sustituyó por las del enclavamiento de AGV.
