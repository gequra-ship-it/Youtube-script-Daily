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

Write-Host "`n=== 2/3: Registering auto-start Logon Task for current user ($env:USERNAME) ===" -ForegroundColor Cyan
$taskName = "GitHubActionsRunner-MysteryGPU"
Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue

$action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument "/c `"$RunnerDir\run.cmd`"" -WorkingDirectory $RunnerDir
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit ([TimeSpan]::Zero)
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Highest

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null
Write-Host "[OK] Registered auto-start logon task: $taskName (User: $env:USERNAME)" -ForegroundColor Green

Write-Host "`n=== 3/3: Starting Runner in current user session (full GPU + Python + ffmpeg) ===" -ForegroundColor Cyan
Start-ScheduledTask -TaskName $taskName
Start-Sleep -Seconds 3
$state = (Get-ScheduledTask -TaskName $taskName).State
Write-Host "[OK] Runner task state: $state" -ForegroundColor Green
Write-Host "Done! Tell the AI '전환 완료' and it will immediately trigger Episode 1." -ForegroundColor Cyan
