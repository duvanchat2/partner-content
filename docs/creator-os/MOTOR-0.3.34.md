# Motor de video 0.3.34

Qué cambió en el motor (`app/`), cómo se usa y cómo se prueba. Pedido: `PEDIDO-CODEX-0.3.34.md`.

Pruebas (desde la raíz del motor, con ffmpeg y ffprobe en el PATH):

```
python -m pytest -q tests/test_render.py tests/test_cli.py tests/test_templates.py tests/test_cambios.py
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
