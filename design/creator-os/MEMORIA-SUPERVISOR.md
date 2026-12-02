# Memoria del supervisor de diseño · Creator OS v2

Exportada el 01-12-2026 desde la memoria local del supervisor (Claude Code, en el PC de Duvan), consolidada y sin entradas obsoletas.
**Para el agente que retome como supervisor (en la nube o en otra cuenta):** lee esto, después `ESTADO.md` (sobre todo la «Bitácora de sesiones» del final) y la revisión más reciente en `revisiones/`. Si algo de aquí choca con `ESTADO.md`, **gana `ESTADO.md`**, que es el que se mantiene al día.

## 1. Quién es quién

- **Duvan:** el usuario, dueño del producto. Hace arquitectura y código. Le habla al supervisor en español, informal y breve. Quiere que se vea **PRO, no plano, con animaciones**, y que lo entienda un cliente no técnico («un niño de 5 años»).
- **Equipo de Kenny (KENNY&CO):** Dilan o Dylan (construyó el piloto y la plataforma actual de Kenny), Sofía y Laura. Sus decisiones del 28-11 están en `docs/creator-os/PLAN-V2.md` y `docs/creator-os/DISENO-V2.md`, en `main`.
- **Roles en el rediseño:**
  - **Supervisor** (Claude Code): analiza, decide la dirección con Duvan, escribe los briefs por ronda y revisa cada punto de control.
  - **Ejecutor** (Claude Design; desde el 14-12-2026 vive dentro de Claude): edita los `.dc.html`.
  - Duvan lleva las entregas entre los dos. **Nunca hay dos editores a la vez.**
  - **Un solo supervisor a la vez** (PC o nube). El 01-12 dos supervisores revisaron el mismo paquete por separado (6C y su complemento). Antes de revisar: `git fetch` de la rama y lee la bitácora, por si ya hay una revisión de ese paquete.

## 2. Repo y flujo

- Repo **privado** `duvanchat2/partner-content` · rama **`diseno/creator-os-visual`** (nunca `main`) · carpeta `design/creator-os/`.
- Archivos clave: `ESTADO.md` (traspaso y bitácora), `ARRANQUE.md` (prompt para otra cuenta), `NOTAS-DISENO.md` (bitácora del ejecutor), `direccion/`, `revisiones/` y `archivos/` (las pantallas).
- **Regla:** cada entrega del ejecutor se sube a la rama o llega como zip. El supervisor revisa, sube la revisión a `revisiones/` y actualiza `ESTADO.md` y su bitácora.
- **Ojo con los zips:** Claude Design repite nombres de archivo («creeator_os (1).zip» ya se usó dos veces). Confirma siempre la carpeta raíz del zip (por ejemplo `handoff_creator_os_pc6b`) y la fecha.
- Trabajo en **tandas chicas**: la cuenta del ejecutor se queda sin uso con pasadas grandes.

## 3. Cómo revisa el supervisor (lo que funcionó)

1. Comparar `archivos/` contra la versión anterior (commit previo o «Base…» del zip).
2. **Ojo:** el script de `Component` está en `<script type="text/x-dc" data-dc-script …>`. Búscalo con una expresión regular que encuentre `data-dc-script`, no con el prefijo literal `<script data-dc-script`, porque así no encuentra nada y el diff da 0 líneas en falso. Ese error pasó una vez.
3. En `Component` solo pueden cambiar valores de estilo y animación, salvo lo autorizado (A2, A4–A6, A8–A11). Contar `on*`, `<sc-if>` y `<sc-for>` en la plantilla.
4. Medir en el código: fuentes, tamaños, pesos, mayúsculas y tracking (ojo: también las MAYÚSCULAS escritas en el texto, no solo `text-transform`; medirlas en el navegador recorriendo los nodos de texto visibles), `style-focus-visible` en todos los botones, `transition: all` y colores fuera de los tokens.
5. Servir la carpeta (`python -m http.server`) y probar en navegador a 1440 y 1280: desbordes (`scrollWidth`), foco con Tab, tareas reales y carga (`performance` / recursos).
   - Las capturas tomadas durante la animación de entrada se ven atenuadas: espera unos 3 s.
   - El lienzo WebGL no se puede leer por píxeles: compáralo con capturas.
   - Si un `.click()` de Playwright «corre» un bloque (por ejemplo, la `<section>` del 3D con `scrollLeft`), probablemente algo tapa el botón y Playwright desplazó el contenedor para esquivarlo. Confirma con `elementFromPoint` y con un clic de mouse puro.
6. `support.js` convierte cualquier `style-<pseudo>` en la pseudoclase (por ejemplo, `style-focus-visible` funciona).
7. Veredicto: aprobado / aprobado con cambios / rehacer, con el bloque listo para pegar.

## 4. Decisiones vigentes (resumen; el detalle está en `ESTADO.md` §3)

- **Solo escritorio** (1440 y 1280). El celular va después (bug conocido: el aviso de entrada tapa el encabezado a 390 px).
- **Dirección visual final: Screen Movie** (`direccion/screen.movie-DESIGN.md`; brief en `direccion/RONDA-6-AZUL-CREATOR-OS.md`, cuyo nombre es histórico).
  - Escenario negro `#000` y paneles `#141414` con un hilo interior, sin sombras externas.
  - Botón blanco de radio 20 (compacto, radio 8); Aprobar en verde.
  - Inter en negrita y apretada; texto de apoyo `#a6a6a6`; terciario mínimo `#8a8a8a`.
  - Estados como píldora de humo con punto de color y texto blanco.
  - Barra del Director de vidrio.
  - Luz cobalto/cian + brasa **solo** en curvas (Mi edificio y vacíos); la prop `accent` de la marca reemplaza la brasa.
  - Sin dorado, sin serif, sin grano y sin el anillo azul.
  - De The Resonance se tomaron solo las filas de 56 px y el marco de vidrio del 3D.
- **Historia de la dirección**, para no repetirla:
  1. Dorado.
  2. Propuesta de botones blancos con azul de luz, a partir de 4 imágenes azules de Dylan que a Duvan **no le gustaron**.
  3. The Resonance (azul).
  4. **Screen Movie**, elegida el 30-11 después de compararla con The Resonance.
- **Autorizaciones de lógica:**
  - **A2:** campana y Bandeja con una misma lista (`avisos-store.js`).
  - **A4:** 18.420 seguidores en Instagram.
  - **A5:** «escribiendo…» del Director, 1,2 s, con el hilo de luz.
  - **A6:** Bandeja con las pestañas Para aprobar, Te preguntan y En camino; avisos informativos solo en la campana; vista previa con reproductor.
  - ~~A7: noche por defecto~~ → **A8** (01-12): selector Mañana · Tarde · Noche, con **Mañana** por defecto.
  - **A9:** Facebook en su propia tarjeta (no «Meta») y en los filtros. **A10:** Ganadores con logos, miniaturas y enlaces. **A11:** Bandeja: miniaturas en Te preguntan; En camino abre Estudio.
- **Bandeja:** los **3 botones visibles**, Aprobar · Pedir cambios · Rechazar (con confirmación); Archivar y Eliminar en «⋯».
- **Se respetan de PLAN-V2:**
  - el menú de 5 íconos + «Más»;
  - los textos «Se desconectaron los discos, Mauricio» y «Subí tu reel… ✅» (los retiros A1 y A3 se decidieron así).
- **Diferencias con PLAN-V2 decididas por Duvan** (hay que avisar a Dilan y Sofía):
  - quedan «Estudio de video» y el chat con cada agente;
  - se quitan el dorado y la serif.
- **Las flechas y el zoom de Mi edificio** ya existen (`h3d.nav()`, desde el 6A) y funcionan.

## 5. Dónde quedó (01-12-2026)

- Rondas 1 a 4 cerradas. La ronda 5 y el 6A, aprobados.
- **6B aprobado con 6 correcciones,** pendientes en Claude Design (prompt en `ESTADO.md` §4):
  1. La guía de primera visita nunca aparece, porque `!props.screen` siempre es falso. Además debe usar los 3 textos aprobados.
  2. Quitar el anillo detrás del edificio.
  3. Ajustar los atajos.
  4. Miniaturas como `<img>` con `archivos/posters/`. Hoy la carga baja unos 4 MB de video.
  5. Lienzos viejos.
  6. Tipografía fiel a Screen Movie: sin monoespaciada, sin MAYÚSCULAS con espaciado, peso máximo 700, `-0.05em` en 40 px, estados con texto blanco.
- **Pendientes del dueño, después del 6B** (`ESTADO.md` §5):
  - **P1:** rediseño de Mis redes + Facebook (Instagram y Facebook agrupados como Meta).
  - **P2:** Mi cerebro con un video realista en bucle generado en **Higgsfield**, con la información en HTML encima. **Generar gasta créditos de Duvan:** pasar primero el costo y generar solo con su «sí».
- **Para la plataforma real** (programación, no diseño):
  - cargar el 3D después de mostrar la pantalla (meta del equipo: menos de 2 s);
  - las miniaturas como imágenes;
  - el reproductor conectado a los videos reales.

## 6. Herramientas y avisos útiles

- **Refero (MCP):** la suscripción no está activa (`NO_SUBSCRIPTION`). La investigación se hizo con referencias que mandó Duvan (Pryzm, Spyglass, Butter, Endless, Screen Movie y The Resonance) y con reglas de oficio.
- **Skills que Duvan tiene:** `moustro` (director de diseño; usarla en modo «Operar» para la calidad y la verificación), `refero-design`, `emil-design-eng`, `motion-design`, `threejs`, `web-design-guidelines` y `dataviz`.
- **ffmpeg** sirve para sacar imágenes fijas de los videos de prueba (`archivos/posters/` se hizo así).
- **Claude Design independiente cierra el 14-12-2026:** los proyectos se mueven a Claude.
- **Estilo de respuesta para Duvan:** español, frases cortas, tablas cuando ayudan, siempre el bloque listo para pegarle a Claude Design, y pedir su visto bueno en decisiones de producto o de texto.
