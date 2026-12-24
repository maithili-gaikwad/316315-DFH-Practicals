# Practical 01: CPU/Memory Anomaly Monitoring and Windows Memory Dump Analysis

## Aim
1. Monitor CPU and Memory utilization to detect anomalous or unauthorized process activations (high CPU relative to memory footprint).
2. Configure and create a complete memory dump on Windows.
3. Inspect a memory dump using Windows Debugging Tools (WinDbg / WDK).

## Course Outcome
CO1 - Explain digital forensics investigation process.

## Procedure

### Part A: Monitor CPU and Memory Utilization
Run the PowerShell monitoring script:
```powershell
powershell -ExecutionPolicy Bypass -File .\monitor_processes.ps1
```

### Part B: Configure Complete Memory Dump in Windows
1. Open **Control Panel > System > Advanced system settings**.
2. Under **Startup and Recovery**, click **Settings**.
3. Under **Write debugging information**, select **Complete memory dump** (default path: `%SystemRoot%\MEMORY.DMP`).
4. Ensure the paging file size on the OS drive is at least equal to installed physical RAM plus 257 MB.

### Part C: Reading a Memory Dump with WinDbg (WDK)
1. Install **Windows Driver Kit (WDK)** / **WinDbg** from Microsoft.
2. Open WinDbg as Administrator and select **File > Open dump file > MEMORY.DMP**.
3. Configure symbol path: `.sympath srv*C:\Symbols*https://msdl.microsoft.com/download/symbols` and run `.reload`.
4. Run `!analyze -v` and `!process 0 0` to inspect active processes at crash/capture time.
