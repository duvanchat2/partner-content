# Motor de video 0.3.34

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
