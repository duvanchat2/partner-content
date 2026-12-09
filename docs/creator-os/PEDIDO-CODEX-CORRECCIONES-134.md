# Pedido para Codex · correcciones tras el PR #134 (07-12-2026)

Lo que quedó por corregir después de T1–T6 (#128, #133, #134), en este orden. Si no alcanza todo, entrega lo que funcione y di en el PR qué falta.

## Por qué existe este PR
`scripts/paquete-cliente.sh` copia `instalador/`, `plugin/`, `plataforma/`, `INSTALAR.md` y `CONTRATO-DATOS.md` de este repo hacia `creator-os`. En `creator-os` se hicieron cambios directos (sus PR #5, #6, #7 y #8) que **esta fuente no tenía**: la próxima vez que se empaquetara, se habrían borrado. Claude ya los **portó en el primer commit de esta rama** (`75d2e5b`), idénticos a los de `creator-os`:

| Qué | Archivos |
|---|---|
| Instalador que instala lo que falte y guía la clave de AssemblyAI | `instalador/instalar.ps1`, `instalador/Instalar Creator OS.command`, `INSTALAR.md`, `docs/creator-os/ENSAYO-INSTALADOR.md` |
| Ronda y agentes con el navegador integrado (0.3.18) | `plugin/skills/ronda-oficina/SKILL.md`, `plugin/agents/{analizador,community,referenciador}.md`, `plugin/commands/{instalar,actualizar}.md`, `plugin/plantillas/permisos-ronda.json` |
| Estudio de video con el progreso por video (0.3.19) | `plataforma/v2/Estudio de video.dc.html`, `plataforma/v2/co-motor.js`, `docs/creator-os/CONTRATO-DATOS.md`, `plugin/skills/ronda-oficina/SKILL.md` |
| Versión | `plugin/.claude-plugin/plugin.json` → 0.3.19 |

Qué hace el Estudio nuevo (cliente real): un bloque por video con su estado (esperando / trabajando / listo / error), la respuesta de la oficina, **sus** pasos y sus vistas previas con Aprobar y Pedir cambios; las piezas se ligan por su campo `pedido` (o por el id `<pedido>-<n>`) y las demás van en «Otros videos». El Editor solo cuenta como «trabajando» si su `at` tiene menos de 45 min; si no, dice «El Editor está libre. Último trabajo hace X». `co-motor.js` lee los pedidos del Editor (`M.pedidos`, evento `co-pedidos`). La demo (`cid demo`) no se tocó.

## Reglas (las mismas del pedido anterior, con esta diferencia)
- **Rama y PR:** sigue en `codex/correcciones-tras-134` (ya existe, con el commit de Claude y este pedido). **Un commit por tarea** (`T7: …`), push después de cada uno, el PR queda **en borrador**. No hagas push a `main`.
- **No toques `plugin/` ni `instalador/`** (son de Claude; ya están portados). Si una tarea necesita un cambio ahí, escríbelo en el PR.
- **No toques** `clientes/`, `creator-os.env`, `.venv/` ni respaldos. No muestres ni guardes claves. No pongas nombres, enlaces ni datos de clientes en el repo (es público).
- **La demo (`cid demo`) tiene que verse igual.** Lo de clientes reales va con `window.__coReal`.
- **Pruebas:** cada tarea lleva su prueba en `tests/e2e`. Al final corre `npm.cmd test` en `tests/e2e` y `python -m pytest -q tests` y pega el resultado en el PR. **No amplíes plazos ni silencies errores sin evidencia** (en #134 se ampliaron varios límites).
- Lo que no puedas ejecutar (`window.claude` real, la ronda, la extensión de Chrome) simúlalo y márcalo como **supuesto**.
- Al terminar, en la descripción del PR: una tabla por tarea (qué cambió, cómo se comprueba, qué falta).

---

## T7 · Pruebas del Estudio nuevo (primero)
**Hoy:** el commit de Claude cambió el Estudio real y **nadie corrió el E2E**. `tests/e2e/estudio-final.spec.js` (y cualquier prueba que toque el Estudio) puede romperse por el nuevo diseño y los textos.
1. Corre la suite y arregla lo que se rompa **adaptando la prueba al nuevo diseño**, no al revés (salvo que un cambio del Estudio sea un error: dilo en el PR).
2. Agrega pruebas con `window.__coMotor` simulado:
   - Editor `libre` con `at` de hace 46 h y 8 pasos sin `pedido` → **no** muestra pasos ni «de N pasos»; dice «Último trabajo hace 2 días».
   - Editor `trabajando` con `at` de hace 3 min y pasos con `pedido` → cada video ve solo los suyos.
   - `trabajando` con `at` de hace 2 h → cuenta como libre. Sin `at` → libre.
   - Pedido en `error` muestra la respuesta; pedido `hecho` sin vista previa lo dice.
   - Pieza sin pedido → «Otros videos». Pieza ligada por `<pedido>-<n>` → en su video.
   - Subida: error de 20 MB, éxito («Pedido enviado») y botón deshabilitado mientras sube.
   - Aprobar y Pedir cambios siguen guardando (`marcarPieza`, `rehacer`).
3. Accesibilidad: el botón de subir, el `status` y los `alert` siguen siendo localizables por rol y nombre.

**Hecho cuando:** suite completa en verde, la demo igual, y `scripts/paquete-cliente.sh` sobre un clon de `creator-os` no deja diferencias inesperadas (el script regenera `README.md` y `.gitignore`; explica en el PR cualquier otra).

## T8 · Métricas: fechas fijas y ceros que no son ceros
**Hoy** (`plataforma/v2/Metricas.dc.html`; visto en un cliente real el 07-12):
- Las fechas del eje y de las tarjetas son fijas: `27 de oct … 25 de nov` (`const xl`, línea ~317, y los `sub: '27 de oct – 25 de nov'`, 4 veces), aunque «hoy» sea 7 de diciembre.
- Con datos `null` (Instagram por navegador solo trae seguidores) el texto dice «sumó **0** seguidores nuevos, se fueron **0** y el neto fue **0** … **0** guardados y **0** compartidos». Un `null` no es un 0: el cliente lee «no gané nada».
1. Con cliente real, calcula el rango «últimos 30 días» desde hoy (o desde `vivo/metricas.<red>.al`). La demo conserva sus fechas.
2. Si un dato es `null`, no lo conviertas en 0: «Aún no tengo estos números por navegador» (o equivalente) en la frase y «—» en las tarjetas.
3. Pruebas: Instagram solo con seguidores; YouTube completo; todo `null`; la demo igual.

## T9 · Inicio: la afirmación «abre más rápido» no está respaldada
**Hoy:** la medición de #134 (CPU ×4, 4G simulada) dice: primer texto 1367 → 1728 ms, clic 1411 → 1792 ms, 3D 9206 → 26067 ms, y **Babel 0 ms antes y después**: la ruta medida nunca ejecutó Babel, así que no se probó que el precompilado ayude. El propio PR reconoce «no se demuestra una aceleración». Aun así las notas con las que se preparó la actualización a 0.3.17 decían «Inicio abre más rápido».
1. Mide en una ruta que **sí** compile con Babel (con y sin `inicio.precompiled.js`, misma red y CPU, 5 repeticiones, mediana) y guarda el JSON en `tests/e2e/evidencia/`.
2. Si hay mejora real: documéntala con números. Si no: **di que no la hay**, y propón qué sí la daría (o revierte lo que solo agrega complejidad).
3. No uses la palabra «más rápido» en `CHANGELOG.md` ni en textos al cliente sin esa evidencia.

## T10 · `CHANGELOG.md` está parado en 0.3.6
**Hoy:** el archivo dice que cada versión se anota en lenguaje simple, pero va de 0.3.6 a… nada: faltan **0.3.7 a 0.3.19**.
1. Reconstruye cada entrada desde el historial de git y las notas de los PR (lenguaje simple, para clientes, sin tecnicismos).
2. 0.3.17: lo que sí está probado (Estudio real con subida de hasta 20 MB, métricas con origen y edad, aviso de oficina sin señal). **Sin** afirmar velocidad (ver T9).
3. 0.3.18: la oficina lee las redes con el navegador integrado de la app de Claude o con la extensión; 0.3.19: el Estudio muestra el progreso de cada video y no muestra pasos viejos; instalador que instala lo que falte y guía la clave de AssemblyAI.

## T11 · `resumen.motivo` (T4): código sin quien lo escriba
**Hoy:** `co-motor.js` (~línea 393) lee `resumen.motivo === 'limite_uso'`, pero **ninguna parte de la ronda lo escribe** (T4 lo dejó como «propuesta de contrato»). Mientras tanto, la explicación probable nunca aparece.
Decide y deja constancia en el PR, en uno de estos dos sentidos:
- **Implementar:** define en `CONTRATO-DATOS.md` quién lo escribe y cuándo (una ronda que falla por límite de uso no puede escribir; probablemente lo escribe la **siguiente** ronda al ver el hueco) y escribe en el PR el texto exacto que `plugin/skills/ronda-oficina/SKILL.md` debe incluir. Claude lo aplica.
- **Retirar:** quita el código y la prueba, y deja solo el aviso genérico «sin señal».

## Estado al 09-12-2026
- **T7 y T8:** hechos por Codex en esta rama (#135).
- **T9, T10 y T11:** siguen con Codex en esta rama.
- **T12, T13, T14 y T15: hechos por Claude** en la punta de la pila (#139, rama `fix/desktop-opcional`), porque prueban código que solo existe en #136–#138: `tests/e2e/claude-136-138.spec.js` (25 pruebas), `oficina-final.spec.js` actualizado (T4: «encendida» a los 10 min y caso nuevo «Falta una ronda» a 1 h, por el estado de la ronda de 0.3.20) e `inicio.precompiled.js` regenerado con `scripts/precompilar-inicio.cjs`. La guardia de T15 ya existía: `inicio-final.spec.js` exige `window.__coPrecompiledUsed`. Suite completa sobre la pila con T7 y T8 incluidos: **117 de 117** (`tests/e2e/evidencia/claude-t12-t15-suite.txt`). Después, el icono de la app pasó a la marca «K» de KENNY&CO y se repitieron las 12 pruebas afectadas (icono, demo, precompilado y T4): 12 de 12.
- **Al mezclar la pila:** cada PR intermedio (#136–#138) tiene el precompilado viejo; solo #139 lo trae al día. Mezclarlos juntos o en orden hasta #139 antes de empaquetar.

## T12 · Pruebas del onboarding (cliente real)
**Hoy:** Claude cambió el primer uso de un cliente real (commit de esta rama): aviso amable «Tu oficina se está preparando…» si no hay `resumen.at` y el cliente tiene menos de 3 h (`creado` o `instalacion.at`); tira «Tus primeros pasos» en el Edificio (`data-testid="primeros-pasos"`: oficina, redes, primeras ideas, primera pieza aprobada, con progreso real y botón «Ocultar», `localStorage co-primeros-v1`); guía de 4 pasos para clientes reales (3 si la tira no se muestra) y el chat **no** se abre encima del edificio mientras dura la guía. La demo no cambió. Nadie corrió el E2E con esto.
1. Casos con `window.__coMotor` simulado: **nuevo** (sin redes, sin piezas, sin señal, `creado` de hace 5 min → mensaje «se está preparando», tira con «Conecta tus redes» como siguiente paso), **a medias** (red conectada + señal + una pieza pendiente → siguiente «Aprueba tu primera pieza»), **completo** (tira oculta, guía de 3 pasos), **instalado hace 30 h sin señal** (mensaje «Todavía no llega una señal…», no el de «preparando»), **Ocultar** (persiste al recargar) y **demo** (sin tira, guía de 3 pasos con los textos de siempre).
2. Guía: con la guía abierta, tocar la caja de mensaje **no** abre el panel del chat; al terminar la guía, sí.
3. Revisa que las pruebas T4 existentes del aviso de oficina («señal tardía», etc.) sigan en verde: solo cambia el caso «sin `at` y cliente de menos de 3 h».
4. Decide si la tira necesita su versión móvil (hoy se parte en dos filas en ancho estrecho); si hay que ajustarla, hazlo en `Creator OS v2.dc.html`.

**Hecho cuando:** pruebas verdes, demo igual, y la guía y la tira usables con teclado (orden de tabulación y `aria-label` de cada paso).

## T13 · Pruebas del estado de la ronda y del icono (cliente real)
**Hoy:** Claude cambió el aviso de «oficina encendida» por un estado de la ronda con contador (`M.estadoRonda()` en `co-motor.js`; etiqueta `data-testid="office-level"` dentro de `office-status`), y la app instalada fija un icono con la marca (`appIcon()` en `Creator OS v2.dc.html`, vía `desktop.app.dock.setIcon`). Nadie corrió el E2E con esto.
1. Casos con `window.__coMotor` simulado (`clientes/{cid}.ronda.intervalo_min` y `vivo/resumen.{at, rondas_total, rondas_hoy, rondas_dia}`): **activa** (última ronda hace 7 min, cada 30 → «Activa», «Última ronda hace 7 minutos», «12 rondas hoy · 48 en total»), **falta ronda** (hace 80 min → «Falta ronda»), **inactiva** (hace 5 h → «Inactiva» y el texto de siempre), **preparándose** (cliente de 4 min sin `at`), **en pausa** (`ronda.activa: false`), **intervalo de 10 min** (a los 14 min ya es «Activa»; a los 25 min, «Falta ronda»), **sin `ronda`** (usa 30) y **`rondas_dia` de ayer** (no cuenta «hoy»).
2. Las pruebas T4 existentes («señal tardía», `limite_uso`, motivo desconocido) siguen en verde: el texto de «encendida» ahora trae «· Última ronda …» después de «Tu oficina está encendida»; ajusta las aserciones exactas (`toHaveText`) a `toContainText` si hace falta.
3. Icono: con `claude.use('desktop')` simulado (`app.dock.setIcon`), se llama una vez con un PNG `data:` de menos de 256 KB; sin `app` (navegador) no hace nada ni falla; con `tema` ausente usa los colores por defecto; la demo no lo llama.
4. Accesibilidad: `office-status` sigue con `role="status"`; la etiqueta de nivel se lee antes del texto.

**Hecho cuando:** pruebas verdes y la demo igual.

## T14 · Nada de la demo en un cliente real, respuestas legibles y verdad sobre las redes
**Hoy:** Claude corrigió esto tras ver un cliente real (commit de esta rama). Nadie corrió el E2E con ello:
1. **Vista previa** (`Vista previa.dc.html`) siempre cargaba `demo.mp4` y `posters/demo-1.jpg`, aunque la pieza fuera del cliente. Ahora: con clip propio (`preview` = `/_blob/…`) lo reproduce; **sin clip** muestra el guion (texto) y **no hay `<video>`**; los carruseles reales muestran su texto (no las láminas de la demo). `co-motor.js` pasa `preview` en cada tarjeta real y `pvData` manda `real`, `src` y `texto`.
2. **Demo mezclada con lo real:** `SLIDES[x.id]` y `FULL_SCRIPT[x.id]` (ids 2, 6, 11–14) podían aplicarse a una pieza real con ese número; ahora solo si no es real. Las listas iniciales (`aprobar`, `proceso`, `listo`, `ideas`) arrancan vacías con `window.__coReal` (antes parpadeaba la demo).
3. **Métricas:** al abrir una publicación real ya no se abre un modal con `demo.mp4`; se abre su enlace (solo `https://`).
4. **Texto legible:** la burbuja del chat respeta los saltos de línea (`white-space: pre-line`) y los agentes reciben la orden de escribir corto, con línea en blanco entre bloques y viñetas «• ».
5. **Verdad sobre las redes:** el Director y los agentes reciben `<estado_redes>` (qué redes están conectadas y leídas) y la «REGLA DE VERDAD»; ya no deben decir «vamos a revisar cómo le ha ido a tu Instagram» si no está conectada. La ronda (`plugin/`) tiene la misma regla.
Pruebas a escribir (con `window.__coMotor` simulado): reel con `preview` → `<video src="/_blob/…">` sin poster de demo; reel sin `preview` → texto y **ningún** `<video>`/`demo.mp4`/`posters/demo-`; carrusel real → texto; pieza real con `n` = 2, 6, 11–14 → no usa `SLIDES`/`FULL_SCRIPT`; Métricas con publicación real → no aparece `demo.mp4` y se abre el enlace; chat: mensaje con `
` y «• » → `white-space: pre-line`; prompt del Director con Instagram sin conectar → contiene `<estado_redes>` y «Instagram: NO conectada». **Recorre además la plantilla buscando cualquier otro `demo`** (`datos-demo.js`, `posters/`, textos de ejemplo) que pueda llegar a un cliente real.

## T15 · `inicio.precompiled.js` desactualizado
**Hoy:** `Creator OS v2.dc.html` cambió (tira de primeros pasos, estado de la ronda, burbuja del chat) y **`inicio.precompiled.js` no se regeneró** (hace falta Playwright: `scripts/precompilar-inicio.cjs`). La página cae al modo normal y sigue funcionando, pero sin la mejora de velocidad de T1.
1. Regenera el archivo con `scripts/precompilar-inicio.cjs` y confirma que el Inicio usa el precompilado (no Babel) con la plantilla nueva.
2. Agrega una comprobación que **falle** si la plantilla cambia y el precompilado no se regeneró (por ejemplo, comparar un hash de la plantilla guardado dentro del precompilado), y documenta el paso en el flujo de versión (`CHANGELOG.md` / `paquete-cliente.sh`).

---

## Fuera de alcance de Codex (lo hace Claude o el equipo)
- Validar con **Claude real**: `window.claude`, `assets.upload` de verdad, la ronda desatendida con el navegador integrado y el Editor escribiendo `pedido` en sus pasos.
- Ensayo del instalador en un PC y un Mac limpios (`docs/creator-os/ENSAYO-INSTALADOR.md`).
- Usar la huella SHA-256 (T6) para **detectar videos repetidos**: en las pruebas, el mismo video se editó y se programó varias veces. Es un cambio de la ronda y del Editor (`plugin/`): Claude.
- Republicar la plataforma de cada cliente y subir la release en GitHub.

## Cuando termines
1. Tabla por tarea en el PR, con lo que falta.
2. Marca el PR como listo solo si T7 está en verde; si no, déjalo en borrador y dilo.
3. El equipo corre `scripts/paquete-cliente.sh` sobre un clon de `creator-os` y revisa que el diff sea solo lo esperado antes de publicar.
