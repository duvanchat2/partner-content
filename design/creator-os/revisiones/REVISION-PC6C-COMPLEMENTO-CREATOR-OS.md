# Revisión 6C · Complemento (supervisor en la nube) · Creator OS

Es el mismo paquete que la revisión 6C (`handoff_creator_os_actual`): lo revisé por separado, sin saber que la 6C ya estaba subida. **Vale todo lo de `REVISION-PC6C-CREATOR-OS.md`**. Aquí solo va lo que la 6C no tiene, más una decisión del dueño que cambia una línea de la 6C.

Método: diff de `Component` contra el 6B, medidas en el código y prueba en navegador a 1440 y 1280 (Playwright, con mouse y teclado).

## Decisión del dueño (01-12-2026, en la sesión de la nube)
- **Facebook va en su propia tarjeta.** No se agrupa como «Meta». La línea de la 6C «falta agrupar Instagram y Facebook como Meta» queda descartada.
- **Mañana por defecto:** confirmada (coincide con la 6C).
- Quedan registradas como A8–A11 en `ESTADO.md` §3.

## Lo que se suma a las correcciones de la 6C

**4 · El aviso de entrada tapa el selector de cielo.** Entre los 2,5 y los 7 s, «Se desconectaron los discos, Mauricio» queda encima de los 3 botones Mañana · Tarde · Noche (medido con `elementFromPoint`). En ese rato el clic con mouse no hace nada. Hay que mover el **selector** a la esquina superior izquierda del marco del 3D, que está libre.

**5 · En camino abre otro video.** Toda portada abre Estudio en `v2` («3 hábitos para una sonrisa sana»): al tocar «Caso real: la sonrisa de Ana» se abre otro video. Hay que buscar el video por título («Caso real: la sonrisa de Ana» → `v3`). Si la pieza no tiene video en Estudio (por ejemplo «¿Duele el blanqueamiento?»), se abre la lista «Tus videos».

**6 · MAYÚSCULAS escritas en el texto.** La 6C dice «0 MAYÚSCULAS», pero eso mide solo el `text-transform` de CSS. Hay palabras escritas en mayúsculas en el propio texto, medidas en pantalla:
- Ganadores: «MEDIDAS», «GANADORES», «NO PEGARON», «GANADORES · 6», y la métrica de cada tarjeta «ME GUSTA», «VISTAS» y «REACCIONES».
- Estudio: «VIDEO 02», «LÍNEA DE TIEMPO», «EN VIVO», «EDITANDO».
- Avisos: «QUE HIZO TU EQUIPO» (además le falta la tilde: «Qué»).
- Chat Agente: «LISTA DE TAREAS».
- Calendario: «LUN» … «DOM».

Todas pasan a minúscula inicial, como en Screen Movie. Ninguna tiene tracking positivo; el problema es solo de mayúsculas.

**7 · Etiquetas de estado con el texto de color.** La corrección 6e del 6B quedó bien en el marco general, Ganadores, Estudio (tarjetas) y la Bandeja. Faltan:
- Calendario: «Aprobar», «Publicado» y «Listo».
- Mis redes: «Conectada», «Vuelve a entrar» y «Sin conectar».
- Estudio, en el editor: «Editando».

Todas pasan a la píldora de humo `rgba(255,255,255,.10)` con un punto de 6 px del color del estado y el texto blanco 12/600. En las listas que le pasé al ejecutor en el 6B no estaban Calendario ni Mis redes: el hueco fue mío.

**8 · Menores:**
- Mi cerebro: el «85 %» (44 px) va con `letter-spacing: -0.05em`.
- Métricas, pestaña Instagram: la tarjeta «Seguidores Facebook» dice «−162» en 30 días, y la pestaña Facebook da neto +285 (380 − 95). Cambia el «−162» por «+285».

## Precisión sobre la causa de la corrección 1 de la 6C
En `Mis redes.dc.html`, dentro de `<sc-if value="{{ c.noAccount }}">`, hay un **`</div>` de más** justo después del `<span>` del ícono `person`. Ese cierre saca el `<span>` «Todavía no está conectada» fuera de la condición. Basta con quitarlo.

## Verificado y bien (además de lo que dice la 6C)
- 0 desbordes en las 9 pantallas a 1440 y a 1280, y 0 errores de JavaScript.
- El selector de cielo es un `radiogroup` con `aria-checked` y foco visible; con teclado funciona aunque el aviso esté encima.
- Guía: Siguiente, Saltar, Listo y Esc funcionan; al recargar no vuelve a salir.
- «Reducir movimiento» se mantiene.
- Los 9 clicables sin teclado son los mismos del 6B (fondos de modales que se cierran con Esc).

## Para la plataforma real (nuevo)
- **Fuente de íconos:** Material Symbols se carga con todos los ejes variables y pesa **5,4 MB** desde Google Fonts. Es lo más pesado de la carga real: los «293 KB» de la 6C cuentan solo los archivos locales. En la plataforma: SVG, o pedir solo los íconos que se usan (`&icon_names=`).
- `poster="{{ refV.poster }}"`: el navegador pide la plantilla sin interpolar y da un 404 (inofensivo).
