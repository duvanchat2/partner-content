# Motor de video 0.3.34

Qué cambió en el motor (`app/`), cómo se usa y cómo se prueba. Pedido: `PEDIDO-CODEX-0.3.34.md`.

Pruebas (desde la raíz del motor, con ffmpeg y ffprobe en el PATH):

```
python -m pytest -q tests/test_render.py tests/test_cli.py tests/test_templates.py tests/test_cambios.py \
    tests/test_subtitulos.py
```

## M1 · Cambios manuales (`editar --cambios`)

```
python -m app.cli editar --video V --receta R.json --plantilla demo --salida OUT_v2.mp4 \
    [--transcripcion T.json] --cambios C.json [--guardar-receta R_v2.json]
```

- `C.json`: la lista de cambios del contrato («0.3.34 · Contratos nuevos» en `CONTRATO-DATOS.md`) o el pedido
  completo (`{..., "cambios": [...]}`). Tiempos en segundos **del clip entregado**.
  - `recortar {desde, hasta}`: deja solo ese tramo. Varios `recortar` se juntan.
  - `quitar {desde, hasta}`: saca ese tramo. Puede cruzar uniones y pausas.
  - `subtitulo {en, de, a}`: en el bloque de subtítulo que se ve en el segundo `en` (con ±0,75 s de margen
    por si el clic no es exacto), la palabra `de` pasa a ser `a`. Conserva la puntuación de la original. `de` puede
    tener varias palabras seguidas; `a` vacío borra la palabra. Solo cambia esa aparición (queda como `wfix`).
  - `nota`: el motor no la aplica; la interpreta el agente Editor. Se cuenta en la línea «Cambios aplicados».
  - Campos extra se ignoran; un `tipo` desconocido o un campo mal puesto es un error antes de renderizar.
- Cómo funciona: el motor vuelve a calcular las piezas del clip entregado (misma receta, plantilla y palabras),
  pasa los tiempos del clip a tiempos del original recorriendo piezas y pausas (`app/render/cambios.py`), arma las
  piezas nuevas y renderiza. La receta que sale lleva `piezas` fijas (sin `keep`), pausas y `wfix`.
- `--guardar-receta R_v2.json`: guarda esa receta. **Para una segunda ronda de cambios sobre la versión nueva hay
  que usar `R_v2.json`** como `--receta` (sus tiempos son los de la versión 2).
- Errores claros, sin traza (sale con 1): tramo o segundo fuera del clip («el tramo 25–40 s queda fuera del clip,
  que dura 30 s»), cambios que no dejan nada (< 0,5 s), palabra que no está en el subtítulo («no encontré «perro» en
  el subtítulo del segundo 0,5 (dice: «…»)»), `--cambios` con varias recetas sin `--clave`.
- Salida nueva en consola: `Cambios aplicados: 1 quitar, 1 nota (…)` y `Receta aplicada en …`.

**Pruebas** (`tests/test_cambios.py`, 17): lectura y errores de formato; quitar 2 s de 30 s deja 28 s (unidad y
CLI con video sintético de 31 s); quitar que cruza una unión; recortar; recortar+quitar juntos; pausas que se
mueven con su pieza y que la receta guardada reproduce; tiempo fuera del clip; subtítulo que cambia solo esa palabra
(la misma palabra en otro bloque queda igual) y conserva la puntuación.

**Límites:**
- Las piezas del clip entregado se recalculan: si entre la entrega y el cambio se actualiza el motor y cambia la
  forma de cortar, los tiempos pueden correrse unas centésimas. Con la receta guardada (`piezas` fijas) no pasa.
- Un pedazo de menos de 0,06 s que quede entre dos cambios se descarta.
- Con `fps` en la receta (29,97) el video reparte cuadros enteros: los tiempos pueden moverse un cuadro.
- `subtitulo` busca la palabra en el bloque de `en` y en los vecinos dentro de ±0,75 s; no corrige palabras sin
  subtítulo (plantilla con subtítulos apagados = error).

## M4 · Subtítulos de 1 a 3 palabras y zona segura

Dos opciones nuevas en `subtitulos:` de la plantilla (`templates/*.yaml`, validadas en `app/templates/schema.py`).
Son **opcionales**: si no están, el resultado es exactamente el de antes (`demo` y `kenny` no las ponen; la prueba
compara sus subtítulos y el `.ass` contra la huella de 0.3.33). `demo.yaml` las trae comentadas como ejemplo.

```yaml
subtitulos:
  palabras_por_bloque: 3      # 1 a 3; manda sobre max_caracteres_bloque. 4 o más = error de plantilla
  zona_segura:                # px del lienzo donde el subtítulo no entra
    arriba: 700               # la cara
    abajo: 380                # botones y texto de Reels/TikTok
    izquierda: 60
    derecha: 60
```

- `palabras_por_bloque`: cada pantalla lleva como mucho ese número de palabras («90%» cuenta como una). Se sigue
  cortando en el fin de frase, en las comas y en los `saltos`. Cuando un bloque se llena y termina en artículo o
  preposición («de», «la», «con»…), esas palabras pasan al bloque siguiente; si aun así un bloque se pasa, se
  parte en bloques parejos.
- `zona_segura`: el estilo del `.ass` toma `MarginL = max(margen_lateral, izquierda)`, `MarginR = max(margen_lateral,
  derecha)` y, abajo (alineación 1-3), `MarginV` entre `abajo` y `alto − arriba − una línea` (arriba, 7-9, al revés).
  Así el `margen_v` de una receta tampoco puede subir el subtítulo hasta la cara.
- Validación de la plantilla (error claro al cargarla): la zona debe dejar ancho libre y lugar para una línea
  (`tamano × 1,2`), y `margen_vertical` no puede meter el subtítulo en la zona opuesta; el centrado (4-6) debe quedar
  fuera de las dos zonas. Campos extra o negativos, error.
- Aviso nuevo (solo con `zona_segura`): `aviso: N subtitulo(s) pueden salirse de la zona segura por los lados (…)`
  cuando un bloque se estima más ancho que el espacio libre (letras × `tamano` × 0,55).

**Pruebas** (`tests/test_subtitulos.py`, 14): `demo` y `kenny` iguales que antes (textos y huella del `.ass`);
con 1, 2 y 3 palabras ningún bloque pasa del máximo, no se pierde ni se repite ninguna palabra y con 3 ninguno
termina en artículo; colgantes seguidos; la plantilla acepta las opciones y rechaza 4 palabras; cinco zonas
imposibles rechazadas; márgenes movidos y acotados (también con `margen_v` de la receta y alineación arriba);
aviso de bloque ancho.

**Límites:**
- El ancho del texto es una estimación (no mide la fuente): el aviso puede fallar por unas letras.
- Con 1 o 2 palabras pueden quedar bloques de una sola palabra («con», «en») cuando hay preposiciones seguidas.
- Los `fix` de la receta (expresiones regulares sobre el texto) se aplican después de partir: si un `fix` agrega
  palabras, ese bloque puede pasarse.
- La zona segura no detecta la cara: los márgenes se ponen en la plantilla.

Ideas adaptadas (no copiadas) del repositorio público `duvanchat2/ai-video-editor` (MIT, autor original
Liam Johnston). Cada archivo adaptado lleva el aviso MIT en su cabecera.

Pruebas:

```
python -m pytest -q tests/test_render.py tests/test_cli.py tests/test_templates.py tests/test_revision.py
```

Todas usan audio y video sintéticos generados con numpy y ffmpeg dentro de la prueba.

## M2 · Revisiones del corte

Código: `app/render/revision.py` (adaptado de `find_dropouts.py`, `repair_dropout.py` y `join_jumps.py`).
Se llama desde `app/render/service.py` solo si la plantilla trae el bloque `revision`.

```yaml
revision:
  microcortes: true          # busca caídas de 20-50 ms del micrófono dentro del clip
  reparar_microcortes: true  # y las repara si es seguro
  fin_palabra_min_s: 0.02    # cada tramo termina al menos 20 ms después de la última palabra (0 = apagado)
  saltos_imagen: true        # mide la imagen a cada lado de cada unión
  salto_umbral: 3.0          # brusco = 3 veces o más el movimiento normal entre cuadros
```

`demo.yaml` y `kenny.yaml` ya lo traen. Sin el bloque, el render es igual que en 0.3.33.

- **Microcortes del micrófono.** Envolvente de pico cada 1 ms. Un microcorte es una caída brusca (8 dB o
  más), una bajada perfectamente lisa (el ajuste en línea recta sobre 15 ms deja menos de 0,8 dB) y una
  vuelta brusca, con un largo de 20 a 50 ms. Solo se mira el audio de los tramos del clip.
  - `editar` imprime `aviso: microcorte del micrófono en el segundo X del clip (N ms): reparado.`, o «no
    se pudo reparar sin riesgo, escúchalo antes de publicar».
  - Reparación: se quita el relleno, se unen las dos mitades reales con un fundido de 3 ms y se repone el
    tiempo repitiendo tono de sala de la pausa anterior (hasta 1,5 s antes). El largo no cambia, así que la
    sincronía después del microcorte queda igual.
  - Es segura solo si ese tono está al menos 15 dB por debajo de la voz de alrededor. Si no, solo avisa.
  - El audio reparado va a un WAV del trabajo, y la pasada de audio lo lee en lugar del audio del bruto.
  - Con voz `mejorada` no se revisa, porque el audio del bruto no se usa.
- **No comerse el final de las palabras.** Tras el corte automático (`keep`), cada tramo termina al menos
  `fin_palabra_min_s` después del fin, según la transcripción, de la última palabra que empieza dentro de
  él. No se alarga más allá del tramo siguiente ni dentro de una palabra que no es del tramo (una
  muletilla quitada). Tampoco se tocan los cortes fijados a mano (`tope`) ni las `piezas` a mano.
- **Saltos de imagen.** En cada unión real (el tramo siguiente no empieza donde terminó el anterior) se leen
  0,3 s del bruto a cada lado, con el mismo recorte que el render, en gris a 64×64.
  - salto = diferencia media en la unión ÷ mediana de la diferencia entre cuadros seguidos (mínimo 1).
  - Con `salto_umbral` veces o más, y una diferencia de al menos 4 niveles de gris, se avisa:
    `aviso: salto de imagen brusco en el segundo X del clip (N veces el movimiento normal): revisa esa unión.`
  - Se mide en el bruto y no en el MP4, así los subtítulos no cuentan como salto.
- Una revisión que falla (ffprobe raro, etc.) solo queda en el registro: nunca detiene la edición.

Pruebas (`tests/test_revision.py`):
- Detecta un microcorte de 30 ms insertado y no inventa ninguno en audio limpio.
- La reparación lo quita sin cambiar el largo, y sin tono de sala cerca no se repara.
- Detecta el microcorte en un MP4 con AAC; con `editar` se avisa en el segundo 1,1 y el MP4 final ya no lo
  tiene. Una plantilla sin `revision` no avisa nada.
- Ninguna palabra queda cortada: sin la revisión, un tramo con la regla `v1` termina antes del fin de la
  palabra; con ella, a 20 ms o más.
- Un salto entre dos escenas distintas da unas 26 veces y se avisa. Una unión dentro de la misma escena da
  unas 1,8 veces y no se avisa.

Límites:
- El detector reconoce el relleno típico de los receptores inalámbricos (caída lisa). Un corte a silencio
  digital puro (por debajo de −75 dB) no se marca.
- Para reparar se carga en memoria el audio entre el primer y el último tramo. Si son más de 20 minutos,
  solo se avisa.
- El salto mide la imagen entera del recorte: no sabe dónde está la cara.

## M3 · Música con ducking y control de pico real

Código: `app/render/mezcla.py` (adaptado de `mix_music.py`). Opciones nuevas en `audio` de la plantilla, las
dos opcionales:

```yaml
audio:
  objetivo_lufs: -15     # ya existía: volumen integrado final (para Reels, -14)
  ducking_db: 8          # cuánto baja la música mientras se habla (0 o vacío = sin ducking)
  pico_real_max: -1.0    # techo de pico real, en dBTP, medido en el MP4 final (vacío = sin control final)
```

`demo.yaml` y `kenny.yaml` traen `ducking_db: 8` y `pico_real_max: -1.0`. El volumen objetivo sigue
en −15.

- **Ducking por palabras.** Con los tiempos de las palabras, ya pasados a tiempos del clip, se arman las
  zonas de voz. Dos zonas a menos de 0,6 s se unen, para que la música no suba y baje entre palabras.
  - La música baja exactamente `ducking_db` dentro de cada zona: empieza a bajar 0,15 s antes de la voz
    y vuelve en 0,4 s después.
  - Es un `volume=...:eval=frame` en la cadena de la música del filtro de audio. Solo actúa si la receta
    trae `musica`.
- **Control final.** Después de codificar el MP4 se mide el audio del archivo final (`ebur128`): volumen
  integrado y pico real.
  - Si el pico real no queda bajo `pico_real_max`, o el volumen se aleja más de 0,5 LU del objetivo, se
    corrige: ganancia, y luego un limitador a 4× de frecuencia, que en la práctica limita el pico real.
  - El audio se vuelve a codificar sin tocar el video (`-c:v copy`) y se mide otra vez, hasta 4 intentos.
  - Si aun así no cumple: `aviso: el pico real quedó en X dBTP (máximo −1): revisa el audio antes de publicar.`
  - Los LUFS y dBTP que imprime `editar` son los del MP4 final.

Pruebas (`tests/test_mezcla.py`):
- La envolvente baja −10 dB bajo la voz, vuelve a 0 dB en las pausas y sube en rampa.
- Sin ducking, el filtro de audio queda idéntico al de antes.
- De punta a punta, con `objetivo_lufs: -14`, `ducking_db: 10` y una música de 1 kHz casi a 0 dBFS, el MP4
  mide **−14,0 LUFS** y un pico de **−5,5 dBTP**.
- En esa prueba, la música queda **10,0 dB** más baja bajo la voz que en la pausa.
- Un MP4 a −6,2 LUFS y +0,7 dBTP se corrige en una pasada a −13,5 LUFS y −7,1 dBTP.

Límites:
- El ducking sigue a la transcripción: si una palabra no está transcrita, la música no baja ahí.
- El limitador sobremuestreado aproxima el medidor de pico real. Por eso se mide de nuevo y se avisa si no
  cumple.

## M5 · Portada del Reel

Código: `app/render/portada.py` (adaptado de `make_cover.py`, sin Pillow: solo ffmpeg y numpy).

```
python -m app.cli portada --video CLIP.mp4 --salida PORTADA.jpg [--grid GRID.jpg] [--transcripcion T.json]
```

- **Ventana.** Con `--transcripcion` (el JSON con `words`, en tiempos del clip entregado) se busca mientras
  el gancho está en pantalla: desde 0,2 s después de la primera palabra hasta 0,3 s después de la última
  que empieza antes de 3 s. Sin transcripción, se buscan los primeros 3 s.
- **Elección.** Dentro de la ventana se miran 10 fotogramas por segundo, ya encuadrados en 9:16. Se saltan
  los casi negros y se elige el más nítido (varianza del laplaciano) en la zona que también se ve en la
  cuadrícula.
- **Salida.** `--salida` es un JPG de 1080×1920 con el fotograma tal cual: no se dibuja nada encima. Un
  video que no es 9:16 se encuadra al centro.
- **Cuadrícula.** `--grid` es el recorte 3:4 de Instagram (centro 1080×1440, y de 240 a 1680) en 360×480.
  Por defecto se guarda como `<salida>_grid.jpg`.
- **Aviso.** Si la franja de arriba o de abajo que recorta la cuadrícula tiene más detalle que el centro,
  y a la vez un mínimo de detalle (texto o una cara), sale
  `aviso: hay algo importante (texto o cara) en la franja de abajo que la cuadrícula del perfil recorta…`.
- **Errores claros, sin traza (sale con 1):** video inexistente o primeros 3 s casi negros.

Pruebas (`tests/test_portada.py`):
- Con un video sintético 9:16 escribe la portada de 1080×1920 y la cuadrícula de 360×480; un video
  horizontal también.
- Elige el tramo nítido cuando el primero está desenfocado.
- Con transcripción elige un segundo entre 2,2 y 2,9 cuando la primera palabra empieza en 2,0 s.
- Avisa cuando hay detalle en los 200 px de abajo, y no avisa con detalle solo al centro ni con un fondo
  cargado parejo.

Límites:
- No hay detector de caras (no se agregan dependencias pesadas): «con la cara» se aproxima con la nitidez
  de la zona central.
- El aviso de recorte es una heurística de detalle: un fondo con mucho detalle solo arriba o abajo
  también avisa.
