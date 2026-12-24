Write-Output "=== Recent Windows System Event Log Warnings & Errors (Last 10) ==="
$sysEvents = Get-WinEvent -FilterHashtable @{ LogName = "System"; Level = 1, 2, 3 } -MaxEvents 10 -ErrorAction SilentlyContinue
if ($sysEvents) {
    $sysEvents | Select-Object TimeCreated, Id, LevelDisplayName, ProviderName | Format-Table -AutoSize
} else {
    Write-Output "No recent System warnings/errors found or access restricted."
}

Write-Output "=== File System / Disk Related Events (NTFS / Disk / FilterManager) ==="
$fsEvents = Get-WinEvent -FilterHashtable @{ LogName = "System" } -MaxEvents 200 -ErrorAction SilentlyContinue |
    Where-Object { $_.ProviderName -match "Ntfs|Disk|FilterManager|volsnap" } |
    Select-Object -First 10 TimeCreated, Id, ProviderName, LevelDisplayName
if ($fsEvents) {
    $fsEvents | Format-Table -AutoSize
} else {
    Write-Output "No matching file system provider entries in the latest 200 System events."
}

Write-Output "=== Security Audit Log Check (Requires Administrator) ==="
try {
    $secEvents = Get-WinEvent -FilterHashtable @{ LogName = "Security"; Id = 4624, 4625, 4663 } -MaxEvents 10 -ErrorAction Stop
    $secEvents | Select-Object TimeCreated, Id, LevelDisplayName, ProviderName | Format-Table -AutoSize
} catch {
    Write-Output "Security Event Log requires elevated Administrator privileges to inspect (Event IDs 4624/4625/4663)."
}
