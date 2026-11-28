# Creator OS v2 · Guía de diseño

Para diseñar en Claude Design y después programar. Va con [`PLAN-V2.md`](PLAN-V2.md).
Regla de oro: **si un niño de 5 años no lo entiende en 3 segundos, sobra.**

## 1. Principios
1. **Un edificio y un chat.** Todo lo demás es secundario.
2. **Una acción principal por pantalla**, con un botón grande.
3. **Máximo una línea de texto** por tarjeta o aviso. Nada de párrafos ni asteriscos.
4. **Íconos antes que palabras**, y siempre íconos con etiqueta corta.
5. **Nada técnico a la vista:** ni agentes encadenados, ni rutinas, ni MD, ni «cola», ni «ronda».
6. **Que no parezca Claude:** marca propia (KENNY&CO + la del cliente), fondo con vida, letra con carácter.
7. **Movimiento con sentido:** se anima lo que está pasando (agentes trabajando, algo nuevo por aprobar). Nada se mueve por adorno.

## 2. Colores (tokens)
Tema oscuro por defecto. El acento cambia con la marca del cliente (`tema.acento` en su ficha).

| Token | Valor | Uso |
|---|---|---|
| `--bg` | `#0B0D12` | Fondo |
| `--bg-2` | `#12161F` | Paneles y tarjetas |
| `--line` | `#232A38` | Bordes finos |
| `--text` | `#F4F1EA` | Texto principal |
| `--muted` | `#9AA3B2` | Texto secundario |
| `--accent` | `#E8B84A` (dorado KENNY&CO) | Botón principal, números clave |
| `--ok` | `#3DD9A8` | Listo, ganador, aprobado |
| `--warn` | `#F5A524` | Te espera, por aprobar |
| `--bad` | `#F2545B` | Error, bajó |
| `--sky` | degradado `#7EC8F0 → #CFE9F7` | Cielo del edificio (de día) |

Tema claro opcional con los mismos nombres. Contraste mínimo AA (4.5:1 en texto).

## 3. Letra
- **Números grandes y títulos:** serif con carácter (por ejemplo *Fraunces* o *DM Serif Display*), como en las métricas de Kenny.
- **Texto e interfaz:** sans redonda y clara (por ejemplo *Inter* o *Plus Jakarta Sans*).
- **Etiquetas pequeñas:** mayúsculas espaciadas, 11–12 px.
- Tamaños: 40–56 px los números, 22–28 px los títulos, 15–16 px el texto, 12 px las etiquetas. Sin texto menor de 12 px.

## 4. Espacio y forma
- Base de 8 px: separaciones de 8, 16, 24 y 32.
- Bordes redondeados: 16 px en tarjetas, 999 px en pastillas y botones.
- Tarjetas con borde fino (`--line`) y una sombra suave. Nada de cajas dentro de cajas.
- Botones y zonas táctiles de mínimo 44 × 44 px.

## 5. Componentes
| Componente | Cómo es |
|---|---|
| **Barra de estado** | Píldora arriba con el nombre de la marca y 5 contadores (Por aprobar · Te esperan · En proceso · Listos · Esta semana). Cada uno lleva a su pantalla. |
| **Menú** | 5 íconos grandes con etiqueta (Edificio, Bandeja, Por hacer, Calendario, Métricas) + «Más». En el celular, abajo. |
| **Chat del Director** | Barra abajo, siempre visible: 📎 adjuntar, campo «Dile al Director qué quieres…», 🎤 dictar, botón **Enviar**. Las respuestas salen en burbujas cortas con tarjetas (video, idea, gráfico) en lugar de texto largo. |
| **Tarjeta de contenido** | Miniatura grande + 1 línea de título + estado en pastilla + 1 botón. |
| **Tarjeta de idea** (Por hacer) | Referencia (miniatura + «12 k compartidos») + guion en 3 viñetas + botón «Ya lo grabé». |
| **Tarjeta de aprobación** (Bandeja) | Vista previa + 3 botones: ✅ Aprobar · ✏️ Cambios · ✕ Rechazar. |
| **Tarjeta de métrica** | Etiqueta pequeña + número grande en serif + variación en verde o rojo. |
| **Tarjeta Ganador** | Imagen de la pieza + pastilla «Ganador» + número de me gusta + «Por qué pegó» en una línea + «Replicando…». |
| **Aviso** (campana y toasts) | Ícono + una frase humana: «Se desconectaron los discos, Mauricio». |
| **Vacío** | Ilustración pequeña + una frase + un botón: «Todavía no hay nada por aprobar. Pídele algo al Director». |

## 6. Pantallas
1. **Mi edificio:** el edificio de la marca centrado (pisos por área: Ideas, Guiones, Edición, Redes, Métricas), con los agentes como personajes pequeños que caminan, se sientan y tienen un globito con lo que hacen. Abajo, el chat del Director. Arriba, la barra de estado.
2. **Bandeja:** columnas «Por aprobar · En proceso · Listo», con tarjetas de aprobación.
3. **Por hacer:** tablero «Ideas · Grabando · Listo» con tarjetas de idea; el cliente puede agregar una nota.
4. **Calendario:** semana o mes con miniaturas; al tocar un día, sus piezas.
5. **Métricas:** 6 tarjetas de números, la gráfica de seguidores por día (barras doradas), el top 5 por guardados y por compartidos, y una burbuja «Pregúntale a tus métricas».
6. **Ganadores:** cuadrícula de tarjetas Ganador.
7. **Mi cerebro:** un cerebro de líneas luminosas que late, con el contador «Aprendió 23 cosas de ti». Sin texto del MD.
8. **Ayuda:** videos de Kenny + chat de dudas.

## 7. Movimiento
| Qué | Cómo | Duración |
|---|---|---|
| Entrar a una pantalla | Aparece de abajo con opacidad | 200–250 ms |
| Agente trabajando | Camina o teclea (2–4 cuadros en bucle) | Continuo, suave |
| Algo nuevo | La tarjeta entra con un rebote pequeño y la campana se mueve una vez | 300 ms |
| Número que cambia | Cuenta hacia arriba | 600 ms |
| Fondo | Nubes o luces que se mueven muy lento | 30–60 s por ciclo |
| Cerebro | Pulso de luz por las líneas | 2–3 s por ciclo |

- Curva `cubic-bezier(.2,.8,.2,1)`. Nada dura más de 400 ms, salvo los bucles de fondo.
- Con «reducir movimiento» activo, los bucles se detienen y solo cambia la opacidad.

## 8. Rendimiento (que no pese)
- Animaciones con **CSS (`transform` y `opacity`) y SVG**. Nada de librerías pesadas para esto.
- Edificio en **2.5D (isométrico o pixel)** con capas SVG o sprites. El **3D (three.js) solo si el cliente lo abre**, y se carga en ese momento.
- Las imágenes en WebP, a lo sumo del tamaño en que se muestran. Los videos solo con vista previa: se cargan al tocarlos.
- Meta: **menos de 2 s** en abrir y **menos de 1 MB** sin contar videos. A 60 cuadros por segundo en un portátil normal.
- Las animaciones en bucle se pausan si la pestaña no se ve.

## 9. Accesibilidad
- Contraste AA, foco visible con el teclado y etiquetas en los botones de solo ícono.
- No depender solo del color: cada estado lleva ícono + texto.
- Funciona a 360 px de ancho (celular) sin desplazarse de lado.

## 10. Tono de los textos
- Tú, cercano, en español neutro con toque colombiano.
- Verbos de acción: «Aprobar», «Pedir cambios», «Ya lo grabé».
- Prohibido: «pedido en cola», «ronda», «agente», «cadena», «MD», «asset», «sesión».
- Ejemplos: «Tu Director está buscando 10 ideas 🔎» · «Listo: 3 videos por aprobar» · «Subí tu reel a las 7:00 pm ✅».

---

## Prompt para Claude Design
Copiar tal cual. Adjuntar los bocetos de Dilan (edificio, Métricas, Ganadores).

```
Diseña la app "Creator OS" de KENNY&CO: un estudio de contenido con IA para creadores. Tiene que entenderla un niño de 5 años.

Concepto: un edificio y un chat. El cliente ve el edificio de su marca con pequeños personajes (su equipo) trabajando en los pisos, y abajo un solo chat con "el Director", que se encarga de todo. Nada técnico a la vista.

Estilo:
- Tema oscuro (#0B0D12, paneles #12161F), acento dorado #E8B84A, verde #3DD9A8 para listo/ganador, ámbar #F5A524 para "te espera".
- Números grandes en serif (Fraunces o DM Serif Display); texto en sans redonda (Inter o Plus Jakarta Sans).
- Tarjetas redondeadas (16 px), bordes finos, botones píldora grandes, mucho aire.
- Una línea de texto por tarjeta, íconos con etiqueta. Que no se vea como Claude: marca propia, fondo con vida.
- Animaciones suaves y livianas (CSS/SVG): personajes caminando o tecleando, nubes lentas, contadores que suben, rebote pequeño al llegar algo nuevo.

Diseña estas 4 pantallas, en escritorio (1440 px) y celular (390 px):

1. MI EDIFICIO (inicio): edificio isométrico 2.5D con el logo de la marca arriba y pisos por área (Ideas, Guiones, Edición, Redes, Métricas), personajes trabajando con globitos ("Buscando ideas…", "Editando tu video"). Arriba una píldora con la marca y 5 contadores: Por aprobar, Te esperan, En proceso, Listos, Esta semana. Abajo, barra de chat fija: 📎, campo "Dile al Director qué quieres…", 🎤 y botón Enviar. Menú con 5 íconos: Edificio, Bandeja, Por hacer, Calendario, Métricas, + Más.

2. BANDEJA: tres columnas "Por aprobar · En proceso · Listo". Tarjetas con vista previa grande (video o carrusel), título de una línea y tres botones: Aprobar, Pedir cambios, Rechazar.

3. POR HACER: tablero "Ideas · Grabando · Listo". Cada idea muestra la referencia (miniatura + "12 k compartidos"), el guion en 3 viñetas y el botón "Ya lo grabé". El cliente puede agregar una nota.

4. MÉTRICAS: 6 tarjetas con número grande (Seguidores, Ganados 30 días, Guardados, Compartidos, Vistas, Facebook) con variación verde/roja; gráfica de barras doradas "Seguidores nuevos por día"; Top 5 por guardados y por compartidos; burbuja "Pregúntale a tus métricas" para chatear.

Incluye los estados vacíos (una ilustración pequeña + una frase + un botón) y una notificación de ejemplo: "Se desconectaron los discos, Mauricio".
```

### Prompts cortos para iterar
- «Simplifica: deja solo lo que un niño entendería en 3 segundos; quita todo texto de más de una línea.»
- «Haz el edificio más vivo: personajes con 2–3 poses, luces en las ventanas de los pisos que trabajan, nubes lentas.»
- «Versión celular: menú abajo con 5 íconos y el chat encima del menú.»
- «Muestra la animación de cuando llega algo nuevo a la Bandeja.»
- «Diseña "Mi cerebro": un cerebro de líneas luminosas que late, con el contador "Aprendió 23 cosas de ti", sin textos del MD.»
