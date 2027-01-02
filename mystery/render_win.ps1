# One episode on this PC: narration, pictures, sound, film and delivery folder; with -Upload also Google Drive.
# Usage (from mystery/):
#   .\render_win.ps1 <slug>               film and <out>\<slug>\ (film, subtitles, metadata, thumbnail)
#   .\render_win.ps1 <slug> -Upload       the same, then Google Drive, then the work drive is cleaned up
#   .\render_win.ps1 <slug> -VoiceOnly    only the narration (gives contact_sheet.mjs and film_check.mjs the real times)
#   .\render_win.ps1 <slug> -Preview      the page in a browser
# First tools/check/episode_check.py looks whether the episode is ready (not with -VoiceOnly); -NoCheck leaves that out, for a test film.
# Cache, temporary files and films go where tools/store.py says: D:\Mystery-Work, never C:. An interrupted render goes on where it stopped.
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Slug,
    [string]$Models = "",
    [string]$Quality = "",
    [string]$Gpu = "auto",
    [string]$Deliver = "",
    [string]$To = "gdrive:",
    [switch]$Preview,
    [switch]$VoiceOnly,
    [switch]$Force,
    [switch]$AllowSoftware,
    [switch]$Upload,
    [switch]$NoCheck,
    [switch]$HighPriority
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$env:PYTHONUTF8 = "1"
$VideoDir = Join-Path "videos" $Slug
if (-not (Test-Path (Join-Path $VideoDir "video.json"))) { throw "Video folder not found: $VideoDir" }

# From here on the exit codes decide: with "Stop", PowerShell 5.1 ends the run at the first line a program writes to a redirected stderr
$ErrorActionPreference = "Continue"

if ($Preview) {
    & python -u tools/build/render.py $VideoDir --preview
    exit $LASTEXITCODE
}

if (-not $HighPriority) {
    # Inherited by python, node, Chrome and ffmpeg, so that the desktop stays usable
    try { [System.Diagnostics.Process]::GetCurrentProcess().PriorityClass = "BelowNormal" } catch {}
    $halfCores = [Math]::Max(2, [Math]::Min(4, [int]([Environment]::ProcessorCount / 2)))
    if (-not $env:OMP_NUM_THREADS) { $env:OMP_NUM_THREADS = "$halfCores" }
    if (-not $env:OPENBLAS_NUM_THREADS) { $env:OPENBLAS_NUM_THREADS = "$halfCores" }
}

if (-not $VoiceOnly -and -not $NoCheck) {
    & python -u tools/check/episode_check.py $Slug
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}
if ($Upload -and -not $VoiceOnly) {
    & python -u tools/build/drive.py ready $VideoDir --to $To
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

if (-not $Models) { $Models = (& python tools/store.py models) }
if (-not $Deliver) { $Deliver = Join-Path (& python tools/store.py out) $Slug }

$argsList = @("tools/build/render.py", $VideoDir, "--models", $Models, "--gpu", $Gpu)
if ($VoiceOnly) { $argsList += "--voice-only" } else { $argsList += @("--deliver", $Deliver) }
if ($Quality)       { $argsList += @("--quality", $Quality) }
if ($Force)         { $argsList += "--force" }
if ($AllowSoftware) { $argsList += "--allow-software" }

Write-Host "Running: python -u $($argsList -join ' ')" -ForegroundColor Cyan
& python -u @argsList
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
if ($VoiceOnly) { exit 0 }

# Loudness, black or frozen stretches, sixteen frames: said out loud for a person, it does not hold the film back
$Sheet = "$Deliver" + "_qa.jpg"
& node tools/check/contact_sheet.mjs --qa (Join-Path $Deliver "$Slug.mp4") --out $Sheet
if ($LASTEXITCODE -ne 0) { Write-Host "::warning::look at the film before it is published, see the lines above and $Sheet" }

if ($Upload) {
    & python -u tools/build/drive.py push $VideoDir $Deliver --to $To
    exit $LASTEXITCODE
}
exit 0
