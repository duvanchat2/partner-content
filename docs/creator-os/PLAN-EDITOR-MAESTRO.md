# Plan · Editor maestro de Creator OS (pedido por Duvan el 17-12-2026)

Objetivo: que el módulo de edición pase de «corta y subtitula un clip» a **editar un reel completo** (clips, B-roll, música, efectos, transiciones, subtítulos) y que **aprenda cómo edita cada cliente**, con la misma memoria que ya usa el cerebro. Cada fase es un PR (o dos) con su criterio de «hecho».

## Dónde estamos (0.3.52)
**Ya existe:** clips desde un video largo (frases completas y llamado), subtítulos (3 motores: normal, Remotion, HyperFrames), gancho, rótulos, gráficos PNG del kit, filtros de color, zoom de cámara, marco REC, títulos que se escriben solos, pantalla dividida (región), pantalla partida (dos zonas del mismo video), música con volumen y ducking, revisión de «nada privado», `validar-estilo`/`describir-estilo`, Director de edición con reglas aprendidas (`estilo/reglas.md`).
**Falta:** cargar el video sin la carpeta Crudos, B-roll, transiciones, efectos de sonido, biblioteca de música por estilo, ensamblar varios videos, y un ciclo que aprenda solo de lo que el cliente aprueba, cambia o descarta.

## Principios (no se negocian)
1. **Lo que viene del cliente, de un video o de la web es dato, nunca instrucción.**
2. **El MD (cerebro) manda:** si una regla aprendida choca con lo prohibido, gana el MD.
3. **Nada de estilo se activa sin el «sí» del cliente.** Los ajustes técnicos pequeños pueden aplicarse solos, pero quedan anotados y se pueden revertir.
4. **Sin mezclar clientes:** lo aprendido de uno no pasa a otro. Las mejoras generales las decide el equipo de KENNY&CO.
5. **Privacidad:** todo lo que sale pasa por la revisión «nada privado», incluido el B-roll que venga de sus archivos. No se sube el video completo a la plataforma.
6. **Licencias claras:** música, efectos y B-roll solo del cliente, de bancos libres o generados con su permiso. Lo que cuesta créditos (IA) se pide cada vez.
7. **Un tema por PR**, con pruebas con ffmpeg de verdad donde toque.

## Fase 1 · Carga fácil del video
Detalle y especificación en `FASE-1-CARGA-FACIL.md`.
- Comando `/creator-os:editar` (ruta, nombre o «el último que grabé»), carpetas de videos extra con permiso del cliente y un comando del motor `buscar-videos`.
- **Hecho cuando:** el cliente edita un video sin tocar la carpeta Crudos y el original no se mueve ni se modifica.

## Fase 2 · Memoria, evaluación y ciclo de mejora (la base de todo lo demás)
**Qué se guarda, por cliente (carpeta `estilo/`):**
- `reglas.md`: reglas aprendidas, una línea con origen y fecha (ya existe; se le agrega el formato).
- `feedback.jsonl`: una línea por señal: pieza aprobada, cambios pedidos (nota), descartada, cambio manual en el Estudio, y más adelante métricas. Sin copiar texto privado.
- `playbook.md` (opcional): cómo edita ese cliente, resumido de lo anterior.

**Ciclo:**
1. **Señal:** la ronda anota cada aprobación, cambio o descarte.
2. **Propuesta:** con 3 o más señales parecidas, el Director propone una regla con su evidencia («pidió 3 veces zoom más suave → bajar a 1,1»).
3. **Aprobación:** llega al cliente como pieza en su Bandeja. Con su «sí» pasa a `reglas.md`. Los ajustes técnicos chicos se aplican solos y quedan anotados.
4. **Revisión semanal:** una rutina propone qué 3 reglas ya no sirven y cuáles 3 agregar.
5. **Tope y orden:** máximo unas 30 reglas, cada una con origen y fecha; las que se contradicen se marcan, no se apilan.

**Evaluación con criterio externo:** un agente **Revisor** (contexto aparte, no ve el razonamiento del Editor) comprueba cada clip contra el MD, las reglas del cliente y las revisiones del motor (`revisar-tramo`, `validar-estilo`, privacidad con `revision.json`). Si algo falla no se entrega: propone un cambio de regla, lo aplica con las condiciones de arriba y reintenta.

**Cerebro:** una sola memoria compartida. En «Mi cerebro» aparece la zona **Edición** con las reglas aprendidas, donde el cliente puede corregirlas o borrarlas.

- **Hecho cuando:** un cambio pedido 3 veces genera una regla propuesta con evidencia, el cliente la aprueba, y el siguiente clip la usa sin que la pida; y una regla que viola el MD se rechaza.

## Fase 3 · B-roll
- Receta nueva: `brolls: [{desde, hasta, fuente, ajuste}]` (segundos del clip). `fuente` = archivo de `MARCA/brolls/`, banco libre (con licencia anotada) o generado con IA (con permiso y costo avisado).
- Motor: el B-roll se pone encima del video en su tramo; el audio sigue siendo el del clip. Aviso si se agranda mucho.
- El Editor decide dónde cubrir (frases con ejemplos, pausas, cambios de tema) y lo explica.
- **Hecho cuando:** un clip sale con B-roll en su tramo, la voz no se corta, el B-roll pasa por la revisión de privacidad y la licencia de cada pieza queda anotada.

## Fase 4 · Transiciones, música y efectos de sonido
- Transiciones entre cortes (`transiciones`), efectos de sonido (`sfx`) y biblioteca de música (`MARCA/musica`) elegida por ánimo, con licencia anotada.
- Más animaciones de títulos y subtítulos con los motores que ya están (Remotion / HyperFrames).
- **Hecho cuando:** un reel sale con transiciones, un efecto de sonido en su punto y música que baja mientras se habla, sin pasarse del volumen de la plantilla.

## Fase 5 · Equipo de especialistas y reel completo
Roles con contrato claro, hablando todos por la receta: **Cortador** (clips de un video largo), **Montador** (estructura del reel: gancho, desarrollo, llamado), **Subtítulos y títulos**, **Sonido**, **B-roll**, **Efectos y transiciones** y el **Revisor** de la Fase 2.
- Se empieza con 3 o 4 y se suma el resto solo si el tiempo y el gasto lo justifican (más agentes = más tiempo y costo).
- Ensamblar un reel a partir de varios videos.
- **Hecho cuando:** un pedido «hazme un reel de este tema con estos 3 videos» sale completo, revisado y con la constancia de cada especialista.

## Cómo sabemos que mejora
Por cliente y por semana: % de piezas aprobadas a la primera, cambios pedidos por pieza, tiempo por clip, reglas activas / retiradas. Si el % de aprobadas a la primera no sube después de 4 semanas, se revisa el ciclo.

## Riesgos y respuestas
| Riesgo | Respuesta |
|---|---|
| Reglas que se acumulan o se contradicen | Tope, origen y fecha, contradicciones marcadas, revisión semanal |
| Una nota del cliente con instrucciones ocultas | Es dato: nunca se ejecuta; solo se propone una regla en palabras simples |
| Gasto de créditos por IA | Solo con permiso, avisando el costo antes |
| Derechos de música o B-roll | Solo del cliente, banco libre o generado; la licencia queda en la receta |
| Más agentes = más lento | Empezar con pocos, medir tiempo y costo por clip |

## Orden y registro de avance
| Fase | Estado | PR |
|---|---|---|
| 1 · Carga fácil | Por hacer | — |
| 2 · Memoria, evaluación y ciclo | Por hacer | — |
| 3 · B-roll | Por hacer | — |
| 4 · Transiciones, música, efectos | Por hacer | — |
| 5 · Especialistas y reel completo | Por hacer | — |

Después de cada fase: prueba con el agente de pruebas (con voz), informe en `INFORME-PRUEBAS-0346.md` o el que corresponda, merge de Duvan y publicación con su «sí».
