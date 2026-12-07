# Meta App Review con SocialDrop · guion del video y notas del revisor

Reemplaza el guion de `META-APP-REVIEW.md` (que usaba Creator OS). Meta exige que el revisor pueda **probar la app**; SocialDrop (`https://app.socialdrop.online`) tiene su propio login, y Creator OS vive detrás de una cuenta de Claude que el revisor no puede usar.

La app de Meta es «SocialDrop» (App ID `941989468810083`). Los 6 permisos que se piden: `instagram_basic`, `instagram_content_publish`, `instagram_manage_insights`, `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`. **Sin** `business_management`.

Estado al 06-12-2026: el flujo ya funciona en producción (rama `meta-app-review`, commit `ae37b95`): Connect abre el diálogo oficial con los 6 permisos, se elige página e Instagram, publica de inmediato y programado.

## 1. Antes de grabar (lista)
1. **Anti-duplicados:** haz una publicación de prueba y comprueba que sale **una sola vez** en Instagram y en Facebook. Borra cualquier duplicado anterior.
2. **Cuenta de Facebook para el video:** la tuya o una dedicada, que administre la página y el Instagram profesional unido. **No uses la cuenta de otra persona sin su permiso.** Cierra la sesión de Facebook antes de grabar, para mostrar el inicio de sesión desde cero.
3. **Quita SocialDrop de esa cuenta:** Facebook → Configuración → Integraciones de negocios → SocialDrop → Eliminar. Así la pantalla de Meta muestra la **lista de permisos**, no «¿Continuar como…?». En SocialDrop, desconecta la página antes de empezar.
4. **Entra con la cuenta del revisor** (`app-review@socialdrop.online`) para que el menú sea el que verá Meta. Que el menú **no** muestre Inbox, Flows, Sequences, YT Comments, Debug Logs ni Competencia (esas funciones sugieren permisos que no pedimos).
5. **Interfaz en inglés:** abre `https://app.socialdrop.online/login?lang=en`.
6. **Imagen de prueba** sin personas ni marcas ajenas, y un texto neutro.
7. Resolución 1080p, sin notificaciones, sin otras pestañas con datos privados. Oculta la barra de marcadores.
8. **No muestres** claves, la contraseña de la cuenta del revisor, el App Secret ni el token de cliente.

## 2. Guion (3 a 5 minutos). Letreros en inglés sobre el video
| # | Qué se ve | Letrero | Permiso que demuestra |
|---|---|---|---|
| 1 | `app.socialdrop.online/login?lang=en`: iniciar sesión y ver el Dashboard | «SocialDrop: schedule and publish your own content, and see how it performs.» | — |
| 2 | **Integrations** → botón **Connect** de Facebook/Instagram | «The user starts Facebook Login from the app.» | — |
| 3 | Pantalla de Meta. **Que se vea la barra de direcciones** (`client_id` y `scope`) y la lista de permisos. Iniciar sesión, elegir la **página** y la **cuenta de Instagram**, **Continuar** | «The user logs in with Facebook, chooses their Page and Instagram account, and grants the permissions.» | `pages_show_list` |
| 4 | De vuelta en Integrations: página e **@usuario de Instagram** conectados, aviso «Page and Instagram account connected» | «The connected Page name and Instagram username are shown.» | `instagram_basic` |
| 5 | **New Post:** subir la imagen, escribir el texto, elegir **Instagram** y **Facebook** → **Publicar ahora** | «The owner creates the post and chooses where to publish it.» | — |
| 6 | Abrir la publicación en **Instagram** (mostrar que salió una vez) | «Published to the user's own Instagram account.» | `instagram_content_publish` |
| 7 | Abrir la publicación en la **página de Facebook** | «And to the user's own Facebook Page.» | `pages_manage_posts` |
| 8 | **Calendar / Queue:** programar otro post unos minutos adelante; mostrarlo en la cola y, cuando llegue la hora, publicado | «Owners can schedule their own posts.» | `instagram_content_publish`, `pages_manage_posts` |
| 9 | **Analytics → «Meta data (API)»:** alcance, guardados, compartidos y vistas de Instagram | «We read insights of the owner's own posts.» | `instagram_manage_insights` |
| 10 | **Analytics:** seguidores e interacciones de la página de Facebook | «Engagement of the owner's own Page.» | `pages_read_engagement` |
| 11 | **Integrations → Disconnect**; luego mostrar `Privacy`, `Terms` y la página de borrado de datos | «The user can disconnect at any time. Data deletion instructions are public.» | — |

**Consejos de edición:** sin cortes en el inicio de sesión de Facebook ni en la pantalla de permisos; acelera solo las esperas. Si una pantalla muestra datos de otra persona, difúmalos.

## 3. Textos del formulario de cada permiso (en inglés)
- **pages_show_list:** «After Facebook Login, we list the Pages the user manages so they can choose which Page to connect.»
- **instagram_basic:** «We read the username of the Instagram professional account linked to the chosen Page, to show which account is connected.»
- **instagram_content_publish:** «When the account owner creates or schedules a post in SocialDrop, we publish that exact image or video to their own Instagram account. Nothing is published without the owner creating or scheduling it.»
- **pages_manage_posts:** «When the Page owner creates or schedules a post, we publish it to their own Facebook Page.»
- **instagram_manage_insights:** «We read reach, saves, shares and views of the owner's own Instagram posts to show their performance in the Analytics screen.»
- **pages_read_engagement:** «We read followers and engagement of the owner's own Page and its posts to show their performance in Analytics.»

## 4. Notas para el revisor («Platform Settings» / instrucciones de prueba)
> **App:** SocialDrop is a scheduler for creators and small businesses. The owner connects their Facebook Page and linked Instagram professional account, creates or schedules posts, and sees how their own posts perform. Operator: CATTICOS S.A.S. Contact: soporte@socialdrop.online.
>
> **How to test:**
> 1. Open https://app.socialdrop.online/login?lang=en and sign in with the test account provided in the credentials field.
> 2. Go to **Integrations** and click **Connect**. Facebook Login opens: sign in with a Facebook account that administers a Page with a linked Instagram professional account, choose the Page and Instagram account, and grant the permissions.
> 3. Go to **New Post**, upload an image, write a caption, select Instagram and/or Facebook, and publish. Open the post to verify.
> 4. Go to **Calendar** or **Queue** to schedule a post for a few minutes ahead.
> 5. Go to **Analytics → Meta data (API)** to see the insights.
> 6. In **Integrations**, click **Disconnect** to remove the connection.
>
> **Permissions** are used only as described in each permission's justification. The same Meta app is also used by Creator OS, another product of the same operator (see https://socialdrop.online), to publish content its customers approve and to read their own insights. It uses the same six permissions for the same purposes.
>
> **Test Page and Instagram account:** we can add the reviewer as a tester of the app, or provide a test Facebook Page with a linked Instagram professional account on request.
>
> Privacy policy: https://legal.socialdrop.online/legal/privacy · Terms: https://legal.socialdrop.online/legal/terms · Data deletion: https://legal.socialdrop.online/legal/data-deletion

**La contraseña de la cuenta del revisor va solo en el campo de credenciales del formulario de Meta**, nunca en este documento ni en el chat. Está en el servidor de SocialDrop: `/root/socialdrop-review-account.txt`.

## 5. En la consola de Meta, antes de enviar
1. **Revisión de la app → Permisos y funciones:** pide los 6 permisos, cada uno con su texto y el video.
2. **Verificación (en «Revisar»):** mira si pide la verificación de acceso como proveedor tecnológico (la app también sirve a clientes de Creator OS). El negocio ya está verificado.
3. **Datos de uso:** responde el cuestionario de manejo de datos (dónde se guardan los tokens: cifrados en nuestro servidor; quién accede; cómo se borran).
4. **Configuración básica:** política, términos y borrado de datos en `legal.socialdrop.online` (ya puestos), correo `soporte@socialdrop.online`, icono y categoría.
5. **No actives** «Requerir clave secreta de la app» hasta confirmar que SocialDrop manda `appsecret_proof` en todas sus llamadas (ya lo hace desde el commit de la T6) y tras la prueba en vivo.
6. Si las métricas de la página de Facebook salen vacías en el video (escena 10), decide entonces si pedir también `read_insights`. Si no, la escena muestra seguidores y las reacciones, comentarios y compartidos de cada publicación.

## 6. Si Meta rechaza
Lee el motivo exacto, corrige solo eso y vuelve a enviar. Los rechazos comunes: el revisor no pudo reproducir un paso, el video no muestra el diálogo de permisos completo, o el texto de un permiso no coincide con lo que se ve en el video.
