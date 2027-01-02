# Célula automatizada de abastecimiento (RobotStudio)

Simulación de una célula con dos robots ABB IRB 1300, dos cintas y dos AGV. Hecha con RobotStudio 2026 y RobotWare 8.3.1.

- **Tubos:** un robot llena una bandeja con 5 tubos y 3 varillas; la cinta la lleva a un AGV, que se la lleva y vuelve vacío.
- **Montaje:** el otro robot pone en cada bandeja una plancha, un cojín y dos reposabrazos, cambiando de ventosa a garra. La bandeja sale por una cinta curva. Después retira una caja de cartón y la deja en su AGV, que sale con cada tercera caja.

## Cómo ejecutarla

1. Abrir `proyectoAbastecimiento_F14_organizada.rsstn` y esperar a que los dos controladores estén en verde (abajo a la derecha).
2. Pestaña **Simulación**, **Reproducir**. No hay que tocar ninguna señal: funciona sin fin hasta pulsar **Parar**.

Tiempos: una bandeja de tubos cada 63 s y una vuelta de montaje cada 54 s. El AGV de montaje sale a los 2 min 42 s y después cada tres vueltas.

Las balizas se ponen en verde cuando el robot trabaja y en ámbar cuando espera la bandeja (tubos) o la cinta está en marcha (montaje). La etiqueta del puesto de control cuenta bandejas de tubos, bandejas de montaje y cajas en el AGV.

Cuando sale el AGV de montaje, un peatón cruza su carril: el AGV se detiene, avisa con un cartel rojo y sigue al quedar libre. Ocurre en la ida y en la vuelta.

`proyectoAbastecimiento_F9_integracion.rsstn` es la misma célula sin decoración, contadores ni balizas.

## Parar y volver a arrancar

Se puede pulsar **Parar** en cualquier momento y después **Reproducir**: todo empieza desde cero, con la ventosa puesta, los AGV en su sitio y los contadores a cero. No hace falta reiniciar los controladores.

**Pausa** detiene la simulación sin perder el ciclo.

## Dónde está cada cosa

La pestaña **Diseño** está ordenada en carpetas: zona de tubos, zona de montaje, AGV, piezas, seguridad y decoración. Fuera quedan los dos robots y los componentes inteligentes `CI_*`, que son la lógica de la célula. No mover las carpetas: moverían todo lo que contienen.

## Trayectorias y puntos

En la pestaña **Trayectorias y puntos** están los recorridos de los dos robots, en amarillo, y los puntos agrupados por puesto. Si se cambia el RAPID: **Sincronizar**, **Sincronizar con estación**. No usar **Sincronizar con RAPID**, porque podrían perderse partes del programa.

## Si algo no va

- **Las piezas quedan fuera de sitio o el programa se para al arrancar:** los controladores son comunes a todas las copias de la estación. Cargar el programa que corresponde: pestaña **RAPID**, **Programa**, **Cargar programa**, `docs/Fase13_simplificacion/rapid/VC_Tubos.pgf` y `docs/Fase13_simplificacion/rapid/VC_Montaje.pgf`. Si pregunta por sincronizar con la estación, cancelar.
- **Se abre una estación anterior:** cargar antes sus programas; la tabla está en `docs/Fase9_integracion/README.md`.
- **Faltan piezas a la vista con la simulación parada:** es normal. Las plantillas están ocultas y las piezas aparecen al arrancar.

## Documentación

- `WORKFLOW.md`: plan, estado y registro de pruebas.
- `handoff.md`: contexto para continuar el trabajo.
- `docs/FaseN_*/README.md`: detalle de cada fase.
