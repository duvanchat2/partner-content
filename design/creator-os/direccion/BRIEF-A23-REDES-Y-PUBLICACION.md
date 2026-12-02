# Brief A23 · Mis redes, aprobación y publicación (02-12-2026)

**Decisión del director, aprobada por Duvan:**
- opción (a) para los enlaces: URL o `null` y, si es `null`, el aviso A15;
- los cambios B2–B7 en una sola tanda, en este orden: **B4 → B5 → B2/B3 → B6/B7**.

Origen: la opinión del supervisor del 02-12 (en el chat), a partir de los documentos del arquitecto.

**Textos:** el visto bueno explícito del dueño a cada texto no llegó: el mensaje decía «[pega los que apruebe Duvan]». Por eso todos los textos nuevos van como **PROPUESTA**:
- implementarlos tal cual y marcarlos con `<!-- PROPUESTA -->`;
- listarlos en NOTAS para que el dueño los confirme.

## Modelo de datos (que coincida con el motor; usar estos nombres exactos en los datos de ejemplo)
- **Red:**
  - `estado` = `conectada` | `conectando` | `sesion_caida` | `sin_conectar` | `error`;
  - `handle` (p. ej. `@dralaura`);
  - `metricasAt` (ms);
  - `fuente` = `navegador` | `api`.
  - Mapeo desde el estado actual de `__coNets`: `ok` → `conectada`, `warn` → `sesion_caida`, `off` → `sin_conectar`. `conectando` y `error` son nuevos. Mantén `__coNets` y el evento `co-nets` con los nuevos campos.
- **Pieza:**
  - `estado` = `por_aprobar` | `aprobada` | `programada` | `publicando` | `publicada` | `fallida`;
  - `red`, `cuenta`, `fechaHora` (ms o ISO), `bloqueada` (pasa a `true` al aprobar), `url` (o `null`), `error`.
  - La Bandeja, la Vista previa, el Calendario y el Director leen red, cuenta, fecha y hora de la pieza: ni un solo valor fijo.

## Cambios (en este orden)
1. **B4 · Red, cuenta y fecha antes de Aprobar.**
   - En la tarjeta de Para aprobar, sobre los botones, va la línea «TikTok · @dralaura · Hoy 7:00 pm» (ícono de la red, 14–15 px, #a6a6a6). Lo mismo en la Vista previa.
   - El aviso al aprobar usa los datos de la pieza: «Aprobado · sale hoy 7:00 pm en TikTok». Hoy el texto «sale mañana 7 pm» está fijo; ese valor se va.
   - Al aprobar, `bloqueada = true`: la línea gana un candado (`lock`) y la píldora «Aprobado». Hora y red no se pueden cambiar; para cambiarlas, usar Deshacer o «Pedir cambios».
   - En el Calendario, una pieza bloqueada no se arrastra; al intentarlo sale el aviso «Ya está aprobada. Pide cambios para moverla» (PROPUESTA).
2. **B5 · Confirmación de publicación.**
   - `publicando`: píldora con punto azul, «Publicando…».
   - `publicada`: aviso «Publicado ✅ · Ver en Instagram». El botón abre `url` o, si es `null`, el aviso A15.
   - `fallida`: aviso «No se pudo publicar en Instagram · Reintentar», más una entrada en la campana y otra en Bandeja › Te preguntan con [Reintentar] [Ver detalle]. `error` se muestra en lenguaje simple.
   - Para la demo: frames o props `publicando`, `publicada` y `fallida`, y una pieza de ejemplo en cada estado en el Calendario.
3. **B2 · Estado `conectando`.**
   - En Mis redes: píldora de humo con punto ámbar «Conectando…», la línea «Abriendo Instagram en tu navegador» (PROPUESTA) y el botón «Cancelar», que vuelve a `sin_conectar`.
   - El estado `error` sigue con su paso de Reintentar.
4. **B3 · Fuente y antigüedad de los números.**
   - En Métricas, bajo el título: «Datos de hace 3 h · Instagram», calculado desde `metricasAt`, más «desde tu navegador» o «por la conexión oficial» según `fuente` (PROPUESTA).
   - Con `sesion_caida`: punto ámbar y «Sesión caída: números de hace 2 días · Volver a entrar», que lleva a Mis redes.
   - Mis redes ya dice «Actualizado hace 2 h»: que use el mismo cálculo.
5. **B6 · Riesgo de bloqueo, sin asustar.**
   - En el modal de Conectar, una línea gris: «Publicamos desde tu navegador, como lo harías tú. Si Instagram pide verificar, te avisamos» (PROPUESTA).
   - En Ayuda, una 4.ª pregunta: «¿Es seguro conectar mis redes?» (PROPUESTA), con 2 frases.
   - Nada en rojo y sin íconos de alerta.
6. **B7 · Desconectar = olvidar la sesión.**
   - Nueva confirmación: «¿Desconectar Instagram? Dejamos de publicar y medir, y olvidamos tu sesión. Para volver, entras de nuevo» (PROPUESTA).
   - Al confirmar, la red pasa a `sin_conectar` y se borra el `handle` que se muestra.

## Calidad y verificación
- MOUSTRO §6:
  - 44 px;
  - `style-focus-visible`;
  - solo `transform` y `opacity`;
  - «reducir movimiento»;
  - 0 desbordes y 0 errores a 1440 y 1280;
  - teclado de punta a punta.
- Que no haya regresiones en la auditoría ni en A15–A22.
- Un commit: «diseño: A23 – redes, aprobación y publicación».
