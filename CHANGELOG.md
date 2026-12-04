# Creator OS · Cambios por versión

Cada versión de la plantilla (plataforma, agentes, plugin y motor). La versión vive en
`plugin/.claude-plugin/plugin.json`. A los clientes les llega con `/creator-os:actualizar`.

**Cómo se sube una versión:** 1) los cambios entran a `main` por PR; 2) se sube `version` en `plugin.json`
(0.2.0 → 0.3.0 si hay algo nuevo; 0.2.0 → 0.2.1 si solo es un arreglo); 3) se anota aquí en lenguaje simple;
4) se crea la *release* en GitHub con el mismo número; 5) se actualiza a los clientes y se anota en `docs/creator-os/CLIENTES.md`.


## 0.3.6 · 04-12-2026
- **Publicar por el navegador (con tu permiso):** mientras llega la conexión oficial, tu oficina publica lo que apruebes a la hora del Calendario, usando tu sesión abierta. Máximo 2 por red al día. Si no puede subir el archivo, la deja lista y solo tocas Publicar.

## 0.3.5 · 04-12-2026
- **La oficina trabaja sola:** al instalar o actualizar se aprueban una sola vez los permisos de la ronda (lista cerrada), y las rondas ya no piden aprobación.

## 0.3.4 · 04-12-2026
- **Tu equipo muestra lo que hizo:** las fichas y «Ver su trabajo» muestran los pasos reales de cada agente, sin trabajo inventado.
- **Bandeja:** aprobar, pedir cambios y rechazar se guardan; varias ideas quedan en piezas separadas.
- **Mi cerebro:** lo que le enseñas se guarda.
- **Redes por el navegador:** la oficina conecta TikTok, YouTube, Instagram y Facebook leyendo tu sesión (solo lectura).
- **Oficina más estable:** rondas con tope de tiempo y sin borrar tu actividad.

## 0.3.3 · 28-11-2026
- **El Director arma las cadenas solo:** le escribes a él y decide qué agentes trabajan y en qué orden; al final te resume en 2–3 frases.
- **Cerebro animado:** toca cada parte para ver lo que sabe tu equipo de tu marca.
- **Agente de aprendizaje:** cuando corriges algo («no uses…», «prefiero…»), lo aprende y todo el equipo lo tiene en cuenta.

## 0.3.2 · 27-11-2026
- **📎 Adjuntar archivos** en el chat (video, imagen, PDF, texto; hasta 20 MB). Un video llega al Editor por la oficina.
- **Modo de aprobación** como en Claude: Pedir aprobación, Aprobar ediciones o Aprobar por mí.
- **Aviso de actualización** que revisa el repo público cada 6 horas.

## 0.3.1 · 27-11-2026
- **Chat con @menciones:** en un grupo, `@guion` hace que responda solo ese agente; `@todos` o sin @ responde todo el grupo.
- **Menú /** para llamar a un agente o a una plantilla, y **Enter para enviar** (Shift+Enter, salto de línea).
- **Mi equipo:** archivar, recuperar y borrar conversaciones; quitar grupos.
- **Campana:** avisa cuando hay una actualización.
- **Instalación en una sola sesión** con Claude Code desde el repo público, y **Claude de soporte** en la carpeta `CreatorOS`.

## 0.3.0 · 27-11-2026
**Nuevo en la plataforma**
- **Mi oficina**: oficina pixel-art con cubículos por piso, personajes animados según su estado y vista **3D** que se gira (isométrica, desde arriba, de frente). Tocar un agente abre su chat.
- **Mi equipo**: lista estilo bandeja con lo que hace cada agente, sus pasos en vivo y **chats de grupo** por cadena y por plantilla activa.
- **Cadenas de agentes**: se arman tocando agentes (hasta 6), con una **instrucción por agente**, se terminan con clic derecho, doble clic, botón o Esc, y se ven animadas (el trabajo viaja de un agente a otro).
- **Plantillas de cadena**: ver en el mapa, usar, activar/desactivar y borrar.
- **Programar** cadenas y rutinas con selectores (cada hora, diario, entre semana, semanal, mensual, único, personalizado).
- **Pantalla del agente**: la última captura de lo que está navegando. **Ícono de herramienta** en uso sobre cada agente.
- **Campana de notificaciones** y avisos cuando un agente te necesita.
- Pendientes en tablero o lista, Entregables y Sesiones completos para el cliente, estado de la oficina en Rutinas.
- Aviso y botón «Dar permiso» si la app no confirma un guardado.

**Nuevo en la instalación**
- Instalador de doble clic: `instalador/Instalar Creator OS.bat` (Windows) y `.command` (Mac/Linux); elige transcribir en el computador o con AssemblyAI (`creator-os.env`).
- `/creator-os:respaldo`: respaldar y restaurar los datos del cliente.
- Documentos: `MANUAL-PARTNERS.md` y `PRUEBAS-RONDA.md`.

**Arreglos**
- La instalación limpia transcribe (versión de `av` fijada).

**Por probar con ronda real** (ver `PRUEBAS-RONDA.md`): cadenas con instrucciones, cadenas programadas, pantalla del agente, respaldo e instalador de Windows.

## 0.2.0 · 25-11-2026 (primera versión para clientes)
**Nuevo**
- Plataforma con la marca de cada cliente: un solo cliente, colores y agentes desde su base de datos.
- **Taller de video**: pedir videos editados y aprobarlos o pedir cambios con la vista previa.
- **Antes de empezar**: muestra si están listos el MD, el plugin, el paquete de edición y la oficina.
- **Recorrido guiado** de 8 pasos, con botón para saltarlo.
- **Rutinas** configurables desde la plataforma.
- 17 agentes conectados al MD del cliente (Director creativo, Project manager, Calidad, Estratega, Referenciador, Viralidad, Analizador, Actualizaciones, Banco de ideas, Guionista, Historias, Editor, Carruseles, Diseñador, Gerente de redes, Community y Director), más el Guía.
- Agentes de oficina con Chrome: Referenciador, Analizador y Community (sin probar todavía con Instagram real).
- Motor de edición local (Mac y Windows): transcribir, cortar, subtitular y vista previa.
- Plugin con `/creator-os:instalar`, `/creator-os:ronda` y `/creator-os:actualizar`.
- `marca.json` se arma solo desde el MD (`scripts/marca_desde_md.py`).

**Arreglos**
- La plataforma ya no se cae al leer los agentes de la base de datos (los entrega de solo lectura).

## 0.1.0 · 23-11-2026
- Esqueleto del plugin e inventario de agentes (uso interno).
