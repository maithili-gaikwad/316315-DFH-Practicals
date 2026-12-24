Write-Output "=== Top Processes by CPU Utilization vs Memory ==="
$procs = Get-Process | Where-Object { $_.CPU -ne $null } | Sort-Object CPU -Descending | Select-Object -First 15
$report = foreach ($p in $procs) {
    $memMB = [math]::Round($p.WorkingSet64 / 1MB, 2)
    $cpuSec = [math]::Round($p.CPU, 2)
    $ratio = if ($memMB -gt 0) { [math]::Round($cpuSec / $memMB, 2) } else { 0 }
    $flag = if ($cpuSec -gt 50 -and $memMB -lt 30) { "REVIEW" } else { "NORMAL" }
    [PSCustomObject]@{
        Name      = $p.ProcessName
        PID       = $p.Id
        CPU_Sec   = $cpuSec
        Memory_MB = $memMB
        CPU_Mem   = $ratio
        Status    = $flag
    }
}
$report | Format-Table -AutoSize

Write-Output "=== Memory Dump Configuration Check ==="
$crash = Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\CrashControl" -ErrorAction SilentlyContinue
if ($null -ne $crash) {
    Write-Output "CrashDumpEnabled Level : $($crash.CrashDumpEnabled)"
    Write-Output "DumpFile Path          : $($crash.DumpFile)"
} else {
    Write-Output "Unable to read CrashControl registry key."
}
