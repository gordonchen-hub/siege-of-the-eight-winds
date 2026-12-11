param(
    [ValidatePattern('^[A-Za-z0-9._-]+$')]
    [string]$ReleaseName = ('towerdefence-web-itchio-' + (Get-Date -Format 'yyyyMMdd-HHmmss')),
    [switch]$RunTests,
    [switch]$BrowserCheck
)

$ErrorActionPreference = 'Stop'
$releaseWorkspace = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$releaseSdk = (Resolve-Path -LiteralPath (Join-Path $releaseWorkspace '..\..')).Path
$releaseOutput = Join-Path $releaseWorkspace ('output\' + $ReleaseName)
$releasePython = Join-Path $releaseSdk 'lib\py3-windows-x86_64\python.exe'
$releaseRenpy = Join-Path $releaseSdk 'renpy.py'
$releaseLauncher = Join-Path $releaseSdk 'launcher'

if ((Test-Path -LiteralPath $releaseOutput) -or (Test-Path -LiteralPath ($releaseOutput + '.zip'))) {
    throw 'Output already exists. Choose another ReleaseName; existing builds are never overwritten.'
}

Push-Location -LiteralPath $releaseWorkspace
try {
    & python -X utf8 (Join-Path $PSScriptRoot 'prepare_web_release.py')
    if ($LASTEXITCODE -ne 0) { throw 'Lossless asset preparation failed.' }
    $releaseReportFile = Get-ChildItem -LiteralPath (Join-Path $releaseWorkspace 'output') -File -Filter 'web-release-assets-*.json' |
        Sort-Object LastWriteTime -Descending | Select-Object -First 1
    $releaseReport = Get-Content -LiteralPath $releaseReportFile.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
    $releaseStage = $releaseReport.stage_project
    if (-not ([IO.Path]::GetFullPath($releaseStage)).StartsWith((Join-Path $releaseWorkspace 'tmp') + '\', [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Refusing a staging directory outside this workspace.'
    }
    & $releasePython $releaseRenpy $releaseStage lint
    if ($LASTEXITCODE -ne 0) { throw 'RenPy lint failed.' }
    if ($RunTests) {
        & $releasePython $releaseRenpy $releaseStage test --overwrite-screenshots
        if ($LASTEXITCODE -ne 0) { throw 'Staged game tests failed.' }
    }
    & $releasePython $releaseRenpy $releaseLauncher web_build $releaseStage --destination $releaseOutput
    if ($LASTEXITCODE -ne 0) { throw 'RenPy web build failed.' }
    if ($BrowserCheck) {
        & python -X utf8 (Join-Path $PSScriptRoot 'verify_web_release.py') $releaseOutput
    } else {
        & python -X utf8 (Join-Path $PSScriptRoot 'verify_web_release.py') $releaseOutput --audit-only
    }
    if ($LASTEXITCODE -ne 0) { throw 'Release validation failed. Do not upload this build.' }
    Write-Host ('UPLOAD THIS FILE: ' + $releaseOutput + '.zip')
} finally {
    Pop-Location
}
