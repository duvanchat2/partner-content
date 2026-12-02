# Auditoría de producción · Creator OS v2 · 02-12-2026

**Auditor:** supervisor en la nube (Claude Code), con MOUSTRO en modo Operar (§6 piso de calidad, §7 verificación). La skill `web-design-guidelines` no está instalada en esta sesión; sus controles de accesibilidad se hicieron a mano (foco, teclado, contraste, objetivos táctiles).
**No se editó nada en `archivos/`.**

**Qué se auditó:** la rama `diseno/creator-os-ejecutor`, commit `5b445af`, porque es lo que está publicado en el proyecto de claude.ai: el sha256 de `Mi cerebro.dc.html`, `Creator OS v2.dc.html`, `cerebro3d.js` y `avisos-store.js` coincide con el del artifact. Incluye A18 a A21 (Mi cerebro), que todavía no se habían integrado en `diseno/creator-os-visual`. En la Bitácora no había ninguna otra auditoría en curso.

**Cómo:**
- Playwright (Chromium) a 1440×900 y 1280×800, con eventos de puntero reales (`mouse.click` en el centro, comprobando antes con `elementFromPoint`) y teclado real (Tab, Enter, Espacio, Esc).
- Archivos servidos localmente con `demo.mp4`, primero con `python -m http.server` y después con un servidor que acepta `Range` (ver el punto P-PROD-2).
- **509 elementos tocados** en 15 pantallas y estados.
- Capturas en `revisiones/capturas-auditoria/`.

---

## a) Veredicto

**LISTO CON CAMBIOS.** La app se entiende y casi todo funciona (0 errores de JavaScript, 0 desbordes, «reducir movimiento» correcto y 0 videos al abrir). Pero hay **4 problemas P0** que rompen tareas reales de Laura:
- «Pedir cambios» no deja decir qué cambiar;
- el Director contesta mal «¿Cuál fue mi mejor video?»;
- los carruseles se aprueban sin ver sus láminas;
- el video y las miniaturas de prueba no son de una clínica dental.

**Con las tandas 1 y 2 se puede probar con un cliente real.** Producción real además necesita la lista de programación del punto 8.

---

## b) Las 15 tareas de Laura

| # | Tarea | ¿Logrado? | Clics | Tiempo aprox. | Dudas y palabras confusas | Severidad |
|---|---|---|---|---|---|---|
| T1 | Abrir por primera vez | Sí | 3 (guía) | 20 s | En el paso 1 sale el aviso «Se desconectaron los discos, Mauricio»: «¿quién es Mauricio? ¿qué discos?». Arriba, «Te esperan» no dice qué espera | P1 |
| T2 | Pedirle ideas al Director | Sí | 1 | 5 s | Ve los puntitos «…». Dice «buscando **10** ideas» y entrega «**1** idea nueva». El texto libre recibe la misma respuesta | P2 |
| T3 | Ver un reel y aprobarlo | Sí* | 6 | 30 s | Reproducir, pausa, sonido, pantalla completa y barra de tiempo funcionan (*la barra solo con un servidor que acepte Range). Aprobar → «Aprobado · sale mañana 7 pm · Deshacer» → Deshacer la devuelve. Los botones del reproductor miden 36 px | P2 |
| T4 | Pedir cambios | **No** | 1 | — | Al tocar «Pedir cambios», la pieza se va y sale «Listo, le paso tus cambios al equipo», **sin preguntar qué cambiar** | **P0** |
| T5 | Rechazar | Sí | 2 | 5 s | «¿Rechazar «3 hábitos…»?» → «Sí, rechazar» → «Descartado. No se publica». Claro | — |
| T6 | Responder en Te preguntan | Sí | 2 | 5 s | «Listo · Sí, a las 7 pm» con Deshacer. Claro | — |
| T7 | Qué sale hoy y esta semana; mover una pieza | Con ayuda | 4 | 40 s | «¿Qué sale hoy?» responde «¡Hecho! Ya estoy en eso 👍», que no contesta. Abrir una pieza, ver su video y arrastrarla («Movido al sábado 2:30 pm») funciona con mouse; **con teclado no se llega a las piezas**, y Esc no cierra el panel | P1 |
| T8 | ¿Me está yendo bien? (Métricas) | Con ayuda | 3 | 30 s | La burbuja «¿Cuál fue mi mejor video?» responde **«Lo pongo a editar ✂️»**. El top 5 abre «solo mirar» y reproduce. Cambiar de red funciona. En la lista aparece un video llamado «**C_whatsapp**» | **P0** |
| T9 | Ganadores y pedir uno parecido | Sí | 2 | 10 s | «Le pedí al equipo uno parecido · va a Por hacer». Claro | — |
| T10 | Arreglar Instagram | Sí | 2–3 | 15 s | Campana → aviso → Mis redes → «Volver a entrar» → «Reconectando…» → Conectada | — |
| T11 | Mandar un video para editar | Con ayuda | 2–4 | 40 s | El 📎 del chat funciona («Listo: 1 video por aprobar»). En Estudio, el botón «Elegir video» queda **escondido debajo del pliegue** (hay que bajar dentro de la tarjeta) a 1440 y a 1280 | P1 |
| T12 | Ver qué hace un personaje; flechas, zoom y cielo | Sí | 1 | 10 s | Tocar «Producción» abre su chat con la lista de tareas. Flechas, zoom y Mañana/Tarde/Noche funcionan. Los botones de flechas miden 40 px | P2 |
| T13 | Por hacer: «Ya lo grabé», nota y guion | Sí | 3 | 20 s | Todo funciona | — |
| T14 | Mi cerebro | Sí | 1–2 | 15 s | Se entiende: 85 %, zonas con «Completo» o «Falta 1 cosa», y lo aprendido dentro de cada zona. En el encabezado del panel de zona sigue el «3/4». Esc no cierra el panel | P2 |
| T15 | Pedir ayuda | Con ayuda | 1 | 10 s | Ayuda solo dice «Los videos de Kenny llegan pronto» y «Pregúntale al Director». No hay forma de hablar con una persona | P1 |

**En la voz de Laura:** «Casi todo lo entendí sola, y me gustó que siempre me deja deshacer. Lo que me confundió fue que le di "Pedir cambios" y no me preguntó qué quería cambiar; le pregunté cuál fue mi mejor video y me dijo que lo iba a editar; y el carrusel que tenía que aprobar estaba en blanco. Tampoco sé quién es Mauricio ni qué discos se desconectaron. Y cuando quise conectar YouTube y me arrepentí, no encontré cómo salir de esa ventana.»

---

## c) Barrido funcional (509 elementos, 15 pantallas y estados, 1440)

Resumen: **0 errores de JavaScript en la consola**. Una sola respuesta 404: el conocido `{{ refV.poster }}` (inofensivo). Todos los `<button>` tienen foco visible. Los «sin respuesta» se revisaron uno por uno; casi todos son falsos positivos (ver la última fila).

| Pantalla | Elemento | Qué debería hacer | Qué hizo | Resultado |
|---|---|---|---|---|
| Bandeja · Para aprobar | «Pedir cambios» (tarjeta y vista previa) | Preguntar qué cambiar | Saca la pieza y avisa «Listo, le paso tus cambios…» sin preguntar (`Creator OS v2.dc.html:806`) | **FALLA** |
| Director (todas las pantallas) | Burbuja y atajo «¿Cuál fue mi mejor video?» | Decir cuál fue el mejor | «Lo pongo a editar ✂️»: la regla `/video\|edit\|📎/` (`Creator OS v2.dc.html:859`) va antes que `/mejor\|métric/` (`:867`) | **FALLA** |
| Director | Atajo «¿Qué sale hoy?» | Decir qué sale hoy | Respuesta genérica «¡Hecho! Ya estoy en eso 👍» (`:871`) | **FALLA** |
| Mis redes | Flujo «Conectar» | Poder salir | Sin botón Cerrar o Cancelar, y Esc no cierra; solo se sale con un clic en el fondo | **FALLA** |
| Calendario · semana | Piezas (`div role="button"`) | Teclado: Tab + Enter | Sin `tabindex`: no se llega con Tab (`Calendario.dc.html:132`) | **FALLA** |
| Calendario | Panel de la pieza | Esc cierra | No cierra | **FALLA** |
| Calendario | Filtro de redes: apagar la última | Avisar por qué no | No pasa nada, en silencio | **FALLA** (P2) |
| Calendario · mes | «Esta semana» (cabecera) | Llevar a esta semana | No hace nada | **FALLA** (P2) |
| Ganadores | Aviso «En tu plataforma…» | No tapar controles | Tapa «Ver detalles» en 2 de 6 tarjetas mientras está visible | **FALLA** (P2) |
| Mi cerebro | Panel de zona | Esc cierra | No cierra | **FALLA** (P2) |
| Todas | «Enviar» con el campo vacío | Deshabilitado o una pista | No hace nada y se ve activo | **FALLA** (P2) |
| Bandeja | Aprobar · Deshacer · Rechazar (con confirmación) · Te preguntan · En camino por título · Listo «solo mirar» | Lo de siempre | Funciona | OK |
| Vista previa | Reproducir, pausa, silenciar, pantalla completa, barra, láminas, pieza siguiente y anterior, cerrar, Esc con foco de vuelta | Lo de siempre | Funciona (la barra, con Range) | OK |
| Mi edificio | Guía (Siguiente, Saltar, Listo, Esc), cielo, flechas y zoom (el dibujo cambia), departamento → chat del agente, atajos | Lo de siempre | Funciona | OK |
| Por hacer, Métricas, Ganadores, Estudio, Mis redes, Mi cerebro (A19–A21), campana y Más | Navegar, abrir, cambiar estado y avisos | Lo de siempre | Funciona | OK |
| Falsos positivos del barrido | Botones de la sección en la que ya estás, «Mañana» ya elegida, flechas y zoom del 3D (cambian el canvas, no el DOM), 📎 (abre el selector del sistema), menú lateral detrás de la Vista previa (ventana encima) | — | Es el comportamiento esperado | OK |

**Teclado:** el foco se ve en todas las pantallas y Tab nunca deja el foco fuera de pantalla. **No hay «saltar al contenido»**: cada pantalla empieza por los 6 botones del menú. Esc cierra la Vista previa, la campana, Más, el chat del agente y el guion de Por hacer, con el foco de vuelta. **Esc no cierra** el panel del Calendario, el panel de zona de Mi cerebro ni el flujo de Conectar.

**Objetivos táctiles de menos de 44 px:** 6 flechas y zoom del 3D (40 px), «Otra cosa…» (40 px) y 4 botones del reproductor (36 px).

**Contraste (AA):** «2» de la campana (3,4:1, blanco sobre rojo), etiqueta «Redes» del edificio (4,3:1), «Ganadores» en gris en Ganadores (3,9:1) y avatar «DL» en Ganadores (2,5:1). El resto pasa.

---

## d) Miniaturas y vistas previas

| Pantalla | ¿Tiene miniatura? | ¿Reproduce? | Resultado |
|---|---|---|---|
| Bandeja · Para aprobar (reels) | Sí (posters) | Sí (vista previa completa) | OK |
| Bandeja · Para aprobar (carrusel «3 hábitos») | **No**: degradado oscuro con un botón ▶ engañoso | Abre, pero **las 6 láminas están vacías**: solo el título sobre un degradado | **FALLA (P0)** |
| Bandeja · Te preguntan | Sí | Abre la vista previa (por aprobar) o el aviso A15 (publicada) | OK |
| Bandeja · En camino (en edición) | Sí | Abre Estudio en su video | OK |
| Bandeja · En camino › Listo (carrusel «Mitos #4») | Portada de texto, sin imagen | «Solo mirar»; las láminas también vacías | **FALLA (P1)** |
| Por hacer | Sí (4) | Sí (la referencia reproduce) | OK |
| Calendario · semana a 1440 | Sí (14 de 14) | Sí (el panel de la pieza reproduce) | OK |
| Calendario · semana a 1280 | **No (0 de 14)** | Sí | **FALLA (P1)** |
| Calendario · mes | **No**: solo puntitos verdes y un número | — | **FALLA (P1)** |
| Calendario · panel del día | Sí (tarjetas 9:16) | Sí | OK |
| Métricas · top 5 y lista | Sí (20) | Sí («solo mirar») | OK |
| Ganadores | Reels sí; las estáticas son tarjetas de texto (es su contenido) | La portada da el aviso A15 | OK |
| Estudio | Sí (5) | Sí (editor) | OK |
| **Todas** | El video y los posters de prueba muestran **la pantalla de otra app** (RentApp, «GAMES 2.0», After Effects), no a una clínica dental | — | **FALLA para la demo (P0)** |

**Carga inicial** (servidor local, 1440):
- título visible en 1,0 s y 3D en 2,4 s;
- **0 videos**;
- **5,87 MB en total**, que no cumple la meta de 1 MB. 5,31 MB son la fuente de íconos Material Symbols; los archivos propios pesan 295 KB y three.js 137 KB.

---

## e) Problemas priorizados

### P0: rompen una tarea
1. **«Pedir cambios» no pregunta qué cambiar** (T4). Evidencia: `capturas-auditoria/T4-1-pedir.jpg`; `Creator OS v2.dc.html:806` (`changes(id)` mueve la pieza sin nota).
2. **El Director responde mal «¿Cuál fue mi mejor video?»** (T8) y «¿Qué sale hoy?» (T7). Evidencia: `T8-1-burbuja.jpg`; orden de las reglas en `Creator OS v2.dc.html:859` y `:867`; respuesta genérica en `:871`.
3. **Carruseles sin contenido:** las láminas están vacías en la vista previa y la tarjeta no tiene portada, pero sí un ▶. Laura aprueba algo que no vio. Evidencia: `C-1.jpg`, `T4-1-pedir.jpg` (tarjeta de la izquierda).
4. **El video y los posters de demostración no son de una clínica** (pantallas de otra app). Para una demo con un cliente da muy mala impresión. Evidencia: `T11-4-elegido-1440.jpg`, `T3-5-aprobado.jpg`. **Lo resuelve el dueño:** un video corto de clínica dental, propio o con permiso. Después se regeneran los posters con ffmpeg.

### P1: confunden a Laura
5. **Flujo «Conectar» sin salida visible** (ni botón Cerrar ni Esc). Evidencia: `D-3-conectar.jpg`.
6. **«Elegir video» escondido** en Estudio (bajo el pliegue, a 1440 y a 1280). Evidencia: `T11-2-subir.jpg`.
7. **Calendario:** sin miniaturas a 1280 y en la vista de mes. Las piezas no se pueden usar con teclado y Esc no cierra el panel. Evidencia: `cal-semana-1280.jpg`, `cal-mes-1440.jpg`; `Calendario.dc.html:132`.
8. **«C_whatsapp»** como título de un video en Métricas (`Metricas.dc.html:237`).
9. **Ayuda casi vacía**, sin forma de hablar con una persona. Evidencia: `T15-0.jpg`.
10. **Primer ingreso:** el aviso «Se desconectaron los discos, Mauricio» sale durante la guía. El texto es una decisión vigente de PLAN-V2; lo que se corrige es **cuándo** sale: después de la guía. Evidencia: `T1-1-guia.jpg`.
11. **Vista previa de carrusel:** «Rechazar» queda cortado contra el borde del panel, y hay dos pares de flechas pegados (pieza y lámina). Evidencia: `C-1.jpg`.
12. **«Te esperan»** en la barra superior no dice qué espera (videos por grabar, en Por hacer).

### P2: pulido
13. Esc no cierra el panel de zona de Mi cerebro; en ese panel sigue la fracción «3/4».
14. Objetivos de menos de 44 px: flechas y zoom del 3D (40), «Otra cosa…» (40) y el reproductor (36).
15. El filtro de redes del Calendario no explica por qué no deja apagar la última; «Esta semana» no hace nada en la vista de mes.
16. El aviso de Ganadores tapa «Ver detalles».
17. «Enviar» con el campo vacío no hace nada y se ve activo.
18. Contraste: «2» de la campana, «Redes», «Ganadores» y avatar «DL». No hay «saltar al contenido».
19. El Director dice «buscando 10 ideas» y entrega 1; en Estudio, «Programado · Jue · 7:…» se corta.

### Textos que el equipo todavía no aprobó (siguen en pantalla)
Atajos del Director, los 3 pasos de la guía, «Estás al día», «Los videos de Kenny llegan pronto», «Pensando…» en el chat del agente y las 23 reglas de ejemplo de Mi cerebro (A20). Palabras técnicas visibles: ninguna, salvo «demo» en el usuario `@dralaura.demo`. MAYÚSCULAS escritas: 0. Textos de varias líneas donde debería ir una: ninguno grave.

---

## f) Qué funciona solo en la demo

### Bloqueantes para una DEMO con un cliente real (mañana)
| Qué falta | Quién lo resuelve |
|---|---|
| Video y posters de clínica dental en lugar de `demo.mp4` (pantallas de otra app) | **Dueño** (conseguir el video) + ejecutor (posters con ffmpeg) |
| «Pedir cambios» con nota (P0-1) | Ejecutor (diseño) |
| Respuestas del Director a «mejor video» y «qué sale hoy» (P0-2) | Ejecutor (diseño; textos con visto bueno del dueño) |
| Láminas reales en los carruseles (P0-3) | Ejecutor (diseño; el dueño revisa el contenido de ejemplo) |
| Flujo Conectar con salida (P1-5) | Ejecutor |
| Ayuda con contacto humano (P1-9) | Dueño (qué canal: WhatsApp de KENNY&CO) + ejecutor |

### Bloqueantes para PRODUCCIÓN real (necesitan datos o backend)
| # | Qué falta | Quién |
|---|---|---|
| P-PROD-1 | **Fuente de íconos de 5,3 MB:** usar SVG o pedir solo los íconos que se usan (`&icon_names=`). Hoy la carga pesa 5,9 MB contra la meta de 1 MB | Programación |
| P-PROD-2 | **El servidor de videos tiene que aceptar `Range`** (206 Partial Content). Sin eso no se puede adelantar un video: comprobado, con `python -m http.server` la barra vuelve al segundo 0 | Programación / hosting |
| P-PROD-3 | Videos y miniaturas reales del cliente (hoy, `demo.mp4` y `posters/`) | Programación |
| P-PROD-4 | Enlaces reales a las publicaciones (hoy, el aviso A15 de la demo) | Programación |
| P-PROD-5 | Conexión real de Instagram, Facebook, TikTok y YouTube (OAuth); hoy `__coNets` es simulado | Programación |
| P-PROD-6 | Respuestas reales del Director y de los agentes: hoy son reglas por palabras (`Creator OS v2.dc.html:845–871`). En producción, la IA con la clave del cliente | Programación |
| P-PROD-7 | Datos reales: métricas, calendario, Bandeja, ganadores, el cerebro (`cerebro.json`) y avisos (`avisos-store.js` es de ejemplo) | Programación |
| P-PROD-8 | Subida real de videos (hoy el «Subiendo 28 %» es simulado) | Programación |
| P-PROD-9 | Agente de aprendizaje en el servidor (ver `direccion/AGENTE-APRENDIZAJE-DISCUSION.md`) | Programación (plataforma de Dylan) |
| P-PROD-10 | La guía se guarda en `localStorage`: pasarla al perfil del usuario para que no reaparezca en otro equipo | Programación |
| P-PROD-11 | El 3D se carga en 2,4 s (meta: menos de 2 s después de mostrar la pantalla); three.js viene de jsDelivr con versión fija | Programación |
| P-PROD-12 | El 404 de `poster="{{ refV.poster }}"` desaparece al resolver el poster en el servidor | Programación |
| P-PROD-13 | Versión celular (no auditada: solo escritorio, por decisión vigente) | Diseño |

---

## g) Prompt para el ejecutor (o Claude Design), por tandas

Reglas para las tres tandas: rama `diseno/creator-os-ejecutor`; antes de editar, compara el sha256 del artifact contra la rama; un commit por tanda; NOTAS-DISENO.md y la Bitácora al día; verificación a 1440 y 1280 con mouse y teclado. Los textos marcados **(PROPUESTA)** esperan el visto bueno de Duvan: impleméntalos tal cual y lístalos en NOTAS.

### Tanda 1 · P0 (lógica autorizada como A22)
```
Supervisor · Auditoría 02-12 · TANDA 1 (P0). Haz SOLO esto (detalle en design/creator-os/revisiones/AUDITORIA-PRODUCCION-2026-12-02.md):
1. PEDIR CAMBIOS CON NOTA (Bandeja, tarjeta y Vista previa): al tocar «Pedir cambios», no muevas la pieza todavía. Abre en la misma tarjeta o panel un campo con el placeholder «¿Qué cambiamos aquí?» (texto que ya existe en Estudio) y el botón «Enviar»; con Enter también se envía. Recién al enviar: changes(id) con la nota, el aviso «Listo, le paso tus cambios al equipo» y la pieza pasa a En camino con la nota visible. Esc o «Cancelar» cierran sin cambios. Además manda la nota al agente de aprendizaje (evento co-learn), como en A21.
2. DIRECTOR (Creator OS v2.dc.html, alrededor de las líneas 845–871): pon la regla /mejor|métric|metric|seguidor/ ANTES de /video|edit|📎/. Agrega una regla para /sale hoy|qué sale|hoy/ que conteste con lo de hoy, sacado de los datos del Calendario: «Hoy sale «<título>» a las <hora> en <red>» (PROPUESTA), con la tarjeta «Ver calendario» (PROPUESTA) que lleva al Calendario. En la de ideas, cambia «buscando 10 ideas» por «buscando ideas» (PROPUESTA).
3. CARRUSELES CON CONTENIDO: el carrusel «3 hábitos para una sonrisa sana» y «Mitos de la sonrisa #4» tienen 6 láminas reales en 4:5, al estilo de la marca: fondo de la paleta, título grande y una frase por lámina. Escribe el texto de ejemplo en la voz de la Dra. Laura y lístalo en NOTAS para que el dueño lo revise. La tarjeta muestra la lámina 1 como portada (sin ▶: los carruseles no se reproducen; usa el ícono de láminas).
4. VISTA PREVIA DE CARRUSEL: la botonera (Aprobar · Pedir cambios · Rechazar · ⋯) no se corta a 1440 ni a 1280. Separa las flechas de pieza de las de lámina: las de lámina dentro de la imagen y las de pieza arriba, junto a «Para aprobar · 2 de 3».
5. CALENDARIO, MINIATURAS: en la semana a 1280 muestra la miniatura (más chica, 28×50, si no cabe la de 1440). En la vista de mes, cada día con piezas muestra la miniatura de la primera pieza (y «+N» si hay más) en lugar de solo puntitos.
6. MÉTRICAS: cambia «C_whatsapp» (Metricas.dc.html:237) por un título real de la lista de ejemplo.
Verifica, publica, anota y haz commit «diseño: auditoría tanda 1 – P0».
```

### Tanda 2 · P1
```
Supervisor · Auditoría 02-12 · TANDA 2 (P1). Haz SOLO esto:
1. MIS REDES, FLUJO CONECTAR: botón «Cerrar» (ícono close, 44 px, con aria-label «Cerrar») arriba a la derecha del modal, y Esc también lo cierra. El foco vuelve al botón «Conectar».
2. ESTUDIO: «Elegir video» visible sin hacer scroll a 1440 y a 1280. Baja la altura del campo «¿Qué quieres que hagamos?» (3 líneas) y deja el botón justo debajo; toda la tarjeta, clicable para elegir archivo.
3. CALENDARIO, TECLADO: las piezas (div role="button", Calendario.dc.html:132) llevan tabindex="0", style-focus-visible y onKeyDown (Enter y Espacio abren). Esc cierra el panel de la pieza y el foco vuelve a la pieza.
4. PRIMER INGRESO: mientras la guía de primera visita está abierta, no muestres el aviso de entrada «Se desconectaron los discos, Mauricio»; muéstralo 1 s después de terminar o saltar la guía.
5. AYUDA: debajo de «Pregúntale al Director», agrega «Escríbele a tu equipo por WhatsApp» (PROPUESTA; el enlace lo da Duvan, en la demo da el aviso A15) y 3 preguntas frecuentes plegables (PROPUESTA; escríbelas cortas y lístalas en NOTAS): «¿Cómo apruebo un video?», «¿Cómo cambio algo que no me gusta?», «¿Qué es Mi cerebro?».
6. BARRA SUPERIOR: «Te esperan» → «Por grabar» (PROPUESTA), y su tooltip y aria-label dicen qué es.
Verifica, publica, anota y haz commit «diseño: auditoría tanda 2 – P1».
```

### Tanda 3 · P2
```
Supervisor · Auditoría 02-12 · TANDA 3 (P2). Haz SOLO esto:
1. MI CEREBRO: Esc cierra el panel de zona (el foco vuelve a la zona) y quita la fracción «3/4» del encabezado del panel (usa «Completo» o «Falta 1 cosa», como en la etiqueta).
2. OBJETIVOS DE 44 PX: flechas y zoom del 3D, «Otra cosa…» en Te preguntan y los 4 botones del reproductor de la Vista previa (Reproducir, Silenciar, Pantalla completa y Cerrar).
3. CALENDARIO: si se intenta apagar la última red del filtro, aviso «Deja al menos una red» (PROPUESTA). En la vista de mes, «Esta semana» de la barra superior cambia a la vista semana de hoy.
4. GANADORES: el aviso «En tu plataforma…» abajo al centro, donde no tape «Ver detalles».
5. «ENVIAR» con el campo vacío: se ve deshabilitado (opacity .5, aria-disabled) y, si se toca, enfoca el campo.
6. ACCESIBILIDAD: contraste AA en el «2» de la campana (texto negro sobre rojo, o rojo más oscuro), la etiqueta «Redes», «Ganadores» en gris y el avatar «DL»; y un enlace «Saltar al contenido» (PROPUESTA) que aparece con el primer Tab.
Verifica, publica, anota y haz commit «diseño: auditoría tanda 3 – P2».
```

**Además, del dueño:** el video de demostración de clínica dental (P0-4), el canal de contacto humano para Ayuda y el visto bueno a los textos **(PROPUESTA)** de las tres tandas.
