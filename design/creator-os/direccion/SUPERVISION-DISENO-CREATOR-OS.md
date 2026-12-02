# Supervisión de diseño · Creator OS (rediseño)

Base del rediseño: el paquete de Claude Design (`creeator_os (1).zip`, con `edificio3d.js`). La versión anterior de la plataforma no se usa.
Alcance actual: **solo escritorio**. El celular queda para después.
Revisado el 30-11-2026 a 1440 px.

## 1. Diagnóstico del supervisor (por qué se ve "plano")

En orden de impacto:

1. **El edificio 3D no combina con la app.** Es la pantalla principal y, en modo día (el que sale por defecto), se ve con cielo celeste, edificios grises y luz plana. Alrededor, la app es oscura, cálida y dorada. Parece de otro producto. El modo noche existe (prop `cielo="noche"`), pero solo baja la luz: no prende ventanas ni pisos.
2. **Sin profundidad.** Los paneles son `#12161F` sobre `#0B0D12` con un borde de 1 px. Solo los elementos flotantes tienen sombra. No hay niveles de elevación ni luz.
3. **No hay estados de foco ni de presión.** En todos los archivos hay 41 `style-hover`, **0 `style-focus`** y **0 `style-active`**. Los botones no responden al clic y con teclado no se ve dónde estás.
4. **Tipografía sin escala.** Se usan **20 tamaños distintos** (de 10 a 56 px). Por eso la jerarquía se ve pareja.
5. **Radios sin escala.** Hay 15 valores (3, 4, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 24, 40, 999).
6. **El movimiento no es un sistema.** Hay más de 60 `@keyframes` con valores propios por archivo. Hay `transition: width .45s linear`. No hay escalonado en las listas.
7. **Contraste:** `#7B8494` pasa sobre fondo (5,2) y panel (4,8), pero **falla sobre `#1A2030`** (4,3). No usarlo en hover ni en paneles elevados.

Lo que ya está bien y no se toca: la paleta y los tokens de estado, el contraste del acento (9,8:1), el cambio de acento por marca, los textos cortos y la estructura de navegación.

Pendiente para cuando se haga el celular: a 390 px, el aviso de entrada («Se desconectaron los discos…») tapa el título y los contadores.

## 2. Brief v2: pégalo al agente de diseño

```
Eres el director de arte de Creator OS (KENNY&CO) y ejecutas el rediseño visual aquí, en Claude Design. Eres el único que edita los archivos. Un supervisor de diseño analiza, da la dirección y revisa tu trabajo en dos puntos de control (le llega el handoff exportado).

CONTEXTO
- Plataforma donde un equipo de IA (17 personajes en un edificio 3D) crea contenido para redes de un cliente (ej.: Dra. Laura, odontóloga). El cliente habla con el «Director», aprueba piezas y mira resultados.
- Público no técnico: «que lo entienda un niño de 5 años». Nunca «agente», «prompt», «MD».
- Respeta el README del handoff (tokens, pantallas, reglas) y las decisiones del equipo (PLAN-V2 y DISENO-V2 del repo duvanchat2/partner-content): menú «5 íconos + Más», «un edificio y un chat», textos de una línea. Si este brief choca con ellas, gana este brief en lo visual; en estructura y textos ganan ellas, salvo lo que diga AUTORIZACIONES.

ALCANCE
- SOLO ESCRITORIO en esta ronda (device="desktop", 1440 px; revisa también 1280 para que nada se monte). No edites ni revises la versión de celular. Tampoco la rompas: si un estilo es compartido, no lo cambies de forma que empeore el celular.

OBJETIVO
Que deje de verse plano y se sienta premium: profundidad, jerarquía clara, estados vivos y movimiento con intención. Oscuro, cálido y con calma. No quiero que parezca un videojuego ni una plantilla.

REGLAS (no negociables)
1. No toques la lógica: ni {{ huecos }}, onClick, <sc-if>, <sc-for>, ni support.js. Dentro de la clase Component SOLO puedes cambiar VALORES DE ESTILO Y ANIMACIÓN (colores, tamaños, radios, sombras, duraciones, curvas, delays y nombres de @keyframes en los objetos style y en los strings de animation/transition). No cambies datos, estado, eventos, condiciones ni la estructura que devuelve. Las únicas excepciones son las de AUTORIZACIONES, más abajo.
2. Estilos en línea (style, style-hover, style-active, style-focus). En <helmet><style> solo @font-face, @keyframes y resets de body.
3. No cambies textos ni flujos, salvo lo que dice AUTORIZACIONES. Si otro texto debe cambiar, propónlo en las notas.
4. Contraste 4,5:1 en texto. #7B8494 nunca sobre #1A2030. Conserva los aria-label.
5. El acento viene por prop (accent): nunca escribas #E8B84A a mano donde debería ir el acento.
6. Sin emojis nuevos, sin texto con degradado, sin glassmorphism decorativo, sin blobs. Íconos: Material Symbols Rounded.
7. Liviano: CSS/SVG, sin librerías nuevas. Solo animas transform y opacity; nunca uses «transition: all».

SISTEMA (aplícalo tal cual; si algo no encaja, anótalo y pregunta)
Tipografía (6 pasos, nada fuera de aquí):
  12 etiqueta (JetBrains Mono 700, MAYÚSCULAS, .1em) · 14 secundario · 16 texto (base) · 20 título de tarjeta (Plus Jakarta 700) · 28 título de pantalla (DM Serif) · 40 números y hero (DM Serif, letter-spacing -0.02em, line-height 1.05).
  Los números comparables van con font-variant-numeric: tabular-nums.
Espaciado: escala de 4 (4, 8, 12, 16, 24, 32, 48). Grupos apretados y separación generosa entre secciones.
Radios: 999 pastillas y botones · 16 tarjetas y paneles (el de DISENO-V2) · 12 elementos internos · 8 chips.
Elevación (3 niveles, aplicados igual en todas las pantallas):
  N0 fondo #0B0D12, con una luz ambiental muy sutil del acento arriba (radial, 6–8 % de opacidad).
  N1 panel #12161F + borde 1px #232A38 + luz en el borde superior: inset 0 1px 0 rgba(255,255,255,.04).
  N2 elevado/hover #1A2030 + sombra 0 1px 2px rgba(0,0,0,.4), 0 8px 24px rgba(0,0,0,.28).
  Flotante (toasts, menús, modales) 0 24px 60px rgba(0,0,0,.5). Desenfoque de fondo SOLO en la barra del Director, porque flota sobre contenido.
Estados de botón (mismo patrón en todos):
  hover → sube a N2 o brillo +6 %, 160 ms · active → scale(.97), 120 ms · focus → box-shadow 0 0 0 2px #0B0D12, 0 0 0 4px (acento) · deshabilitado → opacidad .45, sin hover.
  Agrega style-active y style-focus a TODO lo que se puede clicar (hoy hay 0).
Movimiento:
  Curva única: cubic-bezier(.2,.8,.2,1) (la de DISENO-V2; ya es la que más se usa). Duraciones: 140 ms (clic/hover), 220 ms (estándar), 360 ms (paneles, hojas, modales). La salida siempre más rápida que la entrada.
  Entradas: opacity 0→1 + translateY(8px)→0. Nunca desde scale(0); si escala, desde .96.
  Listas (Bandeja, Por hacer, Ganadores, tareas): escalonado de 40 ms, máximo 6 elementos; el resto entra junto.
  Métricas: las barras crecen desde abajo con escalonado de 15 ms y los números grandes cuentan hasta su valor solo la primera vez (600 ms, como dice DISENO-V2).
  Unifica los @keyframes: cada archivo conserva su prefijo, pero los valores son los mismos en todos (in, pop, pulse).
  Prohibido: linear para movimiento, animar acciones de teclado, pulsos infinitos en algo que no esté «en vivo».
  prefers-reduced-motion: los bucles se detienen; quita desplazamientos y escalas y deja fundidos cortos de opacidad.
  Los bucles se pausan cuando la pestaña no se ve (DISENO-V2 §8). Si eso exige lógica, anótalo como propuesta.

EDIFICIO 3D (edificio3d.js)
- Está en design/creator-os/archivos/edificio3d.js: three.js desde CDN, torre de 5 niveles, ala de Redes y 17 personajes de cubos y cilindros. Creator OS v2.dc.html lo carga en «Mi edificio».
- Puedes mejorar SOLO lo visual:
  · colores y materiales (this.M('#hex'), roughness/metalness),
  · luces (intensidad, color, sombras), cielo y niebla (applySky, en día y en noche),
  · proporciones de piezas decorativas (plantas, ventanas, letreros, logo de azotea),
  · estilo de las etiquetas HTML flotantes (nombres, globitos), también con estilos en línea.
- NO cambies:
  · la API pública que usa Creator OS v2 (constructor, opciones como onDept/onAgent, métodos como handoff(), ids de agentes y departamentos),
  · la lógica de clic, hover, arrastrar para girar ni las animaciones de estado (reposo, trabajando, caminando, listo),
  · el número de personajes ni a qué piso pertenecen.
- Colores por departamento (mantenlos o propón variaciones en NOTAS-DISENO.md antes de aplicarlas):
  Dirección #E8B84A · Estrategia #5B8CFF · Ideas y guiones #A47BFF · Producción #F2545B · Calidad #3DD9A8 · Instagram #E1306C · TikTok #22D3E6 · YouTube #FF3B30.
- Dirección visual:
  · DÍA (sale por defecto): que deje de verse gris y plano. Luz cálida de tarde, sol más rasante con sombras suaves, cielo y niebla que se funden con la app oscura en los bordes, edificios de la ciudad en tonos más profundos para que la torre resalte.
  · NOCHE (cielo="noche"): hoy solo baja la luz. Prende las ventanas y los pisos activos con luz emisiva suave del color de cada departamento, y deja la ciudad como siluetas azul-gris oscuras.
  · Que el cambio de día por defecto a noche (o a «hora dorada») sea una PROPUESTA en las notas: el valor por defecto vive en la lógica y no se toca.
  · Etiquetas flotantes: hoy son pastillas blancas que chocan con la app. Pásalas al lenguaje de la app: superficie oscura N2, borde #232A38 y punto o chip del color del departamento.
- Rendimiento: nada de modelos .glb, texturas pesadas ni postprocesado. Solo geometrías simples y pocos materiales. No subas la resolución de sombras ni agregues luces que proyecten sombra. Debe correr fluido en un portátil normal.
- Para revisarlo: abre «Creator OS v2.dc.html» (pantalla Edificio, en día y en noche) y «Personajes 3D.dc.html».

AUTORIZACIONES (aprobadas por el dueño del producto; hazlas por separado de lo visual y anótalas en NOTAS-DISENO.md con antes → después)
A1. (Retirada: el menú «5 íconos + Más» es decisión del equipo en PLAN-V2. No lo cambies. Si al terminar crees que en escritorio conviene mostrar todas las secciones, déjalo como propuesta en las notas, con una captura.)
A2. Campana y Bandeja › Avisos: que sean la misma fuente. La campana es una vista rápida de los mismos avisos de la Bandeja (los más recientes primero, con un enlace «Ver todos en la Bandeja»). El número de la campana, el de la pestaña Avisos y el del ícono de Bandeja cuentan lo mismo: los avisos sin leer. Cambia solo lo necesario en Component para que lean la misma lista; no cambies qué hace cada aviso al tocarlo.
A3. (Retirada: «Se desconectaron los discos, Mauricio» y «Subí tu reel a las 7:00 pm ✅» son textos del equipo. No los cambies.)
A4. Datos de la demo: los seguidores de Instagram de la Dra. Laura son 18.420 en todas partes. Ajusta Métricas (tarjeta, texto de resumen y escala de la gráfica) para que cuadre con Mis redes, manteniendo proporciones creíbles.

CÓMO TRABAJAR
1. Antes de cambiar nada, guarda una versión o un duplicado llamado «Base sin cambios». Es la referencia para comparar.
2. Revisa en los «* Lienzo» solo la parte de escritorio.
3. PUNTO DE CONTROL 1: escribe en NOTAS-DISENO.md tu diagnóstico (5–8 problemas por impacto) y cómo vas a aplicar el sistema. Aplícalo SOLO en Creator OS v2 (barra lateral, encabezado, píldora de contadores, barra del Director, campana) y en la Bandeja (Avisos y Tu contenido). DETENTE: avisa para exportar el handoff y espera la revisión del supervisor.
4. Con el visto bueno, haz primero A2 y A4 y luego sigue pantalla por pantalla aplicando también los HALLAZGOS DE LA AUDITORÍA: edificio3d.js (día y noche), Avisos, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio de video y Chat Agente. Incluye las miniaturas con dirección de arte y los estados vacíos.
5. Por cada cambio, anota en NOTAS-DISENO.md: pantalla · elemento · antes → después · por qué.
6. PUNTO DE CONTROL 2: al terminar, revisa cada pantalla a 1440 y 1280 (nada se sale ni se monta, sin scroll horizontal), con teclado (el foco siempre se ve) y con «reducir movimiento». DETENTE para la revisión final.

ENTREGA
Al final de NOTAS-DISENO.md: el sistema aplicado, las pantallas tocadas y lo que propones pero no hiciste (textos, funcionalidad o valores por defecto). Por ejemplo: el cielo por defecto o el menú sin «Más» en escritorio.
```

## 3. Cómo voy a revisar en cada punto de control

- Me pasas el handoff exportado (zip). Lo comparo archivo por archivo contra el zip original y abro yo mismo cada pantalla a 1440 px, antes y después.
- Mido en el código que no haya tamaños, radios ni sombras fuera del sistema.
- Reviso que todo lo que se puede clicar tenga `style-focus` y `style-active`.
- Reviso el contraste y el modo «reducir movimiento».
- Reviso en el diff que la lógica no cambió: en `Component` solo pueden cambiar valores de estilo y animación, salvo A2 y A4, que reviso aparte. Tampoco pueden cambiar `{{ }}`, `onClick` ni, en el edificio, su API y sus animaciones de estado.
- Te doy un veredicto: **aprobado / aprobado con cambios / rehacer**, con la lista exacta de correcciones para Claude Design.
