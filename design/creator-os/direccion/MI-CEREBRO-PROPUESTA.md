# Mi cerebro · evaluación UI/UX y propuesta (02-12-2026)

Supervisor de la nube, con la skill MOUSTRO en modo **Operar** (plataforma de uso diario: claridad, estados y rapidez). La dirección Screen Movie y el cerebro low-poly animado (A18) no se discuten. Base:
- la pantalla actual, probada a 1440;
- PLAN-V2: el cerebro es solo visual y no muestra el MD;
- el prototipo del agente de aprendizaje que ya está en `plataforma/creator-os.html`.

**Estado: PROPUESTA.** Los textos nuevos y los cambios de lógica necesitan el visto bueno del dueño antes de ir al ejecutor.

## 1. Qué está bien hoy
- **Se entiende de un vistazo:** «85 % completo», «Aprendió 23 cosas de ti» y 6 zonas con nombre.
- **El panel lateral no tapa el cerebro;** el de Voz se lee muy bien (cómo hablas, una frase tuya y «Nunca dices»).
- **El momento «Aprendí»** (chispa, contador y aviso) es el gesto memorable del módulo.

## 2. Problemas (MOUSTRO §6, piso de calidad)

| # | Problema | Por qué importa |
|---|---|---|
| 1 | La «✕» de cada cosa aprendida borra al instante, sin Deshacer | Acción destructiva sin red. Regla: Deshacer o confirmación |
| 2 | «Y 19 cosas más» no se puede tocar | Callejón sin salida: 19 de 23 cosas no se pueden ver |
| 3 | No hay forma de **enseñarle** algo a mano ni de **corregir** una regla mal entendida | El usuario quiere interactuar, pero hoy solo puede borrar |
| 4 | «Lo que aprendí» es una zona más, al lado de Voz o Video, pero en realidad **alimenta a todas** («Nada de música con letra» es de Video) | El modelo mental se confunde: ¿dónde está lo que le enseñé sobre la música? |
| 5 | «Voz · 2/2», «Video · 3/4»: las fracciones no le dicen nada a un cliente no técnico | Prueba del «niño de 5 años»: no la pasa |
| 6 | El chip «Aprendió 23 cosas de ti» parece un botón, pero no hace nada | Afordancia falsa |
| 7 | Ícono de Identidad = `ads_click` (un cursor que hace clic) | No dice «identidad» |
| 8 | Las zonas no se pueden cambiar desde aquí; para cambiar la voz hay que adivinar que se le pide al Director | Falta el camino hacia el cambio |
| 9 | No hay estados de la pantalla: el agente está apagado, hay un conflicto entre reglas, está cargando | Los cinco estados son obligatorios en Operar |

## 3. Propuesta A · el agente de aprendizaje: **automático, pero con mando**

Principio: **aprende solo, avisa siempre y se deja corregir.** Nada de formularios: todo se hace con frases o con un toque.

1. **Al aprender**, el aviso pasa a ser «✨ Aprendí: nada de música con letra · Deshacer» y dura 5 s (el mismo patrón de aviso con Deshacer del marco general). Así hay consentimiento sin fricción: no se pregunta antes, se puede deshacer después.
2. **El núcleo, no una zona.** «Lo que aprendí» sale del anillo de zonas y pasa a ser el **núcleo del cerebro**: el punto central de la malla low-poly, que late. Las chispas salen de ahí hacia la zona de cada regla («música» → Video). Se lee solo: aprende en el centro y lo reparte.
3. **Cada regla vive en su zona.** Al abrir Video aparece «Lo que me enseñaste» con «Nada de música con letra ✨». El núcleo muestra todas juntas.
4. **El panel del núcleo** («Lo que aprendí de ti»):
   - la lista completa (se acaba «Y 19 cosas más»), con un filtro por zona en píldoras (Todo · Voz · Video · Contenido · Kit · Identidad);
   - cada regla con su **origen** en una línea («Lo dijiste en el chat · hace 2 días», «Al pedir cambios en "Mito…"») y 3 acciones: **Editar** (en el mismo renglón), **Fijar** (no se olvida nunca, aunque pasen 30 reglas) y **Olvidar** (con Deshacer);
   - arriba, un campo para **enseñarle a mano**: «Enséñale algo: "nunca uses…"». Pasa por el mismo agente, que lo convierte en regla y le pone zona.
5. **Configuración mínima** (en «⋯» del panel), solo 2 interruptores:
   - «Aprender solo» (encendido por defecto);
   - «Preguntarme antes de guardar» (apagado por defecto).

   Si «Aprender solo» está apagado, el núcleo se ve gris y quieto, y dice «En pausa».
6. **Conflictos:** si una regla nueva choca con una vieja («usa emojis» frente a «sin emojis»), no se decide en silencio. Llega a **Bandeja › Te preguntan**: «Esto choca con "Sin emojis". ¿Cuál vale?» [La nueva] [La de antes]. Reutiliza un patrón que el cliente ya conoce.
7. **Estados:**
   - vacío: «Todavía no aprendí nada. Cuando me corrijas, lo guardo aquí» (ya existe en la plataforma);
   - en pausa: núcleo gris;
   - cargando: el dibujo SVG de respaldo;
   - error al guardar: «No pude guardarlo · Reintentar».

## 4. Propuesta B · las zonas e íconos

**Idea:** cada zona va donde está en un cerebro de verdad. Se vuelve didáctico y memorable («el kit visual está donde está la vista»), y le da sentido al low-poly.

| Zona | Región del cerebro | Ícono (Material Symbols Rounded) | Qué guarda |
|---|---|---|---|
| **Identidad** | Frente (lóbulo frontal: decidir, quién soy) | `fingerprint` (hoy `ads_click`) | Qué vendes y a quién le hablas |
| **Voz** | Lado, abajo (lóbulo temporal: lenguaje) | `record_voice_over` (se queda) | Cómo hablas y qué nunca dices |
| **Contenido** | Arriba (lóbulo parietal) | `lightbulb` (se queda) | Pilares, formatos y llamados |
| **Kit visual** | Atrás (lóbulo occipital: la vista) | `palette` (se queda) | Colores, letra y logo |
| **Video** | Cerebelo (movimiento y ritmo) | `movie` (se queda) | Cámara, color, subtítulos y música |
| **Lo que aprendí** | **Núcleo central** que late (no es zona) | `auto_awesome` (se queda) | Todo lo que le enseñaste, repartido |

Cambios en las zonas:
- **Estado en palabras en vez de fracciones:** «Completo» (punto verde) o «Falta 1 cosa» (punto ámbar), con la píldora de humo del sistema. El «85 % completo» se queda arriba.
- **«Falta 1 cosa» se puede tocar:** abre la zona en lo que falta y ofrece «Completar con el Director», con el chat ya escrito («Te paso mi logo para el kit visual»). Así se cierra el camino al cambio (problema 8) sin formularios.
- **«Cambiar esto»** en cada panel de zona: abre el chat del Director con «Quiero cambiar mi voz: …». El agente de aprendizaje lo registra. Una sola puerta, como dice PLAN-V2.
- **Las zonas pasan a ser vértices brillantes de la malla low-poly** (A18): ícono de 20 px dentro de un círculo de vidrio de 44 px y la etiqueta siempre visible. Sin los círculos blancos de 64 px de hoy, que pesan y tapan la malla. El vértice seleccionado ilumina su región del cerebro (`select(k)`).
- **El chip «Aprendió 23 cosas de ti»** pasa a ser un botón real que abre el núcleo (problema 6).

## 5. Textos nuevos que necesitan visto bueno
«Deshacer» · «Lo que me enseñaste» · «Lo que aprendí de ti» · «Enséñale algo: "nunca uses…"» · «Editar» · «Fijar» · «Olvidar» · «Lo dijiste en el chat» · «Al pedir cambios en "…"» · «Aprender solo» · «Preguntarme antes de guardar» · «En pausa» · «Esto choca con "…". ¿Cuál vale?» · «La nueva» · «La de antes» · «Completo» · «Falta 1 cosa» · «Completar con el Director» · «Cambiar esto» · «No pude guardarlo · Reintentar».

## 6. Cómo encaja con la plataforma
- Los puntos 2 (origen), 4 (servidor), 5 (límite y Fijar) y 6 (conflictos) de `AGENTE-APRENDIZAJE-DISCUSION.md` son la parte técnica de esta propuesta. El diseño se puede hacer en la demo ya; la plataforma lo conecta cuando responda.
- Orden sugerido de tandas:
  - **A18**: malla low-poly, ya en curso;
  - **A19**: zonas como vértices, estados en palabras, núcleo, chip como botón, Identidad con `fingerprint`;
  - **A20**: panel del núcleo (lista completa, filtro, Editar, Fijar, Olvidar con Deshacer, enseñar a mano, los 2 interruptores);
  - **A21**: conflicto en Te preguntan y Deshacer en el aviso «Aprendí».
