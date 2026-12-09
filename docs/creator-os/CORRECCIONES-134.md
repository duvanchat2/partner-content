# Correcciones tras el PR #134

Rama: `codex/correcciones-tras-134`. Base del trabajo: `b23ac8f`, que contiene el port de Claude `75d2e5b`. Este informe separa las verificaciones locales de lo pendiente en el entorno real.

## T7 · Estudio por video

El Estudio exige una señal del Editor de menos de 45 minutos para mostrar actividad vigente. Los pasos asociados a un pedido se muestran en el bloque de ese video; los pasos globales antiguos no se muestran como trabajo actual. La prueba anterior omitía `at` y `pedido`: su fallo no justifica restaurar los pasos viejos.

Las pruebas nuevas usan `window.__coMotor` simulado y el componente real. Las pruebas de integración usan el motor real con base y `assets.upload` simulados. El MP4 es sintético. No certifican permisos ni disponibilidad de Claude, de assets o de la ronda desatendida.

### Comparación inicial del paquete

Se ejecutó `scripts/paquete-cliente.sh` sobre un clon temporal de `duvanchat2/creator-os` en `84a1085`. Antes de estas correcciones, `git diff --exit-code` devolvió 0: el port conserva el contenido publicado. Git puede listar archivos modificados por fechas o finales de línea (`core.autocrlf=true`); no son diferencias de contenido normalizado. Evidencia: `tests/e2e/evidencia/t7-package-before.json`. No se publicó ni se hizo push desde ese clon.

### Cambios y evidencia

- Se añaden únicamente tres nombres accesibles en el Estudio real: `Estado de subida`, `Error de subida` y `Error al guardar decisión`. La prueba nueva reprodujo la ausencia del primero antes del cambio.
- Se adapta la prueba antigua a `at` reciente, un pedido de Editor y pasos/pieza ligados por `pedido`. Se mantienen las aserciones de escritura de aprobación y cambios; también se comprueba que el pedido subido aparezca en pantalla.
- Suite inicial: 78/80 aprobadas, 40,2 minutos (`t7-baseline`). Fallaron la prueba antigua del Estudio y Mi cerebro por timeout al buscar Deshacer. Mi cerebro pasó aislado en 38,6 s sin modificar código ni plazos (`t7-brain-retest`).
- Reproducción aislada: cinco casos nuevos aprobados; fallaron el nombre del estado de subida y la prueba antigua de pasos (`t7-red`). Después: 12/12 pruebas del Estudio aprobadas en 1,6 min (`t7-focused`), incluida la demo.
- Paquete posterior: solo cambia `plataforma/v2/Estudio de video.dc.html`, con los tres atributos `aria-label`. No hay archivos nuevos ni diferencias de plugin/instalador. Los seis casos nuevos pasan también contra la plataforma empaquetada (`t7-package`, 13,9 s; `t7-package-after.json`).

Suite completa posterior: `npm.cmd test`, **86/86 aprobadas en 18,8 min**, sin omisiones (`t7-suite.txt` y `t7-suite-results.json`). Mi cerebro pasó en 33 s dentro de esta suite. No se han ampliado los plazos ni omitido casos.

## T8 · Fechas y datos desconocidos

Con cliente real, los 30 días terminan en `vivo/metricas.<red>.al` si es una fecha válida no futura; sin ella, terminan hoy. Se cuentan días de calendario y se usan los mismos extremos en las tarjetas y el eje. La demo conserva sus fechas y valores.

`null`, campos ausentes y valores no numéricos se muestran como `—`, también en publicaciones. El resumen explica cuándo faltan números; un cero medido se conserva. La serie se asocia por el campo existente `fecha`, excluye días fuera del período y no trata días ausentes como ceros. El promedio indica «por día medido» si la serie está incompleta; sin mediciones no se calcula un promedio ficticio. No se añaden campos al contrato.

El arnés aislado de las pruebas nuevas necesitó dos ajustes: estado de red `ok` y selector de tarjeta compatible con los spans del runtime. Las primeras ejecuciones fallidas del arnés no constituyen pruebas de fallos del producto. La reproducción válida usa `CO_METRICS_BASELINE=1` para servir únicamente la pantalla de `5324c1b`, sin cambiar el archivo de trabajo. Los servicios siguen simulados.

Resultados: cuatro fallos reproducidos en el código anterior y demo aprobada (`t8-baseline-valid`). Con la corrección: **5/5 casos nuevos aprobados** (`t8-final`). Las seis pruebas existentes de métricas, incluidos snapshots tardíos, pasaron en `t8-green`; esa corrida conserva tres fallos del selector del arnés nuevo, ya corregido en `t8-final`. La suite completa se volverá a ejecutar al terminar T11.

## Validaciones externas pendientes

- Claude real, subida real y ronda con navegador integrado o extensión.
- Editor escribiendo el campo `pedido` de cada paso.
- Instalación en PC y Mac limpios, a cargo del equipo.
- Integración de la huella SHA-256 para evitar trabajos repetidos, a cargo de Claude en el plugin.
- Republicación de plataformas y release: fuera de este PR.
