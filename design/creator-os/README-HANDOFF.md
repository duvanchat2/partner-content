# Handoff · Creator OS v2 (KENNY&CO) · estado actual (01-12-2026)

Paquete para continuar con otra cuenta de Claude Design. Solo escritorio (1440 px; revisar también 1280).

## Contenido
- `archivos/`: todas las pantallas (.dc.html), `edificio3d.js`, `avisos-store.js`, `support.js` (runtime, no se toca), `demo.mp4` (video de prueba) y `posters/` (fotogramas de demo.mp4 que se usan como miniaturas).
- `Base ronda 6/`: la ronda 5 aprobada; es la base del diff de la ronda 6.
- `NOTAS-DISENO.md`: bitácora completa, por ronda y por punto de control.

Para empezar, abre `archivos/Creator OS v2.dc.html`: es la app completa. Los `* Lienzo.dc.html` están marcados como obsoletos.

## Dónde quedó
- **Rondas 1–6B:** aprobadas. El estilo es «escenario negro»: Inter, sin dorado y con la píldora blanca.
- **Correcciones del 6B (supervisor):** aplicadas y anotadas en NOTAS-DISENO.md › «6B · correcciones».
  - guía de primera visita con la prop `guia`;
  - sin el anillo detrás del edificio, con cintas de espectro;
  - atajos por pantalla;
  - miniaturas como `<img>` con posters y `<video preload="none">` solo en los reproductores;
  - lienzos marcados como obsoletos;
  - tipografía fiel a Screen Movie.
- **Cambios pedidos por el dueño después del 6B** (TODAVÍA NO están en NOTAS-DISENO.md; anotarlos):
  1. **Mi edificio:**
     - selector «Mañana · Tarde · Noche» arriba a la derecha. Mañana es azul claro, tarde azul oscuro y noche azul marino; el 3D usa la opción `sky` en applySky;
     - por defecto: **Mañana** (reemplaza A7).
  2. **Mis redes:** tarjeta de **Facebook** (conectada, 6.240 seguidores); logos SVG reales en todas las tarjetas; la etiqueta de estado va en una línea propia, debajo del nombre.
  3. **Facebook en los filtros por red:** Métricas (datos propios), Ganadores y Calendario. `__coNets` ahora incluye `facebook: 'ok'`.
  4. **Ganadores:**
     - las pestañas de red con su logo;
     - los reels muestran la miniatura (poster) con el botón de play;
     - al tocar la portada se abre la publicación en su red (enlaces de ejemplo);
     - «Ver detalles» despliega los números.
  5. **Bandeja › Te preguntan:** miniatura siempre. Si la pieza está por aprobar, abre la vista previa; si ya está publicada, abre Instagram (↗).
  6. **Bandeja › En camino:** al tocar la portada se abre Estudio de video en el editor del video que se está editando (v2).

## Pendientes conocidos
- Exportar y revisar con el supervisor los cambios 1–6 de arriba.
- Avisar al supervisor que Mañana por defecto reemplaza A7.
- Versión celular.
- Al programar: enlaces reales a las publicaciones, el reproductor conectado a los videos reales y el 3D cargado después de mostrar la pantalla.
