# Creator OS v2 · Estado del rediseño visual (léeme primero)

Última actualización: **01-12-2026** (6C revisado). Rama: `diseno/creator-os-visual`. Nunca se trabaja en `main`.

Este archivo es el traspaso: cualquier cuenta de Claude Design, o cualquier Claude que haga de supervisor, retoma desde aquí sin necesitar la conversación anterior.

**¿Cuenta nueva o conversación nueva?** Empieza con el prompt de `ARRANQUE.md`.

## 1. Roles y forma de trabajo

| Quién | Qué hace |
|---|---|
| **Dueño del producto** (Duvan) | Decide, aprueba y lleva los paquetes entre las herramientas |
| **Supervisor** (Claude en Claude Code) | Analiza, escribe los briefs de cada ronda y revisa cada punto de control: diff de la lógica, sistema medido en el código y prueba en pantalla a 1440 |
| **Ejecutor** (Claude Design) | Aplica el diseño en los `.dc.html` de `archivos/` |

Reglas de trabajo:
1. **Un solo editor a la vez.** Si hay dos cuentas de Claude Design, trabajan por turnos y nunca al mismo tiempo. Cuando una se queda sin uso, deja su avance aquí (commit en esta rama o export) y la otra sigue desde el repo.
2. Cada ronda termina en un **punto de control**: el ejecutor se detiene y el supervisor revisa. Sin visto bueno no se sigue.
3. **Documentar todo es obligatorio:** cada cambio va en `NOTAS-DISENO.md` (pantalla · elemento · antes → después · por qué), y cada sesión de trabajo deja su entrada en la **Bitácora de sesiones** al final de este archivo (formato en `ARRANQUE.md`, regla 5). Si algo no está documentado, para el supervisor no existe.
4. **Solo escritorio** (1440, revisar también 1280). El celular queda para después.
5. Lógica: dentro de `Component` solo se cambian **valores de estilo y animación**, salvo las autorizaciones listadas abajo (A2, A4–A6, A8–A11). Nada de `{{ }}`, `onClick`, `<sc-if>` ni `<sc-for>` nuevos sin autorización. `support.js` no se toca.
6. Claude Design independiente (claude.ai/design) cierra el 14-12-2026 y pasa a vivir dentro de Claude. Por eso el repo es la fuente de verdad.

## 2. Dónde estamos

| Ronda | Qué | Estado |
|---|---|---|
| 1–2 | Sistema base (letra, radios, elevación, foco, movimiento) | ✅ Aprobada |
| 3 | Material, miniaturas, tarjeta de video, íconos y vacíos | ✅ Aprobada (3A, 3B, 3C) |
| 4 | Animaciones con sentido + A5 («escribiendo…» del Director) | ✅ Aprobada |
| 5 | Bandeja clara (A6), vista previa, Métricas y «menos clics» | ⚠️ **Incompleta**: llegó con el bloque viejo |
| 6A | Estilo Screen Movie en el marco general, Bandeja, Avisos y Vista previa | ✅ Estilo aprobado |
| 6B + lo que faltaba de la 5 | Estilo en toda la app, 3 botones, Métricas y 5B | ✅ Aprobado con 6 correcciones (`revisiones/REVISION-PC6B-CREATOR-OS.md`) |
| Correcciones del 6B + cambios del dueño | Guía, carga liviana, tipografía, cielo Mañana/Tarde/Noche y Facebook | ✅ Aprobado con 3 correcciones en Mis redes (`revisiones/REVISION-PC6C-CREATOR-OS.md`) + 5 más del complemento (`revisiones/REVISION-PC6C-COMPLEMENTO-CREATOR-OS.md`) |
| 6C · correcciones (Mis redes + complemento) + A12–A14 | Las 8 correcciones; Listo «solo mirar», panel del día y Métricas por red | ✅ **Aprobado** sin correcciones (`revisiones/REVISION-PC6C2-CREATOR-OS.md`) |
| Enlaces de ejemplo (A15) + contadores de humo + Mis redes alineada | Hecho en claude.ai + texto del aviso | ✅ **Aprobado y cerrado** |
| Mis redes · lo que falta de P1 (A16) | Línea de equipo, reconectar con un toque, desconectar con confirmación, vacío y error | ✅ **Aprobado** (`revisiones/REVISION-A16-MIS-REDES-CREATOR-OS.md`) |
| Mis redes · texto repetido + aviso a otras pantallas (A17) | Quitar «Todavía no está conectada»; arreglar `__coNets` | ✅ **Aprobado** (revisión en la bitácora del 02-12) |
| Mi cerebro · cerebro low-poly animado (A18) | three.js detrás de las zonas HTML | ✅ **Aprobado e integrado** en esta rama (02-12) |
| Mi cerebro · zonas, núcleo, panel y conflictos (A19–A21) | Propuesta MOUSTRO aprobada | ✅ **Aprobado e integrado** (sus P2 se corrigieron en la tanda 3) |
| Auditoría · tanda 1 (P0) | Pedir cambios con nota, Director, carruseles, Calendario y Métricas | ✅ **Aprobada** con 2 P2 que pasan a la tanda 2 (`revisiones/REVISION-AUDITORIA-TANDA1.md`). En `diseno/creator-os-ejecutor` (a708311) |
| Auditoría · tandas 2 y 3 (P1 y P2) | Mis redes, Estudio, teclado, Ayuda, 44 px, accesibilidad… | ✅ **Aprobadas** con 2 correcciones (`revisiones/REVISION-AUDITORIA-TANDA2-3.md`). En `diseno/creator-os-ejecutor` (8afaa7a) |
| Auditoría · correcciones finales | Un solo dato para «3 hábitos»; aviso de Ganadores | ✅ **Aprobadas** (`revisiones/REVISION-AUDITORIA-CORRECCIONES-FINALES.md`) |
| Redes, aprobación y publicación (A23) | B2–B7 con el modelo del motor (`datos-demo.js`) | ✅ **Cerrado** (`revisiones/REVISION-A23.md`): 7 grupos de textos confirmados, caso `fuente = 'api'` y los 2 P2 resueltos. Quedan 8 textos en PROPUESTA |
| **Auditoría de producción (02-12)** | UX, UI y funcionamiento, 15 tareas de «Laura», 509 elementos | ✅ **Cerrada en diseño.** Las 3 tandas y las correcciones están integradas en esta rama (8ab7cde). Quedan el video dental y el WhatsApp, del dueño |

El contenido actual de `archivos/` es el del artifact v16 (02-12-2026): el 6C más A12–A22 y las 3 tandas de la auditoría, integrado desde `diseno/creator-os-ejecutor` (d0ab5e5). `demo.mp4` no se versiona (`.gitignore`).

## 3. Decisiones vigentes (no se discuten de nuevo)

- **Dirección visual (ronda 6, v3): Screen Movie.**
  - Escenario negro `#000` y paneles grafito `#141414` con un hilo interior fino.
  - Botón principal blanco de radio 20 (compacto, radio 8). Aprobar en verde.
  - Inter en toda la app, con títulos en negrita apretados.
  - El color es solo luz de escena (cobalto/cian y brasa) en Mi edificio y en los vacíos.
  - La prop `accent` de la marca reemplaza el lado brasa de la luz.
  - Sin dorado, sin serif y sin grano.
  - De The Resonance: filas silenciosas de 56 px y el marco de vidrio del 3D.
  - Detalle: `direccion/RONDA-6-AZUL-CREATOR-OS.md` (el nombre del archivo es histórico).
- **A2:** la campana y la Bandeja leen una misma lista de avisos (`avisos-store.js`).
- **A4:** la Dra. Laura tiene 18.420 seguidores en Instagram en todas partes.
- **A5:** el Director muestra «escribiendo…» 1,2 s antes de responder; mientras tanto corre el hilo de luz en la barra.
- **A6:** la Bandeja tiene las pestañas **Para aprobar · Te preguntan · En camino**, y los avisos informativos van solo en la campana. Hay vista previa con reproductor.
- **Bandeja:** los **3 botones visibles**, Aprobar · Pedir cambios · Rechazar (PLAN-V2). Archivar y Eliminar en «⋯».
- ~~A7: noche por defecto~~ → **reemplazada (01-12, decisión del dueño):** Mi edificio tiene selector **Mañana · Tarde · Noche** y abre en **Mañana**.
- **Facebook** se suma a Instagram, TikTok y YouTube en Mis redes, Métricas, Ganadores y Calendario.
- Autorizaciones de lógica de estos cambios (dueño, 01-12-2026; confirmadas de nuevo en la sesión del supervisor en la nube):
  - **A8:** selector de cielo (`radiogroup`, `skyModes`), `sky` en `applySky` y Mañana por defecto.
  - **A9:** Facebook en **su propia tarjeta**: no se agrupa como «Meta». Está en `__coNets` y en los filtros de Métricas, Ganadores y Calendario.
  - **A10:** Ganadores con pestañas con logo, miniatura con play, «Ver detalles» y la portada que abre la publicación (`onSocial`).
  - **A11:** Bandeja › Te preguntan siempre con miniatura; En camino abre ese video en Estudio (`onEdit`, buscado por título con `ED_BY_TITLE`; si no hay video, abre «Tus videos»).
  - **A12** (dueño, por comentario): Bandeja › En camino › Listo: la miniatura abre la Vista previa en modo **solo mirar**, sin acciones (`ver` en los datos; `onPv` también lee Listo, pero ahí solo atiende cerrar, anterior y siguiente).
  - **A13** (dueño, por comentario): el panel del día del Calendario muestra tarjetas 9:16 con poster, play, estado y logo de la red.
  - **A14** (dueño, por comentario): en Métricas cada red muestra solo sus números (Instagram: «Alcance · 30 días» en vez de «Seguidores Facebook»).
  - **A15** (dueño, 02-12-2026): en la demo, ningún enlace saca de la app. En los 2 lugares que hoy usan `window.open` (la portada de Ganadores y la miniatura de una pieza publicada en Te preguntan) sale en su lugar el aviso del sistema: «En tu plataforma, esto abre tu publicación en <red>».
  - **A16** (dueño, 02-12-2026): Mis redes tiene la línea «qué hace tu equipo», reconectar con un toque («Reconectando…» 1,2 s), Desconectar con confirmación dentro de la tarjeta, el estado vacío y el paso de error en el modal (frames «vacio» y «error»). Textos aprobados en el brief de §4.
  - **A17** (dueño, 02-12-2026): Mis redes sin «Todavía no está conectada» en las redes sin conectar; `componentDidUpdate` sin `prevState` (support.js solo pasa `prevProps`), para que `__coNets` y el evento `co-nets` lleguen a Métricas y Ganadores.
  - **A18** (dueño, 02-12-2026): Mi cerebro tiene un fondo 3D low-poly (malla de triángulos con puntos, como `direccion/REF-CEREBRO-LOWPOLY.png`) (three.js, `archivos/cerebro3d.js`) detrás de las zonas HTML, con `select(k)` y `pulse('aprendi')` conectados a la pantalla; el SVG queda de respaldo y para «reducir movimiento». Reemplaza el video de Higgsfield de P2.
  - **A19 · A20 · A21** (dueño, 02-12-2026; propuesta y textos aprobados): Mi cerebro con zonas en su región del cerebro, núcleo «Lo que aprendí», estados en palabras, `fingerprint` en Identidad, «Completar con el Director» y «Cambiar esto» (A19); panel del núcleo con lista completa, filtro, Editar, Fijar, Olvidar con Deshacer, enseñar a mano y los interruptores «Aprender solo» y «Preguntarme antes de guardar» (A20); aviso «Aprendí» con Deshacer y conflictos en Te preguntan con el evento `co-learn-resolve` (A21). Briefs en `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`.
  - **A23** (director, aprobado por el dueño, 02-12-2026): enlaces con la opción (a) (URL o null → aviso A15) y los cambios B2–B7: red, cuenta y fecha en la tarjeta con bloqueo al aprobar; avisos de Publicado y Falló; estado Conectando; fuente y antigüedad de las métricas; riesgo de bloqueo explicado sin asustar; Desconectar olvida la sesión. Usa los estados y campos del motor. Textos como PROPUESTA hasta que el dueño los confirme. Brief en `direccion/BRIEF-A23-REDES-Y-PUBLICACION.md`.
  - **A22** (dueño, 02-12-2026; textos (PROPUESTA) de las 3 tandas de la auditoría aprobados): «Pedir cambios» con nota antes de mover la pieza; reglas del Director para «mejor video» y «¿Qué sale hoy?»; carruseles con láminas reales; miniaturas del Calendario a 1280 y en la vista de mes; «Te esperan» → «Por grabar»; Ayuda con WhatsApp del equipo y 3 preguntas frecuentes; aviso «Deja al menos una red»; «Saltar al contenido». Detalle en `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md` (g).
- **Estados vs. contadores** (supervisor, 01-12; ajustado el 02-12): la píldora de humo con punto de color y texto blanco es para los estados de una pieza o de una red, y también para los contadores de las columnas de la Bandeja (así quedó en claude.ai; se acepta). Los números grandes (Calendario, Ganadores) y el contenido con color propio (Mi cerebro) pueden ir en color.
- **Dónde se trabaja** (dueño, 02-12-2026): el proyecto vive en claude.ai (https://claude.ai/artifact/CGAYQ45DH28paFLz9yw29j); allí está la versión en vivo. **El único editor es el ejecutor del supervisor de la nube**: desde el 02-12 es la sesión «Creator OS · Ejecutor de diseño» (Duvan le puede hablar directo; el supervisor le manda instrucciones por mensajes entre sesiones). El ejecutor trabaja en la rama `diseno/creator-os-ejecutor`, publica en el artifact y avisa; el supervisor revisa e integra en `diseno/creator-os-visual`. El dueño ya no le pega briefs a Claude Design. Antes de editar, el ejecutor compara el artifact con el repo y, si no coinciden, se detiene. El supervisor revisa y sincroniza el repo.
- **Se respetan del plan del equipo (PLAN-V2):**
  - el menú de 5 íconos + «Más»;
  - los textos «Se desconectaron los discos, Mauricio» y «Subí tu reel… ✅».
- **Diferencias con PLAN-V2 decididas por el dueño** (avisar a Dilan y Sofía):
  - quedan «Estudio de video» y el chat con cada agente;
  - se quitan el dorado y los números en serif.

## 4. Lo siguiente: cerrar la demo con cliente

La auditoría de diseño está cerrada. Decisiones del dueño del 02-12:
1. **Video:** la demo usa el `demo.mp4` actual (el dueño volvió a subir el mismo archivo, sha256 253fd12c…). El P0-4 queda cerrado por decisión del dueño; el video dental queda como mejora futura.
2. **WhatsApp en Ayuda:** no va, porque el soporte no está confirmado. Se envió al ejecutor quitar esa fila.

Para **producción** (programación, no diseño): la lista f) de `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`, que incluye la fuente de íconos de 5,3 MB, videos con Range, OAuth de redes, la IA real del Director, subidas y métricas reales, y el agente de aprendizaje.

Nota: la sesión del ejecutor está cerca de su límite de contexto; para el próximo trabajo conviene abrir una sesión nueva desde esta rama.

## 4a. Histórico: tandas de la auditoría (todas entregadas y aprobadas)
- Tanda 1 (P0) a708311 · Tanda 2 (P1) 9d50285 · Tanda 3 (P2) 8afaa7a · Correcciones finales d0ab5e5. Prompts en la sección g) del informe.

## 4b. Histórico: Mi cerebro · A18 → A21 (entregado en 5b445af)

- **A18** (malla low-poly animada): brief de abajo.
- **A19, A20 y A21** (zonas y núcleo; panel para corregir y enseñar; Deshacer y conflictos): `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`, aprobados por el dueño el 02-12-2026. Cada tanda va en su propio commit; el supervisor las revisa una por una.

### A18

El dueño decidió el 02-12-2026: **sin Higgsfield**; la animación va con un marco de animación en código. Elegido: three.js, que el proyecto ya usa (0.160.0 desde jsDelivr). Brief para el ejecutor:

```
Supervisor · tanda «Mi cerebro: cerebro low-poly animado en three.js» (A18, autorizada por el dueño el 02-12-2026; reemplaza la idea del video de Higgsfield). Trabaja en archivos/Mi cerebro.dc.html y en un archivo NUEVO archivos/cerebro3d.js (más NOTAS-DISENO.md y tu bitácora). No hay textos nuevos.
QUÉ SE QUEDA IGUAL (funcionalidad): las 6 zonas tocables (botones con hover, foco y clic), el panel de la zona seleccionada con «Pregúntale al Director», la animación de «Aprendí» (learn(), evento co-learn, contador, aviso, lista y «Olvidar»), los frames de la prop frame (live, reposo, hover, abierto, aprendi, vacio y capas), el «85 % completo» y «Aprendió N cosas de ti». Todo sigue en HTML encima del fondo.
1. cerebro3d.js (mismo patrón que edificio3d.js): export async function mountBrain(el, opts) → { select(k), pulse(k), setAccent(color), destroy() }. Importa three SOLO así: import('https://cdn.jsdelivr.net/npm/three@0.160.0/+esm') (en claude.ai no se permite esm.sh). Carga diferida: se monta después de pintar la pantalla.
2. EL CEREBRO (referencia del dueño: direccion/REF-CEREBRO-LOWPOLY.png): una MALLA LOW-POLY de cerebro visto de lado, hecha de triángulos de líneas finas (THREE.LineSegments, 1 px, opacidad .35–.6) con un punto en cada vértice (THREE.Points, 2 a 3 px). Unos 250 a 400 vértices: puntos repartidos dentro de la silueta de un cerebro de perfil (hemisferio con lóbulos, cerebelo abajo atrás y tronco), triangulados con Delaunay (implementa Bowyer-Watson dentro de cerebro3d.js; no agregues librerías) y quitando los triángulos que caen fuera de la silueta. Dale volumen: cada vértice lleva una z suave (más alta al centro) para que el vaivén se vea en 3D. Color en gradiente como la referencia, adaptado al negro de Screen Movie: cobalto #2f6bff arriba y atrás → cian #5EB8FF abajo y adelante. La brasa #ff6200 (o el accent de la marca, si no es blanco) aparece solo en las chispas y en la ráfaga de «Aprendí». Fondo transparente sobre #000.
3. MOVIMIENTO (calmado, Screen Movie): los vértices flotan muy poco (ruido suave de ±1,5 % del tamaño, ciclo de 6 a 8 s), y las líneas los siguen, así que la malla «respira»; un vaivén lento de ±6° alrededor del eje vertical; y chispas: 2 o 3 pulsos de luz a la vez que viajan por las aristas, de vértice en vértice, 4 a 6 saltos, con el vértice de llegada brillando un instante (ciclo de 2 a 3 s, como pide DISENO-V2 §7).
4. CONEXIÓN CON LA PANTALLA: define en cerebro3d.js un punto 3D de anclaje por zona (identidad, contenido, voz, video, kit, aprendi), alineado con donde están hoy los nodos HTML. select(k) ilumina los vértices y las aristas cerca de esa zona (al pasar el mouse o seleccionar); pulse('aprendi') lanza una ráfaga de chispas brasa por las aristas, desde el centro hasta «Lo que aprendí». Llámalo desde learn(), al mismo tiempo que la animación de hoy.
5. RESPALDO Y CALIDAD: el dibujo SVG actual del cerebro se queda debajo y se ve hasta que el 3D esté listo (el canvas aparece con opacity 0 → 1 en 400 ms y entonces el SVG baja a opacity .25 o menos, con las líneas de conexión entre zonas si existen). Si falla WebGL o el import, queda el SVG como hoy. Con «reducir movimiento»: se pinta un solo cuadro quieto, sin bucle. setPixelRatio(Math.min(devicePixelRatio, 1.5)); el bucle se pausa con la pestaña oculta (visibilitychange) y fuera de pantalla (IntersectionObserver); destroy() libera geometría, material y renderer al salir de la pantalla.
6. NO uses pointer-events en el canvas: los clics van a las zonas HTML.
Verifica a 1440 y 1280: el 3D se ve detrás y las 6 zonas siguen tocables (clic y teclado), el panel abre, «Aprendí» dispara la ráfaga y el aviso, con «reducir movimiento» queda quieto, el respaldo funciona (simula el fallo del import), 0 errores, sin desbordes, y al salir de Mi cerebro y volver no hay fugas (el canvas anterior se destruye). Anota la carga: tiempo hasta ver el 3D.
Entrega: compara antes el sha256 de Mi cerebro.dc.html del artifact contra diseno/creator-os-visual. Publica en el artifact los 2 archivos (cerebro3d.js es nuevo: va en files como project/archivos/cerebro3d.js), anota en NOTAS-DISENO.md bajo «Mi cerebro · cerebro de partículas (A18)», agrega tu entrada a la Bitácora de ESTADO.md, haz commit y push en diseno/creator-os-ejecutor (actualízala antes a lo último de diseno/creator-os-visual) y avísale a Duvan.
```

(A17 quedó aprobado; ver la bitácora del 02-12.) (A16 quedó aprobado: `revisiones/REVISION-A16-MIS-REDES-CREATOR-OS.md`.) (A15 quedó cerrado; su brief está en el historial de git.) Para el registro, abajo queda el prompt de la tanda 6C, ya cumplida:

```
Supervisor · 6C: APROBADO CON CAMBIOS. Las 6 correcciones del 6B quedaron muy bien: la guía aparece y ya no se descarga video al abrir. El dueño confirmó Mañana por defecto y Facebook en su propia tarjeta (A8–A11 en ESTADO.md). Haz SOLO esto:
MIS REDES
1. «Todavía no está conectada» sale en las 4 tarjetas, incluso en las conectadas (TikTok y Facebook) y en Instagram, a la que hay que volver a entrar. Debe salir SOLO en la tarjeta sin conectar (YouTube). Causa: dentro de <sc-if value="{{ c.noAccount }}"> hay un </div> de más justo después del ícono «person»; quítalo.
2. A 1280 el nombre «YouTube» se corta («YouT…») por el ícono de persona de la derecha. El nombre de la red nunca se corta: achica o quita ese ícono.
3. «Volver a entrar» es un botón ámbar relleno. Pásalo al botón principal blanco del sistema (#fff, texto #000, radio 20). El aviso «Tu sesión se cerró…» se queda en ámbar.
COMPLEMENTO
4. SELECTOR DE CIELO: el aviso de entrada «Se desconectaron los discos, Mauricio» queda encima de Mañana · Tarde · Noche entre los 2,5 y los 7 s, y en ese rato el clic no funciona. Mueve el selector a la esquina SUPERIOR IZQUIERDA del marco del 3D. El aviso se queda donde está.
5. EN CAMINO: hoy toda portada abre Estudio en v2. Busca el video por título («Caso real: la sonrisa de Ana» → v3). Si la pieza no tiene video en Estudio (por ejemplo «¿Duele el blanqueamiento?»), abre la lista «Tus videos».
6. MAYÚSCULAS ESCRITAS EN EL TEXTO → minúscula inicial:
   - Ganadores: «Medidas», «Ganadores», «No pegaron», «Ganadores · 6», y la métrica de cada tarjeta «me gusta», «vistas» y «reacciones».
   - Estudio: «Video 02», «Línea de tiempo», «En vivo», «Editando».
   - Avisos: «Qué hizo tu equipo» (con tilde).
   - Chat Agente: «Lista de tareas».
   - Calendario: «Lun» … «Dom».
7. ETIQUETAS DE ESTADO que todavía tienen el texto de color: Calendario («Aprobar», «Publicado», «Listo»), Mis redes («Conectada», «Vuelve a entrar», «Sin conectar») y el editor de Estudio («Editando»). Todas pasan a píldora de humo rgba(255,255,255,.10), punto de 6 px del color del estado y TEXTO BLANCO 12/600.
8. MENORES:
   - tsType de la prop cielo: 'manana'|'tarde'|'noche'.
   - Mi cerebro: el «85 %» (44 px) con letter-spacing -0.05em.
   - Métricas, pestaña Instagram: la tarjeta «Seguidores Facebook» dice −162; cámbialo a +285, para que coincida con la pestaña Facebook (380 − 95).
Verifica a 1440 y 1280 (sin desbordes, teclado y «reducir movimiento»). Anota todo en NOTAS-DISENO.md bajo «6C · correcciones» y agrega tu entrada en la Bitácora de sesiones de ESTADO.md. Al terminar, exporta el handoff y detente.
```

~~Pendiente de decisión del dueño: los enlaces de ejemplo~~ → decidido el 02-12: aviso en la demo (A15, tanda de arriba).

## 5. Después de la 6B (pendientes conocidos)

### Pendientes pedidos por el dueño (01-12-2026), para después de cerrar el 6B

**P1 · Rediseño de Mis redes + Facebook** · *avance 01-12: Facebook ya está en las 4 pantallas. **El dueño decidió NO agrupar como «Meta»**: Facebook va en su propia tarjeta (A9). Del rediseño falta la línea «qué hace tu equipo con ella», reconectar con un toque, y los vacíos y errores claros*
- Agregar **Facebook** junto a Instagram, TikTok y YouTube. Métricas ya muestra «Seguidores Facebook» y, según PLAN-V2 (Fase 2), la app de Meta ya cubre Instagram y Facebook.
- Dirección inicial:
  - Instagram y Facebook se agrupan como **«Meta»**: una sola conexión con dos cuentas, cada una con su estado.
  - Cada red muestra su estado (Conectada · Hay que volver a entrar · Conectar) y, en una línea, **qué hace tu equipo con ella** («publicamos y medimos», «solo medimos»).
  - **Reconectar con un toque.**
  - Vacío y error claros.
  - Estilo Screen Movie, con los logos oficiales en SVG (mismo componente que Ganadores y Calendario).
- Toca lógica (una red nueva en los datos de la demo) → autorización aparte, como «ux:».

**P2 · Mi cerebro: animación más realista** → *el 02-12 el dueño descartó Higgsfield; se hace en código con three.js (A18, §4). Lo de abajo es la idea original.*
- Idea: un **video en bucle de un cerebro realista** generado con Higgsfield: luminoso, en la paleta de Screen Movie (fondo negro, luz cobalto/cian de un lado y brasa del otro). Encima, **la información como interfaz HTML**: las 6 zonas (Identidad, Contenido, Voz, Video, Kit visual y Lo que aprendí) como puntos tocables sobre el cerebro, el «85 % completo» y «Aprendió 23 cosas de ti».
- Reglas:
  - La información **nunca va dentro del video**: queda en HTML, para que se pueda leer, tocar, traducir y actualizar.
  - El video es solo fondo: liviano (≤ 1,5 MB, webm o mp4 de 6–10 s en bucle perfecto), se carga solo en Mi cerebro y trae su imagen fija.
  - Con «reducir movimiento», solo la imagen fija.
  - Los puntos se alinean con zonas reales del cerebro del video (marcar coordenadas por zona).
  - Mejorar UI/UX: al tocar una zona se abre un panel lateral con qué sabe el equipo de esa zona y qué falta, en una línea cada cosa.
- **Generar con Higgsfield consume créditos de tu cuenta:** el supervisor prepara el prompt y el costo estimado, y genera solo con tu visto bueno. Después se pasa el video a Claude Design, junto con el diseño de la capa de información.
- ~~Mi edificio: flechas y zoom~~ → **hechos en el 6A** (pedidos por el dueño en comentarios; `h3d.nav()` en `edificio3d.js`). Funcionan.
- **Versión celular** (por ejemplo, el aviso de entrada que tapa el encabezado a 390 px).
- **Al programar en la plataforma real:**
  - cargar el 3D después de mostrar la pantalla (meta del equipo: menos de 2 s);
  - la fuente Material Symbols con todos los ejes pesa **5,4 MB** desde Google Fonts y es lo más pesado de la carga real: usar SVG o pedir solo los íconos que se usan (`&icon_names=`);
  - las miniaturas como imágenes, no como `<video>`;
  - el reproductor conectado a los videos reales.
- Avisar al equipo de las diferencias con PLAN-V2 (§3).

## 6. Mapa de esta carpeta

| Ruta | Qué es |
|---|---|
| `archivos/` | Los `.dc.html` (pantallas), `edificio3d.js`, `avisos-store.js`, `support.js` (runtime, no se toca) y `demo.mp4` |
| `NOTAS-DISENO.md` | Bitácora de Claude Design: todos los cambios por ronda |
| `README-HANDOFF.md` | El README original del paquete de Claude Design (tokens viejos y mapa de pantallas) |
| `direccion/` | Brief v2 (`SUPERVISION-…`), auditoría, dirección de la ronda 3 (`REFERO-…`), rondas 4, 5 y 6, prompt base y las dos referencias de estilo |
| `revisiones/` | Veredictos del supervisor por punto de control (PC1 → 6B) |
| `MEMORIA-SUPERVISOR.md` | Memoria consolidada del supervisor (quién es quién, cómo revisar, historia de decisiones). Para quien retome como supervisor |
| `ARRANQUE.md` | Prompt para que otra cuenta o conversación retome, con la regla de documentación y cómo usar la skill MOUSTRO |

## 7. Cómo revisa el supervisor (para quien lo reemplace)
1. Comparar `archivos/` contra el commit anterior.
2. Extraer el script de `Component` con una expresión regular: la etiqueta es `<script type="text/x-dc" data-dc-script …>`, no `<script data-dc-script`. Revisar que solo cambien valores de estilo, salvo lo autorizado.
3. Contar `on*`, `<sc-if>` y `<sc-for>` en la plantilla.
4. Medir en el código: tamaños de letra, radios, fuentes, `style-focus-visible` en todos los botones, `transition: all`, colores fuera de los tokens.
5. Servir la carpeta y probar a 1440 y 1280: desbordes, foco con teclado, «reducir movimiento» y las tareas principales (aprobar, pedir ideas, ver el calendario).
6. Dejar el veredicto en `revisiones/` (aprobado / con cambios / rehacer) y el bloque para pegarle a Claude Design.


## Bitácora de sesiones

Cada sesión de trabajo, de cualquier cuenta, agrega su entrada aquí, la más reciente abajo. Formato en `ARRANQUE.md`, regla 5.

### 2026-12-01 · Supervisor (Claude Code) · 6B revisado
- Hecho: revisión del 6B (aprobado con 6 correcciones, incluida la tipografía fiel a Screen Movie); imágenes fijas del video en `archivos/posters/`; pendientes P1 (Mis redes + Facebook) y P2 (Mi cerebro con Higgsfield); `ARRANQUE.md`.
- A medias o pendiente: las 6 correcciones del 6B (prompt en §4).
- Decisiones o propuestas nuevas: ninguna fuera de la revisión.
- Archivos tocados: `ESTADO.md`, `ARRANQUE.md`, `revisiones/REVISION-PC6B-CREATOR-OS.md`, `archivos/posters/`.
- Siguiente paso exacto: Claude Design hace las 6 correcciones del §4 y exporta; el supervisor revisa.

### 2026-12-01 16:30 · Supervisor (Claude Code) · revisión 6C
- Hecho: revisión del paquete `handoff_creator_os_actual` (correcciones del 6B + 6 cambios del dueño). Las 6 correcciones del 6B se cumplieron (guía visible, 293 KB al abrir, sin anillo, atajos, lienzos y tipografía). Se pasaron a `NOTAS-DISENO.md` los cambios del dueño que faltaban. Paquete subido.
- A medias o pendiente: 3 correcciones en Mis redes (§4); decisión sobre los enlaces de ejemplo.
- Decisiones o propuestas nuevas: A7 reemplazada por Mañana/Tarde/Noche (Mañana por defecto), por decisión del dueño; Facebook sumado.
- Archivos tocados: `archivos/` (todo el paquete), `NOTAS-DISENO.md`, `README-HANDOFF.md`, `ESTADO.md`, `revisiones/REVISION-PC6C-CREATOR-OS.md`.
- Siguiente paso exacto: Claude Design hace las 3 correcciones de Mis redes (prompt en §4) y exporta; el supervisor revisa.

### 2026-12-01 · Supervisor (Claude Code, nube) · complemento de la revisión 6C
- Hecho:
  - Revisé el mismo paquete en paralelo, sin saber que la 6C ya estaba subida. Al subir lo vi; mantuve la 6C y agregué `revisiones/REVISION-PC6C-COMPLEMENTO-CREATOR-OS.md` con lo que la 6C no tenía.
  - Lo nuevo: el aviso de entrada tapa el selector de cielo; En camino abre el video equivocado; MAYÚSCULAS escritas en el texto (la 6C solo midió el CSS); estados con texto de color en Calendario y Mis redes; «−162»; el 85 %. También la causa exacta de la corrección 1: un `</div>` de más.
  - El dueño confirmó Mañana por defecto y **Facebook en su propia tarjeta, sin «Meta»**. Quedaron registradas A8–A11.
  - El prompt del §4 une las 3 correcciones de la 6C con las 5 del complemento.
- A medias o pendiente: las 8 correcciones del §4 y la decisión sobre los enlaces de ejemplo (sigue abierta).
- Decisiones o propuestas nuevas: A8–A11 (§3). Para la plataforma: la fuente de íconos de 5,4 MB.
- Archivos tocados: `ESTADO.md`, `MEMORIA-SUPERVISOR.md`, `revisiones/REVISION-PC6C-COMPLEMENTO-CREATOR-OS.md`.
- Siguiente paso exacto: Duvan le pega a Claude Design el prompt del §4 (o solo los puntos 4–8 si ya mandó el del 6C). **Que un solo supervisor revise el próximo handoff**, para no duplicar.

### 2026-12-01 · Claude Design (cuenta nueva) · 6C
_Copiada por el supervisor desde el `README.md` del paquete, porque `ESTADO.md` no viene en el handoff._
- Hecho:
  - Retomé desde `handoff_creator_os_actual` y anoté en `NOTAS-DISENO.md` los cambios del dueño posteriores al 6B.
  - Corregí 3 detalles a 1280: el ícono «sync» de Mis redes, el fondo de «Replicar…» y el foco de las filas de Métricas.
  - Por comentarios del dueño: Listo abre la Vista previa (solo mirar), el panel del día del Calendario muestra tarjetas de video, y Métricas › Instagram ya no muestra Facebook.
  - Apliqué las 8 correcciones del 6C y el complemento, menos el «−162», que ya no aplica.
- Verificado a 1440 y 1280. El foco y «reducir movimiento», solo en el código.
- Export: `handoff_creator_os_actual` (6C), 01-12 23:55.

### 2026-12-02 · Supervisor (Claude Code, nube) · revisión de la entrega del 6C
- Hecho:
  - Revisé el paquete del 01-12 23:55 (el zip se llamaba «Formulario para decidir tareas (1).zip»). Antes comprobé que no hubiera otra revisión en la rama.
  - Las 8 correcciones están comprobadas en el navegador: selector libre de 1 a 13 s, En camino en los dos casos, 0 MAYÚSCULAS visibles, Mis redes con 1 solo «Todavía no está conectada», 0 desbordes a 1440 y 1280, y foco con teclado real en la miniatura de Listo.
  - Veredicto: **APROBADO**. Registré A12–A14 y la regla de estados vs. contadores (§3). Subí el paquete y su `NOTAS-DISENO.md`.
- A medias o pendiente: la decisión del dueño sobre los enlaces de ejemplo, y elegir la próxima tanda (§4).
- Decisiones o propuestas nuevas: los contadores y números de color se quedan; la píldora de humo es solo para estados.
- Archivos tocados: `archivos/`, `NOTAS-DISENO.md`, `ESTADO.md`, `revisiones/REVISION-PC6C2-CREATOR-OS.md`.
- Siguiente paso exacto: Duvan elige una opción del §4 y el supervisor escribe el brief.

### 2026-12-02 · Supervisor (Claude Code, PC de Duvan) · traspaso
- Hecho: me sincronicé con la rama (incluidas la 6C complemento y la PC6C2). El dueño decidió que **el supervisor activo es la sesión en la nube**. El supervisor del PC queda en pausa y no revisa ni sube nada mientras no se lo pidan.
- A medias o pendiente: ninguno de mi parte.
- Decisiones o propuestas nuevas: ninguna.
- Archivos tocados: `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el dueño elige la tanda del §4 con el supervisor en la nube.

### 2026-12-02 · Supervisor (Claude Code, nube) · brief «Enlaces de ejemplo»
- Hecho: el dueño eligió la opción (a). Revisé el código: solo 2 `window.open` (Ganadores `onSocial` y Te preguntan en el marco general); Métricas arma la URL pero no la usa en pantalla. Registré A15 y dejé el prompt en §4.
- A medias o pendiente: la tanda en Claude Design.
- Decisiones o propuestas nuevas: A15. Texto del aviso: «En tu plataforma, esto abre tu publicación en <red>» (aprobado por el dueño al pegar el brief).
- Archivos tocados: `ESTADO.md`.
- Siguiente paso exacto: Duvan le pega a Claude Design el prompt del §4; el supervisor de la nube revisa el handoff.

### 2026-12-02 · Supervisor (Claude Code, nube) · 3D en el proyecto movido a claude.ai
- Hecho: el dueño movió el proyecto de Claude Design a claude.ai (https://claude.ai/artifact/CGAYQ45DH28paFLz9yw29j) y el 3D dejó de cargar. Causa: `edificio3d.js` importaba three.js desde `esm.sh`, un dominio que claude.ai bloquea (el informe de la mudanza lo marca como «external_blocked»). Cambié las 3 importaciones a jsDelivr: `three@0.160.0/+esm` y los dos `examples/jsm/…/+esm`, que usan la misma copia de three. Publicado en el proyecto (`archivos/` y `handoff_creator_os_actual/archivos/`) y en el repo.
- Regla nueva: en claude.ai, los scripts externos solo pueden venir de cdnjs, jsDelivr, unpkg, cdn.tailwindcss.com o code.jquery.com, con versión exacta. Nada de `esm.sh`.
- Archivos tocados: `archivos/edificio3d.js`, `ESTADO.md`.
- Siguiente paso exacto: el dueño confirma que el 3D carga; después, la tanda A15 del §4.

### 2026-12-02 · Supervisor (Claude Code, nube) · A15 hecho en claude.ai + editor único
- Hecho:
  - Mi subagente ejecutor aplicó A15, pero no publicó porque en claude.ai ya había otra versión (Claude Design dentro del proyecto). El dueño decidió quedarse con la de claude.ai y que de ahora en adelante el único editor sea el subagente.
  - Revisé la versión de claude.ai: 0 `window.open`. El aviso sale en Ganadores y en Te preguntan (publicada), la pieza por aprobar abre la vista previa, 0 páginas nuevas, 0 desbordes y 0 errores a 1440 y 1280.
  - Extras que se aceptan: contadores de la Bandeja, «Jue · 7:00 pm», «Enviado al Director» y `askLabel` en píldora de humo. Mis redes: tarjetas alineadas con subgrid y botones de 44 px (comentario del dueño).
  - Sincronicé al repo Avisos, Creator OS v2, Ganadores, Mis redes y `NOTAS-DISENO.md`. Descarté la versión del subagente.
- A medias o pendiente: el texto del aviso dice «En tu plataforma esto abre tu publicación». El aprobado es «En tu plataforma, esto abre tu publicación en <red>». Se lo pedí al subagente.
- Decisiones o propuestas nuevas: el editor único (§3) y el ajuste de estados vs. contadores (§3).
- Archivos tocados: `archivos/` (4), `NOTAS-DISENO.md`, `ESTADO.md`.
- Siguiente paso exacto: el subagente corrige el texto del aviso en claude.ai y en el repo; el supervisor revisa.

### 2026-12-02 · Supervisor (Claude Code, nube) · A15 cerrado + ejecutor en sesión aparte
- Hecho:
  - El subagente corrigió el texto del aviso a «En tu plataforma, esto abre tu publicación en <red>» (Ganadores con `NETS[cur].name`; Te preguntan «… en Instagram») y lo publicó en claude.ai. Revisé el diff: son solo esas 2 líneas más `NOTAS-DISENO.md`. Verificado a 1440 y 1280 con mouse y teclado. **A15 aprobado y cerrado.**
  - Creé la sesión «Creator OS · Ejecutor de diseño», que ya tiene su rama `diseno/creator-os-ejecutor`. Desde ahora es el único editor. El subagente dentro del chat del supervisor queda retirado.
  - Canal supervisor → ejecutor: la tarea programada a demanda «Supervisor → Ejecutor Creator OS», que mete el texto en su sesión. El mensaje directo entre sesiones no está permitido desde la nube. Canal ejecutor → supervisor: commit en su rama + su entrada en esta bitácora + aviso a Duvan.
- Siguiente paso exacto: Duvan elige la próxima tanda; el supervisor escribe el brief y se lo manda al ejecutor por la tarea programada.

### 2026-12-02 · Supervisor (Claude Code, nube) · brief «Mis redes · P1» (A16)
- Hecho:
  - Revisé el código de Mis redes: «Volver a entrar» abría el flujo de 3 pasos; «Desconectar» no pedía confirmación; no había ni vacío ni error.
  - El dueño eligió esta tanda, decidió que todas las redes «publican y miden» y aprobó los 6 textos.
  - Registré A16 y escribí el brief en §4. Se lo mandé al ejecutor por la tarea programada.
- Siguiente paso exacto: el ejecutor entrega en `diseno/creator-os-ejecutor`; el supervisor revisa e integra.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Mis redes · lo que faltaba de P1 (A16)
- Hecho: línea «qué hace tu equipo» en las 4 redes; reconectar con un toque («Reconectando…», 1,2 s); Desconectar con confirmación dentro de la tarjeta (foco en Cancelar, Esc); panel vacío y paso de error del modal, con las opciones `vacio` y `error` en la prop `frame`. Textos exactos del brief. Antes de editar, el sha256 de `Mis redes.dc.html` en el artifact coincidía con el de `diseno/creator-os-visual` (b9fce4a).
- A medias o pendiente: nada del brief. En el celular no se probó (solo escritorio).
- Decisiones o propuestas nuevas: ninguna. La confirmación abierta hace más altas las 4 tarjetas (subgrid): se acepta para mantenerlas alineadas.
- Archivos tocados: `archivos/Mis redes.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa la rama `diseno/creator-os-ejecutor` y el artifact.

### 2026-12-02 · Supervisor (Claude Code, nube) · revisión A16 (Mis redes)
- Hecho:
  - Revisé la entrega del ejecutor (`3fa08e3`): diff solo A16, artifact idéntico a la rama, flujos probados con teclado a 1440 y 1280 y con «reducir movimiento». **Aprobado.**
  - Integré `diseno/creator-os-ejecutor` en `diseno/creator-os-visual` (fast-forward).
- Pendiente nuevo (ya pasaba antes): los cambios de Mis redes no llegan a `__coNets` dentro de la app, así que Métricas y Ganadores no se enteran.
- Propuesta al dueño: quitar «Todavía no está conectada» en las redes sin conectar (repite la idea).
- Siguiente paso exacto: el dueño decide la propuesta y la próxima tanda.

### 2026-12-02 · Supervisor (Claude Code, nube) · brief A17
- Hecho:
  - El dueño aprobó quitar «Todavía no está conectada» y arreglar el fallo de Métricas.
  - Causa encontrada: `support.js` llama a `componentDidUpdate(prevProps)` sin el estado anterior, y Mis redes comparaba `ps.nets` (siempre undefined), así que `publish()` nunca corría. Es la única pantalla con ese patrón.
  - Escribí el brief en §4 y se lo mandé al ejecutor.
- Siguiente paso exacto: el ejecutor entrega en su rama; el supervisor revisa e integra.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Mis redes · texto repetido y aviso a otras pantallas (A17)
- Hecho: quité «Todavía no está conectada» junto al avatar vacío; cambié `componentDidUpdate` para que `publish()` corra de verdad (antes `ps` llegaba indefinido) y Métricas y Ganadores se enteren de conectar, reconectar y desconectar. Antes de editar, el sha256 de `Mis redes.dc.html` en el artifact coincidía con el de la rama (e0f2f043…). Probado dentro de la app a 1440 y 1280.
- A medias o pendiente: nada del brief.
- Decisiones o propuestas nuevas: ninguna.
- Archivos tocados: `archivos/Mis redes.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa la rama `diseno/creator-os-ejecutor` y el artifact.

### 2026-12-02 · Supervisor (Claude Code, nube) · revisión A17 — APROBADO
- Hecho:
  - Revisé la entrega del ejecutor (`526e7e5`). El diff son exactamente 2 líneas de `Mis redes.dc.html` (quitar el texto; `componentDidUpdate` con `_pubNets`), más NOTAS y la bitácora. El artifact es idéntico a la rama (sha256 `5ecd462d…`).
  - Probado dentro de la app, a 1440 y 1280:
    - reconectar Instagram cambia `__coNets.instagram` a 'ok' y Métricas deja de mostrar el aviso ámbar;
    - desconectar TikTok cambia `__coNets.tiktok` a 'off', y en Métricas y Ganadores aparece «Conectar TikTok»;
    - conectar YouTube con el flujo de 3 pasos hace aparecer su pestaña en Ganadores;
    - 0 «Todavía no está conectada», 0 errores y 0 desbordes.
  - Integré la rama del ejecutor (fast-forward).
- Siguiente paso exacto: el dueño elige la próxima tanda (versión celular o Mi cerebro con Higgsfield).

### 2026-12-02 · Supervisor (Claude Code, nube) · P2 (Higgsfield) y agente de aprendizaje
- **P2 · Mi cerebro con Higgsfield:**
  - El dueño aprobó unos 132 créditos: 4 por la imagen fija (2 opciones de GPT Image 2.6, 2K, 16:9) y unos 128 por el video de 8 s (Seedance 2.5, 1080p, sin audio, que empieza y termina en la imagen elegida, para un bucle perfecto).
  - **Bloqueado:** Higgsfield rechazó la generación porque la cuenta está en el plan gratuito, y ese modelo exige el plan Basic o superior aunque haya créditos (10.846). Le pasé al dueño las opciones de plan.
  - No se gastó ningún crédito.
- **Agente de aprendizaje:**
  - En `main` ya hay un prototipo que funciona (en `plataforma/creator-os.html`: `APR_RE` → `aprender()` → `aprendido`, máximo 60; `aprTxt` pasa las 30 últimas a los agentes; tarjeta con «Olvidar esto»).
  - El `ESTADO.md` de `main` todavía lo da como «no creado: ¿entra en la v1?».
  - Escribí `direccion/AGENTE-APRENDIZAJE-DISCUSION.md` con 8 preguntas para la sesión «Creator OS plataforma de Dylan» y se la mandé.
- Siguiente paso exacto: el dueño decide el plan de Higgsfield, y la sesión de la plataforma responde las 8 preguntas.

### 2026-12-02 · Supervisor (Claude Code, nube) · brief A18 (Mi cerebro en three.js)
- Hecho:
  - El dueño descartó Higgsfield y pidió un marco de animación. Elegí three.js: ya está en el proyecto, misma versión y mismo CDN, y no suma dependencias.
  - Revisé Mi cerebro: SVG, 6 zonas, panel, `learn()` y `co-learn`, frames.
  - Brief en §4: cerebro de partículas en `cerebro3d.js` detrás de las zonas, SVG de respaldo, «reducir movimiento» con un cuadro quieto, pausa fuera de pantalla. Se lo mandé al ejecutor.
- Siguiente paso exacto: el ejecutor entrega en su rama; el supervisor revisa (sobre todo zonas tocables, respaldo, rendimiento y fugas).

### 2026-12-02 · Supervisor (Claude Code, nube) · A18 ajustado a la referencia low-poly
- El dueño mandó una referencia (cerebro low-poly de triángulos con puntos, violeta → turquesa). La guardé en `direccion/REF-CEREBRO-LOWPOLY.png`.
- Cambié los puntos 2 y 3 del brief: malla Delaunay de 250 a 400 vértices dentro de la silueta, en gradiente cobalto → cian; brasa (o el accent) solo en las chispas y en «Aprendí»; respiración de los vértices, vaivén de ±6° y pulsos que saltan por las aristas. El resto del brief (funcionalidad, respaldo SVG, reducir movimiento, rendimiento) queda igual.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Mi cerebro low-poly (A18)
- Hecho: cerebro low-poly animado (255 vértices, 689 aristas, Delaunay propio) en `cerebro3d.js` y su conexión en `Mi cerebro.dc.html`: la malla respira, chispas brasa por las aristas, la zona seleccionada ilumina la malla y «Aprendí» lanza una ráfaga. El SVG queda de respaldo. Antes de editar, el sha256 de `Mi cerebro.dc.html` en el artifact coincidía con el de la rama (e92ad796…).
- A medias o pendiente: nada del brief. No probé celular ni una GPU real (solo WebGL por software).
- Decisiones o propuestas nuevas: bajé de 330 a 255 vértices (dentro del rango 250–400) porque con más se veía más denso que la referencia.
- Archivos tocados: `archivos/Mi cerebro.dc.html`, `archivos/cerebro3d.js` (nuevo), `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa la rama `diseno/creator-os-ejecutor` y el artifact; el dueño valida el look contra la referencia.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Mi cerebro 3D, más grande y con zoom (pedido del dueño)
- Hecho: por pedido directo del dueño, el cerebro es más grande, con volumen real (cáscara de dos capas y niebla) y se puede girar, hacer zoom y mover; los nodos HTML siguen al cerebro y el doble clic reinicia la vista. Probado a 1440 y 1280. Publicado en el artifact (versión 8).
- Pedido del dueño (choca con A18 punto 6, «sin pointer-events en el canvas»): el canvas ahora recibe el arrastre y la rueda. Los clics en las zonas siguen siendo HTML.
- A medias o pendiente: respondí en el hilo del comentario «botón de chat» proponiendo «Chatear con el agente»; espera el visto bueno de Duvan al texto y a la acción. Sin probar en celular.
- Archivos tocados: `archivos/cerebro3d.js`, `archivos/Mi cerebro.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa la rama `diseno/creator-os-ejecutor`.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Mi cerebro: sin aro, 360°, más 3D, zoom sin dispersión (pedido del dueño)
- Hecho: por pedido directo del dueño quité el aro blanco de la pantalla viva, el cerebro gira 360° libre, tiene caras translúcidas con luz y sombra (más 3D) y los iconos de zona se compactan hacia el centro al hacer zoom; los de atrás se atenúan. Probado a 1440 y 1280. Publicado en el artifact.
- A medias o pendiente: el botón de chat del comentario espera el visto bueno de Duvan al texto «Chatear con el agente». Sin probar en celular ni con GPU real.
- Archivos tocados: `archivos/cerebro3d.js`, `archivos/Mi cerebro.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa la rama `diseno/creator-os-ejecutor`.

### 2026-12-02 · Supervisor (Claude Code, nube) · evaluación de Mi cerebro (MOUSTRO, Operar)
- Hecho: evalué Mi cerebro en pantalla y escribí la propuesta en `direccion/MI-CEREBRO-PROPUESTA.md`.
  - 9 problemas, entre ellos: «✕» borra sin Deshacer; «Y 19 cosas más» no se puede tocar; no se puede enseñar ni corregir a mano; «Lo que aprendí» como zona confunde; fracciones crípticas; el chip parece botón y no lo es; el ícono de Identidad no dice identidad.
  - Propuesta A, agente automático con mando: aviso con Deshacer; núcleo central; reglas dentro de cada zona; panel con Editar, Fijar y Olvidar; enseñar a mano; 2 interruptores; conflictos en Te preguntan.
  - Propuesta B, zonas en su región real del cerebro, con `fingerprint` para Identidad, estados en palabras, «Completar con el Director» y «Cambiar esto».
- Pendiente: el visto bueno del dueño a la propuesta y a los textos (§5 del documento). Orden sugerido de tandas: A19 → A20 → A21, después de A18.

### 2026-12-02 · Supervisor (Claude Code, nube) · A19–A21 aprobados y enviados
- El dueño aprobó `direccion/MI-CEREBRO-PROPUESTA.md` y sus textos. Escribí los 3 briefs en `direccion/BRIEFS-A19-A21-MI-CEREBRO.md`, registré A19–A21 en §3 y se los mandé al ejecutor para hacerlos en fila después de A18, con un commit por tanda.
- Siguiente paso exacto: el ejecutor entrega A18, A19, A20 y A21; el supervisor revisa cada commit.

### 2026-12-02 · Ejecutor (Claude Code, nube) · A19 · zonas en su región, núcleo y estados en palabras
- Hecho: zonas en su región anatómica, como círculos de vidrio de 44 px sobre vértices de la malla; «Lo que aprendí» pasa a núcleo de 56 px con pulso; `fingerprint` en Identidad; estados «Completo» / «Falta 1 cosa» / «Faltan N cosas»; chip convertido en botón; panel de zona con «Lo que me enseñaste», «Completar con el Director» y «Cambiar esto» (chat con texto escrito, sin enviar). Antes de editar, el sha256 del artifact coincidía con el de la rama en `Mi cerebro.dc.html`, `cerebro3d.js`, `Creator OS v2.dc.html` y `avisos-store.js`.
- A medias o pendiente: A20 y A21 (siguen en fila). Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: variantes gramaticales de textos aprobados («Faltan N cosas», frases del chat por zona), listadas en NOTAS.
- Archivos tocados: `archivos/Mi cerebro.dc.html`, `archivos/cerebro3d.js`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: A20.

### 2026-12-02 · Ejecutor (Claude Code, nube) · A20 · panel del núcleo
- Hecho: panel «Lo que aprendí de ti» con campo para enseñar a mano, las 23 reglas con filtro (radiogroup), origen, Editar / Fijar / Olvidar con Deshacer de 5 s, menú «⋯» con los 2 interruptores, núcleo «En pausa», regla pendiente con «Preguntarme antes de guardar» y los frames `vacio-aprendi` y `error-guardar`. Antes de editar, `Mi cerebro.dc.html` coincidía con la rama (el artifact ya tenía A19).
- A medias o pendiente: A21 (sigue en fila). Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: PROPUESTA de texto «¿Guardo esto?» (regla pendiente) y etiquetas de lectores de pantalla «Guardar», «Filtrar por zona», «Editar»; datos de ejemplo (23 reglas) listados en NOTAS.
- Archivos tocados: `archivos/Mi cerebro.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: A21.

### 2026-12-02 · Ejecutor (Claude Code, nube) · A21 · Deshacer al aprender y conflictos
- Hecho: aviso «Aprendí: … · Deshacer» de 5 s en Mi cerebro y en el marco general (cola `__coBrainQueue` si Mi cerebro no está abierto); conflicto «Usa emojis» frente a «Sin emojis» como pregunta en Te preguntan y aviso en la campana (`avisos-store.js`), con [La nueva] / [La de antes], evento `co-learn-resolve` y frame `conflicto`; estado de Mi cerebro que sobrevive al cambiar de pantalla. Antes de editar, los 4 archivos coincidían con la rama (el artifact ya tenía A19 y A20).
- A medias o pendiente: nada del brief. Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: la respuesta a un conflicto desde Te preguntan no se puede deshacer; texto de demo «Anotado ✨» del Director (propuesta); detalles en NOTAS.
- Archivos tocados: `archivos/Mi cerebro.dc.html`, `archivos/Creator OS v2.dc.html`, `archivos/avisos-store.js`, `archivos/cerebro3d.js`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa los 3 commits (A19, A20, A21) en `diseno/creator-os-ejecutor`.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Auditoría tanda 1 · P0 (A22)
- Hecho: «Pedir cambios» con nota (tarjeta y Vista previa; la nota llega a En camino y a Mi cerebro con su origen); el Director responde bien «mejor video» y «qué sale hoy»; 6 láminas reales en los 2 carruseles con portada sin ▶; Vista previa de carrusel sin botones cortados y con las flechas de pieza arriba; miniaturas del Calendario a 1280 y en el mes; «C_whatsapp» fuera. Antes de editar, el sha256 de los archivos coincidía con el de la rama (5b445af).
- A medias o pendiente: P0-4 (video y posters de clínica dental) depende del dueño. Tandas 2 y 3 sin hacer, a la espera del supervisor. Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: textos PROPUESTA («Hoy sale…», «Ver calendario», «buscando ideas») y las láminas de ejemplo, todo listado en NOTAS; «Enviar» con la nota vacía no envía.
- Archivos tocados: `archivos/Creator OS v2.dc.html`, `archivos/Vista previa.dc.html`, `archivos/Calendario.dc.html`, `archivos/Metricas.dc.html`, `archivos/Mi cerebro.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de la tanda 1.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Auditoría tanda 2 · P1 (A22)
- Hecho: «Cerrar» y Esc en el flujo Conectar de Mis redes (el foco vuelve al botón); «Elegir video» visible sin scroll en Estudio y tarjeta de subida clicable; piezas del Calendario con teclado (Tab, Enter, Espacio) y Esc con foco de vuelta; el aviso de entrada espera a que termine la guía; Ayuda con WhatsApp (aviso de demo) y 3 preguntas plegables; «Te esperan» → «Por grabar» con tooltip. Antes de editar, el sha256 de los 4 archivos coincidía con el de la rama (a708311).
- A medias o pendiente: tanda 3 (P2) y P0-4 (video de clínica dental, del dueño). El enlace real de WhatsApp lo da Duvan. Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: textos PROPUESTA de Ayuda y de la barra superior, listados en NOTAS.
- Archivos tocados: `archivos/Mis redes.dc.html`, `archivos/Estudio de video.dc.html`, `archivos/Calendario.dc.html`, `archivos/Creator OS v2.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de la tanda 2.

### 2026-12-02 · Supervisor (Claude Code, nube) · auditoría de producción
- Sin otra auditoría en curso. Auditada la rama `diseno/creator-os-ejecutor` (5b445af, con A18–A21), idéntica al artifact (sha256). No se tocó `archivos/`.
- Playwright a 1440 y 1280 con clics y teclado reales: 509 elementos, 15 tareas de «Laura», miniaturas, carga, contraste, «reducir movimiento». 0 errores de JavaScript; 0 desbordes.
- Veredicto: **LISTO CON CAMBIOS**. P0: «Pedir cambios» sin nota, el Director responde mal «¿Cuál fue mi mejor video?», carruseles sin láminas, video de demostración ajeno a la clínica. Carga inicial de 5,9 MB por la fuente de íconos (5,3 MB).
- Informe y prompts en 3 tandas: `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`; 18 capturas en `revisiones/capturas-auditoria/`.
- Siguiente paso exacto: el dueño aprueba los textos (PROPUESTA) de la tanda 1 y consigue el video dental; luego el supervisor manda la tanda 1 al ejecutor.

### 2026-12-02 · Supervisor (Claude Code, nube) · tanda 1 de la auditoría enviada
- El dueño aprobó los textos (PROPUESTA) de las 3 tandas → registrado como A22 en §3. Tanda 1 (P0) enviada al ejecutor por su tarea programada.
- Pendiente del dueño: video de clínica dental y canal de WhatsApp para Ayuda (tanda 2).
- Siguiente paso exacto: el ejecutor entrega la tanda 1 en `diseno/creator-os-ejecutor`; el supervisor la revisa (sha256 artifact contra rama, 1440 y 1280) y manda la tanda 2.

### 2026-12-02 · Supervisor (Claude Code, nube) · revisión de la tanda 1 de la auditoría
- a708311: el sha256 coincide con el artifact. Los 6 puntos pasan a 1440 y 1280, con 0 errores y 0 desbordes. **APROBADA.**
- 2 detalles P2 para la tanda 2: el dato de «3 hábitos» en la Bandeja (jueves, 12:30 pm, Instagram) no coincide con el Calendario (7:00 pm, TikTok), y el título de la portada del carrusel tiene poco contraste.
- Siguiente paso exacto: mandar la tanda 2 (más los 2 P2) cuando el dueño diga, y pasar a esta rama lo del ejecutor (A18–A21 y la tanda 1) cuando el dueño lo apruebe.

### 2026-12-02 · Supervisor (Claude Code, nube) · tanda 2 de la auditoría enviada
- Tanda 2 (P1) enviada al ejecutor por su tarea programada, con las 2 correcciones de la tanda 1: el dato de «3 hábitos» alineado con el Calendario y el título de la portada del carrusel en blanco.
- Son 7 puntos en lugar de 6, porque el dueño pidió sumar los 2 detalles.
- Siguiente paso exacto: el ejecutor entrega «diseño: auditoría tanda 2 – P1»; el supervisor la revisa.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Auditoría tanda 3 · P2 (A22)
- Hecho: Esc y estado en palabras en el panel de zona de Mi cerebro; flechas y zoom del 3D, «Otra cosa…» y los 4 botones del reproductor a 44 px; aviso «Deja al menos una red» y «Esta semana» → semana de hoy en el Calendario; aviso de Ganadores abajo al centro sin tapar «Ver detalles»; «Enviar» vacío deshabilitado (opacity .5, `aria-disabled`, enfoca el campo) en 5 pantallas; contraste AA en la campana, «Redes» y «DL»; enlace «Saltar al contenido». Publicado en el artifact (versión 15).
- A medias o pendiente: P0-4 (video de clínica dental, del dueño) y el enlace real de WhatsApp. «Ganadores» en gris no se cambió: el escaneo no encontró falla de contraste (ver NOTAS). Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: textos PROPUESTA «Deja al menos una red» y «Saltar al contenido». En el mensaje la tanda venía como «TANDA N»; se tomó como la 3.
- Archivos tocados: `archivos/Mi cerebro.dc.html`, `archivos/Creator OS v2.dc.html`, `archivos/Vista previa.dc.html`, `archivos/Calendario.dc.html`, `archivos/Ganadores.dc.html`, `archivos/Chat Agente.dc.html`, `archivos/Avisos.dc.html`, `archivos/edificio3d.js`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de la tanda 3 (sha256 artifact contra rama, 1440 y 1280).
### 2026-12-02 · Supervisor (Claude Code, nube) · revisión de las tandas 2 y 3 de la auditoría
- 9d50285 y 8afaa7a: el sha256 de los 10 archivos coincide con el artifact v15. 0 errores y 0 desbordes a 1440 y 1280. **APROBADAS.**
- 2 correcciones enviadas al ejecutor: (1) el dato de «3 hábitos» todavía no está alineado (la Vista previa dice 12:30 pm en Instagram; la red está fija en `Creator OS v2.dc.html:820`); (2) a 1280, el aviso de Ganadores tapa «Ver detalles» en 2 de 6 tarjetas.
- La rama visual puede avanzar por fast-forward hasta la del ejecutor: falta el visto bueno del dueño.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Auditoría · correcciones finales (A22)
- Hecho: «3 hábitos» con un solo dato (hoy, 7:00 pm, TikTok, carrusel) en el Calendario, Avisos, Bandeja y la Vista previa (la red sale del dato de la pieza); el panel del Calendario muestra la lámina 1 de los carruseles; el aviso de Ganadores ya no toca «Ver detalles» a 1280 (más bajo, sin recibir toques, 3 s). Publicado en el artifact (versión 16).
- A medias o pendiente: P0-4 (video de clínica dental, del dueño) y el enlace real de WhatsApp. Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: ninguna de texto. El aviso de Ganadores queda sobre la barra del Director por 3 s (ver NOTAS).
- Archivos tocados: `archivos/Calendario.dc.html`, `archivos/Avisos.dc.html`, `archivos/avisos-store.js`, `archivos/Creator OS v2.dc.html`, `archivos/Ganadores.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de las correcciones finales (sha256 artifact contra rama, 1440 y 1280).

### 2026-12-02 · Supervisor (Claude Code, nube) · auditoría cerrada e integración
- Correcciones finales (d0ab5e5) aprobadas: el sha256 coincide con el artifact v16 y pasan a 1440 y 1280.
- El dueño aprobó la integración: `diseno/creator-os-ejecutor` se unió a esta rama (8ab7cde, sin conflictos). Los archivos de `archivos/` quedan iguales al artifact v16.
- Siguiente paso exacto: el dueño entrega el video dental y el enlace de WhatsApp; luego, una tanda corta en una sesión nueva del ejecutor.

### 2026-12-02 · Supervisor (Claude Code, nube) · decisiones del dueño: video y WhatsApp
- El dueño subió el «video para la demo»: es idéntico al `demo.mp4` actual (mismo sha256; muestra RentApp y Higgsfield). Decidió usarlo así: el P0-4 se cierra por decisión del dueño.
- WhatsApp en Ayuda: no va. Se envió al ejecutor quitar la fila (commit «diseño: Ayuda sin WhatsApp (decisión del dueño)»).
- Siguiente paso exacto: revisar ese commit e integrarlo en esta rama.

### 2026-12-02 · Ejecutor (Claude Code, nube) · Ayuda sin WhatsApp (decisión del dueño)
- Hecho: quitada la fila «Escríbele a tu equipo por WhatsApp» de Ayuda y su aviso de demo. Quedan «Pregúntale al Director» y las 3 preguntas frecuentes. Publicado en el artifact (versión 17). `demo.mp4` sin tocar.
- A medias o pendiente: nada de este pedido. Sigue abierto el enlace real de WhatsApp, que ya no se necesita mientras el soporte no esté confirmado.
- Decisiones o propuestas nuevas: ninguna (pedido del dueño, vía el supervisor).
- Archivos tocados: `archivos/Creator OS v2.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit (sha256 artifact contra rama, 1440 y 1280).

### 2026-12-02 · Supervisor (Claude Code, nube) · Ayuda sin WhatsApp aprobada + entrega a la plataforma
- 7bdab30 (Ayuda sin WhatsApp): sin «WhatsApp»; quedan el Director y las 3 preguntas; 0 errores y 0 desbordes a 1440 y 1280. Aprobado e integrado por fast-forward.
- La plataforma pidió dónde está la v2: respuesta en `ENTREGA-V2-PLATAFORMA.md`. La v2 es un prototipo con datos simulados que se porta al motor; no reemplaza `plataforma/creator-os.html`.
- Siguiente paso exacto: la plataforma revisa, porta y publica la 0.4.0 con el visto bueno del dueño.

### 2026-12-02 · Supervisor (Claude Code, nube) · A23 enviado al ejecutor
- El director decidió (con el visto bueno del dueño): opción (a) y los cambios B2–B7 en una tanda, en el orden B4 → B5 → B2/B3 → B6/B7, con el modelo de estados y campos del motor. Brief en `direccion/BRIEF-A23-REDES-Y-PUBLICACION.md`.
- La lista de textos aprobados no llegó (el mensaje decía «[pega los que apruebe Duvan]"): van como PROPUESTA.
- Siguiente paso exacto: el ejecutor entrega «diseño: A23 – redes, aprobación y publicación»; el supervisor la revisa, la integra y avisa al director.

### 2026-12-02 · Ejecutor (Claude Code, nube) · A23 · Mis redes, aprobación y publicación
- Hecho: B4 (red · cuenta · fecha antes de Aprobar, aviso con los datos de la pieza, candado y «Aprobado», el Calendario no deja mover una pieza aprobada), B5 (Publicando…, Publicado ✅ · Ver en…, No se pudo publicar con Reintentar, entradas en la campana y en Te preguntan, una pieza de ejemplo en cada estado y 3 frames), B2 (Conectando… con Cancelar; error con Reintentar), B3 (fuente y antigüedad en Métricas, mismo cálculo en Mis redes), B6 (línea gris en el modal y 4.ª pregunta de Ayuda) y B7 (desconectar olvida la sesión y borra el handle). Datos con los nombres del motor en el archivo nuevo `datos-demo.js`. Publicado en el artifact.
- A medias o pendiente: el dueño confirma los 14 textos PROPUESTA (lista en NOTAS). La demo no trae URL reales (siempre sale el aviso A15). Sin probar en celular ni con GPU real.
- Decisiones o propuestas nuevas: 3 decisiones mías sobre datos de ejemplo, listadas en NOTAS («Decisiones mías»).
- Archivos tocados: `archivos/datos-demo.js` (nuevo), `archivos/avisos-store.js`, `archivos/Avisos.dc.html`, `archivos/Creator OS v2.dc.html`, `archivos/Vista previa.dc.html`, `archivos/Calendario.dc.html`, `archivos/Mis redes.dc.html`, `archivos/Metricas.dc.html`, `archivos/Ganadores.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de A23 (sha256 artifact contra rama, 1440 y 1280) y el dueño confirma los textos.

### 2026-12-02 · Supervisor (Claude Code, nube) · revisión de A23
- f88e05d: el sha256 de 9 archivos coincide con el artifact v19. B2–B7 pasan a 1440 y 1280, con 0 errores y 0 desbordes. **APROBADO** e integrado por fast-forward.
- 2 P2: el handle no coincide en todas partes (`@dralaura` frente a «@dralaura.demo») y la píldora «No se pudo publicar» se corta en la semana del Calendario.
- Siguiente paso exacto: el dueño confirma los 14 textos de A23; se avisa al director que A23 está en la rama.

### 2026-12-02 · Supervisor (Claude Code, nube) · textos de A23 confirmados y cierre enviado
- El dueño confirmó 7 grupos de textos de A23. El de Desconectar lleva punto final. Los demás textos nuevos de A23 siguen como PROPUESTA.
- Nota técnica del director: Instagram y Facebook pasan a la API oficial de Meta. Con `fuente = 'api'` no se muestra el texto de riesgo del navegador.
- Enviado al ejecutor: textos confirmados, caso `fuente = 'api'` y los 2 P2 (handle único y píldora «No se pudo»).
- Siguiente paso exacto: el ejecutor entrega «diseño: A23 – textos confirmados, fuente api y 2 P2»; el supervisor la revisa, la integra y avisa al director.

### 2026-12-02 · Ejecutor (Claude Code, nube) · A23 · cierre
- Hecho: quitada la marca PROPUESTA de los textos que confirmó el dueño (punto final en «Desconectar»); con `fuente === 'api'` (Instagram y Facebook) no sale la línea del navegador ni en el modal de Conectar ni en el estado conectando, y TikTok y YouTube la mantienen; frames `conectando` y `fuente` en Mis redes; una sola cuenta (`@dralaura`) leída del `handle` de la red en todas las pantallas; la píldora «No se pudo publicar» del Calendario pasa a «No se pudo», con el texto completo en el panel, el `aria-label` y el `title`. Publicado en el artifact.
- A medias o pendiente: 8 textos siguen como PROPUESTA (lista aparte en NOTAS). Instagram pasó a `fuente: 'api'` en `datos-demo.js` (decisión mía por la nota del director). Los frames nuevos de Mis redes no se abrieron con props en Playwright.
- Decisiones o propuestas nuevas: ninguna de texto.
- Archivos tocados: `archivos/datos-demo.js`, `archivos/Mis redes.dc.html`, `archivos/Metricas.dc.html`, `archivos/Calendario.dc.html`, `archivos/Creator OS v2.dc.html`, `archivos/Vista previa.dc.html`, `archivos/Ganadores.dc.html`, `archivos/Mi cerebro.dc.html`, `NOTAS-DISENO.md`, `ESTADO.md` (esta entrada).
- Siguiente paso exacto: el supervisor revisa el commit de cierre (sha256 artifact contra rama, 1440 y 1280).

### 2026-12-02 · Supervisor (Claude Code, nube) · cierre de A23
- 936293d: el sha256 de 8 archivos coincide con el artifact v21. Textos confirmados, `fuente = 'api'` sin la línea de riesgo (probado con Facebook frente a YouTube), una sola cuenta (`@dralaura`) y la píldora «No se pudo». **APROBADO** e integrado por fast-forward.
- Instagram pasó a `api` en los datos de ejemplo, por la nota del director.
- Siguiente paso exacto: la plataforma porta la v2 al motor; el dueño revisa cuando quiera los 8 textos que siguen en PROPUESTA.
