# Creator OS · Cambios por versión

Cada versión de la plantilla (plataforma, agentes, plugin y motor). La versión vive en
`plugin/.claude-plugin/plugin.json`. A los clientes les llega con `/creator-os:actualizar`.

**Cómo se sube una versión:** 1) los cambios entran a `main` por PR; 2) se sube `version` en `plugin.json`
(0.2.0 → 0.3.0 si hay algo nuevo; 0.2.0 → 0.2.1 si solo es un arreglo); 3) se anota aquí en lenguaje simple;
4) se crea la *release* en GitHub con el mismo número; 5) se actualiza a los clientes y se anota en `docs/creator-os/CLIENTES.md`.


## 0.3.56 · Editar los videos de una carpeta que escribes en el chat, y las preguntas de la oficina en la plataforma

**Si un cliente no cambia nada, sus videos salen igual.**

- **«Aquí está la carpeta con mis videos» ya funciona desde el chat.** Si le escribes al Director la ruta de una carpeta de tu computador, la oficina mira qué videos hay ahí y te pregunta en tu Bandeja › «Te preguntan»: «¿Puedo buscar tus videos en esa carpeta?». Con tu sí, la autoriza, copia el video a tu carpeta Crudos (el original no se toca) y lo edita. Solo mira videos: los guiones, documentos o fotos de esa carpeta no se abren. Si escribes «mis videos», edita el más nuevo y te dice cuáles más hay.
- **Las preguntas de la oficina ya se ven en la plataforma nueva.** Antes, las preguntas que dejaba la oficina (por ejemplo, las reglas propuestas de la 0.3.55) no aparecían en la plataforma nueva, así que no se podían responder. Ahora salen en Bandeja › «Te preguntan», tu respuesta llega a la oficina y una pregunta ya respondida no vuelve a salir.
- **Arreglado un texto engañoso del Editor:** cuando no encontraba un video, decía que podía autorizar otra carpeta, y no podía. Ahora te dice que le escribas la ruta y te pide permiso.

## 0.3.55 · Memoria de edición y Revisor (Fase 2 del Editor maestro)

Segunda fase del plan del Editor maestro. **Si un cliente no cambia nada, sus videos salen igual.**

- **Cada cliente tiene una memoria de cómo edita.** Creator OS anota qué pasó con cada video (aprobado, con cambios, descartado, cambios hechos a mano en el Estudio) y guarda las reglas aprendidas con su origen y fecha. Máximo 30 reglas, sin duplicados, sin correos ni teléfonos, y lo retirado queda anotado.
- **Aprende con tu permiso.** Cuando pides cambios sobre lo mismo 3 veces, te aparece una tarjeta en la Bandeja: «Una regla para tus videos… ¿Sí, aplícala / No?». Nada se aplica sin tu sí, y si dices que no, no vuelve a insistir en ese tema por 30 días. Cada semana se revisan las reglas: propone como máximo 3 y nunca más de 3 abiertas a la vez.
- **Revisor.** Un agente nuevo mira cada clip con ojos nuevos, sin ver cómo lo pensó el Editor, y lo compara con tu MD, tus reglas y las revisiones del motor. Si ve algo privado, el clip no sale (se guarda aparte, no se borra); si ve otro fallo, el Editor lo corrige una vez, y si no se puede te lo dice al principio con «Ojo: …».
- **Comandos nuevos del motor, con pruebas:** `feedback-anotar`, `feedback-resumen`, `reglas-listar`, `reglas-agregar`, `reglas-retirar` y `retirar-clip`.
- **Todavía no:** ver las reglas aprendidas en «Mi cerebro» (se hace en una fase aparte).

## 0.3.54 · Editar sin copiar el video a mano (Fase 1 del Editor maestro)

Primera fase del plan del Editor maestro. **Si un cliente no cambia nada, sus videos salen igual.**

- **Comando nuevo `/creator-os:editar`.** Dices «edita mi último video» (o el nombre, o arrastras el archivo) y Creator OS lo busca en tu computador, lo **copia** a tu carpeta de videos y lo manda a editar. El original no se mueve ni se toca.
- **Carpetas de videos extra, con tu permiso.** Puedes dejar que Creator OS mire, por ejemplo, Descargas o la carpeta de tu cámara. Cada carpeta la autorizas tú; solo mira videos y nunca abre otros archivos. Se ofrece al instalar y al actualizar.
- **El Editor también busca ahí.** Si el video que pides no está en Crudos pero sí en una carpeta autorizada, lo copia y sigue; si hay varios parecidos, te pregunta cuál. Fuera de esas carpetas no busca nada.
- **Comandos nuevos del motor, con pruebas:** `buscar-videos` (solo videos recientes; ignora lo que se está copiando y las carpetas del sistema; no sigue enlaces; un mismo video en dos lugares sale una vez), `autorizar-carpeta` y `traer-video` (avisa si el video pesa 2 GB o más y revisa que haya espacio).

## 0.3.53 · Limpieza antes de la Fase 1 del Editor maestro y detalles de la ronda

Orden interno. **Si un cliente no cambia nada, sus videos salen igual.**

- **La ronda ya no ejecuta Python suelto.** La hora, copiar un archivo, borrar una propuesta de estilo y entregar un clip tienen comando propio del motor (`hora`, `copiar`, `borrar-propuesta`, `entregar`), con pruebas. Las reglas `Bash(python -c:*)` y `Bash(py -c:*)` salen de la plantilla de permisos; `/creator-os:actualizar` propone quitarlas de las instalaciones existentes (solo con el «sí» del cliente).
- **La entrega pasa por código.** `entregar` solo copia a `CONTENIDO/Listos` si `revision.json` está completo (hojas abiertas ≥ hojas con fotogramas, resultado «limpio» o «quite el tramo …»). Antes dependía de que el agente cumpliera la regla.
- **El procedimiento de edición vive solo en `plugin/agents/editor.md`.** Estaba escrito dos veces (Editor y ronda) y se desincronizaba. La ronda conserva lo del Director: lanzar al Editor, subir la vista previa y escribir el resultado.
- **`ronda-oficina/SKILL.md` queda como núcleo corto** (68 KB → 28 KB). Lo que solo hace falta a veces (editor, estilo, redes) está en `ronda-oficina/referencias/` y la ronda lo lee cuando hay ese tipo de trabajo. Una ronda sin trabajo no lo abre.
- Se quitaron las etiquetas de versión («0.3.xx») del texto de las instrucciones; el historial queda aquí.

**Detalles de la primera ronda con el texto nuevo:**

- La ronda ya no dice que no hay trabajo cuando el respaldo diario está vencido: el respaldo cuenta como trabajo y se hace en esa ronda (`<carpeta>/RESPALDOS`, que es del cliente).
- El paso 1 aclara que los documentos sueltos se leen con `get`, uno por documento, en el mismo mensaje.
- La primera ronda cuenta desde cero si faltan `rondas_total`, `rondas_hoy` o `rondas_dia`.
- Corregido el nombre de la sección «Límites de la ronda».

**Importante al actualizar:** `/creator-os:actualizar` quita de los permisos de la ronda las reglas que dejaban correr Python suelto; el cliente ve el cambio y lo aprueba como siempre.

## 0.3.52 · Arreglos de la cuarta ronda de pruebas (Director de edición)

Tres arreglos chicos. **Si un cliente no cambia nada, sus videos salen igual.**

- **La revisión de «nada privado» deja constancia.** El Editor y el Director escriben un archivo `revision.json` con cuántas hojas de fotogramas había y cuántas abrieron, y no suben un clip o una muestra sin él ni con hojas sin abrir. El motor no puede reconocer un documento por sí solo (lo hace el Editor mirando los fotogramas), así que esto hace visible cuando alguien se salta la revisión.
- **«Volver al anterior» explica qué pasa con las reglas.** La plantilla vuelve a la versión elegida, pero las reglas del cliente (`estilo/reglas.md`) no se borran: el Director se las lista en la respuesta y avisa si alguna pide algo que el estilo anterior no tenía, para que él decida cuáles quiere.
- **El aviso de la pantalla partida ya no manda a «centrar» a un panel que ya está en «centrar».**

## 0.3.51 · Arreglos de la tercera ronda de pruebas

Cuatro arreglos chicos del motor y del Editor. **Si un cliente no cambia nada, sus videos salen igual.**

- **El Editor no entrega en silencio un clip que quedó corto.** Si al quitar una pantalla privada el clip queda de menos de 15 segundos, lo devuelve con la duda para el cliente («¿lo entrego así o lo grabas de nuevo sin ella?»), salvo que el cliente haya dicho «edítalo igual» o «es una prueba».
- **`fotogramas` avisa si se mira muy de vez en cuando.** Con más de 5 segundos entre cuadros, un documento que aparezca en medio del video no se ve; el motor ahora lo advierte, y las instrucciones dicen que la revisión de «nada privado» va siempre un cuadro por segundo.
- **`describir-estilo` ya cuenta el marco REC** aunque la receta lo pida vacío (`"marco": {}`); antes decía que el clip no lo tenía.
- **El punto y la palabra REC ya no se encima con el título de arriba.** Pasan solos abajo si el gancho o los rótulos van arriba, y el Editor puede pedirlo (`"etiqueta": "abajo"`) si el video ya trae texto arriba a la izquierda.

## 0.3.50 · El Editor mira todo el video antes de decidir el encuadre

Un arreglo chico que salió de la segunda prueba de la 0.3.46. **Si un cliente no cambia nada, sus videos salen igual.**

- **El Editor ve el video cada 5 segundos, no cada 30.** Para decidir cómo está grabado (pantalla dividida, dos personas, cámara pequeña) miraba un fotograma cada 30 s; en un video corto eso es solo el primer cuadro, y un documento que aparecía a mitad del video no se veía. Ahora mira todas las hojas, cada 5 s. La revisión de «nada privado» del clip final sigue siendo un fotograma por segundo y no cambia.
- **El aviso del zoom explica de dónde sale el número.** Con un video grabado en horizontal, la imagen ya se agranda para llenar el formato vertical; el zoom se suma a eso. Antes decía solo «se agranda 2,1 veces» con un zoom de 1,2 y confundía. Ahora dice cuánto se agranda sin zoom y cuánto con zoom.

## 0.3.49 · El Director de edición ya usa zoom, pantalla partida, marco REC y títulos que se escriben

Un arreglo de instrucciones y dos arreglos chicos del motor (salieron de la prueba de la 0.3.46). **Si un cliente no cambia nada, sus videos salen igual.**

- **El Director de edición dejó de decir que no puede.** La 0.3.46 le dio al motor zoom de cámara, pantalla partida (dos zonas del mismo video), marco REC y títulos que se escriben solos, pero el Director seguía anotándolos como «todavía no lo hace tu Editor». Ahora los hace y los muestra en la muestra de estilo.
- **Si el cliente los quiere en todos sus videos,** los deja como regla de su estilo; se activan solo cuando él aprueba la muestra y el Editor los usa desde entonces sin que los pida otra vez.
- **`fotogramas` ya no falla con `--cada` largo.** Con `--cada 30` en un video más corto que eso daba un error de FFmpeg y no sacaba ningún cuadro; ahora saca el primero. Esa revisión es la que mira que no se vea nada privado en un clip.
- **Los avisos de nitidez dicen la verdad sobre «centrar».** «Centrar» agranda menos que «llenar», pero no deja de agrandar cuando la zona es angosta (por ejemplo, la mitad derecha de un video: 2 veces). Antes la ficha decía «sin agrandar»; ahora lo explica bien y el aviso dice que ya está en «centrar».
- **Sigue anotando como pendiente lo que no existe:** collage de franjas, pantalla partida con otro video o con una imagen, un zoom que sigue a la persona y cortes al ritmo de la música.

## 0.3.48 · Subtítulos animados también con HyperFrames (opcional, licencia libre)

- **Segunda forma de hacer los subtítulos animados: [HyperFrames](https://github.com/heygen-com/hyperframes)**, con licencia Apache 2.0 (sin cobro para ninguna empresa, a diferencia de Remotion, que pide licencia a las empresas de más de 3 personas). Dibuja la misma capa transparente (palabra que se dice resaltada y entrada con rebote) y el motor la pega sobre el clip con FFmpeg; el audio, los cortes, el gancho, los rótulos y los gráficos no cambian.
- **Se ve igual que con Remotion:** se comparó fotograma a fotograma (60 fotogramas) y la diferencia es mínima (PSNR de 35 dB o más en todos). El rebote usa el mismo resorte.
- **Es opcional y no cambia nada por sí solo.** Se activa solo si el estilo del cliente trae `subtitulos.motor: hyperframes` (con `color_resaltado` y `animacion: rebote` si los quiere). Quien ya eligió `motor: remotion` sigue exactamente igual. Sin `motor`, todos los videos salen igual que en la 0.3.46. Si HyperFrames no está instalado o falla, el clip sale con los subtítulos de siempre y la respuesta lo dice.
- **Cada cliente lo instala en su computador** (`/creator-os:instalar` paso 10d o `/creator-os:actualizar`, con su «sí»): Node.js 22.19 o más, `npm install` en `app/hyperframes` y el navegador interno (unos 450 MB en total). No pide cuenta ni iniciar sesión, y la telemetría de HyperFrames va apagada.
- **Velocidad (capa transparente en un computador de pruebas):** 60 s de capa tardan 112 s con HyperFrames y 96 s con Remotion (1,17 veces); en clips cortos la diferencia es mayor por un arranque fijo de unos 6 s.
- Comando nuevo `cli.py hyperframes-estado`. `validar-estilo` y `describir-estilo` entienden `motor: hyperframes`. **En una instalación nueva, `/instalar` pregunta siempre si quiere instalar las herramientas** (Node.js y HyperFrames o Remotion) y las instala en segundo plano con su «sí»; `INSTALAR.md` y el resumen final lo dicen. Probado en un perfil de usuario vacío (sin caché ni navegador previo): `npm install` 45 s, navegador 12 s (126 MB + 289 MB), `hyperframes-estado` pasa de «falta instalar» a «listo» y el clip sale byte por byte igual al de la prueba anterior; con Node 20 el estado dice «Node.js es muy viejo» y el clip sale con los subtítulos de siempre. Quedan sin probar: Mac, un PC nuevo de verdad y sin conexión.

## 0.3.46 · Pantalla dividida, marco REC, zoom y pantalla partida

El motor de edición aprende cinco cosas nuevas. **Si un cliente no cambia nada, sus videos salen igual:** todo es opcional y el Editor solo lo usa si el cliente lo pidió o su estilo lo trae.

- **Videos grabados en pantalla dividida** (el guion o los apuntes en una parte y la persona en otra). El Editor mira cómo está grabado el video y usa solo la zona de la persona, sea arriba, abajo o al lado. Dos ajustes: llenar el cuadro o dejar la zona a lo ancho sobre un fondo borroso, sin agrandarla. Avisa si la imagen queda poco nítida. Si no reconoce el diseño, pregunta al cliente en vez de adivinar.
- **Marco de cámara REC:** esquinas, un punto rojo que parpadea y la palabra REC, siempre dentro de las zonas seguras de Instagram.
- **Títulos que se escriben solos:** el gancho y los rótulos pueden aparecer letra por letra.
- **Zoom de cámara:** la imagen se acerca suave en la frase de énfasis y vuelve. Los subtítulos no se acercan.
- **Pantalla partida:** dos zonas del mismo video, una arriba y otra abajo o una a cada lado. Todavía no admite meter otro video ni una imagen.
- **Lo que no cambia:** la revisión de que no se vea nada privado, la negativa a entregar documentos a la vista y la validación de las zonas de Instagram siguen igual. Los cortes al ritmo de la música siguen sin existir y la descripción del estilo lo dice.

## 0.3.44 · Aviso cuando los subtítulos van al centro

Un arreglo chico que salió de la re-prueba de la 0.3.43. **Si un cliente no cambia nada, sus videos salen igual.**

- **`validar-estilo` avisa cuando los subtítulos van al centro** (alineación 4 a 6). En el centro el motor pone el texto a la mitad de la pantalla e **ignora la altura** (`subtitulos.margen_vertical`): con margen 40 o con 730 el texto queda en el mismo lugar. Antes lo aceptaba sin decir nada. Es un aviso y no un error, porque el centro puede ser lo que se quiere. Para una altura concreta se usa la alineación 2 (abajo) con `margen_vertical` = distancia desde abajo.
- **`plantilla-desde-estilo` avisa cuando recibe una altura con subtítulos al centro.** Antes escribía la pareja «centro + altura 730» en la plantilla y la altura se perdía sin decirlo. Los estilos que ya existen no cambian; el aviso aparece al revisarlos.
- El Director de edición ve el aviso en el resultado de `validar-estilo` y puede proponer la alineación 2 si el cliente quería los subtítulos a una altura concreta.

## 0.3.43 · Subtítulos animados (opcional, con Remotion)

- **Subtítulos con la palabra que se dice resaltada y entrada con rebote**, al estilo TikTok, hechos con [Remotion](https://www.remotion.dev). El motor dibuja una capa transparente y la pega sobre el clip con FFmpeg; el audio, los cortes, el gancho, los rótulos y los gráficos no cambian.
- **Es opcional y no cambia nada por sí solo.** Se activa solo si el estilo del cliente trae `subtitulos.motor: remotion` (con `color_resaltado` y `animacion: rebote` si los quiere). Sin eso, todos los videos salen igual que en la 0.3.42. Si Remotion no está instalado o falla, el clip sale con los subtítulos de siempre y la respuesta lo dice.
- **Cada cliente lo instala en su computador** (`/creator-os:instalar` paso 10d o `/creator-os:actualizar`, con su «sí»): Node.js, `npm install` en `app/remotion` (unos 350 MB, con un navegador interno) y listo. **Licencia:** Remotion es gratis para una persona o un equipo de hasta 3 personas; una empresa más grande necesita su propia licencia de Remotion. KENNY&CO no instala ni paga Remotion por el cliente.
- **Más lento:** un clip de 10 s tarda unos 35 s en vez de 12 s (cada fotograma de la capa se dibuja aparte).
- `validar-estilo` revisa el contraste de la palabra resaltada y avisa si Remotion no está instalado; `describir-estilo` cuenta lo que la muestra tiene de verdad (subtítulos animados, color de la palabra, rebote). El Director de edición los usa solo si `cli.py remotion-estado` dice que está listo.
- Comando nuevo `cli.py remotion-estado`.

## 0.3.42 · Clips sin nada privado, mejor tramo y estilo revisado de verdad

Arreglos que salieron de probar el editor y el Director de edición con un cliente real. **Si un cliente no cambia nada, sus videos salen igual o mejor:** no cambia ninguna plantilla ni ningún estilo.

- **Nada privado en un clip.** Antes de dejar un clip en Listos, el Editor mira sus fotogramas (`cli.py fotogramas`: hojas de 12 imágenes, una por segundo). Si ve un documento, notas, un chat, una pantalla con texto que no es de la marca o datos privados, quita ese tramo; si no se puede sin perder la idea, no entrega y le avisa al cliente (qué tramo y qué tipo de cosa, sin copiar el texto). El clip sale primero a `trabajo/borrador/` y solo pasa a Listos después de la revisión. También se revisan las muestras del Director de edición y los cambios del Estudio. Está escrito en la ficha `clips.md`, en el Editor y en la ronda.
- **Mejor tramo.** El clip empieza al inicio de una frase y termina al final de una, sin saltos de imagen entre tramos, y trae completo el llamado («Comenta [PALABRA]») si el guion o el MD lo tienen; si el video no tiene llamado, el reporte lo dice. Comando nuevo `cli.py revisar-tramo` (frases completas, palabras sin partir y llamado) que el Editor corre antes de editar.
- **Un pedido, una sola ronda.** Un pedido en `curso` con `tomado` de hace menos de 45 minutos no se vuelve a tomar (antes eran 30 y solo se miraba para retomarlo). Si el `batch` que lo toma choca, se vuelve a leer y se salta. Campo nuevo `tomado_por`; documentado en `CONTRATO-DATOS.md`.
- **Lista de Crudos siempre al día.** Antes la ronda sin trabajo no la actualizaba. Ahora, en cada ronda, se vuelve a leer la carpeta y se reemplaza la lista (nombres nuevos, borrados y renombrados), con la hora de revisión. `cli.py crudos --guardar` compara con la vuelta anterior y dice qué cambió.
- **Revisión del estilo que sí avisa.** `validar-estilo` marca como error: texto, rótulo, gancho o logo dentro de la zona de la interfaz de Instagram (arriba, abajo y la columna derecha), contraste bajo entre el color del texto y el fondo (por ejemplo «Cabello» en azul sobre un fondo oscuro) y letra por debajo del tamaño mínimo. Con `--receta` revisa también la posición de los gráficos (logo arriba a la derecha). El Director de edición corrige la posición o el color antes de mostrar la muestra.
- **Instalación con la carpeta correcta.** `instalar` y `actualizar` comprueban (`cli.py revisar-tarea`) que la tarea programada de la ronda apunte a `clientes/<cid>` del cliente que se instala; si apunta a otro, lo dicen y proponen corregirlo con el «sí» del equipo.
- **Notas para el equipo.** Cuando un agente dice «lo anoto para el equipo», la nota queda siempre en `vivo/actividad` y en la lista nueva `vivo/pedidos_equipo`.
- **Reporte honesto de la muestra.** El texto que acompaña una muestra sale de la plantilla y la receta que se usaron (`cli.py describir-estilo`), no de lo que se pidió; lo que falta se dice como «Esta muestra todavía no tiene…».

## 0.3.41 · Editor por capas: bloques nuevos y Director de edición

- **Bloques nuevos del Editor** (sirven para cualquier marca, con sus colores y su kit; cada cliente los enciende en su estilo):
  - **Rótulos por tramo:** texto pequeño fijo en un tramo, por ejemplo la hora y el paso debajo, un precio o el nombre de un producto.
  - **Gráficos de la marca:** PNG del kit (logo, sello, estrella) encima del video en un momento clave, con fundido.
  - **Filtros por tramo:** blanco y negro, cálido o frío.
  - **Entrada suave de los subtítulos.**
- **Director de edición** (agente nuevo, `estilo`): convierte lo que pide el cliente («que se vea como este video», un prompt largo, «más rápido y con mis colores») en una versión nueva de su estilo.
  - Trabaja por capas: nunca toca el motor ni las plantillas base, solo usa bloques que existen y lo que no se puede lo anota para el equipo.
  - Valida cada versión con `cli.py validar-estilo` (legibilidad, zona segura de Instagram, volumen, archivos), deja una muestra y la activa solo con el «sí» del cliente.
  - Guarda el historial de versiones y las correcciones del cliente en `estilo/reglas.md`, que el Editor lee en cada edición.
- **Estudio:** la línea «Tu estilo» muestra el nombre y la versión, con el botón «Volver al anterior».
- El agente nuevo se agrega a un cliente al actualizar solo si el equipo dice que sí (paso 7 de actualizar).
- **Pendiente para la etapa 2:** montaje al ritmo de la música, pantalla partida y zoom suave.

## 0.3.40 · El editor completo con tus videos reales

- **Editor de video (el de la maqueta aprobada), ahora con videos reales:** versiones (ver la anterior y qué se aplicó), etapas del Editor, herramientas en pestañas (Comentar aquí, Recortar, Quitar parte, Subtítulos, Música, Duración), línea de tiempo con pistas de Video, Audio y Texto, notas clavadas en el segundo y panel «Cambios pedidos» con «Pedir N cambios» y «Aprobar y programar».
- **Música y Duración** son cambios propios: la música la aplica el motor; la duración la convierte el Editor en recortes (deja gancho, idea y cierre).
- **La oficina guarda en cada video** sus pistas (tramos del corte, subtítulos con tiempos, música, etapas) y sus versiones. `cli.py editar --pistas`.
- **«Quedarme aquí»** después de enviar un video: vista de espera que avisa «¡Listo! · Revisarlo ahora» sin cambiar la pantalla de golpe. Cada video abierto tiene su link (`#video-<id>`).
- **«Abrir mi carpeta»** (Windows): la instalación registra `creatoros://crudos`; si no abre, copia la ruta. La ruta y la lista de Crudos se escriben al instalar y actualizar, sin esperar la ronda.
- **El Editor siempre entrega un clip** si el video tiene voz: si no hay una idea completa, deja el mejor tramo y lo explica. «Edítalo igual» o «es una prueba» mandan.
- **Bandeja:** botón «Nuevo carrusel con idea validada» (estaba aprobado y no se había construido). Hace el mismo pedido que el chip del chat.

## 0.3.39 · Los videos van por la carpeta Crudos

- **Estudio:** se quitó «Subir video corto». Un video de 13 MB se subía pero la oficina no podía bajarlo; la carpeta acepta cualquier tamaño.
- **Elegir entre varios videos:** en cada ronda la oficina revisa `CONTENIDO/Crudos` y deja la lista (nombre, fecha, duración, peso y estado: Nuevo, En edición, Editado). En «Abrir editor» se toca el video que se quiere; «Uno que acabo de poner» sirve para el que todavía no aparece. El botón rápido toma el más nuevo sin editar.
- **Llegar a la carpeta:** «Copiar la ruta» en el Estudio y acceso directo «Crudos de Creator OS» en el Escritorio (lo ofrecen la instalación y la actualización, con el «sí» del cliente). Desde el celular, con la app de OneDrive o Google Drive.
- **Chat:** el clip 📎 sube de verdad imágenes, audio, PDF y videos cortos (hasta 5 MB, provisional). Si el video pesa más, responde al momento: «Ponlo en tu carpeta Crudos y dime el nombre: lo busco y lo edito». Si el video elegido ya está en Crudos, se lo pasa al Editor sin subirlo.
- **Director y Editor:** «edita grabacion-12-dic» o «el que se llama caso real» busca el video en Crudos sin importar mayúsculas, tildes ni extensión. Si hay varios parecidos, pregunta cuál.
- **Motor:** `cli.py crudos --carpeta <Crudos>` lista los videos en JSON, el más nuevo primero.

## 0.3.38 · Métricas de Instagram y Facebook desde Meta Business Suite

- El Analizador lee Instagram y Facebook en **Meta Business Suite** (Estadísticas, últimos 28 días): visualizaciones, alcance, seguidores, seguimientos y bajas, el gráfico diario de seguidores y, por publicación, visualizaciones, alcance, me gusta, comentarios, compartidos, guardados y seguimientos. Si Business Suite no abre, usa el perfil como respaldo y lo dice.
- `/creator-os:conectar` guarda la página de estadísticas de Business Suite de cada red (`insights_url`) y avisa si Instagram no está vinculado a la página.
- Métricas muestra «Leído desde Meta Business Suite». Se quitó el mensaje «Instagram por navegador solo deja ver tus seguidores».

## 0.3.37 · Estudio: estados claros y ocultar videos

- Cada tarjeta de «Tus videos» muestra su estado con ícono propio: en cola (reloj que late), editando (animación), con error (rojo) y «sin video nuevo» (cuando el video ya estaba editado). Si el video tiene vista previa, la tarjeta la muestra.
- Filtros corregidos: los errores van en su pestaña «Con error» (aparece solo si hay) y los pedidos sin video nuevo ya no cuentan como «En proceso».
- Una ✕ en cada tarjeta y «Quitar de la lista» en errores y repetidos, con «Deshacer». Solo se oculta en ese navegador; la oficina no se toca.
- Se quitó la tarjeta de ejemplo de «Tus videos». La guía «Cómo funciona, paso a paso» y «Probar el editor con un ejemplo» siguen abajo.

## 0.3.36 · Estudio de video rediseñado

**Estudio de video (plataforma)**
- Dos cajas: **«Editar mi último video de Crudos»** (rápido: el Editor lo hace solo con tu estilo) y **«Abrir editor»** (con más control: eliges el video de Crudos o subes uno corto, el estilo y tus indicaciones).
- Línea **«Tu estilo»** con «Cambiar» (copiar el estilo de un video de `CONTENIDO/Referencias`) y «Ver la muestra» cuando hay una por aprobar.
- **«Tus videos»**: una tarjeta por video con su origen, su estado (Esperando, Editando, Por aprobar, Aprobado), barra de pasos, filtros y la lista de versiones. Cada versión tiene su **«Abrir editor»**.
- **Editor a pantalla completa** para cada video: vista previa, Aprobar, Pedir cambios con texto, atajos (cortes, música, duración) y el editor a mano de la 0.3.34 (recortar, quitar, notas en el segundo, subtítulos). Si sales con cambios sin enviar, pregunta antes.
- **«Cómo funciona, paso a paso»**: 6 tarjetas con ejemplos y un **video de ejemplo** para practicar con el editor completo (pistas de Video, Audio y Texto), con guía de 6 pasos. Nada de lo que se hace en el ejemplo se envía.
- Si el último video de Crudos ya se editó, «Editar mi último video» avisa antes de pedirlo otra vez.

**Motor y oficina**
- `M.editarCrudo(opts)` y `M.subirVideo(file, onStored, opts)` llevan las indicaciones del cliente como datos (`<datos_cliente>`); `M.copiarEstilo()` pide copiar el estilo desde `CONTENIDO/Referencias`; los pedidos exponen `origen_video`.
- La ronda respeta las indicaciones del cliente y explica en la respuesta por qué un clip salió mucho más corto que el crudo.

**Pruebas:** e2e `estudio-036.spec.js` (6 casos) y las del Estudio adaptadas al editor a pantalla completa.

## 0.3.35 · Estilo propio por cliente y carrusel validado

**Estilo de edición propio**
- El cliente deja un video de referencia en `CONTENIDO/Referencias` y pide «copia este estilo».
- El motor lo analiza (`analizar-estilo`: formato, ritmo de cortes, volumen, música y 8 fotogramas). El Editor mira los fotogramas y describe los subtítulos.
- `plantilla-desde-estilo` crea la plantilla del cliente (`estilo/propuesta-<n>.yaml`) y el Editor hace un video de muestra.
- La muestra llega a la Bandeja como «Estilo • Por aprobar». Al aprobarla pasa a `estilo/plantilla.yaml` y todos los videos siguientes la usan (`editar --plantilla-archivo`).
- **Texto del gancho** (opcional por plantilla): palabras grandes en los primeros segundos con una palabra en color de acento; los subtítulos empiezan después. Opción `subtitulos.mayusculas`.
- Sin estilo aprobado, todo sigue con la plantilla de siempre. `demo` y `kenny` dan el mismo resultado.

**Carrusel con idea validada**
- Receta nueva del Director (`referentes → carruseles → disenador → calidad`) y chip de arranque «Carrusel con idea validada».
- El referenciador busca en Instagram un carrusel del nicho con muchos guardados o compartidos y devuelve su estructura, el enlace y las métricas. Carruseles lo adapta a la voz y los pilares de la marca, sin copiar texto ni imágenes.
- La tarjeta muestra «Inspirado en un carrusel validado» con las métricas y «Ver original». Solo se aceptan enlaces https de redes conocidas.

**Pruebas:** motor con 28 nuevas (`test_plantilla_archivo`, `test_estilo`, `test_plantilla_estilo`, `test_gancho`); e2e con `estilo.spec.js` y `carrusel-validado.spec.js`.

## 0.3.34 · Editor manual real, Editor con acabado pro, Calendario y más

**Plataforma**
- **Estudio de video · editor manual real:** línea de tiempo del clip, notas en el segundo exacto, recortar inicio y fin, quitar un tramo y corregir una palabra de los subtítulos. Todo viaja como cambios precisos al Editor (`M.pedirCambiosVideo`), que entrega una versión nueva para aprobar.
- **Por hacer · «Ya lo grabé»:** arranca sola la edición del video más reciente de `CONTENIDO/Crudos`.
- **Calendario:** mover una publicación arrastrándola (semana y mes) o con «Cambiar fecha» (teclado y móvil). Lo publicado no se mueve.
- **Sin cupo de Claude:** la franja de la oficina dice «Sin cupo» y el chat explica que se llegó al límite de uso, sin perder el pedido.
- La tarjeta de Video muestra la portada del Reel mientras carga.

**Motor de video** (ideas adaptadas de `ai-video-editor`, MIT; detalle en `docs/creator-os/MOTOR-0.3.34.md`)
- `editar --cambios`: aplica recortar, quitar y corregir subtítulo sobre el clip entregado. `--guardar-receta` permite una segunda ronda de cambios.
- **Revisiones del corte:** repara microcortes del micrófono cuando es seguro, no se come el final de las palabras (20 ms) y avisa de saltos de imagen bruscos. Activo en las plantillas `demo` y `kenny`.
- **Música con ducking** (baja 8 dB bajo la voz) y control final del pico real (< −1 dBTP), con nueva medición.
- **Subtítulos de 1 a 3 palabras y zona segura** (opcionales por plantilla; sin activarlos, el resultado no cambia).
- `portada`: portada 1080×1920 del Reel y vista de cuadrícula 360×480, con aviso si algo queda fuera del recorte.

**Ronda y agentes**
- La ronda guarda la receta de cada pieza del Editor, aplica los pedidos de cambios manuales y sube la portada.

Incluye la 0.3.33 (videos largos desde Crudos).

## 0.3.33 · Videos largos sin subir nada

- Estudio de video: botón **«Editar mi último video de Crudos»**. Manda el pedido al Editor sin subir el video (sin límite de peso ni duración: el original se queda en el PC).
- Si eliges un video de más de 20 MB (el máximo del almacén de claude.ai), la plataforma dice cuánto pesa y explica el camino de la carpeta, sin error seco.
- Ronda: ignora archivos a medio copiar (`.part`, `.crdownload`, `.tmp`) y avisa claro si la carpeta está vacía o el video está incompleto.
- Pruebas: `estudio-final.spec.js` (T2 actualizado, T9 nuevo) y `estudio-134.spec.js`.

## 0.3.32 · Acciones también cuando el equipo entrega ideas en el chat

- Arreglo: si la cadena termina con contenido en el chat pero sin piezas en la Bandeja (por ejemplo, el agente Ideas: «Idea 1… Idea 5»), ahora salen las acciones rápidas (Enviar a Bandeja, Aprobar → Por hacer, Pedir cambios, Más sugerencias, Regenerar). Antes no salía ningún chip.
- «Enviar a Bandeja» y «Aprobar → Por hacer» guardan **una pieza por idea** cuando la respuesta trae varias numeradas. No guardan avisos como «Falta: …».
- Pruebas: nuevo caso en `acciones.spec.js`.

## 0.3.31 · Redes que sí leen, notificaciones, tarjetas por formato y acciones del Director

**A · Arreglo de redes**
- Los subagentes `analizador`, `referenciador` y `community` ahora tienen las herramientas del navegador de la app y de la extensión. Antes no las tenían: la lectura de métricas fallaba con «no hay navegador» y la red se quedaba en «Leyendo tus números…».
- La ronda lee las métricas ella misma si el subagente responde «SIN NAVEGADOR». Los avisos de red sin sesión mandan a `/creator-os:conectar <red>`.
- `/creator-os:conectar` hace la primera lectura de números en el momento. También sirve para una red conectada que se quedó sin números.
- Mis redes: si una red conectada no tiene números tras un intento, lo dice y ofrece «Copiar comando».

**B · Notificaciones en Bandeja**
- La campana lleva a Bandeja › Notificaciones (nueva pestaña). Hay acciones según el aviso: «Copiar comando» (versión nueva, conectar), «Aprobar cuenta» + «Revisar» (cuenta por confirmar), «Reintentar» (números sin leer) y eliminar.
- «Marcar todas como leídas» y «Limpiar todo» (con deshacer). Lo leído y lo eliminado se recuerda por cliente; la campana queda en 0.
- Sonido opcional (interruptor «Con sonido»): campanilla corta generada en la página, solo para avisos que llegan en vivo.

**C · Tarjetas de Bandeja por formato**
- Guion (también historias y estáticas): bloques Gancho / Cuerpo / Cierre, duración estimada y palabras.
- Video: vista previa con ▶, duración y proporción.
- Carrusel: láminas con puntos, «Lámina n/N» y miniaturas.
- Filtros Todo · Guion · Video · Carrusel con contadores. La ronda guarda `duracion_s` y `proporcion` de los videos del Editor.

**D · Acciones rápidas del Director**
- Cuando el Director responde con contenido en el chat: Enviar a Bandeja, Aprobar → Por hacer, Pedir cambios, Más sugerencias y Regenerar (una fila, máximo 5).
- «Pedir cambios» y «Regenerar» llevan la propuesta como contexto.
- El chat muestra **negritas** y viñetas sin asteriscos.

**Pruebas:** `notificaciones.spec.js` (5), `tarjetas.spec.js` (4), `acciones.spec.js` (6) y 2 nuevas en `conectar-redes.spec.js`.

## 0.3.30 · Sugerencias para continuar

- Bajo la última respuesta del Director aparecen 2 o 3 chips con el siguiente paso, según lo que acaba de pasar: ideas entregadas («Desarrollar la idea 1», «Dame 3 ideas más disruptivas»), un guion («Dame 2 opciones de gancho», «Hacerlo un 30% más breve»), carrusel, historia, diseño, cambios de Calidad o rechazo, y análisis («Convertir esto en 3 ideas»). Siempre uno para avanzar («Ver en mi Bandeja») y otro para ajustar.
- Cuando el Director responde él mismo, propone sus propias sugerencias (si no trae, unas de arranque).
- El chip muestra una etiqueta corta en el chat y le manda al Director la instrucción completa con la pieza o el resultado (el Director no recuerda mensajes anteriores). De ese texto no se aprenden reglas.
- Se bloquean mientras el Director responde y desaparecen al escribir otro mensaje.
- Pruebas: `tests/e2e/sugerencias.spec.js` (5).

## 0.3.29 · Dictado más claro

- El micrófono queda junto a la varita (orden: estilo, varita, micrófono, enviar).
- Estados del micrófono: reposo, dictando (rojo con pulso y «Detener dictado»), procesando (spinner mientras abre el micrófono o termina de escribir), bloqueado (sin permiso: se ve atenuado con un tooltip que explica cómo activarlo) y no disponible (navegador sin dictado: tooltip con la alternativa).
- Dictar después de escribir a mano ya no pega las palabras («listo Cambia el tono»).
- Pruebas: `director-ux.spec.js` cubre los estados nuevos.

## 0.3.28 · El Director: voz, varita, estilo y recorrido nuevo

- Recorrido de bienvenida de 6 pasos para clientes reales (oficina, hablar con el Director, varita, estilo de respuesta, secciones, Ayuda y Claude Code), cada uno con una tarjeta de ejemplo, puntos de avance y botón Atrás. Flota sobre la escena (no la aplasta). Quien ya vio la guía de 4 pasos ve la nueva una vez (`co-guia-v3`). Ayuda: «Ver el recorrido otra vez».
- Micrófono en el chat del Director con el dictado de Claude (permiso `dictation`): lo que dices llega como texto al cuadro, sin enviarlo. Si el navegador no lo permite, no aparece; si el cliente no da permiso, se avisa y se escribe.
- Estilo de respuesta (botón de ajustes en la barra): Breve o Detallado, tono Cercano, Creativo o Técnico, y formato Párrafos o Por puntos. Se guarda en el navegador y el Director lo recibe en cada pedido; con el estilo por defecto nada cambia.
- Varita «Mejorar mi instrucción»: reescribe el borrador como una instrucción clara antes de enviarla; tocarla otra vez lo deshace. Aparece desde 3 palabras.
- Versión instalada visible bajo «Más» y en Ayuda.
- `instalar.md` y `actualizar.md` publican con `dictation` (opcional, como `desktop`).
- Pruebas: `tests/e2e/director-ux.spec.js` (9); guía de 6 pasos en `claude-136-138.spec.js`.

## 0.3.27 · Aviso de actualización y «Recargar»

- La campana muestra «Hay una versión nueva de Creator OS (x.y.z)» con el comando `/creator-os:actualizar` cuando la ronda la detecta (`vivo/resumen.actualizacion` distinto de `plantilla_version`). Antes la ronda lo guardaba pero la plataforma no lo mostraba.
- Si la plataforma está abierta mientras se actualiza (cambia `plantilla_version`), aparece «Tu plataforma se actualizó» con el botón «Recargar».
- Ayuda: dos preguntas frecuentes nuevas (cómo actualizar y si la app del escritorio se actualiza sola).
- `/creator-os:actualizar` y el paso 10b de `/creator-os:instalar` dicen que, tras actualizar, basta cerrar y abrir la plataforma (o Ctrl+R).
- Arreglo: la actividad de la oficina y el aviso de versión podían perderse si los datos llegaban antes que la campana.
- Mis redes: al tocar Conectar ya no manda a la extensión de Chrome; dice que lo más rápido es `/creator-os:conectar` (se abre en el navegador de Claude) y que si no, la ronda la revisa.
- Pruebas: `tests/e2e/actualizacion.spec.js` (6).

## 0.3.26 · Conectar redes sin esperar

- Nuevo `/creator-os:conectar`: abre cada red en el navegador de la app de Claude, el cliente entra él mismo y confirma su cuenta (`confirmada: true`). Sus números llegan en la próxima ronda.
- `/creator-os:instalar` paso 10c: conecta las redes durante la instalación. Paso 11: la explicación de los comandos es obligatoria, uno por línea con qué hace y cuándo usarlo.
- Mis redes (cliente real): al tocar Conectar, la tarjeta dice que la oficina la abre en la próxima ronda (máximo N min, según `ronda.intervalo_min`) y ofrece «Copiar comando» con `/creator-os:conectar`. La demo no cambia.
- Pruebas: `tests/e2e/conectar-redes.spec.js`.

## 0.3.25 · Tu plataforma como aplicación

- `/creator-os:instalar` (paso 10b): pregunta si el cliente quiere la plataforma como aplicación. Con sí, crea un acceso con el icono de KENNY&CO que la abre en su propia ventana (modo aplicación de Chrome, Brave o Edge): `instalador/crear-app.ps1` (Windows: Escritorio y menú Inicio) e `instalador/crear-app-mac.sh` (Mac: Aplicaciones). Si sale «Página no encontrada», el cliente entra con la cuenta de Claude de su oficina.
- Icono en `instalador/icono/` (.ico y .png).

## 0.3.24 · La ronda explica qué espera y qué no

- `/creator-os:instalar` (paso 10 y resumen final): aclara que las ideas y los guiones se hacen al momento en la plataforma; solo videos, publicaciones y métricas esperan la ronda, y `/creator-os:ronda` evita esperar. Lo mismo en `/creator-os:frecuencia`.

## 0.3.23 · 09-12-2026
- **Instalación sin terminal:** Claude te pregunta una sola vez en el chat cómo quieres transcribir tus videos y el instalador sigue solo; ya no te pide escribir nada en una ventana de terminal. Si eliges AssemblyAI, solo ves su página y la ventana para pegar tu clave.

## 0.3.22 · 09-12-2026
- **Métricas con tus fechas reales:** la gráfica y las tarjetas muestran tus últimos 30 días, y donde aún no hay un dato ves «—» o «Aún no tengo…», nunca un 0 que no es real.
- **Icono de KENNY&CO en la app instalada:** la «K» con el triángulo, que se reconoce incluso en tamaño pequeño (si tu cuenta de Claude permite el icono propio).
- **Estudio de video más accesible:** los avisos de subida y de error se leen bien con lector de pantalla.

## 0.3.21 · 09-12-2026
- **Instalar y actualizar no se traban por el icono:** si tu cuenta de Claude no permite el icono propio de la app, la plataforma se publica igual, sin él.

## 0.3.20 · 07-12-2026
- **Primer día más claro:** al instalar, tu plataforma te dice «Tu oficina se está preparando» en vez de mostrar un aviso de error, te muestra tus primeros pasos (conectar tus redes, pedir tus primeras ideas, aprobar tu primera pieza) y la guía ya no se tapa con el chat.
- **La ronda, explicada y a tu medida:** al instalar te explicamos qué es la ronda (la revisión automática de tu oficina) y eliges cada cuánto corre: cada 30 minutos es lo recomendado; más seguido responde más rápido pero gasta más de tu uso de Claude. Puedes cambiarlo cuando quieras con `/creator-os:frecuencia`.
- **Sabes si tu oficina está trabajando:** arriba en tu plataforma ves si está Activa, si falta una ronda o si está Inactiva, cuándo fue la última ronda y cuántas lleva.
- **Nada de ejemplos en tu plataforma:** ya no ves videos ni láminas de la demo; ves tus propios clips o tu guion.
- **Mensajes fáciles de leer:** tu Director escribe corto, con espacios y viñetas.
- **Sin inventos sobre tus redes:** si una red no está conectada, tu Director te lo dice y te explica cómo conectarla, en vez de decir que la revisó.
- **Instalación sin pasos técnicos:** ya no tienes que tocar archivos de configuración; te pedimos solo lo que te toca hacer a ti.

## 0.3.19 · 07-12-2026
- **Estudio de video por video:** cada video que subes tiene su propio bloque con su estado, sus pasos y su vista previa; ya no ves pasos viejos como si fueran de ahora.

## 0.3.18 · 07-12-2026
- **Tu oficina lee tus redes con el navegador de la app de Claude:** ya no hace falta la extensión de Chrome si no la tienes; tú inicias sesión en tus redes y la oficina solo lee.
- **El instalador pone lo que falta:** si a tu computador le falta Git, Python o ffmpeg, el instalador los instala; y si eliges AssemblyAI, te explica cómo crear tu clave y te abre una ventana para pegarla (nunca en el chat).

## 0.3.17 · 07-12-2026
- **Estudio de video real:** subes tu video (hasta 20 MB), llega solo al Editor y ahí ves sus pasos, la vista previa y puedes aprobar o pedir cambios.
- **Métricas y Ganadores honestos:** dicen de dónde salen los datos y de hace cuánto son; si no hay datos, lo explican.
- **Aviso de oficina sin señal:** si tu oficina lleva más de 3 horas sin dar señal, Inicio te avisa y te dice qué revisar.
- **Sin videos repetidos:** el motor puede reconocer un video que ya procesó.

## 0.3.16 · 05-12-2026
- **Windows más estable:** la ronda encuentra el motor de video aunque la ruta tenga espacios o barras distintas.
- **Lo ya programado no se repite:** la ronda no vuelve a trabajar en lo que ya está en tu calendario.

## 0.3.15 · 05-12-2026
- **Un guion aprobado sin video va a «Por hacer»,** esperando que lo grabes, en vez de ir al calendario.
- **Clips con nombre fijo,** fáciles de encontrar en tu carpeta.

## 0.3.14 · 05-12-2026
- **Cortes más limpios:** el editor no vuelve a la muletilla que ya quitó.
- **Aviso de video en baja resolución,** para que sepas que se verá menos nítido.

## 0.3.13 · 05-12-2026
- **Lo que apruebas siempre se programa,** y los clips salen sin muletillas.

## 0.3.12 · 05-12-2026
- **La oficina no se queda esperando permisos** y hace tu respaldo diario sin excusas.

## 0.3.11 · 05-12-2026
- **La ronda retoma lo que quedó a medias** y no te pide permisos de más.

## 0.3.10 · 04-12-2026
- **Arreglos de la prueba 9:** piezas con su número, puedes pedirle algo a un agente por su nombre, y mejoras en Calidad, el PM y el Gerente de redes.

## 0.3.9 · 04-12-2026
- **Ronda más rápida cuando no hay trabajo** y piezas que no repiten su título.

## 0.3.8 · 04-12-2026
- **Cada agente cuenta lo que hizo él,** y las ideas llegan sin «IDEA 1» al inicio.

## 0.3.7 · 04-12-2026
- **Tus redes al conectarlas:** la oficina lee tus números apenas conectas una red y te pregunta si es tu cuenta; TikTok y YouTube ya muestran tus seguidores.

## 0.3.6 · 04-12-2026
- **Publicar por el navegador (con tu permiso):** mientras llega la conexión oficial, tu oficina publica lo que apruebes a la hora del Calendario, usando tu sesión abierta. Máximo 2 por red al día. Si no puede subir el archivo, la deja lista y solo tocas Publicar.

## 0.3.5 · 04-12-2026
- **La oficina trabaja sola:** al instalar o actualizar se aprueban una sola vez los permisos de la ronda (lista cerrada), y las rondas ya no piden aprobación.

## 0.3.4 · 04-12-2026
- **Tu equipo muestra lo que hizo:** las fichas y «Ver su trabajo» muestran los pasos reales de cada agente, sin trabajo inventado.
- **Bandeja:** aprobar, pedir cambios y rechazar se guardan; varias ideas quedan en piezas separadas.
- **Mi cerebro:** lo que le enseñas se guarda.
- **Redes por el navegador:** la oficina conecta TikTok, YouTube, Instagram y Facebook leyendo tu sesión (solo lectura).
- **Oficina más estable:** rondas con tope de tiempo y sin borrar tu actividad.

## 0.3.3 · 28-11-2026
- **El Director arma las cadenas solo:** le escribes a él y decide qué agentes trabajan y en qué orden; al final te resume en 2–3 frases.
- **Cerebro animado:** toca cada parte para ver lo que sabe tu equipo de tu marca.
- **Agente de aprendizaje:** cuando corriges algo («no uses…», «prefiero…»), lo aprende y todo el equipo lo tiene en cuenta.

## 0.3.2 · 27-11-2026
- **📎 Adjuntar archivos** en el chat (video, imagen, PDF, texto; hasta 20 MB). Un video llega al Editor por la oficina.
- **Modo de aprobación** como en Claude: Pedir aprobación, Aprobar ediciones o Aprobar por mí.
- **Aviso de actualización** que revisa el repo público cada 6 horas.

## 0.3.1 · 27-11-2026
- **Chat con @menciones:** en un grupo, `@guion` hace que responda solo ese agente; `@todos` o sin @ responde todo el grupo.
- **Menú /** para llamar a un agente o a una plantilla, y **Enter para enviar** (Shift+Enter, salto de línea).
- **Mi equipo:** archivar, recuperar y borrar conversaciones; quitar grupos.
- **Campana:** avisa cuando hay una actualización.
- **Instalación en una sola sesión** con Claude Code desde el repo público, y **Claude de soporte** en la carpeta `CreatorOS`.

## 0.3.0 · 27-11-2026
**Nuevo en la plataforma**
- **Mi oficina**: oficina pixel-art con cubículos por piso, personajes animados según su estado y vista **3D** que se gira (isométrica, desde arriba, de frente). Tocar un agente abre su chat.
- **Mi equipo**: lista estilo bandeja con lo que hace cada agente, sus pasos en vivo y **chats de grupo** por cadena y por plantilla activa.
- **Cadenas de agentes**: se arman tocando agentes (hasta 6), con una **instrucción por agente**, se terminan con clic derecho, doble clic, botón o Esc, y se ven animadas (el trabajo viaja de un agente a otro).
- **Plantillas de cadena**: ver en el mapa, usar, activar/desactivar y borrar.
- **Programar** cadenas y rutinas con selectores (cada hora, diario, entre semana, semanal, mensual, único, personalizado).
- **Pantalla del agente**: la última captura de lo que está navegando. **Ícono de herramienta** en uso sobre cada agente.
- **Campana de notificaciones** y avisos cuando un agente te necesita.
- Pendientes en tablero o lista, Entregables y Sesiones completos para el cliente, estado de la oficina en Rutinas.
- Aviso y botón «Dar permiso» si la app no confirma un guardado.

**Nuevo en la instalación**
- Instalador de doble clic: `instalador/Instalar Creator OS.bat` (Windows) y `.command` (Mac/Linux); elige transcribir en el computador o con AssemblyAI (`creator-os.env`).
- `/creator-os:respaldo`: respaldar y restaurar los datos del cliente.
- Documentos: `MANUAL-PARTNERS.md` y `PRUEBAS-RONDA.md`.

**Arreglos**
- La instalación limpia transcribe (versión de `av` fijada).

**Por probar con ronda real** (ver `PRUEBAS-RONDA.md`): cadenas con instrucciones, cadenas programadas, pantalla del agente, respaldo e instalador de Windows.

## 0.2.0 · 25-11-2026 (primera versión para clientes)
**Nuevo**
- Plataforma con la marca de cada cliente: un solo cliente, colores y agentes desde su base de datos.
- **Taller de video**: pedir videos editados y aprobarlos o pedir cambios con la vista previa.
- **Antes de empezar**: muestra si están listos el MD, el plugin, el paquete de edición y la oficina.
- **Recorrido guiado** de 8 pasos, con botón para saltarlo.
- **Rutinas** configurables desde la plataforma.
- 17 agentes conectados al MD del cliente (Director creativo, Project manager, Calidad, Estratega, Referenciador, Viralidad, Analizador, Actualizaciones, Banco de ideas, Guionista, Historias, Editor, Carruseles, Diseñador, Gerente de redes, Community y Director), más el Guía.
- Agentes de oficina con Chrome: Referenciador, Analizador y Community (sin probar todavía con Instagram real).
- Motor de edición local (Mac y Windows): transcribir, cortar, subtitular y vista previa.
- Plugin con `/creator-os:instalar`, `/creator-os:ronda` y `/creator-os:actualizar`.
- `marca.json` se arma solo desde el MD (`scripts/marca_desde_md.py`).

**Arreglos**
- La plataforma ya no se cae al leer los agentes de la base de datos (los entrega de solo lectura).

## 0.1.0 · 23-11-2026
- Esqueleto del plugin e inventario de agentes (uso interno).
