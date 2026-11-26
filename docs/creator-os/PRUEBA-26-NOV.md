# Prueba del 26-11-2026 · Creator OS en la cuenta limpia

- **Plataforma:** https://claude.ai/artifact/8BzFwBtcFkodLePcMcisB2 (cliente `demo`, Dra. Laura).
- **Carpeta:** `C:\CreatorOS-limpia\` (motor en `motor/`, cliente en `cliente-demo/`).
- **Equipo:** Windows 11, sin tarjeta gráfica. App de escritorio de Claude.
- **Horas:** son las del reloj del computador, con la hora de inicio y fin de cada paso. Lo que no se midió dice "sin medir".

## Resumen

| # | Paso | Resultado | Tiempo |
|---|---|---|---|
| 0 | Actualizar el motor a `origin/main` (34f43dd) y el plugin | ✅ El plugin sigue en 0.2.0 | 4 s (15:08:21 a 15:08:25) |
| 1 | Cerrar `prueba-auto-2`: subir la vista previa, escribir los resultados en un batch y ver el clip en el Taller | ✅ Subida y batch. ⚠️ El usuario no confirmó por escrito que el clip se vea en el Taller | 1 min 59 s (15:10:28 a 15:12:27) |
| 2 | `/creator-os:actualizar` en el mismo link | ✅ Mismo link (versión 2). `tema`, `cerebro`, `md`, `rutinas`, `equipo` y `nombre` iguales; solo cambió `actualizado` | 5 min 38 s (15:12:28 a 15:18:06); publicar, 1 min 16 s (15:16:05 a 15:17:21) |
| 2b | ¿La app volvió a pedir permisos tras actualizar? | Sin respuesta | — |
| 3 | Pedido real desde el Taller y ronda | ❌ El pedido no llegó a la base de datos (ver Fallo 1) | La ronda leyó la base a las 15:19:34 y no había pedidos nuevos |
| 3b | Aprobar el clip desde el Taller | ❌ `prueba-auto-2` sigue sin `aprobacion` (ver Fallo 1) | — |
| 4 | Cadena «Idea a guion» (ideas → guion → calidad) desde Mi edificio | ❌ El pedido de la cadena no llegó (ver Fallo 1). No se pudo medir la cadena | — |
| 5 | Rutinas: "Tu oficina está encendida", correr una rutina "ahora" y guardar `ultima` y `resultado` | ✅ Desde la oficina se escribieron `vivo/resumen.at`, `rutinas.reporte_diario` (`ultima`, `resultado: "ok"`) y una línea en la actividad. ⚠️ Falta ver en la pantalla que diga "encendida" y "corrió … bien" | 1 min 11 s (15:19:34 a 15:20:45) |
| 6 | Instalar como app | No probado (el usuario no lo ha hecho) | — |

## Fallo 1 · La página lee la base de datos pero no escribe

**Qué se vio:**
- En la plataforma abierta en la vista lateral de la app, el usuario envió un pedido desde el Taller, una cadena desde Mi edificio y tocó **Aprobar**.
- **No salió ningún aviso:** ni "Pedido en cola" o "Va para tu oficina", que salen cuando se guarda, ni "No se pudo guardar" o "No tienes permiso", que salen cuando falla. Tampoco salió el aviso amarillo "Modo de prueba".
- En la base solo había los dos pedidos que creó la oficina:
  - `clientes/demo/pedidos`: `prueba-auto-1` (error) y `prueba-auto-2` (hecho, sin `aprobacion`).
  - `clientes/demo/actividad`: vacía.
- Es el mismo síntoma de las pruebas del 23-11 y el 25-11, en las tres plataformas (2R7P…, RNPrib… y 8BzF…).

**Qué se descartó:**
- **Las reglas de la base:** se escribió `clientes/demo/actividad/sonda-permiso` con nivel `interact` y se guardó. Luego se borró con `if_version: 1`.
- **La conexión de lectura:** la página muestra los 17 agentes, el clip y los colores, así que lee bien y está en modo `db`. Si no, saldría "Modo de prueba".
- **La oficina:** escribe sin problema (pasos 1, 2 y 5).

**Dónde está en el código** (`plataforma/creator-os.html` en `main` 34f43dd):
- `:448` `setDoc` hace `store.db.doc(p).set(d).catch(werr)`.
- `:447` `werr` siempre muestra un aviso cuando hay error.
- `:1133` `askAgent` y `:1131` `askChain` muestran el aviso de éxito en `.then(...)`.
- Si no sale ninguno de los dos avisos, la promesa de `set()` **nunca termina**: ni se resuelve ni falla. Lo otro posible es que el clic no llegue a `askAgent`, pero el clic de Aprobar también falla, y ese va por otro botón.
- **Hipótesis:** en la vista lateral de la app, la escritura queda en espera de algo que nunca llega, por ejemplo un permiso de escritura que esa vista no pide. No está confirmado.

**Siguiente prueba (pendiente):**
1. Abrir la misma plataforma con **Compartir → Install as app** y en el navegador, y repetir el pedido del Taller. Así se sabe si el problema es solo de la vista lateral.
2. En `setDoc` y `updDoc` (`:448`, `:449`), agregar un límite de tiempo (por ejemplo 10 s) que muestre "No se pudo guardar: la plataforma no responde" y deje el error en la consola. Hoy, cuando esto pasa, el cliente no ve nada.

## Otros hallazgos

1. **La versión no avisa de las mejoras.** La página publicada en el paso 2 trae cosas nuevas (cadenas, Rutinas, Pendientes en lista), pero `plugin/.claude-plugin/plugin.json` sigue en 0.2.0. Además, `plugin/commands/actualizar.md` dice que si las versiones son iguales hay que preguntar antes de volver a publicar. Si la página cambia y la versión no, ni el cliente ni el comando saben que hay algo nuevo.
2. **Entender el video sigue siendo lo más lento.** Video de 53 s: 313 s. Video de 5 min: 572 s (prueba del 25-11, sin tarjeta gráfica).
3. **Contradicción en el MD de prueba.** El MD de la Dra. Laura prohíbe la palabra «perfecto», pero su frase de marca dice «no tiene que ser perfecta». Hay que corregir el ejemplo para que los agentes no se contradigan.

## Qué quedó en la base (`clientes/demo`)

- `clientes/demo`: versión 3, `rutinas.reporte_diario` con `activa: true`, `ultima: "2026-11-25T20:20:00Z"` y `resultado: "ok"`.
- `vivo/estado` v5 (Editor "Listo"), `vivo/actividad` v4, `vivo/calendario` v2 (clip del 27-11 con su vista previa) y `vivo/resumen` v1.
- `pedidos/prueba-auto-2` "hecho", con su vista previa (`/_blob/62dc…`).
- No se guardaron claves ni contraseñas en el repo ni en la base.
