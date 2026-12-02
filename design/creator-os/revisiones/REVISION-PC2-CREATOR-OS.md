# Revisión del punto de control 2 · Creator OS

Paquete revisado: `creeator_os (3).zip` (handoff_creator_os_pc2), 30-11-2026. Alcance: todas las pantallas, escritorio a 1440 y 1280 px.

## Veredicto: **APROBADO CON CAMBIOS MENORES**

El sistema quedó aplicado de forma muy pareja en las 10 pantallas, la lógica solo cambió donde estaba autorizado y no hay desbordes dentro de la app. Faltan 4 ajustes pequeños (abajo). Después de eso, esta ronda queda cerrada y seguimos con la dirección visual (fondo, miniaturas e íconos), que se está preparando aparte.

## Corrección de método (PC1)

En la revisión del PC1 corté el script de `Component` con un patrón equivocado (`<script data-dc-script`; la etiqueta real es `<script type="text/x-dc" data-dc-script`). Lo repetí bien y el resultado no cambia: en el PC1 hubo **0 líneas cambiadas** en `Component` en los 10 archivos.

## Lo que verifiqué

| Qué | Resultado |
|---|---|
| «Base sin cambios» = zip original | Sí, archivo por archivo |
| `support.js` | Sin cambios |
| Archivos tocados | 10 `.dc.html`, `edificio3d.js` y uno nuevo: `avisos-store.js` (A2) |
| Lógica fuera de lo autorizado | **No.** En `Component` solo cambiaron valores de estilo y animación, más A2 (lista única de avisos: `avisos-store.js`, campana, Bandeja y Avisos), A4 (datos de Métricas y Facebook) y cálculos solo para mostrar: la línea de promedio, el botón principal solo en la primera tarjeta, el botón único en Mis redes y las etiquetas de contadores según el ancho. `onClick`, `<sc-if>` y `<sc-for>` quedaron iguales en todos los archivos |
| Edificio 3D | Solo cambiaron luces, cielo, niebla, colores de paredes y ventanas, y las etiquetas. La API, los clics y las animaciones de estado siguen iguales |
| Escala de letra | 0 tamaños fuera de escala en las 10 pantallas (sin contar íconos) |
| Radios | Cumple. Solo quedan la burbuja del chat (18/4, forma intencional) y la onda de audio (1 px); ambos se aceptan |
| Foco y presión | **100 %**: 110 botones y campos tienen `style-focus-visible` y `style-active`. Ninguno queda con `outline:none` sin reemplazo |
| `transition: all` | 0 |
| Acento escrito a mano | 0 en las pantallas de la app (solo queda en la hoja interna de Personajes y como color de categoría en Mi cerebro) |
| Reducir movimiento | En las 9 pantallas, las entradas solo animan la opacidad y los bucles se detienen |
| Bucles infinitos | Solo en lo que está en vivo: puntos de «en vivo», línea de la hora actual, escritura y spinners. También el latido del cerebro y las luces lentas del fondo, que pide la guía del equipo |
| A2 | La campana, el ícono de Bandeja y la pestaña Avisos muestran el mismo número (4). «Ver todos en la Bandeja» está en la campana |
| A4 | 18.420 seguidores; ganados 1.240, se fueron 410, neto 830 (la cuenta cuadra) |
| Toast | Arriba a la derecha, debajo de la campana, sin tapar el título |
| Barra del Director | Ya no tapa contenido: en Calendario se ven las 7 pm y las 9 pm encima de la barra |
| Desbordes a 1280 dentro de la app | **0** en las 9 pantallas (Bandeja, Por hacer, Calendario, Métricas, Estudio de video, Mis redes, Ganadores, Mi cerebro y Ayuda) |

## Correcciones (pequeñas)

1. **Contadores sin etiqueta por debajo de 1360 px.** A 1280 la píldora del encabezado muestra solo ícono + número («3 3 2 2 9»), y no se entiende qué es cada uno. La guía del equipo dice «íconos siempre con etiqueta corta». En vez de ocultarlas, usa las etiquetas cortas que ya existen en celular: «Aprobar», «Esperan», «Proceso», «Listos», «Semana». Achica también el padding si hace falta.
2. **Por hacer a 1280: «24 k compartidos» se parte en dos líneas** («24» arriba y «k compartidos» abajo) en la columna Grabando. Ponle `white-space:nowrap` al número con su etiqueta, o baja ese número al paso de 20 px solo cuando la columna sea angosta.
3. **Estudio de video: la capa de luz de fondo tiene `inset:-8px`** y, al abrir el archivo solo, genera 8 px de scroll horizontal. Además usa azul `rgba(91,140,255,.12)` (el color de Estrategia) en vez del acento. Cámbiala a `inset:0` y usa `color-mix(in srgb, var(--acc,#E8B84A) 8%, transparent)`, igual que la luz N0 del marco de la app.
4. **Métricas: la etiqueta «Promedio 44 al día» queda encima de las últimas barras.** Muévela al extremo izquierdo de la línea, o ponla encima de la línea con fondo N1, para que no tape datos.

## Observaciones para la próxima ronda (no corregir ahora)
- **Títulos dobles:** en varias pantallas se repite el título, porque el marco de la app dice «Ganadores» y la pantalla vuelve a decir «Ganadores». Pasa igual con «Calendario» / «Tu calendario» y «Estudio de video» / «Tus videos». Para resolverlo hay que decidir si el título lo pone el marco o la pantalla.
- **«Listo» en el Calendario compacto** significa «Programado», pero en la Bandeja «Listo» es otra columna. Es un texto del original; lo anoto como propuesta para el equipo.
- **Mi cerebro:** el gráfico de temas usa el dorado `#E8B84A` como color de categoría. Si la marca cambia de acento, se mezcla. Conviene usar una paleta de categorías propia.
- **Miniaturas, fondo e íconos:** ya no son rayas, pero el degradado todavía se ve plano. La propuesta de dirección (grano, luz difusa y etiqueta mono, inspirada en Pryzm) llega en la próxima ronda.
