# handoff.md — Contexto para continuar la célula de abastecimiento

**Fecha del corte:** 28/12/2026. **Idioma de trabajo:** español.
**Repositorio:** `C:\Users\mario\Documents\4GIIROB\MCR\Trabajo`, rama `main`, remoto `origin` = `https://github.com/Kingstead77/TrabajoMCR.git`.
**Punto de partida de esta tanda:** `7589a78`. El commit de las fases 1 a 8 va justo después.
**Git:** el 28/12/2026 a las 20:47 el usuario autorizó subir a `main` las fases 1 a 8. Para lo que venga después, volver a pedir autorización. No están en Git: `backups/`, las carpetas `_to_delete/` ni los archivos sueltos de la raíz (capturas, PDF, modelos). Mantener al día `WORKFLOW.md` y este handoff.

---

## 0. ACTUALIZACIÓN 02/01/2027 15:45 — leer primero

- **Fase 14 hecha: «Diseño» en carpetas y nombres más claros.** Trabajar sobre `proyectoAbastecimiento_F14_organizada.rsstn` (1276794 bytes, SHA-256 `3B1B001F4B2654CDCCB2C9BF6833C9F7A4FA9522A077CC98B9121E6A1554DA7E`); copia en `backups/20270102_fase14_organizacion/`. Tabla de nombres antiguos y nuevos en `docs/Fase14_organizacion/README.md`; los documentos de fases anteriores usan los antiguos.
- **Árbol:** mover arrastrando, nunca cortar y pegar. El buscador del árbol evita fallar de fila al renombrar. Una carpeta nueva se crea dentro de la seleccionada: quitar antes la selección.
- **Programas de los controladores:** sin cambios, los de `docs/Fase13_simplificacion/rapid/`.
- **Git:** fases 11 a 14 con commit en `main`, autorizados por el usuario el 02/01/2027; el `git push origin main` lo hace él. Para lo posterior, volver a pedir autorización. No subir `estacionEmpaquetado/`: contiene archivos de licencia.

## 0.00. Actualización 02/01/2027 15:00 (fase 13; la estación de trabajo ya no vale)

- **Fase 13 hecha: RAPID simplificado, objetos de trabajo y trayectorias visibles.** Trabajar sobre `proyectoAbastecimiento_F13_simplificada.rsstn` (1276434 bytes, SHA-256 `925CD699728F8504EDB8FD87D2DFE2172FE516ED7EF5E89B36ECCA8E98494E44`); copia en `backups/20270102_fase13_final/` (pasos 1 y 2 en `…_1_limpieza/` y `…_2_logica/`). Detalle en `docs/Fase13_simplificacion/README.md`.
- **Programas cargados en los controladores:** los de `docs/Fase13_simplificacion/rapid/`. Deberían valer para F9 a F12 (mismas señales), sin probar.
- **Siguiente:** lo que indique el usuario. Propuesto: prueba de unión con `estacionEmpaquetado/`.
- **Sincronización:** tras cambiar el RAPID, «Sincronizar con estación». No usar «Sincronizar con RAPID»: la estación no guarda llamadas con parámetro, asignaciones ni `IF`. Las rutinas con parámetros no salen como trayectoria.
- **Rearranque:** corregido el roce con el cambiador; `Inicializar` recoge el brazo antes de girar.
- **Licencia de RobotStudio de este equipo:** Premium Educational, caduca el 16/01/2027.
- **Git:** fases 11 y 12 con commit en `main`, falta `git push origin main` (lo hace el usuario). La fase 13 no tiene commit: el usuario pidió expresamente no hacerlo.

## 0.0. Actualización 02/01/2027 13:20 (fase 12; la estación de trabajo ya no vale)

- **Fase 12 hecha: parada de seguridad del AGV de montaje, con peatón, y recta de 5 m.** Trabajar sobre `proyectoAbastecimiento_F12_seguridadAGV.rsstn` (1245935 bytes, SHA-256 `20DE2BECB077268BD4AA6C27782BB019D36A161E227EB97F6FAC22120EF63F3C`); copia en `backups/20270102_fase12_seguridadAGV/`. Detalle en `docs/Fase12_seguridadAGV/README.md`.
- `LinearMover2` no se puede detener a mitad; para parar y seguir hay que usar `LinearMover` con `Execute`. Con distancia 0 termina al instante, sin esperar la duración.
- Un enlace de propiedad recién importado no copia el valor que ya había: volver a asignar el origen.
- Para probar el AGV sin esperar: con la simulación en marcha, pulsar `diSalir` dos veces en las propiedades de `CI_AGVMontaje`, pasados los primeros 8 s.
- **Posible unión con la estación de empaquetado de otro grupo:** el final del AGV está en x = −4,33 m, y = −3,25 m. Falta saber qué estación tienen ellos y si es viable.
- **Siguiente:** lo que indique el usuario. No empezar sin indicación.
- **Git:** fases 11 (`36b0369`) y 12 con commit en `main`, autorizados por el usuario el 02/01/2027; falta `git push origin main` (lo hace él). Para lo posterior, volver a pedir autorización. No subir `estacionEmpaquetado/`: contiene archivos de licencia.

## 0.0. Actualización 02/01/2027 12:30 (fase 11; la estación de trabajo ya no vale)

- **Fase 11 hecha: contador digital.** Trabajar sobre `proyectoAbastecimiento_F11_contador.rsstn` (1141049 bytes, SHA-256 `35957775870884F694FF95BA197572FBB0E7AEBA7EDB850C9482A950F3A956ED`); copia en `backups/20270102_fase11_contador/`. Detalle en `docs/Fase11_contador/README.md`.
- Eliminadas la estantería y la zona de empaquetado; furgoneta oculta. El usuario descartó el terminal único del 30/12.
- Al borrar un bloque de un componente inteligente, sus conexiones quedan rotas (en rojo) y hay que eliminarlas a mano.
- Deshacer solo guarda 10 pasos, y las marcas no se pueden seleccionar ni borrar una vez creadas.
- **Siguiente:** ampliaciones que indique el usuario. No empezar sin indicación.
- **Git:** el 02/01/2027 el usuario autorizó el commit de la fase 11 en `main`; el push lo hace él. Para lo posterior, volver a pedir autorización.

## 0.0. Actualización 30/12/2026 10:25 (fase 10; la estación de trabajo ya no vale)

- **Fase 10 hecha: decoración, contadores y balizas.** Trabajar sobre `proyectoAbastecimiento_F10_decoracion.rsstn` (1513503 bytes, SHA-256 `CDB315A0ACB49F0B90FE945CB4A0EB23DBD7D4DD21CFC8C28B6B07419E7A09B7`); copia en `backups/20261230_fase10_decoracion/`. Detalle en `docs/Fase10_decoracion/README.md`.
- El RAPID y los controladores son los de la fase 9; la F9 queda como versión sin decorar, sin modificar.
- Todo lo nuevo se llama `deco_*`, `luz_*` o `tambor_*`, más `CI_PanelControl`. La lógica solo lee señales existentes.
- **Falta ver el paso de 9 a 10 en los contadores:** dejar la simulación 11 min y mirar el panel.
- No cambiar conexiones del panel con una bandeja en la cinta: la luz se queda encendida (solución en el README de la fase).
- **Siguiente:** puesto de montaje al final de la curva, versión sencilla, y después Pack & Go. No empezar sin indicación.
- **Git:** el 30/12/2026 a las 10:21 el usuario autorizó el commit de la fase 10 en `main`. El push lo hace él con `git push origin main`; para saber si está subido, `git fetch` y `git status -sb`. Para lo posterior, volver a pedir autorización.

## 0.0. Actualización 29/12/2026 13:45 (fase 9; la estación de trabajo ya no vale)

- **Las 9 fases están hechas.** Versión final: `proyectoAbastecimiento_F9_integracion.rsstn` (458452 bytes, SHA-256 `F8B22F950501B4460F1E7D30940FAE14E3D81E4D6C3D06B3DFB06D8E47FE6B32`); copia en `backups/20261229_fase9_integracion/`. Detalle en `docs/Fase9_integracion/README.md`; uso en `README.md`.
- Reproducir funciona sin fin; se puede parar en cualquier punto y volver a arrancar.
- **Los programas de `VC_Montaje` y `VC_Tubos` han cambiado y son compartidos.** Para abrir una estación anterior, cargar antes sus `.pgf` (tabla en el README de la fase 9).
- `portaAGVTubos` y `portaAGVMontaje` están ocultos a propósito: son lo que mueven los viajes de los AGV. Igual que `portabandejaCurva` en la curva.
- Nombres nuevos: `CI_Sensores`, `CI_GarraTubos`, `CI_Ventosa`, `CI_GarraMontaje` (antes `SmartComponent_2` a `_5`).
- Al parar, un `LinearMover2` o `Rotator2` interrumpido continúa en el siguiente arranque sobre su último objeto, aunque se le vacíe. Por eso los movimientos actúan sobre un soporte y no sobre la pieza.
- `proyectoAbastecimiento.rsstn` (entrega anterior) no se ha tocado. Decidir si se sustituye es cosa del usuario.
- **Git:** el 29/12/2026 a las 13:40 el usuario autorizó el commit de la fase 9 y subir a `main` todo lo pendiente (`b6acf9c`, `56d8830` y ese commit). Para saber si ya está en GitHub: `git fetch` y `git status -sb`. Para lo posterior, volver a pedir autorización.

## 0.0. Actualización 29/12/2026 11:50 (fase 8d; la estación de trabajo ya no vale)

- **Fase 8d hecha: el robot de montaje gira por el lado del cambiador.** Trabajar sobre `proyectoAbastecimiento_F8d_trayectoria.rsstn` (453047 bytes, SHA-256 `70F3F0B15AF23B4C4A3179661E13C3A949FE434F628182C7D0AF9A079A192CCE`); copia en `backups/20261229_fase8d_trayectoria/`. Detalle en `docs/Fase8d_trayectoria/README.md`.
- La bandeja para 468 mm más adelante (`LineSensor_3` en x=3066) y la plancha y el cojín intercambian su sitio en ella.
- **`VC_Montaje` es compartido y su programa ha cambiado:** las estaciones 8c, 8b y anteriores necesitan que se cargue antes `docs/Fase8_robotMontaje/VC_Montaje.pgf`.
- Si se mueve otra vez la parada, usar múltiplos de 7,2 mm (avance de la cinta por paso de simulación) y regenerar los puntos.
- **Siguiente: fase 9, integración (esfuerzo 5).** No empezar sin indicación.
- **Git:** el 29/12/2026 el usuario autorizó un commit local con las fases 8b, 8c y 8d. Ese commit y `b6acf9c` (fases 1 a 8) siguen sin subir a GitHub: tiene que hacerlo él con `git push origin main`. Para lo posterior, volver a pedir autorización.

## 0.0. Actualización 29/12/2026 11:00 (fase 8c; la estación de trabajo ya no vale)

- **Fase 8c hecha: dedos de las garras que se abren y cierran.** Trabajar sobre `proyectoAbastecimiento_F8c_dedos.rsstn` (452960 bytes, SHA-256 `EE78E04569C17EDBE2EE43D4CE4AA6A848C9AF668B41F8664718D6BB33B3A2A7`); copia en `backups/20261229_fase8c_dedos/`. Detalle en `docs/Fase8c_dedosGarra/README.md`.
- Solo se mueve `dedo1`; `dedo2` hace de tope, porque el programa apoya ahí cada pieza. El recorrido depende de la pieza: si cambia un tamaño, hay que cambiarlo.
- `dedo1` está marcado como no detectable por sensores a propósito.
- Versión anterior, con dedos fijos: `proyectoAbastecimiento_F8b_curva.rsstn`. El RAPID y los controladores son los mismos en todas.
- **Siguiente: fase 9, integración (esfuerzo 5).** No empezar sin indicación.
- Los cambios de las fases 8b y 8c no están en Git, y el commit `b6acf9c` (fases 1 a 8) sigue sin subir a GitHub.

## 0.0. Actualización 28/12/2026 22:40 (fase 8b; la estación de trabajo ya no vale)

- **Fase 8b hecha: cinta curva a la salida de montaje.** Trabajar sobre `proyectoAbastecimiento_F8b_curva.rsstn` (449407 bytes, SHA-256 `B4D6F1B6DCB185E8856798FF569A5911349FEC0936709032B6F7D18A6C02A20C`); copia en `backups/20261228_fase8b_curva/`. Detalle en `docs/Fase8b_cintaCurva/README.md`.
- `proyectoAbastecimiento_F4_cintas.rsstn` queda como versión anterior sin curva (fase 8), sin modificar; copia en `backups/20261228_antes_curva/`. Usa los mismos controladores.
- `portabandejaCurva` está oculta a propósito: es lo que mueve la curva.
- La rama remota `f4-cintas` es de un compañero y parte de otra estación. El usuario ha decidido trabajar solo con la local.
- **Siguiente: fase 9, integración (esfuerzo 5).** No empezar sin indicación. Ampliación pendiente que interesa al usuario: dedos de las garras que se abran y cierren.
- Los cambios de la fase 8b no están en Git.

## 0.0. Actualización 28/12/2026 20:00 (fase 8; la estación de trabajo ya no vale)

- **Fases 1 a 8 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (439928 bytes, SHA-256 `4842DE6B1BD94B71F28D3BC4844634A8AB551BC9271913ABE2BBDC6624F094E4`). **Siguiente: fase 9, integración (esfuerzo 5).** No empezar sin indicación del usuario.
- Reproducir ejecuta 2 bandejas de tubos (unos 2 min) y 6 vueltas de montaje con piezas reales (unos 6 min).
- Ocultos a propósito, además de los de antes: los cinco `cojin*`, `planchaMadera_6` y `reposabrazos_1`. Son las plantillas de `CI_CintaMontaje`.
- El programa de `VC_Montaje` necesita las señales de la fase 8. Copia previa del controlador: `backups/VC_Montaje_BACKUP_2026-12-28_F7_cambio/`.
- El bloque `Source` no copia la posición de la plantilla: hay que escribirla.
- Vídeos del avance: `docs/videos/fase8_tubos.mp4` y `docs/videos/fase8_montaje.mp4`. Se generaron a partir de «Exportar visor» (`.glb` con la animación de la simulación) y se renderizaron fuera; la grabadora de RobotStudio captura la pantalla con lo que haya delante.

## 0.0.0.0.0.0.0 Actualización 28/12/2026 18:00 (fase 7; el hash y la "siguiente fase" ya no valen)

- **Fases 1 a 7 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (435217 bytes, SHA-256 `28D89342A27AFBD3C19F9017870BCDD69F7A91EDB4280F2D1873524F2C7D829D`). **Siguiente: fase 8, robot de montaje con piezas (esfuerzo 5).** No empezar sin indicación del usuario.
- El cambio de herramienta es real (`CI_CambioHerramienta`). El plan D2 original queda superado: no hacen falta portaherramientas ni el adaptador de 40 mm.
- El programa de `VC_Montaje` no funciona con estaciones anteriores a esta fase. Copia previa del controlador: `backups/VC_Montaje_BACKUP_2026-12-28_F6_AGV/`.
- Pruebas sueltas, al principio de `Module1`: `bProbarCambio` (solo cambios) y `bProbarAgarre` (coge y devuelve una pieza de cada).
- En los paneles de propiedades: después de elegir en una lista, pulsar Aplicar dos veces y comprobar el valor saliendo y volviendo a entrar.
- En el diálogo de señales, un nombre no válido bloquea hasta el botón Cancelar: corregir el nombre primero.
- El detector de colisiones de RobotStudio marca los choques en la vista, no en la lista de mensajes.

## 0.0.0.0.0.0 Actualización 28/12/2026 17:00 (fase 6; el hash y la "siguiente fase" ya no valen)

- **Fases 1 a 6 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (418053 bytes, SHA-256 `C1A5D29219ABC18C31C35A46DCDCAF388B6D5028B07D3610872112D733CAE678`). **Siguiente: fase 7, cambio de herramienta (esfuerzo 4).** No empezar sin indicación del usuario. D2: autorizado solo el ensayo, en una copia.
- Reproducir ejecuta 2 bandejas de tubos (unos 2 min) y 4 ciclos de montaje con cajas reales (unos 4 min).
- Ocultos a propósito: `TuboMetal`, `Varilla`, `cajaMontaje`, `bandejaTubos`, `bandejaMotaje` (plantillas) y `cajaCarton`.
- Probar siempre tras cerrar y reabrir: las conexiones solo transmiten cambios.
- Tras una prueba fallida, comparar posiciones con la copia anterior antes de guardar: "Parar" no las restaura.
- El bloque `Repeater` borra 8 piezas por bandeja.
- Importar un enlace no copia el valor que ya hubiera: volver a asignarlo.

## 0.0.0.0.0 Actualización 28/12/2026 15:35 (fase 5; el hash y la "siguiente fase" ya no valen)

- **Fases 1 a 5 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (421307 bytes, SHA-256 `22B05E151B6BBE49D5C7959DC09A16A8C8BAFBE5A9B9CF977B080C8450DD67FE`). **Siguiente: fase 6, AGV (esfuerzo 3).** No empezar sin indicación del usuario.
- Reproducir ejecuta dos bandejas de tubos con piezas (107 s) y una de montaje en vacío.
- `TuboMetal` y `Varilla` están ocultos a propósito: son las plantillas de las piezas.
- `Source.Copy` se vacía al borrar copias anteriores: no usarlo para saber qué pieza se acaba de dejar.
- Exponer propiedades de un componente: el desplegable se maneja con letras; al marcar la dirección, la propiedad cambia sola y hay que volver a elegirla.
- Programa de tubos: `docs/Fase5_robotTubos/VC_Tubos.pgf`.

## 0.0.0.0 Actualización 28/12/2026 14:40 (fase 4; el hash y la "siguiente fase" ya no valen)

- **Fases 1 a 4 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (415024 bytes, SHA-256 `EF9DC8F03469E97FBDB1BE882928CF5F81E9546B363A1231974DB74C4B43105E`). **Siguiente: fase 5, robot de tubos (esfuerzo 4).** No empezar sin indicación del usuario.
- **Requisito del usuario:** movimientos coherentes, recorrido corto y sin posturas raras. Solo posturas de frente. `docs/Fase4_RAPID/calculo` tiene el planificador.
- Escenario activo: el que incluye los robots. Reproducir ejecuta un ciclo en vacío (unos 60 s). `Prueba_Cintas` sigue disponible para mover las cintas a mano.
- Ajustes al principio de cada `Module1`: `bEnsayoSinPieza`, `nBandejasObjetivo` (0 = sin fin), `bProbarAgarre`, `bTraza`.
- Cargar programas: ficha RAPID, Programa, Cargar programa, `docs/Fase4_RAPID/VC_*.pgf`. Cancelar la sincronización con la estación.
- RAPID no admite `AND NOT x`: escribir `AND (NOT x)`.

## 0.0.0 Actualización 28/12/2026 13:40 (fase 3; el hash, el escenario y la "siguiente fase" ya no valen)

- **Fases 1, 2 y 3 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (421475 bytes, SHA-256 `B6A6812F12FD7886BE832C421F112E4ED4920466D227F843C17438CFB7DA0C8C`). **Siguiente: fase 4, E/S y RAPID base (esfuerzo 3).** No empezar sin indicación del usuario.
- Escenario activo: `Prueba_Cintas` (sin controladores). Para probar RAPID hay que volver al otro escenario en Configuración de simulación.
- La cinta de montaje arranca con el flanco de `diMarcha`; para volver a arrancarla, 0 y luego 1.
- D2: autorizado solo el ensayo de la fase 7, en una copia.
- En los diálogos de señales, el ratón solo da el foco: marcar casillas con espacio y aceptar con Intro.

## 0.0 Actualización 28/12/2026 13:10 (fase 2; el hash y la "siguiente fase" ya no valen)

- **Fases 1 y 2 hechas.** Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn` (422050 bytes, SHA-256 `544BFAB94E1405E2C2F94B26BDF604FA7AFC2C9C4CAB279F0D0ED7EE54BF9C21`). **Siguiente: fase 3, cinta de montaje (esfuerzo 3).** No empezar sin indicación del usuario.
- Posiciones listas para usar en `MPosTubos` y `MPosMontaje` (cargados en los controladores; fuentes en `docs/Fase2_alcance/`). Consecuencias para cada fase, en el corte vigente de `WORKFLOW.md`.
- `VC_Tubos` es ahora Type A y lo comparten todas las copias de la estación. Copia previa: `backups/VC_Tubos_BACKUP_2026-12-28/`.
- Con el escenario original, Reproducir lanza la validación de alcance (unos 35 s). Se apaga poniendo `bValidarAlcance` a FALSE en `Module1`. `Prueba_Cintas` no usa los controladores.
- Al releer un fichero de HOME, cerrar antes su pestaña: el editor muestra la versión antigua.
- Cambiar opciones de un controlador borra RAPID y E/S: copia de seguridad, recargar módulos, `Cargar parámetros` con `docs/F3F/EIO_*.cfg` y reiniciar.

## 0.1 Actualización 28/12/2026 11:55 (fase 1; los hashes y la "siguiente fase" ya no valen)

- **Trabajar sobre `proyectoAbastecimiento_F4_cintas.rsstn`** (427095 bytes, SHA-256 `F078399A520CB11CA746166C45A0C005355E89F6C4F70ADC7254BF93B3665EDB`). Contiene todo lo de F más `CI_CintaTubos`, validado. Sustituye a las secciones 3.8 y 5: la vía física de `_F4_lab` está descartada.
- La hoja de ruta de 9 fases está en el corte vigente de `WORKFLOW.md`. **Siguiente: fase 2, alcance y posiciones (esfuerzo 2).** No empezar sin indicación del usuario.
- Los controladores tienen ahora los módulos RAPID de prueba F3-F. El `Module1` de F2 (variables PERS) está en `docs/F4_cintas/VC_*_Module1_F2.mod`.
- Copias: `backups/20261228_inicio_sesion/` (estado de partida con SHA256SUMS) y `backups/20261228_fase1_cinta_tubos/`.
- Decisiones del usuario pendientes: autorizar D2 (fase 7) y si `_F4_cintas` pasa a ser la estación principal.

**Trucos de RobotStudio comprobados hoy**

- Conexiones E/S en bloque: Señales y conexiones -> Importar, con un .xlsx del formato de `docs/F4_cintas/`. Sirve en CI y en estación, y añade sin borrar.
- Propiedades de objeto (Source, Child...): elegir en el desplegable, no escribir el nombre.
- Tras importar conexiones, alternar la señal de origen una vez para que se propague un 1 preexistente (en sensores: `sensoresActivos` 1-0-1).
- Diálogo de señales: confirmar con Intro; el clic en Aceptar a veces solo confirma el campo.
- Al iniciar la simulación se aplican los módulos RAPID pendientes del editor. Cerrar o revisar el editor antes.
- Parar no restaura las señales: dejar `diMarcha=0` y retirar la bandeja antes de guardar.

---

## 1. Reglas de trabajo que no se deben romper

- Trabajar en RobotStudio con **herramientas nativas de edición**. No parchear nunca el XML/PIM/ZIP del `.rsstn`. Las lecturas del PIM son solo verificación en frío.
- No presentar como terminado nada que no se haya visto funcionar o verificado en el archivo guardado. Señales configuradas no equivalen a movimiento real.
- Proteger `proyectoAbastecimiento.rsstn`: es la entrega válida. Los ensayos van en copias `_D_en_curso`, `_F_en_curso`, `_F4_lab`, etc.
- Antes de cambios de controladores, copiar sus directorios completos de `C:\Users\mario\Documents\RobotStudio\Virtual Controllers`.
- Tras cambios de Smart Components, **Ctrl+S** y comprobar número de bytes/hash y PIM. RobotStudio 2026 se ha cerrado inesperadamente muchas veces; el autoguardado suele recuperar trabajo, pero puede quedarse atrás respecto a lo último aplicado.
- No hacer `git add`, `git commit` ni `git push` mientras el usuario no lo diga. Los commits `82777be`, `93d3c44`, `3b43856` y `7589a78` ya estaban publicados antes de esta orden.

---

## 2. Corte actual de archivos y estaciones

| Archivo | Qué es | Estado verificado |
|---|---|---|
| `proyectoAbastecimiento.rsstn` | **Estación principal válida** | F3-A, B, C, E terminadas. F3-F/D no están incorporadas aquí. 423700 bytes; SHA-256 `D9FA1E570F205DC017ECD743645378AC5DB9F7C054DE54FF7C41DCCEFB1CA9E7`. |
| `proyectoAbastecimiento_D_en_curso.rsstn` | Copia de laboratorio D | Solo marcos de apoyo y CI vacío. **No funcional**. 436538 bytes; SHA-256 `59478BC0E8FFE315CE9132CA37BFE60E07C4DB1522445757680DE82CD8165E7B`. |
| `proyectoAbastecimiento_F_en_curso.rsstn` | Copia de trabajo F3-F limpia | 14 conexiones E/S y EIO/RAPID aplicados. Sin señal de prueba. 424323 bytes, 28/12/2026 09:30:30; SHA-256 `4A7EFBDD266508EEE65081C0342D8F38E02C38751C2D02D90041FF0BFAEE4124`. No usarla para el ensayo F4. |
| `proyectoAbastecimiento_F4_lab.rsstn` | Taller F4 separado | Cinta nativa configurada físicamente; CI parcial sin plantilla. 430604 bytes, 28/12/2026 10:49:39; SHA-256 `73EE5164EA901046BF99D738339077A9771B26084B2F6D56DB4C0B89A5883044`. **No es todavía un spike funcional.** |
| `WORKFLOW.md` | Plan y registro vivo | Contiene tablero histórico y registro de sesiones. Actualizado con el corte vigente. |
| `docs/F3F/` | Evidencias y recursos F3-F | README, EIO `.cfg`, Excel de conexiones, fuentes `.mod` y capturas. |
| `docs/F4_lab/` | Evidencias y estado F4 | README y capturas del panel de velocidad de superficie. |

Backups de trabajo adicionales en `%TEMP%\opencode\rs_work` (temporales de esta máquina; no forman parte del repo): `F_FINAL_limpia_sin_pruebaEstacion.rsstn`, `F4_native_conveyor_configured.rsstn`, copias `VC_backup_20261228`.

Los `.rsstn.bak` son copias automáticas de RobotStudio: no versionarlos.

---

## 3. Lo que ya está hecho

### 3.1 Base de controladores y activos

- RobotWare OmniCore 8.3.1 sobre RobotStudio 2026; dos controladores virtuales `VC_Tubos` y `VC_Montaje`.
- Tareas RAPID `T_ROB1`; variables/contadores persistentes F2; `Home` ejecutado históricamente en ambos.
- `SmartComponent_2` con los cinco sensores de estación verificados.
- Geometría disponible: seis tubos (`TuboMetal`, `_5…_9`), seis varillas (`Varilla`, `_2…_6`), reposabrazos, cojines, caja, garras, ventosa y soporte nativo de cambio.

### 3.2 F3-A — herramienta de tubos, terminada

- `SmartComponent_3` ID **7828**, sobre robot 1 `IRB1300A_7_140__01`.
- Hijos: `garra` 2674, `LineSensor_6` 7833, `Attacher` 7838, `Detacher` 7839, `LogicSRLatch` 7840, NOT `LogicGate` 7841, AND `LogicGate_2` 7845.
- Lógica de latch correcta: `AND(SensorOut, diAttach) → Set`; `NOT(diAttach) → Reset`. `activo` habilita sensor.
- Validada físicamente con varilla y `TuboMetal_9`: `diAttach=1` acopla y la pieza sigue al robot al mover J1; `diAttach=0` libera y deja la pieza inmóvil. Con `diAttach=0` el sensor no activa el latch.
- Attacher/Detacher `Execute`/`Executed` son pulsos AutoReset: ver `(0)` tras ordenar es normal.

### 3.3 F3-B — ventosa de montaje, terminada y confirmada por usuario

- `SmartComponent_4` ID **7847**, unido originalmente al flange del robot 2 mediante Attachment 7856; contiene `ventosa_4brazos` ID2526 (hilo cinemático 2527/2528).
- Hijos internos: `Attacher` 7851 (`Parent=ventosa_4brazos`, `Mount=false`, Offset cero), `Detacher` 7852 (`KeepPosition=true`), latch 7853, AND 7854, NOT 7855, `LineSensor` 7858.
- Señales `diAttach`, `activo`, `doAttached`.
- Bindings reales `7858.SensedPart → 7851.Child → 7852.Child`.
- Ensayo con `cajaCarton`: detección real, `diAttach=1 → doAttached=1`; a 0 → salida 0. Usuario confirmó que la sujeción funciona.
- Ojo: el Attachment 5254 robot→2526 es la unión directa antigua que fijaba la geometría al robot; no confundir con los adjuntos del cambio.

### 3.4 F3-C — garra_2 de montaje, terminada y confirmada por usuario

- `SmartComponent_5` ID **7864**, unido al flange robot2 por Attachment 7873.
- Hijos: `garra_2` 7829, `LineSensor` 7865, `Attacher` 7867 (`Parent=garra_2`, `Mount=false`), `Detacher` 7868 (`KeepPosition=true`), latch 7869, AND 7870, NOT 7871.
- Para el ensayo se normalizó `garra_2` local a identidad y se colocó temporalmente `reposabrazos_1` en el haz. Usuario validó agarre/liberación.
- **Limitación de la estación principal:** SC4 y SC5 están ambos en el mismo flange por los ensayos B/C; herramientas superpuestas. No existe intercambio automático.

### 3.5 F3-E — cinco planchas, terminada

Creadas con `Duplicar → Lineal → Mundo`, cuatro copias, paso vector mundo `[5.539, 11.337, 18.021] mm` = 22 mm por la normal local RowZ `[0.251819,0.515294,0.819182]`. Misma orientación.

| ID | Nombre | RowT (m) |
|---:|---|---|
| 5243 | `planchaMadera_2` | `[1.694213,-4.071092,0.532135]` |
| 7875 | `planchaMadera_3` | `[1.699752,-4.059755,0.550156]` |
| 7877 | `planchaMadera_4` | `[1.705291,-4.048418,0.568177]` |
| 7879 | `planchaMadera_5` | `[1.710830,-4.037081,0.586198]` |
| 7881 | `planchaMadera_6` | `[1.716369,-4.025744,0.604219]` |

Son cinco mallas reales estáticas. No hay aún respawn dinámico; pertenece a F4.

### 3.6 F3-D — cambiador bloqueado; solo laboratorio

Hecho en `_D_en_curso` con UI nativa:

- `F_Apoyo_Garra` ID **7883**, raíz: T `[3.293,-3.662,0.946] m`; X `[0,0,-1]`, Y `[0,1,0]`, Z `[1,0,0]`. Es la pose original de `garra_2`.
- `F_Apoyo_Ventosa` ID **7885**, raíz: T `[3.328741,-3.1087,0.9950002] m`, identidad. Propuesta vertical centrada en horquilla derecha; comprobación geométrica con STL sin penetración a Z≥0.995; no probada dinámicamente.
- `CI_CambioHerramienta` ID7890 con `Detacher`7891 y `Attacher`7892 sin configurar.
- `CI_SetParent_EnsayoSinHijos` ID7887 con `SoltarVentosa`7888 es residuo abandonado no funcional.

**Bloqueo real:** las listas nativas de `SetParent.Child` y Attacher/Detacher solo exponen objetos raíz. `ventosa_4brazos`2526 y `garra_2`7829 están anidados y no aparecen; texto manual no valida. `Attacher.Parent` acepta raíces como frames/SmartComponents; `Detacher.Child` también raíces. En laboratorio se probó Desconectar sobre geometría anidada: quitó Attachment5254 pero cambió transform local a inversa/origen; se revirtió. No hay solución D implementada.

**Plan D2 propuesto, no autorizado/no iniciado:** reconstruir cada herramienta como Smart Component raíz independiente (`MOD_Ventosa`, `MOD_Garra`) que se mueva completo entre portabridas fijo y marco de apoyo usando Attacher/Detacher. Requiere puerta técnica con módulo desechable. No tocar D hasta decisión del usuario.

### 3.7 F3-F — E/S virtual, implementada y probada en copia F limpia

Se puede considerar cerrada la parte de canales de mando y cableado. Queda una prueba de retorno en alto con pieza real, más propia de aceptación F3-G.

**Controladores**

- `docs/F3F/EIO_VC_Tubos.cfg` y `EIO_VC_Montaje.cfg` en formato `EIO:CFG_1.0:8:0::`.
- Cargados con Controlador → Cargar parámetros y reinicio en caliente. No usar formato v5 antiguo: generó avisos y no expuso bien los canales.
- VC_Tubos DO: `doGarraTubos`, `doSensorTubos`; DI: `diGarraAcoplada`, `sensorBandejaTubos`, `sensorBandejaTubosFin`, `sensorAGVTubos`.
- VC_Montaje DO: `doVentosaMontaje`, `doSensorVentosa`, `doGarraMontaje`, `doSensorGarra`; DI: `diVentosaAcoplada`, `diGarraAcoplada`, `sensorBandejaPiezas`, `sensorCajaCarton`.

**Station Logic — 14 conexiones guardadas**

| Origen | Señal | Destino | Señal/propiedad |
|---|---|---|---|
| VC_Tubos | doGarraTubos | SC3 | diAttach |
| VC_Tubos | doSensorTubos | SC3 | activo |
| SC3 | doAttached | VC_Tubos | diGarraAcoplada |
| SC2 | sensorBandejaTubos | VC_Tubos | sensorBandejaTubos |
| SC2 | sensorBandejaTubosFin | VC_Tubos | sensorBandejaTubosFin |
| SC2 | sensorAGVTubos | VC_Tubos | sensorAGVTubos |
| VC_Montaje | doVentosaMontaje | SC4 | diAttach |
| VC_Montaje | doSensorVentosa | SC4 | activo |
| SC4 | doAttached | VC_Montaje | diVentosaAcoplada |
| VC_Montaje | doGarraMontaje | SC5 | diAttach |
| VC_Montaje | doSensorGarra | SC5 | activo |
| SC5 | doAttached | VC_Montaje | diGarraAcoplada |
| SC2 | sensorBandejaPiezas | VC_Montaje | sensorBandejaPiezas |
| SC2 | sensorCajaCarton | VC_Montaje | sensorCajaCarton |

`docs/F3F/conexiones_estacion_F3F.xlsx` es el libro nativo exportado/importado. Truco: Station Logic exporta Excel OOXML minimalista; se puede generar libro con filas y usar Importar. En la primera exportación con ese libro openpyxl no fue leído; preservando el OOXML `t="str"` sí.

**RAPID de prueba**

- Se reemplazó el `Module1` placeholder (solo Home) de cada controlador por pruebas E/S. Fuentes en `docs/F3F/VC_Tubos_Module1_F3F.mod` y `VC_Montaje_Module1_F3F.mod`.
- Verificados y aplicados: log `Comprobado: VC_Tubos/RAPID/T_ROB1 Sin errores` y lo mismo VC_Montaje.
- VC_Tubos: `doGarraTubos 0→1→0`; en simulación viva SC3 `diAttach(1)` y `activo(1)`; retorno `diGarraAcoplada` permaneció 0 sin pieza en haz.
- VC_Montaje: encendió sensores; a 2,6 s SC4 `diAttach=1/activo=1`, SC5 `diAttach=0/activo=1`; a 8,1 s SC4 `diAttach=0/activo=1`, SC5 `diAttach=1/activo=1`. Prueba de exclusividad de mandos correcta.
- Capturas en `docs/F3F/evidencias/`.
- **No verificado en alto:** los tres retornos `doAttached → di…Acoplada` no se ejercitaron con una pieza física en el haz. Están cableados y persistidos. No confundir con la validación A/B/C ya hecha.
- La señal de estación ficticia `pruebaEstacion` usada para exportar fue **eliminada**. PIM de F limpia: `SignalDefinitions` vacío, `pruebaEstacion` ausente, 14 conexiones. No recrearla en la estación final.

### 3.8 F4 — laboratorio parcial; spike NO terminado

**Hallazgo corregido:** `950_4000_h2` y `950_4000_h2_3` son activos **nativos**. El menú Física con solo colisiones se obtuvo por usar tecla de contexto sobre el árbol. La forma correcta es clic derecho real sobre la cinta; en la copia F4 se abrió con la pestaña Diseño tras seleccionar/realzar el objeto.

**Hecho y persistido en `proyectoAbastecimiento_F4_lab.rsstn`**

- Cinta `950_4000_h2`, ComponentInstance ID **5198**. Física → Comportamiento → **Anclado**. PIM `PhysicsMotionControl Value="1"`.
- Física → **Velocidad de superficie**. Panel izquierdo: Permitir marcado; Velocidad `300,00 mm/s`; Linear; Direction `[1,0,0]`; Aplicar. PIM `PhysicsSurfaceVelocity`: `Enabled=true`, `Speed=0.3` m/s, Direction X1 Y0 Z0, ControlPoints vacío.
- Evidencia `docs/F4_lab/evidencias/01_...png`; detalle `docs/F4_lab/README.md`.
- La otra cinta `950_4000_h2_3` ID5201 sigue con `PhysicsMotionControl=0` (Inactiva).

**Restos del enfoque cinemático**

- `CI_CintaSpike` (antes SmartComponent_6, dentro de F4 lab) está parcial. Contenía un `Source` con `Transient=true` y `PhysicsBehavior=None` (PIM), pero `Source.Source` seguía con ObjectRef -1. El texto `cajaCarton` se vio en UI pero no persistió como referencia válida. No contiene Timer, LinearMover persistido, Sink, plantilla ni enlaces. No usar como terminado.
- La vía cinemática se abandonó al descubrir que la física nativa sí estaba disponible.

**Estado exacto del último intento**

- Tras configurar la cinta se intentó crear el ortoedro de plantilla con Modelado → Sólido. RobotStudio se cerró inesperadamente antes de completarlo. No se añadió ningún solido nuevo.
- Por tanto faltan: plantilla física visible (ortoepípedo/caja), asignar `Source.Source`, Transient/Dynamic, Timer o señal de disparo `Execute`, simular arrastre real a 300 mm/s y comprobar segunda activación; después Sink/retirada, parada y reanudación.
- No se ha visto ninguna copia creada ni movida. El spike sigue **NO operativo**.

---

## 4. Preguntas/decisiones abiertas

- **D2:** ¿autoriza el usuario reconstruir herramientas como módulos raíz? Sin ello D sigue pendiente y no hay que forzar SetParent.
- **F4:** continuar con física nativa (recomendado y ya iniciado) usando plantilla propia; el enfoque cinemático no prosperó.
- Fases posteriores F5 AGVs, F6 robot tubos, F7 robot montaje, F8 integración no iniciadas. F3-G global pendiente. PARTE importante de F7 depende de D.

---

## 5. Cómo continuar F4 sin repetir errores

1. Abrir la copia F4 guardada (hash arriba). Si RobotStudio muestra avisos de módulos RAPID autoguardados, son de VC_Tubos/VC_Montaje por las pruebas F3-F; aceptar para poder seguir. No reaplicar nada que cambie la estación principal.
2. La cinta 5198 ya está lista. No reconfigurar salvo verificación.
3. Crear ortoedro de prueba con ribbon Modelado → Sólido → Ortoedro o desde biblioteca. Puede usarse un objeto simple nuevo. Registrarlo y guardar inmediatamente.
4. Mapear coordenadas: cinta nativa 5198 RowT `[0.293520166,-0.742227422,0] m`, RowX `[1,0,0]`, RowY `[0,1,0]`, RowZ `[0,0,1]`. El dato del compañero para cinta nueva a origen era esquina `(100,325,500) mm`, size400×300×250. Para 5198 trasladar por su RowT: candidato `(393,-417,500) mm`. Verificar visualmente y por simulación; no dar por bueno sin observarlo.
5. Configurar Source con el template real mediante dropdown nativo (no solo teclear texto) y PhysicsBehavior Dynamic, Transient true; colocar en zona de carga de la cinta.
6. Añadir Timer (StartTime0, Interval15s, Repeat) o señal manual; conectar `Timer.Output → Source.Execute` mediante Señales y conexiones / Excel nativo. Alternativamente Signal manual para prueba controlada.
7. Iniciar simulación y tomar evidencia de: copia visible, caída/apoyo en cinta, desplazamiento +X a300 mm/s; segunda copia; tras parar, copias transient desaparecen. Solo entonces añadir Sink/retire.
8. Guardar con Ctrl+S, comprobar PIM/hash y documentar. No git hasta autorización.

---

## 6. Lecciones de RobotStudio 2026 en esta máquina

- La app se cerró repetidamente durante sesiones largas y al usar menús contextuales transitorios. **Guardar tras cada hito**. Al reabrir suele aparecer “Guardado automático: ¿desea cargar?”; elegir Sí. Puede haber avisos de RAPID autoguardado; no confundir copia recuperada con archivo de disco hasta salvar.
- El diálogo “controladores virtuales en ejecución” al arrancar: Sí termina restos. No matar forzadamente si se puede evitar.
- La lectura del `.rsstn` mientras está abierto puede fallar por bloqueo; copiar o leer ZIP en ciertos momentos funcionó. Para hash final cerrar o usar copia hecha tras guardado.
- CUA/AT-SPI puede colgarse con tablas WPF grandes; usar capturas reales y entrada nativa de teclado/ratón con moderación. El estado de ventanas/pids cambia tras cada reinicio.
- Atajos/helpers temporal `ui*.ps1` en `%TEMP%\opencode\rs_work` usan HWND/PID fijos; se deben regenerar si cambia. No están versionados.
- En cajas WinForms de propiedades, `setValue` UIA a veces no confirma el objeto. En WPF de componentes, pegar texto deja texto visible, pero puede no resolver binding real. **Verificar siempre ObjectRef/valor en PIM guardado.**
- En RAPID, al recuperar autoguardado vs controlador pueden quedar versiones distintas; ventana Comparar. Aplicar de nuevo ambos módulos y guardar. Los fuentes `.mod` versionados son la referencia.
- Estación principal sigue sin F3-F/F4. Si el usuario pide fusionar, decidir con él cómo llevar cambios de copias a principal; no editar XML a mano.

---

## 7. Evidencias y documentación existentes

- `WORKFLOW.md`: secciones de alcance/plan originales, registro cronológico F1→F4 y tablero al inicio. El registro histórico contiene afirmaciones antiguas ya superadas (p. ej. “F4 no iniciado” antes del laboratorio, o notas erróneas de cintas no nativas corregidas). **Para estado actual mandan el bloque de corte añadido el 28/12 y este handoff.**
- `docs/F3F/README.md`: detalle E/S, pruebas y limitaciones.
- `docs/F4_lab/README.md`: estado cinta nativa y pendientes; no actualizado con el último intento fallido de ortoedro (sí recogido aquí y en WORKFLOW).
- `docs/F3F/evidencias/*.png`, `docs/F4_lab/evidencias/*.png`.
