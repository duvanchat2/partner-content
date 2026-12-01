# Ronda 4 · Animaciones inspiradas en Magic UI, Aceternity, React Bits y shadcn

Escritorio · 30-11-2026 · Va **después** de cerrar la ronda 3.

## Cómo se usan estos repos aquí

Son librerías de componentes React y no se pueden instalar: Creator OS vive en `.dc.html` con estilos en línea, sin librerías nuevas y con menos de 1 MB. Lo que se toma es la **idea de cada animación**, reescrita en CSS y SVG: `@keyframes` en `<helmet>`, `style`, `style-hover`, `style-active` y valores de estilo en `Component`.

Filtro que apliqué a cada componente:
1. ¿Comunica algo (algo está pasando, algo llegó, algo se logró) o es adorno? Solo pasa lo que comunica (DISENO-V2 §1.7: «nada se mueve por adorno»).
2. ¿Encaja con «oscuro, cálido y con calma» en una plataforma de trabajo diario? Nada de videojuego.
3. ¿Se puede hacer sin tocar la lógica, o con muy poca?
4. ¿Respeta el rendimiento? Solo `transform` y `opacity` (con excepciones puntuales anotadas), bucles solo en lo que está en vivo y nada que repinte toda la pantalla.

## Las 7 que sí (y dónde)

| # | Inspiración | Qué hace en Creator OS | Dónde | Qué comunica |
|---|---|---|---|---|
| 1 | **Blur Fade** (Magic UI) · Blur Text (React Bits) | La pantalla entra con opacidad + `blur(6px→0)` + 8 px hacia arriba, 260 ms | Solo el contenedor de cada pantalla al cambiar de sección (no cada tarjeta) | «Cambiaste de lugar», con más calidad que un fundido plano |
| 2 | **Border Beam** (Magic UI) · Moving Border (Aceternity) | Un hilo de luz del acento que recorre el borde de la barra del Director | Solo mientras el Director está respondiendo (el estado que ya muestra los puntitos de escritura) | «Tu Director está trabajando». Es el momento vivo de la app |
| 3 | **Animated Shiny Text** (Magic UI) · Shiny Text (React Bits) | Un brillo suave recorre el texto de estado | Solo en etiquetas en vivo: «Editando tu video», «Escribiendo el guion», «Subiendo 63 %» | «Esto avanza ahora mismo». Lo distingue de los estados quietos |
| 4 | **Glare Hover** (React Bits) | Al pasar el mouse por una portada, un reflejo diagonal la cruza una vez (700 ms) | Tarjeta de video L y M (ronda 3) | Le da material a la portada inventada; se siente como una pieza física |
| 5 | **Animated List** (Magic UI) | Un aviso nuevo se abre en su lugar y empuja suavemente los demás hacia abajo (en vez de aparecer de golpe) | Campana y Bandeja › Avisos, solo con el aviso que entra (`isNew`) | «Llegó algo nuevo», sin saltos |
| 6 | **Click Spark** (React Bits) | Al aprobar, 8 rayitas salen del check verde y se desvanecen (420 ms), una sola vez | Botón Aprobar (en los 3 lugares) y el check de «aprobada» de la miniatura | Celebra la acción más importante del cliente; se suma al «revelado» de la ronda 3 |
| 7 | **Skeleton** (shadcn) | Las piezas que cargan muestran su forma real con un barrido de luz lento | «Cargando tu edificio…», miniaturas cargando y Métricas antes de los datos | «Ya viene», con la forma de lo que va a aparecer |

**Ya existe, no hace falta pedirlo:** **Number Ticker** (Magic UI) / **Count Up** (React Bits). Métricas ya cuenta hacia arriba en 650 ms con ease-out.

## Las que no (y por qué)

| Inspiración | Por qué no |
|---|---|
| Spotlight / Magic Card / Card Spotlight (luz que sigue al cursor) | Necesita leer la posición del mouse, o sea lógica en cada tarjeta. El Glare (#4) da el mismo efecto de «material» solo con CSS. Queda como propuesta |
| 3D Card tilt (Aceternity) | Muy de videojuego para una herramienta diaria y necesita lógica |
| Dock con lupa (Magic UI) | El menú lateral se usa decenas de veces al día: lo que se usa mucho no se anima |
| Background Beams · Aurora · Particles · Ripple · Lamp | Compiten con el fondo de grano y luz de la ronda 3 y serían «blobs» (prohibido en el brief) |
| Shimmer Button (Magic UI) | Brillo infinito en el botón principal: llama la atención todo el tiempo sin motivo |
| Marquee · Orbiting Circles | Adorno sin información |
| Text Generate Effect (palabra por palabra) | Para el chat del Director sería lindo, pero hay que partir el texto en la lógica. Queda como propuesta |
| Toasts apilados (Sonner, de shadcn) | Hoy sale un solo aviso a la vez; apilarlos exige lógica |

## PARA CLAUDE DESIGN (ronda 4)

```
RONDA 4 · ANIMACIONES CON SENTIDO (solo escritorio). Va después de cerrar la ronda 3.
Inspiradas en Magic UI, Aceternity, React Bits y shadcn, pero hechas en CSS: no instales nada. Reglas del brief v2 vigentes: curva cubic-bezier(.2,.8,.2,1), solo transform y opacity salvo las EXCEPCIONES de abajo, bucles solo en lo que está en vivo, y todo se detiene o queda en un fundido con «reducir movimiento». Anota cada una en NOTAS-DISENO.md.

1. ENTRADA DE PANTALLA (Blur Fade)
- Solo en el contenedor de cada pantalla al cambiar de sección: from{opacity:0; transform:translateY(8px); filter:blur(6px)} to{opacity:1; transform:none; filter:blur(0)}, 260 ms.
- EXCEPCIÓN: filter blur, un solo elemento a la vez. No lo pongas en cada tarjeta.
- Reducir movimiento: solo opacidad.

2. HILO DE LUZ EN LA BARRA DEL DIRECTOR (Border Beam)
- Solo mientras el Director está respondiendo (el estado que ya muestra los puntitos de escritura). Si en una pantalla ese estado no existe, no lo agregues.
- Cómo, sin pseudo-elementos: la barra con position:relative; overflow:hidden; border-radius:999px. Adentro, una capa absoluta (inset:-150%) con conic-gradient(from 0deg, transparent 0 290deg, var(--acc,#E8B84A) 340deg, transparent 360deg) que gira con transform:rotate (2.8 s, linear, infinite: es un indicador en vivo, como un spinner). Encima, el contenido de la barra con inset:1px y su fondo actual, para que solo se vea 1 px de luz en el borde.
- Al terminar de responder, la capa se desvanece en 220 ms.
- Reducir movimiento: sin giro; el borde queda en el color del acento al 60 % mientras responde.

3. BRILLO EN ESTADOS EN VIVO (Shiny Text)
- Solo en etiquetas de algo que avanza ahora: «Editando tu video», «Escribiendo el guion», «Subiendo …%», «Trabajando ahora».
- background: linear-gradient(90deg, #C9CFDA 0%, #F4F1EA 45%, #C9CFDA 90%); background-size:200% 100%; -webkit-background-clip:text; background-clip:text; color:transparent; animación de background-position de 100% a -100%, 2.4 s, ease-in-out, infinite.
- EXCEPCIÓN a «sin texto con degradado»: solo aquí, porque comunica «en vivo». El tono más oscuro (#C9CFDA) ya cumple el contraste.
- Reducir movimiento: texto fijo en #C9CFDA.

4. REFLEJO AL PASAR EL MOUSE (Glare Hover) · tarjeta de video L y M
- En la propia capa de la portada (no en una capa encima, porque las capas con pointer-events:none no reciben hover), agrega como fondo superior: linear-gradient(115deg, transparent 40%, rgba(255,255,255,.10) 50%, transparent 60%) con background-size 250% 100% y background-position 120% 0. Con style-hover pasa a -20% 0, con transition background-position 700 ms cubic-bezier(.2,.8,.2,1).
- EXCEPCIÓN: transición de background-position. Es un área chica y solo al pasar el mouse.
- Solo con (hover:hover) and (pointer:fine). Reducir movimiento: sin reflejo.

5. AVISO NUEVO QUE EMPUJA A LOS DEMÁS (Animated List) · campana y Avisos
- Solo el aviso que entra (isNew). Envuélvelo en un contenedor display:grid con la animación from{grid-template-rows:0fr; opacity:0} to{grid-template-rows:1fr; opacity:1}, 300 ms. El hijo lleva min-height:0 y overflow:hidden. Así los de abajo bajan suave, sin saltar.
- EXCEPCIÓN: anima grid-template-rows, un solo elemento y una sola vez.
- Reducir movimiento: solo opacidad.

6. CHISPA AL APROBAR (Click Spark)
- En el check verde que aparece al aprobar (en los 3 lugares donde se aprueba y en la miniatura «aprobada» de la ronda 3), agrega 8 rayitas decorativas de 2×8 px como hijos del check (contenedores visuales, sin lógica nueva). Cada una rota 45° más que la anterior y anima from{opacity:1; transform:rotate(Ndeg) translateY(-6px) scaleY(1)} to{opacity:0; transform:rotate(Ndeg) translateY(-18px) scaleY(.4)}, 420 ms, una sola vez. Color: el verde de «listo» y el acento, alternados.
- Se dispara cuando aparece el check. No agregues estados nuevos.
- Reducir movimiento: sin rayitas.

7. CARGANDO CON FORMA (Skeleton)
- Donde hoy hay «Cargando…» o una miniatura cargando, muestra la forma real (rectángulos con radio 12 en #151A24) con un barrido: linear-gradient(90deg, transparent, rgba(255,255,255,.05), transparent) que se desplaza con transform:translateX(-100%→100%), 1.6 s, ease-in-out, infinite (está cargando: es en vivo).
- Reducir movimiento: sin barrido; el bloque queda en opacidad .7.

NO HAGAS: luz que siga al cursor, tarjetas que se inclinen en 3D, menú con lupa, haces o auroras de fondo, brillo infinito en botones, marquesinas ni órbitas. Si crees que alguna hace falta, propónla en las notas.

PUNTO DE CONTROL 4: cuando termines, detente y avísame para exportar.
```
