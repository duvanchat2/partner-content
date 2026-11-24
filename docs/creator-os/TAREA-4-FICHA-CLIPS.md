# Tarea 4: ficha Clips, validador de recetas y `POST /recetas/validar`

Estado: **hecha** (ficha, validador, script y pruebas). Falta la prueba de punta a punta en un Proyecto de Claude.

Esta es la especificación que se le dio al taller en la sesión del 20-11-2026. Está copiada sin cambios,
con el contexto y el formato de receta que la Tarea 4 cita ("el formato de receta de arriba").

En el repo hay archivos que solo dicen `PENDIENTE` (`app/api/recetas.py`, `app/render/validar.py`,
`scripts/validar_recetas.py`, `fichas/clips.md`, `fichas/ejemplos/marca-ejemplo.md`, `tests/test_validar.py`).
Se crearon como marcadores y la sesión se cortó antes de rellenarlos; no están en git.

## Contexto

```
CONTEXTO NUEVO (manda sobre todo lo anterior)
- No hay mensualidad. El cliente paga el programa y, al terminar las fases
  (3er mes), se queda con sus agentes ajustados a su marca, sin soporte después.
- Lo que el cliente se lleva va en SU Claude (ideal) o en SU ChatGPT. Tiene que
  servir en los dos.
- El taller (este repo) es una herramienta INTERNA del equipo durante las fases.
  No se le entrega al cliente.
- Prioridad: lo que recibe el cliente.
- Fuera de alcance por ahora: conector MCP, cuentas para clientes, oficina 3D,
  Remotion. Adobe Podcast NO está confirmado: quítalo de cualquier doc o paso.
```

## Formato de receta (de la Tarea 1)

```
Formato de receta, copiado tal cual de la skill clips-valor de Dylan. No lo cambies:
  "C1138": {"nombre": "40 LA SUERTE EN MOVIMIENTO", "cx": 0.5, "reglas": "respiro",
            "keep": [[1.05, 8.42], [11.2, 29.9]], "piezas": [[1.05, 8.42], [11.2, 29.9]],
            "pausa": [[29.9, 0.6]], "musica": "Gravitational Forces.mp3",
            "mus_off": 44, "mus_lufs": -31}
- keep = tramos para subtítulos.
- piezas = cortes.
- cx = centro horizontal del recorte (0.5 es el centro).
- pausa = [fin, segundos] de silencio al final.
- fix = {"mal oído": "correcto"} para corregir errores de Whisper.
- sin_huecos: true cuando hay ruido fuerte.
- musica, mus_off y mus_lufs son opcionales.
```

## Tarea 4

```
TAREA 4: la ficha Clips (archivo fichas/clips.md)
Es lo que se le entrega al cliente: un archivo de texto que va dentro de su Proyecto de Claude
o de su GPT.

Reglas de la ficha:
- No depende de herramientas: solo texto de entrada y texto de salida, así funciona en los dos.
- No lleva nada de Kenny escrito dentro. Lee la marca del MD (documento de marca) del cliente,
  que estará en el mismo proyecto. Las reglas propias de Kenny (4:3, sin tildes en captions,
  sin "comenta partner") viven en SU MD y en SU plantilla, no en la ficha.
- Entrada: la transcripción con tiempos de la Tarea 2.
- Criterio, sacado de la skill de Dylan:
  - un clip es UNA idea completa: gancho, desarrollo y frase de cierre;
  - dura de 15 a 90 s (ideal ≤ 1:30) y termina en la frase de valor;
  - se quitan conteos, "¿ahí la sigo?", frases repetidas (se deja la toma buena) y muletillas largas;
  - no se reusan momentos ya usados;
  - cada clip tiene que caber en un pilar del MD.
- Salida en dos partes:
  A) Para la persona: una tabla con título, de-hasta, idea en una línea, texto en pantalla,
     pilar del MD y por qué funciona. Luego pide "Aprobar" o "Cambiar" por clip.
  B) Para editar:
     - CON taller (durante las fases): un bloque JSON con el formato de receta de arriba,
       una entrada por clip aprobado;
     - SIN taller (después de entregar): pasos para cortar ese clip en una app comercial
       tipo CapCut con la plantilla de marca (tiempos exactos, texto en pantalla y qué quitar).
- Agrega un validador (un script o POST /recetas/validar) que confirme que el JSON que sale de la
  ficha es una receta válida para /render.
- Prueba: pega una transcripción en un Proyecto de Claude con un MD de ejemplo, copia el JSON,
  pásalo por el validador y por /render. Anota qué falló.
```

## Reglas de trabajo

```
REGLAS
- Un commit por tarea, con los tests en verde antes de cada uno.
- No toques el repo de Dylan ni copies sus rutas de Mac.
- No inventes cifras ni datos. Si no lo mediste, di "no medido".
- Separa en tus reportes "lo sé (lo probé)" de "lo supongo".
- Si una decisión de producto no está clara, no la decidas: anótala como pregunta.
```
