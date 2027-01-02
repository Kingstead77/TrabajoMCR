# AGVs de cajas y de tubos: componentes inteligentes, señales y RAPID


## Qué hace

Hay dos AGV, cada uno con su componente inteligente: `SC_AGV_Cajas` (este apartado y los siguientes) y
`SC_AGV_Tubos` (más abajo). Los dos tienen ida, vuelta y la salida `doOcupado`.

### AGV de cajas

El AGV `Flexley_Mover_AMRP603__01_2` está junto al robot de montaje `IRB1300A_7_140__01_2`.
El robot le pone cajas y, cuando hay 3, le manda un pulso para que se vaya a empaquetado.
Después otro pulso lo hace volver. El AGV avisa con `doOcupado` mientras se mueve.

- Posición inicial del AGV (mm): x 1324, y -3247, z 0, girado 180 grados.
- Ida: hacia -X, 300 mm/s durante 10 s (unos 3000 mm). Vuelta: el mismo recorrido al revés.
- No se prueba con el robot: no se pudo crear el controlador virtual (ver el final).

## Bibliotecas incluidas

`SC_AGV_Cajas.rslib` y `SC_AGV_Tubos.rslib`: se importan con *Inicio → Importar biblioteca → Biblioteca de usuario*.
Hay que elegir de nuevo el objeto del LinearMover (`Object`) si el AGV tiene otro nombre en la estación.

## Cómo está hecho el componente `SC_AGV_Cajas`

Señales del componente:

| Señal | Tipo | Para qué |
|---|---|---|
| `diGo` | DigitalInput | pulso: inicia la ida |
| `diVuelta` | DigitalInput | pulso: inicia la vuelta |
| `doOcupado` | DigitalOutput | 1 mientras el AGV se mueve |

Componentes subordinados:

| Componente | Propiedades |
|---|---|
| `LinearMover` | Object = AGV, Direction = -1000, 0, 0, Speed = 300, Reference = Global |
| `Timer` | StartTime = 10, Interval = 10, Repeat desmarcado, Active = 0 |
| `LogicSRLatch` | sin propiedades |
| `LinearMover_2` | Object = AGV, Direction = -1000, 0, 0, Speed = -300, Reference = Global |
| `Timer_2` | StartTime = 10, Interval = 10, Repeat desmarcado, Active = 0 |
| `LogicSRLatch_2` | sin propiedades |
| `LogicGate [OR]` | Operator = OR, Delay = 0 |

Conexiones de E/S dentro del componente:

| Origen | Destino |
|---|---|
| `SC_AGV_Cajas.diGo` | `LogicSRLatch.Set` |
| `Timer.Output` | `LogicSRLatch.Reset` |
| `LogicSRLatch.Output` | `LinearMover.Execute` |
| `LogicSRLatch.Output` | `Timer.Active` |
| `SC_AGV_Cajas.diGo` | `Timer.Reset` |
| `LogicSRLatch.InvOutput` | `Timer.Reset` |
| `SC_AGV_Cajas.diVuelta` | `LogicSRLatch_2.Set` |
| `Timer_2.Output` | `LogicSRLatch_2.Reset` |
| `LogicSRLatch_2.Output` | `LinearMover_2.Execute` |
| `LogicSRLatch_2.Output` | `Timer_2.Active` |
| `SC_AGV_Cajas.diVuelta` | `Timer_2.Reset` |
| `LogicSRLatch_2.InvOutput` | `Timer_2.Reset` |
| `LogicSRLatch.Output` | `LogicGate.InputA` |
| `LogicSRLatch_2.Output` | `LogicGate.InputB` |
| `LogicGate.Output` | `SC_AGV_Cajas.doOcupado` |

Cómo funciona: un pulso en `diGo` pone el latch a 1, el latch activa el LinearMover y el Timer,
y a los 10 s el Timer apaga el latch. La vuelta es igual, con velocidad negativa.
Probado con el Simulador de E/S: ida, vuelta y `doOcupado`. Los dos viajes seguidos se repiten bien.

## AGV de tubos: `SC_AGV_Tubos`

AGV `Flexley_Mover_AMRP603__01`, al final de la cinta de tubos.

- Posición inicial (mm): x 5316, y -321, z 0, sin giro.
- Ida en tres etapas: 5 s hacia +X (1500 mm), giro a la izquierda de 90 grados en 3 s y 8,3 s hacia +Y (unos 2500 mm).
- Vuelta: las mismas tres etapas al revés (8,3 s hacia -Y, giro a la derecha 3 s, 5 s hacia -X).
- Velocidad lineal 300 mm/s y giro 30 grados/s. Cada etapa dura lo que marca su Timer.

Señales del componente:

| Señal | Tipo | Para qué |
|---|---|---|
| `diGo` | DigitalInput | pulso: inicia la ida |
| `diVuelta` | DigitalInput | pulso: inicia la vuelta |
| `doOcupado` | DigitalOutput | 1 mientras el AGV se mueve |

Componentes subordinados (en la vuelta, la dirección va en positivo y la velocidad en negativo; un signo mal puesto
hace que el AGV se vaya en sentido contrario):

| Componente | Propiedades |
|---|---|
| `LinearMover` | Object = AGV, Direction = 1000, 0, 0, Speed = 300, Reference = Global |
| `Rotator` | Object = AGV, CenterPoint = 6816, -321, 0, Axis = 0, 0, 1000, Speed = 30, Reference = Global |
| `LinearMover_2` | Object = AGV, Direction = 0, 1000, 0, Speed = 300, Reference = Global |
| `Timer`, `Timer_2`, `Timer_3` | StartTime = Interval = 5, 3 y 8.3 (en ese orden), Repeat desmarcado, Active a 0 |
| `LogicSRLatch`, `_2`, `_3` | sin propiedades |
| `LinearMover_3` | Object = AGV, Direction = 0, 1000, 0, Speed = -300, Reference = Global |
| `Rotator_2` | Object = AGV, CenterPoint = 6816, -321, 0, Axis = 0, 0, 1000, Speed = -30, Reference = Global |
| `LinearMover_4` | Object = AGV, Direction = 1000, 0, 0, Speed = -300, Reference = Global |
| `Timer_4`, `Timer_5`, `Timer_6` | StartTime = Interval = 8.3, 3 y 5 (en ese orden), Repeat desmarcado, Active a 0 |
| `LogicSRLatch_4`, `_5`, `_6` | sin propiedades |
| `LogicGate` a `LogicGate_5` | Operator = OR |

El `CenterPoint` es el punto donde está el AGV después de avanzar los primeros 1500 mm. El AGV debe estar
encima de ese punto cuando gira, y por eso el orden de las etapas de la vuelta es importante.

Conexiones de E/S. Cada etapa tiene un latch, un timer y un mover:

| Etapa | Latch | Timer | Mover |
|---|---|---|---|
| Ida 1 | `LogicSRLatch` | `Timer` | `LinearMover` |
| Ida 2 | `LogicSRLatch_2` | `Timer_2` | `Rotator` |
| Ida 3 | `LogicSRLatch_3` | `Timer_3` | `LinearMover_2` |
| Vuelta 1 | `LogicSRLatch_4` | `Timer_4` | `LinearMover_3` |
| Vuelta 2 | `LogicSRLatch_5` | `Timer_5` | `Rotator_2` |
| Vuelta 3 | `LogicSRLatch_6` | `Timer_6` | `LinearMover_4` |

Para cada etapa (4 conexiones):

| Origen | Destino |
|---|---|
| `Latch.Output` | `Mover.Execute` |
| `Latch.Output` | `Timer.Active` |
| `Latch.InvOutput` | `Timer.Reset` |
| `diGo` (etapas de ida) o `diVuelta` (etapas de vuelta) | `Timer.Reset` |

Cadena entre etapas (12 conexiones):

| Origen | Destino |
|---|---|
| `diGo` | `LogicSRLatch.Set` |
| `Timer.Output` | `LogicSRLatch.Reset` y `LogicSRLatch_2.Set` |
| `Timer_2.Output` | `LogicSRLatch_2.Reset` y `LogicSRLatch_3.Set` |
| `Timer_3.Output` | `LogicSRLatch_3.Reset` |
| `diVuelta` | `LogicSRLatch_4.Set` |
| `Timer_4.Output` | `LogicSRLatch_4.Reset` y `LogicSRLatch_5.Set` |
| `Timer_5.Output` | `LogicSRLatch_5.Reset` y `LogicSRLatch_6.Set` |
| `Timer_6.Output` | `LogicSRLatch_6.Reset` |

Salida `doOcupado` (cadena de puertas OR, 11 conexiones):

| Origen | Destino |
|---|---|
| `LogicSRLatch.Output` | `LogicGate.InputA` |
| `LogicSRLatch_2.Output` | `LogicGate.InputB` |
| `LogicGate.Output` | `LogicGate_2.InputA` |
| `LogicSRLatch_3.Output` | `LogicGate_2.InputB` |
| `LogicGate_2.Output` | `LogicGate_3.InputA` |
| `LogicSRLatch_4.Output` | `LogicGate_3.InputB` |
| `LogicGate_3.Output` | `LogicGate_4.InputA` |
| `LogicSRLatch_5.Output` | `LogicGate_4.InputB` |
| `LogicGate_4.Output` | `LogicGate_5.InputA` |
| `LogicSRLatch_6.Output` | `LogicGate_5.InputB` |
| `LogicGate_5.Output` | `SC_AGV_Tubos.doOcupado` |

Probado con el Simulador de E/S: la ida y la vuelta se hacen bien, con `doOcupado` a 1 todo el recorrido.

Para conectarlo con el robot que lo carga, se crean en su controlador las señales `doAGVTubos_Go`,
`doAGVTubos_Vuelta` (Digital Output) y `diAGVTubos_Ocupado` (Digital Input), y se conectan igual que las del AGV
de cajas (a `diGo`, `diVuelta` y `doOcupado` de `SC_AGV_Tubos`). El RAPID es el mismo que el de abajo, cambiando
`Cajas` por `Tubos` en los nombres de las señales.

## Pendiente: conectar con el robot (AGV de cajas)

Hay que crear un controlador virtual para `IRB1300A_7_140__01_2`
(*Inicio → Controlador virtual → Desde diseño*). En la estación el asistente me dio el aviso
"esta combinación no se permite" con RobotWare 6.16.04, 7.3 y 8.1.3. Hay que probar otra versión de
RobotWare para OmniCore (el IRB 1300 se soporta en RobotWare 7 y cada variante exige una versión mínima).

Señales a crear en el controlador (*Controlador → Configuración → I/O System → Signal*, sin dispositivo):

| Nombre | Tipo |
|---|---|
| `doAGVCajas_Go` | Digital Output |
| `doAGVCajas_Vuelta` | Digital Output |
| `diAGVCajas_Ocupado` | Digital Input |

Reiniciar el controlador. Después, en *Simulación → Lógica de estación → Señales y conexiones*:

| Origen | Destino |
|---|---|
| controlador, `doAGVCajas_Go` | `SC_AGV_Cajas.diGo` |
| controlador, `doAGVCajas_Vuelta` | `SC_AGV_Cajas.diVuelta` |
| `SC_AGV_Cajas.doOcupado` | controlador, `diAGVCajas_Ocupado` |

## RAPID (sin probar)

```
MODULE AGV_Cajas
    PERS num nCajas := 0;

    ! Manda el AGV a empaquetado y espera a que llegue
    PROC AGVCajas_Ida()
        WaitDI diAGVCajas_Ocupado, 0;
        PulseDO \PLength:=0.5, doAGVCajas_Go;
        WaitTime 0.5;
        WaitDI diAGVCajas_Ocupado, 0;
    ENDPROC

    ! Lo hace volver y espera a que llegue
    PROC AGVCajas_Vuelta()
        WaitDI diAGVCajas_Ocupado, 0;
        PulseDO \PLength:=0.5, doAGVCajas_Vuelta;
        WaitTime 0.5;
        WaitDI diAGVCajas_Ocupado, 0;
    ENDPROC

    ! Prueba solo del AGV: ida, pausa y vuelta
    PROC PruebaAGV()
        AGVCajas_Ida;
        WaitTime 2;
        AGVCajas_Vuelta;
    ENDPROC

    ! Llamar después de dejar cada caja encima del AGV
    PROC CajaColocada()
        nCajas := nCajas + 1;
        IF nCajas >= 3 THEN
            AGVCajas_Ida;
            nCajas := 0;
            WaitTime 5;      ! tiempo de empaquetado (ajustar)
            AGVCajas_Vuelta;
        ENDIF
    ENDPROC
ENDMODULE
```

Antes de dejar una caja, el robot debe comprobar que el AGV está en su sitio:
`WaitDI diAGVCajas_Ocupado, 0;`

## Lo que falta

- Que las cajas y la bandeja viajen con el AGV: `Attacher` y `Detacher` (diapositivas 93 y 94 del Tema 7).
- Crear el controlador virtual y conectar las señales de los dos AGV con los robots.
- Ajustar los tiempos y las distancias cuando se sepa dónde está el empaquetado.
