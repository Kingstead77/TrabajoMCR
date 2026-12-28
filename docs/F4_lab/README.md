# F4 — laboratorio de cinta nativa (avance parcial)

Fecha: 28/12/2026. **El spike todavía no está terminado.**

## Lo que sí se ha conseguido

Las cintas `950_4000_h2` y `950_4000_h2_3` son activos nativos. El intento anterior fue erróneo porque se abrió el menú de contexto mediante teclado sobre el árbol. En la vista 3D, seleccionando la cinta y usando clic derecho real sobre el objeto, sí aparece el menú completo:

`Física → Comportamiento → Anclado`

y

`Física → Velocidad de superficie`.

Sobre `950_4000_h2` (ID 5198) se ha configurado y guardado:

- `PhysicsMotionControl = 1` → **Anclado**.
- `PhysicsSurfaceVelocity.Enabled = true`.
- `PhysicsSurfaceVelocity.Speed = 0.3 m/s` → **300 mm/s**.
- `Direction = [1, 0, 0]` → avance hacia **+X**.
- Control **Lineal**, con ControlPoints vacío.

Verificado en el PIM guardado. Captura del panel: `evidencias/01_cinta_nativa_anclada_superficie_300mm_s_direccion_X.png`.

## Estado del archivo

`proyectoAbastecimiento_F4_lab.rsstn` (copia de laboratorio separada de F3-F), 430604 bytes, 28/12/2026 10:49:39, SHA-256 `73EE5164EA901046BF99D738339077A9771B26084B2F6D56DB4C0B89A5883044`.

También contiene el taller parcial `CI_CintaSpike`, creado antes de descubrir el menú correcto. Su `Source` aún no tiene una referencia de plantilla válida y no incluye Timer, plantilla física funcional ni enlaces de disparo. No usar ese CI como solución.

## Lo que falta para cerrar el spike

1. Crear la plantilla física (ortoepipedo o pieza nativa) en la zona de carga de la cinta.
2. Asignar `Source.Source` a la plantilla y configurar Transient/Dynamic.
3. Añadir `Timer` o señal manual para disparar `Source.Execute`.
4. Simular y comprobar que la cinta anclada arrastra la copia física y que una segunda activación crea otra copia.
5. Añadir retirada/Sink y validar arranque, parada y reanudación.

No se ha observado todavía ninguna copia moviéndose. La estación no debe presentarse como spike terminado.
