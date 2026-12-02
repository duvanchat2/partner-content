# Dirección visual · Creator OS v2 (escritorio)

> **Alcance: toda la plataforma.** Colores, tipografía, íconos, fondo, movimiento y componentes (botones, etiquetas de estado, KPI, miniaturas, tarjeta de video, vacíos) son un solo sistema y se aplican a todas las pantallas, no a un módulo. Las secciones por pantalla (9 y 7.1) solo dicen **cómo se usa** ese sistema en cada una.

> **Revisión del supervisor (30-11-2026): aprobada con 3 ajustes, ya aplicados en el bloque de la sección 11.**
> 1. El fondo se hace reutilizando las capas de luz `co-orb` que ya existen en el shell, no en `body`: el contenedor raíz tapa el body y así no hace falta `body::before`.
> 2. GRAD −25 y wght 300 en los íconos solo funcionan si se amplía el `<link>` de Material Symbols, que hoy carga wght 400–600 y GRAD fijo en 0.
> 3. El tinte por red de las miniaturas usa el tono por pieza que ya existe (`HUES`) donde la pantalla no tenga el dato de la red.

> **Revisión del supervisor de la v2.2 (30-11-2026): APROBADA con 5 condiciones, ya escritas en el bloque de la sección 11.**
> 1. **Logos de red:** excepción aprobada. Se usan los mismos logos que ya tiene la app (o los trazados oficiales), nunca redibujados, y en un solo componente.
> 2. **Gancho:** máximo 2 líneas, y el título no se repite en la misma tarjeta. Así sigue valiendo «una línea de texto por elemento».
> 3. **Calendario S:** la portada reemplaza solo el cuadrito de miniatura. La hora, el tipo y el estado de la celda se quedan.
> 4. **Ganadores:** el desfase es un valor de estilo por tarjeta, el orden de lectura no cambia, hay espacio extra abajo y la entrada va por columna (máximo 200 ms). No se agregan fichas de filtro que no filtren: se usan las que ya existen.
> 5. **Chat del Director:** la tarjeta M va solo donde el chat ya muestra una pieza. No se agregan tarjetas nuevas.
>
> **Agregado v2.2 (30-11-2026): tarjeta de video** (sección 7.1) a partir de Spyglass, Butter y Endless, revisadas a mano en el navegador. Aplica a Ganadores, Calendario, Estudio de video, Bandeja, Por hacer y tarjetas del chat. **La demo no tiene fotos reales**: las portadas son inventadas (degradado + grano + gancho de texto), por decisión del dueño del producto.

> **Sin Refero MCP: dirección basada en Pryzm + reglas de oficio.**
> Las herramientas de Refero respondieron `NO_SUBSCRIPTION` en todas las llamadas (30-11-2026), así que no hubo búsquedas de estilos ni de pantallas. La skill `refero-design` no está instalada en esta máquina; sus reglas de oficio se tomaron de **MOUSTRO** (que incluye el mismo método: reference lock, anti-promedio y ledger de decisiones).
> Alcance: solo escritorio (1440 px, revisar a 1280). Fecha: 30-11-2026.

Cada decisión lleva su fuente:
- **[Pryzm]**: página de Refero `1dda5be0-…`, revisada a mano en el navegador (vista pública).
- **[Oficio · MOUSTRO §n]**: regla de oficio de la skill MOUSTRO.
- **[Equipo · DISENO-V2 §n]** / **[Brief v2]** / **[Auditoría Vn]** / **[PC1]**: guías del equipo y documentos de supervisión.

---

## 1. Resumen de la investigación

- **Spyglass, Butter y Endless** (v2.2) son referencias de **patrón** para la tarjeta de video, no de identidad:
  - **Spyglass** (buscador de creatividades): tarjetas 9:16 con la imagen a sangre, un velo oscuro abajo con nombre + tipo en mono, logo de la red en un círculo blanco arriba a la derecha y columnas desfasadas en altura. Se toma la anatomía de la tarjeta y el desfase de columnas, solo en Ganadores. Se rechaza el carrusel en arco de su portada, que es un recurso de landing.
  - **Butter** (editor de video): cuadrícula 9:16 con insignia arriba a la derecha, vista previa al pasar el mouse, fichas de filtro y selector Video/Estático. Se toman los filtros con fichas y la insignia. Se rechazan su fondo claro y su rojo cereza.
  - **Endless** (pizarra con IA): tarjeta de medio dentro de una tarjeta de conversación, con velo, título y línea de fuente. Sirve para las tarjetas de video en las respuestas del Director. Se rechaza su barra de herramientas inferior, que choca con el menú «5 íconos + Más».
- **Pryzm** (estudio de fondos para diseñadores) es la referencia de material. Tiene un lienzo casi negro con tarjetas sueltas en proporciones distintas (vertical, cuadrada). Cada tarjeta es un campo de color difuminado con grano y lleva debajo una etiqueta mono pequeña con nombre y tipo (estilo «Pearl Grid, Iridescent / Halftone»). El titular va en una sans geométrica grande abajo a la izquierda. El botón principal es una píldora clara con texto oscuro y el secundario es oscuro con borde fino. La UI del producto va dentro de un marco oscuro con barra de herramientas, paneles laterales y bordes de 1 px.
- **De Pryzm se toma:** el grano como material (en el fondo y en las miniaturas), la etiqueta mono debajo de cada miniatura, la luz de color que se funde en el negro sin bordes visibles y la disciplina de «UI neutra, el color vive en el contenido».
- **De Pryzm se rechaza:** la sans geométrica en titulares, la píldora clara como botón principal, el collage desordenado de tarjetas y su paleta (azul zafiro y rojo lava). Copiarlas haría que Creator OS se confunda con Pryzm y chocaría con decisiones del equipo.
- **Reglas de oficio (MOUSTRO):** sirvieron para tokens semánticos, escala de tipo, movimiento, estados de pantalla, accesibilidad y la lista de prohibiciones (sin texto con degradado, sin glassmorphism decorativo, sin blobs genéricos, sin mono «disfraz técnico»).
- **Guías del equipo:** DISENO-V2 (repo) y el brief v2 mandan en tokens, letra, curva, rendimiento y textos. Esta dirección **se suma** a ellas, no las reemplaza.
- **Estado de partida:** Claude Design ya cambió las miniaturas de rayas a un degradado, y el edificio ya tiene cielo cálido de día y pisos encendidos de noche. Lo que sigue propone **sobre eso**.

---

## 2. Reference lock

```text
Dirección principal: el sistema actual de Creator OS (brief v2 + DISENO-V2): oscuro, dorado, serif en números. Pryzm aporta el MATERIAL (grano + luz difusa), no la identidad.
Preservar: fondo #0B0D12 y paneles N1/N2 · acento por marca (var(--acc)) · DM Serif en números y títulos · píldoras de 999 · una acción principal por pantalla · la curva cubic-bezier(.2,.8,.2,1).
Tomar prestado (Pryzm):
  1. Grano fino como textura del fondo N0 y de las miniaturas (nunca encima del texto ni de los paneles).
  2. Miniatura = campo de color difuminado + grano + etiqueta mono debajo (nombre · tipo).
  (Secundario: botón fantasma oscuro con borde fino, que ya es la variante «fantasma» del brief.)
Tomar prestado (patrón de video, v2.2):
  3. Spyglass: tarjeta 9:16 a sangre + velo oscuro abajo con dato + tipo en mono + logo de la red arriba a la derecha; columnas desfasadas solo en Ganadores.
  4. Butter: fichas de filtro e insignia de estado sobre la portada (Estudio, Ganadores).
  5. Endless: tarjeta de video dentro de la burbuja del Director.
Roles:
  - Acento: botón principal, número clave, foco y luz ambiental. Nada más.
  - Ámbar: solo etiquetas de estado («Por aprobar», «Te espera»), nunca botón relleno.
  - Info #7EC8F0: solo «En proceso» y «Programado» (PC1).
  - Colores de red y departamento: solo en el edificio, en miniaturas (como tinte) y en puntos de etiqueta. Nunca en botones.
  - Grano y luces: solo decorativos en N0 y en miniaturas. No llevan información.
  - Mono: solo etiquetas de 12 px (secciones y metadatos de miniatura). Nunca en texto ni en títulos.
Media: la demo NO tiene fotos reales y no las tendrá (decisión del dueño del producto). Cada pieza lleva una PORTADA INVENTADA: degradado + grano + el gancho del video en una caja de texto clara, como las portadas de reels, con la proporción real. No se simulan fotos ni personas con CSS. Si algún día hay portada real, ocupa el lugar del degradado y todo lo demás se queda igual.
Rechazar: sans geométrica en titulares · píldora clara como principal · collage desordenado · azul zafiro/rojo lava · blobs flotando en medio de la pantalla · glassmorphism en tarjetas · grano animado · texto sobre grano SIN velo oscuro · «todo brilla» (Auditoría V7) · carrusel en arco (Spyglass) · barra de herramientas inferior (Endless) · fondo claro y rojo cereza (Butter) · siluetas o «fotos falsas» hechas con CSS.
Momento memorable: «la luz sale del edificio». La luz dorada del fondo nace donde están los pisos encendidos y acompaña al cliente en todas las pantallas. Al aprobar, la miniatura se «revela» (el grano se asienta y el color se calienta).
```

---

## 3. Colores

**Se mantienen todos los tokens actuales** [Brief v2 §1: «la paleta… no se toca»]. El calor no viene de cambiar los neutros, que son azul-negro, sino de la luz del acento, del blanco cálido `#F4F1EA` y del grano [Oficio · MOUSTRO §3: claro/oscuro por contexto; tokens semánticos]. Solo se agregan tokens de rol que hoy faltan.

| Token | Hex / valor | Rol | Estado |
|---|---|---|---|
| `--bg` (N0) | `#0B0D12` | Fondo de la app | Igual |
| `--surface-1` (N1) | `#12161F` | Paneles y tarjetas | Igual |
| `--surface-2` (N2) | `#1A2030` | Hover, elevado, etiquetas del edificio | Igual |
| `--line` | `#232A38` | Bordes de 1 px | Igual |
| `--line-strong` | `#2E3647` | Borde en hover y del botón fantasma | **Nuevo** (no es texto: no necesita 4,5:1) |
| `--text` | `#F4F1EA` | Texto principal | Igual |
| `--text-2` | `#C9CFDA` | Texto secundario | Igual |
| `--text-3` | `#9AA3B2` | Etiquetas mono y metadatos (6,4:1 sobre N2) | Igual |
| `#7B8494` | — | **Se retira.** Donde esté, pasa a `--text-3` | Cambio (Brief v2 §1.7: falla sobre N2) |
| `--acc` | `var(--acc, #E8B84A)` | Botón principal, número clave, foco, luz ambiental | Igual (prop `accent`) |
| `--acc-ink` | `#0B0D12` | Texto sobre el acento | **Nuevo** (formaliza lo que ya se hace) |
| `--ok` | `#3DD9A8` | Listo, aprobado, ganador, sube | Igual |
| `--warn` | `#F5A524` | Por aprobar, te espera (solo etiquetas) | Igual, con rol cerrado |
| `--bad` | `#F2545B` | Error, bajó, rechazar | Igual |
| `--info` | `#7EC8F0` | En proceso, programado | Igual (PC1) |
| `--glow-acc` | `color-mix(in srgb, var(--acc) 8%, transparent)` | Luz ambiental de N0 | **Nuevo** (decorativo) |
| `--glow-cool` | `rgba(72, 96, 150, .10)` | Contraluz fría tenue abajo a la derecha | **Nuevo** (decorativo; no reutiliza `--info`) |
| `--grain-bg` | opacidad `.05` | Grano del fondo N0 | **Nuevo** |
| `--grain-thumb` | opacidad `.12` | Grano de las miniaturas | **Nuevo** |
| `--thumb-base` | `#151A24` | Base de la miniatura antes del tinte | **Nuevo** |

Etiqueta de estado: fondo al 14 % del color + texto del color + punto de 6 px, 12 px 600 [Auditoría §3].

---

## 4. Tipografía

**Se mantienen DM Serif Display + Plus Jakarta Sans + JetBrains Mono.**
- **Por qué no se cambian:** DISENO-V2 §3 pide serif con carácter para números (DM Serif es una de las dos que nombra) y sans redonda para la UI (Plus Jakarta). Ya están aplicadas y aprobadas en PC1. La sans geométrica de Pryzm sería justo lo que hace «parecer otro producto».
- **Fraunces** (la otra opción de DISENO-V2) daría más pesos, pero cambiaría la identidad a mitad del rediseño. No compensa.

Escala (sin cambios, la del brief v2):

| Paso | Familia · peso | Uso | Detalles |
|---|---|---|---|
| 12 | JetBrains Mono 700, MAYÚSCULAS, `.1em` | Etiqueta de sección | `--text-3` |
| 12 | JetBrains Mono **500**, MAYÚSCULAS, `.08em` | **Metadato de miniatura** («REEL · 0:32») | **Excepción nueva**: el 700 bajo cada miniatura pesa demasiado en cuadrículas |
| 14 | Plus Jakarta 500 | Secundario, botones de 36 | |
| 16 | Plus Jakarta 400 (600 en botones de 44 y etiquetas de estado) | Texto base (PC1: aprobado a 16) | interlineado 1.5 |
| 20 | Plus Jakarta 700 | Título de tarjeta | interlineado 1.3 |
| 28 | DM Serif Display 400 | Título de pantalla | `-0.01em`, `text-wrap: balance` |
| 40 | DM Serif Display 400 | Números y hero | `-0.02em`, interlineado 1.05 |

- `tabular-nums` en números comparables [Brief v2]. **Comprobar** que DM Serif Display soporte `tnum`. Si no lo trae, los KPI en fila llevan ancho mínimo y alineación consistente, o el número comparable de tabla va en Plus Jakarta.
- Mono **solo** en etiquetas de 12 [Oficio · MOUSTRO §6: nada de mono como «disfraz técnico»].

---

## 5. Fondo con vida (liviano)

Objetivo [Equipo · DISENO-V2 §1.6 «fondo con vida», §7 «luces que se mueven muy lento, 30–60 s», §8 <1 MB]: que N0 se sienta iluminado y con textura, no plano, con menos de 1 KB de recursos.

| Capa | Qué | Valor |
|---|---|---|
| 1. Base | `--bg` | `#0B0D12` |
| 2. Luz del acento | Radial anclada arriba a la izquierda (en Mi edificio, detrás de la torre) | `radial-gradient(60% 50% at 18% -10%, var(--glow-acc), transparent 70%)` |
| 3. Contraluz | Radial fría muy tenue anclada abajo a la derecha | `radial-gradient(50% 40% at 100% 110%, var(--glow-cool), transparent 70%)` |
| 4. Grano | SVG `feTurbulence` en data-URI, mosaico de 160 px, **estático** | `baseFrequency .85`, `numOctaves 2`, `stitchTiles`, opacidad `--grain-bg`, `mix-blend-mode: soft-light` |
| 5. Movimiento | Solo la capa de luz (2) deriva despacio | `translate3d(±2%, ±1.5%, 0)` + opacidad .9↔1, **48 s**, `ease-in-out`, `alternate` |

Reglas:
- **No son blobs** [Brief v2 regla 6]: las luces están ancladas a bordes, no tienen forma ni borde visible y no flotan en medio de la pantalla. Es iluminación, como la «luz ambiental» que el brief ya pide en N0. Se sube de 1 a 2 fuentes de luz y se agrega el grano.
- El grano **nunca** va sobre paneles N1/N2 ni sobre texto. Solo se ve en el fondo y en las miniaturas [Pryzm: el grano vive en el contenido, no en la UI].
- El grano no se anima: animar ruido repinta toda la pantalla.
- `prefers-reduced-motion`: la luz queda fija. La pestaña oculta pausa el bucle (DISENO-V2 §8). Si eso exige lógica, va como propuesta.
- Implementación: capas 1–4 como `background` de `body` (reset de body, permitido). La capa 5 necesita `body::before`. Si eso choca con la regla 2 del brief, se anota y se pregunta, y mientras tanto se deja la luz estática.
- **Edificio:** ya tiene cielo cálido y pisos encendidos. Faltan dos cosas: (a) que la niebla y el borde del cielo terminen en `#0B0D12` para que el lienzo se funda con N0, y (b) que la luz del acento (capa 2) quede detrás de los pisos encendidos. Así «la luz sale del edificio». Opcional: la misma capa de grano al 3–4 % encima del canvas (CSS, `pointer-events: none`) para que el 3D y la app compartan material. Que el valor por defecto sea «hora dorada» sigue siendo una propuesta (vive en la lógica).

---

## 6. Íconos

**Se mantiene Material Symbols Rounded** [Brief v2 regla 6]. Lo que falta es fijar los ejes de la fuente variable para que todos los íconos se vean del mismo set [Oficio · MOUSTRO §5: un solo set, un solo grosor].

| Eje | Valor | Por qué |
|---|---|---|
| `FILL` | `0` por defecto · `1` solo en el ítem activo del menú y en estados «hecho» (check de aprobado) | El relleno marca «estás aquí» o «listo» sin color extra |
| `wght` | `400` (con texto de 14–16 px) · `300` a 40 px | Iguala el grosor visual de Plus Jakarta |
| `GRAD` | `-25` | Sobre fondo oscuro los íconos claros se ven más gruesos; -25 lo compensa |
| `opsz` | igual al tamaño (20, 24, 40) | Trazo correcto en cada tamaño |

Tamaños: **16** (dentro de chips y etiquetas) · **20** (botones, filas, campana) · **24** (menú lateral) · **40** (estados vacíos). Así desaparecen los 18, 22 y 32 que quedaron en PC1. Los emoji de la especificación (📎, 🎤, ✅, ✏️) se dibujan con íconos (`attach_file`, `mic`, `check`, `edit`) [Brief v2: sin emojis nuevos]. Los textos con emoji del equipo no se tocan.

---

## 7. Miniaturas (sobre el degradado que ya existe)

Hoy hay un degradado. Le falta material, información y proporción [Auditoría V3, Pryzm].

Anatomía:
1. **Base** `--thumb-base` + **2 radiales** del color de la pieza: el tinte del color de la red de destino (Instagram `#E1306C`, TikTok `#22D3E6`, YouTube `#FF3B30`) al 35–45 %. Una luz arriba a un lado, otra más débil abajo al otro, con la posición variando por pieza (semilla = id) para que no salgan todas iguales [Pryzm: cada tarjeta es un campo distinto]. Nada de bandas lineales.
2. **Grano** encima, opacidad `--grain-thumb` (.12), el mismo SVG del fondo.
3. **Ícono del tipo** arriba a la izquierda, en chip N2 al 80 %, ícono de 16: `movie` reel · `view_carousel` carrusel · `image` post · `smart_display` YouTube.
4. **Duración** abajo a la derecha (solo video), mono 12 500 sobre chip oscuro: «0:32».
5. **Texto y etiqueta (cambia en v2.2):** ya no van debajo de la miniatura. En toda pieza de video van **sobre la portada, encima de un velo oscuro**, como en Spyglass (ver 7.1). La etiqueta mono 12 500 («REEL · INSTAGRAM») se mantiene. Se respeta «una línea de texto» [DISENO-V2 §1.3]: la etiqueta es metadato y el gancho es parte de la portada.
6. **Proporción real**: reel y TikTok 9:16 · carrusel 4:5 · post 1:1 · YouTube 16:9. Radio 12 (elemento interno) dentro de tarjetas de 16.
7. **Portada inventada**: la demo no tiene fotos (ver 7.1). Si algún día hay portada real, ocupa el lugar de las capas 1–2 y se quita el grano.

Estados:
- Hover: la miniatura sube a `scale(1.02)` (220 ms) y la luz interna se desplaza 4 %.
- Por aprobar: borde interior de 1 px ámbar al 40 %.
- **Aprobada (momento memorable):** en 360 ms el grano baja de .12 a .05, el tinte se calienta hacia el acento y aparece el check verde (`FILL 1`). Es el único rebote permitido (1.02) [Auditoría M3].
- Cargando: la misma miniatura sin tinte (solo base + grano) y un barrido de opacidad .6↔1, sin `linear`.

Pantallas: Bandeja, Ganadores, Estudio de video, Calendario (versión pequeña, ver 7.1) y Por hacer.

### 7.1 Tarjeta de video (v2.2 · Spyglass + Butter + Endless, con portadas inventadas)

Un solo componente para todo lo que muestra videos, en **tres tamaños**. La portada es la miniatura de §7 (degradado + grano) más un **gancho**, y encima va la anatomía de Spyglass [Spyglass, Pryzm, Auditoría V3].

**Portada inventada (sin fotos):**
- Capa 1: base `--thumb-base` + 2 radiales del tinte (red o `HUES`), como en §7.
- Capa 2: grano .12.
- Capa 3, el **gancho**: el título de la pieza en una caja clara, como los textos que ponen los creadores sobre sus reels. Fondo `#F4F1EA`, texto `#0B0D12`, Plus Jakarta 700 14, interlineado 1.25, radio 8, relleno 4/8, máximo 2 líneas (con elipsis) y centrado en el tercio superior. Es el dato que ya existe (el título), no un texto nuevo, y no se repite en la misma tarjeta.
- Nada de siluetas, caras ni «fotos» hechas con CSS [Oficio · MOUSTRO §2: no falsear imágenes complejas]. La portada se ve como diseño, no como foto mala.
- Para que 8–12 portadas no salgan iguales, la posición de las luces y el ángulo del degradado varían por pieza (semilla = id).

**Huecos de la tarjeta** (el mismo orden en todas las pantallas):

| Hueco | Qué va | Detalle |
|---|---|---|
| Arriba a la izquierda | Estado: Ganador · Por aprobar · Programado · Nuevo. Si no hay estado, el chip del tipo (§7, punto 3) | Etiqueta de estado del sistema sobre chip N2 al 80 % [Butter: insignia sobre la portada] |
| Arriba a la derecha | **Logo de la red** en un círculo claro | Círculo `#F4F1EA` de 24 px con el logo de 14 px en el color de la red. **EXCEPCIÓN** a la regla de íconos: Material Symbols no trae logos de marcas. Solo Instagram, TikTok y YouTube, en SVG en línea [Spyglass] |
| Centro-arriba | Gancho (solo en tamaño L) | Ver arriba |
| Abajo, sobre el velo | Línea 1: el dato principal de la pantalla · Línea 2: etiqueta mono 12 500 `#C9CFDA` | Velo `linear-gradient(to top, rgba(11,13,18,.88) 0%, rgba(11,13,18,.6) 40%, transparent 70%)`. El texto nunca sube más allá del 40 %. Contraste comprobado: 11,8:1 o más en `#F4F1EA` y 8,5:1 o más en `#C9CFDA` con cualquier tinte |
| Abajo a la derecha | Duración en mono 12 500 | Solo video |

**Tamaños:**

| Tamaño | Dónde | Qué muestra |
|---|---|---|
| **L** (≈208 px de ancho, 9:16) | Ganadores, Estudio de video | Todo: estado, logo, gancho, velo con dato + etiqueta y duración |
| **M** (≈180–240 px) | Bandeja, Por hacer, tarjeta en el chat del Director | Sin gancho. Línea 1 = título (Plus Jakarta 16 600, una línea con elipsis) + etiqueta mono. En el chat va dentro de la burbuja, en 4:5 y con un botón «Ver» debajo [Endless] |
| **S** (celda del Calendario) | Calendario | Solo portada + logo (círculo de 16 px) + punto de estado. Sin texto encima: a ese tamaño no se lee. El título vive en el panel de la pieza |

**Por pantalla:**
- **Ganadores:** línea 1 = número de me gusta o guardados en DM Serif 28 (`tabular-nums` si la fuente lo aplica), etiqueta «REEL · GUARDADOS». Pastilla «Ganador» arriba a la izquierda. «Por qué pegó» va **debajo** de la tarjeta, en una línea de 14 `--text-2`. «Replicando…» va como etiqueta de estado debajo. Cuadrícula de 5 columnas en 1120 px (≈208 px + 20 de separación), con las **columnas pares 32 px más abajo** [Spyglass]. No es el collage que se rechazó de Pryzm: las columnas siguen alineadas y el orden de lectura no cambia. Fichas de filtro arriba (Instagram / TikTok / YouTube, Reel / Carrusel) con el control segmentado del sistema [Butter].
- **Estudio de video:** tamaño L en cuadrícula sin desfase, con insignia «Nuevo» o «Listo» y fichas de filtro [Butter]. Corrige además el scroll horizontal (Auditoría V9).
- **Calendario:** tamaño S en las celdas y tamaño M en el panel de la pieza.
- **Bandeja y Por hacer:** tamaño M arriba de la tarjeta de aprobación o de idea.
- **Chat del Director:** tamaño M dentro de la burbuja, con «INSTAGRAM · 0:32» y un botón fantasma «Ver».

**Interacción (pulido de emil-design-eng y motion-design, resumidos en MOUSTRO §6):**
- Hover (solo con `@media (hover:hover) and (pointer:fine)`): `scale(1.02)` en 220 ms; la luz interna se desplaza 4 % y aparece al centro un círculo N2 de 40 px con `play_arrow`, por opacidad.
- Al presionar: `scale(.98)` en 120 ms. Foco: el anillo del sistema alrededor de la tarjeta.
- Entrada: escalonado de 40 ms, máximo 6; en Ganadores, columna por columna.
- **Sin vista previa de video al pasar el mouse:** la demo no tiene videos y DISENO-V2 §8 dice que se cargan al tocarlos. Queda como propuesta para cuando haya videos reales (con espera de 300 ms, sin sonido y la portada como imagen previa).

---

## 8. Estados vacíos

DISENO-V2 §5 pide «ilustración pequeña + una frase + un botón». Sin librería de ilustraciones, la ilustración sale **del mismo sistema de miniaturas** [Pryzm + Oficio · MOUSTRO §6: el vacío explica y ofrece la primera acción]:

- **Ilustración:** 3 miniaturas vacías apiladas (96×120, base + grano, sin tinte de red, con la luz `--glow-acc` al 10 %), la de adelante girada −4° y la de atrás +3°, con un ícono de 40 (`wght 300`) en `--text-2` al centro de la de adelante.
- **Frase:** una línea, Plus Jakarta 20 700, `--text`. Debajo, opcional, una línea de 14 en `--text-2`.
- **Botón:** uno solo. Principal (dorado) si es la acción principal de esa pantalla; si no, fantasma.
- Centrado en el área de contenido, con margen inferior igual a la altura de la barra del Director + 24 px [Auditoría U3].
- Entrada: las 3 tarjetas aparecen escalonadas 40 ms (opacidad + 8 px). Sin bucle.

Dónde hacen falta (ícono propuesto · los textos son **propuesta** para las notas, salvo el de DISENO-V2):

| Pantalla | Ícono | Texto |
|---|---|---|
| Bandeja › Por aprobar | `inbox` | «Todavía no hay nada por aprobar. Pídele algo al Director» (DISENO-V2) |
| Campana / Avisos | `notifications` | propuesta: «Estás al día» |
| Por hacer | `lightbulb` | propuesta: «Sin ideas por grabar» + «Pedir ideas» |
| Calendario (día) | `calendar_today` | propuesta: «Este día está libre» |
| Ganadores | `trophy` | propuesta: «Tu primer ganador aparecerá aquí» |
| Chat Agente | `forum` | con los atajos «Quiero ideas», «Edita mi video», «¿Mi mejor video?» como fichas [Auditoría V10] |

---

## 9. Patrones por pantalla (sin pantallas de Refero: reglas de oficio + guías)

| Patrón | Dirección | Fuente |
|---|---|---|
| Bandeja de aprobación con vista previa | Lista a 1120 px. Al abrir, dos columnas (pieza grande con su proporción real + chat). Aprobar / Cambios / Rechazar idénticos en los 3 lugares: Aprobar principal verde, Cambios fantasma, Rechazar fantasma con texto rojo. | Auditoría U6, DISENO-V2 §5 |
| Tablero kanban (Por aprobar → En proceso → Listo; Ideas → Grabando → Listo) | Columnas N1 con título mono 12 + contador. Tarjetas N1 con miniatura arriba. Una sola acción principal visible por columna. | Auditoría U4, MOUSTRO §6 |
| Calendario | Celdas con la tarjeta de video S (portada + logo + punto de estado). Etiqueta «Programado» en `--info`. Panel de la pieza con la tarjeta M, acciones fijas abajo y sombra flotante. | PC1, Auditoría U8, Spyglass |
| Ganadores | Tarjeta de video L con columnas desfasadas, fichas de filtro y «Por qué pegó» debajo (§7.1). | Spyglass, Butter, DISENO-V2 §5 |
| Métricas | Un solo componente KPI (etiqueta mono + número 40 serif + variación con ícono y color). Se destacan 1–2 de las 6 con la luz del acento detrás, no con borde. Barras desde abajo con escalonado de 15 ms, línea de promedio y valor al pasar el mouse. | Auditoría V5, V8, MOUSTRO §6 |
| Campana | Vista rápida de los mismos avisos de la Bandeja (A2). Menú flotante desde el botón (`transform-origin`). Ícono + una frase. «Ver todos en la Bandeja» abajo. | Brief A2, PC1 |
| Tarjeta de video | Un componente en tres tamaños (L, M, S): portada inventada + estado + logo de la red + velo con dato y etiqueta mono + duración (§7.1). | Spyglass, Butter, Endless, Pryzm, DISENO-V2 §5 |

---

## 10. Tabla de decisiones

| Decisión | Fuente | Por qué |
|---|---|---|
| Mantener la paleta y los neutros azul-negro; el calor viene de la luz y del grano | Brief v2 §1, DISENO-V2 §2 | La paleta está aprobada; cambiar neutros rompe PC1 |
| Retirar `#7B8494` y usar `--text-3` | Brief v2 §1.7 | Falla 4,3:1 sobre N2 |
| Agregar `--line-strong`, `--acc-ink`, `--glow-acc`, `--glow-cool` y tokens de grano | Oficio · MOUSTRO §3 (tokens semánticos) | Hoy son valores sueltos o no existen |
| Ámbar solo en etiquetas, nunca en botón relleno | Auditoría U4 y §3 | Dorado y ámbar se confunden como acción |
| No reutilizar `--info` como luz decorativa | PC1 (rol cerrado), Oficio · MOUSTRO §3 | Un token, un rol |
| Mantener DM Serif + Plus Jakarta + JetBrains Mono | DISENO-V2 §3, PC1 | Ya cumplen «letra con carácter» |
| Rechazar la sans geométrica de Pryzm en titulares | Reference lock (anti-clon) | Es la identidad de Pryzm y choca con DISENO-V2 |
| Mono 500 en metadatos de miniatura (excepción) | Pryzm (etiqueta mono ligera) | El 700 pesa demasiado repetido en cuadrículas |
| Grano estático en N0 (.05) y en miniaturas (.12), nunca sobre texto | Pryzm, DISENO-V2 §8 | Textura premium a menos de 1 KB, sin repintar |
| Dos luces ancladas a bordes; solo una se mueve (48 s) | DISENO-V2 §7 (30–60 s), Pryzm, Brief v2 (luz ambiental) | «Fondo con vida» sin blobs |
| Luz del acento detrás de los pisos encendidos del edificio | Auditoría V1, Brief v2 (edificio) | Une el 3D con la app: momento memorable |
| Botón principal dorado; se rechaza la píldora clara de Pryzm | DISENO-V2 §2 (acento = botón principal) | El acento cambia por marca; la píldora clara no |
| Botón fantasma oscuro con borde `--line-strong` | Pryzm (secundario), Auditoría §3 | Ya es una variante del brief; Pryzm afina el borde |
| Material Symbols Rounded con FILL 0/1, wght 400, GRAD -25, opsz por tamaño | Brief v2 regla 6, Oficio · MOUSTRO §5 | Mismo set, grosor parejo con la letra |
| Íconos solo en 16/20/24/40 | PC1 (quedan 18/22/24/32) | Escala cerrada, como la tipografía |
| Miniatura = tinte de la red + grano + ícono del tipo + proporción real + etiqueta mono debajo | Pryzm, Auditoría V3 | Es el elemento más grande; hoy se ve «sin terminar» |
| Aprobar = la miniatura se «revela» | Reference lock (momento memorable), Auditoría M3 | Celebra sin rebotes fuertes |
| Estado vacío hecho con miniaturas vacías apiladas | DISENO-V2 §5, Oficio · MOUSTRO §6 | Ilustración propia sin librerías |
| Mantener la curva `cubic-bezier(.2,.8,.2,1)` (no la de MOUSTRO) | DISENO-V2 §7, Brief v2 | Decisión del equipo; gana sobre la regla de oficio |
| Collage desordenado de Pryzm: rechazado | Oficio · MOUSTRO §1 (modo Operar) | En una plataforma manda la velocidad de lectura |
| Una sola tarjeta de video en 3 tamaños (L, M, S) para todas las pantallas con videos | Spyglass, Auditoría §3 (tarjetas unificadas) | Hoy hay 6 tarjetas distintas; el cliente reconoce «un video» igual en todas partes |
| Texto sobre la portada con velo oscuro (reemplaza la etiqueta debajo de la v2.1) | Spyglass | Más imagen y menos alto; con velo, el contraste es de 8,5:1 o más |
| Portadas inventadas: degradado + grano + gancho en caja clara; sin fotos ni siluetas | Dueño del producto (no hay fotos), Oficio · MOUSTRO §2 | Se ve como contenido de redes sin fingir una foto |
| Logos de Instagram, TikTok y YouTube en SVG (excepción a Material Symbols) | Spyglass | Material Symbols no trae logos de marcas; la red se reconoce al instante |
| Columnas desfasadas solo en Ganadores | Spyglass, Oficio · MOUSTRO §1 | Ganadores es para mirar; Calendario y Bandeja son para operar |
| Fichas de filtro e insignia sobre la portada | Butter | Filtrar muchos videos sin abrir menús |
| Tarjeta de video M dentro de la burbuja del Director | Endless, DISENO-V2 §5 (burbujas con tarjetas) | El chat muestra el video, no un texto largo |
| Sin vista previa al pasar el mouse (por ahora) | DISENO-V2 §8, demo sin videos | Los videos se cargan al tocarlos; queda como propuesta |
| Rechazados: carrusel en arco (Spyglass), barra inferior (Endless), fondo claro y rojo cereza (Butter) | Reference lock | Son recursos de landing o chocan con el menú y la paleta |

---

## 11. PARA CLAUDE DESIGN (pegar después del brief v2 y de los hallazgos de la auditoría)

```
DIRECCIÓN VISUAL v2.2 · SISTEMA DE TODA LA PLATAFORMA (solo escritorio)
ALCANCE: todo lo de abajo (tokens, fondo, tipografía, íconos, botones, estados, movimiento, miniaturas, tarjeta de video y estados vacíos) se aplica a TODAS las pantallas: shell, Mi edificio, Bandeja, Por hacer, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio de video y Chat Agente. No es el estilo de un módulo. Un mismo componente se ve igual en todas partes; si una pantalla necesita algo distinto, anótalo y pregunta.
Esto se suma al brief v2: sus reglas siguen igual. Donde abajo dice EXCEPCIÓN, anótala en NOTAS-DISENO.md con antes → después. Si algo choca con una regla del brief, NO lo apliques: anótalo y pregunta.

IDEA
La app es oscura y el color vive en el contenido. El fondo y las miniaturas tienen grano fino y luz difusa; los paneles y el texto quedan limpios. La luz dorada del fondo «sale del edificio».

TOKENS (no cambies los existentes)
- Retira #7B8494: donde esté, usa #9AA3B2.
- Nuevos: --line-strong #2E3647 (borde en hover y botón fantasma) · --acc-ink #0B0D12 (texto sobre acento) · --glow-acc color-mix(in srgb, var(--acc,#E8B84A) 8%, transparent) · --glow-cool rgba(72,96,150,.10) · --thumb-base #151A24 · grano: .05 en fondo, .12 en miniaturas.
- Ámbar #F5A524 solo en etiquetas de estado, nunca como botón relleno. #7EC8F0 solo para En proceso y Programado. Los colores de red y departamento solo como tinte de miniatura, edificio o punto de etiqueta.

FONDO (N0)
- NO lo pongas en body: el contenedor raíz del shell ya pinta su propio fondo (#0B0D12 + la luz radial del 7 %) y taparía el body. Además, el shell YA TIENE dos capas de luz animadas (co-orb, 50 s y 60 s; una usa rgba(126,200,240,.08)). Reutilízalas en vez de crear capas nuevas:
  · capa 1 (arriba a la izquierda): radial-gradient(60% 50% at 18% -10%, var(--glow-acc), transparent 70%);
  · capa 2 (abajo a la derecha): radial-gradient(50% 40% at 100% 110%, var(--glow-cool), transparent 70%);
  · reduce el recorrido de co-orb de translate(8vw,6vh) a ±2 % / ±1.5 % y deja solo la capa 1 en movimiento (48 s, ease-in-out, alternate). La capa 2 queda quieta.
- Grano: una capa más, inline, dentro del mismo contenedor de fondo (position:absolute; inset:0; pointer-events:none; z-index igual al de las luces): SVG feTurbulence (baseFrequency .85, numOctaves 2, stitchTiles) en data-URI, mosaico de 160 px, mix-blend-mode soft-light, opacidad .05. El grano NO se anima.
- Así no hace falta body::before ni ningún selector nuevo en <helmet>.
- Con reducir movimiento, la luz queda fija.
- El grano nunca va sobre paneles N1/N2 ni sobre texto. Las luces van ancladas a los bordes, sin forma visible: no son blobs.
- En Mi edificio la luz del acento queda detrás de los pisos encendidos. La niebla y el borde del cielo terminan en #0B0D12 en día y en noche. Opcional: el mismo grano al 3–4 % sobre el canvas (pointer-events:none).

TIPOGRAFÍA
- Sin cambios: DM Serif Display, Plus Jakarta Sans y JetBrains Mono, escala 12/14/16/20/28/40.
- EXCEPCIÓN: metadato de miniatura en JetBrains Mono 12, peso 500, MAYÚSCULAS, .08em, color #9AA3B2 (las etiquetas de sección siguen en 700).
- Comprueba si DM Serif Display aplica tabular-nums; si no, anótalo y dale ancho mínimo a los KPI en fila.

ÍCONOS (Material Symbols Rounded)
- Primero amplía la carga de la fuente: hoy el <link> de <helmet> pide «opsz,wght,FILL,GRAD@20..48,400..600,0..1,0», o sea sin wght 300 y con GRAD fijo en 0. Cámbialo a «opsz,wght,FILL,GRAD@20..48,300..600,0..1,-25..0» en todos los archivos. Sin eso, GRAD -25 y wght 300 no hacen nada.
- font-variation-settings: FILL 0, wght 400, GRAD -25, opsz igual al tamaño (los íconos de 16 usan opsz 20, que es el mínimo de la fuente).
- FILL 1 solo en el ítem activo del menú y en el check de «hecho». wght 300 a 40 px.
- Tamaños solo 16 (chips), 20 (botones, filas, campana), 24 (menú) y 40 (vacíos). Pasa los 18, 22 y 32 que quedan.
- 📎 🎤 → attach_file, mic. No cambies los textos del equipo que llevan emoji.

MINIATURAS (sobre el degradado que ya hiciste)
1. Base #151A24 + dos radiales del color de la red de destino al 35–45 % (Instagram #E1306C, TikTok #22D3E6, YouTube #FF3B30): una más fuerte arriba a un lado y otra más débil abajo al otro. Varía la posición por pieza para que no salgan iguales. Nada de bandas lineales. Si en esa pantalla la pieza no trae el dato de la red, no lo inventes en la lógica: usa el tono por pieza que ya existe (HUES) como tinte.
2. Grano encima, al .12.
3. Arriba a la izquierda, un chip N2 con el ícono de 16 del tipo: movie (reel), view_carousel (carrusel), image (post), smart_display (YouTube).
4. Abajo a la derecha, solo en video, la duración en mono 12 500.
5. El texto ya NO va debajo de la miniatura: va sobre la portada, encima de un velo oscuro (ver TARJETA DE VIDEO).
6. Proporción real: 9:16 reel y TikTok · 4:5 carrusel · 1:1 post · 16:9 YouTube. Radio 12 dentro de tarjetas de 16.
7. La demo no tiene fotos: las portadas son inventadas (ver TARJETA DE VIDEO). No pidas ni simules fotos.
Estados: hover scale(1.02) en 220 ms · por aprobar con borde interior de 1 px ámbar al 40 % · aprobada: en 360 ms el grano baja a .05, el tinte se calienta hacia el acento y aparece el check verde (único rebote, máx. 1.02) · cargando: base + grano, opacidad .6↔1.
Pantallas: Bandeja, Ganadores, Estudio de video, Calendario y Por hacer.

TARJETA DE VIDEO (un solo componente en 3 tamaños para todo lo que muestra videos)
Portada inventada (no hay fotos reales y no las habrá en la demo):
- La miniatura de arriba (base + 2 radiales del tinte + grano .12) + el GANCHO: el título de la pieza en una caja #F4F1EA con texto #0B0D12, Plus Jakarta 700 14, interlineado 1.25, radio 8, relleno 4/8, MÁXIMO 2 LÍNEAS (con elipsis), centrado en el tercio superior. Es el título que ya existe: no inventes textos nuevos. Si el título va en el gancho, NO lo repitas en la misma tarjeta (la línea 1 del velo es el dato, no el título).
- Varía la posición de las luces y el ángulo por pieza para que no salgan iguales.
- Nada de siluetas, caras ni «fotos» hechas con CSS.
Huecos (mismo orden en todas las pantallas):
- Arriba a la izquierda: el estado (Ganador · Por aprobar · Programado · Nuevo) con la etiqueta de estado del sistema sobre chip N2 al 80 %. Si no hay estado, el chip del tipo.
- Arriba a la derecha: logo de la red en un círculo #F4F1EA de 24 px, con el logo de 14 px en el color de la red. EXCEPCIÓN APROBADA a la regla de íconos, con condiciones: (a) solo Instagram, TikTok y YouTube; (b) usa los MISMOS logos que la app ya muestra en los botones de red (Calendario, Métricas, Mis redes) para que haya un solo dibujo de cada marca; si esos no son SVG, usa los trazados oficiales (por ejemplo Simple Icons), nunca un logo redibujado a mano; (c) un solo componente reutilizado en todas las pantallas. Anótala.
- Abajo, sobre el velo linear-gradient(to top, rgba(11,13,18,.88) 0%, rgba(11,13,18,.6) 40%, transparent 70%): línea 1 = dato principal de la pantalla; línea 2 = etiqueta mono 12 500 #C9CFDA. El texto nunca sube más allá del 40 %.
- Abajo a la derecha: duración en mono 12 500 (solo video).
Tamaños:
- L (≈208 px de ancho, 9:16) en Ganadores y Estudio: todo, con gancho.
- M (180–240 px) en Bandeja, Por hacer y chat del Director: sin gancho; línea 1 = título (Plus Jakarta 16 600, una línea con elipsis). En el chat va dentro de la burbuja, en 4:5, con «INSTAGRAM · 0:32» y un botón fantasma «Ver» debajo.
- S en las celdas del Calendario: REEMPLAZA SOLO el cuadrito de miniatura que ya tiene cada celda (portada + logo en círculo de 16 px), sin texto encima. La hora, el tipo y la etiqueta de estado que hoy muestra la celda SE QUEDAN al lado: son la información del calendario. El título va en el panel de la pieza, que usa el tamaño M.
- En el chat del Director, aplica el tamaño M solo donde el chat YA muestra una pieza o video. No agregues tarjetas nuevas a la conversación.
Ganadores:
- Línea 1 = número de me gusta o guardados en DM Serif 28; etiqueta «REEL · GUARDADOS»; pastilla «Ganador» arriba a la izquierda.
- «Por qué pegó» va DEBAJO de la tarjeta, en una línea de 14 #C9CFDA; «Replicando…» como etiqueta de estado debajo.
- Cuadrícula de 5 columnas en 1120 px (≈208 + 20 de separación), con las columnas pares 32 px más abajo. Las columnas siguen alineadas: no es un collage. Cómo hacerlo sin romper nada: el orden en el código sigue siendo fila por fila (así el teclado y el lector de pantalla leen de izquierda a derecha); el desfase es un valor de estilo por tarjeta (transform: translateY(32px) en las columnas pares, calculado en Component como valor de estilo, permitido) y la cuadrícula lleva 32 px extra de espacio abajo para que la última fila no quede cortada. La entrada escalonada va por columna: retraso = número de columna × 40 ms (máximo 200 ms).
- NO agregues fichas de filtro nuevas: un control que no filtra es peor que no tenerlo. Usa los que ya existen (las pestañas de red de Ganadores y los filtros Todos / En proceso / Por aprobar / Listos de Estudio) y dales el estilo del control segmentado del sistema. Si crees que hacen falta más filtros, anótalo como propuesta.
Estudio de video: tamaño L sin desfase, insignia «Nuevo» o «Listo» y sus filtros actuales. Quita el scroll horizontal a 1440.
Interacción:
- Hover, solo con (hover:hover) y (pointer:fine): scale(1.02) en 220 ms, la luz interna se desplaza 4 % y aparece por opacidad un círculo N2 de 40 px con play_arrow.
- Al presionar: scale(.98) en 120 ms. Foco: el anillo del sistema.
- Entrada escalonada de 40 ms, máximo 6 (en Ganadores, columna por columna).
- NO reproduzcas video al pasar el mouse (DISENO-V2 §8: se cargan al tocarlos). Déjalo como propuesta en las notas.

ESTADOS VACÍOS
- Ilustración: 3 miniaturas vacías apiladas de 96×120 (base + grano + la luz del acento al 10 %), la de adelante a -4° y la de atrás a +3°, con un ícono de 40 (wght 300, #C9CFDA) al centro.
- Una frase en Plus Jakarta 20 700, opcional una línea de 14 en #C9CFDA, y UN botón: principal si es la acción principal de la pantalla, si no fantasma.
- Margen inferior = altura de la barra del Director + 24 px. Entrada escalonada de 40 ms, sin bucles.
- Hacen falta en: Bandeja › Por aprobar (texto de DISENO-V2), campana/Avisos, Por hacer, día vacío del Calendario, Ganadores y Chat Agente (con los atajos como fichas). Para los textos nuevos, propónlos en las notas; no los inventes en pantalla.

BOTONES
- Principal: píldora con var(--acc) y texto #0B0D12.
- Fantasma: fondo transparente o N1, borde 1px #2E3647 y texto #F4F1EA; hover a N2.
- No uses píldoras claras/blancas como principal.

NO HAGAS
- Sans geométrica en títulos · collage desordenado de tarjetas · grano animado · texto sobre grano sin velo · luces en medio de la pantalla · halos en todo (Mi cerebro: solo el nodo activo) · azul zafiro o rojo lava · glassmorphism en tarjetas · carrusel en arco · barra de herramientas abajo · fotos o siluetas falsas.
```

---

### Límites de este documento
- Sin Refero MCP no hay pantallas de referencia reales de bandeja, kanban, calendario, métricas, vacíos ni campana. La sección 9 se apoya en reglas de oficio y en las guías del equipo. Con la suscripción activa valdría la pena validar sobre todo Métricas y el kanban con pantallas reales.
- Pryzm, Spyglass, Butter y Endless se revisaron solo en su vista pública (una captura por página). Lo demás pide iniciar sesión.
- La tarjeta de video depende de que cada pieza traiga título, tipo, red, estado y duración. Si una pantalla no tiene alguno de esos datos, Claude Design debe dejar ese hueco vacío o usar `HUES`, sin tocar la lógica, y anotarlo.
