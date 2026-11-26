# Prueba del 25 y 26-11-2026 · Creator OS en la cuenta limpia

- **Plataforma:** https://claude.ai/artifact/8BzFwBtcFkodLePcMcisB2 (cliente `demo`, Dra. Laura).
- **Carpeta:** `C:\CreatorOS-limpia\` (motor en `motor/`, cliente en `cliente-demo/`).
- **Equipo:** Windows 11, sin tarjeta gráfica. App de escritorio de Claude.
- **Horas:** las del reloj del computador (Colombia, UTC−5), con la hora de inicio y fin de cada paso.
- **Fechas:** los pasos 0 a 5 se hicieron la tarde del **25-11**, como muestran las fechas que guarda la base de datos. El pedido real desde el Taller (paso 3) se repitió el **26-11**.

## Resumen

| # | Paso | Resultado | Fecha y tiempo |
|---|---|---|---|
| 0 | Actualizar el motor a `origin/main` (34f43dd) y el plugin | ✅ El plugin sigue en 0.2.0 | 25-11 · 4 s (15:08:21 a 15:08:25) |
| 1 | Cerrar `prueba-auto-2`: subir la vista previa, escribir los resultados en un batch y ver el clip en el Taller | ✅ Subida y batch. ⚠️ El usuario no confirmó por escrito que el clip se vea en el Taller | 25-11 · 1 min 59 s (15:10:28 a 15:12:27) |
| 2 | `/creator-os:actualizar` en el mismo link | ✅ Mismo link (versión 2). `tema`, `cerebro`, `md`, `rutinas`, `equipo` y `nombre` iguales; solo cambió `actualizado` | 25-11 · 5 min 38 s (15:12:28 a 15:18:06); publicar, 1 min 16 s |
| 2b | ¿La app volvió a pedir permisos tras actualizar? | Sin respuesta | — |
| 3a | Pedido desde el Taller, abierto en la vista lateral de la app | ❌ No llegó a la base y no salió ningún aviso (ver Fallo 1) | 25-11 |
| 3b | **Pedido desde el Taller, repetido** | ✅ Llegó a la base, con su línea en la actividad. La ronda lo tomó y devolvió el clip con su vista previa | 26-11 · pedido 12:45:11; ronda de 5 min 16 s (12:47:22 a 12:52:38) |
| 3c | Aprobar el clip desde el Taller | ❌ 25-11: no se guardó. Falta repetirlo el 26-11 | — |
| 4 | Cadena «Idea a guion» (ideas → guion → calidad) desde Mi edificio | ❌ 25-11: no llegó (Fallo 1). Falta repetirla el 26-11 | — |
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

## Fallo 1 · El 25-11 la página leía la base de datos pero no escribía

**Qué se vio el 25-11:**
- En la plataforma abierta en la vista lateral de la app, el usuario envió un pedido desde el Taller, una cadena desde Mi edificio y tocó **Aprobar**.
- **No salió ningún aviso:** ni "Pedido en cola" o "Va para tu oficina", que salen cuando se guarda, ni "No se pudo guardar" o "No tienes permiso", que salen cuando falla. Tampoco salió el aviso amarillo "Modo de prueba".
- En `clientes/demo/pedidos` solo estaban los dos pedidos de la oficina, y `clientes/demo/actividad` estaba vacía.
- Ya había pasado el 23-11 en las otras dos plataformas (2R7P… y RNPrib…).

**Qué se descartó:**
- **Las reglas de la base:** se escribió `clientes/demo/actividad/sonda-permiso` con nivel `interact` y se guardó. Luego se borró con `if_version: 1`.
- **La lectura:** la página mostraba los 17 agentes, el clip y los colores, así que estaba en modo `db`.
- **La oficina:** escribe sin problema.

**El 26-11 el pedido sí llegó.**
- No se sabe todavía desde dónde lo envió el usuario: desde la app, en grande y no en el panel lateral, o desde el navegador.
- Hay que confirmarlo para saber si la falla es solo del panel lateral.

**Dónde está en el código** (`plataforma/creator-os.html` en `main` 34f43dd):
- `:448` `setDoc` hace `store.db.doc(p).set(d).catch(werr)`.
- `:447` `werr` siempre muestra un aviso cuando hay error.
- `:1133` `askAgent` y `:1131` `askChain` muestran el aviso de éxito en `.then(...)`.
- Que no salga ningún aviso indica que la promesa de `set()` nunca terminó.

**Arreglo propuesto:**
- En `setDoc` y `updDoc` (`:448`, `:449`), agregar un límite de tiempo (por ejemplo 10 s) que muestre "No se pudo guardar: la plataforma no responde" y deje el error en la consola.
- Así, si vuelve a pasar, el cliente se entera.

## Otros hallazgos

1. **La versión no avisa de las mejoras.** La página publicada en el paso 2 trae cosas nuevas (cadenas, Rutinas, Pendientes en lista), pero `plugin/.claude-plugin/plugin.json` sigue en 0.2.0. Además, `plugin/commands/actualizar.md:24` dice que si las versiones son iguales hay que preguntar antes de volver a publicar. Si la página cambia y la versión no, ni el cliente ni el comando saben que hay algo nuevo.
2. **Transcribir.** La primera vez en un computador nuevo tarda mucho más: 313 s para 53 s de audio el 25-11, contra 74 s el 26-11, cuando el modelo ya estaba descargado. Un video de 5 min tomó 572 s el 25-11.
3. **Contradicción en el MD de prueba.** El MD de la Dra. Laura prohíbe la palabra «perfecto», pero su frase de marca dice «no tiene que ser perfecta». Hay que corregir el ejemplo para que los agentes no se contradigan.
4. **«Install as app» no se puede automatizar.** Claude no puede manejar la ventana de su propia app. La instalación y los permisos los tiene que hacer una persona, así que va como paso manual en `instalar.md`.

## Qué quedó en la base (`clientes/demo`)

- `clientes/demo`: versión 3, `rutinas.reporte_diario` con `activa: true`, `ultima: "2026-11-25T20:20:00Z"` y `resultado: "ok"`.
- `pedidos/prueba-auto-2` «hecho», con la vista previa `/_blob/62dc…`.
- `pedidos/mwxuevqgh8wp` «hecho», con la vista previa `/_blob/be3c…` (pedido desde el Taller, 26-11).
- `vivo/estado` v7 (Editor «Listo»).
- `vivo/actividad` v5, con 5 líneas.
- `vivo/calendario` v3, con 2 clips por aprobar (27-11 y 28-11 a las 18:00).
- `vivo/resumen` v2, con la señal de oficina del 26-11.
- No se guardaron claves ni contraseñas en el repo ni en la base.
