# Revisión del punto de control 6A (incluye la ronda 5 y los ajustes por comentarios) · Creator OS

Paquete: `creeator_os (3).zip` del 01-12-2026 (handoff_creator_os_pc6a). Escritorio a 1440 px.
Nota: el paquete pc5 nunca llegó al supervisor. Las notas dicen «ronda 5 ya revisada en el pc5», pero no fue así: se revisa aquí.

## Veredicto: **6A APROBADO (estilo) · RONDA 5 INCOMPLETA**

El estilo Screen Movie del 6A está bien aplicado. Pero a la ronda 5 le llegó la **versión vieja** del bloque, sin las decisiones que el dueño del producto tomó después (30-11). Faltan 3 cosas, que se suman a la 6B.

## Lo que está bien

| Qué | Resultado |
|---|---|
| Estilo 6A (marco general, Bandeja, Avisos, Vista previa) | Escenario negro, **solo Inter** (medido en pantalla: Inter + íconos, nada más), botón blanco de radio 20, Aprobar verde, foco blanco, barra del Director de vidrio, logo K&Co como baldosa iluminada, filas silenciosas en «Te preguntan». 0 desbordes a 1440 |
| A6 · estructura de la Bandeja | Pestañas Para aprobar · Te preguntan · En camino con su número; los avisos informativos solo en la campana; el tipo 'decidir' con sus 2 ejemplos; nunca abre en una pestaña vacía; vacíos con los textos aprobados |
| Vista previa | Panel de 880 px, diálogo accesible, Esc y foco de vuelta, reproductor real con `demo.mp4`, carrusel con flechas y «2 de 6», siguiente y anterior, Aprobar con Deshacer, Pedir cambios abre el chat |
| Mezcla de fuentes en las otras 7 pantallas | Esperada (se unifican en la 6B) |

## Lo que falta de la ronda 5 (va junto con la 6B)

1. **Los 3 botones visibles (decisión del 30-11, PLAN-V2):** hoy la tarjeta tiene Aprobar · Pedir cambios · «⋯», y Rechazar está escondido en el «⋯» de la vista previa. Deben quedar **Aprobar · Pedir cambios · Rechazar** visibles, en la tarjeta y en la vista previa. Rechazar va como secundario con texto `#FF8A90` y confirmación de una línea; Archivar y Eliminar se quedan en «⋯».
2. **Métricas:**
   - Falta la burbuja «¿Cuál fue mi mejor video?», que abre el chat del Director con esa pregunta enviada.
   - **Quita el enlace a instagram.com** de las filas: son enlaces de ejemplo que llevarían a publicaciones ajenas. Tocar una fila del top 5 debe abrir **la misma Vista previa** en modo solo mirar, con sus números al lado.
3. **«5B · menos clics» no se hizo** (no hay rastro en el código):
   - contadores que llevan a la pestaña exacta;
   - avisos de la campana con `go` a su lugar;
   - atajos del Director según la pantalla;
   - guía de 3 pasos en la primera visita;
   - Esc en todos los paneles.

   El bloque completo está en `RONDA-5-BANDEJA-UX-CREATOR-OS.md`, sección 4, «5B».

## Ajustes por comentarios (posteriores al 6A)
Se aceptan:
- video de prueba;
- fotogramas en las miniaturas;
- «Descargar video»;
- «Ver guion completo»;
- logos en el filtro del Calendario;
- «Abrir editor»;
- espacios del mini editor.

Dos cuidados:
- **Rendimiento:** hay unos 16 `<video>` solo para miniaturas y 2 con `preload="auto"` (bajan los 2 MB completos al abrir). Pasa los dos `auto` a `metadata`. En la plataforma real, las miniaturas deben ser imágenes, no videos.
- El enlace de Métricas a instagram.com se quita (punto 2).

## Siguiente: ronda 6B + lo que falta de la 5
En una sola pasada, para ahorrar uso:
- la ronda 6B completa en las 7 pantallas (fuente, tokens, portadas lisas, Mi edificio con A7 y recolor);
- los 3 puntos de arriba;
- los dos `preload="auto"` a `metadata`.

Punto de control 6B al terminar.
