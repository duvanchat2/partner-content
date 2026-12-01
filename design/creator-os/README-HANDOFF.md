# Handoff de diseño: Creator OS (KENNY&CO) · Punto de control 6B

**Estado:** ronda 6 completa (escenario negro). Solo escritorio.
- A · 6B en los 7 módulos (Estudio de video, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes y Chat Agente): Inter, tokens nuevos y sin dorado.
- Portadas lisas en toda la app, sin grano ni tinte (también en las tarjetas M de la Bandeja).
- Mi edificio: marco de vidrio, anillo y cinta de espectro, y A7 (cielo de noche por defecto).
- Recolor: Mi cerebro en cian y blanco; Métricas en gris con el pico blanco.
- B · Ronda 5:
  - Los 3 botones visibles (Aprobar, Pedir cambios y Rechazar, este con confirmación). En la tarjeta M, Rechazar va en una segunda fila para que no se desborde.
  - Métricas sin enlaces externos: cada fila abre la vista solo mirar con sus números. Se agrega la burbuja «¿Cuál fue mi mejor video?».
  - 5B: atajos del Director por pantalla, avisos de la campana que van a su lugar, guía de 3 pasos en la primera visita y Esc en todos los paneles.
- C · Videos con preload="metadata".

## Contenido
- `archivos/`: estado actual. `demo.mp4` va al lado de los .dc.html y lo usan la Vista previa, Por hacer, el Calendario, Métricas y Estudio.
- `Base ronda 6/`: la ronda 5 aprobada; es la base del diff de esta ronda.
- `NOTAS-DISENO.md`: el detalle de cada cambio está en «Punto de control 6B · avance», junto con las propuestas.

## Cómo verlo
Sirve la carpeta `archivos/` con cualquier servidor estático y abre `Creator OS v2.dc.html` a 1440 px. La guía de 3 pasos sale una sola vez por navegador; para verla de nuevo, borra `co-guia-v1` de localStorage.
