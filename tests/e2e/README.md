# Pruebas locales de Creator OS v2

Requieren Node.js, Python, Chromium de Playwright y las dependencias Python del proyecto. No usan credenciales ni leen archivos de clientes. Los documentos `clientes/cliente-test/*` existen solamente en memoria del navegador. Todas las peticiones externas se interceptan o bloquean; no se publica nada en redes.

```powershell
# Desde la raíz de partner-content
python -m pytest -q tests --basetemp=.qa-pytest-baseline --tb=short
Set-Location tests/e2e
npm.cmd ci
npx.cmd playwright install chromium
npm.cmd test
```

La instalación necesita red; la ejecución no. Si Chromium ya está instalado, se omite su instalación. El servidor Python en `127.0.0.1:8766` lo inicia y termina Playwright. No ejecutar dos suites simultáneamente en ese puerto.

```powershell
node node_modules/@playwright/test/cli.js test --grep '07-|15-|16-'
npx.cmd playwright show-trace test-results/<caso>/trace.zip
```

`vendor/` contiene React, ReactDOM, Babel y Three.js con versiones fijadas, licencias y manifiesto SHA-256. `npm.cmd run vendor` regenera esas copias desde `node_modules`. Los módulos de controles/geometría se adaptan en la interceptación para resolver el mismo Three.js local. No se cambia el runtime de producción.

`fixtures.js` simula `window.claude` antes de arrancar la página. El mock entrega snapshots asíncronos, permite fallar escrituras, reordenar snapshots y colgar la IA. Su semántica no certifica la del SDK real: especialmente permisos, transacciones, concurrencia y errores de red.

Las capturas de cada caso se guardan en `capturas/`; las últimas capturan el viewport, no toda la página. Se comprueba el ancho del documento completo para detectar desbordamiento. `qa.go` utiliza el evento de navegación de la aplicación y espera el contenido del componente, no solo su placeholder. Esto no es una prueba exhaustiva de todos los botones de navegación.

Las fuentes externas se omiten: los iconos pueden verse como texto y las medidas tipográficas difieren de producción. Excepto en la medici?n de rendimiento (animaci?n normal), se usa movimiento reducido para evitar que los nodos animados impidan un clic accesible. Chromium usa SwiftShader. Las mediciones de velocidad y de `renderer.info` son observaciones locales, no un SLA ni memoria GPU física. No se simula minimizar Windows mediante un simple cambio de viewport.

`evidencia/` conserva logs de las ejecuciones y resultados antes de los arreglos. Los fallos iniciales de captura/tiempo del harness están diferenciados de los defectos de aplicación en el informe. `test-results/` contiene el JSON completo y las trazas de la última ejecución y está ignorado por Git.
