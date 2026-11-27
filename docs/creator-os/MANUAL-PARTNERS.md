# Manual para partners · Instalar Creator OS a un cliente

Para quien instala Creator OS a sus propios clientes. Tiempo total: **unos 30–45 minutos por cliente**
(de máquina, 10–13 min; el resto es revisar con el cliente). Medido el 25-11-2026 en Windows sin tarjeta gráfica.

## Antes de la cita (lo prepara el partner)
1. **El MD del cliente** aprobado (cerebro de marca): `MD.md`, con las secciones de la plantilla
   `docs/creator-os/plantillas/MD-cliente/`. Sin MD no se instala: los agentes no conocerían la marca.
2. **La cuenta de Claude del cliente**: plan Pro o Max a su nombre y la app de escritorio instalada.
3. **La carpeta de Creator OS** (el paquete del motor + plugin) en un USB o enlace de descarga.

## En el computador del cliente
| Paso | Qué hacer | Tiempo |
|---|---|---|
| 1 | Copiar la carpeta de Creator OS a `Documentos/CreatorOS` (no a una USB: es lenta y se desconecta). | 1 min |
| 2 | Doble clic en `instalador/Instalar Creator OS.bat` (Windows) o `.command` (Mac). Elegir transcripción: en su computador (gratis) o AssemblyAI (rápido, de pago; la clave la pone el cliente). | 5–10 min |
| 3 | Abrir la app de Claude → pestaña **Code** → «Instala el plugin Creator OS que está en Documentos/CreatorOS/plugin». | 1 min |
| 4 | Crear la carpeta del cliente con su `MD.md` y escribir `/creator-os:instalar <carpeta>`. Revisar la lista ✅/❌. | 3–5 min |
| 5 | Aceptar los permisos de la plataforma (datos, IA y archivos). Si sale «Dar permiso», tocarlo. | 1 min |
| 6 | Instalar la plataforma como app: menú Compartir → **Install as app**. | 1 min |
| 7 | Aceptar la ronda automática (cada 5 min) cuando `/instalar` la proponga y **lanzarla una vez**: aprobar cada permiso con **«Permitir siempre»** (si no, las rondas se quedan esperando). | 2 min |
| 8 | Prueba con el cliente: un pedido al Guionista y un video corto en el Taller. | 10 min |
| 9 | Respaldos: instalar Google Drive u OneDrive en el PC del cliente si no lo tiene; `/instalar` guarda los respaldos ahí y hace el primero. Después la ronda respalda sola una vez al día (los últimos 30, con los archivos subidos). | 3 min |
| 10 | Agregar la fila del cliente a `docs/creator-os/CLIENTES.md` (te la da `/instalar`). | 1 min |

## Lo que el cliente necesita saber (5 minutos)
- La oficina trabaja **con el computador prendido y la app de Claude abierta**. Si está apagada, los pedidos esperan.
- **Mi oficina**: ve a sus agentes, les habla y arma cadenas. **Rutinas**: lo que se repite solo.
- La **campana** avisa cuando algo necesita su aprobación.
- Dudas: el **Guía** (Ayuda → Cómo se usa) o el grupo de soporte (30 días incluidos).

## Actualizar a un cliente
`git pull` (o copiar la carpeta nueva) → `/creator-os:respaldo` → `/creator-os:actualizar`. La app le pedirá permisos otra vez: es normal.

## Si algo falla
| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| «Tu app no confirmó el guardado» | Falta el permiso de datos | Tocar **Dar permiso** o menú de la página → Permisos. |
| Campana: «Tu oficina no está revisando» | La ronda espera un permiso o el PC está apagado | En la app de Claude, abrir la tarea de la ronda y aprobar con «Permitir siempre»; prender el PC. |
| Pedidos «En cola» que no avanzan | La ronda no corre | Abrir la app de Claude; o escribir `/creator-os:ronda`. |
| No transcribe | Instalación vieja (av 19) | Volver a correr el instalador (fija la versión). |
| Transcribir es muy lento | CPU sin tarjeta gráfica | Elegir AssemblyAI en el instalador. |
| No navega Instagram | Claude in Chrome sin conectar o sin sesión | Conectar la extensión e iniciar sesión en Instagram en ese Chrome. |

## Reglas
- Nunca guardar claves en el repo, la plataforma ni el MD. La clave de AssemblyAI vive solo en `creator-os.env` del cliente.
- Después de entregar, el partner no entra a la cuenta del cliente.
