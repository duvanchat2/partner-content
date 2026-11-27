# Instalador del motor de Creator OS para Windows.
# Se abre con doble clic en instalar-windows.bat (en la raiz del repo).
#
# Que hace, en orden:
#   1. Busca Python 3.10 o mas nuevo (py -3 o python). Si no hay, dice como instalarlo y para.
#   2. Crea el entorno .venv en la carpeta del motor (si ya existe, lo reutiliza).
#   3. Instala requirements.txt dentro de .venv (nada se instala fuera de esta carpeta).
#   4. Revisa ffmpeg y ffprobe. Si faltan, pregunta antes de instalarlos con winget.
#   5. Comprueba que el motor responde (scripts/validar_recetas.py --help).
#   Al final muestra una lista con lo que quedo bien y lo que no, y cuanto tardo cada paso.
#
# Opciones:
#   -Revisar        solo revisa (no crea .venv ni instala nada). Sirve para probarlo sin tocar el equipo.
#   -SinPreguntar   no pregunta por ffmpeg: si falta, lo deja como pendiente.
#
# No pide ni guarda claves. Escribe un registro en instalar.log (en la carpeta del motor).

param(
    [switch]$Revisar,
    [switch]$SinPreguntar
)

$ErrorActionPreference = "Continue"
$Motor = Split-Path -Parent $PSScriptRoot
Set-Location $Motor
$Log = Join-Path $Motor "instalar.log"
$Resultados = New-Object System.Collections.Generic.List[object]

function Write-Paso([string]$texto) {
    $linea = "[{0}] {1}" -f (Get-Date -Format "HH:mm:ss"), $texto
    Write-Host $linea
    Add-Content -Path $Log -Value $linea -Encoding utf8
}

function Add-Resultado([string]$que, [bool]$ok, [string]$nota, [datetime]$inicio) {
    $seg = [math]::Round(((Get-Date) - $inicio).TotalSeconds, 1)
    $Resultados.Add([pscustomobject]@{ Que = $que; Ok = $ok; Nota = $nota; Segundos = $seg })
}

function Find-Python {
    # Devuelve el comando de Python 3.10+ (Exe y Args) o $null.
    $candidatos = @(@("py", "-3"), @("python"), @("python3"))
    foreach ($c in $candidatos) {
        $exe = $c[0]
        if (-not (Get-Command $exe -ErrorAction SilentlyContinue)) { continue }
        $extra = @($c | Select-Object -Skip 1)
        $v = & $exe @extra -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>$null
        if ($LASTEXITCODE -ne 0 -or -not $v) { continue }
        $partes = "$v".Trim().Split(".")
        if ([int]$partes[0] -eq 3 -and [int]$partes[1] -ge 10) {
            return [pscustomobject]@{ Exe = $exe; Args = $extra; Version = "$v".Trim() }
        }
    }
    return $null
}

$inicioTotal = Get-Date
Write-Paso "Creator OS: instalador del motor en $Motor"
if ($Revisar) { Write-Paso "Modo revisar: no se crea ni se instala nada." }

# 1. Python
$t = Get-Date
$py = Find-Python
if ($py) {
    Write-Paso "Python $($py.Version) encontrado ($($py.Exe))."
    Add-Resultado "Python 3.10 o mas nuevo" $true $py.Version $t
} else {
    Write-Paso "No encontre Python 3.10 o mas nuevo."
    Write-Paso "Instalalo desde https://www.python.org/downloads/ (marca 'Add python.exe to PATH') o con: winget install Python.Python.3.12"
    Add-Resultado "Python 3.10 o mas nuevo" $false "falta: instalalo y vuelve a abrir este instalador" $t
}

$venvPy = Join-Path $Motor ".venv\Scripts\python.exe"

# 2. Entorno .venv
$t = Get-Date
if (Test-Path $venvPy) {
    Write-Paso "El entorno .venv ya existe: lo reutilizo."
    Add-Resultado "Entorno .venv" $true "ya estaba" $t
} elseif (-not $py) {
    Add-Resultado "Entorno .venv" $false "sin Python no se puede crear" $t
} elseif ($Revisar) {
    Add-Resultado "Entorno .venv" $false "no existe (modo revisar: no se crea)" $t
} else {
    Write-Paso "Creando el entorno .venv..."
    & $py.Exe @($py.Args) -m venv .venv
    $ok = ($LASTEXITCODE -eq 0) -and (Test-Path $venvPy)
    Add-Resultado "Entorno .venv" $ok ($(if ($ok) { "creado" } else { "fallo python -m venv (mira instalar.log)" })) $t
}

# 3. Dependencias
$t = Get-Date
if (-not (Test-Path $venvPy)) {
    Add-Resultado "Dependencias (requirements.txt)" $false "sin .venv no se instalan" $t
} elseif ($Revisar) {
    & $venvPy -c "import faster_whisper, fastapi, yaml, httpx, numpy, av" 2>$null
    $ok = ($LASTEXITCODE -eq 0)
    Add-Resultado "Dependencias (requirements.txt)" $ok ($(if ($ok) { "ya instaladas" } else { "faltan (modo revisar: no se instalan)" })) $t
} else {
    Write-Paso "Instalando dependencias (puede tardar varios minutos la primera vez)..."
    & $venvPy -m pip install --disable-pip-version-check -q --upgrade pip *>> $Log
    & $venvPy -m pip install --disable-pip-version-check -r requirements.txt *>> $Log
    $ok = ($LASTEXITCODE -eq 0)
    Add-Resultado "Dependencias (requirements.txt)" $ok ($(if ($ok) { "instaladas" } else { "fallo pip install (mira instalar.log)" })) $t
}

# 4. ffmpeg y ffprobe
$t = Get-Date
$tieneFfmpeg = [bool](Get-Command ffmpeg -ErrorAction SilentlyContinue) -and [bool](Get-Command ffprobe -ErrorAction SilentlyContinue)
if (-not $tieneFfmpeg -and -not $Revisar -and -not $SinPreguntar) {
    if (Get-Command winget -ErrorAction SilentlyContinue) {
        $r = Read-Host "Falta ffmpeg. Lo instalo con winget (Gyan.FFmpeg)? [s/N]"
        if ($r -match '^(s|si|y|yes)$') {
            Write-Paso "Instalando ffmpeg con winget..."
            winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements *>> $Log
            # winget deja ffmpeg en el PATH del usuario: se recarga para esta ventana.
            $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
            $tieneFfmpeg = [bool](Get-Command ffmpeg -ErrorAction SilentlyContinue) -and [bool](Get-Command ffprobe -ErrorAction SilentlyContinue)
        }
    } else {
        Write-Paso "Falta ffmpeg y no hay winget: bajalo de https://www.gyan.dev/ffmpeg/builds/ y agrega su carpeta bin al PATH."
    }
}
if ($tieneFfmpeg) {
    $v = (& ffmpeg -version 2>$null | Select-Object -First 1)
    Add-Resultado "ffmpeg y ffprobe" $true "$v" $t
} else {
    Add-Resultado "ffmpeg y ffprobe" $false "faltan" $t
}

# 5. El motor responde
$t = Get-Date
if (Test-Path $venvPy) {
    & $venvPy scripts\validar_recetas.py --help *> $null
    $ok = ($LASTEXITCODE -eq 0)
    Add-Resultado "El motor responde" $ok ($(if ($ok) { "validar_recetas.py --help" } else { "no responde (mira instalar.log)" })) $t
} else {
    Add-Resultado "El motor responde" $false "sin .venv no se puede probar" $t
}

# Resumen
$total = [math]::Round(((Get-Date) - $inicioTotal).TotalSeconds, 1)
Write-Host ""
Write-Host "Resumen"
foreach ($r in $Resultados) {
    $marca = if ($r.Ok) { "[OK]" } else { "[FALTA]" }
    $linea = "{0,-8} {1,-34} {2,6} s  {3}" -f $marca, $r.Que, $r.Segundos, $r.Nota
    Write-Host $linea
    Add-Content -Path $Log -Value $linea -Encoding utf8
}
Write-Paso "Tiempo total: $total s"
$faltan = @($Resultados | Where-Object { -not $_.Ok }).Count
if ($faltan -eq 0) {
    Write-Paso "Listo. Ahora, en Claude, corre /creator-os:instalar con la carpeta del cliente."
    exit 0
}
Write-Paso "Quedaron $faltan cosas pendientes. Arreglalas y vuelve a abrir el instalador."
exit 1
