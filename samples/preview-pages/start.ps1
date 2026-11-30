$ErrorActionPreference = "Stop"

$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$port = 0
$url = ""

if ($env:TEMP) {
  $env:TMP = $env:TEMP
}

foreach ($command in @("python", "py")) {
  if (Get-Command $command -ErrorAction SilentlyContinue) {
    $python = $command
    $arguments = @("-m", "http.server")
    if ($command -eq "py") {
      $arguments = @("-3") + $arguments
    }
    break
  }
}

if (-not $python) {
  throw "Python was not found. Install Python or use start.sh with Node.js."
}

for ($candidate = 9193; $candidate -ge 9000; $candidate--) {
  try {
    $connection = Test-NetConnection -ComputerName 127.0.0.1 -Port $candidate -InformationLevel Quiet -WarningAction SilentlyContinue
  } catch {
    $connection = $false
  }
  if (-not $connection) {
    $port = $candidate
    $url = "http://localhost:$port/samples/preview-pages/"
    break
  }
}

if (-not $port) {
  throw "Ports 9000 through 9193 are all in use. Stop one of the local servers and try again."
}

$portArguments = $arguments + @($port, "--bind", "127.0.0.1", "--directory", $root)
$server = Start-Process -FilePath $python -ArgumentList $portArguments -WindowStyle Hidden -PassThru

try {
  Start-Sleep -Milliseconds 700
  if ($server.HasExited) {
    throw "The local server exited before the browser opened."
  }
  Start-Process $url
  Write-Host "Preview: $url"
  Read-Host "Press Enter to stop the server"
} finally {
  if (-not $server.HasExited) {
    Stop-Process -Id $server.Id
  }
}
