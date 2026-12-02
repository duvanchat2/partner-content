# Revisión del punto de control 4 · Creator OS (animaciones)

Paquete: `creeator_os (1).zip` del 30-11-2026, 17:53 (handoff_creator_os_pc4; el nombre coincide con el del paquete original, pero adentro está el PC4). Escritorio a 1440 px.

## Veredicto: **APROBADO CON CAMBIOS MENORES** + 1 decisión del dueño del producto

## Lo que verifiqué

| Qué | Resultado |
|---|---|
| «Base ronda 4» | Idéntica al 3C aprobado |
| Archivos tocados | Shell, Avisos, Calendario, Chat Agente, Estudio y Ganadores. `support.js` y `edificio3d.js` sin cambios |
| Lógica | Solo valores de estilo: `rowAnim` (animación del aviso con tiempo «Ahora») y `liveAnim`/`liveTxt` (brillo mientras trabaja). Además, `toast.isOk` y un `<sc-if>` nuevo que solo muestran las chispas cuando el aviso es de «aprobado». Sin estados ni eventos nuevos. Se acepta |
| 1 · Entrada de pantalla | `co-screen`: opacidad + 8 px + blur 6→0, 260 ms, solo en el contenedor de cada sección |
| 2 · Hilo de luz del Director | No aplicado: el estado «respondiendo» no existe. Decisión abajo |
| 3 · Brillo en vivo | En Bandeja › En proceso y en «Trabajando ahora» de Chat Agente. Falta «Subiendo …%» en Estudio |
| 4 · Reflejo | 6 capas en las portadas L y M. **No tapan ningún botón** (comprobado en pantalla) |
| 5 · Aviso nuevo | `grid-template-rows` 0fr→1fr en 300 ms, solo en el aviso que acaba de entrar (campana y Avisos) |
| 6 · Chispa | 8 rayitas a 45°, 420 ms y una sola vez, en el aviso de aprobado y en el check del Calendario |
| 7 · Carga con forma | Solo en Mi edificio, el único lugar que carga de verdad en la demo. Se acepta |
| Reducir movimiento | En el código, las entradas, el brillo, el barrido, las chispas y los avisos nuevos se redefinen para quedar quietos o solo en fundido. Ver corrección 2 |

## Correcciones (pequeñas)

1. **Brillo en «Subiendo …%» de Estudio.** Aplícalo. Ese valor vive en la lógica de las tarjetas, pero es un valor de estilo (el mismo patrón `liveAnim`/`liveTxt` de Chat Agente) y está permitido.
2. **Reflejo con «reducir movimiento».** Hoy la transición baja a 120 ms y el reflejo cruza como un destello rápido, que es peor que no tenerlo. Apágalo: en el reset de `body` de `<helmet>` define `body{--glare:1}` y, dentro de `@media (prefers-reduced-motion: reduce)`, `body{--glare:0}`. La capa del reflejo lleva `opacity:var(--glare,1)`. Así no hace falta ningún selector nuevo.

## Decisión del dueño del producto: el hilo de luz del Director

Hoy el Director responde al instante y no hay un momento «pensando…». Por eso el hilo de luz no tiene cuándo aparecer, y la app pierde su momento más vivo.

**Propuesta A5 (cambio de lógica):** al enviar un mensaje al Director, mostrar los puntitos de «escribiendo» unos 1,2 s antes de la respuesta, con un estado `dirTyping`. Durante ese tiempo corre el hilo de luz en la barra. No cambia lo que responde, solo cuándo. Con «reducir movimiento», solo los puntitos, sin giro.

- **Si se aprueba:** se hace en la siguiente pasada, en un commit «ux:» aparte.
- **Si no:** queda como propuesta.

**Decisión (30-11-2026): A5 APROBADA por el dueño del producto.** Se implementa en un commit «ux:» aparte, con el bloque de abajo.

---

## Cierre de la ronda 4 (`creeator_os (2).zip` del 30-11, 19:49 · handoff_creator_os_pc4_cierre): **APROBADO**

| Qué | Resultado |
|---|---|
| Base | «Base ronda 4» igual a la del PC4; solo cambian el shell, Estudio y Ganadores |
| Brillo en «Subiendo …%» (Estudio) | Aplicado con el patrón `liveAnim`/`liveTxt` (solo valores de estilo) |
| Reflejo con «reducir movimiento» | `body{--glare:1}` y, en el media query, `body{--glare:0}`, en los 3 archivos con reflejo |
| A5 · «escribiendo…» del Director | Lógica justa: el estado `dirTyping`, un temporizador de 1200 ms (antes la respuesta ya tardaba 650 ms) que se reinicia en cada mensaje y se limpia al desmontar, y un `<sc-if>` para los puntitos. La respuesta no cambia |
| Prueba en pantalla | A los 300 ms: 3 puntitos y el hilo de luz encendido. A los 1,8 s: respuesta del Director y tarjeta «Ver en Por hacer», y el hilo de luz se apaga. El edificio 3D se ve bien. 0 errores en consola |

La ronda 4 queda cerrada. **Luz verde para la ronda 5.**
