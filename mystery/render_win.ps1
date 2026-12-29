# Windows Local GPU One-Click Pixelcore Renderer + Drive Uploader for Miya's Exit Interview
# Usage (from mystery/):
#   .\render_win.ps1 what-knocked-beneath-seventh-street -Preview
#   .\render_win.ps1 what-knocked-beneath-seventh-street
#   .\render_win.ps1 what-knocked-beneath-seventh-street -Upload
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string]$Slug,
    [string]$Models = (Join-Path $env:USERPROFILE "tts"),
    [string]$Out = "",
    [string]$Quality = "",
    [string]$Gpu = "d3d11",
    [string]$Deliver = "",
    [string]$RcloneRemote = "gdrive",
    [switch]$Preview,
    [switch]$VoiceOnly,
    [switch]$Force,
    [switch]$NoIntroOutro,
    [switch]$AllowSoftware,
    [switch]$Upload,
    [switch]$HighPriority
)

$ErrorActionPreference = "Stop"
if (-not $Preview -and -not $HighPriority) {
    # Inherited by python, node, Chrome, and ffmpeg so Windows desktop stays responsive
    try { [System.Diagnostics.Process]::GetCurrentProcess().PriorityClass = "BelowNormal" } catch {}
    $halfCores = [Math]::Max(2, [Math]::Min(4, [int]([Environment]::ProcessorCount / 2)))
    if (-not $env:OMP_NUM_THREADS) { $env:OMP_NUM_THREADS = "$halfCores" }
    if (-not $env:OPENBLAS_NUM_THREADS) { $env:OPENBLAS_NUM_THREADS = "$halfCores" }
}
$DriveRootId = "1lBexNbmVvKNahw56d-s2rUVR5Qp76V3i"
$VideoDir = Join-Path "videos" $Slug
if (-not (Test-Path $VideoDir)) {
    throw "Video folder not found: $VideoDir"
}

if (-not $Preview) {
    # Auto-download Kokoro models into $Models if missing
    New-Item -ItemType Directory -Force -Path $Models | Out-Null
    $baseUrl = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
    foreach ($file in @("kokoro-v1.0.onnx", "voices-v1.0.bin")) {
        $dest = Join-Path $Models $file
        if (-not (Test-Path $dest) -or (Get-Item $dest).Length -lt 1048576) {
            Write-Host "Downloading missing Kokoro model: $file -> $dest" -ForegroundColor Yellow
            & curl.exe -fL --retry 3 -o $dest "$baseUrl/$file"
            if ($LASTEXITCODE -ne 0) { throw "Failed to download $file" }
        }
    }
}

if (-not $Out) {
    New-Item -ItemType Directory -Force -Path "out" | Out-Null
    $Out = Join-Path "out" "$Slug.mp4"
}
if ($Upload -and -not $Deliver) {
    $Deliver = Join-Path "out" "${Slug}_deliver"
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

Write-Host "Running: python -u $($argsList -join ' ')" -ForegroundColor Cyan
& python -u @argsList
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

if ($Upload -and -not $Preview -and -not $VoiceOnly) {
    if (-not (Get-Command rclone -ErrorAction SilentlyContinue)) {
        throw "rclone not found. Install via 'winget install Rclone.Rclone' and run 'rclone config' (remote name: $RcloneRemote)."
    }
    $videoJson = Get-Content (Join-Path $VideoDir "video.json") -Raw | ConvertFrom-Json
    $destPath = $videoJson.dest
    if (-not ($destPath -match "^Miya's Exit Interview/\d{2}_")) {
        throw "Invalid dest in video.json: $destPath"
    }
    Write-Host "`nUploading deliverables ($Deliver) -> ${RcloneRemote}:$destPath/" -ForegroundColor Cyan
    & rclone copy $Deliver "${RcloneRemote}:$destPath/" `
        --drive-root-folder-id $DriveRootId `
        --drive-chunk-size 64M `
        --retries 12 --retries-sleep 2m --low-level-retries 3 --timeout 3m `
        --progress
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }
    Write-Host "`nUploaded files on Drive:" -ForegroundColor Green
    & rclone lsl "${RcloneRemote}:$destPath/" --drive-root-folder-id $DriveRootId
}
