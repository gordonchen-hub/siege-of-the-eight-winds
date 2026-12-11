[CmdletBinding()]
param(
    [string[]] $TestCase,
    [switch] $Lint,
    [Alias('VerifyFloodgateSave')]
    [switch] $VerifyBattleSaves
)

$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$game = Join-Path $project 'game'
$sdkPython = (Resolve-Path -LiteralPath (Join-Path $project '../../lib/py3-windows-x86_64/python.exe')).Path
$sdkLauncher = (Resolve-Path -LiteralPath (Join-Path $project '../../renpy.py')).Path
$runId = Get-Date -Format 'yyyyMMdd-HHmmss-fff'
$shadow = Join-Path $project "tmp/campaign-tests/$runId"
$shadowGame = Join-Path $shadow 'game'
New-Item -ItemType Directory -Path $shadowGame | Out-Null

foreach ($assetDir in @('audio', 'gui', 'images', 'libs', 'movies')) {
    New-Item -ItemType Junction -Path (Join-Path $shadowGame $assetDir) -Target (Join-Path $game $assetDir) | Out-Null
}

# Compile a fresh copy of the scripts. The shadow has its own game/saves and
# user save directory, because Ren'Py reads and writes both on Windows.
$sourceExtensions = @('.rpy', '.rpym', '.ttf', '.otf')
$sources = @(Get-ChildItem -LiteralPath $game -File)
$sources += Get-ChildItem -LiteralPath (Join-Path $game 'tl') -Recurse -File
foreach ($source in $sources) {
    if ($source.Extension -in $sourceExtensions) {
        $relative = $source.FullName.Substring($game.Length + 1)
        $target = Join-Path $shadowGame $relative
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $target) | Out-Null
        Copy-Item -LiteralPath $source.FullName -Destination $target
    }
}

Write-Output "Isolated project and reports at $shadow"
$savedPrevious = $env:RENPY_PATH_TO_SAVES
$auditPrevious = $env:TD_VERIFY_BATTLE_SAVES
try {
    $env:RENPY_PATH_TO_SAVES = Join-Path $shadow 'user-saves'
    $env:TD_VERIFY_BATTLE_SAVES = if ($VerifyBattleSaves) { '1' } else { '0' }
    if ($Lint) {
        $lintLog = Join-Path $shadow 'lint.log'
        & $sdkPython $sdkLauncher $shadow lint *> $lintLog
        if ($LASTEXITCODE) { throw "Ren'Py lint failed. See $lintLog" }
    }
    $checks = if ($TestCase) { $TestCase } else { 'all' }
    if ($VerifyBattleSaves -and $checks -notcontains 'all' -and
        $checks -notcontains 'td_floodgate_campaign_entry' -and $checks -notcontains 'td_granary_campaign_entry' -and
        $checks -notcontains 'td_night_market_campaign_entry' -and $checks -notcontains 'td_old_bell_campaign_entry' -and
        $checks -notcontains 'td_dye_works_campaign_entry' -and $checks -notcontains 'td_foundry_campaign_entry' -and
        $checks -notcontains 'td_east_store_campaign_entry' -and $checks -notcontains 'td_council_porticoes_campaign_entry' -and
        $checks -notcontains 'td_council_hearing_campaign_entry' -and $checks -notcontains 'td_ferry_campaign_entry' -and
        $checks -notcontains 'td_ferry_landing_campaign_entry' -and $checks -notcontains 'td_salt_weighhouse_campaign_entry' -and
        $checks -notcontains 'td_north_dike_campaign_entry' -and $checks -notcontains 'td_boatyard_campaign_entry' -and
        $checks -notcontains 'td_tide_gauge_campaign_entry' -and
        $checks -notcontains 'td_lower_shoal_campaign_entry' -and $checks -notcontains 'td_upper_sluice_campaign_entry' -and
        $checks -notcontains 'td_skiff_campaign_entry' -and $checks -notcontains 'td_outer_river_campaign_entry' -and
        $checks -notcontains 'td_depot_campaign_entry' -and $checks -notcontains 'td_mine_crossing_campaign_entry' -and
        $checks -notcontains 'td_wax_foundry_campaign_entry' -and $checks -notcontains 'td_seal_archive_campaign_entry' -and
        $checks -notcontains 'td_transfer_hall_campaign_entry' -and $checks -notcontains 'td_east_storehouse_campaign_entry' -and
        $checks -notcontains 'td_cloth_yard_campaign_entry' -and $checks -notcontains 'td_wagon_yard_campaign_entry' -and
        $checks -notcontains 'td_west_warehouse_campaign_entry' -and $checks -notcontains 'td_open_warehouses_campaign_entry' -and
        $checks -notcontains 'td_frost_pond_campaign_entry' -and $checks -notcontains 'td_measuring_house_campaign_entry' -and
        $checks -notcontains 'td_roastery_spiral_campaign_entry') {
        throw 'The save audit requires a campaign entry test that writes and reloads a battle.'
    }
    $failures = @()
    foreach ($check in $checks) {
        $testLog = Join-Path $shadow "$check.log"
        $testArgs = @()
        if ($check -ne 'all') { $testArgs += $check }
        & $sdkPython $sdkLauncher $shadow test @testArgs --overwrite-screenshots *> $testLog
        $result = $LASTEXITCODE
        Select-String -LiteralPath $testLog -Pattern '^Stage \d+ seed|Test cases\s*:|Status:' | ForEach-Object Line
        if ($result) {
            $failures += $check
            Get-Content -LiteralPath $testLog -Tail 44
        }
    }
    if ($failures.Count) { throw "Ren'Py tests failed: $($failures -join ', ')" }
}
finally {
    $env:RENPY_PATH_TO_SAVES = $savedPrevious
    $env:TD_VERIFY_BATTLE_SAVES = $auditPrevious
}
