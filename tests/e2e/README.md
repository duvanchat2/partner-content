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
