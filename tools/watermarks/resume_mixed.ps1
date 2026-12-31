# Resume this workstation's frozen run. Never create a replacement checkpoint.
$ErrorActionPreference = "Stop"
$packages = (Resolve-Path (Join-Path $PSScriptRoot "../../pkgs")).Path
$root = Join-Path $packages ".wm-env/native-fp/mixed-full"
$python = Join-Path $packages ".wm-metrics/Scripts/python.exe"
$gpu = Join-Path $packages ".wm-env/gpu"
if (Test-Path -LiteralPath "$root/pause") { throw "Paused by operator" }
if (Test-Path -LiteralPath "$root/summary.json") { throw "Run already finished" }
foreach ($file in @("index.sqlite","run.sqlite","exclude.txt","frozen/mixed_full.py","frozen/mixed_index.py")) {
    if (!(Test-Path -LiteralPath "$root/$file")) { throw "Missing $file" }
}
$env:WM_DATA = Join-Path $packages ".wm-env/independent"
$env:PYTHONPATH = "$root/frozen;$gpu"
$env:CUDA_PATH = "$gpu/nvidia/cuda_runtime"
$env:WM_NVRTC = "$gpu/nvidia/cuda_nvrtc/bin"
$env:PATH = "$env:CUDA_PATH/bin;$env:WM_NVRTC;$env:PATH"
$env:CUPY_CACHE_DIR = "$gpu/cache"
$env:PYTHONUTF8 = "1"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:MKL_NUM_THREADS = "1"
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
foreach ($job in @("index","full")) {
    $pidFile = "$root/$job.pid"
    if (Test-Path -LiteralPath $pidFile) {
        $previous = [int](Get-Content -Raw -LiteralPath $pidFile)
        if (Get-Process -Id $previous -ErrorAction SilentlyContinue) {
            Write-Output "Skipping $job because PID $previous exists"
            continue
        }
    }
    if ($job -eq "index") {
        $last = Get-Content -LiteralPath "$root/index.log" -Tail 1
        if ($last -match '^\d+ (\d+) ' -and [int]$Matches[1] -ge 4250000) { continue }
    }
    foreach ($ext in @("log","err")) {
        if (Test-Path -LiteralPath "$root/$job.$ext") {
            Copy-Item -LiteralPath "$root/$job.$ext" -Destination "$root/$job-$stamp.$ext"
        }
    }
    $worker = Start-Process -FilePath $python -WindowStyle Hidden -WorkingDirectory $root -ArgumentList @("-u","frozen/mixed_$job.py",".") -RedirectStandardOutput "$root/$job.log" -RedirectStandardError "$root/$job.err" -PassThru
    $worker.Id | Set-Content -LiteralPath $pidFile
    $worker.PriorityClass = "BelowNormal"
    Write-Output "Started $job process $($worker.Id)"
}
