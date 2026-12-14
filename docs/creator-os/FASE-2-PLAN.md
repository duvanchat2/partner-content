# Creator OS · Fase 2 (VPS) y diseño técnico

> Borrador para el equipo (13-12-2026). Documento vivo con el diagrama: https://claude.ai/artifact/Srviibhdanewb81K71tonz
> Lo pidió el plan del 20-nov («Lo que le pedimos a Dan»): diseñar la fase 2 con dominio, usuarios y acceso seguro por cliente, y decir cuánto toma.
> **No se construye hasta que se apruebe la fase 1** y haya un cliente real funcionando.

## Resumen

La fase 2 saca la plataforma de la cuenta de Claude del cliente y la lleva a un VPS de KENNY&CO, con dominio propio y un usuario por cliente. La oficina (los agentes que editan video y leen redes) sigue en el computador del cliente, conectada al servidor. Estimado: unas 8 semanas en 5 etapas.

- **Cliente:** entra a su subdominio (o dominio propio) con su correo, desde cualquier navegador o celular. Ve las mismas pantallas de hoy.
- **KENNY&CO:** panel para ver a todos los clientes, instalar uno nuevo e invitar partners.
- **No cambia:** pantallas, agentes, cerebro y contrato de datos. Solo cambia `co-motor.js` (y el plugin), que apuntan al API en vez del artefacto.
- **Decisión clave:** quién paga la IA del chat (ver «Costos»).

## Qué se mueve y qué se queda

| Pieza | Hoy (fase 1) | Fase 2 |
| --- | --- | --- |
| Pantallas | Artefacto en la cuenta del cliente | App web en el VPS, mismas pantallas |
| Base de datos | `ArtifactData` | PostgreSQL con el mismo contrato de datos |
| Archivos | Almacén del artefacto (tope ~5 MB útil) | Almacenamiento S3 (MinIO) en el VPS |
| Agentes rápidos del chat | `sample` con el plan del cliente | API de Anthropic desde el servidor |
| Meta | Servicio aparte (`metaos.kennypartnerclub.com`) | Se une al mismo servidor |
| Oficina: video y redes por navegador | PC del cliente | Se queda en el PC (video en servidor: opcional después) |
| Respaldos | Diario en el PC | Diario en el servidor + copia en el PC |

## Usuarios y seguridad

| Rol | Puede | Entra con |
| --- | --- | --- |
| Dueño | Todo en su plataforma; invitar a su equipo | Enlace mágico o Google |
| Equipo del cliente | Aprobar, pedir cambios, grabar; no borra ni cambia el cerebro | Invitación |
| Soporte KENNY&CO | Ver y arreglar cualquier cliente | Doble factor |
| Partner | Solo sus clientes | Doble factor |
| Oficina (PC) | Leer pedidos y escribir resultados de ese cliente | Llave del API revocable |

Reglas: seguridad por fila en la base; llaves cifradas que nunca llegan al navegador; registro de cambios; HTTPS; respaldo diario fuera del VPS con prueba de restaurar; el cliente puede descargar y borrar sus datos.

## Costos (elegir antes de la etapa 3)

| Opción | Cómo | A favor | En contra |
| --- | --- | --- | --- |
| A · La oficina hace todo | El chat deja el pedido y la oficina responde | Sin costo de API | El chat no responde al instante |
| B · Llave del cliente | El cliente pone su llave de Anthropic | Al instante; paga lo que usa | Paso técnico para el cliente |
| C · Incluido en el precio | KENNY&CO paga la API con topes | Lo más simple | Hay que medir el uso |

Recomendación: C con topes, tras medir 2–3 clientes en la etapa 3; A como respaldo.

## Etapas

1. **Servidor y base (semanas 1–2):** VPS, PostgreSQL con seguridad por fila, archivos, HTTPS, respaldos, API con el contrato de datos.
2. **Acceso y plataforma web (3–4):** login, roles, pantallas servidas desde el VPS, `co-motor.js` contra el API, migrar un cliente de prueba con su respaldo JSON.
3. **Oficina conectada y agentes del chat (5):** el plugin usa la llave del API; agentes rápidos desde el servidor; medir uso.
4. **Panel KENNY&CO y partners (6–7):** clientes, instalar, invitar, actualizar a todos, registro.
5. **Migración y cierre (8):** pasar clientes de la fase 1, dominios propios, guía de soporte.

## Decisiones del equipo

- [ ] Quién paga la IA del chat: A, B o C.
- [ ] Dominio: subdominio de KENNY&CO para todos o dominio propio para quien lo pague.
- [ ] ¿Alcanza el VPS de Hostinger? Faltan sus datos (CPU, RAM, disco) y acceso SSH.
- [ ] ¿Se migran todos los clientes de la fase 1 o esperan su renovación?
- [ ] ¿Las mejoras después de los 30 días se cobran aparte?
- [ ] ¿El partner ve los datos de sus clientes o solo instala y da soporte?

## Diseño técnico: login, base de datos y API

Principio: **el servidor guarda los mismos documentos que hoy guarda el artefacto, con las mismas rutas** (`clientes/{cid}/piezas/{id}`, `…/pedidos/{id}`, `…/vivo/{id}`). Pantallas, ronda y contrato no cambian.

### Piezas

| Pieza | Propuesta |
| --- | --- |
| API | FastAPI (como el taller y `meta_api`) en Docker |
| Base | PostgreSQL 16 con Row Level Security |
| Archivos | MinIO (S3) en el VPS |
| Tiempo real | SSE alimentado por `LISTEN/NOTIFY` |
| HTTPS / dominios | Caddy con certificados automáticos |
| Correo del login | Proveedor transaccional |

### Login

1. Enlace mágico de un solo uso (15 min) o Google.
2. Sesión en cookie `httpOnly` + `Secure`, 30 días, se renueva al usar.
3. `GET /v1/me` → clientes y rol.
4. Soporte y partners con doble factor (TOTP).
5. Oficina: llave `ofk_…` por cliente; el servidor guarda solo su hash; revocable.

### Tablas

| Tabla | Campos principales |
| --- | --- |
| `clientes` | `cid`, nombre, dominio, estado, partner, creado |
| `usuarios` | id, correo, nombre, doble factor, creado |
| `membresias` | usuario, cliente, rol (`dueno`, `equipo`, `soporte`, `partner`) |
| `documentos` | cliente, ruta, datos JSONB, versión, actualizado, actualizado_por |
| `archivos` | id, cliente, nombre, tipo, bytes, sha256, clave S3 |
| `llaves_api` | id, cliente, hash, nombre, permisos, creada, revocada |
| `secretos` | cliente, tipo (`meta`, `anthropic`), valor cifrado |
| `registro` | cliente, actor, acción, ruta, versión antes/después, fecha |
| `enlaces_login`, `sesiones` | hash del token, vence, usado |

- **RLS:** cada consulta fija `app.cid`; la política deja ver solo `cliente = current_setting('app.cid')`.
- **Versión:** cada escritura sube `version`; `if_version` distinto → **409** (igual que `ArtifactData`).

### API v1

| Método y ruta | Qué hace |
| --- | --- |
| `POST /v1/auth/enlace` · `GET /v1/auth/entrar` · `POST /v1/auth/salir` | Login |
| `GET /v1/me` | Persona, clientes y rol |
| `GET/PUT/PATCH/DELETE /v1/c/{cid}/docs/{ruta}` | Documento (PUT/PATCH con `if_version`) |
| `GET /v1/c/{cid}/coleccion/{ruta}?donde=campo:v1,v2&limite&cursor` | Listar con filtro y paginación |
| `GET /v1/c/{cid}/cambios` (SSE) | Cambios en vivo: ruta, versión, operación |
| `POST /v1/c/{cid}/archivos` · `GET /v1/c/{cid}/archivos/{id}` | Archivos con tope configurable |
| `POST /v1/c/{cid}/ia` | IA del chat con tope por cliente |
| `POST /v1/admin/clientes` · `…/invitar` · `…/importar` | Crear, invitar, importar respaldo JSON |
| `POST /v1/admin/clientes/{cid}/llaves` · `DELETE …/llaves/{id}` | Llaves de oficina |

Errores en español: 401, 403, 404, 409 (versión), 413 (archivo grande), 429 (tope de uso).

### Cambios en la plataforma y el plugin

- `co-motor.js`: adaptador que imita `window.claude.use('db')` (`collection().onSnapshot` por SSE; `doc().get/set/update` por API con `if_version`), `sample` → `/ia`, `assets.upload` → `/archivos`. Las pantallas no se tocan.
- Plugin: `ArtifactData` → llamadas al API con la llave de la oficina. Mismas rutas y pasos.
- Migración: `/creator-os:respaldo` ya exporta `{documentos: {ruta: datos}, archivos}`; `POST /admin/clientes/{cid}/importar` lo carga.

### Fuera de esta etapa

Video en el servidor, app móvil propia, pagos en línea.
