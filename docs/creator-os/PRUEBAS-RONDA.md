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
