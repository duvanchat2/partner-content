# Revisión del punto de control 1 · Creator OS

Paquete revisado: `creeator_os (2).zip` (handoff_creator_os_pc1), 30-11-2026. Alcance: marco general de la app y Bandeja, en escritorio a 1440 px.

## Veredicto: **APROBADO CON CAMBIOS**

El trabajo es limpio y está bien hecho. Puede seguir con A2, A4 y el resto de pantallas aplicando primero las 4 correcciones de abajo (son pequeñas).

## Lo que verifiqué

| Qué | Resultado |
|---|---|
| La «Base sin cambios» es idéntica al zip original | Sí, archivo por archivo |
| Archivos tocados | Solo `Creator OS v2.dc.html` y `Avisos.dc.html` (lo que pedía el punto de control). `support.js` y `edificio3d.js` sin cambios |
| Lógica intacta | Sí: mismos `{{ }}` (292 y 70), `onClick` (33 y 9), `<sc-if>`, `<sc-for>`, `aria-label` y `ref`. **0 líneas cambiadas en la clase `Component`** |
| Foco y presión | Antes 0, ahora 45 elementos con `style-focus-visible` + `style-active`. Probado con Tab en el navegador: el anillo `#0B0D12` + acento aparece y `:focus-visible` responde |
| Escala de letra | Cumple. Los tamaños fuera de escala que quedan (18, 22, 24 y 32) son todos de íconos |
| Radios | Cumple: solo 8, 12, 16 y 999 en los dos archivos |
| Sombras | Cumple: N1, N2, flotante y el anillo de foco. Nada fuera del sistema |
| Transiciones | 140–160 ms con la curva del sistema y sin `transition: all`. `linear` solo en spinners y degradados (correcto) |
| Barra del Director | Translúcida (.86) con desenfoque de 14 px; el texto se lee bien. Al final de la Bandeja, la última fila queda visible encima de la barra |
| Bandeja a 1120 px | Aplicado y centrado |
| `aria-live` en el toast | Aplicado |

**Sus dos decisiones:**
1. Foco solo con teclado (`:focus-visible`): **aprobado**. Es lo correcto.
2. Letra base de 15 a 16 px: **aprobado**. Las demás pantallas se revisan cuando les toque.

## Correcciones (aplicar antes de seguir)

1. **El toast tapa el encabezado de la pantalla en escritorio.** Al cargar, «Se desconectaron los discos, Mauricio» aparece centrado arriba, encima del título y de la navegación de la semana del Calendario. Hoy está en `left:50%` con `top:{{ L.toastTop }}`. En escritorio debe salir anclado arriba a la derecha, debajo de la campana (que es de donde viene el aviso), con `right:24px`, sin tapar el título. El celular no cambia. Es un valor de estilo, así que está permitido.
2. **Acento escrito a mano en `<helmet>`:** `a{color:#E8B84A}`, `::selection{background:rgba(232,184,74,.32)}` y `caret-color:#E8B84A`. Con otra marca seguirían dorados. Cámbialos por `var(--acc,#E8B84A)` y, para la selección, `color-mix(in srgb, var(--acc,#E8B84A) 32%, transparent)`.
3. **«Reducir movimiento» solo acorta, no quita el desplazamiento.** Las entradas siguen moviéndose 8 px y escalando, aunque en 120 ms. Dentro de `@media (prefers-reduced-motion: reduce)`, redefine `co-in`, `co-pop`, `av-in`, `av-pop` y `av-open` para que solo animen la opacidad. Se permite `@keyframes` dentro del media query.
4. **Decisión sobre el azul de «En proceso»:** se crea un token **`info` = `#7EC8F0`** (contraste de 9,8:1 sobre panel y 8,8:1 sobre N2) **solo** para «En proceso» y «Programado». En Calendario, «Programado» deja de usar `#5B8CFF` (es el color del departamento Estrategia) y pasa a `info`. Anótalo en el sistema de NOTAS-DISENO.md.

## Para el siguiente punto de control
- A2: el enlace «Ver todos en la Bandeja» tiene que vivir en la campana, no en «Más» (ya lo notaste).
- En Avisos, los mensajes nuevos del chat también necesitan `aria-live`.
- Cuando cambies la letra a 16 px, revisa que las demás pantallas no se desborden a 1280.
