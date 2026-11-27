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
