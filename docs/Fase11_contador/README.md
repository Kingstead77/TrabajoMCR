# Fase 11 — Contador digital

Estación: `proyectoAbastecimiento_F11_contador.rsstn` (copia de la 10), 1141049 bytes, SHA-256 `35957775870884F694FF95BA197572FBB0E7AEBA7EDB850C9482A950F3A956ED`. Fecha: 02/01/2027.
Versión anterior: `proyectoAbastecimiento_F10_decoracion.rsstn`, sin modificar.

No cambian el RAPID, los controladores, las trayectorias ni las balizas.

## Qué ha cambiado

- **Contador:** una etiqueta de texto (marca) sobre el puesto de control sustituye a los cinco tambores. Desaparecen 13 bloques de `CI_PanelControl` y entran tres.
- **Eliminados:** `deco_estanteria`, `deco_empaquetado` y sus recuadros y rótulo en el suelo. Se mantiene el rótulo «ENTREGA DE TUBOS», que marca el final del recorrido del AGV.
- **Oculta:** `mercedes_VITO`, como la dejó el usuario en la versión anterior.
- **`deco_control`:** los mismos armarios y mesa, con una pantalla lisa en lugar de las ventanas de los tambores.

## Cómo funciona

`Counter` (tubos), `Counter_2` (montaje) y `Counter_3` (cajas) → `StringFormatter` → `MarkupControl` → `Markup_1`.

- Los contadores se ponen a cero al arrancar. El de cajas, también cuando vuelve el AGV.
- **Cambiar el texto:** propiedad `Format` de `StringFormatter`. `{T:i}`, `{M:i}` y `{C:i}` son los tres números. Para escribirlo en varias líneas hay que pegarlo desde otro programa.
- **Cambiar tamaño, color o posición:** propiedades de `MarkupControl`.

## Pruebas

| Prueba | Resultado |
|---|---|
| Unos 210 s seguidos | Tubos 3, montaje 4 y cajas 1-2-3-0, sin errores |
| Paso por 10, dando a mano la señal de bandeja con la simulación en marcha | Correcto y sin errores |
| Parar y volver a arrancar | Contadores a cero y balizas apagadas al parar |
| Cerrar, reabrir y 66 s más | Correcto |
| Comparación con la fase 10 | Solo cambian las piezas y conexiones del contador y lo eliminado |

No se ha repetido el análisis de choques: no hay piezas nuevas dentro del recorrido de robots ni AGV.

## A tener en cuenta

- La etiqueta mantiene su tamaño en pantalla al hacer zoom, y RobotStudio la esconde cuando la vista está muy lejos.
- `Markup_2` es una marca duplicada y oculta. Se creó por error y RobotStudio no la muestra en el árbol para poder borrarla. No afecta a nada.

## Archivos

- `modelos/`: suelo y puesto de control nuevos. El resto de la decoración está en `docs/Fase10_decoracion/modelos/`.
- `logica/`: conexiones y enlaces añadidos, y lista completa final.
- `calculo/`: generador de los modelos y comparador de estaciones.
