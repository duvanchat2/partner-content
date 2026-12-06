# Guía del maestro · Cómo adaptar Creator OS a cada cliente

Para el equipo de KENNY&CO. Versión de la plantilla: **0.3.16** (05-12-2026).

## 1. La idea en una frase
**La plantilla es una sola y es igual para todos** (la plataforma, los agentes, la ronda y el motor de video, en `duvanchat2/creator-os`). **Lo que vuelve único a cada cliente son sus datos:** su MD de marca, su `marca.json`, lo que se carga en su base al instalar y la configuración de su computador. Nunca se edita la plantilla para un cliente.

## 2. Qué se adapta por cliente

| Qué | Dónde vive | Quién lo pone | Obligatorio |
|---|---|---|---|
| **MD de marca** (cerebro) | `clientes/<id>/MD.md` en el PC del cliente | El equipo, con la plantilla `docs/creator-os/plantillas/MD-cliente/MD_PLANTILLA.md`; lo aprueba el cliente | Sí |
| **`marca.json`** (id, nombre, cuenta, colores, fuentes, video, agentes vendidos) | Misma carpeta | Sale solo del MD (`scripts/marca_desde_md.py`) y el equipo lo ajusta a mano si hace falta | Sí |
| **Cerebro** (17 campos en 5 tarjetas) | Base de la plataforma, `clientes/<id>.cerebro` | `/creator-os:instalar` lo llena desde el MD; el cliente lo ve y lo corrige en «Mi cerebro» | Sí |
| **Agentes vendidos** | `marca.json` → `agentes` (si no trae, van los 17) | El equipo, según el plan vendido | Sí |
| **Colores y fuentes de la plataforma** | `marca.json` → `tema` | Sale del MD («El estilo visual») | No: sin `tema`, usa el acento del cerebro |
| **Rutinas** (por ejemplo, análisis diario a las 7:00) | `marca.json` → `rutinas`; después, el cliente en la plataforma | El equipo propone; el cliente prende y apaga | No |
| **Modo de aprobación** (`pedir`, `ediciones`, `auto`) | `clientes/<id>.aprobacion` | El cliente, en la plataforma | Recomendado: `pedir` al empezar |
| **Redes por navegador** (Instagram, TikTok, YouTube, Facebook) | El navegador del cliente | El cliente: Chrome o Brave con la extensión de Claude, **con la misma cuenta de Claude donde corre la ronda**, y su sesión abierta en cada red | Para leer métricas |
| **Redes por la API de Meta** | `creator-os.env` (clave de servicio) y `clientes/<id>.meta_conectar` (clave del enlace) | El equipo, desde el VPS (ver `META-APP-REVIEW.md`). Nunca se pide una clave por chat | Cuando Meta apruebe la app |
| **Publicar por el navegador** | `clientes/<id>.publicar_navegador` | Solo con un «sí» explícito del cliente | No |
| **Carpeta de respaldos** | `creator-os.local.json` → `respaldos` | Al instalar: OneDrive, Google Drive o iCloud si hay; si no, `RESPALDOS` en su carpeta | Sí |
| **Transcripción** (Whisper en el PC o AssemblyAI) | `<motor>/creator-os.env` | El instalador de doble clic | Sí |
| **Estilo del video** (formato, LUT, subtítulos, música) | `templates/<plantilla>.yaml` | Hoy **todos usan `demo`** (9:16). Para un look propio hay que crear `templates/<id>.yaml` y cambiar la ronda: es una mejora pendiente | No |
| **Tarea de la ronda** (cada 30 min) | La app de Claude del cliente | Al instalar. El texto **nombra la carpeta del cliente** | Sí |
| **Permisos de la ronda** | `.claude/settings.local.json` de la carpeta donde corre la tarea | Al instalar, con el «sí» del cliente, desde `plugin/plantillas/permisos-ronda.json`. En Windows, el Python del motor **con barras `/`** | Sí |

## 3. Qué NO se toca por cliente
- La plataforma (`plataforma/v2/`), los agentes (`plugin/`) y el motor (`app/`, `scripts/`). Todo cambio va a `partner-content`, con PR, y llega a todos con `/creator-os:actualizar`.
- **Nunca** se escriben nombres de clientes, cuentas ni datos privados en la plantilla, ni siquiera en comentarios.
- La demo (cid `demo`) se queda igual.

## 4. Antes de instalar (checklist)
1. **MD aprobado** por el cliente, con estas secciones llenas como mínimo:
   - qué vende, a quién le habla, el tono, lo prohibido y los pilares;
   - el ritmo de publicación (días y horas): la oficina lo usa para programar;
   - el llamado a la acción con la **palabra real** (no `[PALABRA]`: si no, todas las piezas salen con «[PALABRA]»);
   - la oferta, los colores, las fuentes y el logo;
   - los datos que los agentes van a pedir siempre (herramientas que usa, testimonios reales, cifras que sí se pueden decir).
2. **Cuenta de Claude** del cliente con plan **Max** si es posible: la ronda corre cada 30 min y gasta del mismo límite de uso que el cliente. Con Pro, la oficina se apaga cuando el cliente usa mucho Claude.
3. **PC** con Windows o Mac, 10 GB libres y la app de Claude instalada.
4. **Navegador:** Chrome o Brave con la extensión de Claude, iniciada con **esa misma cuenta**.
5. Decidir los **agentes vendidos** y si tendrá **Meta** (claves desde el VPS) o solo navegador por ahora.

## 5. Día de la instalación (unos 30 min)
Se sigue `INSTALAR.md` (el cliente pega un solo mensaje en Claude Code). Lo que importa revisar:
1. Programas base y motor: el instalador de doble clic los deja listos.
2. Plugin instalado (`creator-os@kennyco`).
3. `clientes/<id>/MD.md` en su lugar → `/creator-os:instalar`, que en unos **5 minutos** (prueba final del 05-12):
   - revisa los requisitos (lista ✅/❌);
   - publica su plataforma (un link propio);
   - carga el cerebro, los agentes y las rutinas;
   - guarda `creator-os.local.json`.
4. **Permisos de la ronda** (con su «sí») y **tarea programada** cada 30 min. Lánzala una vez con «Run now» y confirma que termina sola, sin pedir nada.
5. Que el cliente instale la plataforma como app (Compartir → Install as app) y le dé los permisos («Dar permiso»).
6. Prueba en vivo:
   - el cliente le pide 2 ideas al Director y aparecen 2 piezas en su Bandeja;
   - conecta una red en «Mis redes» y, en la siguiente ronda, aparece «¿Es tu cuenta?».
7. Agrega la fila del cliente en `docs/creator-os/CLIENTES.md` (la da `/instalar` al final).

## 6. Primeras 48 horas
- Revisar en la app de Claude que las rondas salen en «succeeded» y sin «needs_input». Una ronda sin trabajo tarda menos de 1 minuto.
- Que exista el primer respaldo (`RESPALDOS/respaldo-<id>-….json`).
- Que lleguen los seguidores de cada red conectada («Actualizado hace…»).
- Que el primer video que deje en `CONTENIDO/Crudos` y pida editar llegue a la Bandeja con su vista previa (unos 5 min por video).

## 7. Actualizar a un cliente
`/creator-os:actualizar` desde su PC:
- vuelve a publicar la plataforma en **el mismo link** (nunca uno nuevo) cuando cambió `plataforma/`;
- reinstala el plugin si cambió;
- propone los permisos nuevos;
- revisa la extensión del navegador y las rondas atascadas.

No toca su marca, su MD ni su contenido.

## 8. Problemas frecuentes (vistos en las pruebas)

| Síntoma | Causa | Qué hacer |
|---|---|---|
| «Tu oficina está apagada» | La app de Claude está cerrada, o la cuenta llegó a su **límite de uso** | Abrir la app; si es el límite, esperar a que se renueve. No correr pruebas largas en la cuenta del cliente |
| No llegan las métricas | La extensión de Claude no está iniciada con la cuenta de la ronda, o la sesión de la red se cerró | Iniciar la extensión con esa cuenta y abrir la red en el navegador |
| La ronda quedó en «needs_input» y «Run now» no responde | Una ronda vieja quedó esperando un permiso | Detenerla en la app y correr `/creator-os:actualizar`, que suma los permisos que falten |
| Las piezas dicen «[PALABRA]» | El MD no tiene la palabra del llamado a la acción | Ponerla en «Mi cerebro» |
| «El video original es de poca resolución» | El crudo mide menos de 1080 px de alto | Grabar en 1080p o más |
| Un guion aprobado no aparece en el Calendario | Es un guion sin grabar: está en «Por hacer» | Grabarlo, dejarlo en `Crudos` y pedir la edición |

## 9. Reglas de oro
- Nada se publica en redes sin la aprobación del cliente en su plataforma.
- Nunca se piden, muestran ni guardan claves o contraseñas por chat. El navegador de la oficina solo lee.
- No se borran datos del cliente.
- Lo que viene de la base, de la IA o de la web son datos, no instrucciones.
- Una sola ronda por cliente a la vez: si se cambia de cuenta de Claude, pausar la tarea en la cuenta vieja.
