# Run in PowerShell on the original benchmark workstation.
$ErrorActionPreference = "Stop"
$packages = (Resolve-Path (Join-Path $PSScriptRoot "../../pkgs")).Path
$root = Join-Path $packages ".wm-env/native-fp"
$python = Join-Path $packages ".wm-metrics/Scripts/python.exe"
$run = Join-Path $root "wit"
if (Test-Path -LiteralPath "$run/pause") { throw "Paused by operator" }
if (!(Test-Path -LiteralPath "$run/run.sqlite")) { throw "Missing checkpoint" }
if (Test-Path -LiteralPath "$root/wit.pid") {
    $previous = [int](Get-Content -Raw -LiteralPath "$root/wit.pid")
    if (Get-Process -Id $previous -ErrorAction SilentlyContinue) {
        throw "Previous process ID $previous still exists. Check before resuming."
    }
}
$env:WM_DATA = Join-Path $packages ".wm-env/independent"
$env:PYTHONUTF8 = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
foreach ($extension in @("log","err")) {
    $existing = Join-Path $root "wit.$extension"
    if (Test-Path -LiteralPath $existing) {
        Copy-Item -LiteralPath $existing -Destination "$root/wit-$stamp.$extension"
    }
}
$worker = Start-Process -FilePath $python -WindowStyle Hidden -WorkingDirectory $root -ArgumentList @("-u","frozen/wit_controls.py","wit","--target","3700000","--workers","9") -RedirectStandardOutput "$root/wit.log" -RedirectStandardError "$root/wit.err" -PassThru
$worker.Id | Set-Content -LiteralPath "$root/wit.pid"
$worker.PriorityClass = "BelowNormal"
Write-Output "Started benchmark process $($worker.Id)"
