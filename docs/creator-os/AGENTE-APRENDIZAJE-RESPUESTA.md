# Agente de aprendizaje · respuesta de la plataforma (02-12-2026)

Responde a `design/creator-os/direccion/AGENTE-APRENDIZAJE-DISCUSION.md` (rama `diseno/creator-os-visual`).
Son **propuestas**: decide Duvan con el equipo. No se cambia código hasta que se apruebe.

Contexto: lo que hay en `main` (`aprender()`, `APR_RE`, `aprendido` con máximo 60 reglas, `aprTxt` con las 30 últimas, tarjeta «Olvidar esto») es un **prototipo**: está probado headless con IA simulada, pero todavía no con un cliente real.

## 1. ¿Entra en la v1?
**Sí.** Es lo que más diferencia a Creator OS («el equipo aprende de ti») y el 80% ya existe. Entra con los puntos 2, 3, 5 y 6, y deja para después el 4 (servidor) y la parte avanzada del 7.

## 2. ¿Aprender de más lugares?
**Sí, con la misma función `aprender(c, texto, origen)`** y un campo `origen` en cada regla:

| Origen | Cuándo |
|---|---|
| `chat` | Mensajes al Director (como hoy) |
| `cambios` | La nota de «Pedir cambios» en la Bandeja |
| `rechazo` | El motivo de «Rechazar» |
| `estudio` | Comentarios por segundo en Estudio de video |
| `nota` | Notas en Por hacer (solo si suenan a preferencia) |

«Pedir cambios» y «Rechazar» son la señal más fuerte. En esos dos casos se salta el filtro (ver punto 3).

## 3. El filtro de palabras se pierde frases
**Híbrido:**
- En **Pedir cambios, Rechazar y Estudio** se pasa **siempre** por la IA rápida. Son pocos mensajes y casi siempre traen una preferencia.
- En el **chat y las notas** se mantiene el filtro, con la lista ampliada: «horrible», «feo», «muy largo», «muy corto», «no va conmigo», «quítale», «no me convence», «demasiado», «no así», «otra vez no», «más…», «menos…».
- Se mide el costo con un contador simple de llamadas por día en el log. Si un cliente lo necesita, se activa el «siempre IA» también en el chat.

## 4. ¿Dónde corre?
- **Fase 1:** se queda en el navegador (`sample`). Las correcciones ocurren con la pestaña abierta, porque el cliente las escribe ahí.
- **Fase 2 (VPS):** pasa al servidor como un paso de la ronda. La ronda revisa lo nuevo (`pedidos`, `bandeja`, comentarios) desde la última pasada y extrae las reglas. Así aprende también de lo que entra por otros canales.

## 5. Límites y contradicciones
- **Mismo número guardado y leído:** máximo **40** reglas, y todas se pasan a los agentes. Así ninguna regla deja de aplicarse sin aviso.
- **Contradicciones:** la IA que extrae recibe la lista completa y responde `{nueva, reemplaza: [índices]}`. Por ejemplo, «usa emojis» reemplaza a «sin emojis».
- **Al llegar a 40:** la IA propone fusionar reglas parecidas. Si no se puede, se avisa en la tarjeta: «Tengo muchas reglas, revisa cuáles olvido». Ninguna se borra sola.

## 6. ¿Confirmación o Deshacer?
**Aviso con «Deshacer» durante 5 s**, con el patrón del marco general: «✨ Aprendí: no usar la palabra partner · Deshacer». No se pregunta antes, porque cortaría la conversación. Además, «Olvidar esto» sigue en la tarjeta para cuando el cliente cambie de idea después.

## 7. ¿Zonas del cerebro?
**Sí, con una etiqueta y sin mover nada.** Cada regla guarda `zona: id | voz | cont | vis | vid`, que la IA elige al extraerla. En el cerebro:
- la zona «Lo que aprendí» sigue mostrando **todas** las reglas;
- además, cada zona (por ejemplo, Video) muestra un pequeño «+3 aprendidas» con sus reglas.

Así el diseño no cambia de estructura: solo se agrega un contador por zona.

## 8. Equipo y respaldo
- **El equipo de KENNY&CO** ve las reglas en la vista de equipo, con el origen y la fecha. Puede **editarlas, fijarlas** («no se reemplaza») **y borrarlas**. Las reglas fijadas por el equipo llevan una marca 📌.
- **El cliente** ve sus reglas y puede olvidarlas, pero no las edita, para que se mantengan cortas y claras.
- **Respaldo:** `aprendido` vive en el documento del cliente, así que ya entra en `/creator-os:respaldo` y en el respaldo diario.
- **Privacidad:** la regla se guarda en tercera persona, sin datos de terceros.

## Forma de cada regla (propuesta)
```json
{ "t": "No usar la palabra partner", "at": "2026-12-02T10:00:00Z", "origen": "cambios", "zona": "voz", "fija": false }
```
Las reglas que ya existen, sin `origen` ni `zona`, se leen como `origen: "chat"` y zona sin asignar.

## Siguiente paso
Si Duvan aprueba, se programa en un PR: puntos 2, 3, 5, 6, 7 y 8 en la plataforma, más el aviso con Deshacer. El diseño refleja el «+N aprendidas» por zona y el aviso con Deshacer en una tanda chica.
