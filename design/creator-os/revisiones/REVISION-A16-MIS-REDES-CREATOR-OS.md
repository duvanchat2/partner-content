# Revisión A16 · Mis redes, lo que faltaba de P1 · Creator OS

Entrega del ejecutor (sesión «Creator OS · Ejecutor de diseño»): commit `3fa08e3` en `diseno/creator-os-ejecutor`, montado sobre `b9fce4a`. Cambia solo `archivos/Mis redes.dc.html`, `NOTAS-DISENO.md` y `ESTADO.md`. El archivo publicado en claude.ai es idéntico al de la rama (sha256 `e0f2f043…`).

## Veredicto: **APROBADO**

| Qué | Resultado |
|---|---|
| Lógica | Solo lo autorizado en A16: `rec` y `conf` en el estado; `reconnect`, `askOff`, `cancelOff`, `doOff` y `focusSel`; Esc; el paso de error y los frames `vacio` y `error`. Sin `window.open`; `support.js` sin tocar |
| Línea «qué hace tu equipo» | ✅ Textos exactos: «Publicamos y medimos» (×2), «En pausa hasta que vuelvas a entrar» y «Conéctala y empezamos a publicar». La de YouTube aparece al conectarlo |
| Reconectar con un toque | ✅ Con Enter: el botón queda deshabilitado, dice «Reconectando…» y gira; a los 1,2 s pasa a Conectada con «Actualizado ahora mismo», y el foco va a su «Desconectar». Con «reducir movimiento» el giro se corta (regla global de 120 ms) |
| Desconectar con confirmación | ✅ «¿Desconectar TikTok? Dejamos de publicar y medir.» dentro de la tarjeta. El foco va a Cancelar; Esc la cierra y devuelve el foco a «Desconectar» |
| Vacío | ✅ Al desconectar las 4 sale el panel «Todavía no conectas ninguna red · Conecta una y tu equipo empieza a trabajar» |
| Sistema | 0 monoespaciada, 0 peso 800, 0 `transition: all`, y los 10 botones con `style-focus-visible` |
| Desbordes y errores | 0 a 1440 y 1280 (y con «reducir movimiento»), y 0 errores de JavaScript. Las tarjetas siguen alineadas, también con la confirmación abierta |

## Propuesta para el dueño (no bloquea)
- Una red sin conectar dice casi lo mismo 3 veces: «Conéctala y empezamos a publicar» (línea nueva), «Todavía no está conectada» (junto al avatar) y «Conéctala y verás tus números» (caja de datos). Propuesta: quitar «Todavía no está conectada» y dejar el avatar vacío. Es quitar un texto, así que lo decide el dueño.

## Encontrado y no es de esta tanda (ya pasaba antes)
- Dentro de la app, lo que cambias en Mis redes (desconectar o reconectar) **no llega a `__coNets`**, así que Métricas y Ganadores siguen mostrando las redes como estaban. Comprobado igual en la versión anterior. Queda como pendiente aparte.
