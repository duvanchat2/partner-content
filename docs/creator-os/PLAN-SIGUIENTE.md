# Plan siguiente de Creator OS (aprobado por Duvan el 04-12-2026)

Objetivo: pasar de ≈ 55 % a 100 %, probando y dejando funcionando cada módulo y cada agente en producción. El contexto está en `CONTEXTO-ACTUAL.md`.

## Quién hace qué
| Quién | Hace | No hace |
|---|---|---|
| **Codex** | Código: arreglos de cada informe, velocidad, pruebas automáticas (`tests/e2e/`), funciones nuevas | `plugin/` (agentes y ronda) sin avisar; `main`; `creator-os`; `clientes/`; claves |
| **Claude** | Convierte cada informe en un pedido para Codex; revisa sus PR y corre las pruebas; publica en creator-os con el «sí» de Duvan; se encarga de `plugin/`, los textos para el cliente y Meta | Publicar sin «sí» |
| **Agente local** | Pruebas reales en la plataforma de Duvan; entrega `INFORME-PRUEBAS-V2-N.md` | Editar la plantilla, borrar datos o publicar en redes |
| **Duvan** | Merge, «sí, publica» y cosas de su PC (disco, sesiones, permisos, videos de prueba) | — |

**Ciclo:** informe del agente → Claude arma el pedido → Codex hace el PR → Claude lo revisa y corre las pruebas → Duvan hace merge → Claude publica → el agente vuelve a probar.

Reglas para los pedidos a Codex:
- Un tema por PR, con su criterio de «hecho» (cómo se comprueba).
- Commit y push seguido (tiene un límite de 5 h).
- Cada arreglo lleva su prueba en `tests/e2e/`.

## Fase A · ahora, sin Codex (hasta que se libere, desde las 12:00 a. m.)
Lo hace Claude con el agente local.
1. **Re-prueba 6** (el mensaje ya está entregado): 2 ideas = 2 piezas; fichas y «Ver su trabajo» de todos los agentes; Instagram por el navegador; métricas del Analizador; rondas < 20 min sin borrar la actividad; reinstalación del plugin. Arreglar lo que falle.
2. **Prueba agente por agente:** un pedido real a cada agente sin probar (Banco de ideas, Referenciador, Experto en historias, Diseño de carruseles, Diseñador, Jefe de Calidad, Viralidad, PM). Por cada uno: qué pidió, qué entregó, si llegó a la Bandeja y si dejó pasos.
3. **Flujo de video completo:** Duvan deja un video corto en `CONTENIDO/Crudos`, le pide al Director que lo edite, el Editor lo edita, llega a la Bandeja y se aprueba.
4. **Guion del video de App Review de Meta** (el punto 4 que estaba en pausa) y la lista de lo que hay que hacer en el VPS (claves, D8).
5. **Pedidos para Codex preparados** (abajo), listos para pasárselos apenas se libere.

## Fase B · con Codex (desde que se libere)
Pedidos en este orden, cada uno en su PR:
1. **Velocidad < 3 s:**
   - medir la carga, el tiempo hasta el 3D y Babel;
   - precompilar el JSX o las plantillas (sin romper `dc-import`/`renderVals`);
   - cargar el 3D después de la interfaz;
   - comparar la medición de antes y después.
2. **Pruebas automáticas por módulo:** completar `tests/e2e/` para cada pantalla en modo demo y en modo real (Director, Bandeja, Por hacer, Calendario, Métricas, Ganadores, Mi cerebro, Mis redes, Estudio, ficha y «Ver su trabajo»). Incluye los casos difíciles: escrituras que fallan o se cuelgan, datos que llegan tarde y móvil.
3. **Arreglos de los informes 6 y siguientes** que sean de código.
4. **Métricas y Ganadores con datos reales:** mostrar bien lo que escribe el Analizador (§8), con estados vacíos claros.
5. **Calendario completo:** ítems reales, mover una publicación y avisar al Director.
6. **Estudio de video:** subir, ver el progreso del Editor y la vista previa.
7. **Auditoría completa** según `BRIEF-CODEX-AUDITORIA-V3.md` (seguridad, calidad, mejoras), con el informe en `INFORME-CODEX-V3.md`.

## Fase C · Meta y publicación
1. Claves de Meta en el VPS para el cliente de prueba y la clave del enlace (D8).
2. Video de App Review → enviar a revisión.
3. Con la aprobación: Community publica lo aprobado, y el Calendario y la Bandeja muestran el permalink.

## Avance esperado
| Al terminar | Total |
|---|---|
| Fase A | ≈ 70 % |
| Fase B | ≈ 90 % |
| Fase C | 100 % |

## Fase D · Editor maestro (pedido el 17-12-2026)
Un módulo de edición que saca clips, crea B-roll, edita un reel completo y aprende el estilo de cada cliente. El plan completo, por fases y con su criterio de «hecho», está en `PLAN-EDITOR-MAESTRO.md`; la primera fase (carga fácil del video) está especificada en `FASE-1-CARGA-FACIL.md`. Corre en paralelo a las Fases B y C y no las bloquea.
