const { defineConfig } = require('@playwright/test');
module.exports = defineConfig({
  testDir: '.', testMatch: '*.spec.js', fullyParallel: false, workers: 1,
  timeout: 120000, expect: { timeout: 10000 }, retries: 0,
  reporter: [['list'], ['json', { outputFile: 'test-results/results.json' }]],
  use: {
    baseURL: 'http://127.0.0.1:8766', viewport: { width: 1440, height: 1000 },
    locale: 'es-CO', timezoneId: 'America/Bogota', reducedMotion: 'reduce',
    launchOptions: { args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] },
    trace: 'retain-on-failure', screenshot: 'only-on-failure',
  },
  webServer: {
    command: 'python -m http.server 8766 --bind 127.0.0.1 --directory ' + JSON.stringify(process.env.CO_PLATFORM || '../../plataforma/v2'),
    url: 'http://127.0.0.1:8766/support.js', reuseExistingServer: false,
    timeout: 30000, stdout: 'ignore', stderr: 'ignore',
  },
});
