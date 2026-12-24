$reportPath = Join-Path $PSScriptRoot "live_artifacts_report.txt"
$lines = New-Object System.Collections.Generic.List[string]

$lines.Add("=== Live Forensic Artifact Collection ===")
$lines.Add("Collection UTC Time: $((Get-Date).ToUniversalTime().ToString('yyyy-MM-ddTHH:mm:ssZ'))")
$lines.Add("Hostname           : $env:COMPUTERNAME")
$lines.Add("Current User       : $env:USERDOMAIN\$env:USERNAME")
$lines.Add("")

$lines.Add("=== Active TCP Network Connections (Top 15) ===")
$conns = Get-NetTCPConnection -ErrorAction SilentlyContinue | Select-Object -First 15 LocalAddress, LocalPort, RemoteAddress, RemotePort, State, OwningProcess
$lines.Add(($conns | Format-Table -AutoSize | Out-String))

$lines.Add("=== File MAC Timestamps in Current Directory ===")
$files = Get-ChildItem -Path $PSScriptRoot -File | Select-Object Name, Length, CreationTimeUtc, LastAccessTimeUtc, LastWriteTimeUtc
$lines.Add(($files | Format-Table -AutoSize | Out-String))

$lines | Set-Content -Path $reportPath -Encoding UTF8
Write-Output "Live forensic report saved to: $reportPath"
Get-Content -Path $reportPath | Select-Object -First 25
