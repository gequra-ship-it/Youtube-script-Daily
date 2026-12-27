# Windows Local GPU One-Click Pixelcore Renderer for Miya's Exit Interview
# Usage (from mystery/):
#   .\render_win.ps1 knock-sample -Preview
#   .\render_win.ps1 knock-sample -Models C:\kokoro
#   .\render_win.ps1 what-knocked-beneath-seventh-street -Models C:\kokoro -Deliver out
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Slug,
    [string]$Models = ".",
    [string]$Out = "",
    [string]$Quality = "",
    [string]$Gpu = "d3d11",
    [string]$Deliver = "",
    [switch]$Preview,
    [switch]$VoiceOnly,
    [switch]$Force,
    [switch]$NoIntroOutro,
    [switch]$AllowSoftware
)

$ErrorActionPreference = "Stop"
$VideoDir = Join-Path "videos" $Slug
if (-not (Test-Path $VideoDir)) {
    throw "Video folder not found: $VideoDir"
}

if (-not $Out) {
    New-Item -ItemType Directory -Force -Path "out" | Out-Null
    $Out = Join-Path "out" "$Slug.mp4"
}

$argsList = @("tools/build/render.py", $VideoDir)
if ($Preview) {
    $argsList += "--preview"
} else {
    $argsList += @($Out, "--models", $Models, "--gpu", $Gpu)
    if ($VoiceOnly)     { $argsList += "--voice-only" }
    if ($Quality)       { $argsList += @("--quality", $Quality) }
    if ($Force)         { $argsList += "--force" }
    if ($NoIntroOutro)  { $argsList += "--no-intro-outro" }
    if ($AllowSoftware) { $argsList += "--allow-software" }
    if ($Deliver)       { $argsList += @("--deliver", $Deliver) }
}

Write-Host "Running: python $($argsList -join ' ')" -ForegroundColor Cyan
& python @argsList
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}
