# Motor de video 0.3.35 · Estilo propio por cliente

Qué cambió en el motor (`app/`), cómo se usa y cómo se prueba. Contrato: «0.3.35 · Estilo propio por cliente y
carrusel validado» en `CONTRATO-DATOS.md`.

Pruebas (desde la raíz del motor, con ffmpeg y ffprobe en el PATH; videos sintéticos generados en la prueba):

```
python -m pytest -q tests/test_plantilla_archivo.py tests/test_estilo.py tests/test_plantilla_estilo.py
```

Flujo completo:

```
python -m app.cli analizar-estilo --video <carpeta>/CONTENIDO/Referencias/ref.mp4 --salida <carpeta>/estilo/analisis-1
#   el Editor mira <carpeta>/estilo/analisis-1/frames/*.jpg y escribe observaciones.json
python -m app.cli plantilla-desde-estilo --informe <carpeta>/estilo/analisis-1/informe.json \
    --observaciones <carpeta>/estilo/analisis-1/observaciones.json --base demo --salida <carpeta>/estilo/propuesta-1.yaml
python -m app.cli editar --video V --receta R.json --plantilla-archivo <carpeta>/estilo/propuesta-1.yaml --salida P.mp4
```

## E1.1 · `editar --plantilla-archivo <ruta.yaml>`

- Alternativa exclusiva a `--plantilla <nombre>` (una de las dos es obligatoria; las dos juntas = error de argumentos,
  sale con 2).
- La plantilla se valida con el mismo esquema antes de leer el video o la receta. Errores claros (sale con 1):
  `No encontre el archivo de plantilla: …`, `YAML invalido en …`, `La plantilla … no es valida: campo: motivo`.
- El campo `nombre` no tiene que coincidir con el nombre del archivo (la del cliente se llama `plantilla.yaml`).
- Rutas internas (`carpeta_fuentes`, `color.lut`, `audio.musica.carpeta`): siguen siendo relativas y se resuelven
  contra `templates/` del motor (o `TEMPLATES_DIR`), igual que hoy. El esquema no acepta rutas absolutas ni `..`.
- `portada` no usa plantilla: no cambia.
- Código: `load_template_file` y `cargar` en `app/templates/loader.py`; `Renderer.validar/render` aceptan un nombre
  (`str`) o una ruta (`Path`).

## E1.2 · `analizar-estilo --video <ref> --salida <dir>`

Solo lee el video (ffprobe/ffmpeg) y escribe `<dir>/informe.json` y `<dir>/frames/01.jpg … 08.jpg`. Nada se sube.

```json
{
 "version": 1, "video": "ref.mp4",
 "ancho": 1080, "alto": 1920, "proporcion": "9:16", "fps": 30.0, "duracion_s": 42.5,
 "ritmo": {"cortes": 17, "cortes_por_minuto": 24.0, "plano_medio_s": 2.36, "umbral_escena": 0.3,
           "segundos_de_corte": [1.9, 4.2]},
 "audio": {"lufs_integrado": -11.8, "pico_dbtp": -0.9},
 "musica": {"probable": true, "confianza": "alta", "detalle": "pausas a -36 dB (14 dB bajo la voz), planitud 0.01 …"},
 "frames": [{"archivo": "frames/01.jpg", "segundo": 0.5}, {"archivo": "frames/02.jpg", "segundo": 2.0}],
 "avisos": []
}
```

- `ancho`/`alto`: ya girados si el teléfono grabó con rotación. `proporcion`: la más cercana de `9:16`, `4:5`, `1:1`,
  `4:3`, `16:9`.
- `ritmo`: detección de escena de ffmpeg (`select=gt(scene,0.3)` sobre una copia de 320 px). `plano_medio_s` =
  duración ÷ (cortes + 1).
- `audio`: `ebur128` (LUFS integrado y pico real). Sin audio: `null` y un aviso.
- `musica`: se miran el 20 % de ventanas de 50 ms más bajas (las pausas de la voz). Silencio en las pausas = sin
  música (confianza alta). Sonido sostenido y tonal (planitud espectral < 0,15) = música probable; ruido plano
  (> 0,35) = no. Sin pausas claras (todo parejo) o planitud intermedia: confianza `baja`. Solo los primeros 4 minutos.
- `frames`: 8 JPG de hasta 720 px de ancho; 2 en los primeros 3 s (0,5 y 2,0 s) y 6 repartidos hasta el final
  (videos de menos de 4 s: 8 parejos).
- Errores claros (sale con 1): video inexistente, archivo que no es video.

## E1.3 · `plantilla-desde-estilo --informe <json> --observaciones <json> --base demo --salida <yaml>`

Parte de la plantilla base (`templates/<base>.yaml`, por defecto `demo`) y cambia solo lo que viene:

- **Formato**: proporción → `9:16` 1080×1920, `4:5` 1080×1350, `1:1` 1080×1080, `4:3` 1440×1080, `16:9` 1920×1080.
  Al cambiar de lienzo, el tamaño del subtítulo y del gancho se escala con la raíz del área, y los márgenes (y la
  `zona_segura`, si hay) con el alto o el ancho. `fps`: el más cercano de 24, 25, 30, 50, 60 (29,97 → 30).
- **Ritmo** (conservador): si el plano medio es menor de 2,5 s, `cortes.regla_defecto` pasa a la regla con la pausa
  mínima más corta (`v1` en demo). Si no, quedan las pausas de la base. No hay zooms en el motor.
- **Audio**: `objetivo_lufs` = LUFS medido redondeado a 0,5 y acotado a −16…−12. Si la referencia parece tener
  música, sale una línea `cambio:` para que el Editor elija pista (`receta.musica`); la plantilla no elige música.
- **Observaciones** (abajo). Cada dato se prueba contra el esquema: si no es válido o no cabe (por ejemplo, centrado
  dentro de la zona segura), queda el de la base y sale `aviso: <campo> «<valor>» no es valido (…): queda el de la base.`
- La salida lleva una cabecera con los cambios, pasa el esquema (se vuelve a cargar del disco) y se usa con
  `editar --plantilla-archivo`.
- Consola: `Plantilla '<nombre>' desde 'demo': 1080x1350, 30 fps, -12 LUFS, N cambio(s).`, una línea
  `cambio:` por cambio y una `aviso:` por dato descartado.

### Formato de `observaciones.json`

Lo escribe el agente Editor mirando los fotogramas. Todos los campos son opcionales; un campo desconocido se ignora
con un aviso.

```json
{
  "nombre": "estilo-marca",
  "descripcion": "Subtítulos amarillos al centro, gancho arriba",
  "subtitulos": {
    "activo": true,
    "posicion": "centro",
    "altura": 0.2,
    "tamano": "grande",
    "color_texto": "#FFEE00",
    "color_borde": "#000000",
    "mayusculas": true,
    "palabras_por_bloque": 2,
    "resaltado": {"color": "#FF3366"}
  },
  "zoom": true,
  "gancho": {
    "activo": true,
    "palabras_max": 4,
    "duracion_s": 3,
    "color_acento": "#FF3366",
    "tamano": "grande",
    "posicion": "arriba"
  }
}
```

| Campo | Valores | En la plantilla |
|---|---|---|
| `nombre` | texto | `nombre` (minúsculas, números, `-` y `_`; si no sirve, `estilo-propio`) |
| `descripcion` | texto (300 máx.) | `descripcion` |
| `subtitulos.activo` | `true`/`false` | `subtitulos.activo` |
| `subtitulos.posicion` | `abajo`, `centro`, `arriba` | `alineacion` 2, 5, 8 |
| `subtitulos.alineacion` | 1–9 (numeración ASS) | `alineacion` (manda sobre `posicion`) |
| `subtitulos.altura` | 0–0,45 del alto, distancia al borde | `margen_vertical` en px |
| `subtitulos.tamano` | `chico` (0,026), `mediano` (0,034), `grande` (0,045) o fracción del alto 0,015–0,08 | `tamano` en px |
| `subtitulos.color_texto` / `color_borde` | `#RRGGBB` | igual |
| `subtitulos.mayusculas` | `true`/`false` | `mayusculas` (nuevo, opcional) |
| `subtitulos.palabras_por_bloque` | 1–3 | igual |
| `subtitulos.resaltado` | `{color: "#RRGGBB"}` o `null` | el motor aún no resalta palabras en subtítulos: el color pasa a `gancho.color_acento` si el gancho no trae otro (aviso) |
| `zoom` | `true`/`false` | el motor aún no hace zooms: con `true`, aviso y nota en `descripcion` |
| `gancho.activo` | `true`/`false` | `gancho.activo` |
| `gancho.palabras_max` | 3–5 | igual |
| `gancho.duracion_s` | 1–6 | igual |
| `gancho.color_acento` | `#RRGGBB` | igual |
| `gancho.tamano` | `chico` (0,042), `mediano` (0,05), `grande` (0,058) o fracción del alto 0,015–0,08 | `tamano` en px |
| `gancho.posicion` | `arriba`, `centro`, `abajo` | igual |

Sin la sección `gancho` en las observaciones queda el gancho de la base (apagado en `demo` y `kenny`).

### Opción nueva `subtitulos.mayusculas`

Opcional. `true` pone el texto del subtítulo en mayúsculas al escribir el `.ass` (después de `literal_ass`, así que
sigue siendo texto, nunca formato). Sin la opción, el `.ass` es idéntico al de antes.

**Pruebas** (`tests/test_plantilla_archivo.py` 5, `tests/test_estilo.py` 6, `tests/test_plantilla_estilo.py` 8):
carga por ruta sin exigir el nombre; errores de archivo, YAML y esquema; `--plantilla` y `--plantilla-archivo`
excluyentes; `editar` con una plantilla 4:5 fuera del repo da un MP4 de 1080×1350 con las fuentes de `templates/`;
proporción más cercana; fotogramas (2 en los primeros 3 s); vertical sintético con 5 cortes en 12 s (25 por minuto,
plano de 2 s) y sin música; música detectada con un acorde a −28 dB bajo «voz» de ráfagas; video sin audio; errores;
formato/ritmo/audio/observaciones aplicados; datos malos → base + aviso; un dato que no cabe en el esquema; escalado
al cambiar de lienzo; CLI de punta a punta; mayúsculas en el `.ass`.

**Límites:**
- La detección de escena no ve los cortes entre planos muy parecidos (mismo fondo, mismo encuadre) ni distingue un
  corte de un fundido rápido o un flash.
- La música es una estimación: una voz sin pausas o un ruido de sala tonal (aire acondicionado) pueden confundirla.
  Por eso trae `confianza`.
- El motor no hace zooms ni resalta palabras dentro de los subtítulos: esas observaciones quedan como aviso.
- `fps` se lleva al valor común más cercano; una referencia a 29,97 da plantillas a 30.
