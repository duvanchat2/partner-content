> **Desactualizado (06-12-2026).** Ese guion usaba Creator OS, y el revisor de Meta no puede entrar a su plataforma. El vigente, con SocialDrop, está en [`META-APP-REVIEW-SOCIALDROP.md`](META-APP-REVIEW-SOCIALDROP.md). La lista del VPS de este archivo sigue valiendo para Creator OS.

# Meta · lista del VPS y guion del video de App Review

Fase A, punto 4 de `PLAN-SIGUIENTE.md`. Se usa en la Fase C. El servicio está en `meta_api/` (ver su `README.md`) y la app de Meta es la de «SocialDrop».

**Regla:** ninguna clave pasa por el chat, el repo ni la base. Duvan las pega directo en el VPS o en `creator-os.env` de su PC. La única que va en la base es la **clave del enlace** (`connect_key`), que solo abre el permiso de Meta.

## 1. Lo que hay que hacer en el VPS (en orden)
| # | Paso | Quién | Cómo se comprueba |
|---|---|---|---|
| 1 | Comprobar si el servicio ya corre | Claude con Duvan | `curl https://metaos.kennypartnerclub.com/creatoros-meta/salud` → `{"ok":true}`. Si no responde, seguir el `README.md` de `meta_api/` (pasos 1–4b). |
| 2 | Llenar `/opt/creatoros-meta/.env` (`chmod 600`) con `META_APP_ID` y `META_APP_SECRET` (Meta → la app → Configuración → Básica) | Duvan | El archivo existe y no está en el repo |
| 3 | Generar en el VPS `TOKEN_KEY` y `SERVICE_SECRET` (los comandos están en `env.example`) | Duvan | — |
| 4 | `META_REDIRECT_URI=https://metaos.kennypartnerclub.com/creatoros-meta/meta/callback`, `MEDIA_BASE`, `LEGAL_CORREO`, `LEGAL_EMPRESA` | Duvan | — |
| 5 | **Permisos:** el servicio ya pide solo los 6 (sin `business_management`). Si el VPS tiene `META_SCOPES` en el `.env`, quítalo o déjalo con exactamente esos 6. | Duvan | El enlace «Conectar» pide solo 6 permisos |
| 6 | Recrear el contenedor: `docker compose -f meta_api/docker-compose.yml up -d --force-recreate` | Duvan | `/salud` responde |
| 7 | Carpeta de archivos públicos (`/var/www/creatoros-media`) y su ruta en el servidor web | Duvan | Un archivo de prueba abre por https |
| 8 | Cron diario de `/interno/renovar` | Duvan | `crontab -l` |
| 9 | En la app de Meta: URI de redirección (paso 4), dominio, «Requerir clave secreta de la app» y las 3 páginas legales: `…/creatoros-meta/legal/privacy`, `…/legal/terms`, `…/legal/data-deletion` | Duvan | Las 3 abren y muestran el correo real |
| 10 | Duvan con rol de administrador o probador en la app, y su Instagram como cuenta profesional unida a su página de Facebook | Duvan | — |

### Clave del cliente de prueba (`duvan`) y clave del enlace (D8)
En el VPS, desde la carpeta del repo:
- **Clave de servicio** (la usa la ronda, nunca va a la base):
  `set -a; . /opt/creatoros-meta/.env; set +a; python3 -c "import os;from meta_api.vault import service_key;print(service_key(os.environ['SERVICE_SECRET'],'duvan'))"`
  Duvan la pega en `creator-os.env` de su PC: `CREATOROS_META_URL=https://metaos.kennypartnerclub.com/creatoros-meta` y `CREATOROS_META_KEY=<clave>`.
- **Clave del enlace** (D8): lo mismo con `connect_key` en vez de `service_key`. Con ella, el agente local escribe en `clientes/duvan` el campo `meta_conectar = <CREATOROS_META_URL>/meta/connect?cid=duvan&k=<clave del enlace>`.
- **Comprobar:** en Mis redes, Instagram dice «Conectar con Meta»; al tocarlo abre el permiso de Meta; al volver, la siguiente ronda marca `conectada` con `fuente: "api"`.

### Decisiones para Duvan
- **`business_management`:** recomiendo no pedirlo. Solo hace falta si tu página de Facebook está dentro de un portafolio de empresa y no aparece al conectar. Si pasa eso, se agrega y se muestra en el video.
- **Verificación del negocio:** Meta la pide para el acceso avanzado (clientes sin rol en la app). Se hace en el Business Manager con los documentos de la empresa; puede tardar días, así que conviene empezarla ya.

## 2. Guion del video de App Review
**Formato:** grabación de pantalla, 1080p, de 3 a 5 minutos, sin cortes en el inicio de sesión. La plataforma está en español: activa los subtítulos en inglés o pon un letrero en inglés en cada escena (Meta revisa en inglés). Nada de claves en pantalla.
**Antes de grabar:** pasos 1–10 hechos, una pieza de prueba aprobada en la Bandeja (una imagen sencilla) y **el «sí» de Duvan** para publicarla en su Instagram y su página (es una publicación real; se puede borrar después desde Instagram).

| Escena | Qué se ve | Letrero en inglés | Permiso que demuestra |
|---|---|---|---|
| 1 | La plataforma de Creator OS abierta en el navegador, con la URL visible | «Creator OS: content platform for creators. The owner manages their own accounts.» | — |
| 2 | Mis redes → Instagram → «Conectar con Meta» | «The user starts Facebook Login from the platform.» | — |
| 3 | La pantalla de Meta: iniciar sesión, elegir la página y la cuenta de Instagram, ver la lista de permisos y aceptar | «The user grants the permissions and selects their Page and Instagram account.» | `pages_show_list` |
| 4 | Vuelve a la plataforma: «Conectada» con el @usuario de Instagram y el nombre de la página | «We show the connected Instagram username and Page name.» | `instagram_basic`, `pages_show_list` |
| 5 | Bandeja: la pieza aprobada, con su texto e imagen; se toca Aprobar | «Nothing is posted without the owner's approval.» | — |
| 6 | Calendario: la pieza pasa a «Publicado» con su enlace. Se abre el enlace: la publicación en Instagram | «Approved content is published to the user's Instagram account.» | `instagram_content_publish` |
| 7 | Lo mismo en la página de Facebook | «And to the user's Facebook Page.» | `pages_manage_posts` |
| 8 | Métricas: seguidores, alcance, guardados y compartidos de Instagram; Ganadores | «We read insights so the owner sees what works.» | `instagram_manage_insights` |
| 9 | Métricas de la página de Facebook | «Page engagement for the owner's own Page.» | `pages_read_engagement` |
| 10 | Mis redes → Desconectar; se ve «Sin conectar» y la página de borrado de datos | «The user can disconnect at any time; tokens are deleted.» | — |

### Textos para el formulario (uno por permiso, en inglés)
- **instagram_basic:** «We read the username and profile of the Instagram professional account the user connects, to show which account is linked and to attach insights and posts to it.»
- **instagram_content_publish:** «After the account owner approves a post inside Creator OS, we publish that exact image, carousel or reel to their own Instagram account. Nothing is published without explicit approval.»
- **instagram_manage_insights:** «We read reach, views, saves, shares and follower counts of the owner's own posts to show their performance dashboard.»
- **pages_show_list:** «We list the Pages the user manages so they can choose the Page linked to their Instagram account.»
- **pages_read_engagement:** «We read engagement of the owner's own Page posts for their performance dashboard.»
- **pages_manage_posts:** «After approval in Creator OS, we publish the approved post to the owner's own Facebook Page.»

**Instrucciones para el revisor:** usuario de prueba con rol en la app, el link de la plataforma y los pasos de las escenas 2 a 10. Se escriben cuando el paso 10 esté hecho.

## 3. Qué falta para grabar (depende de la Fase B)
- Escena 6: la ronda ya publica por la API (`SKILL.md`, «Redes por API oficial»), pero nunca se probó en real. Hay que probarla con el «sí» de Duvan antes de grabar.
- Escenas 8 y 9: Métricas y Ganadores deben mostrar los datos reales (pedido 4 de `PEDIDOS-CODEX.md`).
- Escena 10: comprobar que «Desconectar» llama al servicio y borra el token.
