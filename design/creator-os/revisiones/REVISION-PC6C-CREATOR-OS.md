# Revisión 6C · Correcciones del 6B + cambios del dueño · Creator OS

Paquete: `creeator_os (6).zip` del 01-12-2026, 15:55 (`handoff_creator_os_actual`). Escritorio a 1440 y 1280 px. Comparado contra el 6B del repo.

## Veredicto: **APROBADO CON CAMBIOS** (3 correcciones en Mis redes + 1 recomendación)

## Las 6 correcciones del 6B: cumplidas

| # | Corrección | Resultado |
|---|---|---|
| 1 | Guía de primera visita | **Aparece** (comprobado con la marca borrada): «Paso 1 de 3 · Este es tu edificio: tu equipo trabajando», con el 3D resaltado y el resto atenuado, «Saltar» y «Siguiente». Usa la prop propia `guia` y se guarda al saltarla. Los 3 textos aprobados están |
| 2 | Anillo detrás del edificio | Eliminado |
| 3 | Atajos | Calendario con «¿Qué sale hoy?»; Mi cerebro sin «No digas «partner»»; Métricas sin duplicado |
| 4 | Carga | **Al abrir se descargan 293 KB en total y 0 videos** (antes, unos 4 MB). Miniaturas con `posters/`; `<video preload="none">` solo en los 5 reproductores |
| 5 | Lienzos | Los 5 marcados como obsoletos |
| 6 | Tipografía | 0 monoespaciada, 0 MAYÚSCULAS y 0 peso 800 en las pantallas; Vista previa ya carga Inter |

## Cambios pedidos por el dueño después del 6B

Pasados a `NOTAS-DISENO.md` por el supervisor; el ejecutor no alcanzó a anotarlos.

| Cambio | Revisión |
|---|---|
| Cielo **Mañana · Tarde · Noche** con selector arriba a la derecha | Funciona. **Mañana por defecto reemplaza A7 (noche)**: decisión del dueño, queda como vigente. Detalle menor: el `tsType` de la prop `cielo` sigue diciendo `'dia'\|'noche'` |
| **Facebook** en Mis redes (4.ª tarjeta) y en los filtros de Métricas, Ganadores y Calendario | Avance de P1. Falta agrupar Instagram y Facebook como «Meta» (sigue en P1) |
| Ganadores: pestañas con logo, miniaturas de reel, «Ver detalles» y la portada que abre la publicación en su red | Se acepta, con la recomendación de abajo |
| Bandeja › Te preguntan: miniatura siempre; abre la vista previa o la publicación | Se acepta |
| Bandeja › En camino: la portada abre el editor de Estudio | Se acepta. Usa `onClick` y `onKeyDown` (teclado incluido) |
| Lógica nueva | Solo la de estos cambios (`skyModes`, `onEdit`, `onSocial`, `onGuideSkip`, Facebook en `__coNets`). Sin cambios fuera de eso |

## Correcciones (Mis redes)

1. **Textos que se contradicen:** las 4 tarjetas muestran «Todavía no está conectada», incluso TikTok y Facebook (que dicen «Conectada» y muestran sus seguidores) e Instagram (que dice «Vuelve a entrar»). Esa línea debe salir solo en la tarjeta **sin conectar** (YouTube). Parece que el `<span>` quedó fuera de su `<sc-if>` al mover la etiqueta de estado a su propia línea.
2. **A 1280 el nombre «YouTube» se corta** («YouT…») por el ícono de persona a la derecha. El nombre de la red no se corta nunca: achica o quita ese ícono.
3. **«Volver a entrar» es un botón ámbar relleno.** En Screen Movie la acción principal es el botón blanco y el ámbar solo marca el estado (punto + etiqueta). Pásalo a botón principal blanco; el aviso «Tu sesión se cerró…» se queda en ámbar.

## Recomendación (decisión del dueño)
- **Enlaces de ejemplo:** Ganadores, Te preguntan y Métricas ahora abren publicaciones **inventadas** (`instagram.com/p/…`, `tiktok.com/@dralaura.demo`, `facebook.com/dralaura.demo`, YouTube Shorts). En una demo esos enlaces pueden dar error o, peor, llevar a la cuenta de otra persona si ese usuario existe. Opciones:
  - **(a)** en la demo, mostrar un aviso «En tu plataforma esto abre tu publicación» sin salir de la app (recomendado);
  - **(b)** dejarlos y conectarlos a los enlaces reales al programar.

## Pendiente (sin cambios)
- Textos escritos por el ejecutor (atajos, guía y «Estás al día»): el equipo todavía no los aprueba.
- Propuestas del ejecutor sin hacer: barra de Estudio con `scaleX`, tooltip propio en la gráfica y el círculo con play al pasar el mouse.
- Celular, programación real y avisar a Dilan y Sofía (ver `ESTADO.md` §5).
