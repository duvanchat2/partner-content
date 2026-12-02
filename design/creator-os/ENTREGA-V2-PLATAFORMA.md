# Creator OS v2 · Entrega a la plataforma (02-12-2026)

Para la sesión de la plataforma, que revisa la parte técnica y publica la 0.4.0.

## 1. Dónde está
- **Rama:** `diseno/creator-os-visual`, commit `7bdab30` (nunca `main`).
- **Ruta:** `design/creator-os/archivos/`.
- **Artifact (para verlo):** https://claude.ai/artifact/CGAYQ45DH28paFLz9yw29j, versión 17. Es privado del dueño: pídele acceso. Es idéntico a la rama, comprobado con sha256.
- **`demo.mp4` no se versiona** (`.gitignore *.mp4`): está en el artifact. Los posters sí están en `archivos/posters/`.

## 2. Qué es (importante)
**No reemplaza a `plataforma/creator-os.html`.** Es un **prototipo de Claude Design** con **datos simulados**:
- 0 llamadas `fetch`;
- un solo uso de `localStorage` (`co-guia-v1`, la guía de primera visita);
- todo lo demás vive en el estado de cada componente.

`plataforma/creator-os.html` sigue siendo la v1, con la última integración en `e07b6e1` (A17). Hay que **portar** la v2 al motor.

| Archivo | Qué es |
|---|---|
| `Creator OS v2.dc.html` | **Entrada.** Marco general: menú, Mi edificio (3D), Bandeja, Por hacer, Director, barra superior, Ayuda y guía. Importa las demás pantallas con `<dc-import name="…">` |
| `Avisos`, `Calendario`, `Chat Agente`, `Estudio de video`, `Ganadores`, `Metricas`, `Mi cerebro`, `Mis redes`, `Vista previa` (`.dc.html`) | Pantallas importadas por el marco |
| `avisos-store.js` | Datos de avisos y pendientes por decidir (`window.__coAvisos`), incluidos los conflictos del aprendizaje |
| `edificio3d.js`, `cerebro3d.js` | 3D con three.js 0.160.0 desde jsDelivr `+esm` (esm.sh está bloqueado en claude.ai) |
| `support.js` | Runtime de Claude Design (`<x-dc>`, `{{ }}`, `sc-if`/`sc-for`, `DCLogic`). No se toca |
| `* Lienzo.dc.html`, `Personajes 3D.dc.html` | Mesas de trabajo; no van a producción |

## 3. Contratos que ya usa el diseño (para conectarlos al motor)
- **Redes:** `window.__coNets` y el evento `co-nets`. Estados: conectada, desconectada (con «Volver a entrar»), sin conectar y error. El aviso de desconexión va a la campana y a Bandeja.
- **Aprendizaje:**
  - eventos `co-learn` (regla nueva, con su origen) y `co-learn-resolve` (conflicto resuelto);
  - interruptores «Aprender solo» y «Preguntarme antes de guardar»;
  - Editar, Fijar y Olvidar con Deshacer.
- **Calendario:** evento `co-cal-fill` («Arma mi calendario del mes»).
- **Director:** hoy son reglas por palabras clave (`Creator OS v2.dc.html`, método de envío del chat, alrededor de las líneas 870–915). En producción, cadena de agentes real.
- **Pedir cambios:** guarda la nota con la pieza (`changes(id, nota)`), la pieza pasa a En camino y la nota se manda a `co-learn`.
- **Aprobar:** con Deshacer. **Rechazar:** con confirmación.
- **Adjuntos:** 📎 del Director y «Elegir video» en Estudio. El porcentaje de subida es simulado.

## 4. Decisiones y textos aprobados
- Decisiones de lógica A2–A22: `ESTADO.md` §3.
- Dirección visual: `ESTADO.md` §3, Screen Movie.
- Bitácora de cambios: `NOTAS-DISENO.md`.
- Auditoría completa y lista de producción: `revisiones/AUDITORIA-PRODUCCION-2026-12-02.md`, sección f. Puntos clave: la fuente de íconos pesa 5,3 MB (usar `&icon_names=` o SVG) y los videos necesitan servidor con Range.
- **Decisiones del dueño del 02-12:**
  - la demo usa el `demo.mp4` actual;
  - Ayuda sin WhatsApp (el soporte no está confirmado);
  - solo escritorio, 1440 y 1280; el celular no se auditó.

## 5. Antes de publicar la 0.4.0
El dueño (Duvan) da el visto bueno a la publicación. `/creator-os:actualizar` debe publicar en el mismo link y conservar marca, MD y contenido del cliente.
