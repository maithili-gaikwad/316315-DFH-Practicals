# Practical 04: Cloud Storage Forensic Log Analysis

## Aim
Investigate data privacy and security breaches in a cloud environment by retrieving and analyzing cloud storage access logs for unauthorized access, impossible-travel logins, public exposure changes, and tampering.

## Course Outcome
CO2 - Apply various Digital Forensic Investigation Models.

## Cloud Log Sources
- **AWS CloudTrail** (`LookupEvents` / S3 Access Logs)
- **Google Workspace / Google Drive Audit Logs** (Admin Console > Reporting > Audit and Investigation)
- **Dropbox Business Activity Logs**

## Execution
```bash
python analyze_cloud_logs.py
```

## Sample Output
```text
Total cloud log entries analyzed: 7
Suspicious indicators detected  : 5

 - [GEO ANOMALY] 2026-12-21T10:12:30Z | rohan@org.edu switched from IN to DE (185.220.101.5)
 - [FAILED ACCESS] 2026-12-21T10:12:30Z | rohan@org.edu failed LOGIN from 185.220.101.5
 - [HIGH-RISK ACTION] 2026-12-21T10:14:10Z | rohan@org.edu performed PERMISSION_CHANGE_PUBLIC on student_records.csv from 185.220.101.5
 - [HIGH-RISK ACTION] 2026-12-21T10:15:04Z | rohan@org.edu performed BULK_DOWNLOAD on student_records.csv from 185.220.101.5
 - [HIGH-RISK ACTION] 2026-12-21T10:16:00Z | rohan@org.edu performed DELETE_AUDIT_TRACE on trash_bin from 185.220.101.5
```
