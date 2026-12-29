# Fase 8d — El robot de montaje gira por el lado del cambiador

Estación: `proyectoAbastecimiento_F8d_trayectoria.rsstn` (copia de la 8c), SHA-256 `70F3F0B15AF23B4C4A3179661E13C3A949FE434F628182C7D0AF9A079A192CCE`. Fecha: 29/12/2026.
Versión anterior: `proyectoAbastecimiento_F8c_dedos.rsstn`, sin modificar.

## Por qué iba por el lado largo

El eje 1 del IRB 1300 gira entre -180° y +180°. El reposabrazos está a +39° y la bandeja quedaba a -158°. Por el lado del cambiador eran 202°, fuera del límite, así que el robot tenía que rodear por el lado contrario. No se arreglaba cambiando solo los puntos de paso.

## Qué ha cambiado

1. **La bandeja para 468 mm más adelante.** `sensorBandejaPiezas` (`LineSensor_3`) pasa de x = 2598 a 3066; centro de la bandeja en x = 2518.
2. **La plancha y el cojín intercambian su sitio en la bandeja.** Si no, la plancha pasaría a ir por el lado largo.
3. **Programa de `VC_Montaje`:** nuevos puntos de dejar y de paso. Recoger, cambiador, caja y AGV no cambian.

468 mm es múltiplo de lo que avanza la cinta en cada paso de simulación (7,2 mm); así la parada es exacta.

## Resultado

| | Antes | Ahora |
|---|---|---|
| Eje 1, reposabrazos a bandeja | +39° a -158° (197°) | +39° a +172° (133°) |
| Eje 1, bandeja a cambiador de garra | 222° | 110° |
| Eje 1, bandeja a cambiador de ventosa | 254° | 64° |
| Giro total del eje 1 por vuelta | 2039° | 1554° |
| Duración de la vuelta | 59 s | 54,4 s |

El margen más justo con el límite del eje 1 es de 6° (al dejar la plancha, -174°).

## Pruebas

| Prueba | Resultado |
|---|---|
| 6 bandejas, 6 cajas y dos salidas del AGV (325 s) | Correcto, sin errores |
| Parada de la bandeja y sitio de las piezas, medidos en las 6 | Idénticos (0,0 mm) |
| Parar con un reposabrazos ya puesto y con otro en la garra, y volver a arrancar | Correcto |
| Cerrar, reabrir y 3 bandejas más | Correcto |
| Choques con la traza real y las mallas de las piezas | Ninguno en los recorridos nuevos. Quedan los contactos que ya salían en la fase 8, todos al coger, soltar o acoplar |
| Posición de las piezas fijas | Sin cambios |

Holgura mínima calculada en los recorridos nuevos: 37 mm. El cálculo usa un modelo simplificado del brazo y no incluye el AGV en movimiento.

## Importante: el controlador es compartido

Todas las copias de la estación usan el mismo `VC_Montaje`. Con este programa, **las estaciones anteriores (8c, 8b, fase 8) dejan las piezas fuera de sitio**. Para volver a una de ellas, cargar antes `docs/Fase8_robotMontaje/VC_Montaje.pgf`. Para volver a esta, `docs/Fase8d_trayectoria/VC_Montaje.pgf`.

## Archivos

- `VC_Montaje.pgf`, `VC_Montaje_Module1.mod`, `MPosMontaje.mod`: programa cargado.
- `calculo/`: comparación de posiciones (`p9.py`), recorridos (`r9.py`, `o9.py`, `v9.py`), generador (`gen9.py`) y choques (`chk9.py`). Usan los módulos de las fases 2, 4 y 7.
- `resultados/`: traza de ejes de las 6 bandejas y salida del comprobador de choques.
- Controlador completo: `backups/VC_Montaje_BACKUP_2026-12-29_F8d_trayectoria/`.
