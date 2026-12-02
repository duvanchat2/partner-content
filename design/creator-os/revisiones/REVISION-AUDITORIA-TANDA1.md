# Revisión · Auditoría tanda 1 (P0) · 02-12-2026

**Entrega:** commit `a708311` en `diseno/creator-os-ejecutor` (base `5b445af`). El sha256 de los 5 archivos tocados coincide con el artifact (`Creator OS v2`, `Calendario`, `Metricas`, `Mi cerebro`, `Vista previa`).
**Cómo:** Playwright a 1440 y 1280, con clics y teclado reales, servidor con Range.

## Veredicto: ✅ APROBADA, con 2 detalles P2 que pasan a la tanda 2

| # | Punto | Resultado |
|---|---|---|
| 1 | Pedir cambios con nota | ✅ En la tarjeta y en la Vista previa abre «¿Qué cambiamos aquí?» con el foco puesto. Enter con el campo vacío no envía; Esc cierra solo el campo; al enviar sale el aviso y la nota se ve en En camino |
| 2 | Director | ✅ «¿Cuál fue mi mejor video?» → «Tu mejor video: «Mito: el blanqueamiento»» + «Ver métricas». «¿Qué sale hoy?» → «Hoy sale «3 hábitos…» a las 7:00 pm en TikTok» + «Ver calendario» (coincide con el Calendario). La de ideas dice «buscando ideas» |
| 3 | Carruseles con láminas | ✅ 6 láminas con texto real; la tarjeta muestra la portada con el ícono de láminas, sin ▶ |
| 4 | Vista previa de carrusel | ✅ Ningún botón se sale del panel a 1440 ni a 1280. Las flechas de pieza van arriba (44 px) y las de lámina dentro de la imagen |
| 5 | Calendario, miniaturas | ✅ Semana a 1280: miniaturas de 28×50. Mes: 26 miniaturas y 12 «+N» |
| 6 | Métricas | ✅ «C_whatsapp» no aparece en ninguna red |
| — | Calidad | ✅ 0 errores de JavaScript y 0 desbordes a 1440 y 1280 |

## Detalles P2 (a la tanda 2)
1. **Dato contradictorio:** en la Vista previa, «3 hábitos» dice «sale el jueves a las 12:30 pm en Instagram», pero el Calendario y el Director dicen «hoy, 7:00 pm, en TikTok». Hay que alinear el dato de la Bandeja con el del Calendario.
2. **Portada del carrusel:** el título se ve gris apagado sobre el fondo oscuro (`capturas-auditoria/tanda1/pa-1280.jpg`). Debe ir en blanco #FFFFFF, con contraste AA.

Nota menor (sin cambio por ahora): la regla `/hoy/` del Director también se activa con frases como «edita el video de hoy». En producción esto lo resuelve la IA real.

**Sigue pendiente (P0-4, del dueño):** el video y los posters de clínica dental.
