# Practical 09: Read and Interpret Windows OS Event Logs

## Aim
Read and interpret Windows Operating System logs (`System`, `Application`, and `Security`) to identify file system events (`Ntfs`, `Disk`, `FilterManager`) and potential security anomalies (failed logins `4625`, object/file access `4663`, cleared logs `1102`).

## Course Outcome
CO4 - Identify various types of cyber attacks.

## Key Forensic Event IDs
| Event ID | Log Source | Forensic Significance |
| :---: | :--- | :--- |
| `4624` | Security | Successful logon |
| `4625` | Security | Failed logon attempt (brute-force indicator) |
| `4663` | Security | Attempt made to access an audited file or folder |
| `1102` | Security | Audit log was cleared (anti-forensic indicator) |
| `55` / `137` | System (NTFS) | File system corruption or volume anomaly |

## Execution
```powershell
powershell -ExecutionPolicy Bypass -File .\inspect_event_logs.ps1
```
