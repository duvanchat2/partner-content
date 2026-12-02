# Revisión del punto de control 6B (y lo que faltaba de la ronda 5) · Creator OS

Paquete: `creeator_os (4).zip` del 01-12-2026, 14:56 (handoff_creator_os_pc6b). Escritorio a 1440 px. Comparado contra el 6A del repo.

## Veredicto: **APROBADO CON CAMBIOS** (5 correcciones chicas)

Claude Design hizo todo de una pasada: A (6B en los 7 módulos), B (lo que faltaba de la ronda 5) y C. El estilo de Screen Movie quedó en toda la app y la lógica nueva es solo la autorizada.

## Lo que verifiqué

| Qué | Resultado |
|---|---|
| Fuentes | En las 11 pantallas de la app: 0 DM Serif, 0 Plus Jakarta y 0 JetBrains Mono. Medido en pantalla en la Bandeja y en Métricas: solo Inter + íconos |
| Dorado | 0 en las pantallas. Queda solo como color del área «Dirección» del edificio (legítimo) |
| Grano | 0 en todo |
| Acento | Los botones son blancos. La prop `accent` de la marca va solo a la luz del edificio (brasa `#ff6200` por defecto) |
| Lógica nueva | Solo lo autorizado: Rechazar con confirmación (tarjeta y vista previa), guía de primera visita (localStorage), atajos por pantalla, burbuja de Métricas y la vista «solo mirar» con sus números. Más los colores (#7EC8F0 → #5EB8FF, #E8B84A → blanco y neutros nuevos) |
| Bandeja | Aprobar · Pedir cambios · «⋯», y Rechazar visible debajo, en todas las tarjetas; el atajo «¿Qué me falta aprobar?» encima de la barra |
| Métricas | Burbuja «¿Cuál fue mi mejor video?», **0 enlaces a instagram.com**, barras grises con el pico blanco y la línea de promedio. 0 desbordes |
| Mi edificio | Noche por defecto (A7, `cielo` = «noche»), niebla negra, marco de vidrio. Los controles de flechas y zoom (del 6A, pedidos por comentarios) **funcionan**: comprobado acercando y subiendo la vista |
| Vista «solo mirar» de Métricas | Propia, con el mismo estilo (la Vista previa depende de la lista por aprobar). **Se acepta** |

## Correcciones

1. **La guía de primera visita nunca aparece.** Solo se muestra si el marco general no recibe la prop `screen`, pero esa prop viene siempre por defecto («edificio»). Probado: con la marca borrada del navegador no sale. Usa una condición propia (por ejemplo una prop `guia` con valor por defecto `true`, en `false` en los lienzos) en lugar de `!props.screen`.
   - **Textos:** usa los 3 pasos aprobados y que cada uno señale su zona:
     1. «Este es tu edificio: tu equipo trabajando» (señala el 3D)
     2. «Aquí le pides todo a tu Director» (señala la barra)
     3. «Aquí apruebas lo que está listo» (señala la Bandeja)

     El de Métricas queda como propuesta.
2. **Quitar el anillo** detrás del edificio (el `conic-gradient` circular de 760 px). El anillo venía de las imágenes azules que se descartaron. En Screen Movie el momento memorable son las **cintas de espectro**: pliegues curvos, fríos a un lado y cálidos al otro. Se quedan las cintas y el marco de vidrio.
3. **Atajos del Director:**
   - **Calendario:** el aprobado es «¿Qué sale hoy?»; puede quedar junto con «Arma mi calendario del mes».
   - **Mi cerebro:** quita «No digas «partner»». Es un ejemplo interno de corrección, no algo que el cliente vaya a pedir.
   - **Métricas:** «¿Mi mejor video?» se repite con la burbuja. Deja solo «¿Cuántos seguidores gané?» como atajo.
   - Los demás («Dame un guion», «Edita mi video», «Haz uno parecido al mejor») se aceptan.
4. **Carga lenta (los más de 10 s que viste):** al abrir Mi edificio se descarga **dos veces el video completo** (2 × 1,9 MB, unos 4 MB en total) para miniaturas que no están en esa pantalla. El supervisor dejó **imágenes fijas** del video en `archivos/posters/` (`demo-1_5.jpg`, `demo-1.jpg`, `demo-6.jpg`, `demo-11.jpg`, `demo-16.jpg`, `demo-21.jpg` y `demo-26.jpg`, de 14 a 25 KB cada una, en los mismos segundos que usan las miniaturas).
   - **Todas las miniaturas pasan a `<img>` con esas imágenes.**
   - El `<video>` queda solo dentro de la Vista previa, la vista «solo mirar» de Métricas, el panel del Calendario y la referencia de Por hacer, con `preload="none"` y la imagen como `poster`. El video se carga recién al tocar play.
5. **Lienzos viejos** (menor): los `* Lienzo.dc.html` siguen con DM Serif y dorado. Actualízalos al estilo nuevo, o márcalos como «obsoleto» en su título, para que nadie revise con ellos.

6. **Tipografía fiel a Screen Movie** (pedido del dueño del producto: «que quede como la referencia elegida»). Medido en el código del 6B:
   - **Letra monoespaciada:** quedan 8 usos de `ui-monospace, Menlo, monospace` en Mi cerebro (los códigos de cada zona). Pásalos a Inter 600 de 12 px en `#8a8a8a`.
   - **Etiquetas en MAYÚSCULAS con espaciado positivo** (`.08em` / `.1em`): 10 en Mi cerebro, 5 en el marco general (por ejemplo «DRA. LAURA · K&CO» y el departamento del agente), 1 en Chat Agente y 1 en Mis redes. En Screen Movie todo va en minúscula inicial: Inter 600 de 12 px, tracking normal y `#8a8a8a`.
   - **Peso 800:** 3 en Ganadores, 1 en Estudio y 1 en el marco general. El máximo es 700.
   - **Números grandes de 40 px:** `letter-spacing: -0.05em` (hoy todo va en `-0.04em`, que es para 28 y 20).
   - **Etiquetas de estado:** la referencia es una píldora de humo `rgba(255,255,255,.10)` con un **punto de color de 6 px y el texto en blanco** (12/600). Hoy el texto va en el color del estado (por ejemplo «Por aprobar» en ámbar). Pásalo a blanco: el color queda en el punto.
   - **Vista previa.dc.html** no carga Inter por su cuenta: agrega el mismo `<link>` de Google Fonts que usan las demás, para que se vea bien también al abrirla sola.

## Se acepta
- El letrero del edificio con el nombre de la marca en serif: es la letra de la marca del cliente, no de la interfaz.
