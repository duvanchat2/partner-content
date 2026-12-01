# Handoff de diseño: Creator OS (KENNY&CO) · Punto de control 6A

**Estado:** el escenario negro (Inter, sin dorado y con la píldora blanca) aplicado en el shell, la Bandeja, Avisos y la Vista previa. Incluye la ronda 5 completa y los ajustes del dueño sobre comentarios. El detalle está en NOTAS-DISENO.md › «Qué contiene este paquete (6A)». Solo escritorio.

- `archivos/demo.mp4`: video de prueba. Va al lado de los .dc.html; lo usan la Vista previa, Por hacer, el Calendario, Métricas y Estudio.
- **Mezcla esperada:** los 7 módulos restantes siguen con el sistema de la ronda 5 hasta el 6B.
- **Paso 1, base del sistema:** tokens nuevos, fondo (capas de luz + grano), carga ampliada de Material Symbols con íconos en 16/20/24/40 y botón fantasma con --line-strong.
- **Paso 2, tarjeta de video L:** en Ganadores (con columnas desfasadas) y en Estudio de video.
- **Pendiente para el punto de control 3B:** tarjeta M (Bandeja, Por hacer, chat del Director), tarjeta S (Calendario), estados vacíos, Mi edificio (luz y niebla) y el resto de pantallas.

**Contenido:**
- `archivos/`: estado actual.
- `Base ronda 6/`: la ronda 5 aprobada; es la base del diff de esta ronda.
- `NOTAS-DISENO.md`: incluye la sección «Ronda 3 · Punto de control 3A», con la tabla de cambios y las excepciones.

- `archivos/`: estado actual. Incluye `avisos-store.js` (A2), la fuente única de avisos que leen la campana y Bandeja › Avisos.
- `Base sin cambios/`: copia exacta, antes del rediseño. Sirve como base del diff.
- `NOTAS-DISENO.md`: diagnóstico, sistema, tablas de cambios de los puntos de control 1 y 2, propuestas y resumen final.
- Lógica cambiada solo en A2 (campana, Avisos y `avisos-store.js`) y A4 (datos de Instagram en `Metricas.dc.html`). El resto son valores de estilo y animación.

## Para quién es esto
Para el **agente de diseño de Claude Code**. Su trabajo es **mejorar lo visual**: color, tipografía, espaciado, jerarquía, ritmo, estados, microanimaciones y legibilidad.
**No toca la funcionalidad.** No cambia flujos, datos, textos de negocio, navegación ni lógica.

## Qué hay en `archivos/`
Prototipos de diseño en HTML (Design Components `.dc.html`). Abren directo en el navegador si se sirven desde una carpeta (por ejemplo `npx serve archivos`).
- Cada `.dc.html` tiene dos partes:
  - la **plantilla**: HTML con estilos **en línea**, entre `<x-dc>` y `</x-dc>`;
  - la **lógica**: la clase `Component` dentro de `<script data-dc-script>`.
- `support.js` es el runtime. **No editarlo.**
- Los archivos `* Lienzo.dc.html` son tableros que muestran escritorio (1440 px), celular (390 px) y estados lado a lado. Son el mejor lugar para revisar.

**Fidelidad:** alta (hi-fi). Colores, fuentes y medidas son finales, pero se pueden mejorar.

## Reglas para el agente de diseño
1. **Solo cambiar estilos.**
   - Se puede: atributos `style="…"`, `style-hover`, `style-active`, `style-focus`, `@keyframes` dentro de `<helmet><style>`, y el orden o los contenedores puramente visuales.
   - No se puede: tocar la clase `Component`, los `{{ huecos }}`, los `onClick`, los `<sc-if>` ni los `<sc-for>`.
2. **Estilos en línea siempre.** Nada de hojas de estilo ni clases CSS. Lo único permitido en `<helmet><style>` es `@font-face`, `@keyframes` y resets de `body`.
3. **No cambiar textos.** El tono es «que lo entienda un niño de 5 años»: una línea por elemento y nada técnico (no decir "agente", "prompt" ni "MD" al cliente).
4. **Respetar «reducir movimiento».** Todo archivo tiene `@media (prefers-reduced-motion: reduce)`.
5. **Accesibilidad mínima:**
   - texto con contraste de 4,5:1;
   - zonas táctiles de 44 px o más en celular;
   - mantener los `aria-label`.
6. **El acento cambia con la marca del cliente** (prop `accent`). No asumir que siempre es dorado: usar `var(--acc)` o el valor que llega por prop.
7. **Entregar así:**
   - editar los `.dc.html` directamente en `archivos/`;
   - anotar cada cambio en `NOTAS-DISENO.md`: qué, dónde y por qué.

## Tokens actuales
### Color
| Uso | Hex |
|---|---|
| Fondo app | #0B0D12 |
| Panel / tarjeta | #12161F |
| Panel elevado / hover | #1A2030 |
| Borde | #232A38 |
| Borde fuerte / punteado | #2E3646 |
| Borde apagado | #3A4252 |
| Texto principal | #F4F1EA |
| Texto secundario | #C9CFDA |
| Texto tenue | #9AA3B2 |
| Texto muy tenue | #7B8494 |
| Acento (marca, por defecto) | #E8B84A |
| Acento claro | #F1D58E |
| Verde: listo / aprobado / conectada | #3DD9A8 |
| Ámbar: en proceso / vuelve a entrar | #F5A524 |
| Rojo: rechazar / prohibido | #F2545B (texto #FF8A90) |
| Acentos alternativos de marca | #2BB6A3 · #F2795B · #9B8CFF |

**Departamentos** (edificio y personajes):
- Dirección #E8B84A
- Estrategia #5B8CFF
- Ideas y guiones #A47BFF
- Producción #F2545B
- Calidad #3DD9A8
- Instagram #E1306C
- TikTok #22D3E6

**Cielo del edificio:** de día, degradado #7EC8F0 → #CFE9F7; de noche, #0E1830 → #22345A.

### Tipografía
- **Títulos y números grandes:** DM Serif Display 400. Tamaños: 22, 24, 28, 34, 40 y 48 px.
- **Texto:** Plus Jakarta Sans 400/500/600/700. Base 15 px; secundario 13–14 px.
- **Etiquetas en mayúsculas:** JetBrains Mono 700, 12 px, letter-spacing .1–.12em.
- **Íconos:** Material Symbols Rounded (FILL 0/1).

### Radios
- Pastillas y botones: 999px.
- Tarjetas: 16–20px.
- Elementos internos: 12–14px.
- Chips pequeños: 8–10px.

### Sombras
- Flotantes: `0 24px 60px rgba(0,0,0,.45)`.
- Avisos y toasts: `0 16px 40px rgba(0,0,0,.5)`.

### Movimiento
Entradas de 0,24–0,34 s con `cubic-bezier(.2,.8,.2,1)`. Pulsos suaves de 1,6–2,6 s.

## Pantallas
| Archivo | Qué es |
|---|---|
| Creator OS v2.dc.html | **Shell de la app**: barra lateral (escritorio) o dock inferior (celular), campana, chat con el Director, píldora de contadores y las pantallas Edificio, Bandeja y Por hacer. Monta las demás pantallas. |
| edificio3d.js | Edificio 3D (three.js) con 18 personajes de bloques. Para lo visual, solo colores y materiales. |
| Personajes 3D.dc.html | Hoja de personajes y estados de animación. |
| Avisos.dc.html | Bandeja › Avisos: lista que se amplía, detalle y chat para responder o aprobar. |
| Calendario.dc.html | Semana (con arrastrar), mes y panel de la pieza. |
| Metricas.dc.html | Pestañas solo de redes conectadas, tarjetas, gráfica, tops y ranking. |
| Ganadores.dc.html | Contenido ganador ya filtrado, el porqué de cada uno y «Hacer uno parecido». |
| Mi cerebro.dc.html | Cerebro SVG con 6 nodos, sinapsis y panel por zona. |
| Mis redes.dc.html | Conectar Instagram, TikTok y YouTube en 3 estados y 3 pasos. |
| Estudio de video.dc.html | Tus videos y mini editor: etapas, línea de tiempo y cambios pedidos. |
| Chat Agente.dc.html | «Ver su trabajo»: lista de tareas que se va tachando y chat con lo que piensa el agente. |

Cada pantalla acepta `device="desktop" | "mobile"` y `accent`. En el shell, `screen="…"` abre una pantalla concreta.

## Ideas de mejora visual (punto de partida, no obligatorio)
- Unificar la escala tipográfica: hoy conviven 13, 14, 15, 16, 17 y 18 px. Proponer 4 pasos.
- Unificar los radios de tarjeta en un solo valor.
- Dar más profundidad a los paneles (luz sutil en el borde superior, grano) sin perder liviandad.
- Revisar la jerarquía de la Bandeja y del Calendario en celular (densidad).
- Unificar los estados hover, focus y active en todos los botones.

## Cómo volver a Claude Design
1. Haz commit de `archivos/` y de `NOTAS-DISENO.md` en `design/creator-os/` del repo `duvanchat2/partner-content`.
2. En Claude Design escribe «sincroniza»: se leen los cambios desde el repo y se aplican al proyecto.
