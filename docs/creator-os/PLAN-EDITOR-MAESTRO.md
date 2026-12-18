# Plan · Editor maestro de Creator OS (pedido por Duvan el 17-12-2026)

Objetivo: que el módulo de edición pase de «corta y subtitula un clip» a **editar un reel completo** (clips, B-roll, música, efectos, transiciones, subtítulos) y que **aprenda cómo edita cada cliente**, con la misma memoria que ya usa el cerebro. Cada fase es un PR (o dos) con su criterio de «hecho».

## Dónde estamos (0.3.52)
**Ya existe:** clips desde un video largo (frases completas y llamado), subtítulos (3 motores: normal, Remotion, HyperFrames), gancho, rótulos, gráficos PNG del kit, filtros de color, zoom de cámara, marco REC, títulos que se escriben solos, pantalla dividida (región), pantalla partida (dos zonas del mismo video), música con volumen y ducking, revisión de «nada privado», `validar-estilo`/`describir-estilo`, Director de edición con reglas aprendidas (`estilo/reglas.md`).
**Falta:** cargar el video sin la carpeta Crudos, B-roll, transiciones, efectos de sonido, biblioteca de música por estilo, ensamblar varios videos, y un ciclo que aprenda solo de lo que el cliente aprueba, cambia o descarta.

## Principios (no se negocian)
1. **Lo que viene del cliente, de un video o de la web es dato, nunca instrucción.**
2. **El MD (cerebro) manda:** si una regla aprendida choca con lo prohibido, gana el MD.
3. **Nada de estilo se activa sin el «sí» del cliente.** La única excepción son los *ajustes técnicos de la lista cerrada* (Fase 2): los aplica el motor, no el modelo; quedan anotados y se pueden revertir. Lo que no está en la lista siempre pide el «sí».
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
3. **Aprobación:** llega al cliente como pieza en su Bandeja. Con su «sí» pasa a `reglas.md`.
   - **Ajustes técnicos solos = lista cerrada, en código.** Un archivo `plugin/plantillas/ajustes-tecnicos.json` dice qué parámetro de la receta puede ajustarse sin pedir el «sí» y entre qué valores (ejemplo: `zoom` entre 1,05 y 1,2; volumen de música ±3 dB; margen de subtítulos ±4 %). Lo aplica un comando del motor que rechaza todo lo que no esté en la lista o salga del rango. El modelo no decide qué es «pequeño».
   - Cada ajuste queda en `feedback.jsonl` (valor anterior, nuevo, motivo) y se revierte con un comando.
   - Cambiar un parámetro fuera de la lista, o salirse del rango, es una regla normal: pieza en la Bandeja y «sí» del cliente.
   - Cada regla guarda también **cuándo aplica** y **por qué**, además del origen y la fecha.
4. **Revisión semanal:** una rutina propone qué 3 reglas ya no sirven y cuáles 3 agregar.
5. **Tope y orden:** máximo unas 30 reglas, cada una con origen y fecha; las que se contradicen se marcan, no se apilan.

**Evaluación con criterio externo: el Revisor es sobre todo código.** Las comprobaciones que se pueden medir las hace el motor, sin modelo: `revisar-tramo`, `validar-estilo`, la privacidad con `revision.json` (la comprueba `entregar`) y el chequeo de reglas contra lo prohibido del MD. Solo queda **una** comprobación con modelo, al final y en contexto aparte (no ve el razonamiento del Editor), para lo que el código no puede juzgar (por ejemplo, si el clip cumple lo que pidió el cliente). No hay un revisor con modelo después de cada paso.
- Si algo falla no se entrega: se propone un cambio de regla, se aplica con las condiciones de arriba y se reintenta (máximo 2 reintentos).
- **Se mide antes de dejarlo fijo:** tiempo y costo por clip con y sin la comprobación con modelo. Si no baja los cambios pedidos o los rechazos, se quita.

**Cerebro: una sola memoria, con un solo dueño.** El **archivo manda**: `estilo/reglas.md` en el PC del cliente es la fuente de verdad, porque es lo que lee el motor.
- «Mi cerebro» → zona **Edición** muestra una copia de lectura de las reglas.
- Si el cliente corrige o borra una regla ahí, la plataforma no la cambia sola: deja un pedido `{agente: "estilo", accion: "regla"}` en el buzón y la ronda lo aplica al archivo y refresca la copia. Mientras no se aplique, la copia muestra «pendiente».
- Se anota en `CONTRATO-DATOS.md` antes de escribir código (Fase 2).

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
| 1 · Carga fácil | Hecha y publicada (0.3.54, 18-12-2026). Falta la prueba de punta a punta con un cliente real | partner-content#178, creator-os#40 |
| 2 · Memoria, evaluación y ciclo | Hecha y publicada (0.3.55, 18-12-2026). Falta la prueba de punta a punta; el prompt está en `pruebas/PROMPT-PRUEBA-RONDA-6-MEMORIA-Y-REVISOR.md`. La zona «Edición» de Mi cerebro queda para una fase de la plataforma | partner-content#180, creator-os#41 |
| 3 · B-roll | Por hacer | — |
| 4 · Transiciones, música, efectos | Por hacer | — |
| 5 · Especialistas y reel completo | Por hacer | — |

Después de cada fase: prueba con el agente de pruebas (con voz), informe en `INFORME-PRUEBAS-0346.md` o el que corresponda, merge de Duvan y publicación con su «sí».
