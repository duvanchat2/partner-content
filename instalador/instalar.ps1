# Instalador del taller de video de Creator OS (Windows).
# Lo abre "Instalar Creator OS.bat" con doble clic. Se puede volver a correr: no rompe lo instalado.
# Qué hace: revisa Python y ffmpeg, crea el entorno (.venv), instala lo necesario,
# pregunta cómo transcribir y deja todo listo para /creator-os:instalar.
$ErrorActionPreference = "Stop"
$motor = Split-Path -Parent $PSScriptRoot
Set-Location $motor
function Paso($t) { Write-Host ""; Write-Host "== $t" -ForegroundColor Cyan }
function Ok($t) { Write-Host "   OK  $t" -ForegroundColor Green }
function Falta($t) { Write-Host "   FALTA  $t" -ForegroundColor Yellow }
$inicio = Get-Date
Write-Host "Creator OS · instalador del taller de video" -ForegroundColor White
Write-Host "Carpeta del motor: $motor"

Paso "1/5 Python"
$py = $null
foreach ($c in @("py -3", "python", "python3")) {
  try { $v = & cmd /c "$c --version" 2>$null; if ($LASTEXITCODE -eq 0 -and $v -match "Python 3\.(1[0-9])") { $py = $c; Ok "$v ($c)"; break } } catch {}
}
if (-not $py) {
  Falta "Python 3.10 o más nuevo."
  Write-Host "   Instálalo con:  winget install -e --id Python.Python.3.12   (o desde python.org, marcando 'Add to PATH')"
  Write-Host "   Luego vuelve a abrir este instalador."; Read-Host "Enter para salir"; exit 1
}

Paso "2/5 ffmpeg"
$ff = Get-Command ffmpeg -ErrorAction SilentlyContinue
if ($ff) { Ok (& ffmpeg -version | Select-Object -First 1) } else {
  Falta "ffmpeg (lo usa el editor de video)."
  $r = Read-Host "   ¿Lo instalo con winget ahora? (s/n)"
  if ($r -match "^[sS]") { winget install -e --id Gyan.FFmpeg; Write-Host "   Cierra y vuelve a abrir este instalador para que Windows lo encuentre."; Read-Host "Enter para salir"; exit 0 }
  else { Write-Host "   Puedes seguir, pero el editor no funcionará hasta instalarlo." }
}

Paso "3/5 Entorno y librerías (la primera vez tarda 4 a 8 minutos)"
if (-not (Test-Path ".venv\Scripts\python.exe")) { & cmd /c "$py -m venv .venv"; Ok "Entorno .venv creado" } else { Ok "Entorno .venv ya existe" }
$vpy = Join-Path $motor ".venv\Scripts\python.exe"
& $vpy -m pip install --upgrade pip --quiet
& $vpy -m pip install -r requirements.txt --quiet
if ($LASTEXITCODE -ne 0) { Falta "No se pudieron instalar las librerías. Revisa tu internet y vuelve a correr."; Read-Host "Enter para salir"; exit 1 }
Ok "Librerías instaladas"

Paso "4/5 Cómo transcribir tus videos"
Write-Host "   1) En tu computador (gratis, más lento: unas 6 veces la duración del video sin tarjeta gráfica)"
Write-Host "   2) AssemblyAI (de pago, mucho más rápido; envía solo el AUDIO a AssemblyAI)"
$op = Read-Host "   Elige 1 o 2 [1]"
$envf = Join-Path $motor "creator-os.env"
if ($op -eq "2") {
  $k = Read-Host "   Pega tu clave de AssemblyAI (queda solo en este computador, en creator-os.env)" -AsSecureString
  $plain = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($k))
  Set-Content -Path $envf -Encoding UTF8 -Value @("TRANSCRIBER=assemblyai", "ASSEMBLYAI_API_KEY=$plain")
  Ok "Transcripción con AssemblyAI"
} else {
  Set-Content -Path $envf -Encoding UTF8 -Value @("TRANSCRIBER=whisper", "WHISPER_MODEL=small")
  Ok "Transcripción en tu computador (Whisper small)"
}

Paso "5/5 Revisión final"
& $vpy scripts\validar_recetas.py --help *> $null
if ($LASTEXITCODE -eq 0) { Ok "El motor responde" } else { Falta "El motor no responde: escribe al grupo de soporte con una captura de esta ventana." }
$min = [math]::Round(((Get-Date) - $inicio).TotalMinutes, 1)
Write-Host ""
Write-Host "Listo en $min minutos." -ForegroundColor Green
Write-Host "Siguiente paso: abre la app de Claude (pestaña Code) y escribe /creator-os:instalar"
Write-Host "Carpeta del motor (te la pedirá): $motor"
Read-Host "Enter para cerrar"
