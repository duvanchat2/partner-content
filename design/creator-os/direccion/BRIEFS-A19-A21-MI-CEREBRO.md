# Briefs A19 · A20 · A21 · Mi cerebro (aprobados por el dueño el 02-12-2026)

Origen: `direccion/MI-CEREBRO-PROPUESTA.md`. El dueño aprobó la propuesta y los textos del §5.

Para el ejecutor:
- **Orden:** A18 (malla low-poly) → A19 → A20 → A21. Cada tanda va en **su propio commit** en `diseno/creator-os-ejecutor`, con su sección en NOTAS-DISENO.md y su entrada en la Bitácora. Puedes seguir con la siguiente sin esperar la revisión. Si el supervisor pide cambios en una tanda anterior, se corrigen en un commit aparte.
- **Antes de editar**, compara el sha256 del artifact contra `diseno/creator-os-visual`. Si no coinciden, detente y avisa.
- **Textos:** usa SOLO los aprobados (lista al final). Si falta alguno, escríbelo como PROPUESTA en NOTAS y deja el más corto posible, marcado `<!-- PROPUESTA -->`.
- **Datos de ejemplo** (reglas aprendidas de la demo): puedes escribirlos, en la voz de la Dra. Laura (clínica dental), y van listados en NOTAS para que el dueño los revise.
- **Calidad (MOUSTRO §6):** objetivos de 44 px, `style-focus-visible` en todo lo interactivo, solo `transform` y `opacity`, nada de `transition: all`, «reducir movimiento», 0 desbordes a 1440 y 1280, y teclado de punta a punta.

---

## A19 · Zonas en su región, núcleo y estados en palabras
Archivos: `archivos/Mi cerebro.dc.html` (y `cerebro3d.js` para los anclajes).
1. **Ubicación anatómica.** El cerebro mira a la izquierda: la frente está a la izquierda y el cerebelo abajo a la derecha.
   - Identidad → frente (izquierda);
   - Contenido → arriba;
   - Voz → lado abajo, al centro (temporal);
   - Kit visual → atrás (derecha, occipital);
   - Video → cerebelo (abajo derecha);
   - «Lo que aprendí» → **núcleo** en el centro.

   Ajusta `x`/`y` de NODES y los anclajes 3D de `cerebro3d.js` para que coincidan.
2. **Las zonas son vértices de la malla.** Círculo de vidrio de 44 px (`rgba(255,255,255,.08)` con hilo interior), ícono de 20 px blanco y etiqueta siempre visible debajo. Se van los círculos blancos de 64 px. Seleccionada o con el mouse encima: anillo blanco de 2 px y `select(k)` en el 3D.
3. **El núcleo («Lo que aprendí»)** es distinto de las zonas: 56 px, ícono `auto_awesome` y un pulso suave cada 2,4 s (escala 1 → 1,06; con «reducir movimiento», quieto). Las chispas de `pulse()` salen de ahí hacia la zona de la regla.
4. **Ícono de Identidad:** `ads_click` → `fingerprint`.
5. **Estado en palabras** en la etiqueta de cada zona, en vez de «2/2» o «3/4»: «Completo» (píldora de humo con punto verde #3DD9A8) o «Falta 1 cosa» (punto ámbar #F5A524). Si faltan varias, «Faltan N cosas» (variante gramatical del texto aprobado). El «85 % completo» de arriba se queda.
6. **El chip «Aprendió N cosas de ti»** pasa a ser un `<button>` que abre el panel del núcleo.
7. **Panel de cada zona:**
   - nueva sección «Lo que me enseñaste» con las reglas de esa zona (cada regla de ejemplo lleva el campo `z`: música y subtítulos → `video`; «tu sonrisa» → `voz`; consultorio real → `contenido`);
   - si a la zona le falta algo, botón «Completar con el Director»;
   - siempre, botón «Cambiar esto».

   Los dos abren el chat del Director con el texto ya escrito, sin enviarlo («Quiero cambiar mi voz: », «Te paso lo que falta de mi kit visual: »), con el mismo mecanismo que usa hoy «Pregúntale al Director».

## A20 · Panel del núcleo: ver todo, corregir y enseñar
Archivos: `archivos/Mi cerebro.dc.html`.
1. **Título** «Lo que aprendí de ti» y el número total.
2. **Campo para enseñar a mano** arriba: placeholder «Enséñale algo: "nunca uses…"»; con Enter o con el botón Enviar (ícono `send` con `aria-label`), la frase se vuelve regla. En la demo: la frase tal cual, con mayúscula inicial y sin «nunca uses» repetido, y zona por palabras clave (música, video, subtítulo → video; color, logo, letra → kit; palabra, decir, tono → voz; resto → contenido). Dispara la misma animación de `learn()`.
3. **Lista completa:** se acaba «Y N cosas más». Las 23 de la demo, con scroll interno del panel. Filtro de píldoras arriba: Todo · Voz · Video · Contenido · Kit visual · Identidad (`radiogroup`). Las fijadas van primero.
4. **Cada regla** muestra su texto, su **origen** en una línea #8a8a8a («Lo dijiste en el chat · hace 2 días», «Al pedir cambios en "Mito: el blanqueamiento…"») y 3 acciones (botones de ícono con `aria-label` y tooltip):
   - **Editar** (`edit`): el texto pasa a input en el mismo renglón; Enter guarda y Esc cancela; el foco vuelve al botón;
   - **Fijar** (`push_pin`, con estado `aria-pressed`): las fijadas llevan el ícono lleno;
   - **Olvidar** (`close`): la quita y muestra el aviso «"<regla>" · Deshacer» durante 5 s; Deshacer la devuelve a su lugar.
5. **Configuración:** botón «⋯» en el encabezado del panel, que abre un menú con 2 interruptores (`role="switch"`, `aria-checked`):
   - «Aprender solo» (encendido por defecto);
   - «Preguntarme antes de guardar» (apagado por defecto).
6. **«Aprender solo» apagado:** el núcleo se ve gris (`#8a8a8a`, sin pulso) con la etiqueta «En pausa», y `co-learn` se ignora. Lo que se enseña a mano (punto 2) sí se guarda.
7. **«Preguntarme antes de guardar» encendido:** la regla nueva no se guarda sola; queda arriba en la lista como pendiente, con [Fijar] reemplazado por un botón de guardar. El texto de esa pregunta no está aprobado: **propónlo** en NOTAS y deja el más corto, marcado.
8. **Estados:**
   - vacío (prop `frame` = «vacio-aprendi»): «Todavía no aprendí nada. Cuando me corrijas, lo guardo aquí»;
   - error al guardar (prop `frame` = «error-guardar»): «No pude guardarlo · Reintentar».

## A21 · Deshacer al aprender y conflictos en la Bandeja
Archivos: `archivos/Mi cerebro.dc.html`, `archivos/Creator OS v2.dc.html` y `archivos/avisos-store.js`.
1. **Aviso al aprender** (en Mi cerebro y en el marco general, donde hoy sale «Aprendí: …»): «✨ Aprendí: <regla> · Deshacer» durante 5 s. El marco general ya tiene aviso con Deshacer: úsalo. Deshacer quita la regla, resta 1 al contador y la chispa se apaga.
2. **Conflicto:** si la regla nueva choca con una que ya existe, no se guarda en silencio. Demo: agrega la regla de ejemplo «Sin emojis» (zona voz); cuando llegue «usa emojis» (o una con «emoji» que contradiga), se agrega a la lista DECIDIR de `avisos-store.js` una pregunta: «Esto choca con "Sin emojis". ¿Cuál vale?», con respuestas [La nueva] [La de antes]. Sale en Bandeja › Te preguntan y en la campana.
   - [La nueva] reemplaza la vieja;
   - [La de antes] descarta la nueva.

   El resultado se avisa a Mi cerebro con un evento nuevo, `co-learn-resolve`.
3. Agrega la opción «conflicto» a la prop `frame` de Mi cerebro, para verlo en el lienzo.

---

## Textos aprobados (usa estos, exactos)
«Deshacer» · «Lo que me enseñaste» · «Lo que aprendí de ti» · «Enséñale algo: "nunca uses…"» · «Editar» · «Fijar» · «Olvidar» · «Lo dijiste en el chat» · «Al pedir cambios en "…"» · «Aprender solo» · «Preguntarme antes de guardar» · «En pausa» · «Esto choca con "…". ¿Cuál vale?» · «La nueva» · «La de antes» · «Completo» · «Falta 1 cosa» (y «Faltan N cosas») · «Completar con el Director» · «Cambiar esto» · «No pude guardarlo · Reintentar» · «Todavía no aprendí nada. Cuando me corrijas, lo guardo aquí».

## Verificación por tanda (anótala en la Bitácora)
A 1440 y 1280:
- 0 desbordes y 0 errores;
- teclado de punta a punta (zonas, chip, panel, campo, Editar con Enter/Esc, Fijar, Olvidar y Deshacer, menú ⋯ con los interruptores);
- «reducir movimiento»;
- cada frame nuevo;
- y, en A21, el conflicto de punta a punta en Te preguntan.
