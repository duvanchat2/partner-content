# Pruebas con ronda real (lo que solo se ha probado con datos de prueba)

Hacer en el PC del cliente o de prueba, con `main` al día, el plugin actualizado y `/creator-os:actualizar` hecho.
Anotar hora de inicio y fin de cada una. Marcar ✅ / ❌ y, si falla, el error exacto.

| # | Qué probar | Cómo | Se espera |
|---|---|---|---|
| 1 | Cadena con instrucciones | Mi oficina → 🔗 Crear cadena: Banco de ideas → Guionista → Jefe de Calidad, una instrucción por paso. `/creator-os:ronda` hasta terminar. | Cada pedido nuevo empieza con «Tu parte: …». En Mi equipo, el grupo muestra los traspasos y las respuestas. |
| 2 | Plantilla como grupo | Mi equipo → «Reel completo» (sin correr) → Enviar al grupo. Ronda. | El grupo pasa a «En curso» y luego «Terminada». |
| 3 | Cadena programada | Armar cadena, Repetir = Único, dentro de 10 min. Ronda después de esa hora. | Se crea el pedido; en Rutinas «corrió hace…» y «bien». |
| 4 | Rutina normal | Rutinas → una rutina a «Cada hora». Ronda. | `ultima` y `resultado` se guardan; la vista dice «Tu oficina está encendida». |
| 5 | Pantalla del agente | Con Claude in Chrome: pedido al Referenciador para ver un hashtag del nicho (solo lectura). | Capturas en «Pantalla de Referenciador» y el ícono de Instagram sobre el agente. Ninguna captura con contraseñas ni mensajes privados. |
| 6 | Pasos en vivo | Durante 1–5, mirar Mi oficina y Mi equipo. | La barra «x de y» avanza y aparecen los pasos («Leí tu pedido», …). |
| 7 | Aprobar y notificaciones | Aprobar un clip del Taller. | Se guarda; el aviso desaparece de la campana y de «Te necesitan». |
| 8 | Transcripción | Mismo video de 1 min con `TRANSCRIBER=whisper` y con `assemblyai` (si hay clave). | Anotar los dos tiempos. |
| 9 | Respaldo | `/creator-os:respaldo <carpeta>`. | Archivo en `RESPALDOS/` con todas las colecciones. |
| 10 | Instalador | En un PC sin nada: doble clic en `instalador/Instalar Creator OS.bat` (Windows) o `.command` (Mac). | Termina en «Listo en N minutos». Anotar N. |

## Resultados del 26-11-2026 (noche)

Plataforma `8BzF…` (cliente `demo`), versión publicada 5 (página de 0.3.0, **sin** el PR #56). Motor en `main` (`e6fa167`, luego `c6b6646`). Windows 11, PC de Duvan, rondas hechas a mano desde la app de escritorio (Claude Code). Horas de Colombia (UTC-5).

| # | Resultado | Tiempo | Qué pasó |
|---|---|---|---|
| 1 | ✅ con una variante | Rondas: **8 min 47 s** (22:30:52 a 22:39:39). Ronda 1 (Banco de ideas): 22:30:52 a 22:36:15. Ronda 2 (Jefe de Calidad): 22:36:55 a 22:39:39 | Llegaron **2 cadenas de 2 agentes** (Banco de ideas → Jefe de Calidad), enviadas a las 22:21:45 y 22:23:41, con una instrucción para Calidad cada una; no la de 3 agentes con Guionista. Los 2 pedidos nuevos para Calidad empezaban con «Tu parte: revisar y evaluar las ideas darme una nomas» y «Tu parte: revisar y aprobar1». En Mi equipo, el grupo «Banco de ideas → Jefe de Calidad» mostró «1. Banco de ideas · Listo → 2. Jefe de Calidad · Trabajando», la marca «Banco de ideas le pasó el trabajo a Jefe de Calidad», las dos respuestas y al final «Terminada · 2 corridas». **Notas:** el chat del grupo muestra solo una de las 2 corridas. La hora de cada mensaje («hace 16 min») sale de cuándo se creó el pedido, no de cuándo respondió el agente. Entre que se mandaron (22:21) y la primera ronda (22:30) pasaron 9 min porque la ronda se corrió a mano. |
| 2 | Por probar | — | Las 4 plantillas estaban inactivas; «Activar» no funcionaba y lo arregló el PR #56, que todavía no está en la plataforma publicada. |
| 3 | ❌ | — | **No llegó.** `clientes/demo.rutinas` solo tiene `reporte_diario` (revisado a las 22:30 y a las 22:42), y Rutinas en la plataforma solo muestra «reporte diario». El segundo envío («3ideas») entró como cadena inmediata, no programada. La plataforma no mostró ningún error que podamos citar. Causa sin confirmar. |
| 4 | Por probar | — | No se cambió ninguna rutina a «Cada hora». Sí se vio en Rutinas «Tu oficina está encendida… Última ronda hace 2 min» después de la ronda (señal `vivo/resumen`). |
| 5 | ✅ | 5 min (20:35 a 20:40) | Pedido al Referenciador: ver #blanqueamientodental en Instagram, solo lectura, con Claude in Chrome. La captura se recortó a la grilla de publicaciones (sin el perfil ni la burbuja de Mensajes) y se subió al almacén. Mi oficina mostró «trabajando 2/3» con el ícono de Instagram sobre el agente y el panel «Pantalla de Referenciador · #blanqueamientodental en Instagram» con la captura. Sin contraseñas ni mensajes privados. |
| 6 | ✅ la barra · 🟡 los pasos | Durante 1 y 5 | En Mi oficina, la barra avanzó en vivo: Banco de ideas «trabajando 0/3» → «1/3», y el ícono cambió de IA a documentos sin recargar. El panel decía «Ahora: 2 pedidos de ideas… · 1 de 3». En la tarjeta del agente, debajo del mapa, también avanzó la barra. Los pasos (`pasos[]`) quedaron guardados en la base de datos, pero **no vimos el texto de los pasos en pantalla** (están en el chat del agente y no llegamos a verlos). |
| 7 | Por probar | — | Hoy no se aprobó ningún clip. Aprobar sí se probó el 26-11 por la tarde (ver `PRUEBA-26-NOV.md`). «Te necesitan (2)» sí aparece en Mi oficina y Mi equipo. La campana no se revisó. |
| 8 | ✅ Whisper · ❌ AssemblyAI | Whisper: **77 s para 60 s de video** (20:30:05 a 20:31:30). De eso: cargar el modelo 8,3 s y transcribir 61,6 s | Video de 60 s armado con el video de prueba de 54 s repetido. Whisper `small`, int8, CPU de 8 núcleos. AssemblyAI sin medir: no hay clave. |
| 9 | ✅ | **1 min 46 s** (22:40:43 a 22:42:29) | `RESPALDOS/respaldo-demo-2026-11-26-2242.json`: **25 documentos, 54.953 bytes** (clientes/demo 1, actividad 9, pedidos 11, vivo 4; tareas, sesiones, entregables, piezas y respuestas estaban vacías). Coincide con los 25 documentos que reporta la base de datos. Las 3 imágenes y videos subidos (`/_blob/…`) no se copian: solo queda su ruta. No se encontraron claves en el archivo. |
| 10 | ✅ en Windows, no en un PC sin nada | **4,3 min** (261,7 s, 21:08:12 a 21:12:33) | Copia limpia de `main` (`git archive`, sin `.venv`) en un PC que ya tenía Python 3.14.3 y ffmpeg 8.1. Se abrió el `.bat` desde cmd con la respuesta «1» (transcribir en el computador). Terminó en «Listo en 4.3 minutos» con los 5 pasos en OK. Con el PR #54: `-Revisar` 13,1 s y `-SinPreguntar` 10,6 s. Mac sin probar. |

## Cierre de la prueba (27-11-2026, antes de reinstalar de cero)

Acumulado del 26 y 27-11 en la plataforma `8BzF…` (cliente `demo`) y el PC de Duvan (Windows 11). Horas de Colombia (UTC-5). ✅ funcionó · ❌ falló · ⏸ no se probó.

| Qué | Resultado | Tiempo | Detalle |
|---|---|---|---|
| Instalador (`instalador/Instalar Creator OS.bat`) | ✅ en Windows · ⏸ PC sin nada · ⏸ Mac · ⏸ doble clic en ventana | **4,3 min** (21:08:12 a 21:12:33, 26-11) | Copia limpia de `main` en un PC que ya tenía Python 3.14.3 y ffmpeg 8.1, abierto desde cmd con la respuesta «1». Con #54: `-Revisar` 13,1 s y `-SinPreguntar` 10,6 s. Las tildes se ven mal solo al guardar la salida en un archivo; PowerShell 5.1 lee bien el script (BOM + CRLF). |
| Cadena inmediata (corre en la plataforma sin esperar la ronda, #58) | ⏸ | — | Publicada en la plataforma (v7) pero no se mandó ninguna cadena después. |
| Cadena con instrucciones por paso | ✅ | 2 cadenas: 8 min 47 s de rondas (22:30:52 a 22:39:39, 26-11). «calzas duras»: 1 min 24 s de ronda (23:00:35 a 23:01:59), 3 min 38 s desde que se envió | Cada pedido nuevo empezó con «Tu parte: …» y el chat del grupo mostró el traspaso y las respuestas. Fueron cadenas de 2 agentes (Banco de ideas → Jefe de Calidad); la de 3 con Guionista ⏸. |
| Pantalla del agente | ✅ | 5 min (20:35 a 20:40, 26-11) | Referenciador con Claude in Chrome (solo lectura): captura en «Pantalla de Referenciador» e ícono de Instagram. Captura recortada sin perfil ni mensajes. |
| Respaldo | ✅ en el PC · ❌ en la nube | 1 min 46 s (26-11, sin archivos) · 2 min 46 s (07:48:38 a 07:51:24, 27-11, con archivos) | 27-11: 34 documentos y 3 archivos (1,8 MB) en `RESPALDOS/`; Rutinas mostró «Último respaldo hace 1 min · 34 documentos y 3 archivos». Nube: no hay OneDrive configurado (la app no está instalada ni con cuenta) ni Google Drive. |
| Transcripción | ✅ Whisper · ⏸ AssemblyAI | 77 s para un video de 60 s (modelo 8,3 s + transcribir 61,6 s) | AssemblyAI sin probar: no hay clave. |
| Mi oficina | ✅ barra e ícono en vivo · ✅ todos libres · ⏸ texto de los pasos | — | La barra pasó de «0/3» a «1/3» sin recargar. Tras la limpieza, los 15 agentes visibles en «libre». El texto de los pasos no se llegó a ver en pantalla. |
| Mi equipo: chat de grupo y plantillas | ✅ | — | Traspasos y respuestas en el chat del grupo; «Terminada · 2 corridas». Tras la limpieza, las 4 plantillas en «Sin correr». |
| Mi equipo: archivar, borrar y quitar grupo (#62) | ⏸ | — | Publicado (v10) pero no se usó. |
| Campana de avisos | ✅ sin avisos · ⏸ arreglo de «null» (#61) · ⏸ aviso de actualización (#63) | — | Tras la limpieza: «Notificaciones · Nada nuevo por ahora». Bajo el ícono salía «null»; #61 lo arregla, pero no se volvió a mirar. El aviso de actualización solo sale si la versión del plugin cambia. |
| Ronda en esta sesión (`/loop` cada 1 min) | ✅ funciona · ❌ cara | Revisión vacía: 46 s (23:02:09 a 23:02:56) | Cada revisión vacía sumaba unos **3,3 a 3,5 dólares** a la sesión, porque cada una cargaba toda la conversación. Se detuvo a las 23:33. |
| Ronda programada (tarea en sesión nueva, cada 5 min) | ❌ | — | Ninguna ejecución terminó sola: todas se quedaron esperando un permiso (23:34 en ArtifactData; 07:17 en Skill; 08:07, 08:18 y 08:21 después de cargar la ronda), y todas abrieron en `keny_proyectos`, no en `C:\CreatorOS-limpia\cliente-demo`. Una ejecución trabada bloquea las siguientes. Contexto al arrancar: 128.639 y 130.602 tokens, de ellos unos 70.000 fijos (herramientas, conectores, skills). Costo en dólares: no se puede ver desde la sesión. Tarea pausada. |
| Ronda a mano en el chat | ✅ | Vacía, 08:21:56 | Tras ella, Rutinas: «Tu oficina está encendida · Última ronda hace 3 min». |
| Cadena programada «Único» | ❌ / ⏸ | — | 26-11 (plataforma v5): la cadena no llegó a la base de datos; `rutinas` solo tenía `reporte_diario`. 26-11 (v6, con #56): se vigiló de 22:55 a 23:15 y no llegó ninguna; no se confirmó si se envió. Sin repetir. |

**Lo que hubo que hacer a mano:** aprobar permisos en las ejecuciones de la tarea (no quedaron guardados de forma que la siguiente corriera sola), cambiar la carpeta de la tarea (no tuvo efecto en las ejecuciones), borrar `C:\CreatorOS-prueba-instalador` (la herramienta no deja borrar carpetas en la raíz de `C:\`). **Pendiente:** la clave de AssemblyAI sigue en texto plano en 3 reglas de permisos de `keny_proyectos\.claude\settings.local.json` (revisado el 27-11): hay que quitarla y rotarla.

## Instalación nueva de la Dra. Laura (27-11-2026, tarde)

Instalación desde `github.com/duvanchat2/creator-os` (fafad2d) en `C:\Users\duvan\OneDrive\Documentos\CreatorOS`. Cliente `clientes\Dra. Laura` (cid `dra-laura`), plataforma nueva `A51i…`, plugin `creator-os@kennyco` 0.3.0, tarea «Ronda Creator OS · Dra. Laura» cada 5 min. Horas de Colombia. ✅ funcionó · ❌ falló · ⏸ no se probó.

| Qué | Resultado | Tiempo | Detalle |
|---|---|---|---|
| Instalador | ✅ | 6 min 41 s (11:24:16 a 11:30:57) | De eso, 6 min 32 s en crear `.venv` e instalar librerías. Transcripción: Whisper `small`. |
| Ronda automática | ✅ termina sola | Ronda vacía: 2 min 23 s y 3 min 12 s (las dos que se leyeron completas) | 12 ejecuciones desde las 11:57, todas «succeeded». Las 4 primeras duraron más (6 min 19 s, 10 min 15 s, 5 min 33 s y 2 min 50 s) y no se leyeron, así que no sabemos si esperaron un permiso. GateGuard todavía se activa dentro de la ronda (pide «Facts» antes del primer comando) y le suma tiempo. Una ronda escribió primero una hora 8 min adelantada y la corrigió. |
| Cadena programada «Único» | ✅ | Programada a las 12:50. Ronda 12:52:08 a 12:58:06 (5 min 58 s). Pedido creado 12:55:25; Banco de ideas listo 12:56:30; Guionista listo 12:57:40 | La ronda la lanzó sola: `rutinas.cadena_mwz9rd0kdfmt` quedó con `ultima` 12:55:25 y `resultado: "ok"`. El Guionista recibió «Tu parte: …» con su instrucción. Pasos en vivo en `vivo/estado` y 2 líneas en `vivo/actividad`. El chat del grupo en Mi equipo ⏸: Chrome no pudo capturar la plataforma (la página se quedaba ocupada). |
| Cadena inmediata (corre en la plataforma) | ✅ corre · ⚠️ instrucciones por revisar | Primera: 12:44:01 → Guionista 12:44:17 (16 s) → Calidad 12:44:25 (9 s) | Cada paso recibió «Tu parte: …» y el resultado anterior. Pero las 3 cadenas inmediatas (12:44, 12:55 y 12:56) llevaron **las mismas instrucciones** aunque el pedido cambió: al Guionista «Revisa el carrusel contra el MD…» y a Calidad «Hazme un clip de 30 segundos… con subtítulos». Calidad respondió que no tenía video. Falta confirmar si se escribieron así o si la plataforma reutiliza las instrucciones de antes. Las cadenas inmediatas no dejan línea en `vivo/actividad` ni pasos en `vivo/estado`. |
| Editor de video (Taller) | ❌ | — | El video subido no llegó: no hay pedido al Editor en `pedidos`, el almacén de archivos de la plataforma tiene 0 archivos y `CONTENIDO\Crudos` está vacío. Sin pedido no se pudo comprobar el motor ni medir las etapas. |
| Mi equipo: archivar, recuperar, borrar, quitar grupo | ⏸ | — | Pendiente. |
| Campana | ✅ en datos y código · ⏸ en pantalla | — | `vivo/resumen` no tiene `actualizacion`, así que no hay aviso. La página publicada trae completos #58, #61 («null»), #62 y #63. No se vio en pantalla (Chrome). |

**A mano:** borrar `C:\CreatorOS-limpia` (la herramienta no deja borrar carpetas en la raíz de `C:\`).
