# Auditoría Creator OS v3

Base inicial: `2326f933464701e1433dc86e52fdc5ab4c1bf366` (#105); integrada con `main` en `8e61150` (#109) mediante `100becf`. Rama `codex/auditoria-v3`; [PR borrador #111](https://github.com/duvanchat2/partner-content/pull/111). El PR #106 se fusionó con solo el primer commit de pruebas (`58eb562`); las correcciones posteriores se entregan en #111. Se leyó el adjunto v3 y se contrastó con `docs/creator-os/BRIEF-CODEX-AUDITORIA-V3.md` incorporado por main. Las referencias describen el código integrado; cada arreglo conserva su commit.

## 1. Resumen (5 líneas)

1. No recomiendo todavía habilitar publicación autónoma para nuevos clientes: falta cerrar el contrato entre plataforma, oficina y servicio de Meta.
2. Se reprodujeron y corrigieron fallos de piezas, identidad de tarjetas, Calendario, referencias y bloqueo de vista previa.
3. Python pasó 120 pruebas; Playwright tras corregir la cadena de ideas pasó 48/49 y falla únicamente por el MP4 de demo ausente.
4. Estudio real ya no simula subidas; se conserva el chat real de #107 y se corrige su actualización con pasos tardíos.
5. La carga menor de 3 segundos y las integraciones de Claude, extensión, ronda y VPS requieren validación en producción.

## 2. Tabla de pruebas

Datos exclusivamente sintéticos. Claude y la base están simulados; las solicitudes externas se interceptan o bloquean. Los tests del motor usan el puente real con un componente mínimo, no prueban la interfaz React. Los tests de pantallas usan `support.js`, componentes y 3D reales con dependencias vendorizadas.

| Caso | Resultado | Evidencia en `tests/e2e/evidencia/` |
|---|---|---|
| Playwright final: corrección de cadena de ideas | 48 pasan, 1 falla (demo.mp4 404), 0 omitidos, 0 flaky; 20 min 55,4 s | `ideas-chain-full.txt`, `ideas-chain-full-results.json` |
| Playwright integrado con #109, anterior a esta corrección | 47 pasan, 1 falla, 0 omitidos, 0 flaky; 10 min 59,1 s | `integrated-final.txt`, `integrated-final-results.json` |
| Playwright sobre base #105 (histórico) | 46 pasan, 1 falla, 0 omitidos, 0 flaky; 12 min 47,5 s | `final.txt`, `final-results.json` |
| Python final repetido tras corregir la cadena | Pasa: 120 en 130,51 s, sin warnings | `pytest-ideas-chain.txt` |
| Python, base después de #105 | Pasa: 118 | `pytest-v3.txt` |
| FFprobe/FFmpeg bloqueados | Fallaban 2; pasan junto a 16 pruebas CLI | `preview-before.txt`, `preview-after.txt` |
| `set` con `update` fallido/colgado, fallback, errores y timeout | Pasa | M01–M05, `motor-before.txt` |
| Snapshots sin id, con ref.id o path | Pasa; repetido sin id también en los datos | M06, `snapshot-final-results.json` |
| Agentes oficina:true | Interpretación inicial retirada: el flag no debe enviar agentes de texto a la ronda. M07 actualizado comprueba ejecución en navegador | `ideas-chain-green-results.json`; la evidencia motor-office-after es histórica y su expectativa era incorrecta |
| Diseñador, piezas estáticas y revisión con mismo agente/título | Fallaba; pasa | M08, `motor-designer-after.txt` |
| Colisión de ids, reordenamiento y aprobación correcta | Fallaba; pasa | M09, `motor-identity-after.txt` |
| Regla conocida y filtro de emojis del Director | Pasa con IA simulada | M10 |
| Director → 3 piezas → Bandeja → cambios v2 → aprobar → grabado | Pasa | 03, `ui-before-results.json` |
| Aprendizaje, doble envío, timeout IA | Pasa | 04 |
| Datos tardíos: cerebro, calendario, métricas y pisos | Pasa | 05–06 |
| Ganadores: valores reales, null, permalink y URL insegura | Pasa | 07, 17 |
| Cerebro: 2/17 = 11%, editar, olvidar y deshacer | Pasa | 08 |
| Meta inválido/ausente → navegador; cancelar | Pasa | 09 |
| Pisos recientes/caducados, WebGL perdido y materiales liberados | Pasa en simulación | 10–11, 19 |
| Diez pantallas reales vacías; cliente ausente; móvil 390×844 | Pasa | 02, 13, 18; `capturas/` |
| Error al aprobar, grabar o rehacer | Pasa: aviso y sin falso éxito | 14, 16, 20 |
| Estados Calendario §8 | Fallaba; pasa | C01, `calendar-status-after.txt` |
| Calendario: bloquear JavaScript y permitir HTTPS | Fallaba bloqueo; pasan ambos | C02–C03, `calendar-url-after.txt` |
| Calendario real sin demo ni métricas inventadas, también mes | Fallaba; pasa | C04, `calendar-data-before.txt`, `calendar-data-after.txt` |
| Referencia real sin demo.mp4 | Fallaba; pasa | 21, `reference-after.txt` |
| Poster sin petición literal y poster demo conservado | Fallaba; pasa | V05, `poster-after.txt` |
| API/navegador, ficha tardía y HTML como texto | Pasa con mocks | V02–V04, `contracts-before-results.json` |
| Rechazo de una sola tarjeta | Pasa: confirmación individual y descartada persistido según §8 | V01, `final-results.json` |
| Demo: navegación y referencia | Falla comprobación de recursos: falta demo.mp4 | 01; no se ocultó ni se fabricó el recurso |
| Estudio y Chat Agente reales integrados | Pasan 4; R04 fallaba por pasos tardíos y ahora pasa; alias guionista → guion | R01–R04; `chat-late-red-results.json`, `chat-late-green-results.json` |
| Patrones de claves | 0 coincidencias en 63 archivos | `security-scan.json`; no certifica ausencia de secretos |
| Claude, ronda, extensión y VPS reales | Supuesto | No ejecutados ni publicación real |

La primera tanda UI dio 19/24. Cuatro fallos eran de producto y uno del instrumento: exigir que Babel se hubiera ejecutado. En otra tanda, el test esperaba `rechazado`, pero §8 exige `descartada`, que la aplicación guardó correctamente. Se corrigieron esas expectativas. No sumar ejecuciones de regresión como si fueran casos únicos distintos. La pasada completa anterior a integrar #109 dio 46/47; además se repitieron los dos casos M06 quitando también el id de los datos para comprobar realmente ref.id y path. Ambos pasaron. El código de producto no cambió entre esas dos ejecuciones históricas. La integración posterior conserva las mejoras de #107/#108 (enseñanza, división de ideas, estado y chat reales); su pasada completa dio 47/48 con el mismo único fallo de recurso demo ausente. Los cuatro tests reales/demo de Estudio/Chat vuelven a pasar en esta suite. La primera comprobación de Chat Agente dependía del texto animado y no detectó el defecto: se reforzó para inspeccionar los pasos demo y los mensajes Terminé; `chat-before-results.json` conserva su reproducción antes del arreglo.

## 3. Tabla de fallos

P1: riesgo de perder trabajo, actuar sobre otra pieza o afirmar acciones inexistentes. P2: función incorrecta/degradada. P3: deuda o riesgo pendiente de reproducción. No se confirmó P0 ni filtración de claves.

| Gravedad | Archivo:línea | Qué pasa / reproducción | Estado |
|---|---|---|---|
| P1 | `plataforma/v2/co-motor.js:90` | La auditoría introdujo una regresión al usar oficina:true: la cadena analista → estratega → guion quedaba esperando la ronda. | Revertido en `1559d4c` a petición del usuario: solo modo cola/oficina. Nueva regresión comprueba 3 piezas en Bandeja, 4 pedidos hecho y ninguna escritura destino oficina |
| P1 | `plataforma/v2/co-motor.js:109,287` | Catálogo disenador frente al mapa diseno: no se crean piezas y revisión podía usar guion. | Arreglado `a2a33c1`, M08; alias antiguo conservado |
| P1 | `plataforma/v2/co-motor.js:264–273,348` | paaB y paba colisionan; al invertir snapshot intercambiaban números de tarjeta. | Arreglado `eed446c`, M09; identidad estable durante la página |
| P1 | `plataforma/v2/Calendario.dc.html:426` | publicado/fallido/idea se convertían en programado: se reconocían estados de piezas, no §8 de calendario. | Arreglado `c80714b`, C01 |
| P1 | `plataforma/v2/Calendario.dc.html:497` | permalink JavaScript se enviaba a window.open. Test intercepta llamada; no demuestra ejecución en el host Claude. | Arreglado `e874344`, C02–C03; HTTPS sin credenciales |
| P1 | `plataforma/v2/Estudio de video.dc.html:407,443,447` | Seleccionar archivo solo conserva nombre; timers simulan subir, editar y programar sin bytes ni pedido. | Mitigado af477ea, R01; integración propuesta D1 |
| P2 | `plataforma/v2/Chat Agente.dc.html:238–252` | El chat de #107 leía pasos solo al construir: abrir vacío y después recibir vivo/estado dejaba el plan y saludo antiguos. | Arreglado `179cb24`, R04 rojo/verde. Se conserva la solución de main a los pasos ficticios; R02–R03 la protegen |
| P1 | `plugin/agents/community.md:3,21`; `plugin/skills/ronda-oficina/SKILL.md:93–100` | Community permite programar desde Chrome; ronda define navegador de solo lectura. | Propuesto D2; no se ejecutó Community |
| P1 | `plugin/agents/community.md:30`; `plugin/agents/referenciador.md:29`; `plataforma/v2/co-motor.js:274–283` | Escriben borradores/referentes en vivo/bandeja; la UI v2 pinta desde piezas. Entrega invisible. Son esquemas diferentes: no basta cambiar ruta. | Propuesto D3 |
| P1 | `plataforma/v2/co-motor.js:121–129,305–328` | set(full) usa último snapshot: puede pisar permalink/estado concurrente. Dos intentos de 12 s permiten hasta 24 s; timeout no cancela escritura remota. | Propuesto D4; concurrencia SDK no ejecutada |
| P1 | `plugin/skills/ronda-oficina/SKILL.md:80–85`; `docs/creator-os/CONTRATO-DATOS.md:191–207` | fechaHora no está definida en §8. Aprobación no fija un hash/version consumido obligatoriamente por todos los publicadores. | Propuesto D2/D4; idempotencia VPS declarada, no comprobada |
| P2 | `plataforma/v2/Calendario.dc.html:429,542,616,629` | Detalle real sin cuenta muestra cuenta demo, reproduce/descarga demo y presenta ceros no medidos; mes usa posters demo. | Arreglado `df4efed`, C04 |
| P2 | `plataforma/v2/Creator OS v2.dc.html:667` | Referencia real asignaba demo.mp4 al video. | Arreglado `0e5e4a6`, 21; reproductor real propuesto D1 |
| P2 | `plataforma/v2/Creator OS v2.dc.html:586,1110` | Petición literal de refV.poster antes de compilar provoca 404. | Arreglado `6056fad`, V05 |
| P2 | `plataforma/v2/Creator OS v2.dc.html:668`; `plataforma/v2/Estudio de video.dc.html:370` | demo.mp4 falta en checkout. No demuestra que el artefacto publicado carezca de un asset externo. | Propuesto D5 |
| P2 | `app/render/vista_previa.py:40,75` | Sondeo/codificación sin timeout podían bloquear indefinidamente. | Arreglado `f51cbe4`; 60 s sondeo, 1800 s por codificación; no limita ronda global |
| P2 | `plugin/skills/ronda-oficina/SKILL.md:36,94–97,114`; `app/render/service.py:46,237,266` | Main #108 fija 20 min globales, 15 por pedido y 2 por red, pero la última regla todavía dice 25. Son instrucciones, no supervisor; video permite 30 min por proceso. La ronda vacía ahora prescribe 3 lecturas: el hallazgo anterior de dos lecturas queda descartado. | Propuesto D6 |
| P2 | `plugin/agents/editor.md:20–24` | Plantilla demo fija y archivos T/R compartidos: estilo del MD no garantizado y dos instancias pueden mezclar trabajos. | Propuesto D6 |
| P2 | `plataforma/v2/co-motor.js:35,261`; `plugin/skills/ronda-oficina/SKILL.md:97` | Main amplió la caducidad a 24 h 15 min en UI frente a 24 h en ronda; syncNets solo reevalúa al recibir cliente. Sin snapshot nuevo la UI no vence por reloj. | Propuesto D7 |
| P2 | `plataforma/v2/Mis redes.dc.html:127,232`; `plataforma/v2/Creator OS v2.dc.html:1036` | Mensajes prometen publicación por navegador incluso en redes de lectura. | Propuesto D2/D7 |
| P2 | `plugin/commands/instalar.md:46`; `plugin/commands/respaldo.md:9` | k de conexión persiste en URL de cliente y puede entrar a respaldos. No es la clave de servicio, pero sí una capacidad sensible. | Solo propuesto D8, depende VPS |
| P2 | `plataforma/v2/co-motor.js:73–98,187` | Etiquetas ayudan, pero a.sys desde DB y aprendizaje interpolado fuera de frontera son superficies de inyección. No se demostró evasión del modelo con mocks. | Propuesto D9 |
| P3 | `plataforma/v2/co-motor.js:261,338–357`; `plataforma/v2/Creator OS v2.dc.html:783` | Suscripciones/registro de componentes/intervalo sin cierre explícito; errores de snapshot vacíos y listener de visibilidad anónimo. | Propuesto D10; no fuga medida por navegación normal |
| P3 | `plataforma/v2/Mi cerebro.dc.html:500`, flushOlvido | Escrituras de array desde snapshots distintos pueden restaurar una regla borrada; flush al salir acorta deshacer. Flujo simple sí pasa. | Propuesto D4; concurrencia no probada |
| P3 | `app/jobs.py:31`; `app/render/subs.py:87–88` | Cola sin máximo y regex de receta sin presupuesto: agotamiento si entradas no confiables. | Propuesto D6; DoS no reproducido; Compose exige clave y localhost |

## 4. Diffs propuestos, no aplicados

Son propuestas de contrato/diseño, no APIs existentes ni parches listos para el VPS. Confirmar capacidades del SDK antes de implementar; conservar el set que funciona hoy.

### D1. Archivos y actividad reales

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Formato v2
+Una subida solo termina tras almacenar bytes y recibir un asset verificable.
+El pedido referencia asset y pieza; el progreso viene de vivo/estado.
+Subidas y reproductor deben usar el mismo pedido/asset verificable.
+Sin medio, mostrar «Aún no hay video» y ocultar reproducir/descargar.
+Separar poster, video y permalink: preview puede ser un MP4, no una imagen.
```

Chat Agente ya recibe agent-id y lee pasos reales en main; este PR añade su actualización tardía y retira el listener al desmontar. No se propone rehacer esa integración. Acordar carga, cuotas y permisos con el runtime; no se inventó upload() para el navegador. Probar reinicio de página y recuperación desde base de subidas, notas y aprobaciones.

### D2. Una autoridad de publicación

```diff
--- plugin/agents/community.md
+++ plugin/agents/community.md
@@ Alcance
-Puedes abrir Meta Business Suite y programar las piezas aprobadas.
+El navegador solo lee. Prepara caption, red y horario como propuesta.
+La ronda publica por API tras verificar pieza, versión y hash aprobados.
+Sin API conectada, informa y espera; no cambia de canal silenciosamente.
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Publicación propuesta
+Definir aprobada_version, aprobada_hash y fecha ISO con zona horaria.
+Cambiar texto, medio, caption, red u horario invalida aprobación.
+Un publicador consume cada orden; concilia resultado incierto antes de repetir.
```

El VPS declara idempotencia por id_pieza. Probar timeout después de publicar y repetir la llamada. No cambiar a ciegas la clave a pieza/version/red: podría crear duplicados. Alinear también los textos de Mis redes y Ayuda.

### D3. Entregas de proceso visibles

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Extensión de Bandeja propuesta
+Definir entregas de proceso no publicables: referente, respuesta, decisión;
+id, pedido, agente, título, contenido, fuentes, estado y opciones.
+La Bandeja proyecta piezas y procesos y persiste la elección del cliente.
--- plugin/agents/referenciador.md
+++ plugin/agents/referenciador.md
@@ Entrega
-Dejar referentes en vivo/bandeja como si v2 ya los mostrara.
+Usar el nuevo contrato cuando exista consumidor v2. Mientras tanto, dejar
+resumen/enlaces en respuesta del pedido y actividad; no afirmar entrega
+en Bandeja sin confirmación de entrada visible.
```

Aplicar a Community; no convertir referentes en reels ficticios para hacerlos aparecer.

### D4. Concurrencia y resultado incierto

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Mutaciones
+Definir revisión y propietario por campo. Ante conflicto, releer y aplicar
+solo la intención todavía válida. Timeout significa «Por confirmar».
+Conciliar por id de operación antes de fallback/reintento.
+Aprendizaje usa ids estables de regla y cola de mutaciones serializada,
+no reemplazo de arrays desde copias potencialmente antiguas.
```

El nuevo `marcarAgente` de main también reemplaza vivo/estado desde una copia cacheada (`EST`), y no espera la escritura de inicio; dos actores pueden perder pasos o restaurar un estado viejo. Probar dos agentes y escritura inicial que termina después de la final antes de elegir una solución de concurrencia. No asumir set({merge:true}), transacciones o cancelación en window.claude. El if_version de herramientas de oficina no demuestra que exista en el SDK de pantalla. Esta dependencia impide sustituir hoy set por una API inventada.

### D5. Assets de demo

```diff
--- scripts/paquete-cliente.sh
+++ scripts/paquete-cliente.sh
@@ antes de copiar plataforma
+# Validar src/poster/href locales contra manifiesto de assets.
+# Si falta demo.mp4, detener paquete con diagnóstico accionable.
+# Obtener el medio autorizado del diseño; no usar contenido de clientes.
```

Confirmar si el publicador adjunta ese MP4 fuera de Git. Mantener la regresión fallida hasta que el paquete incluya el recurso.

### D6. Supervisor, plazos y aislamiento de video

```diff
--- plugin/skills/ronda-oficina/SKILL.md
+++ plugin/skills/ronda-oficina/SKILL.md
@@ Ejecución propuesta
+Unificar el límite global en 20 min; retirar la regla final que aún dice 25.
+Supervisor externo aplica deadline global, lease y recuperación tras cierre.
+Cada herramienta recibe presupuesto restante. Login/permiso ausente marca
+esperando_cliente y permite otros trabajos. Cerrar pestaña propia en finally.
--- plugin/agents/editor.md
+++ plugin/agents/editor.md
@@ Preparación
-Usar trabajo/T.json, trabajo/R.json y --plantilla demo.
+Usar trabajo/<pedido-id>/T.json y R.json; resolver plantilla validada de
+la instalación. No inventar una plantilla inexistente. Supervisor impone
+presupuesto total y cancela subprocesses; no 30 minutos por cada etapa.
```

Añadir límites de cola/tamaño y prueba de recuperación de lease. Para regex de recetas, restringir gramática o ejecutar sustituciones fuera del proceso de servicio con presupuesto. El timeout de preview de este PR solo acota cada subprocess.

### D7. Capacidades de redes

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ redes
+Definir fuente, capacidades leer/publicar, conectado_en y vence_en.
+UI y ronda comparten caducidad y la reevalúan también por reloj.
--- plataforma/v2/Mis redes.dc.html
+++ plataforma/v2/Mis redes.dc.html
@@ texto propuesto
-Publicamos y medimos
+Navegador: «Leemos tus métricas. La publicación no está habilitada».
+API con permiso verificado: «Publicamos lo que apruebes y medimos».
```

### D8. Meta sin capacidad persistente

```diff
--- plugin/commands/instalar.md
+++ plugin/commands/instalar.md
@@ Requiere cambio coordinado del VPS
-Guardar la URL con k en el documento del cliente.
+Generar enlace efímero de un uso, alcance conectar, ligado a cid/sesión/state.
+Canjear antes de redirigir; no persistir capacidad en DB ni respaldos.
+Excluir parámetros sensibles de logs y usar Referrer-Policy: no-referrer.
```

No se verificaron caducidad, revocación ni uso único del VPS. No se cambió endpoint ni se probó/reveló ninguna clave. No se afirma que k permita publicar: el instalador distingue conexión y servicio.

### D9. Datos no son instrucciones

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Agentes
+Rol/permisos provienen de catálogo versionado confiable, no a.sys editable.
+MD, web, aprendizaje y pedidos son datos. Validar planes por IDs/acciones
+permitidos, tamaño y número de pasos. El modelo no concede permisos.
+Probar cierre de etiquetas, falsas órdenes y enlaces con el modelo real,
+exigiendo ausencia de efectos externos no autorizados.
```

El test HTML confirma texto literal en Bandeja, no resistencia a prompt injection. new Function de support.js compila plantillas confiables; no prueba evaluación de texto de cliente. Los innerHTML del 3D usan principalmente catálogo estático; no se confirmó flujo de datos de cliente a esos sinks. Preservar esa frontera al personalizar.

### D10. Ciclo de vida y errores

```diff
--- docs/creator-os/CONTRATO-DATOS.md
+++ docs/creator-os/CONTRATO-DATOS.md
@@ Puente
+Definir attach/detach y dispose por instancia: liberar listeners, intervalos
+y unsubscribe si el SDK lo devuelve. Errores de snapshot cambian a estado
+desactualizado, con fecha y reintento. No imprimir documentos completos.
```

No eliminar todos los catch vacíos indiscriminadamente: algunos protegen avisos opcionales o almacenamiento local no disponible. La acumulación de timers de pantallas simuladas también merece revisión al reemplazarlas por eventos reales.

## 5. Velocidad

Medición del caso 12 sobre main integrado con #109, sin pytest concurrente; evidencia `tests/e2e/evidencia/performance-v3.json`. Es una observación en un contexto nuevo, no una distribución estadística ni una medición LCP. El tiempo hasta interfaz incluye el arnés de arranque.

| Medida | Resultado local |
|---|---:|
| Interfaz utilizable | 3.428 ms |
| Renderer 3D disponible | 3.454 ms |
| Babel cargado / compilaciones / duración | No / 0 / 0 ms |
| Draw calls en el frame observado | 738 |
| Geometrías / texturas / canvases | 410 / 10 / 1 |
| Triángulos por frame | 128.076 |
| Ventana CDP | 3.069 ms |
| TaskDuration / ScriptDuration en esa ventana | 1.023 / 1.011 ms |
| LayoutDuration / nuevos layouts | 0 ms / 0 |

La meta <3 s **no se alcanzó**. Chromium headless con SwiftShader, fuentes omitidas, localhost y Claude simulado no representa el host de producción. No comparar estos 3,43 s con los 10–18 s del usuario como si fueran una mejora antes/después: entornos y métodos son diferentes. La ejecución previa sobre base #105 midió 4.052/4.107 ms (`performance-base105.json`). No se aplicó un cambio de rendimiento que permita atribuir esta diferencia a una optimización; son observaciones individuales sujetas a variación.

Hallazgo: support.js:842 evalúa lógica .dc.html directamente; ensureBabel:1176 solo se usa para kind=jsx:1200–1211. Se observaron cero transformaciones en el arranque, por lo que no hay evidencia de que Babel explique los 10–18 s reportados. La recomendación general de [precompilar Babel](https://babeljs.io/docs/babel-standalone) aplica cuando está efectivamente en esa ruta.

Plan concreto (presupuesto propuesto, no promesa):

1. Cinco cargas frías y cinco calientes en Claude real; separar DNS/TLS, dependencias, fuentes, sibling fetch, compileTemplate, evalDcLogic, primer render y 3D. Registrar p50/p95 y main-thread, no solo DOMContentLoaded.
2. Meta UI <3 s: red/arranque ≤0,8 s, compilación/runtime ≤0,7 s, render ≤0,5 s y reserva ≤1 s. Navegación y conexión visibles sin esperar IA o escena.
3. Medir y reducir draw calls con geometrías/materiales compartidos e instancing; limitar densidad de píxel, detener RAF oculto e invalidar cuando haga falta. Reprobar pérdida de contexto y navegación.
4. Cargar 3D tras primer paint con placeholder estable, conservando import relativo, opts3d y dispose. Mejora UI percibida, no garantiza 3D en 3 s.
5. Si compileTemplate pesa, generar artefacto precompilado con hash del runtime y mismo contrato dc-import/renderVals, con fallback al compilador actual. Comparar diez pantallas, props y callbacks antes de activar; no reemplazar por un build React convencional.
6. Dependencias versionadas con caché/integridad compatibles con el host. Evaluar separar datos-demo sin romper utilidades compartidas.

No se cambió support.js ni se aplicó optimización especulativa. Chrome DevTools MCP 1.15.0 quedó instalado/registrado localmente, aislado y sin telemetría; initialize/tools-list devolvió 33 herramientas. Esta sesión no las expuso: se usó CDP mediante Playwright. Fuentes: [MCP oficial](https://github.com/ChromeDevTools/chrome-devtools-mcp/) y [medición DevTools](https://developer.chrome.com/docs/devtools/performance/overview).

## 6. Mejoras de producto

| Prioridad | Propuesta e impacto | Esfuerzo | Riesgo/condición |
|---|---|---|---|
| 1 | Tarjeta única con pedido, entregable, versión, cambios, aprobación, agenda y permalink | L | Migrar sin perder identidad/aprobación |
| 2 | «Necesito algo de ti»: motivo y acción concreta, sin progreso ficticio | M | Distinguir permiso, sesión, archivo y fallo técnico |
| 3 | Community prepara y publicador único verifica/ejecuta; preview exacta por red | L | API y política editorial |
| 4 | Agente de verificación editorial: hechos, fuentes, derechos y coherencia; no se autoaprueba | M | Evitar falsa certeza y exigir fuentes |
| 5 | Métricas → hipótesis → nueva propuesta, ventanas comparables y null conservado | M | Atribución incompleta/muestras pequeñas |
| 6 | Referenciador propone ideas originales con fuente/fecha, no «cambiar solo 10–15%» | S | Derechos y contenido repetitivo |
| 7 | Director/PM coordina backlog/capacidad; cada agente tiene entrada, salida y criterio de terminado | M | Evitar cadenas redundantes/costo sin entrega |
| 8 | Primera visita: marca, una red, una pieza; vacíos útiles sin cifras demo | M | No prometer publicación no disponible |
| 9 | Agenda con zona horaria, conflictos y hora propuesta antes de aprobar | M | DST y cambios invalidan aprobación |
| 10 | Biblioteca por pedido: bruto, receta, transcripción, preview y export final | L | Cuotas, permisos y retención |
| 11 | Resumen por ronda con entregas/bloqueos y enlace directo | S | No saturar ni revelar datos privados |
| 12 | Recibo persistente: Guardado / Por confirmar / No guardado | M | Conciliación/idempotencia D4 |

## 7. Lo que está bien

- Mantener set primario: tests con update roto/colgado pasan y usuario confirmó escrituras reales. Resolver concurrencia sin regresar al bug anterior.
- Mantener docId tolerante, rejAsk:null, ids pedido-n, conteo de piezas guardadas y título estable al rehacer.
- Conservar las mejoras de main #107/#108: división de ideas, M.ensenar, alias de agentes, pasos reales y conexión Chrome/Brave con plazo ampliado. No se modificó plugin respecto de main.
- Cerebro recibe datos tardíos y usa 17 campos; flush al salir y aviso de fallo mejoran persistencia.
- Métricas/Ganadores ya leen vivo/metricas; Ganadores respeta null y valida permalink. No rellenar con ceros ni multiplicadores demo.
- Recuperación 3D y liberación de materiales ya existían; pruebas sintéticas pasan. No confundir con minimizar Windows realmente.
- Analizador lee cuatro redes sin inventar métricas; instalación/actualización preservan marca y URL; respaldo exige excluir claves. Esos comandos no se ejecutaron aquí.
- Video: esquemas estrictos, rutas confinadas, YAML validado, subprocess sin shell y trabajos aislados. Compose exige API_KEY y localhost: no hay evidencia de API pública abierta por defecto.
- Dependencias de pruebas fijadas, licencias y SHA-256 conservados. Solo se recuperaron tests de v2, no sus cambios de plataforma/plugin.

## 8. Supuestos y producción

El contexto incorporado por #109 registra además confirmación del usuario de aprendizaje/sin emojis y TikTok conectado; no sustituye una ejecución nueva de Codex. Ronda <20 min y Crudos → Editor siguen pendientes según ese documento. La re-prueba suministrada sobre 1219ef9 confirma aprobar/cambios/rechazar/grabado, tres piezas y restauración 3D. Es evidencia del usuario, no ejecución nueva de Codex. Falta validar en producción: contratos SDK/permisos por cid, snapshots/error real, concurrencia y escritura tardía, OAuth/state/caducidad, extensión/login/captcha, cierre de pestañas en error, cuatro redes, publicación idempotente, permalink, plazos de ronda, reinicio del PC y rendimiento frío/caliente.

collection('clientes') se filtra en cliente: el host debe impedir leer otros clientes. No se verificó esa política ni se declara fuga comprobada. Mocks no certifican resistencia del modelo a inyección. El escaneo cubre solo patrones y archivos listados, no historial Git ni servicios externos.

No se abrieron clientes/, creator-os.env, .venv/ ni respaldos. Checkout disperso aislado, documentos sintéticos y temporales de QA. No se modificó main ni creator-os. Capturas sin fuentes externas: algunos iconos se ven como palabras; no certifican igualdad píxel a píxel con Claude. Navegación qa.go usa eventos reales, pero no prueba cada botón de navegación ni el raycast 3D: la ficha se abre por su callback real.

## 9. Cómo correr las pruebas

Python 3.12, Node compatible con Playwright 1.58.2, requirements.txt, pytest y FFmpeg/FFprobe en PATH. Si faltan dependencias, instalar en entorno QA separado; no tocar .venv del cliente. Instalación npm/Chromium requiere red; ejecución usa localhost/mocks.

Windows PowerShell desde raíz:

```powershell
python -m pytest -q tests -p no:cacheprovider --basetemp=.qa-pytest-final --tb=short
Set-Location tests/e2e
npm.cmd ci
npx.cmd playwright install chromium
node run-audit.cjs integrated-final
node security-scan.cjs
```

Linux desde raíz (documentado; no ejecutado aquí):

```bash
python3 -m pytest -q tests -p no:cacheprovider --basetemp=.qa-pytest-final --tb=short
cd tests/e2e
npm ci
npx playwright install --with-deps chromium
node run-audit.cjs integrated-final
node security-scan.cjs
```

El servidor usa python en 127.0.0.1:8766. En Linux sin alias python, usar entorno QA con ese ejecutable o cambiar webServer.command a python3. No ejecutar dos suites simultáneas en el mismo puerto. Solo motor: `node run-audit.cjs motor motor.spec.js`. Logs/JSON persistentes en evidencia/, capturas en capturas/, trazas en test-results/ (ignorado). Abrir traza: `npx playwright show-trace test-results/<caso>/trace.zip`.

run-audit conserva código no cero si hay fallos. No saltar el recurso demo ausente para declarar la suite verde.
