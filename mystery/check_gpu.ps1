# Is this PC ready to make films of Miya's Exit Interview? Changes nothing.
# Run from mystery/:  .\check_gpu.ps1 [-Models folder]      (default: where tools/store.py finds them)
param(
    [string]$Models = ""
)

$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot
if (-not $Models) { $Models = "$(& python tools/store.py models)".Trim() }

Write-Host "=== Miya's Exit Interview — Windows Pixelcore GPU Check ===" -ForegroundColor Cyan

# 1. Node.js 22+
$nodeVer = & node --version 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Node.js: $nodeVer" -ForegroundColor Green
} else {
    Write-Host "[MISSING] Node.js 22+ -> winget install OpenJS.NodeJS.LTS" -ForegroundColor Red
}

# 2. ffmpeg
$ffVer = (& ffmpeg -version 2>$null | Select-Object -First 1)
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] ffmpeg: $ffVer" -ForegroundColor Green
} else {
    Write-Host "[MISSING] ffmpeg -> winget install Gyan.FFmpeg" -ForegroundColor Red
}

# 3. Python + audio/TTS deps
$pyVer = & python --version 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Python: $pyVer" -ForegroundColor Green
    & python -c "import kokoro_onnx, soundfile, numpy, scipy, PIL; print('[OK] Python packages: kokoro_onnx, soundfile, numpy, scipy, pillow')" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[WARN] Missing Python packages -> run .\setup_win.ps1" -ForegroundColor Yellow
    }
} else {
    Write-Host "[MISSING] Python 3.12+ -> winget install Python.Python.3.12" -ForegroundColor Red
}

# 4. Kokoro voice models
$onnx = Join-Path $Models "kokoro-v1.0.onnx"
$voices = Join-Path $Models "voices-v1.0.bin"
if ((Test-Path $onnx) -and (Test-Path $voices)) {
    Write-Host "[OK] Kokoro models: $Models" -ForegroundColor Green
} else {
    Write-Host "[INFO] Kokoro models not in $Models yet (setup_win.ps1 fetches them)" -ForegroundColor Yellow
}

# 5. rclone (optional, for -Upload)
if (Get-Command rclone -ErrorAction SilentlyContinue) {
    $remotes = (& rclone listremotes 2>$null) -join " "
    if ($remotes -match "gdrive:") {
        Write-Host "[OK] rclone: gdrive: remote ready" -ForegroundColor Green
    } else {
        Write-Host "[WARN] rclone installed, but 'gdrive:' remote missing -> run 'rclone config'" -ForegroundColor Yellow
    }
} else {
    Write-Host "[INFO] rclone not installed (optional for -Upload) -> winget install Rclone.Rclone" -ForegroundColor Yellow
}

# 6. Chrome with hardware WebGL2 (Vulkan, else Direct3D 11: tools/build/browser.mjs)
Write-Host "`nChecking Chrome Hardware WebGL2 GPU..." -ForegroundColor Cyan
& node tools/build/capture_pixelcore.mjs --check-gpu
if ($LASTEXITCODE -eq 0) {
    Write-Host "`nREADY: Hardware GPU acceleration is active." -ForegroundColor Green
} else {
    Write-Host "`n[WARN] Hardware WebGL2 check failed (exit $LASTEXITCODE). Update GPU drivers or try: node tools/build/capture_pixelcore.mjs --check-gpu --gpu d3d11" -ForegroundColor Yellow
}
