# Creator OS como app de escritorio («Install as app» de Claude)

> 25-11-2026 · Versión 0.1. Basado en el artículo oficial de Anthropic del 24-11-2026
> ([Turn artifacts into Mac and Windows apps](https://claude.com/resources/articles/install-as-app)).
> Lo marcado **por probar** no está confirmado: se prueba hoy en la app de escritorio.

## 1. Qué es la actualización

Desde el 24-11-2026 (beta), Claude para Mac y Windows permite **instalar un artefacto como app de escritorio**:
Share → **«Install as app»**. La app tiene su propio ícono, abre en su propia ventana (fuera de Claude) y no hay que
empaquetarla, firmarla ni usar clave de API: usa la cuenta de Claude del usuario.

**Lo que dice la fuente oficial:**

| Tema | Qué dice |
|---|---|
| Actualizaciones | La app **se actualiza sola** cuando se edita el artefacto. Después de cada actualización vuelve a pedir permisos. |
| Claude y conectores | Cada app puede usar Claude y los conectores del usuario. El consumo **cuenta para el plan** del usuario. |
| Permiso 1: por defecto | La app solo puede lo que podría en un navegador. |
| Permiso 2: de app | Notificaciones, ventanas siempre visibles, atajos globales, ícono en la barra del sistema. |
| Permiso 3: acceso completo | **Ejecutar programas y leer, cambiar o borrar archivos sin preguntar cada vez.** |
| Límite del acceso completo | Solo para **apps que hizo uno mismo** (o, en Team y Enterprise, de su organización). Anthropic no revisa las apps. |
| Requisitos | Mac o Windows, **con internet y la sesión de Claude abierta**. Beta en todos los planes. |
| Organizaciones | Team: encendido, con acceso completo apagado. Enterprise: apagado hasta que el dueño lo active. HIPAA e híbridos: no disponible. |
| Excluidos | Docs, Slides y Sheets de Claude. |

**Lo que la fuente no dice (por probar):**
1. Si la app conserva los permisos actuales de la plataforma: base de datos (`db`), preguntarle a Claude (`sample`) y archivos (`assets`).
2. **Cómo** llama la página a un programa del computador con acceso completo (qué función o permiso usa).
3. Si se pueden cambiar el nombre y el ícono de la app.
4. Si alguien de otra cuenta puede instalar una app compartida, y quién paga su consumo.

## 2. Por qué le sirve a Creator OS

| Pedido de Kenny y Dylan | Hoy (Fase 1) | Con «Install as app» |
|---|---|---|
| «El cliente nunca sale de la plataforma» | Abre un link dentro de Claude | Tiene **su app** («Creator OS · Dra. Laura») con su ícono |
| «Entrega masticada», sin aprender nada | Plataforma + Claude Code + ronda | La app es lo único que abre |
| Edición desde su computador | Ronda de Claude Code cada 15 a 30 min, con el computador prendido | **Por probar:** la app ejecuta el motor al momento (acceso completo) |
| Mejoras sin soporte | Republicar la plataforma | Igual, y **la app se actualiza sola** |
| Avisos al cliente | Ninguno | Notificaciones («Tu clip está listo») |

**Clave:** en la Fase 1 la plataforma se publica **desde la cuenta del cliente**, así que el cliente es el
**dueño** de la app y sí puede darle acceso completo. Si la publicáramos desde una cuenta de Kenny & Co, no podría.

## 3. Cómo quedaría la instalación

### Escenario A: el acceso completo deja ejecutar el motor
1. **Requisitos del cliente:** Claude Max a su nombre y la app de escritorio actualizada (Mac o Windows).
2. **Instalador de doble clic:** Python, ffmpeg y el motor en `D:\CreatorOS` (o la carpeta que se elija).
3. **`/creator-os:instalar`** (Claude Code, en la cuenta del cliente): revisa los requisitos (MD, plugin y motor), publica
   la plataforma desde su cuenta y carga su marca, cerebro, agentes y rutinas. *(Ya existe y está validado.)*
4. **Abrir la plataforma → Share → «Install as app».** Queda «Creator OS · <cliente>» en su escritorio.
5. **Permisos:** de app (notificaciones) y **acceso completo**, explicándole al cliente que es para su motor de edición
   y su carpeta de contenido.
6. **Prueba:** «edita mi video» → la app ejecuta el motor → el clip aparece con su vista previa sin esperar ronda.
7. **Rutinas** (reporte diario, Analizador con Chrome): siguen en una **tarea programada de Claude Code**, porque la app
   solo trabaja mientras está abierta.

**Cambios en el repo:**
- `plataforma/creator-os.html`: cuando la app tenga acceso completo, el Editor llama al motor directo (`python -m app.cli
  transcribir | editar | vista-previa`) en vez de dejar el pedido en el buzón; si no lo tiene, sigue usando el buzón.
- `plugin/commands/instalar.md`: un paso nuevo con «Install as app» y los permisos.
- `CONTRATO-DATOS.md`: el pedido guarda cómo se hizo (`via: "app"` o `"ronda"`) para medir tiempos.

### Escenario B: la app no deja ejecutar el motor (o no conserva los permisos)
- La app igual se instala: ventana propia, ícono, notificaciones y actualización automática.
- La edición sigue con **la ronda**, como funciona hoy. No se pierde nada de lo construido.

## 3b. Plantilla nuestra, Creator OS de cada cliente

- **La plantilla es nuestra y una sola** (repo privado: plataforma, agentes, plugin y motor).
- **Lo de cada cliente** (nombre, colores, logo, MD, cerebro y rutinas) se carga con `/creator-os:instalar` en **su** plataforma, publicada desde **su** cuenta. Por eso su app se ve con su marca.
- **Ojo:** la app del cliente se actualiza sola cuando cambia **su** plataforma, no cuando cambiamos la plantilla.
- **Cómo le llegan las mejoras:** se actualiza el plugin y se corre **`/creator-os:actualizar`**. Vuelve a publicar la plantilla nueva en el **mismo link** del cliente y renueva las instrucciones de sus agentes, sin tocar su marca, su MD ni su contenido. Su app se actualiza sola y le pide aprobar los permisos otra vez.
- **Por probar:** si se puede poner el ícono de la marca del cliente en su app.

## 4. Riesgos y cuidados
- **Es beta:** puede cambiar. No depender solo de esto para la demo del viernes; la ronda sigue como respaldo.
- **Acceso completo es mucho poder:** la app puede borrar archivos. La plataforma solo debe ejecutar comandos fijos del
  motor (nunca texto escrito por el cliente o por un agente) y solo dentro de la carpeta del cliente.
- **Cada actualización vuelve a pedir permisos:** avisarle al cliente que es normal.
- **Necesita internet y la sesión abierta:** igual que hoy.
- **Consumo:** lo que la app le pide a Claude cuenta para el plan del cliente (igual que hoy con los agentes de texto).

## 5. Prueba de hoy (unos 20 min)
1. Actualizar la app de escritorio de Claude.
2. Abrir la plataforma de prueba → Share → **«Install as app»**.
3. Anotar:
   - qué niveles de permiso ofrece;
   - si se ve la Dra. Laura con su color (base de datos);
   - si los agentes responden (`sample`);
   - si se ve el clip de la ronda (`assets`).
4. Si ofrece **acceso completo**, activarlo y anotar qué deja hacer: con eso se arma el cambio del Escenario A.
5. **Ojo:** la plataforma de prueba se publicó desde la sesión de desarrollo. Si la app de escritorio usa otra cuenta, el
   acceso completo no aparecerá; en ese caso se prueba en la **cuenta limpia**, publicando la plataforma desde ahí.

## 6. Qué decirle a Kenny
«Desde esta semana, Claude deja convertir la plataforma de cada cliente en **una app propia en su computador**, con su
nombre y su ícono. El cliente no entra al chat de Claude: abre su app. Y si funciona lo que estamos probando, los videos
se editan al momento, sin esperar.»
