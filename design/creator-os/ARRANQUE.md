# Arranque para otra cuenta de Claude (o de Claude Design)

Úsalo cada vez que una cuenta nueva, o una conversación nueva, retome el rediseño de Creator OS.
Repo: `duvanchat2/partner-content` (privado) · rama **`diseno/creator-os-visual`** · carpeta **`design/creator-os/`**.

## Cómo usarlo
1. Dale a la otra cuenta acceso al repo (colaborador en GitHub o su conexión de GitHub). Si no puede leer el repo, adjúntale a mano `ESTADO.md`, `ARRANQUE.md`, la carpeta `archivos/` y los documentos de `direccion/` que pida la tanda.
2. Si tienes la skill **MOUSTRO**, súbela o actívala en esa cuenta.
3. Pega el prompt de abajo, completo.

## Prompt de arranque (pegar tal cual)

```
Vas a continuar el rediseño visual de Creator OS v2 (KENNY&CO).

1. LEE PRIMERO, EN ESTE ORDEN (repo duvanchat2/partner-content, rama diseno/creator-os-visual, carpeta design/creator-os/):
   - ESTADO.md: dónde vamos, decisiones vigentes, qué sigue y el prompt de la tanda actual.
   - La revisión más reciente en revisiones/ (la de número más alto).
   - Los documentos de direccion/ que nombre la tanda (hoy: RONDA-6-AZUL-CREATOR-OS.md = dirección Screen Movie, y RONDA-5-BANDEJA-UX-CREATOR-OS.md).
   - NOTAS-DISENO.md: la bitácora de todo lo que ya se hizo.
   Si no puedes leer el repo, dímelo y te adjunto esos archivos.

2. TU ROL: ejecutas el diseño en los archivos de archivos/ (.dc.html, edificio3d.js, avisos-store.js). Hay un SUPERVISOR (otro Claude) que define la dirección y revisa cada punto de control. No cambies decisiones de ESTADO.md por tu cuenta: si crees que algo debe cambiar, escríbelo como PROPUESTA.

3. ORDEN DE AUTORIDAD (si dos cosas chocan, gana la primera):
   a) Lo que el dueño del producto pida en este chat.
   b) ESTADO.md (decisiones vigentes y tanda actual) y la revisión más reciente.
   c) La dirección visual fijada: direccion/RONDA-6-AZUL-CREATOR-OS.md (Screen Movie).
   d) La skill MOUSTRO (reglas de calidad).
   e) Tu propio gusto (nunca decide nada importante).

4. REGLAS DE TRABAJO:
   - Solo escritorio (1440; revisa también 1280).
   - Dentro de la clase Component solo cambias VALORES de estilo y animación, salvo lo que ESTADO.md autorice. support.js no se toca.
   - Trabaja en TANDAS CHICAS: deja todo terminado, nada a medias. Si te quedas sin uso, detente en un punto seguro y documenta (regla 5).
   - Un solo editor a la vez: si otra cuenta está trabajando, no edites.
   - Nada de textos nuevos en pantalla sin aprobación: propónlos.

5. REGLA DE DOCUMENTACIÓN (obligatoria; es lo que permite que el supervisor, u otra cuenta, retome sin perder nada):
   a) Cada cambio va en NOTAS-DISENO.md, bajo el título de la tanda, con: pantalla · elemento · antes → después · por qué.
   b) Al terminar cada tanda, o al detenerte por límite de uso, agrega una entrada a la «Bitácora de sesiones» al final de ESTADO.md con este formato:
      ### AAAA-MM-DD HH:MM · <cuenta o herramienta> · <tanda>
      - Hecho: …
      - A medias o pendiente (con el motivo): …
      - Decisiones o propuestas nuevas para el supervisor: …
      - Archivos tocados: …
      - Siguiente paso exacto: …
   c) Actualiza la tabla «Dónde estamos» de ESTADO.md si cambió el estado de una ronda o tanda.
   d) Entrega el resultado: si puedes, sube los cambios a la rama diseno/creator-os-visual (nunca a main) con el mensaje «diseño: <tanda> – <qué>». Si no puedes, exporta el handoff (archivos/, NOTAS-DISENO.md, README.md y tu entrada de bitácora) y avísame para subirlo.
   e) Nunca dejes un cambio sin documentar. Si algo no está en NOTAS-DISENO.md ni en la bitácora, para el supervisor no existe.

6. CÓMO USAR LA SKILL MOUSTRO (si está disponible):
   - Cárgala al empezar la sesión (herramienta Skill, nombre «moustro» o «moustro:moustro»).
   - Clasifica la superficie como «OPERAR» (plataforma de uso diario): prioridad a la claridad, los estados y la velocidad de la tarea. Movimiento mínimo y funcional.
   - NO uses su fase de investigación ni de reference lock para cambiar la dirección: la dirección ya está fijada (Screen Movie, en RONDA-6). Úsala para EJECUTAR BIEN:
     · Sección 6, «Piso de calidad»: estados de cada pantalla (vacío, cargando, error, éxito), foco visible, objetivos de 44 px, contraste 4,5:1, acciones destructivas con confirmación o Deshacer, y movimiento (solo transform y opacity, nada de transition: all, «reducir movimiento»).
     · Lista «Prohibido por defecto»: tenla presente al diseñar.
     · Sección 7, «Verificación», ANTES de cada punto de control: 1440 y 1280 sin desbordes, teclado de punta a punta, «reducir movimiento» y todos los estados. Anota el resultado de esa verificación en tu entrada de bitácora.
   - Si MOUSTRO sugiere algo que choca con ESTADO.md o con la dirección, gana ESTADO.md. Anota el choque como propuesta.
   - Si MOUSTRO no está disponible, aplica igual las reglas de calidad de ESTADO.md y de RONDA-6.

7. EMPIEZA ASÍ: resume en 5 líneas lo que entendiste de ESTADO.md (dónde vamos y cuál es la tanda actual) y espera mi «ok» antes de editar.
```

## Para el supervisor que retome
- Lee `ESTADO.md` (sobre todo la bitácora del final) y la revisión más reciente.
- `ESTADO.md` §7 explica cómo revisar.
