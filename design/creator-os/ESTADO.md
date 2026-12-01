# Creator OS v2 · Estado del rediseño visual (léeme primero)

Última actualización: **01-12-2026** (6B revisado). Rama: `diseno/creator-os-visual`. Nunca se trabaja en `main`.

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
5. Lógica: dentro de `Component` solo se cambian **valores de estilo y animación**, salvo las autorizaciones listadas abajo (A2, A4–A7). Nada de `{{ }}`, `onClick`, `<sc-if>` ni `<sc-for>` nuevos sin autorización. `support.js` no se toca.
6. Claude Design independiente (claude.ai/design) cierra el 14-12-2026 y pasa a vivir dentro de Claude. Por eso el repo es la fuente de verdad.

## 2. Dónde estamos

| Ronda | Qué | Estado |
|---|---|---|
| 1–2 | Sistema base (letra, radios, elevación, foco, movimiento) | ✅ Aprobada |
| 3 | Material, miniaturas, tarjeta de video, íconos y vacíos | ✅ Aprobada (3A, 3B, 3C) |
| 4 | Animaciones con sentido + A5 («escribiendo…» del Director) | ✅ Aprobada |
| 5 | Bandeja clara (A6), vista previa, Métricas y «menos clics» | ⚠️ **Incompleta**: llegó con el bloque viejo |
| 6A | Estilo Screen Movie en el marco general, Bandeja, Avisos y Vista previa | ✅ Estilo aprobado |
| 6B + lo que faltaba de la 5 | Estilo en toda la app, 3 botones, Métricas y 5B | ✅ Aprobado con 5 correcciones (`revisiones/REVISION-PC6B-CREATOR-OS.md`) |
| **Correcciones del 6B** | **SIGUIENTE** (ver §4) | ⏳ |

El contenido actual de `archivos/` es el paquete del 6B (`handoff_creator_os_pc6b`, 01-12-2026, 14:56), con `demo.mp4` como video de prueba y `posters/` (imágenes fijas del video que dejó el supervisor para las miniaturas).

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
- **A7:** el cielo de Mi edificio es de **noche por defecto**.
- **Se respetan del plan del equipo (PLAN-V2):**
  - el menú de 5 íconos + «Más»;
  - los textos «Se desconectaron los discos, Mauricio» y «Subí tu reel… ✅».
- **Diferencias con PLAN-V2 decididas por el dueño** (avisar a Dilan y Sofía):
  - quedan «Estudio de video» y el chat con cada agente;
  - se quitan el dorado y los números en serif.

## 4. Lo siguiente: correcciones del 6B (una tanda chica)

Detalle y motivos en `revisiones/REVISION-PC6B-CREATOR-OS.md`. Prompt para Claude Design:

```
Supervisor · 6B: APROBADO CON CAMBIOS. Muy buen trabajo: el estilo quedó en toda la app y la lógica es la autorizada. Haz SOLO estas 6 correcciones (detalle en design/creator-os/revisiones/REVISION-PC6B-CREATOR-OS.md):
1. GUÍA DE PRIMERA VISITA: hoy nunca aparece, porque la condición !props.screen siempre es falsa (screen viene por defecto «edificio»). Usa una prop propia (por ejemplo guia, con valor por defecto true y en false en los lienzos). Usa los 3 pasos aprobados, cada uno señalando su zona con un anillo de luz: «Este es tu edificio: tu equipo trabajando» (el 3D) · «Aquí le pides todo a tu Director» (la barra) · «Aquí apruebas lo que está listo» (la Bandeja). Botones «Siguiente» y «Saltar»; al terminar se guarda en localStorage.
2. QUITA EL ANILLO detrás del edificio (el conic-gradient circular de 760 px). Se quedan las cintas de espectro (pliegues curvos: cobalto con borde cian a un lado, brasa o el color de la marca al otro) y el marco de vidrio.
3. ATAJOS: Calendario agrega «¿Qué sale hoy?» (puede quedar con «Arma mi calendario del mes») · Mi cerebro quita «No digas «partner»» · Métricas deja solo «¿Cuántos seguidores gané?» (la burbuja ya pregunta por el mejor video).
4. CARGA: en archivos/posters/ hay imágenes fijas del video (demo-1_5.jpg, demo-1.jpg, demo-6.jpg, demo-11.jpg, demo-16.jpg, demo-21.jpg y demo-26.jpg, en los mismos segundos que usan las miniaturas). TODAS las miniaturas pasan a <img> con esas imágenes. El <video> queda solo en la Vista previa, la vista «solo mirar» de Métricas, el panel del Calendario y la referencia de Por hacer, con preload="none" y poster=la imagen; se carga al tocar play. Hoy, al abrir Mi edificio, se descargan unos 4 MB de video sin mostrarlo.
5. LIENZOS: actualiza los * Lienzo.dc.html al estilo nuevo, o márcalos como «obsoleto» en el título.
6. TIPOGRAFÍA FIEL A SCREEN MOVIE (pedido del dueño): (a) Mi cerebro: quita los 8 ui-monospace/Menlo/monospace → Inter 600 12px #8a8a8a. (b) Quita TODAS las etiquetas en mayúsculas con espaciado positivo (.08em/.1em): 10 en Mi cerebro, 5 en el shell (ej. «DRA. LAURA · K&CO», departamento del agente), 1 en Chat Agente y 1 en Mis redes → minúscula inicial, Inter 600 12px, tracking normal, #8a8a8a. (c) Peso 800 → 700 (3 en Ganadores, 1 en Estudio y 1 en el shell). (d) Números de 40px con letter-spacing -0.05em. (e) Etiquetas de estado: píldora de humo rgba(255,255,255,.10) + punto de color de 6px + TEXTO BLANCO 12/600 (hoy el texto va en el color del estado). (f) Vista previa.dc.html: agrega el mismo <link> de Inter que las demás pantallas.
Anota todo en NOTAS-DISENO.md bajo «6B · correcciones». Al terminar, exporta el handoff y detente.
```

## 5. Después de la 6B (pendientes conocidos)

### Pendientes pedidos por el dueño (01-12-2026), para después de cerrar el 6B

**P1 · Rediseño de Mis redes + Facebook**
- Agregar **Facebook** junto a Instagram, TikTok y YouTube. Métricas ya muestra «Seguidores Facebook» y, según PLAN-V2 (Fase 2), la app de Meta ya cubre Instagram y Facebook.
- Dirección inicial:
  - Instagram y Facebook se agrupan como **«Meta»**: una sola conexión con dos cuentas, cada una con su estado.
  - Cada red muestra su estado (Conectada · Hay que volver a entrar · Conectar) y, en una línea, **qué hace tu equipo con ella** («publicamos y medimos», «solo medimos»).
  - **Reconectar con un toque.**
  - Vacío y error claros.
  - Estilo Screen Movie, con los logos oficiales en SVG (mismo componente que Ganadores y Calendario).
- Toca lógica (una red nueva en los datos de la demo) → autorización aparte, como «ux:».

**P2 · Mi cerebro: animación más realista con Higgsfield**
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
