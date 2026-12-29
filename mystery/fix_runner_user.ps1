# Switch GitHub Actions Windows Runner from NETWORK SERVICE (Session 0)
# to the current logged-in user's desktop session (full GPU + Python + ffmpeg + rclone access),
# and register it as an auto-start Scheduled Task on logon.
# Run once in Administrator PowerShell from mystery/:
#   powershell -ExecutionPolicy Bypass -File .\fix_runner_user.ps1
param(
    [string]$RunnerDir = "C:\actions-runner"
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path (Join-Path $RunnerDir "run.cmd"))) {
    throw "Runner not found at $RunnerDir"
}

Write-Host "=== 1/3: Stopping & removing Session-0 Windows Service (if present) ===" -ForegroundColor Cyan
Push-Location $RunnerDir
try {
    if (Test-Path ".\svc.cmd") {
        & .\svc.cmd stop 2>$null
        & .\svc.cmd uninstall 2>$null
    }
} finally {
    Pop-Location
}

Write-Host "`n=== 2/3: Registering hidden auto-start Logon Task for current user ($env:USERNAME) ===" -ForegroundColor Cyan
$taskName = "GitHubActionsRunner-MysteryGPU"
Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue

$vbsPath = Join-Path $RunnerDir "start_hidden.vbs"
$vbsContent = @"
Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "$RunnerDir"
WshShell.Run "cmd.exe /c ""$RunnerDir\run.cmd""", 0, False
"@
Set-Content -Path $vbsPath -Value $vbsContent -Encoding ASCII

$action = New-ScheduledTaskAction -Execute "wscript.exe" -Argument "//B `"$vbsPath`"" -WorkingDirectory $RunnerDir
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit ([TimeSpan]::Zero)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Highest

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null
Write-Host "[OK] Registered hidden auto-start logon task: $taskName (User: $env:USERNAME)" -ForegroundColor Green

Write-Host "`n=== 3/3: Starting hidden Runner in current user session (no CMD window) ===" -ForegroundColor Cyan
Start-ScheduledTask -TaskName $taskName
Start-Sleep -Seconds 3
Write-Host "[OK] Hidden Runner started! Queued jobs will now run automatically in the background." -ForegroundColor Green
