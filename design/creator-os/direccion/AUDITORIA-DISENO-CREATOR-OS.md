# Auditoría de diseño · Creator OS (UX, UI, componentes y animaciones)

Base: paquete de Claude Design (`creeator_os (1).zip`). Alcance: escritorio, 1440 px. Fecha: 30-11-2026.
Cómo se hizo: recorrí las 9 pantallas en el navegador (incluidos aviso abierto, «Tu contenido», menú «Más», campana y panel del calendario) y medí el código de los 9 `.dc.html` y `edificio3d.js`.

**Veredicto:** el producto está bien pensado. El tono es simple, la estructura clara y el Director está siempre a mano. Lo que lo hace ver "plano" no es una sola cosa, sino cinco:

1. El edificio 3D no habla el mismo idioma visual que la app.
2. No hay niveles de profundidad.
3. Los botones no reaccionan al foco ni al clic.
4. Los acentos compiten entre sí: demasiados botones dorados y demasiados pulsos.
5. Las animaciones son muchas pero no forman un sistema.

Casi todo esto lo puede arreglar el agente visual. Hay **4 decisiones que son tuyas** (sección 6).

Escala: **A** = alto impacto · **M** = medio · **B** = bajo. Quién: **Agente** = el agente visual lo puede hacer · **Tú** = cambia estructura, textos o lógica.

---

## 1. UX: flujos, arquitectura y jerarquía

| # | Hallazgo | Dónde | Imp. | Quién |
|---|---|---|---|---|
| U1 | **Dos sistemas de avisos que no cuadran.** La campana muestra 4 avisos, la Bandeja › Avisos 7 («Todos 7»), el ícono de Bandeja tiene 3 y la pestaña Avisos 4. El cliente no sabe cuál es «la verdad». | Shell, Avisos | A | Tú |
| U2 | **Secciones clave escondidas en «Más».** Estudio de video, Mis redes, Ganadores y Mi cerebro viven en un menú, aunque en escritorio la barra lateral tiene espacio de sobra. «Editar mi video» es de lo que más se usa. | Shell | A | Tú |
| U3 | **La barra del Director tapa contenido.** En Calendario tapa la fila de las 7 pm y el final del panel de la pieza. Le falta un espacio abajo del tamaño de la barra. | Shell, Calendario | A | Agente |
| U4 | **Demasiadas acciones principales a la vez.** En Por hacer, cada tarjeta tiene «Ya lo grabé» en dorado, y además está «Enviar» en dorado. En Mis redes compiten «Volver a entrar» (ámbar) y «Conectar» (dorado). Si todo es principal, nada lo es. | Por hacer, Mis redes | A | Agente |
| U5 | **Las listas ocupan todo el ancho a 1440.** En Avisos, el título queda a la izquierda y la etiqueta «Por aprobar» a 1.000 px de distancia: el ojo viaja demasiado. | Avisos, Bandeja | M | Agente |
| U6 | **Se aprueba en 3 lugares** (aviso abierto, «Tu contenido» y panel del calendario). Está bien tener varias entradas, pero los tres botones de Aprobar, Cambios y Rechazar tienen que verse **idénticos**. Hoy varían en tamaño y peso. | Avisos, Bandeja, Calendario | M | Agente |
| U7 | **La píldora de contadores del encabezado está muy cargada**: 5 números con etiquetas de 12 px que repiten lo de la Bandeja. Pesa lo mismo que el título. | Shell | M | Agente (peso visual) · Tú (si se quita algo) |
| U8 | **En el panel de la pieza (Calendario), las acciones quedan debajo del pliegue** y el panel tapa la mitad de la semana. | Calendario | M | Agente |
| U9 | **Textos que confunden al cliente:** «Se desconectaron los discos, Mauricio» (¿quién es Mauricio? «discos» es técnico) y el emoji ✅ en «Subí tu reel a las 7:00 pm ✅». | Avisos, campana | M | Tú |
| U10 | **Los datos de la demo se contradicen:** Métricas dice 309.900 seguidores en Instagram y Mis redes dice 18.420. En una demo para Kenny se nota. | Métricas, Mis redes | M | Tú |

Lo que funciona bien y hay que conservar:
- El Director siempre visible como acción principal.
- El aviso abierto en dos columnas (pieza + chat), muy bueno.
- Los atajos «Quiero ideas», «Edita mi video» y «¿Mi mejor video?».
- Las columnas Por aprobar → En proceso → Listo.
- Los estados con texto, no solo color.

## 2. UI: lo visual

| # | Hallazgo | Imp. | Quién |
|---|---|---|---|
| V1 | **El edificio 3D se ve de día, gris y plano**, y sus etiquetas son pastillas blancas que chocan con la app oscura. Es lo primero que ve el cliente. | A | Agente |
| V2 | **Sin profundidad.** Todo es panel `#12161F` + borde de 1 px sobre `#0B0D12`. No hay niveles de elevación, luz superior ni sombras en tarjetas. | A | Agente |
| V3 | **Las miniaturas son rayas diagonales** en Bandeja, Ganadores, Estudio, Calendario y Por hacer. Son el elemento más grande de esas pantallas y hacen que todo se vea "sin terminar". Hay que diseñar un placeholder mejor: degradado suave del color de la pieza, ícono del tipo y proporción real. | A | Agente |
| V4 | **Hay 20 tamaños de letra** (de 10 a 56 px) y los títulos de tarjeta no se distinguen del texto. | A | Agente |
| V5 | **Hay tres diseños distintos de tarjeta de número (KPI):** Calendario (número de color sobre panel), Métricas (etiqueta mono arriba y 6 tarjetas iguales) y Ganadores (la del medio verde y con borde). Deberían ser un solo componente. | M | Agente |
| V6 | **«Programado» y «8 programados» usan azul**, que no está en la paleta de estados (verde, ámbar, rojo). Hay que definir un token `info` o usar un neutro. | M | Agente |
| V7 | **Mi cerebro tiene brillo dorado en todo** (contorno, anillo, nodos, conexiones), con halos sin desplazamiento de hasta `0 0 60px 10px`. Si todo brilla, nada destaca. Solo debería brillar el nodo activo y «Lo que aprendí». | M | Agente |
| V8 | **Gráfica de Métricas:** 30 barras doradas iguales; solo el pico es más claro. Le falta el valor al pasar el mouse, una línea de promedio o referencia y una lectura del tipo «tu mejor día fue el 16 nov». | M | Agente (estilo) · Tú (lectura) |
| V9 | **Estudio de video tiene scroll horizontal a 1440** (visto al abrir el archivo solo) y títulos cortados («3 hábitos para una so…»). | M | Agente |
| V10 | **Chat Agente:** el área del chat queda casi vacía y el contenido se pega arriba. Falta un estado vacío con más presencia. | B | Agente |
| V11 | **Detalles del navegador sin tematizar:** selección de texto, barras de scroll (la del Calendario se ve gris por defecto) y caret. | B | Agente |

## 3. Componentes: inventario y problemas

| Componente | Variantes que hay hoy | Problema | Qué pedir |
|---|---|---|---|
| Botón | dorado (Enviar, Ya lo grabé, Conectar), ámbar (Volver a entrar), verde (Aprobar), fantasma (Cambios, Nota), borde rojo (Rechazar), solo ícono (campana, adjuntar, micrófono) | Sin foco ni presión. Tamaños y altura variables. Dorado y ámbar casi iguales. | 4 variantes: principal, secundario, fantasma y peligro. 2 tamaños (36 y 44). Mismo patrón de estados. |
| Control segmentado | Avisos/Tu contenido, Todos/Por responder/Leídos, Semana/Mes, Instagram/TikTok, filtros de Estudio | Al menos 3 estilos distintos de "pestaña activa" | Uno solo: pista N1 y pastilla activa clara. |
| Etiqueta de estado | Por aprobar, Publicado, Programado, Grabando, Hay que arreglar, Ganador | Mezcla de rellenos, opacidades y un azul fuera de la paleta | Un solo componente: fondo al 14 % del color, texto del color, 12 px y 600. |
| Tarjeta de número (KPI) | 3 diseños (ver V5) | Inconsistente; las 6 de Métricas son iguales | Un componente con número, etiqueta y comparación. En Métricas, destacar 1 o 2. |
| Tarjeta de contenido | aviso (fila), pieza, idea, video, ganador, red | 6 tarjetas con radios, rellenos y bordes distintos | Misma superficie N1, radio 16 y padding 16/24. Hover a N2. |
| Miniatura | rayas diagonales | Ver V3 | Placeholder con dirección de arte. |
| Menú desplegable | Más, campana | Bien. Falta foco con teclado y origen de la animación desde el botón. | `transform-origin` en el disparador; entrada de 160 ms. |
| Panel lateral | pieza del calendario | Tapa contenido y esconde las acciones | Ancho fijo, acciones fijas abajo, sombra flotante. |
| Toast | calendario, estudio | Sin `aria-live` | Agregar `aria-live="polite"` (es un atributo, no lógica). |
| Campo de texto | barra del Director, nota, chat, estudio | `outline:none` sin reemplazo (7 casos) y sin etiqueta (solo placeholder) | Foco visible y `aria-label`. |
| Barra de progreso | En proceso, Estudio | La de Estudio anima `width` con `linear` | `transform: scaleX` con la curva del sistema. |

## 4. Animaciones

Lo que hay: **62 `@keyframes`** en 9 archivos, cada uno con su propio prefijo y valores.

| # | Hallazgo | Imp. | Quién |
|---|---|---|---|
| M1 | **No hay respuesta al clic ni al foco**: 0 `style-active` y 0 `style-focus`. Es lo que más hace sentir la app "muerta". | A | Agente |
| M2 | **Demasiados pulsos infinitos.** Hay unos 12 bucles que pueden coincidir: punto en vivo, línea de "ahora", anillo de aviso, brillo de ganador, latido del cerebro, ecualizador, `rd-warn`, `ev-glow`, `co-pulse`… Compiten por la atención y cansan. Solo deberían latir lo que está **en vivo** y los spinners. | A | Agente |
| M3 | **Rebotes muy fuertes para una app tranquila:** `cal-pop` va de .6 a 1.12, `ev-drop` de .5 a 1.12 y `ca-check` de .4 a 1.2. Para "premium y con calma", máximo 1.02, y el rebote solo para celebrar (aprobar, conectar). | M | Agente |
| M4 | **Sin escalonado:** listas, columnas y tarjetas entran todas juntas con `co-in`. | M | Agente |
| M5 | **Curvas y duraciones mezcladas:** `cubic-bezier(.2,.8,.2,1)`, `ease`, `ease-out` y `linear` en movimiento (barra de Estudio), con duraciones de .2 a .5 s sin regla. | M | Agente |
| M6 | **«Reducir movimiento» lo apaga todo**, incluso los fundidos de opacidad, que ayudan a entender qué cambió. Lo correcto: quitar desplazamientos y escalas y dejar fundidos cortos. | M | Agente |
| M7 | **Parte del movimiento vive dentro de la lógica.** Unas 30 animaciones se asignan desde la clase `Component` (por ejemplo `co-orb`, `co-pulse`, el ecualizador, el confeti, las chispas y las conexiones del cerebro). Con las reglas actuales, el agente solo puede cambiar el `@keyframes`, no la duración ni la curva que se le pasa. | A | **Tú** (ver decisión D1) |
| M8 | **Falta el momento memorable.** Ya existe `handoff()` en el edificio: el trabajo viaja de un piso a otro. Usarlo cuando el cliente aprueba (la pieza baja hacia Redes) uniría la Bandeja con el edificio. Hoy es un evento suelto. | M | Tú (es flujo) |

Lo que está bien: entradas cortas (.24 s) y casi siempre con ease-out; spinners en `linear` (correcto); el confeti solo en conectar red y video listo (buen uso); la campana que se mueve una sola vez.

## 5. Accesibilidad (escritorio)

- **Foco invisible:** 0 `style-focus` y 7 campos con `outline:none`. Con teclado no se ve dónde estás. **A · Agente**
- **Campos sin etiqueta:** 9 campos, 1 `<label>`. Agregar `aria-label` (por ejemplo «Mensaje para el Director»). **M · Agente** (es un atributo; el texto lo apruebas tú)
- **Nada se anuncia:** 0 `aria-live`. Toasts y mensajes nuevos del chat no se leen con lector de pantalla. **M · Agente**
- **Métricas y Mis redes no tienen ningún `aria-label`.** La gráfica no tiene un resumen en texto. **M · Agente**
- **Contraste:** `#7B8494` falla sobre `#1A2030` (4,3:1). Hay 2 textos de 10 px. **M · Agente**
- **Bien:** todas las acciones son `<button>` (casi ningún `div` con onClick), los estados tienen texto y no solo color, y el acento da 9,8:1.

## 6. Decisiones tuyas (el agente visual no puede tomarlas)

**Estado al 30-11-2026** (después de revisar `docs/creator-os/PLAN-V2.md` y `DISENO-V2.md` del repo):
- D1 aprobada (regla 1 del brief).
- D3 aprobada (A2).
- D4 aprobada solo en los datos (A4).
- D2 y los textos de D4 se retiran: son decisiones del equipo del 28-11 (menú «5 íconos + Más» y los textos de ejemplo). D2 queda como propuesta para el equipo.

| # | Decisión | Mi recomendación |
|---|---|---|
| D1 | ¿Dejas que el agente cambie **solo valores de estilo y animación dentro de `Component`** (duraciones, curvas y colores en los objetos `style`), sin tocar datos, eventos ni flujos? | **Sí.** Sin esto, cerca del 30 % del movimiento y de los estilos dinámicos queda fuera de su alcance. Yo reviso en el diff que solo cambien valores de estilo. |
| D2 | ¿En escritorio se muestran todas las secciones en la barra lateral, sin «Más»? | **Sí.** Hay espacio y Estudio de video y Ganadores son de lo más valioso. |
| D3 | ¿Se unifican la campana y la Bandeja › Avisos (la campana como vista rápida de los mismos avisos, con los mismos números)? | **Sí.** Es el mayor problema de UX. |
| D4 | Textos: ¿quitar «Mauricio» y «discos», y el emoji ✅? ¿Cuadrar los seguidores entre Métricas y Mis redes? | **Sí**, antes de mostrárselo a Kenny. |

## 7. Bloque para pegar al agente (después del brief v2)

```
HALLAZGOS DE LA AUDITORÍA (escritorio). Aplícalos dentro del sistema del brief; si alguno choca con una regla, anótalo y pregunta.

Prioridad alta
- Agrega style-focus y style-active a todo lo que se puede clicar. Ningún outline:none sin reemplazo (hay 7 casos en campos de texto).
- Profundidad: aplica los niveles N0, N1, N2 y flotante del brief en todas las tarjetas y paneles.
- Miniaturas: reemplaza las rayas diagonales por un placeholder con dirección de arte (degradado suave del color de la pieza, ícono del tipo de pieza y la proporción real). Es el elemento más grande de Bandeja, Ganadores, Estudio y Por hacer.
- Una sola acción principal por zona. En Por hacer, «Ya lo grabé» pasa a secundario; solo la primera tarjeta o la seleccionada lleva el principal. En Mis redes, solo una acción principal visible.
- La barra del Director tapa contenido (fila de las 7 pm y panel de la pieza en Calendario). Agrega espacio inferior igual a su altura + 24 px en todas las pantallas.
- Pulsos infinitos: déjalos solo en lo que está «en vivo» y en los spinners. Quita o convierte en una sola vez rd-warn, ev-glow, gn-shine, cb-beat y co-pulse cuando no indiquen algo en vivo.

Prioridad media
- Componentes únicos: 1 botón (principal, secundario, fantasma, peligro; alturas 36/44), 1 control segmentado, 1 etiqueta de estado (fondo al 14 % del color + texto del color, 12 px 600), 1 tarjeta de número (KPI) para Calendario, Métricas y Ganadores.
- Aprobar, Cambios y Rechazar deben verse idénticos en aviso abierto, «Tu contenido» y panel del calendario.
- «Programado» usa azul fuera de la paleta: define un token info o usa neutro, y anótalo.
- Listas a 1440 (Avisos, Bandeja): ancho máximo de contenido ~1120 px para que la etiqueta no quede lejos del título.
- Píldora de contadores del encabezado: bájale el peso visual (que no compita con el título de la pantalla).
- Panel de la pieza (Calendario): acciones fijas abajo, siempre visibles.
- Mi cerebro: brillo solo en el nodo activo y en «Lo que aprendí»; el resto sin halo. Nada de sombras sin desplazamiento mayores a 16 px.
- Gráfica de Métricas: estado al pasar el mouse por cada barra y una línea de referencia sutil.
- Estudio de video: quita el scroll horizontal a 1440 y revisa los títulos cortados.
- Rebotes: máximo 1.02 en entradas; el rebote más fuerte solo al celebrar (aprobar, conectar, video listo).
- Escalonado de 40 ms (máximo 6 elementos) en listas, columnas y tarjetas.
- La barra de progreso de Estudio anima width con linear: pásala a transform scaleX con la curva del sistema.
- Reducir movimiento: quita desplazamientos y escalas, pero deja fundidos de opacidad de 120 ms (hoy se apaga todo).

Accesibilidad
- aria-label en los 9 campos de texto (propón el texto en las notas), aria-live="polite" en toasts y mensajes nuevos, y un aria-label con el resumen de la gráfica de Métricas (propón el texto).
- #7B8494 nunca sobre #1A2030; nada de 10 px.
- Tematiza la selección de texto, el caret y las barras de scroll (la del Calendario es la gris del sistema).
```

---

## Pendientes para después (anotados por el dueño del producto)

- **Mi edificio · controles de navegación (30-11-2026):** hoy no se puede acercar bien ni subir o bajar para ver a los personajes de los pisos de arriba y de abajo. Hacen falta flechas de movimiento (arriba, abajo, izquierda, derecha) y zoom (+ / −), **transparentes** y **a un costado** de la vista 3D. No es prioridad ahora.
  - Nota técnica: `edificio3d.js` tiene el paneo desactivado (`enablePan: false`), el zoom limitado (`minDistance 16`, `maxDistance 150`) y el ángulo vertical acotado. Los botones necesitan métodos nuevos en la API del edificio (mover cámara y zoom), así que es un cambio de lógica: requiere su propia autorización y no entra en las rondas solo visuales.
  - Dirección visual: botones fantasma sobre el canvas (fondo N1 al 60 % con desenfoque, borde `--line-strong`, íconos de 20), apilados en vertical al costado derecho, con foco visible y `aria-label` («Acercar», «Alejar», «Subir», «Bajar»…). Que no tapen las etiquetas de los pisos.
