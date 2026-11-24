# Creator OS · Diseño de la Fase 2 (VPS con dominio y un usuario por cliente)

> Entregable 2 de lo que el PDF «Plan Creator OS» le pide a Dan: **dominio, usuarios y acceso seguro por cliente**.
> Versión 0.1 · 24-11-2026. Las cifras de tiempo son estimaciones iniciales; las de costo quedan **por confirmar**.

## 1. Qué pide el PDF

- Plataforma con **dominio** y **usuario por cliente**.
- Se pasa **lo mismo de la Fase 1, ya probado**.
- Es la **base para que los partners la instalen** (en 3 o 4 meses, con membresía).

## 2. Qué cambia frente a la Fase 1

| Pieza | Fase 1 (hoy) | Fase 2 |
|---|---|---|
| Plataforma | Artefacto de Claude publicado desde la cuenta del cliente | La **misma página**, servida en un dominio, con login |
| Datos (calendario, pedidos, cerebro) | Base de datos del artefacto, en Claude | Base de datos propia en el VPS, **separada por cliente** |
| Agentes de texto | Responden con el Claude del cliente (permiso `sample`) | Responden con una clave de IA (ver decisión 1) |
| Edición de video | Motor en el computador del cliente, que tiene que estar prendido | Motor en el VPS: **el computador del cliente ya no tiene que estar prendido** |
| Ronda de la oficina | Tarea programada de Claude Code en el computador del cliente | Trabajo programado en el VPS |
| Instalación | `/instalar` en la cuenta del cliente | Crear el cliente en un panel: 10 minutos, sin tocar su computador |

**Principio:** el **contrato de datos** (`CONTRATO-DATOS.md`) no cambia. La plataforma solo cambia la capa que guarda y lee (`store` en el HTML): en vez de la base de datos del artefacto, llama a la API del VPS. Así la Fase 2 es «lo mismo de la Fase 1» y no una plataforma nueva.

## 3. Cómo queda armado

```
cliente.creatoros.<dominio>            (un subdominio o una ruta por cliente)
        │  HTTPS (certificado automático)
   ┌────▼─────────────────────────────────────────────┐
   │ Caddy (entrada, HTTPS)                          VPS │
   │   ├─ Plataforma (el mismo HTML de la Fase 1)        │
   │   └─ API (FastAPI: el taller partner-content)       │
   │        ├─ /auth   login y sesiones                  │
   │        ├─ /datos  el contrato de datos, por cliente │
   │        ├─ /agentes  llama a la IA con el MD         │
   │        └─ /render, /transcribe, /recetas  (ya existen)
   │   Postgres  (una sola base, aislada por cliente)    │
   │   Videos    /data/clientes/<id>/  (Crudos, Listos)  │
   │   Worker    ronda: pedidos → motor → resultado      │
   └──────────────────────────────────────────────────┘
```

- **Se reutiliza:** el taller (`app/`: render, transcripción, recetas, trabajos en segundo plano, `DEPLOY.md` con Docker), la plataforma, el plugin de agentes (`equipo.json`), la plantilla del MD y la ficha Clips.
- **Se construye:** login, API de datos por cliente, llamada a la IA desde el servidor, subida de videos y el worker de la ronda.

## 4. Usuarios y acceso seguro

**Roles**

| Rol | Ve | Puede |
|---|---|---|
| Dueño (cliente) | Solo su marca | Usar la plataforma, aprobar, editar su cerebro |
| Equipo KENNY&CO | Sus clientes | Instalar, cargar el MD, dar soporte los 30 días |
| Partner (futuro) | Solo los clientes que instaló | Lo mismo que el equipo, pero con sus clientes |
| Administrador | Todo | Crear partners, ver estado del servidor |

**Cómo se entra**
- Login con **enlace mágico al correo** o con **Google**. **Sin contraseñas guardadas** por nosotros.
- El equipo y los partners usan además **segundo factor** (código de app).
- Sesiones con vencimiento y cierre de sesión en todos los dispositivos.

**Reglas de seguridad**
- HTTPS obligatorio; el servidor solo expone los puertos 80 y 443; SSH solo con llave.
- **Claves y tokens** (IA, AssemblyAI, redes) **cifrados** en la base de datos, nunca en el código ni en el HTML.
- Las instrucciones de los agentes viven en el servidor: **el cliente ya no puede verlas en el código de la página** (esto resuelve «proteger el método» mejor que la Fase 1).
- Registro de quién entró y qué cambió.
- Copia de seguridad diaria de la base de datos y de los MD, fuera del VPS.

## 5. Separar los datos de cada cliente

- **Una sola base Postgres** con una columna `cliente_id` en cada tabla, y **seguridad por fila** (Row Level Security): aunque haya un error en el código, una consulta no puede devolver filas de otro cliente.
- **Videos:** carpeta propia por cliente (`/data/clientes/<id>/`), y los enlaces de descarga **firmados y con vencimiento**.
- **Un partner** tiene un `partner_id`; sus usuarios solo ven los clientes con ese `partner_id`.
- **Prueba obligatoria** antes de abrir: un test automático que entra como cliente A e intenta leer datos del cliente B; tiene que fallar.

## 6. Cómo se pasa un cliente de la Fase 1 a la Fase 2

1. Se exporta su base de datos del artefacto (`clientes/<id>` y sus subcolecciones) con la herramienta de artefactos: es el mismo contrato de datos.
2. Se importa al VPS con un script: mismo formato, ahora con su `cliente_id`.
3. Se suben sus videos de `CONTENIDO/` a su carpeta del VPS.
4. Se le crea su usuario y se le manda el enlace.

Tiempo estimado por cliente: **menos de 1 hora** (por medir en la primera migración).

## 7. Decisiones abiertas (con recomendación)

1. **¿Quién paga la IA de los agentes?** En la Fase 1 la paga el plan de Claude del cliente. Desde un servidor no se puede usar ese plan: hace falta una **clave de API**.
   - **Recomendación:** cada cliente crea **su propia clave de API** y la carga en su panel (queda cifrada). Kenny no paga ni revende tokens, como pidió. *Por confirmar con Kenny:* que el cliente acepte pagar el consumo de API además de (o en vez de) su plan de Claude.
2. **¿Un VPS para todos o uno por cliente?**
   - **Recomendación:** **uno compartido** para empezar (el Hostinger que ya existe), con los datos separados como en la sección 5. Uno por cliente solo si un cliente lo pide o si la edición de video satura el servidor. *Por confirmar:* vCPU, RAM y disco del Hostinger actual.
3. **Dominio:** *por confirmar* cuál (por ejemplo, un subdominio de KENNY&CO) y si cada cliente tiene subdominio propio o una ruta.
4. **Conectar redes:** desde un servidor sí se puede hacer el botón real de «conectar Instagram» con OAuth, pero exige una **app de Meta revisada y aprobada**. Esto no bloquea la Fase 2; va como etapa propia.
5. **Edición pesada:** el render tarda hoy entre 93 y 150 s por 17 s de clip en el PC de Duvan. En el VPS **no está medido**. Si es lento, se limita a un render a la vez por cliente o se usa un servidor más grande.

## 8. Riesgos

| Riesgo | Qué hacemos |
|---|---|
| El servidor se cae y todos los clientes se quedan sin plataforma | Monitoreo, reinicio automático y copias diarias. Sin soporte continuo (como pide Kenny), alguien tiene que ser dueño del servidor: **por definir quién**. |
| Un error deja ver datos de otro cliente | Seguridad por fila + el test de la sección 5, obligatorio antes de cada actualización. |
| Costos de servidor y de IA crecen con los clientes | Medir con los primeros 3 clientes antes de cerrar precio para partners. |
| Videos grandes llenan el disco | Borrar crudos procesados después de N días (los temporales del taller ya se borran a las 24 h). |

## 9. Tiempos estimados (una persona, iniciales)

| Bloque | Días |
|---|---|
| Servidor: Docker, Caddy con HTTPS, dominio, copias de seguridad | 2 |
| Login, roles y segundo factor | 3 |
| API de datos con el contrato de datos y seguridad por fila | 3 |
| Plataforma: cambiar la capa de guardado al API del VPS | 2 |
| Agentes desde el servidor (IA con la clave del cliente) | 2 |
| Worker de la ronda y subida de videos | 2 |
| Migración de un cliente de la Fase 1 | 1 |
| Pruebas de seguridad y de aislamiento entre clientes | 2 |
| **Total** | **≈ 17 días hábiles (3 a 4 semanas)** |

No incluye la conexión real con Instagram (app de Meta), que depende de la aprobación de Meta.

## 10. Lo que necesitamos de Kenny para arrancar

1. Acceso al VPS de Hostinger (IP, usuario SSH) y sus características.
2. El dominio que se va a usar.
3. La decisión 1: quién paga la IA.
4. Quién queda como responsable del servidor después de entregar.
