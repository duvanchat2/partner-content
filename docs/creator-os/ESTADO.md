# Creator OS · Estado del proyecto (25-11-2026)

> **Para el agente que lee esto:** no tienes memoria previa. Este archivo es el punto de partida y manda sobre
> `CONTEXTO.md` (del 23-11, queda como historia). Si algo choca con lo que diga Duvan, manda Duvan.
> Lo marcado «por probar» o «pendiente» todavía no está confirmado.

## 1. En 5 líneas
1. **Kenny & Co** (Kenny Barrios) vende programas de marketing con IA. **Creator OS** es lo que recibe cada cliente al final: una plataforma con **su marca, su cerebro (MD) y sus agentes**, instalada en **su** Claude.
2. El PDF «Plan Creator OS» es lo que pidió Kenny. **«Dan» somos nosotros** (Duvan). Dylan construyó el piloto; nosotros lo hacemos instalable.
3. **Debemos entregar el viernes 27-11:** 1) la instalación de la Fase 1 probada en una cuenta limpia, 2) el diseño de la Fase 2 (**hecho**), 3) cuánto tarda cada parte (**casi hecho**).
4. **La plantilla es nuestra y una sola** (este repo privado); **cada cliente tiene su Creator OS** con su marca, publicado desde su cuenta.
5. **Novedad del 24-11:** Claude permite **instalar un artefacto como app de escritorio** («Install as app»). Puede volver la plataforma la app propia del cliente (ver `INSTALAR-COMO-APP.md`).

## 2. Cómo está armado
```
PLATAFORMA (artefacto en la cuenta del cliente → app de escritorio)
   │ lee y escribe su BASE DE DATOS  (CONTRATO-DATOS.md)
OFICINA = Claude Code en el PC del cliente + PLUGIN creator-os
   │ /creator-os:instalar · /creator-os:ronda · /creator-os:actualizar
   │ agentes de oficina: editor · referenciador · analizador · community (Chrome)
MOTOR DE EDICIÓN = este repo (python -m app.cli transcribir | editar | vista-previa)
MD DEL CLIENTE = su cerebro de marca (plantilla en docs/creator-os/plantillas/MD-cliente/)
```

## 3. Qué ya está hecho (en `main`)
| Pieza | Dónde | Estado |
|---|---|---|
| Plataforma versión cliente | `plataforma/creator-os.html` | ✅ Un cliente, agentes desde la base de datos, vista previa del clip, rutinas, botón «Hazlo en la oficina» |
| 17 agentes de texto | `plugin/equipo/equipo.json` | ✅ Genéricos, anclados al MD. 14 probados en claude.ai con nota alta |
| Agentes de oficina | `plugin/agents/` | ✅ Editor probado. 🟡 Referenciador, Analizador y Community **sin probar** (necesitan Chrome con la extensión de Claude) |
| Plugin | `plugin/` | ✅ Pasa `claude plugin validate --strict`; carga en local |
| Motor de edición | `app/cli.py`, `templates/demo.yaml` | ✅ Edita en local, sin servidor (Windows) |
| Ronda de punta a punta | `plugin/skills/ronda-oficina/` | ✅ Pedido → edición → vista previa en la plataforma (en la base de datos; falta verla en la app) |
| Ficha Clips y validador | `fichas/clips.md`, `scripts/validar_recetas.py` | ✅ |
| Plantilla del MD | `docs/creator-os/plantillas/MD-cliente/` | ✅ Completa; mapa en `AGENTES-Y-MD.md` |
| Cliente demo inventado | `demo/cliente-demo/` (Dra. Laura, odontóloga) | ✅ |
| Diseño de la Fase 2 (VPS) | `FASE-2-DISENO.md` | ✅ (entrega 2) |
| App de escritorio | `INSTALAR-COMO-APP.md` | 📄 Documentado, **por probar** |
| `/creator-os:actualizar` | `plugin/commands/actualizar.md` | ✅ En main, **sin probar** (se prueba en la cuenta limpia) |

**Plataforma de prueba:** https://claude.ai/artifact/RgQ3RtvSrj1T3SfvNV4JLS (cliente `demo`, publicada desde la sesión de desarrollo de Duvan).
**Carpeta del cliente demo en el PC de Duvan:** `D:\CreatorOS\demo` (Windows).

## 4. Tiempos medidos (para la entrega 3)
| Etapa | Tiempo | Nota |
|---|---|---|
| Ronda completa (video de 5 min) | ~7,6 min | Transcribir es el 65 % |
| Transcribir 5 min (Whisper `small`, CPU) | 263 a 297 s | Incluye ~25 a 30 s de arrancar el modelo |
| Editar un clip de 24 s | 39 a 60 s | |
| Vista previa | 9 a 14 s · 8,9 MB | Límite 20 MB |
| Subir vista previa y escribir resultado | ~66 s | |
| **Instalación en cuenta limpia** | **no medido** | Falta (tarea de hoy) |

## 5. Qué falta (en orden)
1. **App de escritorio:** abrir la plataforma de prueba → Mi edificio → Editor de video. Confirmar que se ve el clip con «Aprobar» y «Pedir cambios» y que **no** sale el aviso amarillo «Modo de prueba».
2. **Buzón desde la página:** enviar un pedido al Editor y confirmar con `ArtifactData` (list `clientes/demo/pedidos`) que llega con `estado: "nuevo"`.
3. **«Install as app»:** instalar la plataforma como app y anotar permisos, si conserva base de datos y agentes, y qué deja hacer el **acceso completo** (sección 5 de `INSTALAR-COMO-APP.md`). Ojo: el acceso completo solo aparece si la cuenta es la **dueña** de la plataforma.
4. **Cuenta limpia (entrega 1):** cuenta de Claude nueva → plugin → `/creator-os:instalar` con `demo/cliente-demo/` → cronometrar cada paso y anotar permisos y fallos. Luego probar `/creator-os:actualizar`.
5. **Ensayo con video real** (Duvan hablando a cámara de un tema que encaje con el MD) y tiempos.
6. **Probar** Diseñador y Viralidad en claude.ai (`PRUEBA-AGENTES-EN-CLAUDE.md`), y el Analizador con Chrome y una cuenta de Instagram **de prueba**.
7. **Informe del viernes** `docs/creator-os/INFORME-27-NOV.md` para Kenny (nada técnico): qué funciona, tiempos, qué falta y decisiones.

## 6. Decisiones que necesitamos de Kenny
1. Agentes **Viralidad** (ya creado) y **Aprendizaje** (no creado): ¿entran en la v1?
2. Fase 2: **quién paga la IA** (recomendado: clave de API propia de cada cliente), **dominio**, **acceso al VPS** de Hostinger y **quién queda a cargo del servidor**.
3. ¿Las mejoras después de los 30 días de soporte se cobran?
4. Primer cliente real y fecha.

## 7. Trabajo en paralelo (para no pisarnos)
Hoy trabajan **tres sesiones a la vez**:
| Sesión | Qué hace | Dónde |
|---|---|---|
| Sesión de desarrollo (nube) | Código del repo, plataforma, plugin, agentes, documentos | Ramas `claude/...` + PR |
| **Agente de la app de escritorio** (tú) | Pruebas en la app: plataforma, buzón, «Install as app», cuenta limpia, informe | Lo que ve el cliente |
| Agente de Visual Studio (PC de Duvan) | Lo que corre en local: motor, ronda, plugin instalado, Chrome | `D:\CreatorOS` |

**Reglas:**
- **Nunca push a `main`.** Cada cambio en una rama nueva con PR en borrador. Antes de empezar, `git pull` de `main`.
- **No edites los mismos archivos que otra sesión tiene en un PR abierto** (míralo en los PR abiertos). Si hace falta, avísale a Duvan.
- **Base de datos de la plataforma de prueba:** solo escribe en `clientes/demo` y siempre con `if_version`; si choca, vuelve a leer y rehaz (otra sesión pudo escribir).
- **No republiques la plataforma de prueba** (`RgQ3…`) sin avisar: la usan las otras sesiones. Para probar cambios, publica otra copia.
- **Nunca** claves ni contraseñas en el repo ni en la base de datos. No toques el repo ni las copias de Dylan.

## 8. Cómo trabajar con Duvan
- Español, breve. Preguntas en texto, numeradas y con tu recomendación.
- No inventes cifras: si no lo mediste, «no medido». Separa «lo probé» de «lo supongo».
- Para Kenny y el equipo, nada técnico: «MD (documento de marca)», «cerebro de marca», ejemplos concretos.
- Si algo necesita correr en el PC de Duvan, dale un prompt listo para el agente de Visual Studio.

## 9. Documentos
| Documento | Para qué |
|---|---|
| `ESTADO.md` | Este: dónde estamos |
| `INSTALAR-COMO-APP.md` | App de escritorio e instalación con ella |
| `FASE-2-DISENO.md` | Entrega 2 |
| `CONTRATO-DATOS.md` | Forma de la base de datos |
| `AGENTES-Y-MD.md` | Qué parte del MD usa cada agente |
| `PRUEBA-AGENTES-EN-CLAUDE.md` | Probar agentes en claude.ai |
| `PLAN-DEMO-27-NOV.md` | Plan original de la demo (pasos 1 a 13) |
| `CONTEXTO.md` | Historia hasta el 23-11 |
