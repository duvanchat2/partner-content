# Prueba del 25 y 26-11-2026 · Creator OS en la cuenta limpia

- **Plataforma:** https://claude.ai/artifact/8BzFwBtcFkodLePcMcisB2 (cliente `demo`, Dra. Laura).
- **Carpeta:** `C:\CreatorOS-limpia\` (motor en `motor/`, cliente en `cliente-demo/`).
- **Equipo:** Windows 11, sin tarjeta gráfica. App de escritorio de Claude.
- **Horas:** las del reloj del computador (Colombia, UTC−5), con la hora de inicio y fin de cada paso.
- **Fechas:** los pasos 0 a 5 se hicieron la tarde del **25-11**, como muestran las fechas que guarda la base de datos. El pedido desde el Taller, Aprobar y la cadena (pasos 3 y 4) se repitieron el **26-11** desde la app de escritorio de Claude, con la plataforma abierta en grande.

## Resumen

| # | Paso | Resultado | Fecha y tiempo |
|---|---|---|---|
| 0 | Actualizar el motor a `origin/main` (34f43dd) y el plugin | ✅ El plugin sigue en 0.2.0 | 25-11 · 4 s (15:08:21 a 15:08:25) |
| 1 | Cerrar `prueba-auto-2`: subir la vista previa, escribir los resultados en un batch y ver el clip en el Taller | ✅ Subida y batch. ⚠️ El usuario no confirmó por escrito que el clip se vea en el Taller | 25-11 · 1 min 59 s (15:10:28 a 15:12:27) |
| 2 | `/creator-os:actualizar` en el mismo link | ✅ Mismo link (versión 2). `tema`, `cerebro`, `md`, `rutinas`, `equipo` y `nombre` iguales; solo cambió `actualizado` | 25-11 · 5 min 38 s (15:12:28 a 15:18:06); publicar, 1 min 16 s |
| 2b | ¿La app volvió a pedir permisos tras actualizar? | Sin respuesta | — |
| 3a | Pedido desde el Taller, abierto en la vista lateral de la app | ❌ No llegó a la base y no salió ningún aviso (ver Fallo 1) | 25-11 |
| 3b | **Pedido desde el Taller, repetido** | ✅ Llegó a la base, con su línea en la actividad. La ronda lo tomó y devolvió el clip con su vista previa | 26-11 · pedido 12:45:11; ronda de 5 min 16 s (12:47:22 a 12:52:38) |
| 2c | `/creator-os:actualizar` otra vez, con el aviso de guardado (PR #38) | ✅ Mismo link (versión 3), mismos permisos. `tema`, `cerebro`, `md` y `rutinas` iguales; solo cambió `actualizado`. El usuario no contó si salió la banda «Dar permiso» | 26-11 · 1 min 56 s (14:28:26 a 14:30:22) |
| 3c | **Aprobar el clip desde el Taller** | ✅ 26-11: se guardó `aprobacion: "aprobado"` en `pedidos/prueba-auto-2` («El mito del blanqueamiento»), con su línea en la actividad. La ronda lo pasó a «programado» en el calendario (27-11, 18:00). El clip nuevo («Blanquear no daña tu esmalte») sigue por aprobar | 26-11 · 14:54:22 |
| 4 | **Cadena «Idea a guion»** (ideas → guion → calidad) desde Mi edificio | ✅ 26-11: el pedido llegó con `cadena: ["guion","calidad"]`. Cada paso creó el pedido del siguiente y la cadena terminó con el veredicto de Calidad | 26-11 · pedido 14:56:11; cadena completa en 3 min 27 s (16:15:59 a 16:19:26) |
| 5 | Rutinas: "Tu oficina está encendida", correr una rutina "ahora" y guardar `ultima` y `resultado` | ✅ Desde la oficina: `vivo/resumen.at`, `rutinas.reporte_diario` (`ultima`, `resultado: "ok"`) y una línea en la actividad. ⚠️ Falta ver en la pantalla que diga "encendida" y "corrió … bien" | 25-11 · 1 min 11 s (15:19:34 a 15:20:45) |
| 6 | Instalar como app | No probado. El usuario no encontró la opción en la app. Claude no puede manejar su propia app, así que esto lo tiene que hacer una persona | — |

## Paso 3b · Ronda del 26-11, por etapas

El pedido «Edita mi video del mito del blanqueamiento: otro clip de 20 a 30 s» se creó a las 12:45:11 (`pedidos/mwxuevqgh8wp`).

| Etapa | Inicio a fin | Tiempo |
|---|---|---|
| Leer el pedido y marcarlo «en curso» (Editor ocupado) | 12:47:22 a 12:47:46 | 24 s |
| Transcribir (53 s de audio) | 12:48:10 a 12:49:24 | 1 min 14 s (el 25-11, 5 min 13 s: el modelo ya estaba descargado) |
| Elegir el clip y escribir la receta (`R2.json`) | 12:49:39 a 12:50:01 | 22 s |
| Validar la receta | 12:50:01 a 12:50:05 | 4 s |
| Editar (`Listos/02-blanquear-no-dana.mp4`, 30,3 s, −15,3 LUFS) | 12:50:25 a 12:50:55 | 30 s |
| Vista previa (704 KB) | 12:50:55 a 12:51:06 | 11 s |
| Subirla a la plataforma (`/_blob/be3c…`) | 12:51:16 a 12:51:36 | 20 s |
| Escribir el resultado (un batch: pedido, Editor, actividad, calendario y señal de oficina) | 12:51:36 a 12:52:38 | 1 min 2 s |
| **Del pedido al clip listo para aprobar** | 12:45:11 a 12:52:38 | **7 min 27 s** (2 min de espera hasta la ronda) |

**Clip elegido:**
- De «Mucha gente cree que blanquearse los dientes los daña para siempre» a «el esmalte no se daña».
- Luego los productos caseros, que «sí pueden desgastar tu esmalte».
- Cierra con «Escríbeme sonrisa…».
- Pilar: Mitos de la sonrisa.
- La receta daba 28,4 s y con los márgenes de respiro quedó en 30,3 s, apenas por encima de los 30 s pedidos.
- Deja por fuera la frase «no tiene que ser perfecta» (ver Otros hallazgos, punto 3).

## Paso 4 · La cadena «Idea a guion», por etapas

El pedido «Blanquear no daña tu esmalte» se creó a las 14:56:11 (`pedidos/mwxz3csed43i`), con Banco de ideas → Guionista → Jefe de Calidad.

| Etapa | Inicio a fin | Tiempo |
|---|---|---|
| Espera hasta la ronda | 14:56:11 a 16:15:59 | 1 h 20 min. No es tiempo del sistema: la ronda empezó a las 15:06:13 y la sesión de Claude Code se cortó antes de tomar el pedido; se retomó a las 16:15:59 |
| Banco de ideas: tomar el pedido, 5 ideas, cerrar el paso y crear el pedido del Guionista (`mwxz3csed43i-guion`) | 16:15:59 a 16:17:00 | 1 min 1 s |
| Guionista: tomarlo, guion de reel de 35 s, cerrar y crear el pedido de Calidad (`mwxz3csed43i-calidad`) | 16:17:35 a 16:18:11 | 36 s (35 s entre la creación del pedido y tomarlo) |
| Jefe de Calidad: tomarlo, revisar los 6 puntos y cerrar con la señal de oficina | 16:18:49 a 16:19:26 | 37 s (38 s entre la creación del pedido y tomarlo) |
| **Cadena completa, del primer paso al veredicto** | 16:15:59 a 16:19:26 | **3 min 27 s** |

**Lo que devolvió cada paso:**
- **Banco de ideas:** 5 ideas, 3 de Mitos de la sonrisa, 1 de Detrás del consultorio y 1 de Hábitos, cada una con formato y para qué le sirve a la audiencia.
- **Guionista:** guion de la idea 1 con gancho, 3 bloques, cierre, frases en pantalla, caption y pilar. Marcó como supuesto lo que el MD no trae: que el blanqueamiento en consultorio no gasta el esmalte.
- **Jefe de Calidad:** CORREGIR con 2 cambios. El guion nombraba limón, bicarbonato y carbón, que el MD no menciona (afirmación de salud fuera de la marca), y una frase se entendía a medias. Dejó la frase «no tiene que ser perfecta» porque es la de la Dra. y pidió aclarar esa excepción en el MD.
- No quedó ningún pedido en «nuevo» ni en «curso».

## Fallo 1 · El 25-11 la página leía la base de datos pero no escribía (resuelto el 26-11)

**Qué se vio el 25-11:**
- En la plataforma abierta en la vista lateral de la app, el usuario envió un pedido desde el Taller, una cadena desde Mi edificio y tocó **Aprobar**.
- **No salió ningún aviso:** ni "Pedido en cola" o "Va para tu oficina", que salen cuando se guarda, ni "No se pudo guardar" o "No tienes permiso", que salen cuando falla. Tampoco salió el aviso amarillo "Modo de prueba".
- En `clientes/demo/pedidos` solo estaban los dos pedidos de la oficina, y `clientes/demo/actividad` estaba vacía.
- Ya había pasado el 23-11 en las otras dos plataformas (2R7P… y RNPrib…).

**Qué se descartó:**
- **Las reglas de la base:** se escribió `clientes/demo/actividad/sonda-permiso` con nivel `interact` y se guardó. Luego se borró con `if_version: 1`.
- **La lectura:** la página mostraba los 17 agentes, el clip y los colores, así que estaba en modo `db`.
- **La oficina:** escribe sin problema.

**El 26-11 se guardó todo,** desde la app de escritorio de Claude con la plataforma abierta en grande:
- el pedido del Taller a las 12:45, todavía con la página anterior;
- Aprobar a las 14:54 y la cadena a las 14:56, ya con el aviso de guardado de PR #38 publicado (paso 2c).

**No se sabe la causa del 25-11.** No se volvió a probar desde la vista lateral.

**Dónde estaba en el código** (`plataforma/creator-os.html` en `main` 34f43dd):
- `:448` `setDoc` hace `store.db.doc(p).set(d).catch(werr)`.
- `:447` `werr` siempre muestra un aviso cuando hay error.
- `:1133` `askAgent` y `:1131` `askChain` muestran el aviso de éxito en `.then(...)`.
- Que no salga ningún aviso indica que la promesa de `set()` nunca terminó.

**Arreglo aplicado (PR #38, publicado el 26-11 a las 14:29):**
- `setDoc`, `updDoc` y `delDoc` tienen ahora un límite de 20 s. Si la app no confirma el guardado, sale un aviso.
- Si a la página le falta el permiso de datos, sale una banda con el botón «Dar permiso».
- Así, si vuelve a pasar, el cliente se entera.

## Otros hallazgos

1. **La versión no avisa de las mejoras.** La página publicada en el paso 2 trae cosas nuevas (cadenas, Rutinas, Pendientes en lista), pero `plugin/.claude-plugin/plugin.json` sigue en 0.2.0. Además, `plugin/commands/actualizar.md:24` dice que si las versiones son iguales hay que preguntar antes de volver a publicar. Si la página cambia y la versión no, ni el cliente ni el comando saben que hay algo nuevo.
2. **Transcribir.** La primera vez en un computador nuevo tarda mucho más: 313 s para 53 s de audio el 25-11, contra 74 s el 26-11, cuando el modelo ya estaba descargado. Un video de 5 min tomó 572 s el 25-11.
3. **Contradicción en el MD de prueba.** El MD de la Dra. Laura prohíbe la palabra «perfecto», pero su frase de marca dice «no tiene que ser perfecta». Hay que corregir el ejemplo para que los agentes no se contradigan.
4. **«Install as app» no se puede automatizar.** Claude no puede manejar la ventana de su propia app. La instalación y los permisos los tiene que hacer una persona, así que va como paso manual en `instalar.md`. Sigue pendiente.
5. **Aprobar se guardó dos veces.** Hay dos líneas «Clip aprobado» con 4 s de diferencia (14:54:22 y 14:54:26) y el pedido pasó dos versiones. No hizo daño, pero el botón podría desactivarse mientras guarda.
6. **Calidad sirve de filtro.** En la cadena atrapó una afirmación de salud que no estaba en el MD. Es la razón para dejar a Calidad al final de las cadenas.

## Qué quedó en la base (`clientes/demo`)

- `clientes/demo`: versión 4, `actualizado: "2026-11-26T19:29:43Z"`, `rutinas.reporte_diario` con `activa: true`, `ultima: "2026-11-25T20:20:00Z"` y `resultado: "ok"`.
- `pedidos/prueba-auto-2` «hecho» y `aprobacion: "aprobado"`, con la vista previa `/_blob/62dc…`.
- `pedidos/mwxuevqgh8wp` «hecho», con la vista previa `/_blob/be3c…` (pedido desde el Taller, 26-11), sin aprobar.
- `pedidos/mwxz3csed43i`, `-guion` y `-calidad`, los tres «hecho» (cadena del 26-11).
- `vivo/estado` v13: Editor, Banco de ideas, Guionista y Jefe de Calidad en «Listo».
- `vivo/actividad` v8, con 8 líneas.
- `vivo/calendario` v4: «El mito del blanqueamiento» programado el 27-11 a las 18:00; «Blanquear no daña tu esmalte» por aprobar el 28-11.
- `vivo/resumen` v3, con la señal de oficina del 26-11 a las 16:19.
- No se guardaron claves ni contraseñas en el repo ni en la base.
