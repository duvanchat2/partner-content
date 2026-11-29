# Creator OS v2 · Plan de rediseño

Reunión del 28-11-2026 con Sofía, Dilan y Laura. Revisión: **lunes**.
La v1 (la de hoy) se queda como está. La v2 es otra pantalla encima del mismo motor.

## La idea en una frase
**Un edificio y un chat.** El cliente entra, ve su edificio con su marca, le escribe al Director y él se encarga de todo.
Lo tiene que entender un niño de 5 a 8 años: sin textos largos, sin configurar nada, nada técnico a la vista.

## Lo que dijo el equipo
| Tema | Decisión |
|---|---|
| Encadenar agentes, plantillas, grupos | **Se quita de la vista.** Las cadenas ya vienen armadas por detrás. |
| Hablar con cada agente | **Solo el Director.** Él reparte el trabajo (estratega → guionista → editor…) y responde. |
| Chats individuales | Se quitan o quedan escondidos. Dilan nunca los usa, así que el cliente tampoco. |
| Rutinas | **Se quitan de la vista.** Las fija KENNY&CO para todos (Director cada 10 min, métricas a diario, referencias cada semana…). |
| Cerebro de marca | **Solo visual:** un cerebro tecnológico animado. No muestra el MD (es interno). |
| Agente de aprendizaje | **Nuevo.** Guarda solo lo que el cliente corrige («no digas partner», «no me gusta esa música») y mejora el cerebro sin que nadie escriba nada. |
| Sesiones y Entregables | **Se quitan.** Después de la entrega, el cliente ya no se ve con Kenny. |
| Taller de video | **Se quita como sección.** El video se manda por el chat del Director: «acá está el video, edítalo». |
| Pendientes | Pasa a ser **«Contenidos por hacer»**: un tablero tipo Notion con las ideas que trae el Estratega (referencias de más de 10 000 compartidos + guion), y el cliente puede sumar notas. |
| Bandeja | **Nueva, muy visible:** lo que está por aprobar, en proceso y listo. Botones Aprobar / Pedir cambios / Rechazar. |
| Calendario | Se queda, más animado: qué está programado y cuántos contenidos por día. |
| Métricas | Como las de Kenny: seguidores, ganados, guardados, compartidos, vistas, gráfica por día, top 5. Con burbuja de chat («¿cuál fue mi mejor video?») y vista previa al tocar una publicación. |
| Analítica / ganadores | Tarjetas de «Ganador» con «Por qué pegó» y «Replicar». Si una pieza gana, se replica sola (imagen) o se manda guion (video). |
| Cómo se usa | Pasa a **«Ayuda»**: los videos de Kenny + un chat de dudas. |
| Notificaciones | Se quedan, en lenguaje simple: «Se desconectaron los discos, Mauricio». |
| Respuestas | Sin asteriscos ni bloques largos: frases cortas, como un humano. |
| Transcripción | **Whisper** por defecto (Dilan lo prefiere). AssemblyAI queda opcional. |
| Aspecto | Que no parezca Claude: fondo con movimiento, letra nueva, «visajoso». |

## Pantallas de la v2
1. **Mi edificio** (inicio). El edificio de la marca con sus pisos y los agentes moviéndose. Arriba, una barra con contadores (por aprobar, te esperan, en proceso, listos, tareas de la semana). Abajo, **el chat del Director**, siempre visible, con 📎 para mandar videos y archivos.
2. **Bandeja.** Tarjetas grandes con la vista previa: Aprobar / Cambios / Rechazar.
3. **Contenidos por hacer.** Tablero: ideas → grabando → listo. Cada tarjeta con la referencia, el guion y un botón «Ya lo grabé» (abre el chat con el video).
4. **Calendario.** Lo programado, con miniaturas y animación suave.
5. **Métricas.** Los números grandes, la gráfica, el top 5 y la burbuja para preguntar.
6. **Ganadores.** Las tarjetas «Ganador» y lo que se está replicando.
7. **Mi cerebro.** Animación del cerebro que «aprende», con un contador de cosas aprendidas y sin texto del MD.
8. **Ayuda.** Videos de Kenny + chat de dudas.
9. **Mis redes** (en «Más»). Instagram, TikTok y YouTube, cada una con su estado: ✅ Conectada · ⚠️ Hay que volver a entrar · «Conectar». Es el único lugar para conectar o reconectar; el Director avisa en la campana cuando una red se desconecta, con un toque que lleva aquí.

Menú: 5 íconos grandes (Edificio, Bandeja, Por hacer, Calendario, Métricas) y «Más» (Ganadores, Cerebro, Mis redes, Ayuda).

## Lo que cambia por detrás
- **Director como única puerta:** todo pedido del chat va al Director. Él decide qué agentes usar con cadenas fijas, por ejemplo:
  - «quiero ideas» → Analizador + Estratega → Guionista → Director → tablero «Por hacer»;
  - «edita este video» → Editor (con referencias del tablero) → Bandeja;
  - «programa / sube» → Gerente de redes → Calendario;
  - pieza ganadora → Estratega → Carruseles/Guion → Bandeja.
- **Así arma el Director las cadenas (ya programado, 0.3.3):** al recibir un mensaje, el Director decide un plan en JSON (`{plan:[{agente,instruccion}], aviso}`) con recetas fijas o, si no encaja ninguna, la cadena más corta (máx. 5 agentes). La plataforma lo ejecuta con el motor de cadenas, y el último paso siempre es el Director resumiendo al cliente en 2–3 frases. Si es un saludo o una duda simple, responde él mismo. Los pasos que necesitan el PC (Editor) siguen en la oficina con la ronda. Recetas en `RECETAS` (plataforma).
- **Rutinas fijas para todos:** Director revisa la bandeja cada 10 min; métricas a diario; analítica y ganadores a diario; referencias cada semana.
- **Agente de aprendizaje:** escucha las correcciones del cliente y las guarda en `cerebro.aprendido` (lista corta, con fecha). Todos los agentes lo leen.
- **Respuestas limpias:** formato corto y sin markdown en todo lo que ve el cliente.
- **Todo sigue igual en lo demás:** misma base de datos, oficina, instalador, actualizaciones y respaldos.

## Redes sociales: cómo se conectan
- **Ahora (Fase 1): todo por el navegador.** Conectar las cuentas, leer métricas, analizar, programar y publicar se hace con el navegador del PC del cliente (Claude in Chrome / navegador de la app), con su sesión iniciada. «Conectar» en *Mis redes* abre la red para que el cliente entre una vez; si la sesión se cierra, el estado pasa a ⚠️ y el Director avisa.
- **Fase 2: apps propias** registradas por KENNY&CO, con acceso oficial (OAuth) y servidas desde el VPS:
  - ✅ Instagram y Facebook (Meta): ya las tenemos.
  - ⏳ TikTok: falta crear y aprobar la app (TikTok for Developers: Login Kit + Content Posting API + Display API).
  - ⏳ YouTube: falta crear el proyecto en Google Cloud con YouTube Data API v3 + YouTube Analytics API y pasar la verificación de OAuth.
  - Cuando estén aprobadas, *Mis redes* cambia «Conectar» por el permiso oficial y la oficina deja de depender del navegador para publicar y medir. El navegador queda solo para investigar cuentas ajenas (referencias, virales).
- Zernio se descartó como base: su API es cerrada y se paga por cuenta. Postiz (open source) queda como opción si conviene no mantener la integración propia.

## Diseño
- Guía completa y prompt: [`DISENO-V2.md`](DISENO-V2.md).
- **Se diseña primero en Claude Design** (pantallas 1, 2, 3 y 5) y lo aprueba el equipo. Después se programa.
- Referencias: los bocetos de Dilan (edificio Kenny, Métricas, Ganadores). Fondo oscuro, dorado de acento, números grandes en serif y tarjetas con imagen.
- **Animaciones livianas:**
  - CSS y SVG (no pesan y no se instala nada).
  - El edificio, en pixel o isométrico 2.5D con capas animadas. El 3D (three.js) solo si se abre a propósito y con carga diferida.
  - Respetar «reducir movimiento» del sistema.
  - Meta: la página carga en menos de 2 s y no pasa de ~1 MB sin contar videos.
- Una letra con carácter (por ejemplo, serif para los números grandes y sans para el texto) y textos de máximo una línea.

## Orden de trabajo (hasta el lunes)
| # | Qué | Quién |
|---|---|---|
| 1 | Bocetos en Claude Design: Edificio + chat, Bandeja, Por hacer, Métricas | Duvan |
| 2 | Visto bueno del equipo (por el grupo) | Sofía / Dilan |
| 3 | Programar la v2 sobre el mismo motor: Edificio + chat del Director + Bandeja | Claude |
| 4 | Director como única puerta + rutinas fijas + respuestas limpias | Claude |
| 5 | Por hacer, Calendario y Métricas (con burbuja de chat) | Claude |
| 6 | Cerebro animado + agente de aprendizaje + Ayuda | Claude |
| 7 | Demo grabada para el lunes y versión 0.4.0 en el repo público | Duvan + Claude |

Lo que no alcance para el lunes (por ejemplo, Ganadores o la conexión real de métricas) queda para la semana siguiente.

## Preguntas abiertas
1. ¿El edificio es el mismo para todos con el logo y colores de cada marca, o cada cliente tiene un diseño propio?
2. ¿Qué redes conectamos primero para las métricas (Instagram, YouTube, TikTok)? ¿Con qué acceso (navegador del cliente o API)?
3. ¿«Replicar ganadores» publica solo o siempre pasa por la Bandeja? (Hoy: siempre por la Bandeja, modo «Pedir aprobación».)
4. ¿Los videos de Ayuda ya están grabados?
