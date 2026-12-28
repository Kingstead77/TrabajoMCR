# WORKFLOW.md — Plan de implementación de la célula automatizada de abastecimiento

> **Revisión 3 — 27/12/2026.** Se añade al principio el tablero de estado real de la estación. El resto del documento conserva el plan inicial y el registro histórico de avances; para saber qué existe y qué está verificado, rigen el tablero y el Registro de ejecución.
> **Revisión 2 — 27/12/2026.** Actualizada tras la nueva versión del Word (27/12 10:05) y las decisiones del usuario (un controlador por robot, herramientas propias de cada robot como Smart Components, secuencia y agarre de tubos/varillas, generación de bandejas/cajas y temporización de 2 s).
> **Fuentes:** `CÉLULA AUTOMATIZADA DE ABASTECIMIENTO.docx` (versión actual; sustituye a la anterior de 5 tipos de tubo y 11 piezas), `proyectoAbastecimiento.rsstn` + autosave/sesión abierta de RobotStudio 2026 (26.3.11844.1) y `Tema 7 MOD_CTRL_modelado_celulas_roboticas.pdf` (guía de configuración de RobotStudio; las diapositivas se rotulan internamente como TEMA 6).
> **Propósito:** pasar del **layout actual** (geometría y elementos colocados, sin lógica) a una **célula simulada y verificable** que cumpla el funcionamiento del Word actualizado.
> **Uso:** plan vivo. Las casillas se marcan a medida que se completan.


## 0. TABLERO DE ESTADO ACTUAL — leer primero

**Última verificación: 27/12/2026.** Este tablero resume exclusivamente lo comprobado en la estación. Una casilla marcada significa que el objeto existe y que se verificó su funcionamiento o su presencia en el PIM guardado; no significa que el flujo completo de la célula esté terminado.

### 0.1 Archivos y qué representa cada uno

| Archivo | Papel | Estado |
|---|---|---|
| `proyectoAbastecimiento.rsstn` | **Estación principal / entrega válida** | F1–F2 base y F3 tareas A, B, C y E. **D no está implementada** en este archivo. SHA-256 `D9FA1E570F205DC017ECD743645378AC5DB9F7C054DE54FF7C41DCCEFB1CA9E7`. |
| `proyectoAbastecimiento_D_en_curso.rsstn` | Copia de trabajo del intento D | Solo infraestructura parcial: dos marcos y un CI sin lógica. **No es una solución funcional de D.** SHA-256 `59478BC0E8FFE315CE9132CA37BFE60E07C4DB1522445757680DE82CD8165E7B`. |
| `WORKFLOW.md` | Plan vivo, estado y registro de pruebas | Este documento. |

> **Limitación conocida de la estación principal:** las dos herramientas del robot de montaje (`SmartComponent_4` con la ventosa y `SmartComponent_5` con `garra_2`) están montadas temporalmente en el mismo flange del robot 2. Es la disposición de ensayo que sirvió para validar C; ambas aparecen superpuestas y **no existe intercambio dinámico**.

### 0.2 Qué hay hecho en la estación principal

- [x] **RobotStudio 2026 y RobotWare OmniCore 8.3.1** operativos.
- [x] **Dos controladores virtuales:** `VC_Tubos` y `VC_Montaje`; se arrancaron sus motores y se ejecutó `Home` en ambos.
- [x] **Variables y contadores RAPID persistentes** configurados en los controladores.
- [x] **Sensores de barrera / estación lógica base:** `SmartComponent_2` con los cinco sensores y etiquetas verificados.
- [x] **Modelos y piezas disponibles:** seis tubos, seis varillas, seis reposabrazos, cinco cojines, caja de cartón, planchas, garras, ventosa, soporte y demás geometría de la célula.
- [x] **F3-A — Garra del robot de tubos:** `SmartComponent_3` (ID 7828) sobre robot 1 con `garra`, LineSensor, Attacher, Detacher y latch SR corregido. Validada dinámicamente con una varilla y con `TuboMetal_9`: con `diAttach=1` la pieza sigue al robot; con `diAttach=0` se libera y permanece inmóvil. El sensor no activa el latch cuando `diAttach=0`.
- [x] **F3-B — Ventosa del robot de montaje:** `SmartComponent_4` (ID 7847) con `ventosa_4brazos`, lógica SR corregida y enlace `LineSensor -> Attacher.Child -> Detacher.Child`. Ensayo con `cajaCarton`: el sensor detecta la caja, `diAttach=1` activa `doAttached=1` y `diAttach=0` lo desactiva. El usuario confirmó que la sujeción con ventosa funciona correctamente.
- [x] **F3-C — Garra del robot de montaje:** `SmartComponent_5` (ID 7864) con `garra_2`, LineSensor y lógica SR. Se normalizó la transform local de `garra_2` a identidad y el usuario validó el agarre/liberación con `reposabrazos_1`. En la estación principal figura en el flange mediante el Attachment 7873, en disposición de ensayo.
- [x] **F3-E — Cinco planchas de madera reales:** `planchaMadera_2` … `planchaMadera_6` (ID 5243, 7875, 7877, 7879, 7881), creadas con Duplicar → Lineal → Mundo. Misma orientación y separación de 22 mm a lo largo de la normal local RowZ. Guardadas y verificadas en el PIM. No incluye todavía regeneración dinámica.
- [ ] **F3-D — Intercambio de herramientas:** **NO operativo.** No hay que contar con él como hecho. La estación principal no contiene cambios de D; la copia `_D_en_curso` solo alcanza la infraestructura parcial descrita en 0.4.
- [x] **F3-F — E/S virtual del controlador:** implementada y probada en la copia `proyectoAbastecimiento_F_en_curso.rsstn` / `docs/F3F/`: 14 conexiones de estación, EIO virtuales en ambos controladores y programas RAPID de prueba ejecutados. Retornos `doAttached→di…Acoplada` cableados; falta llevar una pieza real al haz para comprobarlos en alto dentro de F3-G. El proyecto principal no se modificó.
- [ ] **F3-G — Pruebas de aceptación globales:** pendientes. Las pruebas A/B/C/E anteriores son validaciones parciales, no la aceptación final de F3.
- [ ] **Generación dinámica / reposición automática de piezas:** pendiente; las copias E son estáticas.

### 0.3 Detalle de las herramientas A/B/C

| CI | Robot / herramienta | Bloqueo de pieza | Prueba que lo respalda |
|---|---|---|---|
| `SmartComponent_3` ID 7828 | Robot de tubos; `garra` | `AND(diAttach, LineSensor_6.SensorOut) -> Set`; `NOT(diAttach) -> Reset`; latch -> Attacher y `doAttached` | Varilla y tubo siguen al robot con `diAttach=1`; al pasar a 0 quedan liberados y fijos. |
| `SmartComponent_4` ID 7847 | Robot de montaje; `ventosa_4brazos` | Sensor 7858 -> Attacher 7851/Detacher 7852; latch SR 7853 con AND 7854 y NOT 7855 | Caja detectada; `doAttached` responde a `diAttach`; el usuario confirmó funcionamiento de la ventosa. |
| `SmartComponent_5` ID 7864 | Robot de montaje; `garra_2` | Sensor 7865 -> Attacher 7867/Detacher 7868; latch 7869 con AND 7870 y NOT 7871 | `reposabrazos_1` agarrado y liberado; el usuario confirmó que funciona correctamente. |

> En los Attacher/Detacher, `Execute` y `Executed` son pulsos AutoReset: ver `(0)` después de ordenar es normal. La prueba válida es que la geometría siga físicamente al robot o quede fija al liberarla.

### 0.4 Qué hay realmente en la copia D_en_curso

- [x] `F_Apoyo_Garra`, ID 7883, creado con Modelado → Base de coordenadas. Pose original de `garra_2`: `RowT=[3.293,-3.662,0.946] m`.
- [x] `F_Apoyo_Ventosa`, ID 7885, creado con la misma herramienta nativa. Postura vertical centrada en el extremo derecho: `RowT=[3.328741,-3.1087,0.9950002] m`. Su encaje se comprobó geométricamente contra los STL; no se llegó a probar dinámicamente.
- [x] `CI_CambioHerramienta`, ID 7890, creado como CI nuevo con un Detacher (7891) y un Attacher (7892) añadidos desde la galería nativa.
- [ ] Attacher/Detacher configurados y conectados: **no**. El CI no tiene señales ni lógica.
- [ ] SetParent funcional: **no**. El CI de ensayo abandonado `CI_SetParent_EnsayoSinHijos` (ID 7887) y su hijo `SoltarVentosa` no deben usarse.
- [ ] Intercambio ventosa → garra, garra → ventosa, programa RAPID o ciclos de aceptación: **ninguno ejecutado**.

**Motivo del bloqueo:** las listas nativas de `SetParent.Child` y de Attacher/Detacher solo ofrecen objetos raíz; no permiten seleccionar las geometrías anidadas `ventosa_4brazos` (2526) ni `garra_2` (7829). Para D se propone el plan D2 de módulos raíz intercambiables, aún pendiente de autorización e inicio.

### 0.5 Registro rápido de decisiones

| Fecha | Hecho | Resultado |
|---|---|---|
| 27/12/2026 | Fase 1 y variables F2 | Controladores y variables persistentes creados. |
| 27/12/2026 | F2 sensores | `SmartComponent_2` verificado. |
| 27/12/2026 | F3-A | Garra de tubos validada dinámicamente. |
| 27/12/2026 | F3-B | Ventosa validada con caja; confirmación del usuario. |
| 27/12/2026 | F3-C | `garra_2` validada con reposabrazos; confirmación del usuario. |
| 27/12/2026 | F3-E | Cinco planchas guardadas en el proyecto principal. |
| 27/12/2026 | F3-D | Bloqueo por anidamiento; infraestructura parcial solo en copia. Plan D2 pendiente de autorización. |

---

## 1. Alcance

**Dentro del alcance:** la parte de *Abastecimiento* de la célula, ahora dividida en dos subcélulas independientes con un controlador cada una:

1. **Robot de tubos (`IRB1300A_7_140__01`) + cinta de tubos + AGV de tubos:** preparar la bandeja con **5 tubos de metal y 3 varillas** en el orden y con el agarre indicados, y entregarla al AGV.
2. **Robot de montaje (`IRB1300A_7_140__01_2`) + cinta de montaje + AGV de montaje + cambio de herramienta:** preparar la bandeja de montaje (plancha de madera, asiento y dos reposabrazos), depositar las cajas de cartón en el AGV y enviarlo a empaquetado cuando acumule 3 cajas.

**Fuera del alcance (se simulan solo como salida/evento):** mecanizado, prensado, soldadura, pintura y empaquetado final. El envío del AGV a empaquetado se representa con su salida de la célula.

**Suposición de trabajo:** el objetivo es la simulación en RobotStudio con Virtual Controllers, no la puesta en marcha en robot físico.

---

## 2. Cómo está pensada la célula (síntesis del Word actualizado)

### 2.1 Flujo general (nuevo esquema del Word)

- **Abastecimiento** alimenta a tres ramas: **Mecanizado**, **Montaje** y **Empaquetado**.
- **Mecanizado** y **Montaje** confluyen en **Prensado → Soldadura → Pintura → Empaquetado**.

La célula modelada cubre lo que sale de Abastecimiento hacia Mecanizado (tubos y varillas en bandeja), hacia Montaje (piezas en bandeja) y hacia Empaquetado (AGV con cajas de cartón).

### 2.2 Materiales y cantidades

**Tubos y varillas (una bandeja de tubos = 8 piezas):**

| Material | Cantidad por bandeja | Reglas confirmadas |
|---|---:|---|
| Tubo de metal | **5** | Se colocan **primero**. El primero va en la parte de la bandeja **más cercana al robot**. |
| Varilla | **3** | Se colocan **después** de los 5 tubos de metal. |

- El Word actualizado dice literalmente: *"Tubos y varillas. En concreto necesitamos 3 varillas y 5 tubos de metal."* La imagen del rack muestra las dos familias: fila superior **tubo de metal** (barra más gruesa) y fila inferior **varilla** (barra más fina).
- **Agarre:** la garra trabaja aproximadamente en el **punto medio** del tubo/varilla.
- *La versión anterior del Word (5 tipos de tubo, 11 piezas) queda sustituida.* La distribución exacta de las 8 piezas en la bandeja (coordenadas/orientaciones de cada slot) se concretará en un croquis en Fase 0 (D3b).

**Montaje (una bandeja de montaje = 4 piezas):**

| Material | Cantidad | Notas |
|---|---:|---|
| Plancha de madera (el Word la sigue llamando también "respaldo") | 1 | En la lista de materiales actualizada aparece como **plancha de madera**; el apartado de funcionamiento la llama respaldo. Es la misma pieza. |
| Asiento / cojín | 1 | Sale de una **pila de 5 asientos** con índice de profundidad. |
| Reposabrazos | 2 | Se cogen por el centro y se depositan en horizontal. |

**Embalaje:** el AGV de montaje acumula cajas de cartón; cuando hay **3 cajas**, el robot comunica al AGV que se vaya a empaquetado.

### 2.3 Robot de tubos (según Word actualizado + aclaraciones)

1. Parte de una posición neutral (**Home**) cerca de todo.
2. Espera a que `sensorBandejaTubos` detecte una bandeja. Entonces empieza a colocar.
3. Coloca **primero los 5 tubos de metal**, empezando por la posición de la bandeja más cercana al robot, y **después las 3 varillas**. Trabaja siempre con la garra en el **punto medio** de cada barra.
4. Al completar la bandeja (8 piezas), **activa la cinta transportadora**.
5. Al final de la cinta hay **dos sensores: uno para la bandeja y otro para el AGV**. Debe comprobarse que el AGV está en la posición correcta; si no, la cinta no puede activar la carga. Si el AGV está disponible, se carga la bandeja encima.
6. El AGV se aleja de la cinta con la bandeja **haciendo un giro a la izquierda**.
7. **Nueva bandeja de tubos:** aparecerá una nueva bandeja cuando la actual ya esté en el AGV y, por tanto, la cinta quede libre.

### 2.4 Robot de montaje (según Word actualizado + aclaraciones)

1. Parte de **Home**, posición neutral y central. Se asume **ventosa como herramienta por defecto** (el robot dispone de sus propias **ventosa y garra**; ver D2).
2. Dispone de **dos sensores** para detectar bandeja o caja de cartón, a alturas distintas porque la caja es más alta (se propone mantener dos sensores; ver D8). **El robot arranca y para la cinta según lo que detectan los sensores.**
3. **Rama bandeja (`sensorBandejaPiezas`):**
   - Con la ventosa coge la **plancha de madera (respaldo)**, que está siempre en la misma posición (rampa).
   - Coge el **asiento/cojín** de la pila de 5: por cada extracción el siguiente está más abajo; lleva un conteo del índice para saber cuánto bajar. Al agotar los 5 aparecen más y se reinicia el índice.
   - Acude al **cambio de herramienta (zona 1, izquierda)**: deja la ventosa y toma su **garra** para coger los reposabrazos.
   - Coge los **dos reposabrazos** (siempre en la misma posición, dos por el centro) y los deposita en horizontal en el hueco disponible de la bandeja.
   - Al colocar el último reposabrazos, **activa la cinta** y **simultáneamente** vuelve al cambio de herramienta para recuperar la ventosa.
4. **Generación y ciclo bandeja → caja → bandeja (aclarado):**
   - La bandeja de montaje **desaparece cuando llega al final de la cinta**.
   - **2 s después** de desaparecer la bandeja aparece una **caja de cartón nueva**.
   - La cinta transporta la caja hasta la zona de detección; el robot la detecta con el sensor de caja, **para la cinta**, la coge con la ventosa y la coloca en el AGV de montaje.
   - **Cuando la caja está colocada en el AGV**, el robot **vuelve a activar la cinta** y **2 s después aparece una nueva bandeja**, que avanza hasta el sensor de bandeja; el robot para la cinta y comienza el montaje.
   - *Interpretación confirmada a falta de matiz:* los 2 s son tiempo de simulación; "cuando la caja esté colocada" se entiende depositada en el AGV.
5. **Contabilidad de cajas:** por cada caja depositada en el AGV se incrementa un contador; cuando llega a **3**, el robot comunica al AGV que vaya a empaquetado.

> El Word resumen el orden de generación como *bandeja → caja de cartón → bandeja → caja de cartón…* y que la cinta permanece en marcha hasta detectar una caja. Las aclaraciones de 2.4 fijan **quién** la para/arranca (el robot según sensores) y **cuándo** aparece cada objeto.

### 2.5 Decisiones y aclaraciones del usuario (27/12/2026)

- **Controladores:** un controlador por robot (dos Virtual Controllers).
- **Herramientas:** se usan las presentes y las que usará cada robot (cada uno las suyas). Se han **duplicado las garras y colocado una en cada robot**. El robot de tubos **solo usa una garra**; el robot de montaje **usa garra y ventosa**. Conviene configurarlas como **Smart Components** (ver guía PDF).
- **Tubos/varillas:** primero los 5 tubos de metal (el primero en la parte de la bandeja más cercana al robot) y después las 3 varillas; garra en el punto medio del tubo.
- **Bandeja de tubos:** nueva bandeja cuando la actual ya está en el AGV y la cinta está libre.
- **Cinta de montaje:** la bandeja desaparece al final; caja nueva 2 s después; colocada la caja (en el AGV), el robot reactiva la cinta y 2 s después aparece una nueva bandeja; el robot para la cinta según sensores.

---

## 3. Estado actual verificado de la estación

> **Nota de estado (27/12):** el `.rsstn` en disco sigue siendo la versión del 17/12 (195 648 bytes, solo layout). La sesión abierta de RobotStudio (`proyectoAbastecimiento*`, con cambios sin guardar) ya muestra las herramientas actualizadas: **garras duplicadas con una acoplada a cada robot** y `ventosa_4brazos` **conectada al robot de montaje** (`IRB1300A_7_140__01_2`, mensaje de salida 10:16:30). Hay que **guardar la estación** antes de continuar; este plan toma esa sesión como punto de partida.

### 3.1 Inventario de lo que ya existe

| Elemento en la estación | Tipo real en el archivo | Posición aprox. (x, y, z m) · orientación | Observaciones |
|---|---|---|---|
| `IRB1300A_7_140__01` | MechanismInstance (6 ejes) | (1.998, 0.749, 0.346) · yaw ≈ 179.7° | **Robot de tubos** (junto al rack). Sobre `baseRobot`. Sin Home guardado. |
| `IRB1300A_7_140__01_2` | MechanismInstance (6 ejes) | (2.402, -3.252, 0.352) · yaw ≈ -89.8° | **Robot de montaje** (junto a pilas y cambiador). Sobre `baseRobot_2`. Sin Home guardado. |
| Garras (original + copia) | Herramientas acopladas | — | **Actualizado:** una garra en cada robot. La del robot de tubos es fija (solo usa esa). La del robot de montaje alterna con su ventosa en el cambiador. Aún **no** son Smart Components operativos (sin lógica de apertura/cierre ni Attach/Detach). |
| `ventosa_4brazos` | MechanismInstance (0 joints) | — | **Actualizado:** conectada al robot de montaje (`_01_2`) en la sesión abierta. Es su herramienta por defecto; falta configurarla como Smart Component y probar el intercambio con la garra. |
| `SmartComponent_1` | SmartComponentInstance | Origen | **Vacío** (`CodeBehind=''`, `IsSimable=false`): no hay lógica. Los Smart Components de herramientas/cintas están por crear. |
| `950_4000_h2` | ComponentInstance tipo Part | (0.294, -0.742, 0) · yaw 0° | Cinta de rodillos **estática** (zona robot de tubos). Nombre genérico. |
| `950_4000_h2_3` | ComponentInstance tipo Part | (0.289, -2.608, 0) · yaw 0° | Cinta de rodillos **estática** (zona robot de montaje). |
| `bandejaTubos` | Part | (2.085, -0.257, 0.412) · yaw ≈ -90° | Bandeja azul de tubos; ~0.40 × 1.15 × 0.025 m local. Fija, sin transporte. |
| `bandejaMotaje` *(sic; debería ser `bandejaMontaje`)* | Part | (2.509, -1.979, 0.415) · yaw ≈ -90° | Bandeja azul de montaje; ~0.75 × 1.10 × 0.025 m local. Fija, sin transporte. |
| `cajaCarton` | Part | (1.308, -3.262, 0.368) · yaw 0° | Única caja, colocada sobre el AGV de montaje. Bbox local ~0.65 × 0.65 × **0.01** m (parece plantilla fina; revisar geometría). |
| `Flexley_Mover_AMRP603__01` | Part | (5.316, -0.321, 0) · yaw 0° | **AGV de tubos** (extremo de cinta de tubos). Estático. |
| `Flexley_Mover_AMRP603__01_2` | Part | (1.324, -3.247, 0) · yaw 180° | **AGV de montaje** (junto al robot de montaje). Estático. |
| `rackTuberiasV2` | Part | (1.209, 1.275, 0.014) · yaw ≈ -45.7° | Rack naranja de tubos y varillas. |
| `barraRectaPatas`, `BarraRectaVarillas` | Part, Part | (1.226, 1.501, 0.911); (1.240, 1.544, 0.686) | Únicas barras de muestra en el rack. El Word actualizado necesita **5 tubos de metal + 3 varillas** por bandeja: faltan copias y stock. Revisar cuál es el modelo de "tubo de metal" y cuál el de "varilla". |
| `stackCojines_2` | Part | (2.363, -4.265, 0) | Estructura soporte de asientos (~0.55 × 0.50 × 0.94 m). |
| `cojin` | Part | (2.214, -4.111, 0.475) | Un único cojín visible (~0.43 × 0.40 × 0.06 m). No hay pila de 5. |
| `stackRespaldos_2` | Part | (1.698, -4.064, 0) · yaw 154° | Soporte para las planchas de madera / respaldos. |
| `planchaMadera_2` | Part | (1.694, -4.071, 0.532) | Plancha de madera (respaldo) sobre el soporte. Una unidad. |
| `stackReposabrazos_2` | Part | (3.103, -4.180, 0) · yaw ≈ -58.9° | Soporte de reposabrazos. |
| `reposabrazos_2`, `reposabrazos_3` | Part, Part | (3.023, -4.063, 0.569); (2.995, -4.005, 0.549) · yaw ≈ 120.5° | Dos barras/brazos visibles, inclinados sobre el soporte (~0.53 m). |
| `cambioHerramienta_2` | Part | (3.351, -3.379, 0) · yaw -90° | Soporte cambiador (~0.70 × 0.25 × 1.02 m), estático. Destinado a alojar la ventosa y la garra del robot de montaje (dos posiciones según la imagen del Word). |
| `Fence_2500`, `Fence_2500_2` | GraphicComponentGroup (Body 1/2) | (-0.043, -1.189, 0); (2.517, -1.198, 0) · yaw -90° | Vallados perimetrales decorativos, sin lógica. |
| `mercedes_VITO` | Part **oculta** (`GfxObject.Invisible=1`) | (1.748, 2.628, 0.271) | Resto oculto de librería; no pertenece a la célula. |

### 3.2 Lo que NO existe todavía

- **Controladores:** el archivo guardado no contiene ningún Virtual Controller real; solo el esqueleto `IRC5ControllerRoot` con tareas dummy y `tool0`/`wobj0`. Hay que crear **dos controladores**, uno por robot.
- **Programas y posiciones:** ningún path, target, Home, `tooldata` real de herramientas ni `wobjdata` de trabajo; sin módulos RAPID de usuario.
- **E/S:** ninguna señal de estación ni de controlador, ni configuración de E/S virtual, ni conexiones.
- **Sensores:** ninguno creado (`sensorBandejaTubos`, sensores de fin de cinta, `sensorBandejaPiezas`, sensor de caja).
- **Variables y contadores:** ninguno (ni de cojines, ni de cajas, ni de tubos/varillas, ni estados de herramienta, ni flags de handshake).
- **Cintas:** son geometría estática; no transportan, no arrancan/paran por señal, no generan objetos ni detectan piezas.
- **Generación de objetos:** no hay bloques `Source`/`Queue`/`LinearMover`/`Sink` ni plantillas instanciables; no existe la lógica de desaparición al final, retardo de 2 s ni alternancia.
- **Tubos y varillas:** solo hay 2 barras de muestra; faltan hasta 5 tubos de metal + 3 varillas.
- **Pila de asientos:** hay un solo cojín; faltan pila de 5, índice Z y recarga.
- **Herramientas:** hay garras (una por robot) y ventosa conectada al robot de montaje, pero **no** están configuradas como Smart Components ni tienen lógica de sujeción; el cambiador no intercambia nada.
- **AGVs:** son piezas estáticas; sin llegada, espera, transferencia de bandeja, giro a la izquierda, salida a empaquetado ni retorno.
- **Lógica de estación:** el único Smart Component está vacío; no hay autómatas, enclavamientos, contadores ni temporización.

### 3.3 Restricciones y riesgos detectados

1. **Bloqueante:** sin los dos Virtual Controllers no se puede ejecutar RAPID ni probar la lógica. Es lo primero (Fase 1).
2. **Alcance cinemático:** robots IRB 1300-7/1.40 (radio nominal 1.40 m). Distancias planas desde la base:
   - Robot de tubos: centro de bandeja ≈ 1.01 m (esquinas ≈ 0.94–1.38 m); rack ≈ 0.95 m al centro. Las esquinas lejanas de la bandeja están cerca del límite nominal; verificarlo con la herramienta y las barras (el punto de agarre es el centro de la barra, no un extremo).
   - Robot de montaje: cambiador ≈ 0.96 m; pilas ≈ 1.01–1.16 m; centro de bandeja de montaje ≈ 1.28 m, pero **sus esquinas lejanas están a ≈ 1.71–1.77 m**, fuera del alcance nominal. **Validar alcance cuanto antes** y, si hace falta, recolocar bandeja/pilas o replantear el layout.
3. **Dos controladores:** cada VC consume recursos (RAM/CPU) y tiene su propio juego de E/S; a cambio, cada robot tiene una única tarea (`T_ROB1`) y se evita la multitarea/opciones adicionales. La comunicación entre subcélulas, si existe, se hará por señales de estación.
4. **Configuración de Smart Components:** es la parte más artesanal (muchos bloques, señales y conexiones; los bloques se activan por flanco de subida). Seguir las recetas del PDF y probar cada componente aislado antes de integrarlo.
5. **Física pesada:** 8 piezas por bandeja de tubos más piezas de montaje, cajas y bandejas con física completa puede ser inestable o lento. La guía recomienda **Componentes Inteligentes + transporte cinemático + Attach/Detach**, no física libre para todo.
6. **Ambigüedades restantes:** distribución exacta de los 8 slots de la bandeja de tubos; rutas/retorno de AGVs; reposición de planchas/reposabrazos; alturas exactas de sensores; comportamiento si falta AGV. Se listan en la Fase 0 (4.2).
7. **Activos provisionales:** `cajaCarton` parece una lámina, hay nombres con erratas (`bandejaMotaje`, sufijos `_2`, `_3`), `mercedes_VITO` sobra y el `SmartComponent_1` está vacío. Limpiar y renombrar.
8. **Versión:** todo está en RobotStudio 26.3.11844.1. Mantener copias y commits frecuentes; los cambios de herramientas de hoy están sin guardar en disco.

### 3.4 Recursos disponibles

- **Guía de configuración:** `Tema 7 MOD_CTRL_modelado_celulas_roboticas.pdf` (142 diapositivas). Referencias clave para este plan:
  - **Componentes Inteligentes (CI):** diapositivas 83–87 (concepto, bloques, señales y conexiones).
  - **Herramientas como CI (ventosa):** diapositivas 88–101 — CI nuevo + geometría; `LineSensor` (que "corte" la pieza y no detecte herramienta/robot); `Attacher`, `Detacher`, `LogicRSLatch`, puerta `NOT`; señales `diAttach` (Digital Input) y `doAttached` (Digital Output); conexión de la salida digital del robot a la entrada del CI.
  - **Cintas como CI:** diapositivas 102–125 — plantilla invisible + `Source`, `Queue`, `LinearMover`, `PlaneSensor`, `NOT` para alimentación continua, `Sink` para hacer desaparecer al final, `Stopwatch`/`Comparer` para temporización, y aviso de que las señales se activan por flancos de subida. Incluye ejercicio de objeto que desaparece 3 s después de depositarse (aquí usaremos 2 s).
  - **Mecanismos / garra con dedos móviles:** diapositivas 128–133 — mecanismo de 3 eslabones, ejes prismáticos J1/J2, `JointMover` en el CI, entrada digital que dispara apertura/cierre, salida digital del robot.
  - **Variables RAPID en CI:** diapositivas 137–138 — `RapidVariable` para leer variables del controlador desde un CI (útil si la lógica de estación debe consultar contadores).
  - **Emulación de AGV:** diapositiva 141 — CI `agv_simple` con cadena de `LinearMover2`/`Rotator2` disparada por una entrada digital `run_AGV`.
- **STLs de piezas:** `modelos3D/` y `modelosRobotStudio/` (barras, brazos, cojín, patas, rejilla, respaldo, reposabrazos, etc.).
- **Bibliotecas `.rslib`:** `Belt Conveyor.rslib`, `cinta_cad.rslib`, `cinta_detalle.rslib`, `RampaTubos.rslib`, `TolvaAmarilla.rslib`, `VacuumGripper.rslib`, `cambioHerramienta.rslib`, `rackTuberias.rslib`, `garra_mecanismo_partes.rslib`, `stackCojines.rslib`, `stackReposabrazos.rslib`, `stackRespaldos.rslib`, entre otros. Material de apoyo; decidir cuáles se usan antes de duplicar.

---

## 4. Fase 0 — Decisiones de diseño (estado 27/12/2026)

### 4.1 Decisiones cerradas

| ID | Decisión | Consecuencia en el plan |
|---|---|---|
| **D1** | **Un controlador por robot** (dos Virtual Controllers independientes). | Dos soluciones RobotWare/VC, cada una con su robot y su tarea `T_ROB1`; sin necesidad de multitarea. El robot de tubos y su cinta/AGV forman una subcélula; el robot de montaje y su cinta/AGV, otra. |
| **D2** | **Herramientas existentes, cada robot las suyas.** Garras duplicadas, una por robot. Robot de tubos: **solo su garra**. Robot de montaje: **su garra y su ventosa**. Configurarlas como **Smart Components**. | El robot de tubos no cambia de herramienta. El de montaje empieza con ventosa, cambia a garra para reposabrazos y vuelve a ventosa; su cambiador aloja la que no use. Cada herramienta será un CI con su lógica de agarre (PDF 5.1/5.3). |
| **D3** | **Secuencia de tubos:** primero los **5 tubos de metal** (el primero en la parte de la bandeja más cercana al robot) y después las **3 varillas**. Agarre con garra en el **punto medio** (aprox.) de cada barra. | 8 piezas por bandeja; targets de agarre a media longitud; el orden de slots se recorre desde el más cercano al robot hacia el exterior para los tubos de metal. |
| **D4** | **Generación y cinta de montaje:** la bandeja de montaje desaparece al final de la cinta; **2 s después** aparece una caja; el robot la detecta, **para la cinta**, coge la caja y la pone en el AGV; colocada la caja, el robot **reactiva la cinta** y **2 s después** aparece nueva bandeja; el robot **para la cinta** cuando el sensor detecta bandeja. | La lógica de parada/marcha reside en RAPID del robot de montaje (salidas digitales) alimentada por los sensores; la cinta/generador es un CI con `Source`/`Queue`/`LinearMover`/`PlaneSensor`/`Sink`/temporización. |
| **D4b** | **Nueva bandeja de tubos** cuando la actual ya está en el AGV y la cinta queda libre. | El evento de transferencia exitosa al AGV dispara la aparición de una bandeja vacía en la zona de carga de la cinta de tubos. |

### 4.2 Decisiones pendientes de concretar

| ID | Pregunta | Propuesta inicial |
|---|---|---|
| D3b | Coordenadas y orientación exactas de los 8 slots de la bandeja de tubos (5 tubos de metal + 3 varillas) y de los puntos de pick en el rack. ¿Qué geometría/modelo es "tubo de metal" y cuál "varilla"? | Croquis acotado sobre la bandeja; usar los modelos existentes (`barraRecta...`) que correspondan por grosor/longitud; validar con captura en RobotStudio |
| D5 | Enclavamiento de fin de cinta de tubos si el AGV no está | La bandeja avanza hasta `sensorBandejaTubosFin`; solo se transfiere si `sensorAGVTubos` está activo; si no, espera |
| D6 | Rutas y retorno de AGVs: waypoints del "giro a la izquierda" del AGV de tubos; a dónde va y si vuelve el de montaje tras 3 cajas; tiempos | AGV tubos: espera→recibe bandeja→sale girando a la izquierda→regresa vacío. AGV montaje: sale con 3 cajas→regresa vacío. Parametrizar duraciones |
| D7 | Reposición de plancha de madera y reposabrazos (¿posición fija con reposición instantánea?) y comportamiento exacto de la pila de cojines al sexto | Plancha y reposabrazos: reposición automática en la misma posición. Cojines: 5 niveles con índice y recarga del sexto |
| D8 | Sensores de bandeja/caja: alturas y tipo exactos (`VolumeSensor`/`PlaneSensor`/`LineSensor`), y si el sensor de caja va antes o después del de bandeja | Dos sensores en la zona de detección de la cinta de montaje, a alturas distintas; validar que cada uno detecta solo su objeto |
| D9 | ¿Se usa física libre o CI cinemático? | CI cinemático (`Source`/`Queue`/`LinearMover`, `Attacher`/`Detacher`) como en la guía; física solo si aporta |
| D10 | Condición de fin / reset de la simulación y valor inicial de contadores | Bucle continuo hasta parada manual; reset documentado |
| D11 | ¿Se requiere animación de apertura/cierre de dedos o basta el efecto lógico de agarre? | Lógico obligatorio; opcional añadir `JointMover` a las garras (guía 5.3) |
| D12 | Momento exacto de las señales de 2 s y su relación con la transferencia al AGV | Contadas en tiempo de simulación: (1) desde que la bandeja desaparece en el `Sink` hasta que aparece la caja; (2) desde que la caja queda depositada en el AGV y el robot reactiva la cinta hasta que aparece la nueva bandeja |

**Entregable F0:** responder D3b y D5–D12 y dibujar el croquis de slots de la bandeja de tubos.

---

## 5. Mapa de fases

| Fase | Foco | Depende de | Hito verificable |
|---|---|---|---|
| **F0** | Decisiones y croquis de detalle | — | D3b y D5–D12 cerradas |
| **F1** | Dos Virtual Controllers, tareas RAPID y limpieza | F0 | Cada robot ejecuta `Home` en su VC |
| **F2** | E/S, variables y sensores (diseño + ubicación) | F1 | Catálogo de E/S; sensores detectan solo su objeto |
| **F3** | Objetos, herramientas como Smart Components y utillaje | F1, F2 | Pick/place con ventosa y garras; cambio ventosa↔garra en robot de montaje |
| **F4** | Cintas como CI y generación de objetos con retardos de 2 s | F1, F2, F3 | Bandejas/cajas generadas, transportadas, desaparecen y respetan los 2 s |
| **F5** | AGVs | F1, F2 (F4 para transferencia) | AGV tubos recibe bandeja y sale; AGV montaje sale con 3 cajas |
| **F6** | Robot de tubos (posiciones + RAPID) | F3, F4 | Bandeja con 5 tubos de metal + 3 varillas y arranque de cinta |
| **F7** | Robot de montaje (posiciones + RAPID) | F3, F4, F5 | Bandeja montada + cajas contadas + control de cinta por sensores |
| **F8** | Integración, simulación completa y tuning | F4–F7 | Ciclo continuo completo sin errores ni colisiones |

---

## 6. Fases detalladas

### Fase 1 — Dos controladores virtuales, tareas RAPID y limpieza de la estación

**Objetivo:** convertir el layout en dos estaciones ejecutables, una por robot.

**Tareas**
- [x] **Guardar** la sesión abierta con las garras duplicadas y la ventosa conectada; copia de seguridad en `%TEMP%\opencode\rs_work\proyectoAbastecimiento_20261227_102833_pre-fase1.rsstn` (la estación original se guardó en `proyectoAbastecimiento.rsstn`).
- [x] Crear la solución RobotWare con **Virtual Controller para el robot de tubos** (`VC_Tubos`) y otra con **Virtual Controller para el robot de montaje** (`VC_Montaje`). Se instaló **RobotWare para OmniCore 8.3.1** desde la galería de Complementos (no estaba instalado; sin él IRB 1300 no era seleccionable). Ambos VC en `C:\Users\mario\Documents\RobotStudio\Virtual Controllers\`.
- [x] En cada controlador, una única tarea de movimiento `T_ROB1`. Mecanismo `..._01` → `VC_Tubos/T_ROB1/ROB_1`; mecanismo `..._01_2` → `VC_Montaje/T_ROB1/ROB_1`. Las tareas reales sustituyen a las dummy en el árbol RAPID.
- [ ] Definir marcos de trabajo (`wobjdata`) por robot: estación, bandeja de tubos, bandeja de montaje, rack, pilas, cambiador, AGV de montaje. *(Pendiente; se abordará en F2/F3/F6.)*
- [x] Definir posiciones `Home` (MoveAbsJ) para ambos robots y guardarlas. **Placeholder validado:** `VAR jointtarget jHomeTubos := [[0,0,0,0,0,0],[9E9,…]]` y `jHomeMontaje` análogo, en sendos `Module1`; `main()` ejecuta `MoveAbsJ …\NoEOffs, v100, fine, tool0`. Ambos robots ejecutaron el programa y quedaron en ejes `[0,0,0,0,0,0]`. Las posiciones Home definitivas se ajustarán en F6/F7.
- [ ] Renombrar a nombres funcionales: `cintaTubos`, `cintaMontaje`, `bandejaMontaje` (corregir errata), `agvTubos`, `agvMontaje`, `robotTubos`, `robotMontaje`, `pilaCojines`, `pilaPlanchas`, `pilaReposabrazos`, `cambiadorHerramientas`; distinguir las dos garras (`garraTubos`, `garraMontaje`) y `ventosaMontaje`. *(Pendiente; tarea de limpieza no bloqueante. Ojo: en el `.rsstn` guardado solo aparece una `garra` además de `ventosa_4brazos`; revisar si la segunda garra está pendiente de guardar/crear.)*
- [ ] Eliminar restos (`mercedes_VITO`) y ordenar el árbol; reservar `SmartComponent_1` o eliminarlo. *(Pendiente; no bloqueante.)*
- [x] Guardar versión de trabajo `proyectoAbastecimiento.rsstn` (27/12/2026 11:05:27; 180 480 bytes), con ambos VCs y los módulos aplicados.

**Criterios de aceptación**
- Ambos Virtual Controllers arrancan sin errores y cada tarea RAPID es editable/sincronizable. **Cumplido:** ambos módulos se editaron, aplicaron y ejecutaron desde RobotStudio.
- Un módulo RAPID mínimo mueve cada robot a su `Home` en su simulación, sin errores. **Cumplido:** `main()` de `VC_Tubos/T_ROB1/Module1` y `VC_Montaje/T_ROB1/Module1` llevó los ejes de cada robot a `[0,0,0,0,0,0]`; se verificó en el PIM guardado. RobotStudio registró el aviso `50501 - Movimientos breves` (no es error de compilación ni de ejecución).
- Cada robot aparece vinculado a su propio controlador; posiciones de montaje restauradas y verificadas en el PIM: robot 1 en `(1.99836, 0.74919, 0.34590)` m, yaw `179.73°`; robot 2 en `(2.40213, -3.25245, 0.35179)` m, yaw `-89.764°`.

**Riesgo clave:** consumo de recursos de dos VCs simultáneos; si el PC va justo, simular las subcélulas por separado hasta la integración final.
**Observación técnica de F1:** `VC_Tubos` se creó con la variante `IRB 1300 7kg 1.40m Standard/IP67/Clean Room` y RobotStudio avisó de que el modelo era distinto al mecanismo de estación; se asignó manualmente y se actualizó la base (el robot se recolocó después a su pose original). `VC_Montaje` se creó con la variante `IRB 1300 7kg 1.40m Type A`, que parece corresponder al modelo de librería `IRB1300A_7_140__01_2`. **Pendiente de valorar:** recrear `VC_Tubos` con variante Type A para homogeneizar ambos controladores (no impidió crear tareas ni ejecutar `Home`).

---

### Fase 2 — Modelo de E/S, variables y sensores

**Objetivo:** definir y montar el "sistema nervioso" de cada subcélula antes de que dependan de él cintas, herramientas y robots.

**Tareas**
- [x] Cerrar el catálogo de señales y variables (base de la sección 7). Nombres definitivos acordados: `sensorBandejaTubos`, `sensorBandejaTubosFin`, `sensorAGVTubos`, `sensorBandejaPiezas`, `sensorCajaCarton`; salidas `doCintaTubosMarcha`, `doCintaMontajeMarcha`, `doVentosa`, `doGarraTubos`, `doGarraMontaje`, `doAutorizarCargaAGVTubos`, `doAGVTubosSalir`, `doAGVMontajeSalirEmpaquetado`; eventos `eventoBandejaEnAGV` y temporizaciones de 2 s. Catálogo definitivo en la sección 7 de este documento.
- [x] **Crear variables/contadores RAPID (persistentes) e inicializarlos en reposo**:
  - `VC_Tubos/T_ROB1/Module1` (aplicado y verificado: «Módulo editado», 11:20:25): `PERS num nTubosMetal:=0; PERS num nVarillas:=0; PERS num nPiezasBandeja:=0; PERS num nBandejasTubos:=0; PERS bool bBandejaTubosLista:=FALSE; PERS num estadoCintaTubos:=0; PERS num estadoAGVTubos:=0;`.
  - `VC_Montaje/T_ROB1/Module1` (aplicado y verificado: «Módulo editado», 11:22:27): `PERS num nCojines:=0; PERS num nCajasAGV:=0; PERS num nBandejasMontaje:=0; PERS num nCajasTotales:=0; PERS num herramientaMontaje:=0; PERS bool bBandejaMontajeLista:=FALSE; PERS num estadoCintaMontaje:=0; PERS num estadoAGVMontaje:=0;`.
  - Codificación de estados documentada en los comentarios de los módulos (p. ej. `herramientaMontaje`: 0=ventosa, 1=garra; `estadoCinta…`: 0 parada, 1 marcha, 2 conBandeja, 3 conCaja, 4 desplazando; `estadoAGV…`: 0 enPosición/ausente, 1 cargando…).
- [ ] Configurar la **E/S virtual de cada controlador** y su correspondencia con las señales de estación/Smart Components *(pendiente: implica crear los puntos de E/S en la configuración RobotWare de cada VC y enlazarlos; se hará al construir los CI de cintas/herramientas en F3/F4, donde tendrán destino físico)*:
  - `VC_Tubos`: sensores de bandeja de tubos (inicio/fin), sensor de AGV, salida de marcha de cinta de tubos, salidas de garra de tubos, salida de autorización de AGV.
  - `VC_Montaje`: `sensorBandejaPiezas`, `sensorCajaCarton`, salida de marcha de cinta de montaje, salida de ventosa, salida de garra de montaje, salida de AGV a empaquetado.
- [x] Crear los **sensores de barrera** en la escena como un Smart Component `SmartComponent_2` con 5 bloques `LineSensor` (haces `Start→End` en mm) y salidas digitales ya cableadas:
  - [x] `LineSensor` → `sensorBandejaTubos`: `(2085,-820,425)→(2085,290,425)`, filtro Tag=`Etiqueta_1` (bandejaTubos).
  - [x] `LineSensor_2` → `sensorBandejaTubosFin`: `(3900,-820,425)→(3900,290,425)`, filtro Tag=`Etiqueta_1` (bandejaTubos).
  - [x] `LineSensor_3` → `sensorBandejaPiezas`: `(2500,-2480,425)→(2500,-1680,425)`, filtro Tag=`Etiqueta_2` (bandejaMotaje).
  - [x] `LineSensor_4` → `sensorCajaCarton`: `(2500,-2480,500)→(2500,-1680,500)`, filtro Tag=`Etiqueta_3` (cajaCarton).
  - [x] `LineSensor_5` → `sensorAGVTubos`: `(5316,-850,200)→(5316,200,200)`, filtro Tag=`Etiqueta_4` (Flexley_Mover_AMRP603__01, AGV de tubos).
  - [x] Entrada digital `sensoresActivos` (valor inicial 1) cableada a la propiedad `Active` de los 5 bloques; sin ella los LineSensor no miden.
  - [x] Tags creados en la estación y asignados por objeto: `Etiqueta_1`→`bandejaTubos`; `Etiqueta_2`→`bandejaMotaje`; `Etiqueta_3`→`cajaCarton`; `Etiqueta_4`→`Flexley_Mover_AMRP603__01`. Verificado en PIM. (Se usan tags porque los haces a altura de bandeja también cortan la geometría de los rodillos; el filtro por etiqueta evita falsos positivos.)
- [x] Conectar sensores y señales dentro del Smart Component de sensores: 10 conexiones E/S verificadas (5 `LineSensor.SensorOut → SmartComponent_2.sensor…` y 5 `SmartComponent_2.sensoresActivos → LineSensor.Active`). Prueba de simulación: con la estación en reposo dieron `sensorBandejaTubos=1`, `sensorBandejaTubosFin=0`, `sensorAGVTubos=1`, `sensorBandejaPiezas=1`, `sensorCajaCarton=0`, coherente con una bandeja en cada zona de carga, un AGV en su bahía y ninguna caja.
- [x] (Valorado) bloque `RapidVariable` (guía diapositivas 137–138): disponible si la lógica de estación necesita leer contadores RAPID en F4–F7; por ahora los contadores viven en RAPID y se consultan por señales.

**Estado F2 (27/12/2026 12:19):** catálogo y variables persistentes en ambos módulos RAPID; **5 sensores de barrera creados, etiquetados, cableados y validados en simulación** dentro de `SmartComponent_2`. La simulación de prueba se detuvo a los 0,2 s por estado de paro protegido de los controladores (no afecta a la lectura de sensores). **Pendiente para cerrar F2:** crear la E/S virtual en la configuración de `VC_Tubos` y `VC_Montaje` y enlazarla a las señales de estación (se hará junto con los CI que consumen/producen esas señales en F3/F4).

**Criterios de aceptación**
- Cada sensor se activa solo con su pieza y a su altura; bandeja y caja se distinguen sin falsos positivos.
- Todas las señales son visibles en simulación y están documentadas con su controlador/CI y dirección.
- Catálogo definitivo de E/S y variables anexado.

**Entregable:** tabla de E/S definitiva + escena con sensores y variables creados.

---

### Fase 3 — Activos faltantes, herramientas como Smart Components y utillaje

**Objetivo:** que existan todos los objetos que el proceso necesita y que cada herramienta sujete y suelte piezas como un Componente Inteligente.

**Tareas**

**A. Herramientas como Smart Components (guía 5.1 y 5.3)**
- [ ] **CI_GarraTubos (robot de tubos):** a partir de la garra de este robot, crear CI y asociarlo al robot. Añadir lógica de apertura/cierre y de acople de piezas según la receta de la guía: `LineSensor` en la zona de agarre, `Attacher`, `Detacher`, `LogicRSLatch`, puerta `NOT`, señales digitales (`diAttach`/`doAttached` o equivalentes) conectadas a una salida digital del robot. Opcional: `JointMover` si se quiere animar dedos.
- [ ] **CI_VentosaMontaje (robot de montaje, herramienta por defecto):** crear CI con la geometría de `ventosa_4brazos`, sensor de línea/volumen en la ventosa, Attacher/Detacher, latch/NOT y señal de vacío (`doVentosa` → entrada del CI). Ajustar el sensor para que detecte la pieza (plancha, cojín, caja) y no partes de la propia ventosa.
- [ ] **CI_GarraMontaje (robot de montaje):** misma receta que la garra de tubos, usando la garra propia de este robot, con su señal digital (`doGarraMontaje`). Verificar que solo actúa cuando el robot de montaje la tiene montada.
- [ ] **Cambio de herramienta del robot de montaje:** preparar `cambioHerramienta_2` con dos posiciones (ventosa / garra). Definir cómo se deja una y se toma la otra (lógica de cambio con Attacher/Detacher o equivalente); validar que al activar el CI de una herramienta esta queda realmente acoplada al flange y la otra en el soporte.
- [ ] Probar cada CI por separado: activar con la salida digital del robot y comprobar que una pieza queda sujeta al mover el robot y se libera al desactivar.

**B. Objetos y utillaje**
- [ ] **Tubos y varillas:** disponer en el rack **5 tubos de metal** y **3 varillas** por bandeja (plantillas/copias; definir stock/reposición). Confirmar qué geometría existente es cada familia (tubo más grueso vs varilla más fina). Añadir etiquetas únicas por tipo para que los sensores no se confundan.
- [ ] **Pila de asientos:** sustituir el cojín único por una **pila de 5 cojines** con separación vertical conocida; preparar índice (0→4) y recarga. Alternativa ligera: plantilla + copias ocultas.
- [ ] **Plancha de madera (respaldo) y reposabrazos:** definir el dispensador de plancha en posición fija (rampa con reposición) y los dos puntos de recogida de reposabrazos; revisar si `RampaTubos.rslib`/`TolvaAmarilla.rslib` sirven o hay que adaptar una rampa.
- [ ] **Bandejas y cajas:** crear **plantillas** de `bandejaTubos`, `bandejaMontaje` y `cajaCarton`; corregir la geometría de la caja si es una lámina; definir puntos de agarre (ventosa) y apoyo. Las plantillas para `Source` suelen crearse invisibles (guía 5.2).
- [ ] Revisar colisiones/detectabilidad y simplificar geometrías si pesan demasiado.

**Criterios de aceptación**
- El robot de tubos coge y suelta un tubo/varilla con su garra (CI) en el punto medio.
- El robot de montaje coge y suelta una plancha, un cojín y una caja con la ventosa (CI), y dos reposabrazos con su garra (CI).
- El cambio ventosa↔garra del robot de montaje deja cada herramienta en su sitio y activa el CI correcto.
- La pila de cojines muestra 5 niveles y el índice devuelve la posición correcta y recarga al sexto.
- Existen plantillas de las 8 piezas/bandeja y de bandejas y cajas.

---

### Fase 4 — Cintas transportadoras (Smart Components) y generación de objetos

**Objetivo:** que las cintas transporten, se arranquen/parén por orden del robot, detecten lo que llevan, generen bandejas/cajas y cumplan los retardos de 2 s.

**Enfoque recomendado (guía 5.2, diapositivas 102–125):** cada cinta como **Componente Inteligente** con bloques `Source` (crea copias de una plantilla invisible), `Queue`, `LinearMover` (movimiento a velocidad/vacío constantes), `PlaneSensor`/`VolumeSensor` para detección, `Sink` para hacer desaparecer al final, `NOT` para alimentación continua y temporización con `Stopwatch`/`Comparer` o retardos del `Source`. Las entradas digitales disparan la marcha; las señales internas se activan por **flanco de subida**.

**Tareas**
- [ ] **Spike inicial:** montar una cinta mínima de prueba (plantilla → Source → Queue → LinearMover → Sink) y comprobar que se puede regular velocidad, arrancar/parar y desaparecer el objeto.
- [ ] **Cinta de montaje (`cintaMontaje`):**
  - [ ] Plantillas invisibles de bandeja de montaje y de caja de cartón; generar copias visibles con `Source`.
  - [ ] Recorrido desde la zona de generación hasta la zona de detección (sensores) y hasta el final de cinta.
  - [ ] **Bandeja:** el robot la detecta con `sensorBandejaPiezas` y **para la cinta** (la salida de marcha se desactiva). Al terminar el montaje, el robot reactiva la cinta; la bandeja avanza hasta el final y **desaparece** (`Sink`).
  - [ ] **Caja:** **2 s después** de desaparecer la bandeja, aparece una caja nueva y avanza hasta ser detectada por `sensorCajaCarton`; el robot **para la cinta**, retira la caja y la coloca en el AGV.
  - [ ] Cuando la caja queda colocada en el AGV, el robot **reactiva la cinta**; **2 s después** aparece una nueva bandeja; avanza hasta `sensorBandejaPiezas` y el robot la para. Repetir el ciclo.
  - [ ] Implementar los retardos de **2 s** en tiempo de simulación y verificarlos.
- [ ] **Cinta de tubos (`cintaTubos`):**
  - [ ] Plantilla invisible de `bandejaTubos`; zona de carga (posición inicial actual x≈2.1) y zona de fin (junto al AGV de tubos).
  - [ ] La bandeja está en carga hasta que el robot la llena; después el robot activa la cinta; la bandeja avanza y se detiene en `sensorBandejaTubosFin`.
  - [ ] Con `sensorAGVTubos` activo se autoriza la transferencia de la bandeja al AGV; si el AGV no está, la bandeja espera y no se transfiere.
  - [ ] **Nueva bandeja de tubos:** cuando la bandeja actual ya está en el AGV y la cinta queda libre, aparece una nueva bandeja vacía en la carga (con la cinta parada).
- [ ] Dejar cada CI con sus señales de entrada/salida claramente nombradas y documentadas.
- [ ] Guardar `v0.3-cintas`.

**Criterios de aceptación**
- Con señales forzadas: la cinta arranca, transporta, para y el sensor correspondiente detecta el objeto.
- Secuencia de montaje observada: bandeja termina y desaparece → **2,0 s** → aparece caja → sensor de caja la detecta y el robot puede parar la cinta → (simulado) caja retirada y colocada en AGV → cinta reactivada → **2,0 s** → nueva bandeja → sensor de bandeja la detecta. Repetible al menos 2 ciclos.
- Cinta de tubos: bandeja va de carga a fin; solo se transfiere con AGV; tras transferencia aparece nueva bandeja en carga.

**Riesgo:** no mezclar física libre con los CI; si una bandeja/caja se desestabiliza, simplificar a movimiento cinemático/Attach.

---

### Fase 5 — AGVs (tubos y montaje)

**Objetivo:** que los dos AGVs dejen de ser estatuas y ejecuten su ciclo al recibir las señales correspondientes.

**Enfoque recomendado (guía diapositiva 141):** CI de emulación tipo `agv_simple` con una cadena de bloques `LinearMover2` y `Rotator2` disparada por una entrada digital (p. ej. `run_AGV`): avance recto → giro → avance → giro → …, con duraciones por tramo.

**Tareas**
- [ ] **AGV de tubos (`agvTubos`, `Flexley..._01`):**
  - [ ] Posición de espera en el extremo de la cinta (x≈5.316). Señal de presencia `sensorAGVTubos`.
  - [ ] Recibir la bandeja transferida por la cinta y apoyarla en su plataforma (z≈0.37 m).
  - [ ] Salir de la célula **girando a la izquierda** (definir waypoints/ruta); regresar vacío para el siguiente ciclo.
  - [ ] Al quedar la bandeja sobre el AGV y la cinta libre, emitir el evento que permite aparecer la nueva bandeja de tubos.
- [ ] **AGV de montaje (`agvMontaje`, `Flexley..._02`):**
  - [ ] Permanecer junto al robot de montaje (x≈1.324, y≈-3.247) mientras recibe cajas; altura de apoyo creciente según nº de cajas.
  - [ ] A las **3 cajas**, salir hacia empaquetado; definir si regresa vacío y cuándo (D6).
- [ ] Exponer señales de ocupación/disponibilidad para robots y cintas.
- [ ] Probar con señales forzadas (sin robots): presencia→transferencia→salida→retorno; 3 cajas→salida.

**Criterios de aceptación**
- AGV de tubos espera, recibe una bandeja, sale girando a la izquierda y vuelve vacío; bandeja y caja no flotan ni caen.
- AGV de montaje sale exactamente con 3 cajas y vuelve vacío; contadores se reinician.
- Evento de nueva bandeja de tubos se dispara solo cuando la bandeja está efectivamente en el AGV.

---

### Fase 6 — Robot de tubos (posiciones, trayectorias y RAPID)

**Objetivo:** programar el ciclo completo de llenado de una bandeja de tubos (5 tubos de metal + 3 varillas).

**Tareas**
- [ ] Validar alcance de todos los puntos del rack y de los 8 slots de la bandeja (si alguna esquina queda fuera, ajustar posición/orientación de bandeja/rack y documentarlo).
- [ ] Definir el croquis de slots (D3b): posiciones y orientaciones de los 5 tubos de metal y las 3 varillas en la bandeja; el recorrido de los tubos de metal empieza por la zona **más cercana al robot**.
- [ ] Crear targets de aproximación y agarre en el rack para tubo de metal y varilla, con la garra en el **punto medio** de la barra; aproximación vertical/retroceso seguro.
- [ ] Definir el TCP/`tooldata` de `tGarraTubos` coherente con el punto de agarre central.
- [ ] Programar en RAPID (módulo `mainTubos` o similar):
  - [ ] `Home` al inicio/final.
  - [ ] Esperar bandeja disponible (`sensorBandejaTubos`) y cinta parada.
  - [ ] Colocar **primero los 5 tubos de metal**, del slot más cercano al robot hacia el siguiente; después **las 3 varillas**. Contadores/índices `nTubosMetal` (0…4) y `nVarillas` (0…2) o un índice único de 8 piezas.
  - [ ] Activar cierre de garra (salida digital → CI de garra) en el agarre y apertura en el depósito; usar Attach/Detach del CI.
  - [ ] Al terminar las 8 piezas: señal de bandeja completa y activar `cintaTubos`; volver a Home; preparar siguiente ciclo.
  - [ ] Definir velocidades/zonas (`v…`, `z…`, `fine` en agarres/depósitos) y aproximaciones sin colisión.
- [ ] Sincronizar estación↔RAPID y simular.

**Criterios de aceptación**
- Bandeja completa con **5 tubos de metal + 3 varillas** (8 piezas), en el orden y orientación definidos; el primer tubo de metal en la zona más cercana al robot; agarre a punto medio.
- La cinta solo arranca tras la última pieza.
- Al menos 2 bandejas consecutivas completadas sin errores RAPID ni piezas atascadas (con nueva bandeja apareciendo tras estar la anterior en el AGV).

---

### Fase 7 — Robot de montaje (posiciones, trayectorias y RAPID)

**Objetivo:** programar el ciclo de montaje y la manipulación de cajas, con cambio de herramienta y control de cinta por sensores.

**Tareas**
- [ ] Validar alcance/colisiones de puntos: plancha de madera (respaldo), pila de cojines (5 niveles), bandeja de montaje (revisar esquinas lejanas), cambiador, agarre de cartón y depósito en AGV.
- [ ] Targets con `tVentosaMontaje` (tool por defecto): plancha de madera, cojín indexado, slots de bandeja de montaje, caja en cinta y depósito en AGV.
- [ ] Targets con `tGarraMontaje`: los dos reposabrazos y su depósito horizontal en bandeja.
- [ ] Targets del cambiador: dejar ventosa / coger garra; dejar garra / recuperar ventosa.
- [ ] Programar en RAPID (`mainMontaje`):
  - [ ] `Home` con ventosa.
  - [ ] Bucle de espera/escucha de sensores.
  - [ ] **Rama bandeja:** al detectar `sensorBandejaPiezas`, **parar cinta** → colocar plancha de madera → coger cojín según índice y colocar → contar/actualizar cojín (recarga al sexto) → cambiador ventosa→garra → colocar dos reposabrazos → **activar `cintaMontaje`** → volver al cambiador y recuperar ventosa (simultáneo/encadenado a la activación) → Home.
  - [ ] **Rama caja:** cuando la cinta esté en marcha y `sensorCajaCarton` detecte la caja, **parar cinta** → coger caja con ventosa → depositarla en el AGV (z según contador) → incrementar `nCajasAGV` → si llega a 3: señal de salida del AGV a empaquetado y reset del contador → **reactivar `cintaMontaje`** (para que a los 2 s aparezca la nueva bandeja) → Home.
  - [ ] Gestionar explícitamente la secuenciación temporal: reactivación de cinta tras colocar caja → espera del sensor de bandeja; no asumir que la bandeja aparece instantáneamente.
  - [ ] Módulos/rutinas auxiliares (`CambiarHerramientaR2`, `CogerCojin`, etc.) y constantes documentadas.
- [ ] Sincronizar y simular ramas por separado y combinadas.

**Criterios de aceptación**
- Bandeja de montaje completa: **plancha de madera + cojín + 2 reposabrazos** en su orden, con doble cambio de herramienta (ventosa→garra→ventosa).
- El índice de cojines recorre los 5 niveles y se reinicia con recarga.
- El robot para la cinta con `sensorBandejaPiezas` y con `sensorCajaCarton`, y la reactiva tras completar la bandeja y tras depositar la caja.
- Se depositan 3 cajas en el AGV, se emite la señal de envío y el contador vuelve a 0.
- Secuencia completa repetible: al menos 2 bandejas de montaje y 3 cajas sin errores RAPID ni colisiones.

---

### Fase 8 — Integración, simulación completa y tuning

**Objetivo:** demostrar que la célula completa funciona como sistema y dejarla documentada.

**Tareas**
- [ ] Integrar todo y revisar el arranque: robots en Home, herramientas correctas (robot tubos con su garra; robot montaje con ventosa), bandejas/cajas/AGVs en su sitio, contadores a cero, cintas paradas.
- [ ] Ejecutar simulación continua de varios ciclos (mínimo: 3 bandejas de tubos de 8 piezas, 3 bandejas de montaje y ≥3 cajas con salida del AGV). Medir tiempo de ciclo.
- [ ] Configurar y ejecutar comprobaciones de colisión reales (robot vs vallado, cintas, racks, pilas, bandejas, cambiador, AGV) y de alcance/límites de ejes; corregir aproximaciones y zonas.
- [ ] Verificar que las cintas no empujan piezas fuera de sitio, que los sensores no tienen falsos positivos y que lo transferido a AGV no flota ni cae.
- [ ] Verificar de nuevo los retardos de 2 s y la aparición de nueva bandeja de tubos solo con la bandeja ya en el AGV.
- [ ] Prueba de reinicio a mitad de ciclo: parar, resetear lógica/contadores y volver a arrancar; documentar el procedimiento.
- [ ] Actualizar WORKFLOW (checkboxes, decisiones reales, mapa de señales, croquis de slots, tiempos), README de uso y versión final `v1.0`.
- [ ] (Opcional) Mejoras: panel/HMI de estado, indicadores de producción, optimización de tiempos, variantes de receta, integración con fases posteriores.

**Criterios de aceptación (Definition of Done global)**
- Simulación continua reproducible durante al menos 3 ciclos completos de cada flujo, sin errores RAPID, sin colisiones no deseadas y sin objetos perdidos.
- Cada requisito de la sección 2 está marcado como implementado y verificado en la matriz de pruebas.
- Documentación y estación guardadas/versionadas; cualquiera del equipo puede abrirla y reproducir la demo.

---

## 7. Propuesta inicial de catálogo de E/S, sensores y variables

> Nombres preliminares; se cierran en Fase 2. Convención: `sensor…` = entradas de presencia; `do…` = salidas digitales del robot/controlador; `di…` = entradas de CI; `n…` = contadores.

### 7.1 Entradas / sensores

| Señal | Tipo | Controlador / destino | Dónde / cuándo | Función | Origen |
|---|---|---|---|---|---|
| `sensorBandejaTubos` | Bool (DI) | VC_Tubos | Cinta de tubos, zona de carga | Bandeja presente → robot de tubos puede empezar | Word |
| `sensorBandejaTubosFin` | Bool (DI) | VC_Tubos | Cinta de tubos, extremo final | Bandeja ha llegado al final | Word ("un sensor para la bandeja") |
| `sensorAGVTubos` | Bool (DI) | VC_Tubos | Cinta de tubos, extremo final | AGV en posición correcta para recibir la bandeja | Word ("otro para el AGV") |
| `sensorBandejaPiezas` | Bool (DI) | VC_Montaje | Cinta de montaje, zona de detección | Detecta bandeja → robot para cinta e inicia montaje | Word |
| `sensorCajaCarton` | Bool (DI) | VC_Montaje | Cinta de montaje, zona de detección (mayor altura) | Detecta caja → robot para cinta, coge y deposita en AGV | Word (segundo sensor) |
| `sensorVentosaEnCambiador`, `sensorGarraEnCambiador` | Bool (DI) | VC_Montaje | Cambiador | (Opcional) herramienta disponible/apoyada | Propuesta |

### 7.2 Salidas / actuadores y señales de CI

| Señal | Tipo | Origen → destino | Función |
|---|---|---|---|
| `doCintaTubosMarcha` | Bool (DO) | VC_Tubos → CI cinta de tubos (entrada de marcha/Execute) | El robot arranca/para la cinta de tubos |
| `doCintaMontajeMarcha` | Bool (DO) | VC_Montaje → CI cinta de montaje | El robot arranca/para la cinta de montaje según sensores |
| `doVentosa` / `diAttachVentosa` | Bool | VC_Montaje → CI ventosa (Attacher/Detacher) | Activa/desactiva vacío y acople de pieza |
| `doGarraTubos` / `diAttachGarraTubos` | Bool | VC_Tubos → CI garra de tubos | Abrir/cerrar/acoplar en el agarre de tubos y varillas |
| `doGarraMontaje` / `diAttachGarraMontaje` | Bool | VC_Montaje → CI garra de montaje | Abrir/cerrar/acoplar en el agarre de reposabrazos |
| `doAutorizarCargaAGVTubos` | Bool/Pulso | VC_Tubos → CI AGV/cinta | Autoriza transferencia de bandeja al AGV si está presente |
| `doAGVTubosSalir` | Bool/Pulso | VC_Tubos → CI AGV de tubos | Arranque de la salida del AGV de tubos (giro a la izquierda) |
| `doAGVMontajeSalirEmpaquetado` | Bool/Pulso | VC_Montaje → CI AGV de montaje | Salida del AGV al alcanzar 3 cajas |
| `bandejaTubosLista` | Bool | VC_Tubos → lógica/CI cinta | Robot de tubos ha completado las 8 piezas |
| `bandejaMontajeLista` | Bool | VC_Montaje → CI cinta | Robot de montaje ha completado la bandeja |
| `eventoBandejaEnAGV` (o `cintaTubosLibre`) | Bool/Pulso | CI AGV/cinta tubos → Source/reposición | Dispara la aparición de una nueva bandeja de tubos vacía al quedar libre la cinta |

### 7.3 Temporización y eventos de generación (cinta de montaje)

| Evento | Momento | Efecto |
|---|---|---|
| `finBandejaMontaje` | La bandeja alcanza el final de la cinta | Se destruye/desaparece (`Sink`); el robot queda a la espera del siguiente ítem |
| `retardoCaja` | **2 s** desde `finBandejaMontaje` | El generador crea una caja de cartón nueva y visible al inicio del recorrido |
| `cajaEnSensor` | La caja llega a `sensorCajaCarton` | El robot para la cinta; se dispone a cogerla |
| `cajaColocadaEnAGV` | El robot deja la caja en el AGV | Incrementa `nCajasAGV`; el robot reactiva la cinta |
| `retardoBandeja` | **2 s** desde `cajaColocadaEnAGV` (con cinta ya activada) | Aparece una nueva bandeja de montaje |
| `bandejaEnSensor` | La nueva bandeja llega a `sensorBandejaPiezas` | El robot para la cinta; comienza el montaje |

### 7.4 Variables y contadores internos

| Variable | Tipo | Ámbito propuesto | Rango / reset | Uso |
|---|---|---|---|---|
| `nTubosMetal` | num/entero | RAPID robot de tubos (`PERS num`) | 0…4 | Progreso de colocación de tubos de metal (orden desde el más cercano al robot) |
| `nVarillas` | num/entero | RAPID robot de tubos (`PERS num`) | 0…2 | Progreso de colocación de varillas |
| `nPiezasBandeja` (opcional) | num | RAPID robot de tubos | 0…7 (o 1…8) → 0 | Índice global de pieza para secuencias/registro |
| `nCojines` | num/entero | RAPID robot de montaje (`PERS num`) | 0…4 → reinicio a 0 con recarga | Índice de cojín a coger y offset Z de pila |
| `nCajasAGV` | num/entero | RAPID robot de montaje (`PERS num`) | 0…3; al llegar a 3 emite salida y vuelve a 0 | Cuenta de cajas depositadas en AGV |
| `herramientaMontaje` | enum/bool | Lógica RAPID/estación | `ventosa` / `garra` | Estado de herramienta activa del robot de montaje |
| `estadoCintaTubos` | enum | Lógica CI/estación | `parada`/`marcha`/`fin` | Estado de la cinta de tubos |
| `estadoCintaMontaje` | enum | Lógica CI/estación | `parada`/`marcha`/`conBandeja`/`conCaja`/`desplazando` | Estado de la cinta de montaje |
| `estadoAGVTubos` | enum | Lógica estación | `ausente`/`enPosicion`/`cargando`/`saliendo`/`regresando` | Control del AGV de tubos |
| `estadoAGVMontaje` | enum | Lógica estación | `enPosicion`/`cargando`/`saliendo`/`regresando` | Control del AGV de montaje |
| `nBandejasTubos`, `nBandejasMontaje`, `nCajasTotales` (KPIs) | num | Estación/registro | Acumulativas hasta reset | Métricas de simulación/demo |

**Datos RAPID recomendados (Fase 1/3):** `PERS tooldata tGarraTubos`, `tVentosaMontaje`, `tGarraMontaje`; `PERS wobjdata wBandejaTubos`, `wBandejaMontaje`, `wRack`, `wPilaCojines`, `wPilaPlanchas`, `wPilaReposabrazos`, `wCambiador`, `wAGVMontaje`; posiciones `HomeTubos`, `HomeMontaje`. Ajustar nombres al estándar del proyecto.

---

## 8. Matriz de pruebas prevista

| # | Prueba | Fase | Entrada / acción | Resultado esperado |
|---|---|---|---|---|
| T1 | Dos VC y Home | F1 | Ejecutar rutina Home en cada robot | Cada robot llega a Home en su VC, sin errores |
| T2 | Sensor bandeja tubos | F2 | Colocar/quitar bandeja en carga | `sensorBandejaTubos` conmuta solo con la bandeja |
| T3 | Sensores fin cinta/AGV | F2 | Mover bandeja al final / situar AGV | `sensorBandejaTubosFin` y `sensorAGVTubos` conmutan de forma independiente |
| T4 | Sensores montaje | F2 | Colocar bandeja y luego caja en zona de detección | Cada sensor reconoce su objeto; no se confunden |
| T5 | CI de herramientas (agarre) | F3 | Activar salida digital de garra/ventosa con pieza en zona | La pieza queda sujeta al mover el robot y se libera al desactivar |
| T6 | Cambio de herramienta R2 | F3 | Robot de montaje deja ventosa, toma garra y vuelve | Herramienta y CI activos correctos; el robot de tubos conserva su garra |
| T7 | Pila de cojines | F3/F7 | Extraer 6 cojines seguidos | Offsets Z bajan 5 niveles y se recarga al sexto |
| T8 | Cinta de tubos y nueva bandeja | F4/F5 | Llenar bandeja → marcha → fin → transferir a AGV | Viaja a fin, espera si falta AGV; con AGV se transfiere y aparece nueva bandeja en carga |
| T9 | Generador cinta montaje y retardos | F4 | Forzar desaparición de bandeja y colocar caja en AGV | Caja aparece exactamente 2 s tras desaparecer bandeja; nueva bandeja aparece 2 s después de colocar caja y reactivar cinta |
| T10 | Robot para cinta por sensores | F4/F7 | Pasar bandeja / caja por sensores | El robot desactiva la salida de marcha al detectar; la reactiva cuando corresponde |
| T11 | Transferencia AGV tubos y giro | F5 | Fin de cinta + AGV presente | Bandeja pasa al AGV; sin AGV no transfiere; AGV sale girando a la izquierda y regresa vacío |
| T12 | AGV montaje 3 cajas | F5/F7 | Depositar 3 cajas | A la tercera se emite salida a empaquetado; contador vuelve a 0 |
| T13 | Ciclo robot de tubos | F6 | Bandeja disponible | 5 tubos de metal (primero el más cercano al robot) + 3 varillas, agarre en punto medio; cinta arranca al final |
| T14 | Ciclo robot de montaje (bandeja) | F7 | Bandeja detectada | Plancha de madera + cojín + 2 reposabrazos, doble cambio de herramienta, cinta reactivada |
| T15 | Ciclo robot de montaje (caja) | F7 | Caja detectada tras 2 s | Robot para cinta, coge caja con ventosa, la coloca en AGV, cuenta y reactiva cinta |
| T16 | Integración continua | F8 | ≥3 ciclos completos de cada flujo | Sin errores RAPID, sin colisiones; contadores, AGVs, retardos y reposiciones correctos |

---

## 9. Riesgos y mitigaciones

| Riesgo | Impacto | Mitigación |
|---|---|---|
| No hay Virtual Controllers / RobotWare | No se puede simular ni sincronizar RAPID | Fase 1 como prioridad; confirmar versión y licencias; dos VC (uno por robot) |
| Dos VCs simultáneos consumen demasiados recursos | Lentitud o cierres | Probar cada subcélula por separado; simular conjuntamente en F8; opciones de rendimiento de RobotStudio |
| Puntos fuera de alcance (bandeja de montaje, esquinas bandeja tubos, pilas) | Trayectorias imposibles o posturas forzadas | Validar alcance al inicio de F6/F7; recolocar trayectorias/bandeja/pilas; documentar cambios de layout |
| Smart Components mal configurados (sensores que detectan la propia herramienta, flancos, cableado de señales) | Agarre o parada de cinta incorrectos | Seguir guía 5.1/5.2/5.3; probar cada CI aislado con señales forzadas antes de integrar |
| Temporización de 2 s mal implementada o eventos encontrados | Cajas/bandejas aparecen antes o no aparecen | Encapsular retardos en CI con Stopwatch/Comparer o Source; probar T9 con medida de tiempo |
| Secuencia de tubos/varillas ambigua en cuanto a slots | Bandeja incorrecta | Croquis D3b firmado; prueba visual T13; ajustar offsets |
| Física inestable / simulación lenta | Piezas que caen, atraviesan o tiempos irreales | CI cinemático + Attach/Detach + sensores; evitar física libre |
| Herramientas: cambio ventosa↔garra complejo | Robot de montaje bloqueado o sujeta con herramienta equivocada | Definir primero el mecanismo de intercambio (Attacher/Detacher o equivalente), probar T6 antes de F7; usar las garras/ventosa existentes |
| Nombres/activos provisionales y cambios sin guardar | Pérdida de trabajo o confusión | Guardar sesión actual; renombrar en F1/F3; etiquetas únicas; commits por fase |

---

## 10. Primeros pasos inmediatos

1. **Guardar** la estación abierta (garras duplicadas, ventosa conectada al robot de montaje) y hacer copia/commit; comprobar que el `.rsstn` en disco queda actualizado.
2. Crear los **dos Virtual Controllers** con una tarea RAPID cada uno (Fase 1) y probar `Home` en ambos.
3. Cerrar D3b (croquis de los 8 slots de la bandeja de tubos y modelos de tubo/varilla) y las decisiones restantes D5–D12.
4. En paralelo a F1, preparar el catálogo de E/S y los sensores (Fase 2) y convertir las herramientas en Smart Components (Fase 3) según la guía PDF.
5. Después: cintas/generadores con retardos de 2 s (F4), AGVs (F5), robots (F6–F7) e integración (F8).

---

## 11. Registro de ejecución

### 27/12/2026 — Fase 1 (núcleo funcional completado)

- **11:xx** Se instaló **RobotWare para OmniCore 8.3.1** desde Complementos → Galería (1 GB) tras aceptar la EULA; antes no había ninguna distribución OmniCore y el diálogo de nuevo controlador no permitía usar IRB 1300.
- **10:41–10:52** Creación de `VC_Tubos` (RobotWare 8.3.1, tarea `T_ROB1`, `ROB_1` → mecanismo `IRB1300A_7_140__01`). RobotStudio actualizó la definición de base y desplazó el mecanismo al origen; se restauró su pose original con *Posición de offset* en Mundo: traslación `(1998.358, 749.193, 345.903)` mm, rotación Z `179.7308°`, marcando «Sí» a mover también la base de la tarea. Verificado en el PIM.
- **10:54–10:58** Creación de `VC_Montaje` con variante Type A (RobotWare 8.3.1, tarea `T_ROB1`, `ROB_1` → mecanismo `IRB1300A_7_140__01_2`) y misma restauración de pose: traslación `(2402.132, -3252.451, 351.795)` mm, rotación Z `-89.7640°`. Verificado en el PIM.
- **11:02** En `VC_Tubos/T_ROB1/Module1`: `jHomeTubos = [[0,0,0,0,0,0],[9E9,…]]`; `PROC main() { MoveAbsJ jHomeTubos\NoEOffs, v100, fine, tool0; }`. Aplicado y ejecutado: robot 1 en Home `[0,0,0,0,0,0]`; aviso `50501 - Movimientos breves`, sin errores.
- **11:04–11:05** Mismo procedimiento en `VC_Montaje/T_ROB1/Module1` con `jHomeMontaje`; aplicado y ejecutado: robot 2 en Home `[0,0,0,0,0,0]`; aviso `50501 - Movimientos breves`, sin errores.
- **11:05:27** Estación guardada de nuevo (`proyectoAbastecimiento.rsstn`, 180 480 bytes). Comprobado en el PIM: dos `IRC5Controller`, dos `RAPIDTask` reales `T_ROB1`, mecanismos en sus transforms originales y ejes de ambos robots a cero.
- **Pendiente de F1 (limpieza/no bloqueante):** `wobjdata` de trabajo detallados; renombrado funcional de objetos; eliminar `mercedes_VITO`; revisar segunda garra; valorar recrear `VC_Tubos` con variante Type A para eliminar la diferencia de variante con el modelo de librería.
- **Siguiente:** Fase 2 (catálogo de E/S, variables y sensores) / Fase 3 (herramientas como Smart Components y activos).

### 27/12/2026 — Fase 2 (en curso: catálogo y variables completados)

- Catálogo definitivo de señales, salidas, eventos y variables consolidado en la sección 7.
- **11:19–11:20** `VC_Tubos/T_ROB1/Module1`: añadidas declaraciones persistentes `nTubosMetal`, `nVarillas`, `nPiezasBandeja`, `nBandejasTubos`, `bBandejaTubosLista`, `estadoCintaTubos`, `estadoAGVTubos`; módulo aplicado y aceptado por RobotStudio («10063 - Módulo editado», 11:20:25), sin errores de compilación.
- **11:21–11:22** `VC_Montaje/T_ROB1/Module1`: añadidas `nCojines`, `nCajasAGV`, `nBandejasMontaje`, `nCajasTotales`, `herramientaMontaje`, `bBandejaMontajeLista`, `estadoCintaMontaje`, `estadoAGVMontaje`; módulo aplicado («10063 - Módulo editado», 11:22:27), sin errores de compilación.
- Ambos módulos se dejaron con el programa detenido tras las pruebas de Home y sin cambios pendientes de aplicar.
- **Pendiente de F2:** crear la E/S virtual de `VC_Tubos` y `VC_Montaje` (señales digitales y su enlace a los CI) y materializar los sensores como bloques `LineSensor`/`PlaneSensor`/`VolumeSensor` de los Smart Components de herramientas/cintas. Se abordará al construir dichos CI en F3/F4, donde las señales tienen destino físico. No se declararon direcciones ficticias para no dejar configuración huérfana.
- **Siguiente:** continuar F2 (E/S virtual + sensores dentro de los CI) y F3 (activos, herramientas como Smart Components, cambiador).

### 27/12/2026 — F2: sensores de barrera creados y validados

- **11:34** En `Modelado → Componente inteligente` se crea `SmartComponent_2`; en pestaña `Componer → Añadir componente → LineSensor` se añaden cinco bloques: `LineSensor`, `LineSensor_2`, `LineSensor_3`, `LineSensor_4`, `LineSensor_5`.
- **Ajuste de propiedades (mm, mundo):** cada bloque recibe Start/End según la tabla de F2 (2.085/–820→290/425; 3.900/–820→290/425; 2.500/–2480→–1680/425; 2.500/–2480→–1680/500; 5.316/–850→200/200). Radio 0.
- **Señales del CI (`Señales y conexiones`):** `sensoresActivos` (DigitalInput, valor inicial 1) + `sensorBandejaTubos`, `sensorBandejaTubosFin`, `sensorAGVTubos`, `sensorBandejaPiezas`, `sensorCajaCarton` (DigitalOutput, valor inicial 0).
- **Conexiones (10):** `LineSensor*.SensorOut` → salida CI homónima; `SmartComponent_2.sensoresActivos` → `LineSensor*.Active` de los cinco bloques. Se eliminó una conexión errónea inicial `sensoresActivos→sensorBandejaTubos`.
- **Primera prueba de simulación sin tags:** los haces a z=425 mm cortaban los rodillos de las cintas (`SensedPart = 950_4000_h2`), dando `sensorBandejaTubosFin=1` en falso. **Solución:** etiquetas de objeto y filtro `Tag` en cada LineSensor.
- **Tags creados y asignados con clic derecho → Etiquetas:** `Etiqueta_1`→`bandejaTubos` (id 5208); `Etiqueta_2`→`bandejaMotaje` (5210); `Etiqueta_3`→`cajaCarton` (5245); `Etiqueta_4`→`Flexley_Mover_AMRP603__01` (5217). Verificado en PIM (`ProjectObjectTag.Objects`).
- **Filtros Tag en sensores:** `LineSensor` y `LineSensor_2`→`Etiqueta_1`; `LineSensor_3`→`Etiqueta_2`; `LineSensor_4`→`Etiqueta_3`; `LineSensor_5`→`Etiqueta_4`.
- **12:19:37 segunda prueba de simulación (0,2 s):** lecturas `sensoresActivos=1`, `sensorBandejaTubos=1`, `sensorBandejaTubosFin=0`, `sensorAGVTubos=1`, `sensorBandejaPiezas=1`, `sensorCajaCarton=0`; `LineSensor_5` vio `Flexley_Mover_AMRP603__01` en `(5316, -702.11, 200)`. Coincide exactamente con lo esperado para las posiciones actuales de bandejas y AGV. La simulación se detuvo por estado de paro protegido de los controladores (los controladores no estaban en modo automático), pero la evaluación de sensores fue correcta.
- **Estación guardada** el 27/12/2026 12:19:10 (`proyectoAbastecimiento.rsstn`, 197 058 bytes) con `SmartComponent_2`, los 5 LineSensor, tags, señales y conexiones.
- **Pendiente único de F2:** E/S virtual en la configuración de ambos controladores y enlace a estas señales de estación. Se acoplará al crear los CI de cintas y herramientas (F3/F4) para no dejar señales huérfanas.

### 27/12/2026 — F3: inicio y bloqueo detectado

- Se revisa la estación guardada (12:19:10) antes de empezar F3. **No existe una segunda garra en la estación**: solo hay un `ComponentInstance` llamado `garra` (ID 2674, con `base`, `dedo1`, `dedo2`) unido al robot de tubos; el robot de montaje tiene `ventosa_4brazos` (ID 2526) unida. La garra duplicada que el usuario mencionó no está en el `.rsstn`; sin ella no se puede montar el CI de garra del robot de montaje ni el cambiador completo.
- Tampoco existe todavía pila de 5 cojines ni copias de los 5 tubos de metal + 3 varillas en el rack; solo hay un `TuboMetal` y una `Varilla`.
- Antes de continuar F3 hay que: (1) crear/pegar la segunda garra y decidir si queda en el cambiador o acoplada al robot 2; (2) convertir herramienta(s) en CI según guía 5.1/5.3; (3) preparar copias/stock de tubos, varillas, cojines y cámbiador. El estado F3 queda pendiente de estos activos; no se forzaron cambios estructurales en la estación.

### 27/12/2026 - F3: aclaraciones recibidas (gravity-fed y cambiador)

- **Duplicacion:** la segunda garra y las copias de cojines, planchas, reposabrazos, tubos y varillas se crean duplicando los elementos existentes.
- **Cojines:** pila inicial de 5; al agotarse aparece una pila nueva de 5 desde arriba.
- **Planchas de madera:** al coger una y alejarse el robot, aparece una nueva en el mismo punto de suministro.
- **Reposabrazos, tubos de metal y varillas:** alimentacion tipo gravity-fed; al coger el robot una pieza aparece otra en la misma posicion de salida. Representacion visual con ~5 elementos por material, colocados siguiendo la pendiente de caida de cada conducto.
- **Cambiador:** geometria aproximada; ventosa y garra se colocan en los dos extremos y permanecen alli hasta que el robot las usa. El robot 2 empieza con una herramienta y en el cambiador espera la otra.
- **Implicacion F3:** primero crear las copias visuales (5 por material) y la segunda garra; despues convertir en CI las herramientas y programar el intercambio. Los puntos exactos de las pilas/conductos se ajustan sobre la geometria existente para alinear las copias con la pendiente.


### 27/12/2026 - F3 tarea A: garra de tubos validada (usuario + comprobacion asistida)

- **Estado guardado por el usuario (16:02:55, 400329 bytes, SHA-256 2DDD2EFDAED89DD72DDEF75AC7C11CC47B7DB5D22CE05FD0C3395A8501FBA2AF):** `SmartComponent_3` (ID 7828) contiene `garra`, `LineSensor_6`, `Attacher`, `Detacher`, `LogicSRLatch`, `LogicGate` [NOT] y `LogicGate_2` [AND, Delay 0].
- **Cableado corregido y verificado en PIM (9 conexiones):** `diAttach -> AND.InputA`; `LineSensor_6.SensorOut -> AND.InputB`; `AND.Output -> LogicSRLatch.Set`; `diAttach -> NOT.InputA`; `NOT.Output -> LogicSRLatch.Reset`; `LogicSRLatch.Output -> Attacher.Execute` y `-> doAttached`; `LogicSRLatch.InvOutput -> Detacher.Execute`; `activo -> LineSensor_6.Active`. No queda `SensorOut -> Set` directo. Enlaces `LineSensor_6.SensedPart -> Attacher.Child -> Detacher.Child` conservados.
- **Prueba dinamica 1 (Varilla_6 trasladada temporalmente al haz):** con `diAttach=0`, `activo=1` y la varilla en el haz, `doAttached=0` (no hay autoacople). Con `diAttach=1`, `doAttached=1`: la varilla se acopla y sigue a la garra al mover J1 de 0 a +10 grados (TCP 1074.87,753.53,1504.90 -> 1088.15,593.10,1504.90 mm). Al volver `diAttach=0`, `doAttached=0`: `Detacher` libera; con J1=-20 grados (TCP 1132.05,1069.12,1504.90 mm) la varilla permanece en la pose de liberacion y se ve separada de la garra. Al reacercar la garra a +10 grados con `diAttach=0`, `doAttached` sigue en 0; al subir `diAttach=1`, pasa a 1 y vuelve a acoplar. El defecto de autoacople con `diAttach=0` queda corregido.
- **Prueba dinamica 2 (TuboMetal_9 trasladado temporalmente al haz, mismo CI):** con `diAttach=0` inicial, `doAttached=0`. Con `diAttach=1`, `doAttached=1`: el tubo se acopla y acompana a la garra en J1=+10 grados. Al pasar `diAttach` a 0, `doAttached=0`; tras llevar el robot a J1=-20 grados el tubo permanece fijo en la pose donde se libero y la garra aparece separada de el.
- **Evidencia de capturas (temporal):** `%TEMP%\opencode\rs_work\fixed_on.png`, `fixed_jog_attached.png`, `fixed_release_off.png`, `fixed_jog_minus20_released.png`, `fixed_reapproach_props.png`, `fixed_regrip_on.png`, `tubo_attach_on.png`, `tubo_jog_attached.png`, `tubo_release_off.png`, `tubo_jog_minus20_released.png`, `tube_zoom_attached.png`, `tube_zoom_released.png`.
- **Restauracion:** todas las pruebas se hicieron sobre copias de seguridad y cambios temporales descartados. La estacion final en disco es exactamente la guardada por el usuario a las 16:02:55 (SHA-256 2DDD2EF...FBA2AF); `TuboMetal_9` y `Varilla_6` estan de vuelta en el rack y RobotStudio queda abierto con esa version. **Tarea A validada para varilla y tubo.**
- **Nota de proceso:** se desactivo temporalmente el inicio automatico de tareas RAPID para que la simulacion no se detuviera por el estado de paro protegido; no se guardo esa modificacion. El desplazamiento temporal de cada pieza se hizo con `Offset` y se descarto al restaurar.
- **Siguiente (tarea B):** crear CI de `ventosa_4brazos`. Geometria local orientativa del STL `ventosa_4brazos.stl` (mm): x [-62.85,+62.85], y [-67.84,+67.84], z [0,120]; el eje de aproximacion es +Z local. Un `LineSensor` centrado a z ~122-125 mm, por delante de z=120, evita la propia geometria; las piezas medidas en local tienen espesor suficiente para cortar el haz (plancha 20 mm, caja 10 mm, cojin ~60 mm). Reutilizar el patron AND corregido de `SmartComponent_3` y validar con plancha, cojin y caja.


### 27/12/2026 - F3 tarea B: CI de ventosa creado y corregido; prueba inicial con caja

- **Estado final guardado y reabierto:** `SmartComponent_4` (ID 7847) contiene `ventosa_4brazos` (ID 2526, transform local identidad) y el CI esta vinculado al flange del robot de montaje mediante `Attachment` ID 7856.
- **Bloques:** `LineSensor` (ID 7858), `Attacher` (7851), `Detacher` (7852), `LogicSRLatch` (7853), `LogicGate` AND (7854) y `LogicGate_2` NOT (7855). Attacher.Parent=ventosa_4brazos, Mount=false; Detacher.KeepPosition=true.
- **Sensor:** se creo de nuevo desde la galeria (el primero se habia deformado al editarlo). Tras reescribir sus campos con coordenadas de mundo ( la UI de RobotStudio las muestra en mm respecto de Mundo), el PIM guarda transform local identidad y `Start [-0.0350002, 3.229e-7, 0.1230001]`, `End [0.0349998, 3.229e-7, 0.1230001]`, Length 0.07 m, Radius 0, Tag vacio, SenseMultiple=false.
- **Conexiones corregidas:** tras borrar el sensor antiguo quedaron referencias ID -1; se repararon a ID 7858. Verificadas 9 conexiones: `activo -> LineSensor.Active`; `LineSensor.SensorOut -> AND.InputB`; `diAttach -> AND.InputA`; `AND.Output -> Latch.Set`; `diAttach -> NOT.InputA`; `NOT.Output -> Latch.Reset`; `Latch.Output -> Attacher.Execute` y `doAttached`; `Latch.InvOutput -> Detacher.Execute`.
- **Enlaces verificados:** `LineSensor(7858).SensedPart -> Attacher.Child -> Detacher.Child`.
- **Prueba preliminar con caja (18:03-18:11):** con `cajaCarton` trasladada temporalmente al haz del sensor de la ventosa, la simulacion mostro internamente `SensedPart(cajaCarton)`, `SensorOut(1)`, `Active(1)`. Con `diAttach=0` la salida `doAttached` permanecio en 0; al activar `diAttach=1` paso a 1; al volver `diAttach=0` paso a 0. Es decir, deteccion y logica de acople/liberacion correctas para la caja. Falta repetir con plancha de madera y cojin, y prueba fisica de seguimiento al robot.
- **Restauracion:** la caja se devolvio a su `RowT [1.308209,-3.26238,0.367544]`; cambios de prueba descartados. Archivo final corregido y guardado en disco: 420478 bytes, hash SHA-256 82FA514856B9AEE90258F9533748A7B9A65FB67728570E61C74B1DE2D1F136B8 (copia en `%TEMP%\opencode\rs_work\FINAL_ventosa_ci_corregido.rsstn`). RobotStudio queda abierto con esa version. Nota: el repintado/autoguardado de RobotStudio puede variar el tamano del contenedor ZIP; el PIM logico es el verificado.


### 27/12/2026 - F3 tareas C y E: garra_2 validada por el usuario; cinco planchas creadas

- **C:** el usuario probo el CI `SmartComponent_5` con `reposabrazos_1` y confirmo que el agarre/liberacion funciona. Para la prueba se normalizo la transform de `garra_2` a identidad dentro de SC5 y se dejo temporalmente el CI en el flange del robot de montaje (Attachment 7873). Esto es solo montaje de ensayo: ventosa y garra quedan superpuestas.
- **E ejecutada y guardada:** se duplico `planchaMadera_2` cuatro veces desde RobotStudio (Herramientas de piezas -> Duplicar, Lineal, Mundo, 4 copias), con paso [5.539, 11.337, 18.021] mm = 22 mm a lo largo de la normal local RowZ [0.251819,0.515294,0.819182] de la plancha. Resultado: `planchaMadera_2` ID5243, `_3` ID7875, `_4` ID7877, `_5` ID7879, `_6` ID7881, misma orientacion y posiciones RowT [1.694213,-4.071092,0.532135], [1.699752,-4.059755,0.550156], [1.705291,-4.048418,0.568177], [1.710830,-4.037081,0.586198], [1.716369,-4.025744,0.604219] m. Son cinco niveles visuales con separacion de22 mm; no incluye aun el respawn dinamico de F4.
- **Estado en disco tras E:** 423700 bytes, 27/12/2026 19:03:09, SHA-256 D9FA1E570F205DC017ECD743645378AC5DB9F7C054DE54FF7C41DCCEFB1CA9E7; copia `%TEMP%\opencode\rs_work\FINAL_tras_E_cinco_planchas_190309.rsstn`. RobotStudio queda abierto con las cinco planchas.
- **D pendiente:** falta implementar el intercambio real de herramientas. Estado de partida actual: ambas herramientas estan montadas temporalmente en el flange del robot2; habra que decidir el mecanismo de acople/desacople (Attacher/Detacher de herramientas o equivalente) y dejar ventosa activa por defecto con garra_2 en el cambiador.


### 27/12/2026 - F3 tarea D: infraestructura nativa creada; intercambio aun NO operativo

**Estado de archivos**
- `proyectoAbastecimiento.rsstn` (proyecto principal) NO se modifico en esta sesion. Sigue siendo el estado valido tras E: 423700 bytes, 19:03:09, SHA-256 `D9FA1E570F205DC017ECD743645378AC5DB9F7C054DE54FF7C41DCCEFB1CA9E7`.
- Copia de trabajo provisional guardada en `proyectoAbastecimiento_D_en_curso.rsstn` (misma que `%TEMP%\opencode\rs_work\D_trabajo.rsstn`): 436538 bytes, 27/12/2026 20:24:32, SHA-256 `59478BC0E8FFE315CE9132CA37BFE60E07C4DB1522445757680DE82CD8165E7B`. Es un avance parcial, **no una solucion de D**. La copia limpia previa a cualquier ensayo de desconexion es `rs_work\D_03_ci_attacher_detacher_guardado.rsstn`.
- Respaldo del estado inicial de la sesion: `rs_work\D_entrada_E_protegida_20261227_192741.rsstn` (SHA-256 identico al proyecto principal).

**Trabajo realizado exclusivamente con herramientas nativas de RobotStudio**
- Se abrio RobotStudio sobre el proyecto y se uso Archivo -> Guardar estacion como para crear la copia de trabajo; no se editaron XML, ZIP ni PIM directamente. Las lecturas del PIM fueron solo de verificacion.
- Se crearon dos `Frame` raiz con Modelado -> Base de coordenadas, referencia Mundo, y se renombraron en el arbol.
  - `F_Apoyo_Garra`, ID 7883, padre estacion 2506. RowT [3.293, -3.662, 0.946] m; RowX [0,0,-1], RowY [0,1,0], RowZ [1,0,0]. Es la pose original conocida de `garra_2`; el valor se introdujo en mm [3293,-3662,946] y orientacion [RX=0,RY=90,RZ=0].
  - `F_Apoyo_Ventosa`, ID 7885, padre estacion 2506. RowT [3.328741,-3.1087,0.9950002] m; RowX [1,0,0], RowY [0,1,0], RowZ [0,0,1]. Centro X,Y del extremo derecho del cambiador y Z de apoyo calculada para que el cuello de la ventosa entre en la horquilla y el cuerpo quede apoyado encima. Se comprobo geometricamente con los STL que la postura vertical +Z centrada no penetra el soporte para Z>=0.995 m (a 0.99 m habia intrusion en la muestra). Esta comprobacion es geometrica/visual, no prueba dinamica.
- Se creo con Modelado -> Componente inteligente un CI nuevo (ID 7890), renombrado `CI_CambioHerramienta`. Se anadieron mediante Componer -> Anadir componente un `Detacher` (ID7891) y un `Attacher` (ID7892), aun SIN propiedades ni conexiones. El CI no tiene senales ni logica operativa.
- Quedo tambien en la copia de trabajo un CI de ensayo abandonado renombrado `CI_SetParent_EnsayoSinHijos` (ID7887) con un hijo `SoltarVentosa` (ID7888, SetParent sin Child/Parent). No tiene conexiones y no debe usarse; puede eliminarse en la copia de trabajo.

**Hallazgo que bloquea el plan SetParent con la jerarquia actual**
- Al intentar configurar `SoltarVentosa`, la lista nativa desplegable de `Child` se inspecciono integramente (54 entradas). Incluye componentes raiz como `cambioHerramienta_2`, los SmartComponent, `F_Apoyo_Garra`, `F_Apoyo_Ventosa`, etc., pero NO incluye la geometria anidada `ventosa_4brazos` (mecanismo ID2526 dentro de SmartComponent_4) ni `garra_2` (ID7829 dentro de SmartComponent_5). Introducir el nombre a mano no valida ni aplica el valor; el PIM guardado conservaba Child y Parent en -1.
- Las listas nativas de Attacher/Detacher tambien trabajan con objetos raiz: `Detacher.Child` ofrecio 63 entradas (incluye frames, SmartComponents y workobjects, no las geometrias anidadas); `Attacher.Parent` ofrecio 58 entradas raiz. Attacher.Parent si incluye los frames de apoyo, pero el hijo elegible es como maximo el SmartComponent contenedor completo, no `ventosa_4brazos`/`garra_2` por separado.
- Por tanto, con la jerarquia actual y solo el editor nativo no se pudo completar la primera operacion `SoltarVentosa` ni demostrar movimiento fisico. No se declara nada de D como verificado.

**Ensayo nativo de desconexion (revertido en la copia estable)**
- En la copia de trabajo se probo clic derecho sobre `ventosa_4brazos` anidado -> Desconectar -> Si. RobotStudio registro `ventosa_4brazos desconectado de Link6` y, tras guardar, desaparecio el Attachment 5254 (quedaron 3934,7844,7856,7873). Fue una accion nativa valida.
- Al desconectar, RobotStudio restauro la transform local de 2526 a RowT [1.510795,-2.388717,-4.185816], que compone con el padre 7847 en pose mundo identidad/origen, no en el flange. No se llego a probar el efecto dinamico. Para no dejar la copia en un estado dudoso se descarto ese guardado y se restauro la copia estable previa al ensayo (que conserva Attachment5254 y la pose de montaje original). Tambien se probo Cortar/Pegar sobre el arbol y se revirtio con Deshacer; no se incorporo ningun cambio por esa via.

**Punto exacto de continuacion**
1. D esta pendiente. La copia `proyectoAbastecimiento_D_en_curso.rsstn` solo contiene marcos y CI vacio; el proyecto principal sigue en E.
2. Para que SetParent/Attacher puedan seleccionar las geometrias hijas hay que resolver primero, de forma nativa y reversible, como exponerlas o desacoplarlas de SC4/SC5 sin romper sus bindings, o cambiar a una arquitectura de componentes raiz con Attacher/Detacher. El intento de Desconectar demuestra que la UI puede quitar el Attachment5254, pero tambien modifica la transform local y aun no se ha validado que la logica de SC4 siga funcionando tras ello.
3. Solo despues: configurar y probar fisicamente un unico traslado, completar los cuatro, crear senales/estado reales, programa RAPID de tres ciclos y criterios de aceptacion. Nada de esto se ha ejecutado ni debe marcarse como hecho.


### Plan D2 propuesto - modulos de herramienta raiz intercambiables (PENDIENTE DE AUTORIZACION, NO INICIADO)

Estado: solo planificacion. No ejecutar ningun paso de esta seccion hasta que el usuario lo autorice expresamente. El proyecto principal sigue en E y `proyectoAbastecimiento_D_en_curso.rsstn` sigue siendo solo el avance parcial del intento anterior.

**Idea**
- Abandonar SetParent sobre geometrias anidadas. Cada herramienta sera un Smart Component raiz independiente que se mueve completo entre el flange y su marco de apoyo.
- `MOD_Ventosa`: componente raiz derivado de SC4, con `ventosa_4brazos`, LineSensor, Logica SR, Attacher/Detacher de piezas y senales de vacio. `MOD_Garra`: raiz derivado de SC5 con `garra_2` y su logica. La geometria debe quedar en identidad local dentro de su modulo.
- `PB_Portabridas`: componente raiz fijo unido al flange de robot2. Solo es el punto de montaje; no contiene herramientas. Los Attacher usaran como Parent este componente raiz (o el objeto grafico raiz que se valide en el laboratorio).
- `CI_CambioHerramienta`: logica central con Attacher/Detacher capaces de seleccionar como Child los Smart Components raiz `MOD_Ventosa` y `MOD_Garra`. `F_Apoyo_Garra` y `F_Apoyo_Ventosa` siguen siendo los destinos fijos.

**Fase 0 - Congelar y separar entornos**
- No tocar el proyecto principal ni SC4/SC5 del original durante los ensayos.
- Crear una copia nueva de laboratorio desde el estado valido E y otra copia de desarrollo D2. Conservar hashes. No editar XML/ZIP/PIM; solo lectura para verificar.
- En laboratorio podemos usar los marcos ya calculados como referencia, pero se crearan o copiaran con herramientas nativas en la copia D2.

**Fase 1 - Puerta tecnica: validar Attacher/Detacher con un modulo raiz desechable**
- Antes de desmantelar las herramientas actuales, crear un CI de prueba raiz pequeno y un CI portabridas de laboratorio unidos con herramientas nativas.
- Comprobar en simulado que un `Attacher` puede tener ese CI raiz como Child y el portabridas o `F_Apoyo_Ventosa` como Parent; que `Mount=true` mueve realmente el modulo, que `Detacher` lo libera y que `Attacher.Executed`/`Detacher.Executed` reflejan la finalizacion.
- Calibrar con un solo movimiento los campos Flange/Offset/Orientation si hicieran falta. Registrar en PIM solo como verificacion. Si el modulo no se mueve o no se puede volver a montar, detenerse en laboratorio y replantear antes de tocar SC4/SC5. No insistir con variantes sobre la estacion de trabajo.

**Fase 2 - Portabridas y modulo ventosa aislado**
- Construir/validar `PB_Portabridas` unido estaticamente al flange de robot2, sin herramienta dentro. Verificar su pose en PIM y que sigue al robot al accionar una articulacion.
- Obtener `MOD_Ventosa` raiz: primera opcion, sanear una copia de SC4 retirando sus uniones estaticas al robot y normalizando la geometria a identidad local; alternativa, reconstruirlo desde cero con los mismos componentes y bindings. No modificar aun SC4 del original.
- Verificar aisladamente que MOD_Ventosa conserva la logica existente de succion con caja/plancha/cojin antes de anadir el cambiador.
- Montarlo en PB_Portabridas y comprobar que solo existe una instancia visible y correctamente orientada.

**Fase 3 - Primer intercambio real: ventosa montada -> aparcada -> montada**
- Configurar en `CI_CambioHerramienta` solo los bloques necesarios para ventosa. Crear senales manuales de peticion y salidas de estado; los comandos seran pulsos.
- Aparcar: ejecutar el Detacher que corresponda, despu?s Attacher con Parent=F_Apoyo_Ventosa y Mount=true. Comprobar fisicamente que la geometria completa queda en el apoyo vertical disenado, sin penetracion y sin seguir al robot.
- Montar: Detacher del apoyo y Attacher hacia PB_Portabridas. Comprobar que vuelve a la brida en la pose de trabajo y que el sensor y la succion siguen funcionando.
- Mover robot2 unos grados en ambos estados: la herramienta montada debe seguirlo y la aparcada permanecer fija. Hacer capturas y registrar valores. Aun no se construye garra.

**Fase 4 - Modulo garra**
- Tras el exito de ventosa, obtener `MOD_Garra` raiz desde una copia de SC5 con geometria local identidad y logica de agarre propia; retirar solo sus uniones estaticas al robot y validarlo aislado con reposabrazos.
- Anadir al cambiador los Attacher/Detacher de garra: aparcarla en F_Apoyo_Garra y montarla en PB_Portabridas. Mantener la logica de agarre viajando dentro del modulo.

**Fase 5 - Estados exclusivos y confirmaciones reales**
- Definir dos estados deseados: VENTOSA_MONTADA con garra aparcada y GARRA_MONTADA con ventosa aparcada. El estado inicial debe ser VENTOSA_MONTADA.
- Las salidas `doVentosaMontada` y `doGarraMontada` no se activaran por el simple mando: se cambiaran con las salidas reales de finalizacion de Attacher/Detacher del modulo correspondiente, o con un bloque nativo de consulta de padre si se valida. Si no es posible obtener una confirmacion fiable, no se conectara el programa RAPID.
- Interlock: ignorar peticiones durante una secuencia y no permitir ambas montadas. Probar peticiones repetidas y simultaneas. Cada secuencia debe dejar el modulo inactivo quieto en el apoyo, nunca dos herramientas en el flange.
- Conservar en cada modulo las senales de agarre ya existentes; separar claramente senales de agarre de pieza y senales del cambiador.

**Fase 6 - E/S y RAPID de prueba en VC_Montaje**
- Crear E/S de controlador y mapearlas a las peticiones/confirmaciones del CI mediante el mecanismo de estacion/controlador que se valide. Mantener mapeo manual del CI como primer ensayo.
- Programa RAPID de prueba con tres iteraciones: partir de VENTOSA_MONTADA; pedir GARRA; esperar `doGarraMontada=1` y `doVentosaMontada=0` con timeout; pedir VENTOSA; esperar `doVentosaMontada=1` y `doGarraMontada=0`; repetir. Registrar contador, senales y errores. No usar temporizadores fijos como sustituto de confirmacion.
- Separar la prueba mecanica por senales manuales de la prueba RAPID; solo ejecutar esta tras pasar la primera.

**Fase 7 - Aceptacion y cierre**
- Matriz minima: estado inicial correcto; ventosa->garra->ventosa en ambos sentidos; herramienta activa sigue al robot; aparcada fija; sensor/agarre de ambas operativo tras intercambio; tres ciclos completos sin deriva; solo una montada; RAPID termina sin errores.
- Repetir con al menos tres ciclos manuales y luego tres con RAPID; comparar posiciones finales de ambos modulos con las iniciales en capturas/PIM. No guardar como final un estado de simulacion alterado: la estacion debe quedar guardada en estado inicial limpio.
- Solo entonces sustituir el proyecto principal por la version validada, guardar backup funcional y actualizar WORKFLOW con IDs definitivos, senales, resultados y limitaciones. Hasta ese cierre, D sigue pendiente.


### 28/12/2026 - F3-F implementada: E/S virtual de controladores y Station Logic

**Alcance y archivos**
- Se trabajo sobre la copia nueva `proyectoAbastecimiento_F_en_curso.rsstn`, tambien archivada como `docs/F3F/proyectoAbastecimiento_F3F.rsstn` (424323 bytes, SHA-256 `4A7EFBDD266508EEE65081C0342D8F38E02C38751C2D02D90041FF0BFAEE4124`). El proyecto principal `proyectoAbastecimiento.rsstn` sigue intacto (SHA-256 sin cambios respecto al tablero inicial).
- Se guardaron copias de seguridad de los directorios completos de `VC_Tubos` y `VC_Montaje` en `rs_work\VC_backup_20261228` antes de tocar sus configuraciones.
- Se preparo `docs/F3F/EIO_VC_Tubos.cfg` y `EIO_VC_Montaje.cfg` con formato RobotWare 8 (`EIO:CFG_1.0:8:0::`) y se cargaron mediante Controlador -> Cargar parametros, seguido de reinicio en caliente. La primera version con formato v5 genero avisos y no expuso los canales como simbrados; se sustituyo por v8 y ambos controladores arrancaron correctamente con las senales nuevas.
- Se creo `docs/F3F/conexiones_estacion_F3F.xlsx`, se importo mediante Station Logic -> Senales y conexiones -> Importar. RobotStudio informo `Importadas 13 conexiones` mas la existente de prueba, total 14 guardadas en PIM.

**Canales VC_Tubos**
- `doGarraTubos` DO -> `SmartComponent_3.diAttach`; `doSensorTubos` DO -> `SmartComponent_3.activo`; `SmartComponent_3.doAttached` -> `diGarraAcoplada` DI.
- `SmartComponent_2.sensorBandejaTubos`, `.sensorBandejaTubosFin`, `.sensorAGVTubos` -> entradas DI homonimas de VC_Tubos.

**Canales VC_Montaje**
- `doVentosaMontaje` DO -> `SmartComponent_4.diAttach`; `doSensorVentosa` DO -> `SmartComponent_4.activo`; `SmartComponent_4.doAttached` -> `diVentosaAcoplada` DI.
- `doGarraMontaje` DO -> `SmartComponent_5.diAttach`; `doSensorGarra` DO -> `SmartComponent_5.activo`; `SmartComponent_5.doAttached` -> `diGarraAcoplada` DI.
- `SmartComponent_2.sensorBandejaPiezas`, `.sensorCajaCarton` -> entradas DI homonimas de VC_Montaje.

**RAPID y verificacion**
- Se editaron los `Module1` de ambos controladores desde RAPID nativo y se pulsó Aplicar. RobotStudio mostro `Comprobado: VC_Tubos/RAPID/T_ROB1 Sin errores` y `Comprobado: VC_Montaje/RAPID/T_ROB1 Sin errores`. Los codigos fuente quedan en `docs/F3F/VC_*_Module1_F3F.mod`. Sustituyen al Module1 inicial que solo contenia variables persistentes F2 y `MoveAbsj` a Home.
- VC_Tubos ejecuto su `main`: `SetDO doSensorTubos,1`, `SetDO doGarraTubos,0`, espera, comprobacion de retorno, `SetDO doGarraTubos,1` durante 4 s, vuelta a 0, apagado/encendido de alimentacion de sensor y fin. Registro de estacion: `Programa iniciado`; tiempo de simulacion1.2 s con `SmartComponent_3.diAttach(1)` y `activo(1)`. Captura `docs/F3F/evidencias/01_VC_Tubos_RAPID_SC3_diAttach_1.png`.
- VC_Montaje ejecuto su `main`: encendio alimentacion de ambos sensores, mantuvo mandos a0, activo solo `doVentosaMontaje` durante4 s, lo volvio a0 y activo solo `doGarraMontaje` durante4 s, despues apago ambos y restauro alimentacion. A tiempo2.6 s se observaron SC4.diAttach=1, SC4.activo=1, SC5.diAttach=0, SC5.activo=1. A tiempo8.1 s se observaron SC4.diAttach=0, SC4.activo=1, SC5.diAttach=1, SC5.activo=1. Capturas `02_...ventosa_on.png` y `03_...garra_on.png`.
- Los retornos reales `doAttached` de SC3/4/5 permanecieron a0 porque en la prueba RAPID no habia pieza en el haz. Las tres conexiones de retorno estan guardadas en PIM y los programas RAPID leen las entradas; no se declara probado el nivel alto de retorno hasta repetir con varilla/reposabrazos/caja sometidos al sensor. La logica de agarre A/B/C ya fue validada por separado.
- Limpieza posterior: la senal de estacion `pruebaEstacion` fue eliminada con Station Logic -> Senales y conexiones -> Eliminar. El PIM guardado ya no la contiene y conserva las 14 conexiones.
- Durante la sesion RobotStudio sufrio varios cierres inesperados, se recuperaron los cambios con autoguardado y se reaplicaron los modulos. La copia F final se recupero, guardo y se versiona en la raiz del repositorio. El proyecto principal no se toca.

**F4 - estado**
- No iniciado. No existe aun ningun Source, Queue, LinearMover ni Sink de prueba en la estacion. La idea del spike debe hacerse en una copia aparte para no mezclar residuos con la copia F ya saneada. Lo unico realizado relacionado con F4 es la documentacion del plan y la generacion estatica de las cinco planchas de E.


### 28/12/2026 - Limpieza F3-F y spike F4: limpieza completada; spike NO operativo

- **Limpieza F3-F completada:** se abrio la copia F en RobotStudio, Station Logic -> Senales y conexiones, se selecciono `pruebaEstacion` y se pulso Eliminar. Station Logic mostro la tabla de senales de estacion vacia; se guardo la copia. Lectura posterior del PIM: `pruebaEstacion` ausente, `SignalDefinitions` vacio y 14 `IOConnections` presentes. Archivo `proyectoAbastecimiento_F_en_curso.rsstn`: 424323 bytes, 28/12/2026 09:30:30, SHA-256 `4A7EFBDD266508EEE65081C0342D8F38E02C38751C2D02D90041FF0BFAEE4124`.
- **F4 laboratorio:** se creo la copia separada `proyectoAbastecimiento_F4_lab.rsstn`. Se intento seguir la via fisica del companero. Las cintas `950_4000_h2` son **nativas de RobotStudio**. En el intento, el menu contextual Fisica obtenido al pulsar la tecla de menu sobre la instancia raiz del arbol solo mostro opciones de geometria de colision. Esto NO demuestra que las cintas no sean nativas ni que carezcan de propiedades fisicas: indica que el contexto usado no fue el adecuado o que la version instalada expone el menu de otra forma. Queda pendiente repetir el intento con clic derecho real sobre la cinta en la vista 3D o sobre su subparte/body nativo.
- Se cambio a la via cinematica propio del plan. Con herramientas nativas se creo `CI_CintaSpike` (antes SmartComponent_6) y se anadio `Source`. Se activo Transient y se selecciono PhysicsBehavior None. El autoguardado recuperado tras un cierre inesperado contiene ese Source, pero su ObjectRef Source sigue en -1: la asignacion textual cajaCarton no llego a persistirse como referencia valida.
- Se anadio `LinearMover`, con Direction [1000,0,0] mm y Speed 300 mm/s, pero el cierre inesperado ocurrio antes de que el autoguardado incluyera LinearMover; el archivo recuperado no lo contiene. No se llego a anadir Sink ni a crear enlaces Source.Copy->LinearMover.Object, Source.Execute ni Sink.Execute.
- **Resultado F4:** el spike NO esta operativo ni verificado. No se ha visto ninguna copia generada ni desplazada. La copia F4 es solo un taller parcial; no usarla como entrega. La via fisica debe reintentarse sobre las cintas nativas existentes sin volver a presuponer que no sirven. Proximo intento recomendado: abrir una copia limpia, seleccionar la cinta nativa directamente en la vista 3D y localizar Comportamiento/Anclado/Velocidad de superficie en el objeto correcto. La copia F4 actual sigue siendo solo un taller parcial da?ado por cierres.
- El proyecto principal y la copia F limpia no se tocaron para F4. `docs/F3F/README.md` actualizado con la limpieza.


### 28/12/2026 - F4: navegacion fisica corregida sobre la cinta nativa (spike aun parcial)

- **Correccion del intento anterior:** el menu Fisica limitado a colisiones se obtuvo por usar la tecla de contexto sobre el arbol. Con clic derecho real tras seleccionar la cinta en la vista 3D, `Fisica` muestra `Comportamiento`, `Material`, `Geometria de colision` y `Velocidad de superficie`. Las cintas `950_4000_h2` y `950_4000_h2_3` son nativas.
- **Configuracion guardada en `proyectoAbastecimiento_F4_lab.rsstn`:** sobre `950_4000_h2` ID5198 se aplico Comportamiento -> Anclado. PIM: `PhysicsMotionControl Value="1"`. Se abrio Velocidad de superficie, se marco Permitir, Speed300 mm/s, Lineal, Direction X=1 Y=0 Z=0 y Aplicar. PIM: `PhysicsSurfaceVelocity/Enabled=true`, `Speed=0.3`, `Direction=[1,0,0]`, `ControlPoints` vacio.
- Archivo de laboratorio guardado: 430604 bytes, 28/12/2026 10:49:39, SHA-256 `73EE5164EA901046BF99D738339077A9771B26084B2F6D56DB4C0B89A5883044`; versionado como `proyectoAbastecimiento_F4_lab.rsstn`. Evidencias y detalle en `docs/F4_lab/README.md`.
- **Pendiente para cerrar el spike:** la copia F4 sigue siendo laboratorio. `CI_CintaSpike` contiene un Source parcial sin plantilla valida enlazada; faltan plantilla fisica, Timer/disparo, copia visible arrastrada por la superficie a300 mm/s y Sink/retirada. No se ha observado ninguna copia moviendose; el spike NO esta terminado y no debe presentarse como tal.
- F3-F limpio no se modifica. El proyecto principal permanece intacto.
