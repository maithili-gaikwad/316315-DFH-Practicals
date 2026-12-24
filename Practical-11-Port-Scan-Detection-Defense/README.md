# Practical 11: Defensive Port-Scan Detection and Network Hardening

## Aim
Analyze firewall connection logs to detect vertical port scanning activity and apply defensive network hardening measures against unauthorized service enumeration.

## Course Outcome
CO4 - Identify various types of cyber attacks.

## Defensive Concepts
- **Vertical Port Scan**: A single source IP probes many distinct destination ports on a host in a short window.
- **Horizontal Scan**: A single source IP probes the same port across many hosts on a subnet.
- **Mitigation Controls**: Default-deny inbound firewall rules, disabling unused services, disabling verbose service banners, and configuring IDS/IPS scan threshold rules (e.g., Snort/Suricata/Fail2Ban).

## Execution
```bash
python detect_port_scans.py
```
