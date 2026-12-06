# Creator OS · servicio de Meta

Contenedor aparte en el VPS para conectar **Instagram y Facebook por la API oficial** (app de Meta «SocialDrop»).
La clave secreta de la app vive solo aquí. SocialDrop **no** se usa: solo su app de Meta.

## Qué hace
| Endpoint | Quién lo usa | Para qué |
|---|---|---|
| `GET /meta/connect?cid=…&k=…` | El cliente (botón «Conectar» de *Mis redes*) | Abre el permiso de Meta |
| `GET /meta/callback` | Meta | Recibe el permiso, detecta la página y el Instagram de **quien autorizó** y guarda el token cifrado |
| `GET /v1/{cid}/redes` | La oficina | Estado: `conectada` · `sesion_caida` · `sin_conectar` |
| `POST /v1/{cid}/publicar` | La oficina (solo piezas aprobadas) | Publica imagen, carrusel, reel, video, historia o texto. Devuelve `external_id` y `url` (permalink). No duplica (`id_pieza`) |
| `GET /v1/{cid}/metricas?red=` | La oficina | Seguidores + últimas publicaciones con alcance, guardados, compartidos, vistas y tiempo de reel |
| `POST /v1/{cid}/media` | La oficina | Sube un JPG, PNG, MP4 o MOV (máx. 1 GB) y devuelve su URL pública para publicar. Se borra a las `MEDIA_HORAS` (48 h) |
| `DELETE /v1/{cid}/redes/{red}` | La oficina | Desconectar = olvidar el token |
| `POST /interno/renovar` | Cron diario | Revisa los tokens; los inválidos pasan a `sesion_caida` |

Autenticación de la oficina: cabecera `X-CreatorOS-Key` = `HMAC(SERVICE_SECRET, "cliente:"+cid)`.
Se genera al instalar a cada cliente (`python -c "from meta_api.vault import service_key;print(service_key('SECRETO','cid'))"`) y se guarda en su `creator-os.env`.
Toda llamada a Meta lleva `appsecret_proof`. Los videos e imágenes deben ser **URL públicas https** (Meta los descarga).

## Instalar en el VPS (una vez)
1. `mkdir -p /opt/creatoros-meta && cp meta_api/env.example /opt/creatoros-meta/.env && chmod 600 /opt/creatoros-meta/.env` y llenar las claves.
2. Desde la raíz del repo: `docker compose -f meta_api/docker-compose.yml up -d --build`.
3. nginx: agregar `meta_api/nginx.example.conf` al `server {}` del dominio actual y `nginx -t && systemctl reload nginx`.
4. Probar: `curl https://TU-DOMINIO/creatoros-meta/salud` → `{"ok":true}`.
4b. Archivos: `mkdir -p /var/www/creatoros-media && chown 10001 /var/www/creatoros-media`, y en el Caddyfile, dentro del dominio:
   `handle_path /creatoros-media/* { root * /var/www/creatoros-media; file_server }`. En `.env`: `MEDIA_BASE=https://TU-DOMINIO/creatoros-media`.
5. Cron diario (crontab del VPS):
   `15 4 * * * curl -s -X POST -H "X-CreatorOS-Admin: <service_key de '__admin__'>" http://127.0.0.1:8800/interno/renovar`

## En la app de Meta (una vez)
- Inicio de sesión con Facebook → Configuración → URI de redirección OAuth válidas: `https://TU-DOMINIO/creatoros-meta/meta/callback`.
- Configuración → Básica: agregar el dominio. Activar «Requerir clave secreta de la app». Restablecer el token de cliente.
- Permisos que pide (todos están en la app): `instagram_basic`, `instagram_content_publish`, `instagram_manage_insights`, `pages_show_list`, `pages_read_engagement`, `pages_manage_posts` (los 6 que se piden a Meta; `business_management` no se pide, y solo se suma con `META_SCOPES` si una página dentro de un portafolio de empresa no aparece al conectar).
- **Para clientes sin rol en la app** hace falta acceso avanzado: verificación del negocio + revisión de la app. Mientras tanto, solo funcionan cuentas con rol (o el método por navegador).

## Pruebas
`pytest tests/test_meta_api.py` (Graph API simulada, sin red).

**Ojo:** si cambias el `.env`, recrea el contenedor (`docker compose -f meta_api/docker-compose.yml up -d --force-recreate`); `docker restart` no relee el archivo.
