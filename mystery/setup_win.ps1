# One-Time Windows PC Setup for Miya's Exit Interview (Pixelcore Plan B)
# Run once from mystery/:  .\setup_win.ps1
param(
    [string]$Models = (Join-Path $env:USERPROFILE "tts"),
    [switch]$SkipPip
)

$ErrorActionPreference = "Stop"
Write-Host "=== Miya's Exit Interview — Windows PC Setup ===" -ForegroundColor Cyan

# 1. Verify required CLIs (Node.js, ffmpeg, Python, rclone)
$missing = @()
if (-not (Get-Command node -ErrorAction SilentlyContinue))   { $missing += "Node.js 22+ -> winget install OpenJS.NodeJS.LTS" }
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { $missing += "ffmpeg      -> winget install Gyan.FFmpeg" }
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { $missing += "Python 3.12 -> winget install Python.Python.3.12" }

if ($missing.Count -gt 0) {
    Write-Host "`nMissing required tools:" -ForegroundColor Red
    $missing | ForEach-Object { Write-Host "  - $_" -ForegroundColor Yellow }
    throw "Install the missing tools above, reopen PowerShell, and run .\setup_win.ps1 again."
}

# 2. Install Python TTS & audio dependencies
if (-not $SkipPip) {
    Write-Host "`n[1/4] Installing Python packages (numpy, scipy, pillow, soundfile, kokoro-onnx)..." -ForegroundColor Cyan
    & python -m pip install --upgrade numpy scipy pillow soundfile "kokoro-onnx==0.6.1"
    if ($LASTEXITCODE -ne 0) { throw "pip install failed." }
}

# 3. Download Kokoro v1.0 voice models if missing
Write-Host "`n[2/4] Checking Kokoro TTS models in: $Models" -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $Models | Out-Null
$baseUrl = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
foreach ($file in @("kokoro-v1.0.onnx", "voices-v1.0.bin")) {
    $dest = Join-Path $Models $file
    if (-not (Test-Path $dest) -or (Get-Item $dest).Length -lt 1048576) {
        Write-Host "  Downloading $file ..." -ForegroundColor Yellow
        & curl.exe -fL --retry 3 -o $dest "$baseUrl/$file"
        if ($LASTEXITCODE -ne 0) { throw "Failed to download $file" }
    } else {
        Write-Host "  [OK] $file" -ForegroundColor Green
    }
}

# 4. Check rclone for Google Drive auto-upload (-Upload)
Write-Host "`n[3/4] Checking rclone (Google Drive upload)..." -ForegroundColor Cyan
if (Get-Command rclone -ErrorAction SilentlyContinue) {
    $remotes = (& rclone listremotes 2>$null) -join " "
    if ($remotes -match "gdrive:") {
        Write-Host "  [OK] rclone + gdrive: remote configured." -ForegroundColor Green
    } else {
        Write-Host "  [WARN] rclone is installed, but 'gdrive:' remote is not configured yet." -ForegroundColor Yellow
        Write-Host "         Run 'rclone config' -> n -> name: gdrive -> drive -> follow browser login." -ForegroundColor Yellow
    }
} else {
    Write-Host "  [WARN] rclone not installed (needed for -Upload). Install via: winget install Rclone.Rclone" -ForegroundColor Yellow
}

# 5. Run GPU & environment verification
Write-Host "`n[4/4] Verifying Chrome Hardware WebGL2 GPU..." -ForegroundColor Cyan
& .\check_gpu.ps1 -Models $Models

Write-Host "`n=== Setup complete! Next command to render & upload Episode 1 ===" -ForegroundColor Green
Write-Host "  .\render_win.ps1 what-knocked-beneath-seventh-street -Upload" -ForegroundColor White
