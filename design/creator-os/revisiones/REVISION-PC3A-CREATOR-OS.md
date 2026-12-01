# Revisión del punto de control 3A · Creator OS

Paquete: `creeator_os (4).zip` (handoff_creator_os_pc3a), 30-11-2026. Alcance: base del sistema (tokens, fondo, íconos, botones) y tarjeta de video L en Ganadores y Estudio de video. Escritorio a 1440 px.

## Veredicto: **APROBADO CON CAMBIOS**

La base del sistema está muy bien:
- Fondo con grano y dos luces ancladas, sin blobs.
- Íconos cerrados en 16, 20, 24 y 40, con la fuente ampliada en todos los archivos.
- `#7B8494` eliminado.
- Foco en el 100 % de los botones.
- La lógica solo cambió en valores de estilo.

La tarjeta de video necesita ajustes antes de replicarse en las demás pantallas.

## Lo que verifiqué

| Qué | Resultado |
|---|---|
| «Base ronda 3» | Es el PC2 más sus 4 ajustes: solo cambian el shell, Estudio y Métricas, como se esperaba |
| Lógica | En `Component` solo cambiaron valores de estilo: colores, bordes, capas de fondo, tinte, proporción y desfase de Ganadores. Sin eventos ni estados nuevos |
| Plantilla | Sin cambios en `on*`, salvo en **Ganadores**, donde se quitaron 3 `<sc-if>` y 1 `<sc-for>` (las vistas de texto, foto y lámina). Ver corrección 4 |
| Fondo | Luz del acento al 8 % con deriva de 48 s, contraluz quieta y grano soft-light al 5 % a pantalla completa. Sin `body` ni `::before` |
| Íconos | Solo 16, 20, 24 y 40 en las 9 pantallas; `<link>` ampliado a wght 300–600 y GRAD −25..0 en todas |
| Foco | 100 % de los botones con `style-focus-visible` |
| Desbordes de página a 1440 | 0 |

## Correcciones

1. **Logos desde un CDN externo.** Los logos se cargan con `<img src="https://cdn.simpleicons.org/…">`. Eso hace depender la app de un servicio de terceros en cada carga. Si el cliente la abre sin internet, o en un entorno que bloquea recursos externos (como un artefacto de Claude), los logos no aparecen. Además, cada visita le avisa a ese servicio. **Usa los mismos trazados de Simple Icons (CC0), pero como `<svg>` en línea** (un `<path>` por marca, `viewBox="0 0 24 24"`, `fill` con el color de la red), dentro del mismo círculo `#F4F1EA` de 24 px. Sigue siendo un solo componente.
2. **Estudio inventa la red.** Todas las tarjetas dicen «REEL · INSTAGRAM» y muestran el logo de Instagram, aunque ese dato no existe en Estudio. Las notas lo reconocen, pero eso es justo «inventar datos». Donde no hay red: **sin logo**, y la etiqueta solo dice lo que sí se sabe («VIDEO 03» o «REEL» si el tipo existe).
3. **Estudio sigue siendo un carrusel horizontal.** A 1440 la fila mide 1044 px dentro de un espacio de 955, y la última tarjeta queda cortada. La v2.2 pide una cuadrícula sin desfase y sin scroll horizontal. Pásala a una cuadrícula que baje de línea, por ejemplo `display:grid; grid-template-columns:repeat(auto-fill, minmax(180px, 1fr))`. Es solo estilo.
4. **Ganadores perdió el contenido real.** Las estáticas y los carruseles mostraban su texto de verdad (la vista tipo tuit y la lámina). Ese contenido **es** la portada real de la pieza, no una foto que falte, y en Ganadores es justo lo que el cliente quiere ver: qué texto funcionó. La v2.2 dice que si hay portada real, va en lugar del degradado. **Restituye las vistas de tuit y de lámina** (los `<sc-if>` y el `<sc-for>` de líneas que se quitaron) como portada, dentro del nuevo marco de la tarjeta (estado, logo, velo con número y etiqueta). La portada inventada con gancho queda solo para los reels, que no tienen imagen.
5. **Proporciones mezcladas en Ganadores.** Con 1:1, 4:5 y 9:16 mezclados, más el desfase de 32 px, quedan huecos grandes debajo de las tarjetas cortas, y la cuadrícula se ve desordenada. En **Ganadores**, todas las tarjetas van en **4:5** (el tipo ya lo dice la etiqueta), conservando el desfase. La proporción real se mantiene en Estudio, Bandeja y el panel del Calendario.
6. **«Por qué pegó» se corta.** Con 208 px de ancho, la frase se corta a las 5 o 6 palabras («Frase que se puede…»), y es lo más valioso de la pantalla. **EXCEPCIÓN aprobada:** hasta 2 líneas (`-webkit-line-clamp:2`), en 14 px. «Replicar…» también se corta sin puntos suspensivos; ponle elipsis.

## Menor (opcional)
- Las portadas inventadas se ven casi negras: el tinte principal al 42 % sobre `#151A24` apenas se nota. Súbelo a ~55 % y el secundario a ~30 % para que cada pieza tenga color propio, sin pasar a saturado.
- El círculo con play al pasar el mouse queda como propuesta (bien anotado: no se puede sin lógica).
- `tabular-nums` en DM Serif no tiene efecto: bien anotado. En los KPI de Métricas, dales ancho mínimo (ronda 3B).

## Siguiente
Con estas correcciones, sigue con el paso 3 de la ronda 3 (tarjeta M y S, estados vacíos, Mi edificio y el resto) hasta el punto de control 3B.
