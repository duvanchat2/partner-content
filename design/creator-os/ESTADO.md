# Creator OS v2 · Estado del rediseño visual (léeme primero)

Última actualización: **01-12-2026**. Rama: `diseno/creator-os-visual`. Nunca se trabaja en `main`.

Este archivo es el traspaso: cualquier cuenta de Claude Design, o cualquier Claude que haga de supervisor, retoma desde aquí sin necesitar la conversación anterior.

## 1. Roles y forma de trabajo

| Quién | Qué hace |
|---|---|
| **Dueño del producto** (Duvan) | Decide, aprueba y lleva los paquetes entre las herramientas |
| **Supervisor** (Claude en Claude Code) | Analiza, escribe los briefs de cada ronda y revisa cada punto de control: diff de la lógica, sistema medido en el código y prueba en pantalla a 1440 |
| **Ejecutor** (Claude Design) | Aplica el diseño en los `.dc.html` de `archivos/` |

Reglas de trabajo:
1. **Un solo editor a la vez.** Si hay dos cuentas de Claude Design, trabajan por turnos y nunca al mismo tiempo. Cuando una se queda sin uso, deja su avance aquí (commit en esta rama o export) y la otra sigue desde el repo.
2. Cada ronda termina en un **punto de control**: el ejecutor se detiene y el supervisor revisa. Sin visto bueno no se sigue.
3. Todo cambio se anota en `NOTAS-DISENO.md`: pantalla · elemento · antes → después · por qué.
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
| **6B + lo que falta de la 5** | **SIGUIENTE** (ver §4) | ⏳ Pendiente |

El contenido actual de `archivos/` es el paquete del 6A (`handoff_creator_os_pc6a`, 01-12-2026), con `demo.mp4` como video de prueba.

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

## 4. Lo siguiente: ronda 6B + lo que falta de la 5 (una sola pasada)

Prompt para Claude Design (adjuntar `direccion/RONDA-5-BANDEJA-UX-CREATOR-OS.md` y `direccion/RONDA-6-AZUL-CREATOR-OS.md`):

```
Supervisor · 6A: APROBADO el estilo. Pero a la ronda 5 te llegó una versión vieja del bloque. En UNA pasada, haz:
A) RONDA 6B completa en Estudio de video, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes y Chat Agente: Inter, sin dorado, tokens nuevos, portadas lisas (quita el grano y el tinte también de las tarjetas M de la Bandeja), Mi edificio (cintas de espectro, marco de vidrio y A7) y recolor, según RONDA-6-AZUL-CREATOR-OS.md, sección 8.
B) Lo que falta de la ronda 5 (bloque actualizado en RONDA-5-BANDEJA-UX-CREATOR-OS.md, sección 4):
 1. LOS 3 BOTONES VISIBLES en la tarjeta y en la vista previa: Aprobar · Pedir cambios · Rechazar (secundario con texto #FF8A90 y confirmación de una línea «¿Rechazar «título»?» [Sí, rechazar] [No]). Archivar y Eliminar se quedan en «⋯».
 2. MÉTRICAS: burbuja «¿Cuál fue mi mejor video?» (abre el chat del Director con esa pregunta enviada). QUITA los enlaces a instagram.com de las filas: tocar una fila del top 5 abre la MISMA Vista previa en modo solo mirar, con sus números al lado.
 3. TODO el bloque «5B · MENOS CLICS»: contadores a la pestaña exacta, avisos de la campana con go a su lugar, Aprobar con Deshacer, atajos del Director según la pantalla, guía de 3 pasos en la primera visita y Esc en todos los paneles.
C) Los dos <video preload="auto"> (shell y Métricas) pasan a preload="metadata".
Anota todo en NOTAS-DISENO.md. PUNTO DE CONTROL 6B: espera a que acabe la revisión automática, detente y exporta.
```

Al terminar: dejar el resultado en esta rama (o exportar el zip) y avisar al supervisor.

## 5. Después de la 6B (pendientes conocidos)
- **Mi edificio:** flechas de movimiento y zoom (+/−) transparentes a un costado. Necesitan métodos nuevos en la API de `edificio3d.js` (cambio de lógica, con su propia autorización).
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
| `revisiones/` | Veredictos del supervisor por punto de control (PC1 → 6A) |

## 7. Cómo revisa el supervisor (para quien lo reemplace)
1. Comparar `archivos/` contra el commit anterior.
2. Extraer el script de `Component` con una expresión regular: la etiqueta es `<script type="text/x-dc" data-dc-script …>`, no `<script data-dc-script`. Revisar que solo cambien valores de estilo, salvo lo autorizado.
3. Contar `on*`, `<sc-if>` y `<sc-for>` en la plantilla.
4. Medir en el código: tamaños de letra, radios, fuentes, `style-focus-visible` en todos los botones, `transition: all`, colores fuera de los tokens.
5. Servir la carpeta y probar a 1440 y 1280: desbordes, foco con teclado, «reducir movimiento» y las tareas principales (aprobar, pedir ideas, ver el calendario).
6. Dejar el veredicto en `revisiones/` (aprobado / con cambios / rehacer) y el bloque para pegarle a Claude Design.
