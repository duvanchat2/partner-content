# Notas de diseño · Creator OS (rediseño visual, escritorio)

Base guardada en `Base sin cambios/`: es la copia exacta, antes de cualquier cambio.
Alcance: escritorio, 1440 px. El celular no se tocó a propósito, aunque hereda los estilos compartidos sin romperse.

## Diagnóstico (por impacto)
1. **Sin profundidad.** Todo es panel #12161F con borde de 1 px sobre #0B0D12. No hay luz superior ni niveles: se ve plano.
2. **Sin respuesta al foco ni al clic.** Había 0 estados de foco y 0 de presión. Con teclado no se sabe dónde se está.
3. **Tipografía sin escala.** Conviven 10, 11, 13, 15, 17, 18, 22, 24, 26… La jerarquía queda pareja.
4. **Radios sin escala.** Hay 15 valores; por eso las tarjetas no se ven de una misma familia.
5. **Sombras y elevación arbitrarias.** Cada flotante tiene su propia sombra, y algunas tarjetas tienen sombra y otras no.
6. **Movimiento sin sistema.** Hay rebotes a 1.03–1.2, duraciones de .2 a .5 s, y «reducir movimiento» lo apaga todo, incluso los fundidos.
7. **Listas demasiado anchas a 1440.** En la Bandeja el título y la etiqueta quedan lejos.
8. **La barra del Director parece una tarjeta más.** Debería verse como lo que es: lo que flota sobre todo.

## Cómo se aplica el sistema
- **Letra (6 pasos):** 12 · 14 · 16 · 20 · 28 · 40. Mapeo: 10/11→12, 13→14, 15/17→16, 18/22/24→20, 26/30/34→28, 32/36/44+→40. Los íconos conservan su tamaño.
- **Radios:** 999 en pastillas y botones · 16 en tarjetas y paneles · 12 en elementos internos · 8 en chips (3–10→8, 13–14→12, 18–24→16).
- **Elevación:**
  - N0: fondo #0B0D12 + luz ambiental del acento arriba (radial al 7 %).
  - N1: panel #12161F + borde #232A38 + `inset 0 1px 0 rgba(255,255,255,.04)`.
  - N2 (hover de tarjetas): #1A2030 + `0 1px 2px rgba(0,0,0,.4), 0 8px 24px rgba(0,0,0,.28)`.
  - Flotante: `0 24px 60px rgba(0,0,0,.5)`.
- **Botones:**
  - Transición de 140–160 ms con cubic-bezier(.2,.8,.2,1). Sin «transition: all».
  - Al presionar: `scale(.97)`.
  - Foco: anillo `0 0 0 2px #0B0D12, 0 0 0 4px acento` con `:focus-visible` (solo con teclado, no al hacer clic).
  - Campos de texto: anillo interior del acento en lugar de `outline:none`.
- **Movimiento:**
  - Entradas: opacidad + translateY(8px) en 220 ms.
  - Pop: desde scale(.96), sin rebote.
  - «Reducir movimiento»: todo dura 120 ms, una sola vez y sin bucles; los cambios se notan, pero sin desplazamientos largos.
- **Token info = #7EC8F0:** solo para «En proceso» y «Programado». Contraste: 9,8:1 sobre el panel y 8,8:1 sobre N2.
- **Acento siempre por variable:** `a`, `::selection` (color-mix 32 %) y caret usan `var(--acc,#E8B84A)`.
- **Reducir movimiento:** dentro del media query, las entradas (*-in, *-pop, *-open) se redefinen para animar solo la opacidad; los bucles se detienen.
- **Detalles del navegador:** selección de texto con el acento, caret dorado y barras de scroll finas #2E3646.

## Punto de control 1: cambios
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell | Fondo de la app | #0B0D12 plano → #0B0D12 + luz radial del acento al 7 % arriba | Nivel N0: da atmósfera sin ruido |
| Shell | Barra lateral | rgba(11,13,18,.7) con borde #232A38 → degradado #12161F→#0B0D12 con borde #1A2030 | Se separa del contenido sin marcar una línea dura |
| Shell | Botones del menú, contadores, campana, Más | sin foco ni presión → anillo :focus-visible + scale(.97) + transición de 140 ms | Estados vivos y accesibles con teclado |
| Shell | Píldora de contadores | sombra 0 8px 24px → N1 (solo luz superior); números 22→20 px | Pesa menos que el título de la pantalla (U7) |
| Shell | Barra del Director | panel con sombra 0 12px 32px → superficie translúcida con desenfoque 14 px, borde #2E3646 y sombra flotante | Es lo único que flota sobre el contenido; ahora se lee así |
| Shell | Campo del Director | outline:none → anillo interior del acento al enfocar | Foco visible (antes no se veía) |
| Shell | Menú Más, campana, chat, toasts | sombras distintas → una sola sombra flotante; el toast con aria-live="polite" | Un solo nivel flotante; los toasts se anuncian al lector de pantalla |
| Shell | Animaciones co-in y co-pop | translateY(12px) y rebote a 1.03 → translateY(8px) y desde .96 sin rebote; 220 ms | Más calma y premium |
| Shell | Reducir movimiento | apagaba todo → 120 ms, una vez, sin bucles | Se entiende qué cambió sin moverse |
| Bandeja | Contenedor | ancho completo → máx. 1120 px centrado; separación entre bloques 16→24 | El ojo no viaja 1.000 px entre título y etiqueta (U5) |
| Bandeja · Tu contenido | Tarjetas | sombra suelta o ninguna → N1; hover a N2 | Profundidad consistente |
| Bandeja · Tu contenido | Aprobar / Cambios / Rechazar | sin estados → foco y presión | Mismo patrón en todos los botones |
| Bandeja · Tu contenido | Títulos de columna | DM Serif 24 → 20 | Escala de 6 pasos |
| Bandeja · Avisos | Filas, chips, botones y campo de respuesta | escala, radios, foco y presión del sistema; av-pop sin rebote | Igual que el shell |

## Correcciones del supervisor al punto de control 1
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell | Toast en escritorio | centrado arriba (left:50%) → arriba a la derecha, debajo de la campana (right:24px, top:84px); el celular no cambia | No tapa el título ni la navegación del Calendario |
| Todas | Acento en <helmet> | #E8B84A escrito a mano → var(--acc) y color-mix | Funciona con cualquier marca |
| Todas | Reducir movimiento | acortaba a 120 ms → las entradas solo animan la opacidad | Sin desplazamiento ni escala |
| Calendario | «Programado» | #8FB8FF → info #7EC8F0 (también el resumen y la leyenda) | Un solo azul, el de estado |

## Punto de control 2: cambios
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| A2 · Shell + Avisos | Fuente de avisos | dos listas (la campana con 4, Avisos con 7) → una sola fuente (`avisos-store.js`) que leen la campana y Avisos | Un solo número que coincide en todas partes (U1) |
| A2 · Shell | Contadores | campana = acumulado del toast; pestaña Avisos = sin leer o por responder; Bandeja = piezas por aprobar → los tres cuentan los avisos sin leer | Igual que arriba |
| A2 · Shell | Campana | 4 avisos propios → los 5 más recientes, los no leídos en negrita con fondo del acento al 7 %, y el enlace «Ver todos en la Bandeja» (antes vivía en «Más») | La campana es la vista rápida de la Bandeja |
| A2 · Shell | Toque en un aviso de la campana | solo cerraba → lo marca leído y lo abre en Bandeja › Avisos | Mismo destino que en la lista |
| Avisos | Conversación | sin anuncio → role="log" aria-live="polite" | Los mensajes nuevos se leen con lector de pantalla |
| A4 · Métricas | Instagram | 309.900 seguidores, 5.126 ganados, 1,25 M vistas, Facebook 98.500 → 18.420, 1.240 ganados, 410 se fueron, 286.400 vistas, Facebook 6.240; escala de la gráfica 4,4 | Cuadra con Mis redes y las proporciones son creíbles |
| Edificio 3D · día | Cielo, niebla y luz | celeste y gris, sol alto blanco → cielo azul profundo con horizonte cálido (#2E4466→#E7C49A), niebla cálida #B79F84 y sol rasante #FFD3A1 | Luz de tarde que combina con la app |
| Edificio 3D · noche | Pisos y ventanas | solo bajaba la luz → paredes iluminadas con el color de cada departamento, ventanas laterales del color del depto. y niebla #0C1324 | Se ve qué departamento trabaja |
| Edificio 3D | Etiquetas flotantes | pastillas blancas que flotaban en bucle → superficie N2 #1A2030, borde #2E3646, chip del color del depto. y sin bucle | Mismo lenguaje que la app; un pulso menos |
| Shell | Cielo CSS detrás del 3D | #7EC8F0→#CFE9F7 → los colores del nuevo cielo | Sin salto mientras carga |
| Todas | Miniaturas | rayas diagonales → degradado de 165° del color de la pieza con una luz suave arriba (se conservan el ícono y la etiqueta del tipo) | Se ven terminadas (V3) |
| Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio, Chat Agente | Sistema | letra, radios, N1/N2, foco, presión y transiciones (mismo transformador que el shell) | Una sola familia visual |
| Todas | Rebotes | cal-pop 1.12, ev-drop 1.12, ca-check 1.2, rd-pop 1.05, gn/ev/cb-pop 1.03 → entradas desde .96 sin rebote; solo al celebrar (aprobar, conectar, tarea lista) hasta 1.06–1.08 | Calma (M3) |
| Todas | Pulsos infinitos | rd-warn, gn-shine y cal-pulse (avisos y llamados de atención) en bucle → 3 veces. Siguen en bucle lo que está EN VIVO: punto «trabajando ahora», «en vivo», línea de la hora actual, la etapa actual de Estudio (ev-glow) y los spinners. Con «reducir movimiento» todo se detiene | M2 · decisión del supervisor |
| Mi cerebro | Brillo | halo con blur de 6 px al 50 %, cometas con drop-shadow y flash de 60 px → halo de 4 px al 30 %, cometas sin sombra y flash de 16 px | Brilla menos y destaca más (V7) |
| Por hacer | «Ya lo grabé» | dorado en todas las tarjetas → principal solo en la primera pendiente; el resto en secundario con borde | Una acción principal por zona (U4) |
| Mis redes | Botón principal | «Conectar» dorado al lado de «Volver a entrar» ámbar → si hay una red por reconectar, «Conectar» pasa a secundario | Una acción principal visible |
| Calendario | Panel de la pieza | acciones al final del scroll → barra de acciones fija abajo del panel, con borde superior | Siempre visibles (U8) |
| Métricas | Gráfica | barras doradas fijas → color del acento al 62 % y el pico al 100 %; línea de promedio punteada con «Promedio X al día»; hover con brillo y aria-label con el valor | V8 |
| Bandeja · Tu contenido | Entrada de tarjetas | sin animación → co-in de 220 ms con escalonado de 40 ms (máx. 6) | M4 |
| Estudio | Barra de progreso | width .45s linear → width 360 ms con la curva del sistema | Sin linear en movimiento |
| Chat Agente | Área del chat | mensajes pegados arriba → empiezan desde abajo, con luz sutil y role="log" aria-live | Más presencia y accesible (V10) |

| Shell | Encabezado a 1280 | se desbordaba unos 114 px y la campana quedaba cortada → el título y la campana ya no tienen ancho mínimo fijo, la píldora se puede encoger y, por debajo de 1360 px, los contadores muestran solo ícono y número (la etiqueta queda en aria-label y title) | Nada se monta a 1280 |

### Propuestas (no aplicadas)
- **Barra de progreso de Estudio con transform: scaleX:** queda como propuesta. Por ahora anima width con la curva del sistema (sin linear).
- **Tooltip propio en la gráfica:** queda como propuesta para después. Por ahora usa el title nativo más aria-label.
- **Latido del cerebro:** se mantiene, más suave (DISENO-V2: «pulso de luz 2–3 s por ciclo»), y se detiene con «reducir movimiento». Aprobado por el supervisor.
- **Cielo por defecto.** Sigue siendo «día» (vive en la lógica). Se propone «noche» o una «hora dorada» como valor por defecto para la demo.
- **Menú sin «Más» en escritorio.** Queda como propuesta (A1 retirada).

### Pendiente del punto de control 1 (ya resuelto)
- **Miniaturas con dirección de arte.** Hoy son rayas. Se usará el color del tipo de pieza, que ya está en los datos.
- **«En proceso» usa el azul #7EC8F0**, fuera de la paleta de estados. Hay que decidir entre un token `info` y un neutro.
- **Escalonado de 40 ms en las listas.** Hoy la animación de entrada se asigna desde la lógica; se ajustará solo el valor del delay.
- **A2 (campana = misma lista que Avisos):** hoy el enlace «Ver todos en la Bandeja» aparece en el menú «Más» en lugar de en la campana. Se corrige en el commit ux de A2.
- **A4 (18.420 seguidores en todas partes).**
- **El resto de pantallas**, en el orden del brief.

## Resumen final (punto de control 2)
- **Sistema aplicado:** letra en 6 pasos; radios 999/16/12/8; elevación N0/N1/N2 más flotante; botones con foco (:focus-visible), presión y transiciones de 140–160 ms; curva cubic-bezier(.2,.8,.2,1); token info #7EC8F0.
- **Pantallas tocadas:** shell, Bandeja (Avisos y Tu contenido), Por hacer, Edificio 3D (día y noche), Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio de video, Chat Agente y Personajes 3D.
- **Lógica cambiada solo en:** A2 (`avisos-store.js`, la campana y Avisos) y A4 (datos de Instagram en Métricas). El resto son valores de estilo y animación.
- **Verificación:** la revisión automática solo midió a 1280 px (encabezado corregido) y confirmó A2. Las pruebas a 1440 y 1280 en el navegador, con teclado y con «reducir movimiento», las hace el supervisor en la revisión del export.

## Ajustes del supervisor al punto de control 2
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell | Contadores a menos de 1360 px | etiquetas ocultas («3 3 2 2 9») → etiquetas cortas del celular (Aprobar · Esperan · Proceso · Listos · Semana) y padding de 8 px | Los números siguen teniendo explicación |
| Por hacer | «24 k compartidos» | se partía en dos líneas a 1280 → white-space:nowrap | Una línea por elemento |
| Estudio | Luz de fondo | inset:-8px con azul de Estrategia y violeta → inset:0 con la luz del acento al 8 % | Sin scroll horizontal y con la luz N0 del sistema |
| Métricas | Etiqueta del promedio | a la derecha, sobre las últimas barras → al extremo izquierdo, encima de la línea, con fondo N1 y borde | No tapa datos |

## Ronda 3 · Punto de control 3A
Base guardada en `Base ronda 3/`, con el estado aprobado en el punto de control 2 más sus 4 ajustes.
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Todas | Tokens | #7B8494 → #9AA3B2 en todo; #2E3646 → --line-strong #2E3647 | Contraste sobre N2 y un solo borde fuerte |
| Todas | Botón fantasma | borde #232A38 → #2E3647 (en botones con fondo transparente) | Botón fantasma del sistema |
| Todas | Carga de Material Symbols | wght 400–600 y GRAD 0 → wght 300–600 y GRAD -25..0 | Sin eso, GRAD -25 y wght 300 no funcionan |
| Todas | Íconos | 14, 18, 22, 26, 28 y 32 px con FILL 1 en casi todos → solo 16, 20, 24 y 40 (14→16, 18/22→20, 26–32→24, más de 36→40); FILL 0 por defecto, FILL 1 solo en el ítem activo del menú (n.fill) y en los checks de «hecho»; wght 400 (300 a 40 px), GRAD -25 y opsz igual al tamaño (mínimo 20) | Un solo set con grosor parejo |
| Shell | Fondo N0 | dos orbes redondos de 720–800 px que viajaban 8vw/6vh (50 s y 60 s), uno en azul info → capa 1: luz del acento al 8 % anclada arriba a la izquierda, deriva de ±2 %/±1,5 % en 48 s (alternate). Capa 2: contraluz fría rgba(72,96,150,.10) abajo a la derecha, quieta. Capa 3: grano SVG feTurbulence estático de 160 px, soft-light al 5 %. Todo dentro del contenedor de fondo, sin body ni ::before | Fondo con vida, sin blobs y con menos de 1 KB de recursos |
| Ganadores | Tarjeta | 3 vistas (texto tipo tuit, foto y lámina) en 4:5 → tarjeta de video L: portada inventada con 2 radiales del color de la red de la pestaña (Instagram #E1306C, TikTok #22D3E6, YouTube #FF3B30) cuya posición y ángulo varían por pieza, grano al 12 %, gancho con el título en caja #F4F1EA (máximo 2 líneas), estado con punto arriba a la izquierda, logo de la red arriba a la derecha, velo con el número en DM Serif 28 y la etiqueta «TIPO · MÉTRICA» en mono 500 | Un solo componente y una portada que se ve terminada |
| Ganadores | Proporción | todas 4:5 → la real: reel 9:16, carrusel 4:5, estática 1:1 | Proporción real |
| Ganadores | Debajo de la tarjeta | título + «Por qué pegó» en 2 líneas → solo «Por qué pegó» en una línea de 14 #C9CFDA (el título vive en el gancho y no se repite); «Replicar…» / «Replicando…» como etiqueta de estado | Una línea por elemento |
| Ganadores | Cuadrícula | 4 columnas → 5 columnas desde 1100 px; columnas pares 32 px más abajo y 32 px extra al final; entrada por columna, 40 ms por columna (máx. 200) | Desfase de Spyglass sin cambiar el orden de lectura |
| Estudio | Tarjeta de video L | rayas, círculo blanco de 56 px y título sobre el velo → portada inventada (los tonos por pieza que ya existían, como radiales) + grano + gancho con el título + chip «VIDEO 01» con ícono + logo + círculo N2 de 40 px con el ícono del estado + velo con estado, barra y «REEL · INSTAGRAM» | El mismo componente que Ganadores |

| Ganadores | Etiqueta «Replicar…» | 20 px más ancha que la tarjeta (sin box-sizing) → box-sizing:border-box | No invade la columna vecina |
| Shell | Contadores entre 760 y 1100 px | se cortaba el último → solo ícono y número (aria-label y title con el nombre) | Fuera del alcance de 1280–1440, pero sin cortes |

**Excepciones (anotadas):**
- **Logos de red:** la app no tenía SVG de marcas (los botones de red usan Material Symbols sobre un cuadro de color). Se usan los trazados oficiales de Simple Icons (CC0), servidos desde cdn.simpleicons.org con el color de la red, como `<img>` de 14 px en un círculo #F4F1EA de 24 px. Es una sola forma de pintarlos, la misma en Ganadores y en Estudio, y no hay logos dibujados a mano.
- **Desfase en Ganadores:** se hizo con margin-top por tarjeta en vez de transform, porque la animación de entrada ya usa transform y se lo comería. Las columnas siguen alineadas y el orden del código sigue siendo fila por fila.
- **Estudio:** el estado (En edición · Por aprobar…) va en la línea 1 del velo y el chip «VIDEO 01» arriba a la izquierda. La red siempre es Instagram porque el dato no existe en Estudio. La duración no aparece porque tampoco existe. Ambos huecos se dejaron sin inventar datos.
- **Hover:** solo escala 1.02. El círculo con play al pasar el mouse no se hizo, porque mostrar un hijo con el hover del padre no se puede con estilos en línea sin lógica. Queda como propuesta.
- **tabular-nums en DM Serif Display:** está declarado, pero DM Serif Display no trae la función tnum, así que no tiene efecto. Los números de Ganadores no van en fila comparable; en los KPI de Métricas se revisará en la ronda 3B.

## Correcciones del supervisor al punto de control 3A
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Ganadores | Logos de red | `<img>` desde cdn.simpleicons.org → `<svg viewBox="0 0 24 24">` en línea con el `<path>` oficial de Simple Icons (CC0) por marca, fill del color de la red, en el círculo #F4F1EA de 24 px (una sola forma de pintarlo) | Sin terceros ni dependencia de red |
| Estudio | Red inventada | logo de Instagram y «REEL · INSTAGRAM» en todas → sin logo ni etiqueta de red; solo el chip «VIDEO 0n», que es lo que se sabe | No inventar datos |
| Estudio | Carrusel horizontal | flex con overflow-x (la fila de 1044 px no cabía en 955) → grid auto-fill minmax(180px, 1fr), sin scroll horizontal | Cuadrícula de la v2.2 |
| Ganadores | Portada real | todas con portada inventada → se restituyen las vistas reales: tuit para las estáticas y lámina para los carruseles, dentro del nuevo marco (estado, logo, velo con número y etiqueta). La portada inventada con gancho y grano queda solo para los reels | El texto que funcionó es la portada real |
| Ganadores | Proporción | 1:1, 4:5 y 9:16 mezcladas → todas en 4:5, con el desfase de 32 px | Sin huecos |
| Ganadores | «Por qué pegó» | 1 línea cortada → EXCEPCIÓN: hasta 2 líneas (line-clamp 2), 14 px | Es lo más valioso de la pantalla |
| Ganadores | «Replicar…» | cortado sin puntos suspensivos → elipsis en un span interno | Se nota que sigue |
| Ganadores | Tinte de la portada inventada | 42 % y 22 % → 55 % y 30 % | Cada pieza con color propio |

## Ronda 3 · Punto de control 3B
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Bandeja · Por aprobar | Tarjeta M | franja de 220 px con el ícono de play y el título debajo → portada M de 180 px en su proporción real (reel 9:16, carrusel 4:5) centrada sobre un fondo con el mismo tinte; grano al 12 %, borde interior ámbar al 40 % («por aprobar»), estado «Por aprobar» con punto, círculo N2 de 40 px con play y velo con el título (16 600, una línea) más «TIPO · DURACIÓN» en mono 500. El título ya no se repite debajo | Tarjeta M del sistema con proporción real |
| Shell · En proceso, Listo y Por hacer | Miniaturas | degradado lineal → dos radiales con los tonos por pieza (HUES), base #151A24 y grano al 12 % | Mismo material que la tarjeta de video |
| Calendario, Métricas y Mis redes | Miniaturas creadas en la lógica | degradado lineal → dos radiales con los tonos por pieza (solo valores de estilo; sin capa de grano, porque la crea la lógica) | Mismo material |
| Mi edificio | Cielo y niebla | el cielo empezaba en azul, la niebla de día era cálida → el cielo nace en #0B0D12 arriba (22 %) y la niebla termina en #0B0D12 en día y en noche (de día, más lejos: 150–380) | El 3D se funde con N0 |
| Mi edificio | Luz del edificio | no había → capa CSS sobre el canvas: radial del acento al 16 % centrada en la torre, en modo screen, más grano al 4 % (pointer-events:none) | «La luz sale del edificio» |
| Shell | Estados vacíos (Bandeja › Por aprobar, Por hacer, pantallas vacías) | círculo con borde punteado que latía → 3 miniaturas vacías apiladas de 96×120 (base + grano + luz del acento al 10 %, a −4°, −1° y +3°), ícono de 40 en wght 300 #C9CFDA y entrada escalonada de 40 ms, sin bucle. Se cambia solo el helper visual emptyArt (mismo nombre y uso) | Ilustración del sistema |
| Ganadores | Estado vacío | círculo dorado con el trofeo → las mismas 3 miniaturas apiladas con el trofeo | Igual |

### Pendiente y propuestas de la ronda 3B (no hechas, con el motivo)
- **Calendario S (logo de la red en las celdas):** las celdas ya tienen el material nuevo en el cuadrito, pero el logo de 16 px no se agregó todavía.
- **Chat del Director, tarjeta M:** hoy el chat no muestra piezas (solo tarjetas-enlace con ícono y texto), así que según la condición 5 no corresponde agregarla.
- **Bandeja · En proceso:** sigue con su miniatura (ya con el material nuevo) y el título debajo. Se propone pasarla a tarjeta M igual que «Por aprobar».
- **Estados vacíos de Avisos, día vacío del Calendario y Chat Agente:** no se hicieron. Los textos propuestos son «Estás al día», «Este día está libre» y los atajos como fichas; no se pusieron en pantalla, como pide el brief.
- **KPI de Métricas con ancho mínimo** (DM Serif no trae tnum): pendiente.
- **Círculo con play al pasar el mouse en la tarjeta L:** sigue como propuesta, porque necesita lógica.

## Punto de control 3C (cierre de la ronda 3)
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Calendario | Celdas (tarjeta S) | cuadro de color con ícono Material de la red → círculo #F4F1EA de 16 px con el logo oficial en SVG en línea (el mismo trazado y color que Ganadores; logoPath y logoFill en pv). La hora, el tipo y el estado de la celda se quedan | Un solo componente de logo |
| Bandeja | Portada M | ancho de 180 px (unos 320 px de alto en 9:16) → alto máximo de 240 px y ancho según la proporción real, en Por aprobar y En proceso | Ver al menos 2 piezas por columna |
| Bandeja · En proceso | Tarjeta | miniatura de 160 px con el título debajo → tarjeta M igual que Por aprobar, con borde interior info al 35 %, estado «En proceso» y velo con título + tipo. Debajo se quedan el estado del equipo y la barra | Las tres columnas hablan igual |
| Bandeja | Título en la tarjeta M | 1 línea cortada → EXCEPCIÓN: hasta 2 líneas (line-clamp 2) | Es lo que se aprueba |
| Avisos | Vacío | ícono check y «Todo al día. No tienes nada por responder» → 3 miniaturas apiladas con la campana y «Estás al día» (texto aprobado) | Sistema de vacíos |
| Campana | Vacío | no existía → mismas miniaturas y «Estás al día» cuando no hay avisos (bellEmpty, valor de visibilidad) | Igual |
| Calendario | Día vacío | «Tu equipo está preparando contenido para este día» → «Este día está libre» (texto aprobado). Se mantiene el ícono de 24, porque la celda de 76 px no tiene espacio para las 3 miniaturas | Cabe en la celda |
| Chat Agente | Vacío | área vacía → 3 miniaturas apiladas con el ícono forum y las fichas «Quiero ideas», «Edita mi video» y «¿Mi mejor video?» mientras hay 2 mensajes o menos (fewMsgs). Las fichas usan el send() que ya existe. **EXCEPCIÓN de lógica:** se agregan la lista starters y fewMsgs | Aprobado por el supervisor |
| Métricas | KPI | los números cambiaban de ancho al contar → min-width por número según la longitud del valor final (0,62 em por carácter) | DM Serif no trae tnum |

## Ronda 4 · Animaciones con sentido (punto de control 4)
Base guardada en `Base ronda 4/` (ronda 3 aprobada).
| # | Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|---|
| 1 | Shell, todas las pantallas | Entrada de sección | co-in (opacidad + 8 px, 220 ms) → co-screen: opacidad + 8 px + blur(6px→0), 260 ms, solo en el contenedor `<section data-screen-label>` de cada pantalla. **EXCEPCIÓN:** filter blur, un elemento a la vez | «Cambiaste de lugar» |
| 7 | Mi edificio | Cargando | solo la pastilla «Cargando tu edificio…» → detrás, la forma real (ala + torre, rectángulos #151A24 de radio 12) con un barrido rgba(255,255,255,.05) por translateX en 1,6 s (en vivo) | «Ya viene», con su forma |
| 2 | Barra del Director | Hilo de luz | **No se aplicó:** el shell no tiene un estado «el Director está respondiendo» (no hay puntitos de escritura en la barra; responde al instante). Queda como propuesta: hace falta un estado `dirTyping` en la lógica | Regla: no inventar estados |
| 3 | Bandeja › En proceso | Estado («Editando tu video», «Escribiendo el guion») | color info → brillo con linear-gradient #C9CFDA/#F4F1EA recortado al texto (2,4 s, en vivo). **EXCEPCIÓN:** texto con degradado, solo en estados en vivo | «Esto avanza ahora» |
| 3 | Chat Agente | «Trabajando ahora» | gris fijo → mismo brillo mientras trabaja; fijo en #9AA3B2 en pausa o al terminar | Igual |
| 4 | Ganadores (L), Estudio (L), Bandeja (M, en las 2 columnas) | Reflejo al pasar el mouse | sin reflejo → capa propia con linear-gradient(115deg…) de 250 % que pasa de 120 % a -20 % con style-hover (700 ms). Es una capa hija con hover propio (no pointer-events:none), y el clic sigue llegando al botón por burbujeo. **EXCEPCIÓN:** transición de background-position | La portada se siente física |
| 5 | Campana y Bandeja › Avisos | Aviso nuevo | aparecía de golpe → la fila entra con grid-template-rows 0fr→1fr + opacidad en 300 ms, solo en el aviso con tiempo «Ahora» (el que acaba de entrar). **EXCEPCIÓN:** anima grid-template-rows, un solo elemento y una vez | «Llegó algo nuevo» sin saltos |
| 6 | Toast de aprobado (Bandeja y Avisos) y check de aprobada (Calendario) | Chispa | solo el check → 8 rayitas de 2×8 px como hijos del check, rotadas cada 45°, en verde y acento alternados, de -6 a -18 px, 420 ms y una sola vez (al aparecer el check) | Celebra aprobar |
| — | Todas | Reducir movimiento | co-screen, av-rows y co-rows: solo opacidad · brillo: fijo (sin desplazar) · barrido: quieto en opacidad .7 · chispas: no aparecen · reflejo: transición de 120 ms (prácticamente sin reflejo) | Accesibilidad |

**Pendiente y propuestas de la ronda 4:**
- **Hilo de luz en la barra del Director:** falta el estado de «respondiendo», como dice la tabla.
- **Skeleton en las miniaturas cargando y en Métricas antes de los datos:** no existe ese estado de carga en la demo (los datos están al instante). Se aplicó solo al edificio, que sí carga.
- **Brillo en «Subiendo 63 %» de Estudio:** no se aplicó en esta ronda. Esa etiqueta vive en la lógica de las tarjetas de estado.
- **Spotlight que sigue al cursor, Text Generate y toasts apilados:** se quedan como propuestas, según el documento.

## Ajustes del supervisor al punto de control 4
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Estudio | «Subiendo …%» y «En edición …%» | color fijo → mismo brillo en vivo que Chat Agente (liveTxt/liveAnim en cardVals, solo valores de estilo); fijo en «reducir movimiento» | Comunica «avanza ahora» |
| Shell, Ganadores, Estudio | Reflejo con «reducir movimiento» | destello de 120 ms → `body{--glare:1}` en el reset de body y `body{--glare:0}` dentro del media query; la capa del reflejo lleva `opacity:var(--glare,1)` | Apagado del todo |

## A5 · ux («escribiendo…» del Director, cambio de lógica autorizado)
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell · lógica | Respuesta del Director | llegaba a los 650 ms → estado `dirTyping`: al enviar pasa a true; a los 1200 ms pasa a false y llega la misma respuesta de siempre. Si llega otro mensaje se reinicia el tiempo, y el temporizador se limpia al desmontar. No cambia qué responde | Aprobado por el dueño del producto |
| Shell · chat | Burbuja | sin indicador → 3 puntitos en una burbuja N2 (co-dots, el patrón de los chats de la app) mientras dirTyping, con role="status" | «Tu Director está escribiendo» |
| Shell · barra del Director | Hilo de luz (Border Beam) | sin indicador → la barra con position:relative, overflow:hidden e isolation; adentro, una capa conic-gradient (inset:-150%) que gira en 2,8 s, linear, infinite, y encima una máscara #12161F con inset:1px (solo se ve 1 px de luz). Se desvanece en 220 ms y el borde pasa al acento al 60 % mientras escribe | El momento vivo de la app |
| Shell | Reducir movimiento | — → sin giro (la capa queda en opacidad 0), puntitos fijos y borde en el acento al 60 % mientras escribe | Accesibilidad |

## Ronda 5 · Bandeja clara y vista previa (punto de control 5)
Base guardada en `Base ronda 5/` (ronda 4 aprobada, con sus 2 ajustes y A5).

### A6 · ux (estructura de la Bandeja, autorizada)
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Bandeja | Pestañas | Avisos · Tu contenido (con 3 columnas) → Para aprobar · Te preguntan · En camino, con el número en cada pestaña | Cada cosa en un solo lugar (PLAN-V2) |
| Bandeja | Avisos informativos | vivían en la pestaña Avisos → SOLO en la campana (misma lista de avisos-store). La campana excluye los tipos 'aprobar' y 'decidir' | No se mezcla lo que se aprueba con lo informativo |
| avisos-store | Tipo nuevo 'decidir' | — → 2 ejemplos aprobados: «¿Sale hoy a las 7 pm, después de tu post de las flores?» [Sí, a las 7 pm] [Otra fecha] y «Esta nota tuvo 77 me gusta · ¿La dejamos o la archivamos?» [Dejarla] [Archivarla] | Te preguntan |
| Bandeja | Pestaña al abrir | abría en Avisos → Para aprobar; si está vacía y hay preguntas, Te preguntan (bCur, mientras el cliente no elija otra) | Nunca abre en una pestaña vacía |
| Bandeja | Vacíos | — → si no hay nada por aprobar ni preguntas: «Estás al día. Pídele algo al Director» + botón. Si no hay nada por aprobar pero sí preguntas: botón «Nada por aprobar · Tienes N preguntas →» | Textos aprobados |
| Menú | Ícono de Bandeja | avisos sin leer → Para aprobar + Te preguntan | Lo que espera al cliente |
| Campana | Número | todos los avisos sin leer → solo los informativos sin leer | Igual |
| Bandeja · En camino | Contenido | — → las columnas En proceso y Listo de siempre (tarjetas M y Listo), en 2 columnas | Solo para mirar |

### Tarjetas y vista previa
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Para aprobar | Cuadrícula | columna única → auto-fill minmax(300px, 1fr) de tarjetas M | Ver varias piezas |
| Para aprobar | Tarjeta | Aprobar · Cambios · Rechazar → Aprobar (verde) · Pedir cambios (fantasma) · «⋯» (abre la vista previa, donde están Rechazar, Archivar y Eliminar). La portada abre la vista previa (role="button", Enter o espacio) | 2 acciones claras; las destructivas, aparte |
| Te preguntan | Tarjeta | — → miniatura chica (abre la vista previa si la pregunta tiene pieza) + pregunta en 1 línea + «Tu equipo · hace 20 min» + la respuesta recomendada como principal, la otra como fantasma y «⋯» = «Otra cosa…» (abre el chat con la pregunta). Al responder sale con «Listo · respuesta · Deshacer» (5 s) | Spec |
| Vista previa (`Vista previa.dc.html`, nuevo) | Panel | — → panel de 880 px sobre un velo con blur, entrada de 360 ms (scale .96→1 + opacidad), role="dialog" aria-modal aria-labelledby; Esc o el velo la cierran y el foco vuelve a la tarjeta | Ver antes de aprobar |
| Vista previa | Reproductor | — → reel: play/pausa (botón grande y en la barra; espacio), sonido, barra arrastrable (input range con accent-color), «0:12 / 0:32» y pantalla completa (requestFullscreen), con un tiempo simulado sobre la portada inventada. Carrusel: flechas, puntitos y «2 de 6» con aria-live; ← → cambian de lámina | En la plataforma real se conecta al video y se carga solo al tocar play (DISENO-V2 §8) |
| Vista previa | Derecha | — → «PARA APROBAR · 1 DE 3», título en 1 línea, «Reel · sale mañana a las 7:00 pm en Instagram», «Lo que hizo tu equipo» (las viñetas de avisos-store) y abajo, fijos: Aprobar, Pedir cambios y el menú «⋯» (Rechazar, Archivar, Eliminar) | Spec |
| Vista previa | Navegación | — → flechas laterales de pieza anterior y siguiente; con el teclado, ← → (en un carrusel, Shift + ← →) | Revisar varias piezas seguidas |
| Aprobar (tarjeta y vista previa) | Resultado | toast sin deshacer → chispa (ronda 4) + «Aprobado · sale mañana 7 pm · Deshacer» durante 5 s; la pieza pasa a En camino. En la vista previa salta a la pieza siguiente | Spec |
| Pedir cambios | Resultado | movía la pieza a En proceso → abre el chat del Director con «Cambios en «título»: » escrito y el foco en el campo | Spec |

**Notas:**
- **Red y fecha en la vista previa:** las piezas de la demo no traen red. Se muestra «en Instagram», que es la red de los avisos de esas piezas; en la plataforma real sale del dato de la pieza.
- **Atajos de teclado:** en un carrusel, ← → cambian la lámina y Shift + ← → cambian de pieza, para que no choquen.
- **Archivar y Eliminar:** en la demo hacen lo mismo que Rechazar (la pieza sale de la lista).
- **Celular:** las pestañas nuevas también se ven en celular; las pestañas internas de columnas quedan ocultas.

| Vista previa | Foco y teclado | el foco se quedaba en el body (el panel carga de forma diferida), así que Esc y las flechas no respondían → el panel toma el foco cuando su ref existe (con reintento) y el teclado se escucha en window mientras está abierta | Esc y las flechas funcionan siempre |
| Vista previa | Primer play | se perdía (el primer cambio de estado reiniciaba la pieza) → la pieza actual se guarda al montar y solo se reinicia cuando cambia de verdad | Play funciona al primer clic |

## Ronda 6 · Dirección «luz de borde» (punto de control 6A)
Base guardada en `Base ronda 6/` (ronda 5 aprobada). **Cambia la guía DISENO-V2:** el acento dorado se retira de la app. Pasa a blanco para actuar (CTA) y azul para la luz (decisión del dueño del producto; falta avisar al equipo: Dilan y Sofía).
Alcance del 6A: el shell (marco, menú, encabezado, campana, barra del Director y Bandeja), Avisos y Vista previa. Las demás pantallas siguen con los tokens anteriores hasta el 6B.
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell, Avisos, Vista previa | Tokens | #0B0D12/#12161F/#1A2030/#232A38/#2E3647 → bg #05070D · N1 #0C1018 · N2 #131A26 · line #1C2433 · line-strong #2A3447. Texto #F4F1EA/#C9CFDA/#9AA3B2 → #F2F4F8/#B9C2D3/#8C97AB. Info #7EC8F0 → blue-ink #6EA0FF | Paleta de la ronda 6 |
| Shell | var(--acc) | dorado en botones, foco, activo y luz → --acc del shell = blue-ink #6EA0FF (foco, ícono activo, textos de acento). La marca del cliente (prop accent) queda reservada para la luz del edificio (6B) | Roles nuevos |
| Shell, Avisos, Vista previa | Botón principal | píldora dorada → píldora #F2F4F8 con texto #05070D; en hover, #FFFFFF + halo azul; presión .97. Aprobar sigue verde | Blanco para actuar |
| Todas | Foco | anillo dorado → 0 0 0 2px #05070D, 0 0 0 4px #6EA0FF | Azul para el foco |
| Shell | Logo «K&Co» y números grandes en DM Serif | azul (var(--acc)) → #F2F4F8 | Spec: logo y números en blanco |
| Shell | Menú activo | fondo del acento al 16 % → blue-ink al 16 % e ícono #6EA0FF con FILL 1 | Spec |
| Shell, Vista previa | Luz de borde | panel N1 con borde #1C2433 → borde transparente con degradado de 160° (rgba(110,160,255,.45) → .06 → transparente) en border-box sobre N1 en padding-box; en hover de tarjeta sube a .65 sobre N2. Solo en paneles y tarjetas de radio 12 a 20, nunca en chips ni botones | La firma de las referencias |
| Shell | Fondo | luz del acento al 8 % + grano al 5 % → fondo liso, radial azul al 14 % arriba a la izquierda (deriva de 48 s), contraluz fría y 2 cintas de luz SVG (path curvo con trazo degradado #3B7BFF → #5EC8FF/#8B6CFF → transparente de 1,5 px, más una copia con feGaussianBlur), ancladas a las esquinas y con deriva de 60 s. Se quitó la capa de grano | Vidrio y líquido, sin grano |

**Pendiente para el 6B:** replicar en Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio y Chat Agente; el anillo de luz del edificio y A7 (noche por defecto); el grano de las portadas a .08 con el brillo líquido; y el recolor (hilo del Director a cian, chispa en verde y azul, barras de Métricas, Mi cerebro).

## Ronda 6 v3 · «Escenario negro con luz de cine» (basada en Screen Movie) · punto de control 6A
**Reemplaza** a la versión azul de «luz de borde» de arriba: se descartó y, para este 6A, el shell, Avisos y la Vista previa se rehicieron desde `Base ronda 6/`.
**Cambia la guía DISENO-V2:** se retiran el dorado, la serif (DM Serif Display) y el grano. Queda blanco y negro con luz de escena, con Inter en negrita (falta avisar al equipo).
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell, Avisos, Vista previa | Tokens | bg #000 · panel #141414 con hilo interior rgba(255,255,255,.12) (sin borde externo ni sombras grandes) · hover rgba(255,255,255,.05) · texto #fff / #a6a6a6 / #8a8a8a · en proceso y programado #5EB8FF · estados igual (bad #FF8A90). Sin dorados | Escenario negro |
| Shell | var(--acc) | dorado → --acc = blanco (foco, activo, chips de humo con color-mix blanco). La prop accent pasa a ser «brand» (por defecto ember #ff6200): solo para la luz del edificio en el 6B. Nunca botones | Roles nuevos |
| Todas (estas 3) | Tipografía | DM Serif Display, Plus Jakarta Sans y JetBrains Mono → Inter (Google Fonts con eje opsz 14..32). Los títulos y números en 700 con -0.04em; las etiquetas mono pasan a Inter 600, sin mayúsculas ni tracking | Carteles de cine |
| Shell, Avisos, Vista previa | Botón principal | píldora dorada → rectángulo blanco #fff de radio 20 con texto #000 (compacto de 36 px o menos: radio 8); hover #e6e6e6, presión .97 en 150 ms. Aprobar: misma forma en verde | Blanco para actuar |
| Shell, Avisos, Vista previa | Secundario | fantasma con borde → fondo rgba(255,255,255,.10), sin borde, radio 20; hover .16 | Spec |
| Todas (estas 3) | Foco | anillo del acento → 0 0 0 2px #000, 0 0 0 4px #fff | Spec |
| Shell | Barra del Director | translúcida con desenfoque de 14 px y radio 999 → vidrio flotante: radio 18, padding 10, blur 20, rgba(20,20,20,.6) y las 3 sombras interiores de la referencia. El hilo de luz pasa a cian #00bfff y el borde mientras escribe a cian al 60 % | Barra de vidrio de la referencia |
| Shell | Campana y «Más» | panel con sombra externa → el mismo vidrio | Spec |
| Shell | Logo K&Co | texto dorado → baldosa iluminada de 56 px (radio 14, fondo #0d0d0d, borde degradado de 320°: ember → oxide → transparente → cobalt → cyan, con la misma luz desenfocada detrás) | Lit app tile |
| Shell | Fondo | luz del acento, cintas o grano → #000 liso (bgFx desactivado); sin luces de fondo en las pantallas de trabajo | Spec |
| Bandeja · Te preguntan | Lista | tarjetas en caja → filas silenciosas de 56 px con separador rgba(255,255,255,.06), sin caja; hover .05 con radio 20 | Filas de The Resonance |
| Vista previa | Panel | radio 16 con sombra → panel grande de radio 30 con hilo de .20; textos en minúscula inicial («Para aprobar · 1 de 3», «Lo que hizo tu equipo») | Spec |

**Pendiente para el 6B:** Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio y Chat Agente; Mi edificio (cintas de espectro, marco de vidrio y A7); vacíos con cintas invertidas; portadas lisas; recolor (chispa verde y blanco, barras grises con el pico blanco, Mi cerebro blanco con cian). Las tarjetas M de la Bandeja todavía tienen grano y tinte; se quitan con las portadas en el 6B.

## Video de prueba (demo.mp4)
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Vista previa | Reproductor de reel | portada inventada con temporizador simulado → `<video>` real con demo.mp4: play y pausa, barra de tiempo, silencio y duración real; el gancho se oculta sobre el video | Probar cómo se ve con contenido real |
| Bandeja | Miniaturas de reel (Para aprobar, En camino y Te preguntan) | degradado → fotograma real del video (en el segundo 1,5, solo metadatos, silenciado y sin interacción); carruseles y estáticas siguen con su portada | Saber cuál es cada pieza |
| Calendario | Miniaturas de las tarjetas y del panel | degradado (solo reels con video) → todas las piezas, sin excepción, muestran el fotograma de demo.mp4 (cada una en un segundo distinto); el panel trae el video con los controles nativos (play, volumen, barra y pantalla completa) | Pedido del dueño: saber cuál es cada pieza |
| Por hacer | Miniatura y ventana de referencia | degradado + temporizador simulado → fotograma real y video que se reproduce, con su duración real | Igual |

## Qué contiene este paquete (6A)
La ronda 5 ya salió en su propio export (handoff_creator_os_pc5). Este paquete la incluye completa, más el 6A y los ajustes que pidió el dueño después:
- **Ronda 5** (ya revisada en el pc5): A6 (Bandeja «Para aprobar · Te preguntan · En camino», con los avisos informativos solo en la campana y el tipo 'decidir'), la tarjeta «Te preguntan», la Vista previa (reel y carrusel, Aprobar, Pedir cambios, menú «⋯» y Deshacer) y sus vacíos y textos.
- **Punto de control 6A** (este paquete):
  - «Escenario negro» en el shell, la Bandeja (todas sus pestañas), Avisos y Vista previa: Inter, sin dorado, píldora blanca y foco blanco.
  - La barra del Director de vidrio y la baldosa K&Co.
  - Las filas de «Te preguntan».
- **Ajustes del dueño, sobre comentarios en pantalla** (posteriores al 6A):
  - demo.mp4 como video de prueba: reproductor real en la Vista previa, en la referencia de Por hacer y en el mini editor de Estudio.
  - Miniaturas con fotogramas reales en la Bandeja, Por hacer, el Calendario (todas las piezas), Métricas y Estudio.
  - Controles nativos y «Descargar video» en el panel del Calendario.
  - «Ver guion completo» en Por hacer.
  - En Métricas, la fila abre el post en su red (los enlaces son de ejemplo).
  - Logos de red en el filtro del Calendario.
  - Botón «Abrir editor» en Estudio.
  - Espacios del mini editor.
  - Barra de etapas fija, sin scroll.
- **Mezcla esperada:** Estudio de video, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes y Chat Agente siguen con el sistema de la ronda 5 (DM Serif, Plus Jakarta, JetBrains Mono y dorado). Se unifican completos en la ronda 6B, con fuente, tokens, portadas, Mi edificio y recolor, no solo la letra.

## Punto de control 6B · avance
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell (referencia de Por hacer) y Métricas | `<video>` | preload="auto" → preload="metadata" | Pedido del supervisor (C): el video solo se carga al tocar play |

| Estudio, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes y Chat Agente | Sistema | DM Serif, Plus Jakarta, JetBrains Mono y dorado → Inter (títulos y números en 700, -0.04em), tokens del escenario negro (#000, #141414, hilo interior .12, textos #fff/#a6a6a6/#8a8a8a), píldora blanca de radio 20, secundario .10, foco blanco. Mismo transformador \`_r6b.js\` del 6A | A · 6B, sin mezclas |
| Todas, incluidas las tarjetas M de la Bandeja | Portadas | grano feTurbulence al .12 y tinte del color de la red (radiales al 55 % y 30 %) → sin grano (la capa queda en opacity 0, sin imagen) y radiales neutros blancos de 5,5 % y 3 %. Donde hay fotograma real de demo.mp4, se ve la imagen | Portadas lisas |
| Mi edificio | Escena | radio 16 → marco de vidrio (radio 30, hilo interior .20 + resplandor interior); fondo de noche #050912→#1B2745 → #000; anillo de espectro (conic ember → oxide → cobalt → cyan, en máscara de anillo, blur 6) detrás de la torre; cinta de espectro desenfocada abajo; luz central blanca al 6 % | Escena de la referencia |
| Mi edificio · ux A7 | Cielo por defecto | p.cielo ?? 'dia' → p.cielo ?? 'noche' (también el default del Tweak); cielo y niebla 3D a #000; los pisos se iluminan del color del departamento mezclado con blanco al 55 % | A7 aprobado por el dueño |
| Mi cerebro · recolor | Sinapsis | cometas dorados → cian #00bfff; los dorados que quedaban → blanco | Blanco con cian |
| Métricas · recolor | Barras | el acento ya es blanco: el pico queda en #fff y el resto en gris (blanco al 62 % sobre #141414) | Spec |
| Bandeja · Para aprobar (tarjeta M) | Acciones | Aprobar · Pedir cambios · ⋯ → Aprobar · Pedir cambios · Rechazar (secundario, texto #FF8A90) · ⋯. Rechazar abre una confirmación de una línea «¿Rechazar «título»?» [Sí, rechazar] [No] | R5 · 1 |
| Vista previa | Acciones | Rechazar solo en «⋯» → botón visible igual que en la tarjeta, con la misma confirmación; en «⋯» quedan Archivar y Eliminar | R5 · 1 |
| Métricas | Filas del top 5 y de la lista | window.open al post en instagram.com, tiktok.com o youtube.com → abren la vista previa de Métricas en modo solo mirar, con video, «fecha · tipo · solo mirar» y 3 números al lado (vistas, guardados o favoritos, compartidos) | R5 · 2: sin salir de la app |
| Métricas | Burbuja | — → «¿Cuál fue mi mejor video?» bajo el título; envía esa pregunta al chat del Director (evento co-ask-director → send) | R5 · 2 |
| Shell · 5B | Atajos del Director | solo en Edificio y Mi cerebro → por pantalla: Bandeja «¿Qué me falta aprobar?» · Por hacer «Quiero ideas», «Dame un guion» · Calendario «Arma mi calendario del mes» · Métricas «¿Mi mejor video?», «¿Cuántos seguidores gané?» · Estudio «Edita mi video» · Ganadores «Haz uno parecido al mejor» | 5B |
| Shell · 5B | Avisos de la campana | abrían Bandeja › Avisos (la pestaña ya no existe tras A6) → cada aviso va a su lugar (red desconectada → Mis redes; video → Estudio; idea → Por hacer; números → Métricas; ganador → Ganadores; programado → Calendario; si no aplica, Bandeja), o a \`a.go\` si el aviso lo trae | 5B |
| Shell · 5B | Contadores del encabezado | ya llevaban a la pestaña exacta (Aprobar → Para aprobar; Proceso → En camino) | Verificado, sin cambios |
| Shell · 5B | Aprobar | ya tenía Deshacer en el toast (approveUndo) | Verificado, sin cambios |
| Shell · 5B | Guía de 3 pasos | — → en la primera visita, una tarjeta de vidrio sobre la barra del Director: «Háblale al Director aquí abajo · Aprueba lo que te mandan en la Bandeja · Mira cómo te va en Métricas» [Entendido]. Se guarda en localStorage (co-guia-v1); no sale en los lienzos (prop screen) | 5B · textos propuestos |
| Shell · 5B | Esc | solo en la vista previa y la referencia → Esc global cierra, en orden: guía, chat del agente, tarjeta del agente, campana o Más, nota y chat del Director | 5B |

**Propuestas:**
- Que Métricas abra la MISMA \`Vista previa.dc.html\` en lugar de su vista solo mirar propia. Hoy es una vista local con el mismo lenguaje, porque la Vista previa vive en el shell y depende de la lista de aprobar.
- Los textos de los atajos y de la guía son propuestos y los aprueba el equipo.

## 6B · correcciones
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Shell | Guía de primera visita | nunca aparecía (`!props.screen` siempre era falso) → prop propia `guia` (true por defecto; los lienzos pasan guia="no"). Son 3 pasos en una tarjeta de vidrio con «Paso n de 3»: «Este es tu edificio: tu equipo trabajando» (anillo de luz cian en el marco del 3D), «Aquí le pides todo a tu Director» (outline cian en la barra) y «Aquí apruebas lo que está listo» (outline cian en el botón Bandeja del menú). Botones [Saltar] y [Siguiente]/[Listo]; Esc también la termina. Al terminar o saltar se guarda co-guia-v1 en localStorage; mientras dura, la app abre en Mi edificio | Corrección 1 |
| Mi edificio | Anillo | conic-gradient circular de 760 px detrás de la torre → quitado. La cinta inferior desenfocada se reemplaza por 2 pliegues curvos: cobalto con borde cian a la izquierda y brasa (o el color de la marca, prop accent) a la derecha. El marco de vidrio se queda | Corrección 2 |
| Shell | Atajos | Calendario: + «¿Qué sale hoy?» (se queda «Arma mi calendario del mes») · Mi cerebro: sin atajos (se quitó «No digas «partner»») · Métricas: solo «¿Cuántos seguidores gané?» | Corrección 3 |
| Todas | Carga | miniaturas como `<video src="demo.mp4#t=N">` (unos 4 MB al abrir) → `<img loading="lazy">` con `posters/demo-1_5.jpg` y `posters/demo-{1,6,11,16,21,26}.jpg` (270×480, unos 15–24 KB cada una, sacadas del mismo demo.mp4, en los mismos segundos). Solo quedan `<video>` en la Vista previa, la vista solo mirar de Métricas, el panel del Calendario, la referencia de Por hacer y el mini editor de Estudio, con preload="none" y poster = su imagen. Se cargan al tocar play | Corrección 4 |
| Lienzos | * Lienzo.dc.html | estilos de rondas anteriores → marcados «[Obsoleto]» en el título, con una franja «Obsoleto · lienzo de rondas anteriores»; la fuente de verdad es Creator OS v2.dc.html | Corrección 5 |
| Mi cerebro | Monospace | ui-monospace/Menlo → Inter 600 12px #8a8a8a | 6a |
| Shell (5), Mi cerebro (10), Chat Agente (1), Mis redes (1) | Etiquetas en MAYÚSCULAS con tracking | uppercase con .08/.1em → tal como está en el texto, Inter 600 12px, tracking normal y #8a8a8a | 6b |
| Ganadores (3), Estudio (1), Shell (1) | Peso 800 | → 700 | 6c |
| Estudio, Mi cerebro | Números de 40 px | → letter-spacing -.05em | 6d |
| Shell, Ganadores, Estudio | Etiquetas de estado | fondo del color al 14 % y texto de color → píldora de humo rgba(255,255,255,.10), punto de 6 px del color y texto blanco 12/600 | 6e |
| Vista previa | Fuente | sin link propio → el mismo `<link>` de Inter que el resto | 6f |

**Notas:**
- **Posters:** no venían en el proyecto, así que los saqué del mismo `demo.mp4` (fotogramas en 1,5 / 1 / 6 / 11 / 16 / 21 / 26 s). Están en `archivos/posters/`; si el supervisor tiene los suyos, se reemplazan con el mismo nombre.
- **Referencia de Por hacer:** usaba los segundos 1–11; ahora rota entre los 6 posters disponibles.

## Cambios del dueño después del 6B
Pedidos por el dueño del producto sobre la app ya aprobada en el 6B. Ya estaban en los archivos; aquí quedan anotados.
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi edificio · ux | Hora del día | cielo «día/noche» solo por Tweak, noche por defecto (A7) → selector «Mañana · Tarde · Noche» arriba a la derecha del 3D (radiogroup de vidrio, 36 px). Mañana: azul claro · Tarde: azul oscuro · Noche: azul marino; el 3D lo recibe en applySky con la opción `sky`. **Por defecto: Mañana** (prop cielo = 'manana'; 'dia' se lee como 'manana') | Pedido del dueño. **Reemplaza A7** (noche por defecto): avisar al supervisor |
| Mis redes | Tarjetas | Instagram, TikTok y YouTube → + Facebook (conectada, 6.240 seguidores, la misma cifra que Métricas). Logos SVG reales (Simple Icons, CC0) en las 4 tarjetas; la etiqueta de estado pasa a una línea propia debajo del nombre | Pedido del dueño |
| Métricas, Ganadores, Calendario | Filtro por red | sin Facebook → con Facebook (Métricas con sus datos propios). `__coNets` incluye `facebook: 'ok'` | Pedido del dueño |
| Ganadores | Pestañas de red | solo texto → logo de la red en una baldosa de 26 px + nombre | Pedido del dueño |
| Ganadores | Reels | portada inventada → miniatura (poster) con botón de play de 44 px | Pedido del dueño |
| Ganadores | Portada | abría el detalle → abre la publicación en su red (enlaces de ejemplo); «Ver detalles» despliega los números | Pedido del dueño |
| Bandeja · Te preguntan | Miniatura | solo si la pregunta traía pieza → siempre. Pieza por aprobar: abre la vista previa; ya publicada: abre Instagram (↗) | Pedido del dueño |
| Bandeja · En camino | Portada | solo para mirar → abre Estudio de video en el editor del video que se está editando (v2) | Pedido del dueño |

### Revisión a 1440 y 1280 (después de los cambios del dueño)
Medido en el navegador a 1440 y a 1280 px: desbordes horizontales, textos cortados y anillos de foco recortados por un contenedor con overflow. También se revisó en el código que todos los botones nuevos tengan `:focus-visible`.
- **Sin problemas:** el selector Mañana · Tarde · Noche cabe (a 1280 ocupa 939–1228 dentro del marco); las pestañas de red de Ganadores con Facebook caben sin scroll a 1280 (550 de 550 px); los filtros de Métricas y Calendario con Facebook; Bandeja › Para aprobar, Te preguntan y En camino. Ninguna pantalla tiene scroll horizontal.
- **Foco:** todos los botones nuevos (selector de hora, tarjeta de Facebook, pestañas de red, portada y «Ver detalles» de Ganadores, miniatura de Te preguntan, portada de En camino) llevan el anillo 0 0 0 2px #000, 0 0 0 4px #fff.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Ícono «sync» de «Actualizado…» en las 4 tarjetas | se aplastaba a 17 px (1440) y 12 px (1280) porque el texto lo empujaba → `flex:none` en el ícono y `min-width:0` en la fila | Con 4 tarjetas, el ícono quedaba deformado |
| Ganadores | Etiqueta «Replicar…» | fondo inválido (`rgba(255,255,255,.10) 14%, transparent)`, resto del cambio 6e), así que la píldora no tenía fondo → `rgba(255,255,255,.10)`; el texto interno con `flex:1 1 auto` para que la elipsis funcione | La píldora de estado del sistema no se veía |
| Métricas | Filas «Ver video» (top 5 y lista) | anillo externo de 4 px, recortado a los lados por el panel → anillo interior `inset 0 0 0 2px #fff` (el mismo de las filas del shell) | El foco con teclado no se veía completo |

## Comentario del dueño · Bandeja › En camino › Listo
**EXCEPCIÓN de lógica (pedida por el dueño):** se agrega onClick a la miniatura y un modo «solo mirar» en la Vista previa.
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Bandeja · En camino · Listo | Miniatura (72×96) | los carruseles mostraban solo el ícono view_carousel y no se podía tocar → botón con la miniatura del contenido: los reels con el poster y un play de 28 px; los carruseles con la portada (el título en 12/700 y 3 puntitos de lámina). Hover con brillo, presión .97 y foco blanco | «Debe verse la miniatura del contenido» |
| Bandeja · En camino · Listo | Toque en la miniatura | nada → abre la Vista previa de esa pieza | Pedido del dueño |
| Vista previa | Modo solo mirar (`ver` en data) | siempre con Aprobar, Pedir cambios, Rechazar y ⋯ → en las piezas de Listo, sin barra de acciones. El encabezado dice «Listo · 1 de 2», debajo «Carrusel · sale jue · 7:00 pm en Instagram»; las flechas recorren solo Listo. «Lo que hizo tu equipo» se oculta si no hay pasos | Ya está aprobada: solo se mira |
| Shell · lógica | onPv | solo buscaba en Para aprobar → busca en Para aprobar o en Listo. En Listo solo atiende cerrar, anterior y siguiente | El teclado no puede aprobar algo ya aprobado |

## Comentario del dueño · Calendario › panel del día
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Calendario · panel del día | Piezas del día | filas de 40×71 px con el ícono Material de la red, la miniatura sin position:relative (el poster se salía y tapaba la fila) y la etiqueta de estado en color → cuadrícula de 2 columnas con tarjetas de vista previa 9:16: poster del video, play de 44 px, etiqueta de estado del sistema (punto de 6 px + texto blanco) arriba a la izquierda, logo SVG de la red arriba a la derecha, hora y tipo sobre el velo y el título debajo (2 líneas). Hover 1.02 con el reflejo de la ronda 4, foco blanco. Al tocarla se abre el detalle con el video, como antes | «Esto está muy feo; debe tener una vista previa del video» |

## Comentario del dueño · Métricas › tarjetas por red
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Métricas · Instagram | 2.ª tarjeta | «Seguidores Facebook 6.240 · −162» dentro de Instagram → «Alcance · 30 días 64.800 · Personas distintas que te vieron». Cambio de datos pedido por el dueño | Cada red muestra solo sus números |
| Métricas · Facebook | 1.ª tarjeta | «Seguidores» → «Seguidores Facebook», igual que «Seguidores Instagram» y «Seguidores TikTok» | Mismo patrón en todas las redes |

## 6C · correcciones
Supervisor: 6C aprobado con cambios + complemento. Cambios de lógica solo donde el supervisor los autorizó (punto 5) y en los datos de etiquetas (puntos 6 y 7).
| # | Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|---|
| 1 | Mis redes | «Todavía no está conectada» | salía en las 4 tarjetas: un `</div>` de más después del ícono person la sacaba de `<sc-if c.noAccount>` → se quitó ese cierre; ahora sale solo en YouTube | Textos que se contradecían |
| 2 | Mis redes | Nombre de la red | `flex:1; min-width:0` con elipsis («YouT…» a 1280) → `flex:1 0 auto`, sin elipsis. La fila ya envuelve; la etiqueta de estado sigue en su propia línea | El nombre de la red nunca se corta |
| 3 | Mis redes | «Volver a entrar» | botón ámbar #F5A524 de radio 999 → botón principal blanco #fff, texto #000, radio 20. «Conectar» como secundario (cuando hay una red por reconectar): de transparente con borde #2E3647 a rgba(255,255,255,.10) sin borde. El aviso «Tu sesión se cerró…» sigue en ámbar | Screen Movie: el blanco es la acción; el ámbar solo marca el estado |
| 4 | Mi edificio | Selector Mañana · Tarde · Noche | arriba a la derecha (right:16px), tapado por el aviso de entrada entre 2,5 y 7 s → arriba a la izquierda (left:16px; top:16px). Medido con elementFromPoint: los 3 botones reciben el clic a 1440 y a 1280 con el aviso en pantalla | El clic no funcionaba |
| 5 | Bandeja · En camino | Portada → Estudio | siempre abría v2 → busca el video por título (mapa `ED_BY_TITLE` en el shell, con los 5 videos de Estudio). «Caso real: la sonrisa de Ana» → v3; si no hay video («¿Duele el blanqueamiento?»), `edOpen: null` y abre la lista «Tus videos». Probado con los dos casos | Abría otro video |
| 6 | Ganadores | Mayúsculas escritas | MEDIDAS, GANADORES, NO PEGARON, TODAS, y la métrica ME GUSTA / VISTAS / REACCIONES → Medidas, Ganadores, No pegaron, Todas · me gusta, vistas, reacciones («Reel · me gusta») | Minúscula inicial |
| 6 | Estudio | Mayúsculas escritas | VIDEO 0n (3 lugares y el toast), LÍNEA DE TIEMPO, EN VIVO, EDITANDO, y además LISTO PARA REVISAR / APROBADO → Video 0n, Línea de tiempo, En vivo, Editando, Listo para revisar, Aprobado | Igual |
| 6 | Avisos | Mayúsculas escritas | LO QUE HIZO TU EQUIPO → Qué hizo tu equipo | Igual (texto del supervisor) |
| 6 | Chat Agente | Mayúsculas escritas | SU LISTA DE TAREAS → Lista de tareas; además CHAT CON NOMBRE (upperName) → Chat con Nombre | Igual |
| 6 | Calendario | Mayúsculas escritas | LUN…DOM (toUpperCase en la cabecera de semana y de mes) → Lun…Dom; además RED / FECHA / HORA del panel → Red / Fecha / Hora | Igual |
| 7 | Calendario | Etiquetas de estado (tarjeta de la semana, lista de la semana y panel de la pieza) | fondo del color al 14 % y texto de color (el panel además con ícono, 14/700) → píldora rgba(255,255,255,.10), punto de 6 px del color y texto blanco 12/600 | Estados del sistema |
| 7 | Mis redes | «Conectada», «Vuelve a entrar», «Sin conectar» | fondo de color + ícono + texto de color 14/700 → píldora de humo + punto de 6 px + texto blanco 12/600 | Igual |
| 7 | Estudio · editor | «Editando» y «Listo para revisar» / «Aprobado» | ámbar / verde sobre su color al 14 % → píldora de humo con el punto ámbar / verde y el texto blanco | Igual |
| 8 | Shell | tsType de la prop cielo | 'dia'\|'noche' → 'manana'\|'tarde'\|'noche' | Coincide con las opciones |
| 8 | Mi cerebro | «85 %» (44 px) | letter-spacing -.04em → -.05em | Regla de los 40 px o más |
| 8 | Métricas · Instagram | «Seguidores Facebook −162» | **No se cambió a +285:** el dueño pidió antes quitar esa tarjeta de Instagram (cada red muestra solo sus números; ver «Comentario del dueño · Métricas»). Hoy esa tarjeta es «Alcance · 30 días». La pestaña Facebook muestra su neto +285 | Decisión del dueño, posterior |

**Verificación (1440 y 1280):**
- Sin scroll horizontal en Mi edificio, Mis redes, Ganadores, Calendario, Bandeja y Estudio (scrollWidth = ancho). Lo único que sale del borde son la cinta decorativa de Mi edificio (recortada por su sección) y el texto de «Replicar…» en Ganadores (recortado con elipsis); ninguno genera scroll.
- Ningún nombre de red se corta: Instagram, TikTok, YouTube y Facebook miden 148/148 px a 1280.
- «Todavía no está conectada» aparece 1 vez (YouTube).
- Foco: los botones tocados conservan `0 0 0 2px #000, 0 0 0 4px #fff`. «Reducir movimiento» no cambia: las píldoras nuevas usan el mismo `pulse` que ya respetaba la consulta.

**Encontrado y no tocado (fuera de la lista; para decidir):**
- Contadores con texto de color en Bandeja › En camino (cabecera de «En proceso» y «Listo») y en Bandeja › Te preguntan, la etiqueta del tipo en Avisos (`askLabel`) y 2 etiquetas en Mi cerebro. Son números y etiquetas, no estados de pieza; se dejan hasta que el supervisor diga.

## Después del 6C · pendientes (el dueño delegó la decisión)
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Ganadores | Toque en la portada | window.open a una publicación inventada (instagram.com/p/…, tiktok.com/@dralaura.demo…, YouTube Shorts, facebook.com/dralaura.demo…) → toast «En tu plataforma esto abre tu publicación» con el ícono open_in_new, sin salir de la app. El toast pasa a tener su propio ícono (toastIcon; «Replicar» sigue con repeat) y su círculo a humo blanco. aria-label: «Ver la publicación en {red}: …» | Recomendación (a) del supervisor: un enlace de ejemplo puede dar error o abrir la cuenta de otra persona |
| Bandeja · Te preguntan | Miniatura de una pieza ya publicada | window.open a instagram.com/p/… → el mismo toast del shell | Igual |
| Métricas | Filas | ya abrían la vista solo mirar, sin salir de la app | Sin cambios |
| Bandeja · columnas | Contadores de Por aprobar, En proceso y Listo | fondo del color al 14 % + número de color → píldora de humo + punto del color + número blanco 12/600 | Mismo patrón que las etiquetas de estado |
| Bandeja · Listo | «Jue · 7:00 pm» | ícono schedule + texto verde sobre verde al 14 % → píldora de humo + punto verde + texto blanco | Igual |
| Por hacer | «Enviado al Director» | ícono send + texto verde → píldora de humo + punto verde | Igual |
| Avisos | Etiqueta de pregunta (askLabel) | ámbar sobre ámbar al 14 % → píldora de humo + punto ámbar | Igual |

**Se dejan a propósito:**
- **Mi cerebro:** «Aprendió N cosas de ti» y las palabras que no se dicen (fichas rojas). No son estados, son contenido con su propio color de significado.
- **404 de `poster="{{ refV.poster }}"`:** pasa con cualquier atributo de URL con `{{ }}` (también en los `<img src>` de las miniaturas). El navegador lee la plantilla antes de que el runtime la interprete. No se arregla con estilos; en la plataforma real no existe.
- **Sin hacer** (necesitan lógica nueva o decisión del equipo): círculo con play al pasar el mouse, tooltip propio en la gráfica, barra de Estudio con scaleX y versión celular.

## Comentario del dueño · Mis redes › botones
| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Tarjetas | flex en columna con un espaciador; el aviso ámbar de Instagram y los textos de distinto largo dejaban los botones y las cajas de datos a alturas distintas → la tarjeta usa `grid-template-rows: subgrid` (span 4) sobre la cuadrícula: encabezado, cuenta, datos y pie quedan en la misma fila en todas las tarjetas. El pie (aviso ámbar + botón, o «Actualizado…» + Desconectar) se alinea abajo | «Que queden todos alineados» |
| Mis redes | Botones | «Volver a entrar» / «Conectar»: 52 px, 16 px y ícono de 24 → 44 px de ancho completo, 14/700 y ícono de 20 (radio 20). Fila de las conectadas: 52 → 44 px; «Desconectar» 44 → 36 px | «Los botones están muy grandes» |

## A15 · texto del aviso

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Ganadores · Bandeja › Te preguntan | Aviso al tocar la portada (`onSocial`) y la miniatura de la pieza publicada (`decidir … onPreview`) | «En tu plataforma esto abre tu publicación» → «En tu plataforma, esto abre tu publicación en <red>» (Ganadores: `NETS[cur].name`; Te preguntan: «Instagram») | Texto aprobado en A15 (con coma y con el nombre de la red) |

**Verificación:** 0 apariciones de «En tu plataforma esto abre» en `archivos/*.dc.html`. Con Playwright a 1440×900 y 1280×800: texto exacto en Ganadores (Instagram, TikTok, Facebook) y en Te preguntan (clic y Tab + Enter); 0 páginas nuevas; `scrollWidth === innerWidth` en las 2 pantallas; 0 errores de página.

## Mis redes · lo que faltaba de P1 (A16)

Solo `archivos/Mis redes.dc.html`. Textos aprobados por el dueño (02-12-2026), usados tal cual.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Línea «qué hace tu equipo» | no existía → debajo del nombre de cada red, Inter 500 de 14 px, `#a6a6a6`: conectada «Publicamos y medimos» (YouTube: «Publicamos tus Shorts y medimos»); en pausa «En pausa hasta que vuelvas a entrar»; sin conectar «Conéctala y empezamos a publicar» (`role` en `card()`) | P1: decir qué hace el equipo con cada red |
| Mis redes | «Volver a entrar» (red en pausa) | abría el flujo de 3 pasos → reconecta con un toque: el botón queda deshabilitado, dice «Reconectando…» con spinner (`rd-spin`, solo `transform`; con «reducir movimiento» no gira) 1,2 s, y la red pasa a Conectada con «Actualizado ahora mismo» y `rd-pop`; se publica en `__coNets`. El aviso ámbar «Tu sesión se cerró…» hace lo mismo y se oculta mientras reconecta. El foco queda en «Desconectar» de esa tarjeta. El flujo de 3 pasos queda solo para «Conectar» | P1: reconectar con un toque |
| Mis redes | «Desconectar» | quitaba la red al instante → confirmación dentro de la tarjeta (no modal): «¿Desconectar <red>? Dejamos de publicar y medir.» con [Desconectar] (texto `#FF8A90`, borde `rgba(242,84,91,.45)`) y [Cancelar]. Al abrirse el foco va a Cancelar; Esc la cierra y devuelve el foco a «Desconectar». Solo [Desconectar] pasa la red a sin conectar y el foco va a su «Conectar». Las 4 tarjetas siguen alineadas (subgrid) | Evitar desconectar por error |
| Mis redes | Vacío | no existía → con las 4 redes sin conectar sale arriba de la cuadrícula un panel `#141414` con hilo interior: «Todavía no conectas ninguna red» (Inter 700, 20 px) y «Conecta una y tu equipo empieza a trabajar» (`#a6a6a6`). Prop `frame` nueva opción `vacio` | P1: vacío claro |
| Mis redes | Error al conectar | no existía → paso de error en el modal: «No pudimos conectar <red>» y «Revisa tu usuario y contraseña e intenta otra vez», con [Reintentar] (blanco; vuelve al paso 1) y [Cerrar]. Sin las 3 barras de progreso. En la demo nunca falla: se ve con `frame = error` (opción nueva) | P1: error claro |

**Lógica añadida (A16):** `state.rec` y `state.conf`; métodos `reconnect`, `askOff`, `cancelOff`, `doOff`, `focusSel`; listener de Esc; `data-main` / `data-off` / `data-cancel` / `disabled` / `aria-busy` en los botones; `<sc-if>` nuevos para el panel vacío, la confirmación, el paso de error y las barras. Nada de `window.open`. `support.js` sin tocar.

**Verificación** (Playwright, 1440×900 y 1280×900): `scrollWidth === innerWidth` en live, `vacio`, `error`, `estados` y `flujo`; las 4 tarjetas con el mismo `top` y la misma altura (también con la confirmación abierta); línea de rol de 19 px (una línea) en las 4 tarjetas a 1440 y 1280; teclado: Enter en «Volver a entrar» → «Reconectando…» (deshabilitado) → Conectada con foco en «Desconectar» → Enter abre la confirmación con foco en Cancelar → Esc la cierra y el foco vuelve a «Desconectar» → Desconectar la deja sin conectar y el foco pasa a «Conectar»; con las 4 sin conectar sale el panel vacío; «Conectar» sigue abriendo el flujo de 3 pasos; con «reducir movimiento» el spinner dura 0,12 s y una sola vuelta (no gira). Errores de consola: solo los 2 que ya tenía el archivo antes de A16 al abrirlo suelto (el `d="{{ … }}"` del marcador del logo y `componentDidUpdate` sin `prevState`); ninguno nuevo.

## Mis redes · texto repetido y aviso a otras pantallas (A17)

Solo `archivos/Mis redes.dc.html`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Tarjeta de una red sin conectar | junto al avatar vacío (ícono `person`) decía «Todavía no está conectada», repetido con la píldora «Sin conectar» y la línea «Conéctala y empezamos a publicar» → se quita ese texto; el avatar vacío se queda y no cambia ningún otro texto | Pedido del dueño: texto repetido |
| Mis redes · Métricas · Ganadores | `componentDidUpdate` (lógica) | `componentDidUpdate(pp, ps) { if (ps.nets !== this.state.nets) … }`: `support.js` solo pasa `prevProps`, así que `ps` llegaba indefinido, `publish()` nunca corría y `window.__coNets` no cambiaba → `componentDidUpdate() { if (this.state.nets !== this._pubNets) { this._pubNets = this.state.nets; this.publish(); } }`. `publish()` no cambia (solo en el frame live) | Bug previo: Métricas y Ganadores no se enteraban al conectar, reconectar o desconectar una red |

**Verificación dentro de la app** (`Creator OS v2.dc.html`, Playwright, guía saltada con `co-guia-v1 = '1'`, 1440 y 1280): estado inicial `{instagram:'warn', tiktok:'ok', youtube:'off', facebook:'ok'}` y Métricas muestra el aviso ámbar «Tu sesión de Instagram se cerró…» (1). Mis redes → «Volver a entrar» en Instagram → a los 1,6 s `__coNets.instagram === 'ok'`. Desconectar TikTok → confirmar → `__coNets.tiktok === 'off'`. Después Métricas ya no muestra el aviso de Instagram (0) y sí «Conectar TikTok» (1); Ganadores también muestra «Conectar TikTok» (1). «Todavía no está conectada»: 0 apariciones. Tarjetas alineadas (mismo `top` y alto: 416 px a 1440, 435 px a 1280). Sin desbordes en Mis redes, Métricas ni Ganadores; 0 errores de consola.

## Mi cerebro · cerebro de partículas (A18)

Referencia del dueño: `direccion/REF-CEREBRO-LOWPOLY.png`. Archivos: `archivos/Mi cerebro.dc.html` y `archivos/cerebro3d.js` (nuevo). Sin textos nuevos.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Fondo del cerebro | solo el dibujo SVG (contorno, pliegues) → una malla low-poly de triángulos de línea fina con un punto en cada vértice, detrás de las 6 zonas. 255 vértices y 689 aristas; la silueta sale del mismo contorno del SVG (hemisferio, cerebelo y tronco) y se triangula con Delaunay (Bowyer-Watson dentro de `cerebro3d.js`, sin librerías). Cada vértice lleva una z suave (más alta al centro). Color: cobalto `#2f6bff` arriba/atrás → cian `#5EB8FF` abajo/adelante; fondo transparente | Pedido del dueño (referencia low-poly), sin Higgsfield |
| Mi cerebro | Movimiento | `cb-beat` en el contorno → vértices que flotan ±2 % (ciclo de 6 a 8 s por vértice), vaivén de ±6° (16 s) y 2 o 3 chispas a la vez que saltan de vértice en vértice (4 a 6 saltos, 2 a 3 s), con la arista y el vértice de llegada brillando un instante. La brasa (`#ff6200`, o el `accent` si no es blanco) solo en las chispas | DISENO-V2 §7: movimiento con sentido, calmado |
| Mi cerebro | Zona al pasar el mouse o seleccionar | solo el nodo HTML → además se ilumina la malla cerca del anclaje de esa zona (`select(k)`; anclajes en `ZONES`, mismas coordenadas que los nodos HTML) | Que el fondo responda a la zona |
| Mi cerebro | «Aprendí» | chispa HTML + aviso → igual, y además `pulse('aprendi')` lanza 10 chispas brasa por las aristas, del centro a «Lo que aprendí» (cada una por un camino algo distinto), a la vez que la animación de hoy (`learn()`) | Conectar el 3D con la animación existente |
| Mi cerebro | Dibujo SVG | visible al 100 % → baja a opacidad .2 (400 ms) cuando el 3D está listo; queda como respaldo. Se mantienen la guía de progreso, las sinapsis punteadas y los nodos | Respaldo si falla WebGL o el import |

**Lógica añadida (A18):** `brainRef`, `sync3d()` (monta tras pintar, ~60 ms; destruye al salir), `componentDidUpdate` que pasa `select`/`setAccent`, `state.ready3d`, `pulse` dentro de `learn()`, `<sc-if>` con el contenedor del canvas y `style` de opacidad en el grupo del SVG. Frames `live`, `reposo`, `hover`, `abierto`, `aprendi`, `vacio` y `capas` sin cambios (en `capas` no se monta el 3D).

**Calidad:** `import('https://cdn.jsdelivr.net/npm/three@0.160.0/+esm')`; `setPixelRatio(min(dpr, 1.5))`; el bucle se pausa con la pestaña oculta y fuera de pantalla; con «reducir movimiento» pinta un cuadro quieto sin bucle; el canvas no recibe clics (`pointer-events:none`); `destroy()` libera geometrías, materiales, texturas y renderer. Si falla el import o WebGL, queda el SVG (se avisa con `console.warn`).

**Verificación** (Playwright con WebGL por software, 1440 y 1280): el 3D se ve detrás; las 6 zonas abren su panel con clic y con Tab + Enter; «Aprendí» (evento `co-learn`) dispara la ráfaga, el aviso y el contador; con «reducir movimiento» dos capturas separadas 1,5 s son idénticas; con el import bloqueado queda el SVG al 100 %, 0 canvas y las zonas siguen tocables; al salir y volver 3 veces hay siempre 1 solo canvas (0 fuera de la pantalla); sin desbordes; 0 errores de consola. **Carga:** el import de three + el montaje tardan 130 a 200 ms con la caché de three caliente (≈ 0,7 s en frío, en la prueba suelta); el canvas se ve unos 2,5 s después de tocar «Mi cerebro» en la app (incluye las esperas de la prueba). El navegador de pruebas no pinta el canvas WebGL en las capturas de página completa; se revisó con capturas del elemento.

### Mi cerebro · más grande, en 3D y con zoom (pedido del dueño, 02-12-2026)

El dueño pidió por mensaje directo: «que se vea un poco más grande, que se vea 3D, que pueda hacer zoom y moverse». Choca con el punto 6 de A18 (canvas sin clics); se hace por ser decisión suya. Archivos: `archivos/cerebro3d.js` y `archivos/Mi cerebro.dc.html`. Sin textos nuevos.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Tamaño | la malla ocupaba ~75 % de la caja → cámara más cerca (≈ 19 % más grande; llena el aro de progreso) | «Un poco más grande» |
| Mi cerebro | Volumen | una sola superficie plana con z suave → cáscara: la superficie se copia en espejo (z negativa) y se une por el contorno (≈ 420 vértices y ≈ 1.100 aristas); relieve más alto (z ≈ .3); niebla negra que apaga la capa de atrás; la vista inicial es de 3/4 (cámara un poco a la izquierda y arriba) | «Que se vea 3D» |
| Mi cerebro | Mover y zoom | canvas sin eventos → `OrbitControls` (jsDelivr, three 0.160.0): arrastrar gira (±49° a los lados, ±52° arriba y abajo), rueda hace zoom (distancia 1,5 a 5), clic derecho o Mayús + arrastrar mueve, doble clic vuelve a la vista inicial; con amortiguación (sin ella con «reducir movimiento»). El SVG pasa a `pointer-events:none` para que los gestos lleguen al canvas | «Hacer zoom y moverse» |
| Mi cerebro | Zonas tocables | nodos HTML en posiciones fijas → siguen al cerebro: cada frame se proyecta el anclaje 3D de la zona a la pantalla y se mueve el nodo (`data-zone`, `data-l`, `data-t`); la chispa HTML de «Aprendí» termina en el nodo ya movido. Clic y teclado iguales | Que las zonas acompañen al cerebro |
| Mi cerebro | Dibujo SVG | al 20 % con 3D listo → al 0 %, junto con las sinapsis punteadas y los círculos de nodos del SVG (con el cerebro girando se desalinean); el SVG completo sigue como respaldo si falla el 3D | Evitar nodos y contornos fantasma |

**Verificación** (Playwright con WebGL por software, 1440 y 1280): arrastrar mueve los nodos con el cerebro; la rueda acerca; el clic en una zona sigue abriendo su panel (también con Tab + Enter); el doble clic regresa los nodos a su sitio inicial; «Aprendí» dispara la ráfaga, el aviso y el contador; salir y volver 3 veces deja 1 solo canvas; con «reducir movimiento» el cuadro inicial queda quieto; con el import bloqueado queda el SVG al 100 % y las zonas tocables; sin desbordes; 0 errores de consola. Límite: con el cerebro muy girado algunos nodos se acercan entre sí; por eso el giro lateral se limitó a ±49°. Sin probar en celular ni con GPU real.

### Mi cerebro · sin aro blanco, giro de 360°, más 3D y zoom sin dispersión (pedido del dueño, 02-12-2026)

Pedido directo del dueño: «quita el círculo blanco y que pueda girar 360; el cerebro debe quedar mejor en 3D; que al hacer zoom los iconos no se dispersen tanto». Archivos: `archivos/cerebro3d.js` y `archivos/Mi cerebro.dc.html`. Sin textos nuevos.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Aro blanco de progreso | círculo de 6 px alrededor del cerebro → quitado de la pantalla viva (`full.ring = false`). «85 % completo» arriba se queda; el aro sigue solo en el panel «Todas juntas» del frame `capas` | «Quita el círculo blanco» |
| Mi cerebro | Giro | ±49° a los lados y ±52° arriba/abajo → giro libre de 360° en los dos ejes (sin límites de acimut ni de polo) | «Que pueda girar 360» |
| Mi cerebro | Volumen | cáscara de líneas y puntos → además caras translúcidas con luz y sombra plana (`MeshLambertMaterial`, `flatShading`, opacidad .34, una luz direccional y una ambiental) y más grosor (z ≈ .46). Al girar cambia el sombreado de cada cara | «Debe quedar mejor en 3D» |
| Mi cerebro | Iconos de zonas al hacer zoom | seguían la proyección y se separaban al acercar → su distancia al centro del cerebro se multiplica por `(distancia / 3,04)^0.9` (máximo 1): con el zoom al máximo la separación queda casi igual a la inicial (p. ej. Identidad 28 → 24 % de la caja, Kit visual 89 → 92 %) | «Que los iconos no se dispersen tanto» |
| Mi cerebro | Iconos por detrás | (nuevo) cuando la zona queda en la cara de atrás del cerebro, su icono baja a 35 % de opacidad; sigue tocable | Con 360° una zona puede quedar detrás |

**Verificación** (Playwright con WebGL por software, 1440 y 1280): `svg circle[r="285"]` = 0 en la pantalla viva; 8 gestos seguidos de arrastre completan más de 2 vueltas y los iconos se atenúan solo en el tramo de atrás; con el zoom al máximo las posiciones de los iconos quedan a ≤ 4 puntos de % de las iniciales; clic y Tab + Enter en las zonas, «Aprendí», salir y volver 3 veces (1 solo canvas), «reducir movimiento», respaldo con el import bloqueado, sin desbordes y 0 errores de consola.

## Mi cerebro · zonas en su región, núcleo y estados en palabras (A19)

Brief: `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`. Archivos: `archivos/Mi cerebro.dc.html` y `archivos/cerebro3d.js`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Ubicación de las zonas | anillo de zonas alrededor del centro → cada zona en su región (el cerebro mira a la izquierda): Identidad en la frente (izquierda), Contenido arriba, Voz abajo al centro (temporal), Kit visual atrás (derecha), Video en el cerebelo (abajo a la derecha). `x`/`y` de `NODES` y `ZONES` de `cerebro3d.js` cambiados a la vez | A19 punto 1 |
| Mi cerebro | Zonas como vértices | círculos blancos de 64 px con aro de color → círculo de vidrio de 44 px (`rgba(255,255,255,.08)` con hilo interior), ícono de 20 px blanco y etiqueta siempre visible (nombre + estado). Su anclaje 3D se ajusta al vértice más cercano de la malla; con mouse encima o seleccionada: anillo blanco de 2 px y `select(k)` en el 3D | A19 punto 2 |
| Mi cerebro | «Lo que aprendí» | una zona más → núcleo en el centro: 56 px, ícono `auto_awesome` verde, pulso de escala 1 → 1,06 cada 2,4 s (`cb-core`, solo `transform`; con «reducir movimiento», quieto). Su anclaje queda dentro del volumen (z = 0) y su icono no se atenúa al girar. Las chispas de la ráfaga salen del centro hacia la zona de la regla, cuando llega la chispa HTML al núcleo (a los 1,1 s) | A19 punto 3 |
| Mi cerebro | Ícono de Identidad | `ads_click` → `fingerprint` | A19 punto 4 |
| Mi cerebro | Estado de cada zona | «2/2», «3/4» → píldora «Completo» (punto verde `#3DD9A8`), «Falta 1 cosa» o «Faltan N cosas» (punto ámbar `#F5A524`). Con el panel angosto, la etiqueta muestra solo el estado hasta que hay mouse o selección. El «85 % completo» se queda | A19 punto 5 |
| Mi cerebro | Chip «Aprendió N cosas de ti» | `<span>` sin acción → `<button>` de 44 px con foco visible que abre el panel del núcleo | A19 punto 6 |
| Mi cerebro | Panel de zona | sin reglas ni salida al chat → «Lo que me enseñaste» (reglas de esa zona), «Completar con el Director» (solo si falta algo) y «Cambiar esto» (siempre), abajo del panel. Abren el chat del Director con el texto escrito y sin enviar, con el evento `co-focus-chat` que ya usa «Contárselo al Director» | A19 punto 7 |

**Textos con variante gramatical (para que el dueño los revise):** «Faltan N cosas» (plural de «Falta 1 cosa»). Textos prellenados en el chat, uno por zona: «Quiero cambiar mi voz: » (aprobado) y los mismos con «mi identidad», «mi contenido», «mi kit visual» y «mi video»; «Te paso lo que falta de mi kit visual: » (aprobado) y los mismos con «mi identidad», «mi contenido», «mi voz» y «mi video».

**Datos de ejemplo (para que el dueño los revise):** las 4 reglas de ejemplo llevan zona: «Nada de música con letra» → video; «Mostrar el consultorio real, no fotos de banco» → contenido; «Decir «tu sonrisa», no «tus dientes»» → voz; «Subtítulos siempre abajo» → video. Reglas nuevas: zona por palabras clave (música, video, subtítulo → video; color, logo, letra → kit; palabra, decir, tono → voz; el resto → contenido). Estado de ejemplo: Kit visual 2/3 y Video 3/4 muestran «Falta 1 cosa».

**Lógica añadida (A19):** `zoneOf()`, `ASK_CHANGE`/`ASK_FILL`, campo `z` en las reglas, `openCore`, `askFill`, `askChange`, `pulse(zona)` en `cerebro3d.js`, `<sc-if>` para «Lo que me enseñaste» y los dos botones.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): las 6 zonas con su estado en palabras; el chip es botón y abre el núcleo; Kit visual muestra «Completar con el Director» y «Cambiar esto», Voz solo «Cambiar esto»; el chat queda con «Te paso lo que falta de mi kit visual: » y «Quiero cambiar mi voz: » sin enviar; Enter en una zona abre su panel; una regla nueva («Música siempre suave») aparece en Video; núcleo con `cb-core 2.4s` y, con «reducir movimiento», `none`; frames `reposo`, `hover`, `abierto`, `aprendi`, `vacio` y `capas` sin errores; sin desbordes; 0 errores de consola.

## Mi cerebro · panel del núcleo: ver todo, corregir y enseñar (A20)

Brief: `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`. Archivo: `archivos/Mi cerebro.dc.html`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro › núcleo | Título | «Lo que aprendí» → «Lo que aprendí de ti», con el total (23) en la píldora del encabezado | A20 punto 1 |
| Mi cerebro › núcleo | Enseñar a mano | no existía → campo arriba con placeholder `Enséñale algo: "nunca uses…"`; Enter o el botón Enviar (ícono `send`, `aria-label="Enviar"`) la vuelve regla: la frase tal cual, con mayúscula inicial (sin agregar «nunca uses»), con zona por palabras clave. Dispara la misma animación de `learn()` y se guarda aunque «Aprender solo» esté apagado | A20 punto 2 |
| Mi cerebro › núcleo | Lista | 4 reglas y «Y 19 cosas más» (sin salida) → las 23 reglas con scroll del panel; se acaba «Y N cosas más». Filtro de píldoras de 44 px (`role="radiogroup"` / `role="radio"`, `aria-checked`): Todo · Voz · Video · Contenido · Kit visual · Identidad. Las fijadas, primero | A20 punto 3 |
| Mi cerebro › núcleo | Cada regla | texto + «✕» que borraba al instante → texto, **origen** en una línea `#8a8a8a` («Lo dijiste en el chat · hace 2 días», «Al pedir cambios en "…" · hace 2 semanas») y 3 botones de ícono de 44 px con `aria-label` y tooltip: **Editar** (`edit`: el texto pasa a input en el mismo renglón, Enter guarda, Esc cancela, el foco vuelve al botón), **Fijar** (`push_pin`, `aria-pressed`, ícono lleno si está fijada) y **Olvidar** (`close`) | A20 punto 4 |
| Mi cerebro › núcleo | Olvidar | borraba sin red → quita la regla y muestra «"<regla>" · Deshacer» durante 5 s (el aviso del cerebro, con el botón Deshacer); Deshacer la devuelve a su lugar | A20 punto 4 |
| Mi cerebro › núcleo | Configuración | no existía → botón «⋯» en el encabezado (`aria-label="Más acciones"`, `aria-expanded`) que abre, dentro del panel, un menú con 2 interruptores (`role="switch"`, `aria-checked`, 44 px): «Aprender solo» (encendido) y «Preguntarme antes de guardar» (apagado). Esc cierra el menú y devuelve el foco a «⋯» | A20 punto 5 |
| Mi cerebro | «Aprender solo» apagado | (nuevo) el núcleo se ve gris (`#8a8a8a`, sin pulso) con la etiqueta «En pausa» y el evento `co-learn` se ignora | A20 punto 6 |
| Mi cerebro › núcleo | «Preguntarme antes de guardar» encendido | (nuevo) la regla que llega sola no se guarda: queda arriba de la lista, con borde ámbar, con la pregunta <!-- PROPUESTA -->«¿Guardo esto?», y un botón de guardar (`check`, `aria-label="Guardar"`) en lugar de Fijar. No cuenta en el total hasta guardarla | A20 punto 7 |
| Mi cerebro › núcleo | Vacío | (nuevo, `frame` = `vacio-aprendi`) «Todavía no aprendí nada. Cuando me corrijas, lo guardo aquí» | A20 punto 8 |
| Mi cerebro › núcleo | Error al guardar | (nuevo, `frame` = `error-guardar`) banner rojo «No pude guardarlo · Reintentar»; Reintentar guarda la regla y quita el banner | A20 punto 8 |

**PROPUESTAS de texto (no aprobadas, para que el dueño las revise):**
- <!-- PROPUESTA --> «¿Guardo esto?»: pregunta de la regla pendiente (el texto más corto posible).
- Etiquetas solo para lectores de pantalla y tooltips, no visibles: «Guardar» (botón de la regla pendiente), «Enviar» (botón del campo; ya existe en el chat), «Más acciones» (botón «⋯»; ya existe en la app), «Filtrar por zona» (el grupo de filtros) y «Editar» (el input de edición).

**Datos de ejemplo (para que el dueño los revise):** las 23 reglas de la demo, con su zona y origen. voz (6): «Decir «tu sonrisa», no «tus dientes»», «Sin emojis», «Hablar de tú, nunca de usted», «Frases cortas, sin palabras técnicas», «Tono tranquilo, nunca de urgencia», «Decir «consulta», no «cita médica»». video (8): «Nada de música con letra», «Subtítulos siempre abajo», «Subtítulos blancos, de 2 líneas como máximo», «Cortes rápidos al inicio, nunca más de 3 segundos sin cambio», «Grabar con luz natural, cerca de la ventana», «Terminar con tu llamado a la acción en pantalla», «Música suave de fondo, a volumen bajo». contenido (6): «Mostrar el consultorio real, no fotos de banco», «Un solo mito por video, no tres», «No prometer resultados exactos», «Los casos reales, siempre con permiso de la paciente», «Cerrar con «Escríbeme SONRISA»», «Publicar los martes y jueves en la tarde». kit (3): «Verde agua #2BB6A3 como color principal», «Letra Inter en todos los textos», «El logo siempre abajo a la derecha». identidad (1): «Le hablo a personas de 25 a 45 que no sonríen en fotos». Los orígenes citan videos de la demo: «¿Duele el blanqueamiento?», «Mito: el blanqueamiento daña el esmalte», «Antes y después de Ana», «Caso real: la sonrisa de Ana», «3 mitos del blanqueamiento» y «Portada: Mito #1». «Sin emojis» queda ya en la lista para A21.

**Lógica añadida (A20):** el total de reglas pasa a calcularse de la lista (`count`); estado `auto`, `askFirst`, `filter`, `editId`/`editVal`, `teach`, `menu`, `undo`, `saveError`; métodos `forget`, `doUndo`, `commitEdit`, `cancelEdit`, `teachNow`, `focusSel`; reglas con `pending`/`pinned`; `<sc-if>` y `<sc-for>` nuevos del panel; opciones nuevas de `frame`.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): título y 23 filas, sin «Y N cosas más»; 6 radios con `aria-checked` y el filtro Voz muestra las 6 de voz; enseñar a mano agrega «Nunca uses fotos de banco rojas» arriba; Fijar la sube y deja `aria-pressed="true"`; Editar enfoca el input, Enter guarda y el foco vuelve al botón, Esc cancela y devuelve el foco; Olvidar muestra Deshacer, Deshacer devuelve la regla a su lugar exacto y a los 5 s el aviso se va; los 2 interruptores cambian `aria-checked`; con «Preguntarme antes de guardar» la regla de `co-learn` queda pendiente y Guardar la confirma; con «Aprender solo» apagado el núcleo dice «En pausa», `co-learn` no agrega nada y lo escrito a mano se guarda; Esc cierra el menú con el foco en «⋯»; frames `vacio-aprendi` y `error-guardar` (Reintentar guarda: 23 → 24 filas); sin desbordes; 0 errores de consola. Se corrigió en esta tanda un error propio: las líneas de los frames nuevos estaban antes de declarar `f` y rompían `componentDidMount`.

## Deshacer al aprender y conflictos en la Bandeja (A21)

Brief: `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`. Archivos: `archivos/Mi cerebro.dc.html`, `archivos/Creator OS v2.dc.html`, `archivos/avisos-store.js` y `archivos/cerebro3d.js` (solo `calm()`).

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Aviso al aprender | «Aprendí: <regla>» durante 4,2 s, sin salida → «Aprendí: <regla> · Deshacer» durante 5 s (mismo aviso del cerebro). Deshacer quita la regla, el contador baja 1 y la chispa se apaga (`calm()` limpia las chispas del 3D y se apaga el destello del núcleo). Si la regla queda pendiente o en conflicto, no sale este aviso | A21 punto 1 |
| Marco general | Aviso al aprender fuera de Mi cerebro | «Aprendí: <regla>» sin Deshacer, y la regla se perdía → mismo aviso del marco, ahora con Deshacer (5 s, el patrón que ya usan «Aprobado» y «Listo · …»). La regla queda en una cola (`window.__coBrainQueue`) que Mi cerebro lee al abrirse; Deshacer la saca de la cola, así que nunca se cuenta | A21 punto 1 |
| Mi cerebro · Bandeja › Te preguntan · campana | Conflicto | una regla que contradice a otra se guardaba (o se perdía) → no se guarda en silencio: `conflictOf()` detecta «emoji» con signo contrario («Usa emojis» frente a «Sin emojis»). Se agrega a `avisos-store.js` una pregunta (`st.conflict()`, tipo `decidir`): «Esto choca con "Sin emojis". ¿Cuál vale?» con [La nueva] [La de antes], y un aviso `info` pareado en la campana que abre Te preguntan (`tab: 'decidir'`). En Te preguntan la tarjeta lleva un ícono `auto_awesome` en lugar de póster, porque una regla no tiene video | A21 punto 2 |
| Mi cerebro › núcleo | Conflicto dentro del panel | (nuevo) la misma pregunta con sus dos respuestas aparece arriba de la lista, para resolverla sin salir de Mi cerebro | Que se vea en el lienzo y en la pantalla |
| Mi cerebro · marco general | Respuesta | [La nueva] reemplaza la regla vieja; [La de antes] descarta la nueva. Se avisa a Mi cerebro con el evento nuevo `co-learn-resolve` (si esa pantalla no está abierta, queda en la cola). La respuesta desde Te preguntan muestra «Listo · La nueva» y **no se puede deshacer**, para no dejar la regla y la pregunta en estados distintos | A21 punto 2 |
| Mi cerebro | Frame `conflicto` | no existía → opción nueva de la prop `frame`: núcleo abierto con la pregunta de conflicto | A21 punto 3 |
| Mi cerebro | Estado entre pantallas | las reglas, «Aprender solo» y «Preguntarme antes de guardar» se perdían al salir de Mi cerebro → se guardan en `window.__coBrainState` y se restauran al volver | Que lo corregido (fijar, editar, olvidar, conflictos) siga al volver |

**PROPUESTA de texto de demo (no aprobada):** la respuesta del Director cuando le dicen algo con «emoji» es «Anotado ✨» (en el chat); la regla que se crea es «Usar emojis», o «Sin emojis» si el mensaje trae «no», «sin» o «nunca».

**Lógica añadida (A21):** `intake()`, `resolveConflict()`, `conflictOf()`, persistencia y cola en `componentDidMount`, `calm()` en el 3D, `learned()` y la rama de `emoji` en `reply()` del marco, el aviso pareado en la campana, `st.conflict()` y `st.drop()` en `avisos-store.js`.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): «Aprendí: música ligera siempre · Deshacer», contador 23 → 24 y, al deshacer, 23; sin tocarlo, el aviso se va a los 5 s y el contador queda en 24; «Usa emojis» no se guarda y genera 2 ítems en el store (la pregunta y el aviso de la campana); Te preguntan muestra «Esto choca con "Sin emojis". ¿Cuál vale?» con [La nueva] y [La de antes]; la campana lo muestra y abre Te preguntan; [La nueva] avisa «Listo · La nueva», vacía el store y al volver a Mi cerebro «Sin emojis» ya no está y «Usa emojis» sí; con [La de antes] la regla nueva se descarta; dentro del panel, la pregunta aparece y se resuelve con clic o teclado; desde Bandeja, el chat («no digas «mejor precio»») muestra «Aprendí: …» con Deshacer: si se deshace no entra (contador igual) y si se deja pasar entra al volver a Mi cerebro (contador +1); frame `conflicto`; «reducir movimiento» (núcleo sin animación) y Deshacer con Enter; sin desbordes; 0 errores de consola. Se repitieron las pruebas de A19 y A20 sin regresiones.

## Auditoría tanda 1 · P0 (A22)

Brief: `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`, sección g, tanda 1. Archivos: `Creator OS v2.dc.html`, `Vista previa.dc.html`, `Calendario.dc.html`, `Metricas.dc.html` y `Mi cerebro.dc.html` (solo el origen de las reglas).

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Bandeja › Para aprobar | «Pedir cambios» (tarjeta) | movía la pieza a En camino al instante → abre en la tarjeta un campo con «¿Qué cambiamos aquí?» (texto de Estudio), «Enviar» y «Cancelar»; Enter envía, Esc o Cancelar cierran sin cambios, «Enviar» con el campo vacío no hace nada y devuelve el foco al campo. Al enviar: aviso «Listo, le paso tus cambios al equipo» y la pieza pasa a En camino con la nota visible (`edit_note` + «<nota>») | P0-1 |
| Vista previa | «Pedir cambios» | cerraba la vista y dejaba un borrador en el chat → muestra el mismo campo dentro del panel (Enter, Enviar, Cancelar, Esc cancela solo la nota); al enviar, pasa a la pieza siguiente | P0-1 |
| Mi cerebro | Nota de «Pedir cambios» | no se aprendía → se manda al agente de aprendizaje con el evento `co-learn` (sin otro aviso, el aviso es el de arriba) y entra como regla con el origen `Al pedir cambios en "<título>" · ahora` | P0-1 (como en A21) |
| Director | «¿Cuál fue mi mejor video?» | respondía «Lo pongo a editar ✂️» → responde «Tu mejor video: «Mito: el blanqueamiento» ✅» con la tarjeta «Ver métricas»: la regla `/mejor\|métric\|metric\|seguidor/` pasa antes de `/video\|edit\|📎/` | P0-2 |
| Director | «¿Qué sale hoy?» | «¡Hecho! Ya estoy en eso 👍» → «Hoy sale «3 hábitos para una sonrisa sana» a las 7:00 pm en TikTok» (PROPUESTA) con la tarjeta «Ver calendario» (PROPUESTA) que abre el Calendario. El dato sale de la misma generación del Calendario (hoy 26-11: 12:30 pm Facebook, ya publicado, y 7:00 pm TikTok) | P0-2 |
| Director | Ideas | «buscando 10 ideas» (chat y departamento Ideas) → «buscando ideas» (PROPUESTA) | P0-2 |
| Bandeja › Para aprobar y Vista previa | Carruseles | portada de degradado con un ▶ engañoso y 6 láminas vacías → 6 láminas reales en 4:5 con la paleta de la marca (`#0B0F14`, `#EEF2F6`, `#2BB6A3`, Inter): etiqueta, frase grande y `@dralaura.demo`. La tarjeta muestra la lámina 1 como portada, sin ▶ y con el ícono de láminas (`view_carousel`) | P0-3 |
| Bandeja › En camino › Listo | Carrusel «Mitos de la sonrisa #4» | portada de texto → portada con la lámina 1 | P0-3 |
| Vista previa | Botonera | a 1440 y 1280 «Rechazar» quedaba cortado (3 botones + «⋯» en 280 px) → dos filas: «Aprobar» + «⋯», y debajo «Pedir cambios» + «Rechazar»; el menú «⋯» abre sobre toda la botonera | P0 / P1-11 |
| Vista previa | Flechas | pieza anterior/siguiente pegadas a las de lámina → las de pieza suben junto a «Para aprobar · 2 de 3» (44 px); las de lámina quedan dentro de la imagen | P0 / P1-11 |
| Calendario · semana | Miniatura a 1280 | oculta con columnas de menos de 160 px (0 de 14) → 28×50 px a 1280 (36×64 a 1440); se oculta solo bajo 135 px | P0-5 |
| Calendario · mes | Miniatura | puntitos y un número → miniatura de la primera pieza (26×46 px) con «+N» si hay más; los puntitos de estado se quedan debajo. El celular sigue con puntitos | P0-5 |
| Métricas | Título | «C_whatsapp» (Instagram, puesto 2) → «Caso real: la sonrisa de Ana» | P0-6 |

**Textos PROPUESTA (para que el dueño los revise):** «Hoy sale «<título>» a las <hora> en <red>», la tarjeta «Ver calendario» y «buscando ideas». Textos que ya existían: «¿Qué cambiamos aquí?», «Enviar», «Cancelar» y «Listo, le paso tus cambios al equipo».

**Textos de ejemplo de los carruseles (para que el dueño los revise).** «3 hábitos para una sonrisa sana»: 1 Hábitos · «3 hábitos para una sonrisa sana»; 2 Hábito 1 · «Cepíllate suave, dos minutos, dos veces al día»; 3 Hábito 2 · «El hilo dental llega donde el cepillo no llega»; 4 Hábito 3 · «Visítame cada 6 meses, aunque no te duela nada»; 5 Recuerda · «Una sonrisa sana se cuida a diario, no en una sola cita»; 6 Escríbeme · «Escríbeme SONRISA y te cuento cómo empezar». «Mitos de la sonrisa #4»: 1 Mito #4 · «Mitos de la sonrisa #4»; 2 Mito · «Blanquear los dientes los debilita»; 3 Verdad · «Hecho con control, el esmalte no se daña»; 4 Mito · «Si no duele, no hay problema»; 5 Verdad · «Muchas caries no duelen hasta que están avanzadas»; 6 Escríbeme · «Escríbeme SONRISA y resolvemos tus dudas».

**Lógica añadida (A22):** `chgFor`/`chgDraft`, `openChanges()`, `sendChanges()` y `changes(id, note)` con nota (Creator OS v2); `learned(text, quiet, from)`; la acción `changes` de la Vista previa lleva `note`; `SLIDES` y `HOY`; `cover` y `hasCover` en las tarjetas; `slides` en `pvData`; estado `noting` de la Vista previa; campos de miniatura en las celdas del mes del Calendario.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): «Pedir cambios» abre el campo con foco y la pieza no se mueve (3 tarjetas); Esc y Cancelar lo cierran; «Enviar» vacío no envía; con nota y Enter la pieza sale (2 tarjetas), sale el aviso, la nota se ve en En camino y la regla aparece en Mi cerebro con su origen; en la Vista previa el campo se abre, Esc cancela solo la nota (la vista sigue) y Enter envía y pasa a la siguiente pieza; «mejor video» ya no dice «Lo pongo a editar», «¿Qué sale hoy?» da el texto y la tarjeta, ideas dice «buscando ideas» (0 apariciones de «10 ideas»); portada de lámina 1 sin ▶, 6 láminas con su texto, «Aprobar», «Pedir cambios», «Rechazar» y «⋯» dentro del panel en dos filas y el menú sobre la botonera; flechas de pieza junto al contador; Calendario semana: 14 de 14 con miniatura (28×50 a 1280, 36×64 a 1440); mes: 26 de 30 celdas con miniatura y 12 con «+N»; «C_whatsapp»: 0; sin desbordes; 0 errores de consola. Se repitió la prueba de A21 sin regresiones.

## Auditoría tanda 2 · P1 (A22)

Brief: `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`, sección g, tanda 2. Archivos: `Mis redes.dc.html`, `Estudio de video.dc.html`, `Calendario.dc.html` y `Creator OS v2.dc.html`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Flujo «Conectar» | sin salida visible (solo un clic en el fondo) → botón «Cerrar» (ícono `close`, 44 px, `aria-label` y tooltip «Cerrar») arriba a la derecha del modal; Esc también lo cierra; el modal pasa a `role="dialog"`. El foco vuelve al botón «Conectar» de esa red (o a «Desconectar» si ya quedó conectada) | P1-5 |
| Estudio de video | «Elegir video» | quedaba bajo el pliegue, porque la tarjeta se estiraba con las miniaturas y el campo ocupaba todo el alto → la tarjeta se alinea arriba (`align-self:flex-start`), el campo «¿Qué quieres que hagamos?» mide 84 px (3 líneas) y el botón queda justo debajo, a y = 389 px a 1440 y a 1280. Toda la tarjeta abre el selector de archivos; el campo de texto y los botones no | P1-6 |
| Calendario | Piezas de la semana | `div role="button"` sin `tabindex`: Tab no llegaba → `tabindex="0"`, anillo de foco visible, Enter y Espacio abren la pieza | P1-7 |
| Calendario | Esc | no cerraba el panel → Esc cierra el panel de la pieza (o del día) y el foco vuelve a la pieza | P1-7 |
| Marco general | Aviso de entrada | «Se desconectaron los discos, Mauricio» salía a 1,4 s, encima de la guía de primera visita → si la guía está abierta no sale; sale 1 s después de terminarla o saltarla. Sin guía, igual que antes (1,4 s). El texto no cambia (decisión de PLAN-V2) | P1-10 |
| Ayuda | Contacto y preguntas | solo «Los videos de Kenny llegan pronto» y «Pregúntale al Director» → debajo, «Escríbele a tu equipo por WhatsApp» (PROPUESTA; en la demo da el aviso «En tu plataforma, esto abre WhatsApp con tu equipo», PROPUESTA como variante del A15) y 3 preguntas plegables (`aria-expanded`, botones de 56 px): «¿Cómo apruebo un video?», «¿Cómo cambio algo que no me gusta?» y «¿Qué es Mi cerebro?» (PROPUESTA) | P1-9 |
| Marco general | Barra superior | «Te esperan» (corto «Esperan») → «Por grabar» (corto «Grabar», PROPUESTA). Su `aria-label` y su tooltip pasan a «Videos por grabar · ver en Por hacer» (PROPUESTA); los otros tres siguen con su nombre | P1-12 |

**Textos PROPUESTA (para que el dueño los revise):** «Escríbele a tu equipo por WhatsApp», «En tu plataforma, esto abre WhatsApp con tu equipo», «Por grabar» / «Grabar», «Videos por grabar · ver en Por hacer» y las respuestas de las 3 preguntas: «En Bandeja toca el video y luego «Aprobar». Sale a la hora que ves en la tarjeta.» · «Toca «Pedir cambios», escribe qué quieres que cambiemos y tu equipo lo hace.» · «Es todo lo que tu equipo sabe de ti. Lo puedes corregir o enseñarle algo nuevo cuando quieras.» El enlace real de WhatsApp lo da Duvan.

**Lógica añadida (A22):** `closeFlow()` y el Esc de Mis redes; `onCardClick` de Estudio; `onKey` y el Esc de Calendario; `guideOn`/`entryNotice` en el marco; `faq`, `faqs` y `askWhats`.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): con la guía abierta no hay aviso a los 3,5 s; al saltarla sale entre 0,5 y 1,7 s; sin guía sale a los 2,2 s; la barra dice «Por grabar» (0 apariciones de «Te esperan») con su tooltip; en Conectar, «Cerrar» mide 44×44, Esc y el botón cierran y el foco vuelve a «Conectar»; en Estudio el botón «Elegir video» queda dentro de los 900 px de alto, el clic en la tarjeta abre el selector y el clic en el campo no; en Calendario el foco con Tab llega a una pieza, Enter y Espacio abren, Esc cierra y el foco vuelve a la misma pieza; en Ayuda aparecen el botón de WhatsApp, las 3 preguntas se despliegan y pliegan con `aria-expanded` y el botón de WhatsApp da el aviso; sin desbordes; 0 errores de consola. Las pruebas de la tanda 1 se repitieron al final sin regresiones.

## Auditoría tanda 3 · P2 (A22)

Brief: `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`, sección g, tanda 3 (en el mensaje del supervisor la tanda llegó como «TANDA N»; se tomó como la 3, la única que faltaba). Archivos: `Mi cerebro.dc.html`, `Creator OS v2.dc.html`, `Vista previa.dc.html`, `Calendario.dc.html`, `Ganadores.dc.html`, `Chat Agente.dc.html`, `Avisos.dc.html` y `edificio3d.js`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mi cerebro | Panel de zona · encabezado | fracción «3/4» → «Completo», «Falta 1 cosa» o «Faltan N cosas» (las mismas palabras de la etiqueta de la zona); el núcleo «Lo que aprendí» sigue mostrando su cuenta | P2-1 |
| Mi cerebro | Esc | no cerraba el panel de zona → Esc lo cierra y el foco vuelve al botón de la zona (`[data-zone]`); no actúa si otro control ya consumió el Esc (menú, edición) | P2-1 |
| Marco general | Flechas y zoom del 3D | 40 × 40 px → 44 × 44 px (la cuadrícula pasa de 40 a 44 px) | P2-2 |
| Marco general | «Otra cosa…» en Te preguntan | 40 × 40 px → 44 × 44 px | P2-2 |
| Vista previa | Reproducir, Silenciar, Pantalla completa y Cerrar vista previa | 36 × 36 px → 44 × 44 px (la barra de control se ve igual: solo crece el área de toque) | P2-2 |
| Calendario | Filtro de redes | al apagar la última red no pasaba nada y no se decía por qué → no se apaga y sale el aviso «Deja al menos una red» (PROPUESTA) | P2-3 |
| Calendario | «Esta semana» de la barra superior | en la vista de mes llevaba al Calendario pero se quedaba en mes → la barra avisa (`co-cal-today`) y el Calendario cambia a la vista semana de hoy (jueves 26 con «Hoy») | P2-3 |
| Ganadores | Aviso «En tu plataforma…» | sticky al fondo del contenido, tapaba «Ver detalles» → fijo abajo al centro, justo encima de la barra del Director (92 px del borde); no tapa los «Ver detalles» (su borde inferior más bajo está en y = 729 y el aviso arranca en y = 760) ni el campo de la barra | P2-4 |
| Director, Chat Agente, Avisos, Mi cerebro (Enséñale) y Vista previa (nota) | «Enviar» con el campo vacío | se veía activo → opacity .5 y `aria-disabled="true"`; al tocarlo enfoca el campo y no envía. Con texto vuelve a opacity 1 (el Director y el chat no se deshabilitan mientras graban voz) | P2-5 |
| Marco general | Insignia de la campana | «2» blanco sobre rojo (3,39 : 1) → «2» negro sobre el mismo rojo (6,2 : 1) | P2-6, AA |
| Mi edificio | Etiqueta «Redes» (globito 3D) | blanco sobre rosa (4,34 : 1) → texto oscuro `#0B0D12`, igual que las demás, sobre un rosa un poco más claro `#E9457F` (≥ 4,5 : 1) | P2-6, AA |
| Ganadores | Avatar «DL» del tuit de ejemplo | blanco sobre verde azulado claro `#2BB6A3` (2,4 : 1) → blanco sobre `#1D7F72` (5,3 : 1) | P2-6, AA |
| Marco general | «Saltar al contenido» | no había forma de saltar la navegación → primer botón en el orden de Tab; oculto sobre el borde superior y aparece arriba a la izquierda al enfocarlo (PROPUESTA); Enter lleva el foco al contenido (`<main id="co-main" tabindex="-1">`) | P2-6 |

**Nota sobre «Ganadores» en gris:** el escaneo de contraste de todas las pantallas (texto contra su fondo real) no encontró ningún «Ganadores» por debajo de 4,5 : 1 (el gris de la etiqueta, `#8a8a8a` sobre negro, da 5,8 : 1); no se cambió. Si el supervisor lo vio en un estado concreto, que diga cuál.

**Textos PROPUESTA (para que el dueño los revise):** «Deja al menos una red» y «Saltar al contenido». El resto de textos son los que ya existían.

**Lógica añadida (A22):** `onEsc` en Mi cerebro; `co-cal-today` (se emite desde la barra, lo escucha el Calendario); `onClick` de las redes del Calendario con el aviso; `skipToMain`; `sendOp`/`sendDis` y el enfoque del campo vacío en los 5 «Enviar».

**Verificación** (Playwright con WebGL por software, 1440 y 1280): Tab → «Saltar al contenido» aparece en y = 16 y Enter pone el foco en `co-main`; flechas y zoom 44 × 44; «Otra cosa…» 44 × 44; los 4 botones del reproductor 44 × 44; Calendario: con las 4 redes apagadas una queda encendida y sale el aviso; «Esta semana» desde la vista mes abre la semana con «Hoy 26»; Ganadores: aviso centrado (x = 720 a 1440, x = 640 a 1280) en y = 760–808, sin tapar nada; zonas de Mi cerebro: «Completo» (identidad, contenido, voz), «Falta 1 cosa» (kit, video); Esc cierra y el foco vuelve a cada una de las 6 zonas; «Enviar» vacío en Director, Chat Agente, Avisos, Mi cerebro y la nota de la Vista previa: opacity .5, `aria-disabled`, el clic enfoca el campo; escaneo de contraste de 9 pantallas: solo queda el «Enviar» deshabilitado (exento); 0 desbordes en 9 pantallas × 2 anchos; 0 errores de JavaScript.

## Auditoría · correcciones finales (A22)

Brief: `revisiones/REVISION-AUDITORIA-TANDA2-3.md`, sección «Correcciones». Archivos: `Calendario.dc.html`, `Avisos.dc.html`, `avisos-store.js`, `Creator OS v2.dc.html` y `Ganadores.dc.html`.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Avisos / Bandeja / Vista previa | «3 hábitos para una sonrisa sana» | «sale el jueves a las 12:30 pm en Instagram» → «Carrusel · sale hoy a las 7:00 pm en TikTok». El dato vive en `avisos-store.js` (la fuente de la campana y de Bandeja › Avisos; se espeja en `Avisos.dc.html`): `when` y un campo nuevo `net` por aviso de aprobar (a1 y a3 siguen en Instagram) | un solo dato en todas partes |
| Marco general | Vista previa · red | `const net = 'Instagram'` fijo → `av.net \|\| 'Instagram'`, la red sale del dato de cada pieza | corrección 1 |
| Calendario | Pieza «3 hábitos» | no existía a las 7:00 pm; había una de Facebook a las 12:30 pm con ese título → hoy (jueves 26) 7:00 pm, TikTok, Carrusel, «Por aprobar» (la pieza de hoy a esa hora se fija en `initial()`); las otras con ese título pasan a otro título de la misma lista, para que quede una sola | corrección 1 |
| Calendario | Panel de una pieza Carrusel | siempre un reproductor de video (aunque fuera carrusel) → lámina 1: etiqueta «Hábitos» (solo en esta pieza) y el título de la pieza; no hay botón «Descargar video» | corrección 1 |
| Ganadores | Aviso «En tu plataforma…» | a 1280 × 800 tapaba «Ver detalles» (columnas 2 y 4) → baja sobre la barra del Director (28 px del borde), es más bajo (40 px), no recibe toques (`pointer-events:none`) y desaparece a los 3 s (antes 3,2 s). Toca la barra durante esos 3 s | corrección 2 |

**Para el supervisor:** el aviso de Ganadores se movió otra vez. A 800 px de alto no hay un hueco libre sobre la barra sin tocar la fila de «Ver detalles» (las columnas van escalonadas), así que el aviso queda sobre la barra del Director solo 3 s y deja pasar los toques. Si prefieres otra opción, dímelo.

**Verificación** (Playwright con WebGL por software, 1440 × 900, 1280 × 900 y 1280 × 800): el aviso toca 0 botones «Ver detalles» en los 3 tamaños y desaparece a los 3 s; la Vista previa de «3 hábitos» dice «Carrusel · sale hoy a las 7:00 pm en TikTok»; el Calendario muestra «3 hábitos para una sonrisa sana, jueves 7:00 pm» y su panel abre la lámina 1 con la etiqueta de TikTok y «Carrusel»; el aviso «Deja al menos una red» y «Esta semana» de la tanda 3 siguen funcionando; 0 desbordes en 9 pantallas × 2 anchos; 0 errores de JavaScript.

## Ayuda sin WhatsApp (decisión del dueño)

Archivo: `Creator OS v2.dc.html`. Pedido del dueño: el soporte por WhatsApp no está confirmado. `demo.mp4` no se tocó (el dueño decidió usar el video actual).

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Ayuda | «Escríbele a tu equipo por WhatsApp» | botón bajo «Pregúntale al Director», con el aviso «En tu plataforma, esto abre WhatsApp con tu equipo» → quitado, junto con su función `askWhats`. Quedan «Pregúntale al Director» y las 3 preguntas frecuentes; sin huecos ni separadores sueltos (la lista de preguntas ya traía solo líneas entre preguntas) | decisión del dueño |

**Verificación** (Playwright, 1440 y 1280): ninguna aparición de «WhatsApp» en la pantalla; botones: «Pregúntale al Director» (48 px) y 3 preguntas (56 px); Enter y Espacio abren las preguntas y Tab pasa de una a otra con anillo de foco; 0 desbordes; 0 errores de JavaScript.

## A23 · Mis redes, aprobación y publicación

Brief: `direccion/BRIEF-A23-REDES-Y-PUBLICACION.md` (decisión del director aprobada por el dueño; opción (a) para los enlaces: URL o `null` y, si es `null`, el aviso A15). Orden: B4 → B5 → B2/B3 → B6/B7. **Todos los textos nuevos van como PROPUESTA** (comentario `<!-- PROPUESTA -->` o `// PROPUESTA` junto al texto) hasta que el dueño los confirme.

**Archivo nuevo:** `archivos/datos-demo.js`: la fuente única de datos de ejemplo. Define el reloj de la demo (jueves 26-11-2026, 3:40 pm), `__coNets` y las piezas de la Bandeja, y los ayudantes `hace()`, `cuando()`, `cuandoSale()`, `linea()`. Creator OS v2, Calendario, Mis redes, Métricas y Avisos lo cargan en su `helmet`.

**Modelo de datos (nombres del motor)**
- **Red** (`__coNets[red]`): `estado` = `conectada | conectando | sesion_caida | sin_conectar | error`, `handle`, `metricasAt` (ms), `fuente` = `navegador | api`; además `st` con el código anterior (`ok`/`warn`/`off`; `conectando` y `error` cuentan como `off`) para que Ganadores y Métricas sigan leyendo igual. El evento `co-nets` se mantiene. Hoy: Instagram `sesion_caida` (números de hace 2 días), TikTok `conectada` (hace 2 h), YouTube `sin_conectar`, Facebook `conectada` (hace 3 h, `api`).
- **Pieza** (Bandeja y Calendario): `estado` = `por_aprobar | aprobada | programada | publicando | publicada | fallida`, `red`, `cuenta`, `fechaHora`, `bloqueada`, `url` (`null` en la demo), `error`. En el Calendario `estado` sale del `st` interno de la pieza (`poraprobar`→`por_aprobar`, `programado`→`programada`, `publicado`→`publicada`, y los nuevos `aprobada`, `publicando`, `fallida`).
- Ya no queda ningún valor fijo de red, cuenta, fecha u hora: la tarjeta, la Vista previa, el aviso de aprobar, el Calendario, los Avisos y la respuesta del Director a «¿Qué sale hoy?» los leen de la pieza.

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Bandeja › Para aprobar | Tarjeta | sin red ni fecha → línea sobre los botones «TikTok · @dralaura · Hoy 7:00 pm» (ícono de la red de 15 px, `#a6a6a6`) | B4 |
| Vista previa | Encabezado | meta «Carrusel · sale hoy… en TikTok» con la red fija en `'Instagram'` → meta «Carrusel» y la misma línea de red · cuenta · fecha; si la pieza está aprobada, candado y píldora «Aprobado» | B4 |
| Marco general | Aviso al aprobar | «Aprobado · sale mañana 7 pm» fijo → «Aprobado · sale hoy 7:00 pm en TikTok», calculado de la pieza (el de Deshacer sigue) | B4 |
| Bandeja › En camino › Listo | Tarjeta aprobada | píldora con una fecha fija → candado + línea de la pieza + píldora «Aprobado» (o «Programado» en las ya programadas). `bloqueada = true` al aprobar; para cambiar la hora o la red: Deshacer o «Pedir cambios» | B4 |
| Calendario | Pieza aprobada | se podía arrastrar → no se arrastra; al intentarlo sale «Ya está aprobada. Pide cambios para moverla». En su panel no aparece «Cambiar hora» y «Pedir cambios» ocupa todo el ancho | B4 |
| Calendario | Panel de la pieza | sin red ni cuenta → línea «Instagram · @dralaura · Mié 7:00 pm» (con candado si está aprobada) | B4 |
| Calendario | Estados nuevos | solo por aprobar, programado y publicado → además **Aprobado** (candado), **Publicando…** (punto azul) y **No se pudo publicar** (punto ámbar). Una pieza de ejemplo de cada una en la semana del 23: aprobada (sáb 28, 9:00 am, Instagram), publicando (sáb 28, 12:30 pm, TikTok), fallida (mié 25, 7:00 pm, Instagram) | B5 |
| Calendario | Pieza publicada | sin salida → botón «Ver en Instagram» (o la red de la pieza): abre `url` y, si es `null`, sale el aviso A15 «En tu plataforma, esto abre tu publicación en Instagram» | B5 |
| Calendario | Pieza fallida | — → recuadro ámbar con el error en lenguaje simple y botón «Reintentar»: la pone en «Publicando…» y a los 2 s en «Publicado ✅ · Ver en Instagram» | B5 |
| Calendario | Avisos con acción | los avisos solo tenían texto → pueden llevar un botón de 44 px: «Publicado ✅ · [Ver en Instagram]» y «No se pudo publicar en Instagram · [Reintentar]» | B5 |
| Marco general | Campana | — → entrada «No se pudo publicar en Instagram» (con el error al abrirla) | B5 |
| Bandeja › Te preguntan | Fila nueva | — → «No se pudo publicar en Instagram» con [Reintentar] [Ver detalle]. Reintentar la reintenta en el Calendario y la quita de las dos listas; Ver detalle abre la pieza en el Calendario; la miniatura también (su etiqueta es «Ver la pieza que no se publicó») | B5 |
| Calendario | Frames de demostración | — → `publicando`, `publicada` y `fallida` (panel abierto con su aviso) | B5 |
| Mis redes | `conectando` | al tocar «Conectar» se abría el flujo y la tarjeta seguía «Sin conectar» → la tarjeta pasa a «Conectando…» (punto ámbar, píldora de humo), «Abriendo YouTube en tu navegador» y botón «Cancelar», que vuelve a `sin_conectar`. Cerrar el flujo (X o Esc) hace lo mismo; al terminar queda `conectada` | B2 |
| Mis redes | `error` | solo existía en el flujo → la tarjeta lo muestra: «No se pudo conectar», «No pudimos conectarla. Intenta otra vez» y botón «Reintentar». Lo vemos en el frame `estados` (ahora con 5 estados) | B2 |
| Métricas | Fuente y antigüedad | «Última actualización: 26 de nov, 3:40 p. m.» → «Datos de hace 3 h · Facebook · por la conexión oficial» (de `metricasAt` y `fuente`; «desde tu navegador» si la fuente es `navegador`) | B3 |
| Métricas | Sesión caída | «Tu sesión de Instagram se cerró: estos números son de hace 2 días. Toca para entrar de nuevo.» → «Sesión caída: números de hace 2 días · Volver a entrar» (lleva a Mis redes); el punto de la línea queda ámbar | B3 |
| Mis redes | «Actualizado hace 2 h» | texto fijo → mismo cálculo (`hace(metricasAt)`); al conectar dice «Actualizado ahora mismo» | B3 |
| Mis redes | Modal de Conectar | — → línea gris «Publicamos desde tu navegador, como lo harías tú. Si Instagram pide verificar, te avisamos» (con el nombre de la red); sin rojo ni íconos de alerta | B6 |
| Ayuda | Preguntas | 3 → 4.ª «¿Es seguro conectar mis redes?» con 2 frases | B6 |
| Mis redes | Desconectar | «¿Desconectar Instagram? Dejamos de publicar y medir.» → «… Dejamos de publicar y medir, y olvidamos tu sesión. Para volver, entras de nuevo». Al confirmar: `sin_conectar`, se borra el `handle` y los datos de métricas | B7 |
| Mis redes | «Desconectar» | 36 px → 44 px | MOUSTRO §6 |
| Calendario | Pieza «3 hábitos» | su red y hora salían de valores propios → salen de la pieza de la Bandeja (`pieza(2)`) | B4 |

**Textos PROPUESTA (para que el dueño los confirme):**
1. Línea de la pieza: «<Red> · <cuenta> · <Hoy|Mañana|día> <hora>» (formato).
2. «Aprobado · sale hoy 7:00 pm en TikTok» (formato).
3. Píldoras: «Aprobado», «Publicando…», «No se pudo publicar», «Programado» (la de las ya programadas en la Bandeja) y, cortas en el Calendario, «No salió» y «Publicando».
4. «Ya está aprobada. Pide cambios para moverla».
5. «Publicado ✅ ·» + botón «Ver en <Red>».
6. «No se pudo publicar en Instagram» (+ botones «Reintentar» y «Ver detalle»).
7. Error de ejemplo: «Instagram cerró tu sesión. Vuelve a entrar y lo reintentamos».
8. «Ver la pieza que no se publicó» (etiqueta de la miniatura en Te preguntan).
9. «Conectando…», «Abriendo <Red> en tu navegador», «Cancelar».
10. «No se pudo conectar», «No pudimos conectarla. Intenta otra vez», «Reintentar».
11. Métricas: «Datos de hace 3 h · <Red> · desde tu navegador / por la conexión oficial» y «Sesión caída: números de hace 2 días · Volver a entrar».
12. «Publicamos desde tu navegador, como lo harías tú. Si <Red> pide verificar, te avisamos».
13. Ayuda: «¿Es seguro conectar mis redes?» / «Sí. Publicamos desde tu navegador, como lo harías tú, y solo lo que tú apruebas. Si una red te pide verificar tu cuenta, te avisamos y tú lo confirmas.»
14. «¿Desconectar <Red>? Dejamos de publicar y medir, y olvidamos tu sesión. Para volver, entras de nuevo».

**Decisiones mías (para que el supervisor las revise):**
- `bloqueada = true` solo en las piezas aprobadas dentro de la demo (estado `aprobada`) y en las 2 ya programadas de la Bandeja; las piezas «Programado» que el Calendario genera siguen movibles, para no romper el arrastre de la demo (frames `drag1–3`).
- La demo no tiene URL reales (`url: null`), así que «Ver en …» siempre muestra el aviso A15.
- La pieza de la Bandeja «Un día en el consultorio» pasa de «el viernes» a «Sáb 9:00 am» porque «mañana» (viernes 7:00 pm) ya era la de «Mito…».

**Lógica añadida (A23):** `datos-demo.js`; `fromGlobal`, `cancelConnect` y el código `conn`/`err` en Mis redes; `retry`, `openUrl`, `toast` con acción y el bloqueo del arrastre en el Calendario; el evento `co-cal-q` (y la cola `__coCalQueue` si el Calendario no está abierto); `FALLO()` en `avisos-store.js`; `answer()` con las respuestas de un fallo.

**Verificación** (Playwright con WebGL por software, 1440 y 1280): líneas «Instagram · @dralaura · Mañana 7:00 pm», «TikTok · @dralaura · Hoy 7:00 pm» y «Instagram · @dralaura · Sáb 9:00 am» en las 3 tarjetas y la de la Vista previa; al aprobar sale «Aprobado · sale hoy 7:00 pm en TikTok» y la tarjeta pasa a Listo con candado y «Aprobado»; el arrastre de la pieza aprobada da el aviso y no se mueve; la pieza fallida muestra su error y «Reintentar» → «Publicando…» → «Publicado ✅ · Ver en Instagram» → aviso A15; campana y Te preguntan tienen la entrada del fallo y «Ver detalle» abre la pieza en el Calendario; Mis redes: Conectar → «Conectando…» con «Abriendo YouTube en tu navegador», cerrar o Esc vuelve a «Sin conectar», entrar deja «Conectada · Actualizado ahora mismo»; Desconectar muestra el texto nuevo y deja `sin_conectar` con `handle` en `null` (`__coNets` con los campos del motor); Métricas: «Datos de hace 2 días · Instagram · desde tu navegador» y «Sesión caída: números de hace 2 días · Volver a entrar»; Ayuda con 4 preguntas; el Director responde «Hoy sale «3 hábitos para una sonrisa sana» a las 7:00 pm en TikTok» leyendo la pieza; teclado en Mis redes (Enter, Esc, foco de vuelta); sin regresiones en las pruebas de la tanda 3 (44 px, aviso de red única, «Esta semana», «Saltar al contenido»), 0 desbordes en 9 pantallas × 2 anchos, escaneo de contraste solo con el «Enviar» deshabilitado (exento) y 0 errores de JavaScript. Sin animaciones nuevas (solo `transform` y `opacity` ya existentes).

## A23 · cierre

Brief: mensaje del supervisor «A23, cierre» (A23 aprobada e integrada: `revisiones/REVISION-A23.md`). Archivos: `datos-demo.js`, `Mis redes.dc.html`, `Metricas.dc.html`, `Calendario.dc.html`, `Creator OS v2.dc.html`, `Vista previa.dc.html`, `Ganadores.dc.html` y `Mi cerebro.dc.html`.

**1 · Textos confirmados por el dueño** (se quitó la marca PROPUESTA y quedan exactos): «Conectando…», «Abriendo <Red> en tu navegador», «Cancelar»; «Datos de hace 3 h · <Red>»; «Sesión caída: números de hace 2 días · Volver a entrar»; la línea «TikTok · @dralaura · Hoy 7:00 pm» con candado al aprobar; «Publicado ✅ · Ver en <Red>»; «No se pudo publicar en <Red> · Reintentar»; «Publicamos desde tu navegador, como lo harías tú. Si <Red> pide verificar, te avisamos»; la pregunta «¿Es seguro conectar mis redes?»; y «¿Desconectar <Red>? Dejamos de publicar y medir, y olvidamos tu sesión. Para volver, entras de nuevo.» (ahora con punto final).

**Siguen como PROPUESTA** (listados aparte, para que el dueño los confirme):
1. «Aprobado · sale <cuándo> en <Red>» (aviso al aprobar).
2. Píldoras «Aprobado», «Publicando…», «No se pudo publicar», «Programado»; en el Calendario, cortas: «Publicando» y «No se pudo».
3. «Ya está aprobada. Pide cambios para moverla».
4. «Ver la pieza que no se publicó» (etiqueta de la miniatura en Te preguntan).
5. El error de ejemplo «Instagram cerró tu sesión. Vuelve a entrar y lo reintentamos».
6. «No se pudo conectar» y «No pudimos conectarla. Intenta otra vez» (estado error de Mis redes).
7. El final de la línea de Métricas: «desde tu navegador» / «por la conexión oficial».
8. La respuesta de la 4.ª pregunta de Ayuda («Sí. Publicamos desde tu navegador, como lo harías tú, y solo lo que tú apruebas. Si una red te pide verificar tu cuenta, te avisamos y tú lo confirmas.»).

| Pantalla | Elemento | Antes → después | Por qué |
|---|---|---|---|
| Mis redes | Fuente `api`: modal de Conectar | siempre llevaba la línea del navegador → con `fuente === 'api'` no sale (Instagram y Facebook); TikTok y YouTube la siguen llevando | nota técnica del director: Instagram y Facebook pasan a la API oficial de Meta |
| Mis redes | Fuente `api`: estado conectando | «Abriendo <Red> en tu navegador» → con `api` la tarjeta dice solo «Conectando…» con «Cancelar» (sin la línea) | idem |
| `datos-demo.js` | `fuente` por red | solo en cada `__coNets` → `FUENTE` (Instagram y Facebook `api`; TikTok y YouTube `navegador`) y `fuenteDe(red)`, que sirve también cuando la red está sin conectar; al conectar, la red toma su `fuente`. **Cambio mío:** Instagram pasa de `navegador` a `api` (por la nota del director); Métricas de Instagram dice ahora «por la conexión oficial» | consistencia |
| Mis redes | Frames de demostración | — → `conectando` (las 4 tarjetas conectando: Instagram y Facebook sin la línea, TikTok y YouTube con ella) y `fuente` (el modal de TikTok con la línea y el de Facebook sin ella); `estados` ya traía los 5 estados | ver los dos casos |
| Todas | Una sola cuenta | «@dralaura.demo» en Métricas (encabezado y enlaces de ejemplo), el modal de Conectar («Continuar como …»), Ganadores (tuit de ejemplo), la Vista previa (lámina) y Mi cerebro → todo lee el `handle` de la red (`__coNets[red].handle`, valor de partida `@dralaura` en `datos-demo.js`); en la Vista previa, de la `cuenta` de la pieza | P2 |
| Calendario | Píldora «No se pudo publicar» (semana) | se cortaba → la píldora dice «No se pudo»; el texto completo «No se pudo publicar» va en el panel de la pieza, en el `aria-label` («…, miércoles 7:00 pm, No se pudo publicar») y en el `title` de la pieza y de la píldora. Sin texto nuevo | P2 |

**Verificación** (Playwright con WebGL por software, 1440 y 1280): TikTok desconectado y vuelto a conectar → la tarjeta dice «Abriendo TikTok en tu navegador» y el modal lleva la línea; Facebook → la tarjeta dice solo «Conectando…» con «Cancelar» y el modal no lleva la línea (ni en el paso 2, que dice «Continuar como @dralaura»); «dralaura.demo» ya no aparece en ninguna pantalla; la píldora de la pieza fallida mide dentro de su tarjeta a los 2 anchos; la confirmación de Desconectar termina en punto; sin regresiones de las pruebas de A23 (líneas, aviso al aprobar, bloqueo del arrastre, reintentar, fallo en campana y Te preguntan, Conectando, Métricas, Ayuda, Director) ni de la tanda 3; 0 desbordes en 9 pantallas × 2 anchos; contraste solo con el «Enviar» deshabilitado (exento); 0 errores de JavaScript. Los frames `conectando` y `fuente` no se pudieron abrir desde Playwright (las props no se pasan en la página suelta); se probaron con el flujo real.
