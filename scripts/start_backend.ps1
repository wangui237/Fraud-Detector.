$outLog = Join-Path $PSScriptRoot '..\\backend_stdout.log'
$errLog = Join-Path $PSScriptRoot '..\\backend_stderr.log'
$python = "C:\\Python314\\python.exe"
$uvicorn = "-m uvicorn backend.app:app --host 127.0.0.1 --port 8000"
Start-Process -FilePath $python -ArgumentList $uvicorn -RedirectStandardOutput $outLog -RedirectStandardError $errLog -WindowStyle Hidden
Write-Output "Backend start requested; stdout: $outLog stderr: $errLog" 
