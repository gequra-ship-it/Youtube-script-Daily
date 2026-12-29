# One-Time Windows PC GitHub Actions Self-Hosted Runner Setup
# Run ONCE in an Administrator PowerShell from mystery/:
#   .\setup_runner_win.ps1 -Token <RUNNER_REGISTRATION_TOKEN>
# Get your token from:
#   https://github.com/gequra-ship-it/Youtube-script-Daily/settings/actions/runners/new
param(
    [Parameter(Mandatory = $true)]
    [string]$Token,
    [string]$RepoUrl = "https://github.com/gequra-ship-it/Youtube-script-Daily",
    [string]$RunnerDir = "C:\actions-runner",
    [string]$RunnerName = "$env:COMPUTERNAME-gpu",
    [switch]$AsService
)

$ErrorActionPreference = "Stop"

Write-Host "=== Step 1/3: Running Windows Pixelcore & TTS setup ===" -ForegroundColor Cyan
& .\setup_win.ps1

if (-not (Get-Command rclone -ErrorAction SilentlyContinue)) {
    Write-Host "Installing rclone via winget..." -ForegroundColor Yellow
    & winget install --id Rclone.Rclone -e --accept-package-agreements --accept-source-agreements
}

Write-Host "`n=== Step 2/3: Downloading latest GitHub Actions Windows Runner ===" -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $RunnerDir | Out-Null
$release = Invoke-RestMethod "https://api.github.com/repos/actions/runner/releases/latest"
$asset = $release.assets | Where-Object { $_.name -match "^actions-runner-win-x64-.*\.zip$" } | Select-Object -First 1
if (-not $asset) { throw "Could not find Windows x64 runner zip in latest release." }

$zipPath = Join-Path $RunnerDir $asset.name
if (-not (Test-Path (Join-Path $RunnerDir "config.cmd"))) {
    Write-Host "Downloading $($asset.name) ..." -ForegroundColor Yellow
    Invoke-WebRequest -Uri $asset.browser_download_url -OutFile $zipPath
    Expand-Archive -Path $zipPath -DestinationPath $RunnerDir -Force
    Remove-Item $zipPath -Force
}

Write-Host "`n=== Step 3/3: Configuring Runner ($RunnerName) ===" -ForegroundColor Cyan
Push-Location $RunnerDir
try {
    $cfgArgs = @(
        "--url", $RepoUrl,
        "--token", $Token,
        "--name", $RunnerName,
        "--labels", "self-hosted,windows,gpu",
        "--unattended",
        "--replace"
    )
    if ($AsService) {
        $cfgArgs += "--runasservice"
    }
    & .\config.cmd @cfgArgs
    if ($LASTEXITCODE -ne 0) { throw "Runner config failed." }

    if ($AsService) {
        Write-Host "`nREADY! Windows Runner is installed as a background service and will auto-pick queued jobs." -ForegroundColor Green
    } else {
        Write-Host "`nREADY! Starting Runner now (keep this window open, or re-run with -AsService as Admin)." -ForegroundColor Green
        & .\run.cmd
    }
} finally {
    Pop-Location
}
