# F4: cintas nativas en movimiento

Fecha: 28/12/2026. Continúa `docs/F4_lab/README.md`. Todo se ha hecho desde la interfaz de RobotStudio, sin código.

**Archivo:** `proyectoAbastecimiento_F4_cinta.rsstn`, copia de `proyectoAbastecimiento_F4_lab.rsstn`. El original no se ha modificado.

## Qué hace

- **Cinta de tubos (`950_4000_h2`):** sale una bandeja al empezar y otra cada 5 s. Desaparecen al final.
- **Cinta de montaje (`950_4000_h2_3`):** sale una bandeja; cuando desaparece al final, a los 2 s sale una caja; cuando desaparece la caja, a los 2 s sale otra bandeja, y así sucesivamente.

Las dos son `Anclado` con velocidad de superficie lineal de 300 mm/s hacia +X.

## Cómo verlo

1. Abrir la estación. Si pregunta por la ubicación de los controladores y no se tienen, responder que no.
2. `Simulación → Configuración de simulación` y elegir el escenario **SoloCintas**.
3. `Reproducir`.

`SoloCintas` simula solo `CI_CintaSpike`, `CI_CintaMontaje` y `SmartComponent_2`. Con el escenario original, Reproducir queda desactivado si los controladores no están arrancados. Para simular con los robots hay que volver a elegir `(SimulationConfiguration)`.

## Moldes invisibles

`bandejaTubos` y `bandejaMotaje` están ocultas (clic derecho → `Visible`, o Ctrl+D). El Source las usa como molde y las copias salen visibles. Mientras estén ocultas, no hay ninguna bandeja en la cinta con la simulación parada.

`cajaCarton` sigue visible porque está sobre el AGV y no en la cinta. También hace de molde.

## `CI_CintaSpike` (cinta de tubos)

| Bloque | Valores |
|---|---|
| Source | `bandejaTubos`; Position 900, -257, 450; Orientation 0, 0, -90; Transient; Dynamic |
| SimulationEvents | lanza la primera bandeja |
| Timer | StartTime 0; Interval 5 s; Repeat |
| LineSensor | 4350, -650, 440 → 4350, 120, 440 |
| Sink | retira la bandeja |

- Enlace: `LineSensor.SensedPart → Sink.Object`
- Conexiones: `SimulationEvents.SimulationStarted → Source.Execute`, `Timer.Output → Source.Execute`, `LineSensor.SensorOut → Sink.Execute`

## `CI_CintaMontaje`

| Bloque | Valores |
|---|---|
| Source | `bandejaMotaje`; Position 950, -1979, 450; Orientation 0, 0, -90; Transient; Dynamic |
| Source_2 | `cajaCarton`; Position 950, -2180, 440; Orientation 0, 0, 0; Transient; Dynamic |
| LineSensor_2 (fin de bandeja) | 4300, -2540, 445 → 4300, -2500, 445 |
| LineSensor_3 (fin de caja) | 4370, -2540, 452 → 4370, -1770, 452 |
| LogicGate y LogicGate_2 | NOP, Delay 2 s |
| Sink_2 y Sink_3 | retiran bandeja y caja |
| SimulationEvents_2 | lanza la primera bandeja |

- Enlaces: `LineSensor_2.SensedPart → Sink_2.Object`, `LineSensor_3.SensedPart → Sink_3.Object`
- Conexiones:
  - `SimulationEvents_2.SimulationStarted → Source.Execute`
  - `LineSensor_2.SensorOut → Sink_2.Execute` y `→ LogicGate.InputA`
  - `LogicGate.Output → Source_2.Execute`
  - `LineSensor_3.SensorOut → Sink_3.Execute` y `→ LogicGate_2.InputA`
  - `LogicGate_2.Output → Source.Execute`

**Cómo distingue bandeja y caja:** por el ancho. La bandeja sobresale unos 50 mm más por el lado y el haz corto de `LineSensor_2` solo toca ese borde. La caja pasa de largo y la recoge `LineSensor_3`. Si se mueven los Source en Y, hay que revisar ese haz.

## Comprobado

- Las dos cintas a la vez durante unos 50 s, con la secuencia bandeja → caja → bandeja → caja → bandeja.
- Las copias salen visibles con el molde oculto, y al parar no quedan copias.
- Pausar y reanudar (probado solo en la cinta de tubos).
- Las conexiones y enlaces que tenía F4_lab siguen en la copia.

## Aviso sobre los sensores de F2

En la cinta de tubos, un haz a Z 435 no detectaba las bandejas en movimiento y a Z 440 sí. Los sensores de F2 están a Z 425, así que **es probable que no vean las piezas físicas**. No se ha probado.

## Pendiente de F4

- Parar y arrancar las cintas con los sensores y las órdenes del robot. Ahora no paran nunca.
- La caja debe recogerla el robot, no desaparecer al final. Lo de ahora es provisional.
- Cinta de tubos: la bandeja debe cargarse en el AGV, y solo si está en posición. El Sink y el Timer son provisionales.
- `cajaCarton` es una lámina de 10 mm, no una caja con volumen (ya avisado en WORKFLOW.md).
- Probar con los controladores (RobotWare 8.3.1) arrancados.
