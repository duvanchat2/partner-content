# Creator OS (plugin)

Lo que se instala en el Claude de cada cliente de KENNY&CO.

| Pieza | Dónde |
|---|---|
| Agentes de texto (responden en la plataforma) | `equipo/equipo.json` → `/instalar` los carga en la base de datos |
| Agentes de trabajo pesado (Claude Code) | `agents/` (hoy: `editor`) |
| Ronda de la oficina (lee el buzón y responde) | `skills/ronda-oficina/` + `/ronda` (`commands/ronda.md`) |
| Instalación por cliente | `commands/instalar.md` + `plantillas/marca.ejemplo.json` |
| Contrato de datos (base de datos de la plataforma) | `docs/creator-os/CONTRATO-DATOS.md (raíz del repo)` |
| Qué se reutiliza del repo de Kenny | `docs/creator-os/INVENTARIO-AGENTES-KENNY.md (raíz del repo)` |

**Estado v0.1:** esqueleto. Falta la plantilla limpia de la plataforma (`plataforma/creator-os.html`),
el motor de edición y el resto de los agentes. Nada de esto se ha probado todavía en una cuenta de cliente.
