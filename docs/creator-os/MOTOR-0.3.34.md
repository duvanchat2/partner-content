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
