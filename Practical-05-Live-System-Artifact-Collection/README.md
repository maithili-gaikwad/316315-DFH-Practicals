# Practical 05: Live System Volatile Artifact Collection

## Aim
Collect live volatile data on a Windows/Linux system following the Order of Volatility, including logged-in user identity, active network connections, and file creation/access/modification (MAC) timestamps.

## Course Outcome
CO3 - Apply digital Evidence collecting and handling techniques.

## Procedure
1. Prepare a trusted response toolkit on read-only media (`cmd.exe`, Sysinternals `PsLoggedOn`, `netstat`, PowerShell).
2. Capture active user sessions (`whoami`, `query user`, `PsLoggedOn`) and active sockets (`netstat -ano` / `Get-NetTCPConnection`).
3. Record file Creation, Last Access, and Last Write timestamps (`CreationTimeUtc`, `LastAccessTimeUtc`, `LastWriteTimeUtc`).
4. Optionally transfer captured output to a forensic workstation over a verified local socket and hash the collected report.

## Execution
```powershell
powershell -ExecutionPolicy Bypass -File .\collect_live_artifacts.ps1
```
