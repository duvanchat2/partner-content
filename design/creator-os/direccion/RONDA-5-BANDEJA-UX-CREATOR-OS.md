# Ronda 5 · Bandeja: separar lo que se aprueba y ver el contenido de verdad

30-11-2026 · Escritorio. Va después de cerrar la ronda 4 (2 ajustes + A5).

> **A6 APROBADA por el dueño del producto (30-11-2026).** El bloque de la sección 4 está listo para Claude Design.

## 1. Qué muestran las capturas (Bandeja de la plataforma actual de Kenny)

**Veredicto del test del niño de 5 años: no lo pasa.** El cliente abre la Bandeja y no sabe qué tiene que hacer. Tú mismo te perdiste.

| # | Problema | Dónde se ve | Por qué confunde |
|---|---|---|---|
| 1 | **Tres cajones con nombres abstractos:** «Por aprobar», «Por decidir» y «Para que sepas» | Las 3 tarjetas de arriba | «Aprobar» y «decidir» suenan a lo mismo. Un niño no entiende la diferencia |
| 2 | **Abre en un cajón vacío:** «0 Por aprobar · Nada por aprobar ahora», con 4 cosas esperando en «Por decidir» | Captura 1 | El cliente cree que no tiene nada que hacer y cierra. Es el error más grave |
| 3 | **Todo mezclado:** el contenido listo, las preguntas del equipo y 39 avisos informativos viven en la misma Bandeja | Las 3 tarjetas | Lo importante (aprobar) se pierde entre lo informativo («para que sepas») |
| 4 | **Hasta 5 botones por tarjeta, todos iguales:** Dejarlo · Archivar · Eliminar · Otra respuesta · Ver | Captura 2 | No hay una acción principal. «Dejarlo» no dice qué pasa (¿se publica? ¿se queda quieto?). Eliminar está al mismo nivel que lo normal |
| 5 | **Lenguaje interno:** «Gerente Creativo IG», «Nota 174», «Reel 104», «(7 mil vist…», links crudos `https://www.instagram.com/p/DgQ…` | Todas las tarjetas | Son nombres de agentes, números de inventario y URLs. El cliente no habla así |
| 6 | **Mucho texto por tarjeta:** título de 2 líneas + resumen cortado + link + 3 filas de botones | Captura 2 | Rompe «una línea por elemento». Las frases quedan cortadas a la mitad |
| 7 | **La vista previa es chica y muda:** una miniatura de ~130 px que no se reproduce. Para ver el reel hay que buscar «Ver» | Captura 2 | Para aprobar un video hay que verlo. Hoy se aprueba casi a ciegas |
| 8 | **Panel angosto encima del edificio** (~500 px) | Ambas | Decidir sobre contenido en una columna estrecha y con scroll se siente apretado |

Lo que sí funciona: el ícono «?» de ayuda, los números grandes como resumen, las miniaturas reales y el color por tipo.

## 2. ¿Lo tenemos resuelto en el rediseño? A medias

| Lo que pides | En el rediseño de Claude Design hoy |
|---|---|
| Separar el contenido listo para aprobar de las notificaciones | **No del todo.** La Bandeja abre en «Avisos», donde se mezclan 3 piezas por aprobar con avisos informativos (Instagram desconectado, idea nueva, reel publicado, discos). Las mismas 3 piezas aparecen otra vez en «Tu contenido». Es el mismo problema, en versión más bonita |
| Vista previa que se pueda reproducir | **No.** Hay portadas (tarjeta M) y un círculo con play, pero ninguna pantalla tiene un reproductor: no hay ni un `<video>`. La demo no tiene videos reales |
| Pocas acciones y claras | **Sí.** Aprobar · Cambios · Rechazar, con Aprobar en verde como acción principal |
| Lenguaje simple | **Sí.** Sin nombres de agentes en los títulos y sin URLs |

PLAN-V2 (decisión del equipo) dice: «**Bandeja: lo que está por aprobar, en proceso y listo.**» Los avisos informativos no estaban pensados para vivir ahí; la pestaña «Avisos» se agregó en el diseño. Moverlos a la campana **vuelve al plan del equipo**.

## 3. Propuesta: la Bandeja como «tu mesa de trabajo»

### 3.1 Estructura: tres lugares, cada cosa en uno solo

| Lugar | Qué va | Cómo se ve |
|---|---|---|
| **Bandeja › Para aprobar** (pestaña por defecto) | Solo contenido terminado esperando tu sí: reels, carruseles, estáticas | Tarjeta grande con la vista previa y 2 botones |
| **Bandeja › Te preguntan** | Decisiones que el equipo necesita («¿lo publicamos hoy a las 7 pm?», «¿lo dejamos o lo archivamos?») | Una pregunta en una línea + 2 respuestas como botones |
| **Bandeja › En camino** | Lo que está en proceso y lo ya programado (las columnas En proceso y Listo de hoy) | Solo para mirar: tarjeta con estado y barra |
| **Campana** | Todo lo informativo («para que sepas»): red desconectada, reel publicado, idea nueva, discos | La lista de avisos que ya existe (A2). **Sale de la Bandeja** |

Reglas:
- **La Bandeja nunca abre en una pestaña vacía.** Abre en «Para aprobar»; si está vacía, en «Te preguntan»; y si las dos están vacías, muestra un solo vacío: «Estás al día. Pídele algo al Director».
- Si «Para aprobar» está vacía pero hay preguntas, el vacío lo dice: «Nada por aprobar · Tienes 4 preguntas →» (botón a la otra pestaña).
- Las pestañas muestran su número: «Para aprobar 3 · Te preguntan 4 · En camino 5». El contador de «para que sepas» desaparece de la Bandeja; vive en la campana.
- El ícono de la Bandeja en el menú cuenta **Para aprobar + Te preguntan** (lo que espera al cliente). La campana cuenta los avisos sin leer.

### 3.2 Tarjeta «Para aprobar» con vista previa de verdad

- **Portada grande** (tarjeta M de la ronda 3, alto máximo de 240 px) con el círculo de play. **Al tocarla se abre la VISTA PREVIA**, no otra pantalla.
- **Vista previa (panel grande o modal centrado, ~880 px):**
  - **Izquierda:** el reproductor en su proporción real.
    - Video: play/pausa, sonido, barra de progreso que se puede arrastrar, tiempo («0:12 / 0:32») y pantalla completa.
    - Carrusel: flechas ← → y puntitos («2 de 6»); también se pasa con el teclado.
    - Estática: la imagen completa, con zoom al tocar.
  - **Derecha:** el título (una línea), una línea con qué es y cuándo sale («Reel · sale mañana 7:00 pm en Instagram»), «Lo que hizo tu equipo» (las 3 viñetas que ya existen) y abajo, fijos, los 3 botones del plan del equipo: **Aprobar** (principal), **Pedir cambios** (secundario, abre el chat del Director con la pieza adjunta) y **Rechazar** (fantasma con texto rojo y confirmación de una línea). Archivar y Eliminar van en el menú «⋯». *(Decisión del 30-11: los 3 botones quedan visibles, como dice PLAN-V2.)*
  - **Siguiente / anterior** (→ ←) para revisar varias piezas seguidas sin cerrar.
  - Esc cierra, el foco vuelve a la tarjeta y la vista previa se anuncia al lector de pantalla.
- **Al aprobar:** chispa (ronda 4), la tarjeta sale de «Para aprobar», pasa a «En camino» y aparece el aviso «Aprobado · sale mañana 7 pm · **Deshacer**» durante 5 s.
- **Sin videos reales (la demo):** el reproductor muestra la portada inventada con los controles y el tiempo simulado, para que se vea cómo funciona. Al programarlo en la plataforma real, se conecta al video real (se carga solo al tocar play, DISENO-V2 §8).

### 3.3 Tarjeta «Te preguntan»

- **Pregunta en una línea, en lenguaje de cliente:**
  - Hoy: «Carrusel 63 "El precio de entrada": sale hoy 7 pm justo después de tu post de las flores».
  - Propuesta: «¿Sale hoy a las 7 pm, después de tu post de las flores?»
- **Dos respuestas como botones**, la recomendada primero: [Sí, a las 7 pm] [Otra fecha]. Si hay más opciones, van en «⋯».
- Miniatura chica a la izquierda (tocarla abre la misma vista previa).
- **Quién pregunta: «Tu equipo»**, nunca «Gerente Creativo IG».
- **Nada de URLs ni números de inventario.** En lugar del link: un botón de ícono «Ver en Instagram ↗».
- Si es sobre una pieza que no pegó: «Esta nota tuvo 77 me gusta · ¿La dejamos o la archivamos?» [Dejarla] [Archivarla].

### 3.4 Lenguaje (propuesta para el equipo)

| Hoy | Propuesta |
|---|---|
| Por aprobar / Por decidir / Para que sepas | Para aprobar / Te preguntan / (a la campana) |
| Dejarlo | «Sí, publicar» o «Dejarla como está», según la pregunta: el verbo dice qué pasa |
| Otra respuesta | «Otra cosa…» (abre el chat) |
| Gerente Creativo IG | Tu equipo |
| Nota 174 / Reel 104 | El título entre comillas: «El cliente de Alejo» |
| IG: https://… | Botón «Ver en Instagram ↗» |

## 4. PARA CLAUDE DESIGN (ronda 5)

```
RONDA 5 · BANDEJA CLARA Y VISTA PREVIA (solo escritorio). Va después de cerrar la ronda 4.
Contexto: el dueño del producto probó la Bandeja como cliente y se perdió: lo que hay que aprobar se mezcla con los avisos, hay demasiados botones y no se puede ver el video antes de aprobarlo. PLAN-V2 dice que la Bandeja es «lo que está por aprobar, en proceso y listo»; los avisos informativos vuelven a la campana.
Cambio de estructura AUTORIZADO por el dueño del producto (A6). Hazlo en un cambio «ux:» aparte y anótalo en NOTAS-DISENO.md.

A6 · ESTRUCTURA DE LA BANDEJA
1. Pestañas de la Bandeja: «Para aprobar» (por defecto) · «Te preguntan» · «En camino». Quita la pestaña «Avisos» de la Bandeja: los avisos informativos (red desconectada, publicado, idea nueva, discos) viven SOLO en la campana (la misma lista de avisos-store de A2).
2. «Para aprobar» = las piezas type 'aprobar'. «En camino» = lo que hoy son las columnas En proceso y Listo. «Te preguntan» = un tipo nuevo de aviso, type 'decidir', con pregunta y 2 respuestas. Agrega 2 ejemplos a la demo en avisos-store.js: «¿Sale hoy a las 7 pm, después de tu post de las flores?» [Sí, a las 7 pm] [Otra fecha] y «Esta nota tuvo 77 me gusta · ¿La dejamos o la archivamos?» [Dejarla] [Archivarla]. Al responder, la tarjeta sale con un aviso «Listo · Deshacer» (5 s).
3. Nunca abrir en una pestaña vacía: abre en Para aprobar; si está vacía, en Te preguntan; si las dos están vacías, un solo vacío «Estás al día. Pídele algo al Director». Si Para aprobar está vacía y hay preguntas: «Nada por aprobar · Tienes N preguntas →».
4. Contadores: las pestañas muestran su número. El ícono de la Bandeja en el menú cuenta Para aprobar + Te preguntan. La campana sigue contando los avisos sin leer.
5. Las piezas por aprobar ya NO salen en la campana ni duplicadas en otra pestaña: cada cosa vive en un solo lugar.

VISTA PREVIA (al tocar la portada de una tarjeta Para aprobar, o la miniatura de Te preguntan)
- Panel centrado de ~880 px con velo oscuro detrás, entrada 360 ms (scale .96→1 + opacidad), Esc cierra y el foco vuelve a la tarjeta. role="dialog", aria-modal y título.
- Izquierda, el reproductor en la proporción real de la pieza:
  · video: play/pausa, sonido, barra de progreso arrastrable, tiempo «0:12 / 0:32», pantalla completa. En la demo no hay videos: usa la portada inventada con los controles funcionando sobre un tiempo simulado (el progreso avanza al dar play). Deja anotado que en la plataforma real se conecta al video y se carga solo al tocar play.
  · carrusel: flechas ← →, puntitos «2 de 6», y también con el teclado.
  · estática: imagen completa.
- Derecha: título (1 línea), «Reel · sale mañana 7:00 pm en Instagram» (1 línea), «Lo que hizo tu equipo» (las viñetas que ya existen) y abajo, fijos, LOS 3 BOTONES DEL PLAN DEL EQUIPO: Aprobar (principal, verde), Pedir cambios (secundario: abre el chat del Director con la pieza) y Rechazar (fantasma, texto rojo #FF8A90, con confirmación de una línea «¿Rechazar «título»?» [Sí, rechazar] [No]). Archivar y Eliminar van en un menú «⋯».
- Siguiente / anterior (← →) para revisar varias piezas sin cerrar.
- Al aprobar: la chispa de la ronda 4, la pieza pasa a En camino y sale el aviso «Aprobado · sale mañana 7 pm · Deshacer» (5 s).
- Reducir movimiento: sin escala, solo fundido.

TARJETA «TE PREGUNTAN»
- Miniatura chica + la pregunta en UNA línea + 2 botones de respuesta (el recomendado primero, como principal) + «⋯» para lo demás. Quien pregunta: «Tu equipo». Sin URLs ni números de inventario: botón de ícono «Ver en Instagram ↗» si hace falta.

MÉTRICAS (pedido del plan del equipo: «burbuja de chat y vista previa al tocar una publicación»)
- Burbuja «¿Cuál fue mi mejor video?» flotando abajo a la derecha del área de Métricas, encima de la barra del Director sin taparla (píldora N2 con ícono forum de 20 y borde --line-strong). Al tocarla, abre el chat del Director con esa pregunta ya escrita y enviada (usa la función de envío que ya existe).
- Tocar una publicación del top 5 abre la MISMA vista previa de la Bandeja (reutiliza el componente, no hagas otro), en modo solo mirar: sin Aprobar, Pedir cambios ni Rechazar. A la derecha, sus números (me gusta, guardados, compartidos y vistas) con el mismo estilo de los KPI.
- Las filas del top 5 son botones: foco visible, hover a N2 y aria-label con el título.

5B · MENOS CLICS (pedido de Dilan: «más interactivo y fácil de entender»; autorizado, cambios «ux:» aparte)
1. Contadores del encabezado que llevan al lugar exacto, no a la pantalla en general: Por aprobar → Bandeja › Para aprobar · En proceso y Listos → Bandeja › En camino · Te esperan → Por hacer, en la columna Grabando · Esta semana → Calendario en la semana actual.
2. Avisos de la campana que llevan directo a lo suyo con 1 toque (agrega un campo go a cada aviso en avisos-store.js): red desconectada → Mis redes con «Volver a entrar» enfocado · reel publicado → Calendario en ese día · idea nueva → Por hacer › Ideas · discos → solo se marca como leído.
3. Aprobar sin abrir nada: el botón Aprobar de la tarjeta aprueba al toque. En vez de confirmar, sale «Aprobado · Deshacer» durante 5 s. Solo Rechazar pide confirmación.
4. Atajos del Director según la pantalla (máximo 3, encima de la barra): Bandeja «¿Qué me falta aprobar?» · Por hacer «Quiero ideas» · Calendario «¿Qué sale hoy?» · Métricas «¿Mi mejor video?» · Mi edificio, los de hoy. Un toque envía la pregunta.
5. Primera visita: una guía de 3 pasos con «Saltar» («Este es tu edificio: tu equipo trabajando» · «Aquí le pides todo a tu Director» · «Aquí apruebas lo que está listo»). Cada paso señala su zona con un anillo de luz. Se muestra una sola vez y se recuerda en el navegador.
6. Esc cierra cualquier panel o la vista previa, y el foco vuelve a donde estaba.

TEXTOS: los textos nuevos de arriba (nombres de pestañas, preguntas y respuestas de ejemplo, vacíos, burbuja de Métricas, atajos y guía de 3 pasos) están aprobados para la demo; anota cualquier otro como propuesta.
Respeta todo lo aprobado en las rondas 3 y 4 (tarjeta M, portadas, chispa, brillo, reflejo).
PUNTO DE CONTROL 5: detente y avísame para exportar (archivos/, «Base ronda 5/», NOTAS-DISENO.md y README.md).
```

## 5. Para la plataforma real (la de las capturas)

Lo mismo aplica a la plataforma de Kenny cuando se programe la v2. El reproductor real necesita la URL del video o de las imágenes de cada pieza, que la plataforma ya tiene porque muestra miniaturas reales. Es trabajo de programación, no de Claude Design, y conviene hablarlo con Dylan.

## 6. Comparación con PLAN-V2 (30-11-2026) y decisiones

| Punto del plan del equipo | Rediseño | Decisión del dueño del producto |
|---|---|---|
| Bandeja: Aprobar / Pedir cambios / Rechazar | La propuesta A6 mandaba Rechazar al «⋯» | **Los 3 visibles**, como dice el plan (ya corregido en el bloque) |
| Métricas: burbuja «¿cuál fue mi mejor video?» y vista previa al tocar una publicación | No existían | **Se agregan en la ronda 5** (ya en el bloque) |
| «Taller de video: se quita como sección» | «Estudio de video» sigue en «Más» | **Se deja.** Es una diferencia con el plan: **avisarle a Dilan y Sofía** |
| «Hablar solo con el Director; chats individuales se quitan o quedan escondidos» | «Ver su trabajo» de cada agente tiene un campo para escribirle | **Se deja el chat.** Es una diferencia con el plan: **avisarle a Dilan y Sofía**. Queda escondido (solo se abre al tocar a un agente) |
| Edificio en 2.5D; el 3D solo si se abre a propósito, con carga diferida; página de menos de 1 MB | El inicio es el edificio 3D (three.js 0.160 desde CDN) | Ya decidido: el paquete de Claude Design es la base. Al programar, conviene cargar el 3D después de mostrar la pantalla, para no pasar de los 2 s |
| Contadores, chat del Director con 📎, Por hacer, Calendario, Ganadores, Cerebro, Mis redes, menú 5 + «Más», notificaciones en lenguaje simple | Cumplen | — |
