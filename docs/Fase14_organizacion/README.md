# Fase 14 — Pestaña «Diseño» organizada en carpetas

Estación: `proyectoAbastecimiento_F14_organizada.rsstn` (copia de la 13), 1276794 bytes, SHA-256 `3B1B001F4B2654CDCCB2C9BF6833C9F7A4FA9522A077CC98B9121E6A1554DA7E`. Hecha el 02/01/2027.
Versión anterior: `proyectoAbastecimiento_F13_simplificada.rsstn`, sin modificar.

Solo cambia la organización del árbol y 14 nombres. RAPID, puntos, trayectorias, conexiones y posiciones son los de la fase 13.

| Carpeta | Contenido |
|---|---|
| `1_Zona_Tubos` | `cinta_tubos`, `estanteria_tubos`, `base_robot_tubos` |
| `2_Zona_Montaje` | `cinta_montaje`, cinta curva (estructura, rodillos y portabandeja), `rampa_planchas`, `pila_cojines`, `soporte_reposabrazos`, `cambiador_herramienta`, `base_robot_montaje` |
| `3_AGV` | `AGV_tubos`, `AGV_montaje` y sus portacargas |
| `4_Piezas` | Bandejas, cajas, planchas, cojines, reposabrazos, tubos y varillas (32) |
| `5_Seguridad` | Vallado, `valla_1`, `valla_2`, balizas y luces |
| `6_Decoracion` | Suelo, operario, peatón, control, expositor y `mercedes_VITO` (oculta) |

Fuera de carpetas: los dos robots y los 13 componentes inteligentes `CI_*`.

## Nombres cambiados

| Antes | Ahora |
|---|---|
| `950_4000_h2` / `950_4000_h2_3` | `cinta_tubos` / `cinta_montaje` |
| `baseRobot` / `baseRobot_2` | `base_robot_tubos` / `base_robot_montaje` |
| `Flexley_Mover_AMRP603__01` / `…_01_2` | `AGV_tubos` / `AGV_montaje` |
| `Fence_2500` / `Fence_2500_2` | `valla_1` / `valla_2` |
| `rackTuberiasV2` | `estanteria_tubos` |
| `stackRespaldos_2` | `rampa_planchas` |
| `stackCojines_2` | `pila_cojines` |
| `stackReposabrazos_2` | `soporte_reposabrazos` |
| `cambioHerramienta_2` | `cambiador_herramienta` |
| `bandejaMotaje` | `bandejaMontaje` (errata) |

## Comprobaciones

| Prueba | Resultado |
|---|---|
| 78 elementos comparados por identificador con la fase 13 | Ninguno falta ni se ha movido; misma visibilidad (`resultados/comparacion_F13_F14.txt`) |
| Conexiones y uniones | 417 de 417 y 4 de 4 |
| 305 s grabados y comparados con la fase 13 | Mismos tiempos de ciclo y contadores. Piezas, AGV y peatón reposan en los mismos sitios (0,00 mm). Salida del AGV con tercera caja y cruce del peatón incluidos |
| Choques | Ninguno nuevo en el ciclo (`resultados/choques.txt`) |
| Parar y volver a arrancar, 95 s | Correcto |
| Cerrar, reabrir y 89 s más | Correcto |

En el rearranque, la ventosa toca un reposabrazos del soporte durante 0,1 s. La simulación se paró justo mientras la garra cogía uno, y al reiniciar la ventosa aparece ya puesta en ese lugar. Es de los pocos casos que quedaban en la fase 13 (2 de 339 puntos de parada).

## Para seguir trabajando

- **Mover a una carpeta:** arrastrar en el árbol. No cortar y pegar: crearía un elemento nuevo y se perderían las conexiones.
- **No mover ni girar las carpetas:** arrastrarían todo su contenido. Están en el origen de la estación.
- **Elementos nuevos:** antes de crear una carpeta, quitar la selección; si no, se crea dentro de la seleccionada.
- `calculo/glb.py` traduce carpetas y nombres nuevos a los antiguos, para comparar con grabaciones de fases anteriores.
- `controlador/`: copia de los programas guardada desde los controladores. Son los mismos de la fase 13; los de referencia están en `docs/Fase13_simplificacion/rapid/`.
