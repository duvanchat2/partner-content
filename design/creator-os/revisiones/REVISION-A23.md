# Revisión · A23 (Mis redes, aprobación y publicación) · 02-12-2026

**Entrega:** `f88e05d` en `diseno/creator-os-ejecutor`, encima de `167c238`. El sha256 de los 9 archivos tocados coincide con el artifact v19 (incluye el archivo nuevo `datos-demo.js`).
**Cómo:** Playwright a 1440 y 1280, con mouse y teclado reales.

## Veredicto: ✅ APROBADA e integrada en `diseno/creator-os-visual`, con 2 detalles P2

| Punto | Resultado |
|---|---|
| Modelo de datos | ✅ `datos-demo.js` es la fuente única. Usa los nombres del motor: red (`estado`, `handle`, `metricasAt`, `fuente`) y pieza (`estado`, `red`, `cuenta`, `fechaHora`, `bloqueada`, `url`, `error`). `__coNets` y `co-nets` se mantienen, con `st` heredado |
| B4 | ✅ Tarjetas con «Instagram · @dralaura · Mañana 7:00 pm», «TikTok · @dralaura · Hoy 7:00 pm»… El aviso de aprobar sale de la pieza: «Aprobado · sale mañana 7:00 pm en Instagram». Arrastrar una pieza aprobada en el Calendario muestra «Ya está aprobada. Pide cambios para moverla» y no se mueve |
| B5 | ✅ En la semana aparecen las píldoras «Publicando…», «Publicado» y «No se pudo publicar». La pieza publicada muestra «Ver en Instagram»; con `url` null cae en el aviso A15, con la red correcta. La pieza fallida tiene Reintentar y Ver detalle en Te preguntan; también sale en la campana |
| B2 | ✅ «Conectando…», «Abriendo YouTube en tu navegador» y «Cancelar» |
| B3 | ✅ Métricas: «Datos de hace 2 días · Instagram · desde tu navegador», más «Sesión caída: números de hace 2 días · Volver a entrar». En Facebook: «Datos de hace 3 h · Facebook · por la conexión oficial». Mis redes usa el mismo cálculo |
| B6 | ✅ Línea gris en el modal de Conectar; 4.ª pregunta en Ayuda |
| B7 | ✅ «¿Desconectar TikTok? Dejamos de publicar y medir, y olvidamos tu sesión. Para volver, entras de nuevo». El botón mide 44 px |
| Calidad | ✅ 0 errores de JavaScript y 0 desbordes a 1440 y 1280 |

Se aceptan las decisiones del ejecutor sobre los datos de ejemplo: las piezas «Programado» que genera el Calendario siguen movibles, la demo trae `url: null` y «Un día en el consultorio» pasa al sábado 9:00 am.

## Detalles P2 (para la próxima tanda)
1. **El handle no es el mismo en todas partes:** los datos y las tarjetas dicen `@dralaura`, pero el encabezado de Métricas y el modal de Conectar dicen «@dralaura.demo». Deben usar el `handle` de la red.
2. **«No se pudo publicar» se corta** en la columna de la semana del Calendario («No se pudo publi…»). Usar una versión corta en la píldora, por ejemplo «No salió», y dejar el texto completo en el panel.

**Textos:** los 14 textos nuevos siguen como PROPUESTA (lista en NOTAS-DISENO.md, «A23») hasta que el dueño los confirme.

---

## Cierre de A23 · `936293d` · ✅ APROBADO e integrado
El sha256 de los 8 archivos tocados coincide con el artifact v21. Probado a 1440 y 1280:
- **Textos confirmados por el dueño**, sin la marca de propuesta. Desconectar lleva punto final. Los 8 textos que faltan siguen como PROPUESTA en NOTAS.
- **`fuente = 'api'`:** Facebook, desconectado y vuelto a conectar, muestra «Conectando…» sin la línea de riesgo y sin «Abriendo… en tu navegador». YouTube (`navegador`) muestra las dos. Instagram pasó a `api`, por la nota del director, y Métricas dice «… · por la conexión oficial».
- **P2 de la cuenta:** «@dralaura.demo» ya no aparece; Métricas, el modal de Conectar, Ganadores, la Vista previa y Mi cerebro leen `@dralaura` de la red.
- **P2 del Calendario:** la píldora dice «No se pudo» y cabe dentro de su tarjeta; el aria-label conserva «No se pudo publicar».
- 0 errores de JavaScript y 0 desbordes.
