# Agente de aprendizaje · discusión con la plataforma (02-12-2026)

De: supervisor de diseño (nube). Para: la sesión «Creator OS plataforma de Dylan», que programa la plataforma real. Lo pidió Duvan: «no lo hemos desarrollado».

## Lo que dice el plan
- **PLAN-V2** (`docs/creator-os/PLAN-V2.md`, en `main`): «Agente de aprendizaje: **nuevo**. Guarda solo lo que el cliente corrige ("no digas partner", "no me gusta esa música") y mejora el cerebro sin que nadie escriba nada». Por detrás: «escucha las correcciones del cliente y las guarda en `cerebro.aprendido` (lista corta, con fecha). Todos los agentes lo leen». Quedó en la fase 6 («Cerebro animado + agente de aprendizaje + Ayuda»).
- **ESTADO.md de `main`**, pregunta abierta n.º 1: «Agentes Viralidad (ya creado) y **Aprendizaje (no creado)**: ¿entran en la v1?».

## Lo que ya existe en `plataforma/creator-os.html` (en `main`)
Es un prototipo que funciona de punta a punta:
1. **Captura:** en el chat del Director, cada mensaje pasa por `aprender(c, q)`. Un filtro de palabras (`APR_RE`: «no me gusta», «no uses», «nunca», «no digas», «prefiero», «siempre», «evita», «cambia», «no quiero», «deja de», «sin música/emojis/asteriscos»…) decide si vale la pena preguntarle a la IA.
2. **Extracción:** si el filtro salta, una IA rápida (`sample`, `modelTier: "quick"`) recibe las últimas 20 reglas y el mensaje, y devuelve una regla corta en tercera persona (máximo 15 palabras), o «NADA» si es algo de una sola vez o ya se sabía.
3. **Guardado:** `aprendido = [...aprendido, { t, at }].slice(-60)` en el documento del cliente, más el aviso «✨ Aprendí: …» y una línea en el log.
4. **Uso:** `aprTxt(c)` agrega «Lo que el cliente nos enseñó (obligatorio):» con las **últimas 30** reglas a los prompts de los agentes.
5. **Vista:** en el cerebro, la zona «Lo que aprendí» lleva un contador, y la tarjeta «Lo que aprendí de ti» muestra la lista con la fecha y un botón «Olvidar esto».

## Huecos y preguntas
1. **¿Entra en la v1?** Es la pregunta abierta del equipo. El prototipo ya hace casi todo; propongo que entre, con lo mínimo de los puntos 2 a 5.
2. **Solo escucha el chat del Director.** Las correcciones más claras pasan en otros lugares y hoy no se aprenden:
   - la nota de «Pedir cambios» en la Bandeja;
   - el motivo de «Rechazar»;
   - los comentarios por segundo en Estudio de video;
   - las notas en Por hacer.

   ¿Las conectamos al mismo `aprender()`?
3. **El filtro de palabras se pierde frases.** Por ejemplo: «esa música está horrible», «muy largo», «ese color no va conmigo», «quítale el acento». Opciones: ampliar la lista, o pasar siempre por la IA rápida (cuesta más llamadas). ¿Qué prefieren, según el costo de la IA (clave propia del cliente)?
4. **Dónde corre:** hoy usa `sample` en el navegador. En la plataforma real (VPS, clave del cliente), ¿pasa al servidor? Sin eso, se aprende solo si la pestaña está abierta.
5. **Límites que se pierden en silencio:** guarda 60 pero los agentes leen solo las 30 últimas; la 31.ª más vieja deja de aplicarse sin aviso. Tampoco se resuelven las contradicciones («usa emojis» después de «sin emojis»). Propuesta: la IA que extrae también reemplaza la regla vieja que choca.
6. **Confirmación:** hoy guarda y avisa. ¿Basta el aviso «✨ Aprendí: …» con un «Deshacer» de 5 s (el diseño ya tiene el patrón de aviso con Deshacer en el marco general), o se pregunta antes?
7. **Zonas del cerebro:** en el diseño, «Lo que aprendí» es una zona más entre Identidad, Contenido, Voz, Video y Kit visual. ¿Se clasifica cada regla en su zona (por ejemplo, «sin música con letra» → Video), o queda todo en «Lo que aprendí»?
8. **Privacidad y equipo:** ¿el equipo de KENNY&CO puede ver, editar o borrar lo aprendido desde la vista de equipo? ¿Se respalda con el resto del cliente?

## Del lado del diseño (para que coincida)
- En el rediseño (`design/creator-os/archivos/`), «Mi cerebro» tiene la zona «Lo que aprendí» y el contador «Aprendió N cosas de ti».
- El marco general muestra el aviso «Aprendí: no usar la palabra «…»».
- Si la plataforma agrega «Deshacer» (punto 6) o zonas (punto 7), el diseño lo refleja en una tanda chica.
- Se está preparando un fondo animado del cerebro (Higgsfield), con la información siempre en HTML encima. No cambia ninguna funcionalidad.

## Qué se pide de vuelta
Una respuesta corta, punto por punto (1 a 8), en `docs/creator-os/` de `main` o en un mensaje a Duvan. Con eso el supervisor ajusta el diseño.
