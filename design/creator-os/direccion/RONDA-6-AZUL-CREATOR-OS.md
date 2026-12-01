# Ronda 6 · Dirección «escenario negro con luz de cine» (basada en Screen Movie)

> **Versión 3 (30-11-2026). APROBADA por el dueño del producto.** Elegido **Screen Movie** (`screen.movie-DESIGN.md`) frente a The Resonance, después de compararlos para Creator OS: claridad para gente no técnica, respeto por la marca de cada cliente y que no sea azul de punta a punta. De **The Resonance** se toman solo dos detalles: las filas silenciosas para las listas y el marco de vidrio alrededor del 3D. Sigue en pie A7 (cielo de noche por defecto). Se retiran el dorado, la serif y el grano.
> Hay que avisar al equipo: cambia DISENO-V2 (dorado → blanco y negro con luz; serif → sans en negrita).
> Va **después de la ronda 5**.

## 1. Reference lock

```text
Dirección principal: Screen Movie. Escenario negro de cine: títulos blancos en negrita, una barra de vidrio flotante y luz fría y cálida solo en los bordes de los momentos clave.
Preservar (no negociable):
  1. Escenario negro #000 continuo; paneles grafito #141414 con un hilo interior fino. Nada de bandas de color.
  2. Acción principal = RECTÁNGULO BLANCO de radio 20 con texto negro (no píldora). Compacta: blanco, radio 8.
  3. Títulos como carteles de cine: blancos, Inter Display en negrita, interlineado 1 y apretados. El texto de apoyo en gris, nunca igual de blanco ni de grueso.
  4. Color como iluminación de escenario: azul cobalto/cian de un lado y naranja brasa del otro, en curvas que se desvanecen al negro. Solo en momentos clave (Mi edificio, vacíos, guía). El resto de la app, negra y tranquila.
  5. La barra del Director es la barra de vidrio flotante de la referencia.
Tomar prestado (The Resonance, solo esto):
  · Filas silenciosas de 56 px con separador tenue para la Bandeja, la campana, «Te preguntan» y las listas (más legibles que los paneles grandes cuando hay mucho contenido).
  · El marco de «vidrio de aplicación» alrededor del 3D de Mi edificio.
Roles:
  · Blanco: botón principal, títulos y números.
  · Cobalto, cian y brasa: SOLO luz (curvas, bordes, brillo). Nunca botones, etiquetas ni texto.
  · Verde, ámbar y rojo: solo estados. Aprobar sigue verde.
  · «En proceso» y «Programado»: cian claro #5EB8FF (texto o punto).
  · Prop accent (marca del cliente): reemplaza el lado cálido (brasa) de la luz de escena y tiñe el letrero del edificio. Nunca botones.
Media: el edificio 3D es el «producto en primer plano»; las portadas inventadas son lisas, con el color de la red. Ninguna imagen de referencia entra a la app.
Rechazar: dorado · el anillo azul y las imágenes azules del equipo · serif · grano · píldoras en botones · sombras grandes externas en paneles grafito · estrellas o cifras de prueba inventadas · naranja en etiquetas (se confunde con el ámbar y recuerda a Claude) · el revelado lento de landing.
Momento memorable: Mi edificio en un escenario negro, con luz fría de un lado y cálida (o el color de la marca) del otro, como en un estreno; y el logo K&Co como baldosa iluminada.
```

## 2. Por qué Screen Movie (resumen de la comparación)

| Criterio | The Resonance | **Screen Movie** |
|---|---|---|
| Se entiende qué tocar | Botón azul | **Botón blanco sobre negro (21:1)** |
| Marca de cada cliente | Todo azul KENNY&CO | **Neutro: la marca brilla sin chocar** |
| Estados verde, ámbar y rojo | Compiten con el azul | **Resaltan solos** |
| Lo que no gustó (el azul) | Azul en todo | **Azul solo como luz** |
| Carácter («visajoso») | Sobrio | **Títulos de cine** |
| Listas densas | Mejor | Se toma prestado de The Resonance |

## 3. Tokens

| Token | Valor | Rol | Contraste |
|---|---|---|---|
| `--bg` | `#000000` | Escenario | — |
| `--panel` | `#141414` + `inset 0 0 0 1px rgba(255,255,255,.12)` | Paneles y tarjetas | — |
| `--panel-big` | `#141414` + `inset 0 0 0 1px rgba(255,255,255,.2)` | Paneles grandes (vista previa, gráfica, marco del edificio) | — |
| `--chip` | `rgba(255,255,255,.10)` (≈ `#1a1a1a`) | Etiquetas de estado, chips y control segmentado | — |
| `--row` | `rgba(255,255,255,.05)` | Hover de fila | — |
| `--icon-bed` | `#232323` | Fondo de íconos de 48 px | — |
| `--line-soft` | `rgba(255,255,255,.06)` | Separador de filas | — |
| `--text` | `#ffffff` | Títulos, números y texto fuerte | 18,4:1 en panel |
| `--text-2` | `#a6a6a6` | Texto de apoyo | 7,6:1 en panel |
| `--text-3` | `#8a8a8a` | Metadatos | 5,3:1 en panel · 4,6:1 en icon-bed. **Nunca más oscuro** (`#7a7a7a` falla) |
| `--cta` | `#ffffff` con texto `#000000` | Botón principal | 21:1 |
| `--ok` / `--warn` / `--bad` | `#3DD9A8` / `#F5A524` / `#FF8A90` | Estados | ≥ 8:1 en panel |
| `--progress` | `#5EB8FF` | «En proceso» y «Programado» | 8,6:1 en panel |
| `--cobalt` `--cyan` | `#1245ff` · `#00bfff` | **Solo luz** (lado frío) | — |
| `--ember` `--oxide` | `#ff6200` · `#d92b00` | **Solo luz** (lado cálido; lo reemplaza la prop `accent` si el cliente trae color) | — |

Se retiran `#7EC8F0`, `#E8B84A` y todos los dorados, y la luz ambiental del acento en el fondo.

## 4. Tipografía

- **Inter** en toda la app (Google Fonts, con eje `opsz`): en los títulos se usa su tamaño óptico de display (equivale a «Inter Display»). Salen DM Serif Display, Plus Jakarta Sans y JetBrains Mono.
- **Escala para la app** (el 80/60 de la landing es demasiado grande para una herramienta):

| Uso | Estilo |
|---|---|
| Números KPI y hero | 40 px · 700 · interlineado 1 · `-0.05em` · blanco |
| Título de pantalla | 28 px · 700 · interlineado 1.05 · `-0.04em` · blanco |
| Título de tarjeta | 20 px · 700 · interlineado 1.3 · `-0.04em` · blanco |
| Apoyo grande (debajo de títulos) | 20 px · 600 · `-0.02em` · `#a6a6a6` |
| Texto | 16 px · 400/600 · interlineado 1.4 |
| Secundario | 14 px · 500 · `-0.02em` |
| Etiquetas y chips | 12 px · 500–600 |

- Todo en minúscula inicial (sentence case). Las etiquetas mono en mayúsculas pasan a 12 px 600 sin mayúsculas, en `#8a8a8a`.
- `tabular-nums` en los números comparables: Inter lo trae, así que el ancho mínimo de los KPI ya no hace falta.

## 5. Componentes

| Componente | Cómo queda |
|---|---|
| **Botón principal** | Fondo `#fff`, texto `#000` Inter 600 16 px, padding 15 × 30, **radio 20**, ícono negro antes del texto. Hover: `#e6e6e6`. Presión: `scale(.97)`. Foco: `0 0 0 2px #000, 0 0 0 4px #fff` |
| **Botón compacto** (Enviar, acciones de fila) | Blanco, texto negro 12–14 px 600, padding 8 × 16, **radio 8** |
| **Aprobar** | La misma forma del principal, en verde `#3DD9A8` con texto `#000` |
| **Secundario** | Fondo `rgba(255,255,255,.10)`, texto blanco, radio 20; hover a `.16` |
| **Rechazar** | Secundario con texto `#FF8A90` |
| **Panel / tarjeta** | `#141414`, radio **24** (tarjetas) o **30** (paneles grandes), hilo interior al .12 o .20. **Sin sombra externa** |
| **Etiqueta de estado** | Píldora chica (radio 50) de humo `rgba(255,255,255,.10)` con un **punto de color** de 6 px y el texto en blanco 12 px 600. El color vive en el punto, no en todo el chip |
| **Control segmentado** (pestañas) | Pista `rgba(255,255,255,.10)` de radio 50; la opción activa en blanco con texto negro |
| **Barra del Director** (vidrio flotante) | Radio 18, padding 10, `backdrop-filter: blur(20px)`, fondo `rgba(20,20,20,.6)`, `box-shadow: inset 0 0 20px rgba(255,255,255,.2), inset 1px 1px 1px rgba(255,255,255,.2), inset -1px -1px 1px rgba(255,255,255,.1)`. Enviar como botón compacto blanco. Campana y menús «Más» del mismo vidrio |
| **Filas** (de The Resonance) | Mínimo 56 px, separador `rgba(255,255,255,.06)`, sin caja; hover con fondo `rgba(255,255,255,.05)` y radio 20 |
| **Ícono en baldosa** | Baldosa `#232323` de 48 px y radio 14, ícono blanco de 24 (estados vacíos, guía y tarjetas de Ayuda) |
| **Logo K&Co** (baldosa iluminada) | Baldosa oscura de radio 14 con reflejo en el borde: frío arriba a la izquierda (cobalto/cian) y cálido abajo a la derecha (brasa), con un desenfoque detrás. Ver «Lit app tile» en la referencia |
| **Íconos** | Material Symbols Rounded, un solo grosor, blancos o `#a6a6a6`. FILL 1 solo en el ítem activo |

## 6. Luz y escena

1. **Escenario:** `#000` liso en toda la app. Sin grano. Sin luces de fondo en las pantallas de trabajo (Bandeja, Por hacer, Calendario, Métricas y listas).
2. **Mi edificio, el estreno:**
   - **Cintas de espectro** (SVG detrás del marco): dos pliegues curvos grandes. A la izquierda, cobalto a transparente con un borde cian de 1–2 px. A la derecha, brasa a transparente con borde naranja, o el color de la marca del cliente si lo trae. Cada borde se duplica con desenfoque de 10 px y de 35 px, y todo se funde al negro abajo y en los bordes.
   - El 3D va dentro del **marco de vidrio de aplicación** (de The Resonance), con radio 30 y el hilo al .20.
   - **A7:** cielo de noche por defecto, con niebla `#000` y ventanas con el color de cada área.
   - Las cintas derivan muy lento (60 s); con «reducir movimiento», quietas.
3. **Vacíos y guía de primera visita:** las mismas cintas, con los lados invertidos (cálido a la izquierda), bajas y detrás del contenido; el ícono en baldosa, un título blanco en negrita y el botón blanco.
4. **Portadas inventadas:** lisas, sin grano. Base `#141414`, 2 radiales del color de la red y un brillo blanco al 8 % arriba.
5. **Recolor de lo ya hecho:**
   - Hilo de luz del Director: cobalto → cian.
   - Brillo de los estados en vivo: blanco.
   - Chispa al aprobar: verde + blanco.
   - Barras de Métricas: grises `#3a3a3a`, con el pico en blanco y la línea de promedio blanca al 40 %.
   - Mi cerebro: líneas blancas con pulsos cian.
   - El reflejo de las portadas, igual.

## 7. Movimiento
- Se mantiene todo lo de las rondas 3 y 4 (220–360 ms, la curva actual y las animaciones con sentido).
- Botones: 150 ms.
- Cintas de luz: deriva de 60 s solo en Mi edificio y en los vacíos.

## 8. PARA CLAUDE DESIGN (ronda 6)

```
RONDA 6 · DIRECCIÓN «ESCENARIO NEGRO CON LUZ DE CINE» (basada en Screen Movie) · solo escritorio. Va después de cerrar la ronda 5.
Aprobada por el dueño del producto (incluido A7: cielo de noche por defecto). Se retiran el dorado, la serif y el grano. Anota en NOTAS-DISENO.md que cambia la guía DISENO-V2.
Te adjunto RONDA-6-AZUL-CREATOR-OS.md (reference lock, tokens, tipografía, componentes y escena) y screen.movie-DESIGN.md (la referencia principal). Toma su MATERIAL, no su estructura de landing: esto es una app de uso diario. De The Resonance se toman solo las filas silenciosas y el marco de vidrio del 3D (ya descritos en el documento).

TOKENS
bg #000 · panel #141414 con inset 0 0 0 1px rgba(255,255,255,.12) (paneles grandes .20), radio 24 en tarjetas y 30 en paneles grandes, SIN sombra externa
chip rgba(255,255,255,.10) · icon-bed #232323 · separador de fila rgba(255,255,255,.06)
text #fff · text-2 #a6a6a6 · text-3 #8a8a8a (nunca más oscuro)
cta #fff con texto #000 · estados ok #3DD9A8 · warn #F5A524 · bad #FF8A90 · «en proceso» y «programado» #5EB8FF
Luz SOLO en curvas y bordes: cobalt #1245ff · cyan #00bfff · ember #ff6200 · oxide #d92b00. Nunca en botones, etiquetas ni texto.
La prop accent: reemplaza el lado cálido (ember) de la luz de escena y tiñe el letrero del edificio. Nunca botones. Revisa cada var(--acc) y asígnale su rol nuevo.
Retira todos los dorados, #7EC8F0 y la luz ambiental del acento en el fondo.

TIPOGRAFÍA
- Inter en toda la app (Google Fonts con eje opsz; títulos con el tamaño óptico de display). Quita DM Serif Display, Plus Jakarta Sans y JetBrains Mono.
- 40/700 interlineado 1, -0.05em (KPI y hero) · 28/700, -0.04em (título de pantalla) · 20/700, -0.04em (título de tarjeta) · 20/600 #a6a6a6 (apoyo bajo títulos) · 16 texto · 14/500 secundario · 12/500–600 etiquetas.
- Títulos blancos; el texto de apoyo SIEMPRE en gris y más liviano. Las etiquetas mono en mayúsculas pasan a 12/600 sin mayúsculas en #8a8a8a. tabular-nums en números comparables.

COMPONENTES
- Principal: fondo #fff, texto #000 Inter 600 16, padding 15px 30px, RADIO 20 (no píldora), ícono negro antes del texto; hover #e6e6e6; presión scale(.97); foco 0 0 0 2px #000, 0 0 0 4px #fff.
- Compacto (Enviar, acciones de fila): blanco, radio 8, padding 8px 16px, 12–14/600.
- Aprobar: forma del principal en verde #3DD9A8 con texto #000. Secundario: fondo rgba(255,255,255,.10), texto blanco, radio 20, hover .16. Rechazar: secundario con texto #FF8A90.
- Etiqueta de estado: píldora radio 50 en rgba(255,255,255,.10) + punto de color de 6 px + texto blanco 12/600.
- Pestañas: pista rgba(255,255,255,.10) radio 50; la activa en blanco con texto negro.
- Barra del Director (vidrio flotante): radio 18, padding 10, backdrop-filter blur(20px), fondo rgba(20,20,20,.6), box-shadow inset 0 0 20px rgba(255,255,255,.2), inset 1px 1px 1px rgba(255,255,255,.2), inset -1px -1px 1px rgba(255,255,255,.1). Campana y «Más» con el mismo vidrio.
- Filas (Bandeja, campana, Te preguntan y listas): mínimo 56 px, separador rgba(255,255,255,.06), sin caja; hover fondo rgba(255,255,255,.05), radio 20.
- Ícono en baldosa: #232323, 48 px, radio 14, ícono blanco de 24 (vacíos, guía y Ayuda).
- Logo K&Co como baldosa iluminada: baldosa oscura de radio 14 con reflejo frío arriba a la izquierda (cobalto/cian) y cálido abajo a la derecha (brasa), con una capa desenfocada detrás (receta «Lit app tile» de la referencia).
- Íconos: Material Symbols Rounded blancos o #a6a6a6; FILL 1 solo en el activo.

ESCENA Y LUZ
- Escenario #000 liso. QUITA EL GRANO de todo (fondo, portadas y vacíos) y la luz de acento del fondo. Pantallas de trabajo sin luces de fondo.
- Mi edificio: cintas de espectro en SVG detrás del marco (receta «Split-spectrum ribbons»): pliegue izquierdo cobalto → transparente con borde cian de 1–2 px; pliegue derecho brasa (o la prop accent) → transparente con borde naranja; cada borde duplicado con blur de 10 y 35 px; fundido al negro abajo y en los bordes. Deriva de 60 s; quietas con «reducir movimiento». El 3D dentro de un marco de vidrio de aplicación (radio 30, hilo .20).
- A7: cielo de noche por defecto (niebla #000, ventanas con el color de cada área). Cambio «ux:» aparte.
- Vacíos y guía: las mismas cintas con los lados invertidos, bajas y detrás; ícono en baldosa, título blanco en negrita y botón blanco.
- Portadas inventadas: lisas (base #141414 + 2 radiales del color de la red + brillo blanco al 8 % arriba).
- Recolor: hilo de luz del Director cobalto → cian · brillo en vivo blanco · chispa verde + blanco · barras de Métricas #3a3a3a con el pico blanco y el promedio blanco al 40 % · Mi cerebro con líneas blancas y pulsos cian.

MOVIMIENTO: lo de las rondas 3 y 4, igual. Botones a 150 ms.
NO HAGAS: dorado · azul o naranja en botones, etiquetas o texto · serif · grano · píldoras en botones · sombras externas en paneles grafito · luces de fondo en las pantallas de trabajo · estrellas o cifras de prueba inventadas · gris más oscuro que #8a8a8a · meter imágenes de referencia.

PUNTO DE CONTROL 6A: después de tokens, tipografía, botones, filas y la barra del Director en el marco general y la Bandeja, detente y avísame para exportar.
PUNTO DE CONTROL 6B: al terminar todo (Mi edificio, vacíos, portadas y recolor), espera a que acabe la revisión automática, detente y avísame para exportar (archivos/, «Base ronda 6/», NOTAS-DISENO.md y README.md).
```
