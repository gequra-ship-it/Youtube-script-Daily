# Windows Local GPU Environment Check for Miya's Exit Interview (Pixelcore Plan B)
# Run from mystery/:  .\check_gpu.ps1
$ErrorActionPreference = "Continue"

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

# 3. Python + audio deps
$pyVer = & python --version 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "[OK] Python: $pyVer" -ForegroundColor Green
    & python -c "import kokoro_onnx, soundfile, numpy; print('[OK] Python packages: kokoro_onnx, soundfile, numpy')" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[WARN] Missing Python TTS packages -> pip install kokoro-onnx soundfile numpy pillow" -ForegroundColor Yellow
    }
} else {
    Write-Host "[MISSING] Python 3.12+ -> winget install Python.Python.3.12" -ForegroundColor Red
}

# 4. Chrome + Hardware WebGL2 (D3D11 ANGLE)
Write-Host "`nChecking Chrome Hardware WebGL2 GPU..." -ForegroundColor Cyan
& node tools/build/capture_pixelcore.mjs --check-gpu
if ($LASTEXITCODE -eq 0) {
    Write-Host "`nREADY: Hardware GPU acceleration is active for fast 1080p Pixelcore rendering!" -ForegroundColor Green
} else {
    Write-Host "`n[WARN] Hardware WebGL2 check failed (exit $LASTEXITCODE). Update GPU drivers or try --gpu vulkan." -ForegroundColor Yellow
}
