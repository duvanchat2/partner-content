# Revisión · Auditoría tandas 2 (P1) y 3 (P2) · 02-12-2026

**Entregas:** `9d50285` (tanda 2) y `8afaa7a` (tanda 3) en `diseno/creator-os-ejecutor`; entre ambas, el merge `5127294` de la rama visual. Los 10 archivos tocados tienen el mismo sha256 en el artifact (versión 15) y en la rama.
**Cómo:** Playwright a 1440 y 1280, con clics y teclado reales.

## Veredicto: ✅ APROBADAS, con 2 correcciones

### Tanda 2
| # | Punto | Resultado |
|---|---|---|
| 1 | Mis redes, Conectar | ✅ Botón «Cerrar» con aria-label; Esc cierra y el foco vuelve a «Conectar» |
| 2 | Estudio | ✅ «Elegir video» a y=389, visible sin scroll en los dos anchos |
| 3 | Calendario, teclado | ✅ tabindex 0; Enter y Espacio abren el panel; Esc lo cierra y el foco vuelve a la pieza |
| 4 | Primer ingreso | ✅ El aviso de los discos no sale durante la guía |
| 5 | Ayuda | ✅ «Escríbele a tu equipo por WhatsApp» y 3 preguntas plegables con aria-expanded |
| 6 | Barra superior | ✅ «Por grabar» a 1440 («Grabar» a 1280), con tooltip y aria-label |
| 7a | Dato de «3 hábitos» | ❌ **FALLA.** La Vista previa sigue diciendo «sale el jueves a las 12:30 pm en Instagram»; el Calendario dice «jueves 7:00 pm» y el Director dice «TikTok». Origen: `Avisos.dc.html:142` (`when`) y `const net = 'Instagram'` fijo en `Creator OS v2.dc.html:820`. Además, el panel del Calendario muestra esa pieza como «Reel» con video, aunque es un carrusel. Captura: `capturas-auditoria/tanda2-3/vp-1280.jpg` |
| 7b | Título de la portada del carrusel | ✅ Ahora va en #EEF2F6, con opacidad 1 |

### Tanda 3
| # | Punto | Resultado |
|---|---|---|
| 1 | Mi cerebro | ✅ Sin fracciones; Esc cierra el panel y el foco vuelve a la zona |
| 2 | 44 px | ✅ Los elementos de la lista. Nota menor: Mañana/Tarde/Noche miden 36 px de alto y las flechas de lámina 36 px (no estaban en la lista) |
| 3 | Calendario | ✅ Sale «Deja al menos una red»; «Esta semana» desde la vista de mes funciona |
| 4 | Aviso de Ganadores | ⚠️ A 1440 no tapa nada. **A 1280 tapa «Ver detalles» en 2 de 6 tarjetas**, las de la fila desplazada (aviso en y=660–708, «Ver detalles» en y≈672). Captura: `capturas-auditoria/tanda2-3/ganadores-1280.jpg` |
| 5 | «Enviar» vacío | ✅ aria-disabled, opacidad .5; al tocarlo, el foco va al campo |
| 6 | Accesibilidad | ✅ El «2» de la campana ahora va en negro; «Saltar al contenido» aparece con el primer Tab. «Ganadores» en gris se acepta: el ejecutor midió 5,8:1 |

0 errores de JavaScript y 0 desbordes en los dos anchos. Los textos «Deja al menos una red» y «Saltar al contenido» ya estaban aprobados (A22).

## Correcciones (las 2 últimas)
1. Un solo dato para «3 hábitos» en todas partes: jueves (hoy), 7:00 pm, TikTok, carrusel. Que la red de la Vista previa salga del dato de la pieza, no de `'Instagram'` fijo, y que el panel del Calendario la muestre como carrusel, con su lámina 1.
2. Aviso de Ganadores a 1280: que no tape «Ver detalles». Puede ir más arriba, dejando espacio debajo de la última fila, o desaparecer en 3 s.
