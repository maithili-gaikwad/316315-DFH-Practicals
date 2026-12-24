# Practical 02: DFRWS Investigative Model Case Investigation

## Aim
Study the Digital Forensics Research Workshop (DFRWS) Investigative Model and apply its six phases to a simulated unauthorized access and data breach scenario.

## Course Outcome
CO2 - Apply various Digital Forensic Investigation Models.

## Simulated Incident Scenario
An unauthorized actor compromised a service account (`backup_svc`) at 02:14 UTC, archived payroll records (`/srv/finance/payroll_2026.csv`), and transferred 48 MB externally.

## DFRWS Model Application

1. **Identification**: SIEM alerted on repeated failed logins followed by an off-hours login from `198.51.100.42`.
2. **Preservation**: Incident responder isolated the host, preserved volatile RAM, recorded running processes, and sealed evidence with SHA-256 hashes.
3. **Collection**: Created a verified bit-stream forensic image of the server disk and collected auth, file-audit, and firewall logs under strict Chain of Custody.
4. **Examination**: Filtered log entries around the 02:10–02:20 UTC window to locate the archive creation (`/tmp/export.tar.gz`).
5. **Analysis**: Correlated authentication logs, file-audit events, and firewall outbound bytes to establish unauthorized exfiltration.
6. **Presentation**: Produced a chronological timeline report with verified hash values and remediation recommendations (rotate `backup_svc` credentials, restrict SSH IP allowlist, enforce MFA).

## Execution
```bash
python dfrws_timeline.py
```
