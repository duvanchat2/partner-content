# Pruebas locales de Creator OS v3

Usan la plataforma y el motor reales con `window.claude` simulado. Los documentos `clientes/cliente-test/*` solo existen en memoria. No leen archivos de clientes ni usan claves. Dependencias externas interceptadas y demás solicitudes externas bloqueadas.

Requisitos: Python 3.12, dependencias de requirements.txt, pytest, FFmpeg/FFprobe, Node compatible con Playwright 1.58.2 y Chromium. Instalar dependencias faltantes en un entorno QA separado, sin modificar .venv del cliente.

Windows, desde la raíz:

```powershell
python -m pytest -q tests -p no:cacheprovider --basetemp=.qa-pytest-final --tb=short
Set-Location tests/e2e
npm.cmd ci
npx.cmd playwright install chromium
node run-audit.cjs final
node security-scan.cjs
```

Linux (documentado, no ejecutado en esta sesión):

```bash
python3 -m pytest -q tests -p no:cacheprovider --basetemp=.qa-pytest-final --tb=short
cd tests/e2e
npm ci
npx playwright install --with-deps chromium
node run-audit.cjs final
node security-scan.cjs
```

Si Linux no tiene `python`, usar un entorno QA que lo provea o ajustar `webServer.command` a `python3`. Playwright gestiona el servidor local 127.0.0.1:8766: no correr dos suites a la vez. La instalación requiere red; la ejecución de las pruebas no necesita servicios externos.

Solo motor: `node run-audit.cjs motor motor.spec.js`. Solo calendario: `node run-audit.cjs calendario calendar.spec.js`. El runner conserva el código de salida de Playwright y guarda logs UTF-8 y un resumen JSON fuera de test-results, que se sobrescribe en cada ejecución.

`motor.spec.js` usa co-motor.js y un componente mínimo: prueba lógica y persistencia simulada, no UI. Los otros archivos cargan support.js y las pantallas. El mock permite escrituras fallidas/colgadas, snapshots tardíos, reordenados o sin id y respuestas IA con errores/emojis. No certifica permisos, concurrencia, transacciones ni comportamiento del SDK/modelo reales.

Capturas del viewport mediante CDP en `capturas/`; `qa.go` utiliza el evento real de navegación y espera el dc-import, pero no verifica cada botón. La ficha usa el callback real, no raycast por coordenadas. Las fuentes externas se omiten: los iconos pueden verse como palabras. SwiftShader y movimiento reducido salvo el caso de rendimiento. La pérdida sintética de WebGL no equivale a minimizar Windows. La velocidad local no es un SLA de producción.

`vendor/` contiene versiones fijadas, licencias y manifiesto SHA-256 de React, ReactDOM, Babel y Three. `npm run vendor` regenera desde node_modules. Los módulos auxiliares se adaptan al mismo Three en la interceptación. El runtime de producción no se modifica.

`evidencia/` conserva reproducciones, regresiones y resultados finales. Las expectativas corregidas del arnés se explican en el informe. El caso demo mantiene su fallo si falta demo.mp4: no se descarga contenido ajeno ni se salta el error. `test-results/` (ignorado) conserva trazas de la última ejecución; abrir con `npx playwright show-trace test-results/<caso>/trace.zip`.

El escáner de claves solo informa tipo, archivo y línea; nunca valores. Sus patrones no garantizan ausencia de secretos ni incluyen historial, datos privados o servicios externos.

Se incluyen capturas seleccionadas en Git; las demás se regeneran al correr la suite y quedan ignoradas.

## Inicio precompilado (T1)
`node scripts/precompilar-inicio.cjs` desde la raíz regenera `plataforma/v2/inicio.precompiled.js` usando Chromium y el runtime local. Requiere `npm.cmd ci` en tests/e2e. No usa datos de clientes. Regenerar después de editar el template del Inicio. El runtime verifica su huella y usa el compilador original ante cambios, streaming o editor; la demo conserva el compilador original. El hook local de support.js debe preservarse al actualizar el runtime upstream (su fuente dc-runtime no está en este repo).

Solo el Inicio se precompila; los dc-import mantienen su contrato y compilador. Las mediciones velocidad-antes/despues usan CPU ×4, 150 ms y 1.600.000 bytes/s de descarga; CDN simulado añade el coste de transferencia porque route.fulfill evita el transporte CDP. Fuentes omitidas, Claude simulado y GPU SwiftShader: no es producción. Antes/después: clic 1.411/1.779 ms, 3D 9.206/9.051 ms; no se afirma una aceleración del clic. El artefacto compilado añade bytes, pero ambas observaciones cumplen <3 s.

Paquete comprobado con Git Bash: `bash scripts/paquete-cliente.sh <carpeta-temporal-qa>`. Con `CO_PLATFORM` apuntando a su plataforma/v2, ejecutar `node tests/e2e/run-audit.cjs paquete inicio-final.spec.js`. Dos casos del paquete pasaron inicialmente; el tercero cambiaba un atributo y esperaba texto visible: corregido y repetido aisladamente, pasa. Logs t1-package y t1-fallback-retest. No se publicó el paquete.

## Estudio real (T2)
Usa `window.claude.use('assets').upload(file)`, ya utilizado en plataforma/creator-os.html; su ejecución real y el límite efectivo del host quedan como supuestos. No se inventa callback de bytes: el progreso es indeterminado hasta que upload resuelve y luego espera la escritura del pedido. 20 MB es un límite preventivo de esta UI, no una capacidad del servicio certificada. El MP4 `vendor/preview-test.mp4` es negro, sintético, generado localmente con FFmpeg, sin contenido ajeno.
Las cinco pruebas cubren espera de upload, fallo, tamaño antes de subir, snapshot tardío, reproducción real del MP4 sintético, aprobación/cambios y error de base. La demo conserva el layout original. El estado del Editor es por agente según §8; no hay relación por pedido en vivo/estado, por eso se etiqueta como actividad del Editor.

### T3 y T4: lecturas y señal de oficina
`metricas-final.spec.js` cubre fuente/edad, Instagram sin publicaciones, null, lectura vencida y llegada tardía. `oficina-final.spec.js` cubre señal reciente, ausencia de señal, >3 h, motivo explícito y motivo desconocido (no se interpreta), actualización tardía y demo. Solo usan datos sintéticos.

T4 consume opcionalmente `vivo/resumen.motivo === "limite_uso"`; es una propuesta de ampliación del contrato, no escribe ese campo ni modifica la ronda. Sin motivo, el límite de uso es una posibilidad, no un diagnóstico. El reloj del cliente debe ser correcto; fechas ausentes/futuras se presentan como señal pendiente.
