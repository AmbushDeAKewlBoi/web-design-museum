$ErrorActionPreference = "Stop"

$museumDirectory = Join-Path $PSScriptRoot "outputs\web-design-museum"
$museumIndex = Join-Path $museumDirectory "index.html"
$museumUrl = "http://127.0.0.1:8765/#components"

if (-not (Test-Path -LiteralPath $museumIndex)) {
    throw "Museum not found at $museumIndex. Run this launcher from the extracted Web-Design-Museum package root."
}

$existingListener = Get-NetTCPConnection -LocalPort 8765 -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1
if ($existingListener) {
    Start-Process $museumUrl
    Write-Host "The museum is already being served on port 8765. Opened $museumUrl"
    return
}

$codexPython = Join-Path $env:USERPROFILE ".cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
$pythonExecutable = $null
$pythonPrefix = @()

if (Test-Path -LiteralPath $codexPython) {
    $pythonExecutable = $codexPython
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    $pythonExecutable = (Get-Command py).Source
    $pythonPrefix = @("-3")
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonExecutable = (Get-Command python).Source
}

if (-not $pythonExecutable) {
    throw "Python was not found. Install Python 3, then rerun this launcher."
}

Start-Process $museumUrl
Write-Host "Serving the Web Design Museum at $museumUrl"
Write-Host "Keep this window open. Press Ctrl+C to stop the server."

Push-Location $museumDirectory
try {
    & $pythonExecutable @pythonPrefix -m http.server 8765 --bind 127.0.0.1
} finally {
    Pop-Location
}
