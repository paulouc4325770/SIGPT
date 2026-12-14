$ErrorActionPreference = 'Stop'

$raiz = Split-Path -Parent $PSScriptRoot
$mysqlRaiz = 'C:\Users\Carlos\Tools\mysql\mysql-8.4.9-winx64'
$mysqld = Join-Path $mysqlRaiz 'bin\mysqld.exe'
$mysqladmin = Join-Path $mysqlRaiz 'bin\mysqladmin.exe'
$myIni = Join-Path $mysqlRaiz 'my.ini'
$jar = Join-Path $raiz 'target\sigpt-1.0.0.jar'
$logs = Join-Path $env:LOCALAPPDATA 'Temp\opencode'

if (-not (Test-Path $mysqld) -or -not (Test-Path $myIni)) {
    throw 'No se encontro la instalacion local configurada de MySQL.'
}

$mysqlActivo = Get-NetTCPConnection -LocalPort 3306 -State Listen -ErrorAction SilentlyContinue
if (-not $mysqlActivo) {
    Start-Process -FilePath $mysqld -ArgumentList "--defaults-file=$myIni" -WindowStyle Hidden
    $disponible = $false
    for ($intento = 0; $intento -lt 20; $intento++) {
        Start-Sleep -Milliseconds 500
        & $mysqladmin --protocol=tcp -h 127.0.0.1 -P 3306 -u root ping 2>$null | Out-Null
        if ($LASTEXITCODE -eq 0) {
            $disponible = $true
            break
        }
    }
    if (-not $disponible) {
        throw 'MySQL no respondio en el puerto 3306.'
    }
    Write-Host 'MySQL iniciado.' -ForegroundColor Green
} else {
    Write-Host 'MySQL ya estaba iniciado.' -ForegroundColor DarkGreen
}

if (-not (Test-Path $jar)) {
    Push-Location $raiz
    try {
        & mvn -B -ntp -DskipTests package
        if ($LASTEXITCODE -ne 0) { throw 'No se pudo construir SIGPT.' }
    } finally {
        Pop-Location
    }
}

$aplicacionActiva = Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue
if (-not $aplicacionActiva) {
    New-Item -ItemType Directory -Force -Path $logs | Out-Null
    Start-Process -FilePath 'java' -ArgumentList '-jar', $jar -WorkingDirectory $raiz `
        -RedirectStandardOutput (Join-Path $logs 'sigpt-app.out.log') `
        -RedirectStandardError (Join-Path $logs 'sigpt-app.err.log') -WindowStyle Hidden
    Write-Host 'SIGPT iniciado.' -ForegroundColor Green
} else {
    Write-Host 'SIGPT ya estaba iniciado.' -ForegroundColor DarkGreen
}

Write-Host 'Abrir: http://localhost:8080/seguridad/login' -ForegroundColor Cyan
