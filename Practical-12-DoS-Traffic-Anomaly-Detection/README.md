# Practical 12: Defensive TCP/ICMP DoS Anomaly Detection and Mitigation

## Aim
Analyze network traffic telemetry to detect TCP SYN flood and ICMP flood Denial-of-Service (DoS) anomalies and study defensive mitigation controls.

## Course Outcome
CO4 - Identify various types of cyber attacks.

## Defensive Mitigation Controls
1. **TCP SYN Cookies**: Prevent SYN queue exhaustion during high half-open connection rates.
2. **ICMP Rate Limiting**: Restrict excessive ICMP echo requests at perimeter routers/firewalls.
3. **Connection Throttling & ACLs**: Cap per-source connection rates and drop spoofed ingress packets (BCP 38).
4. **DDoS Scrubbing / Anycast**: Absorb volumetric spikes upstream before they saturate local links.

## Execution
```bash
python detect_dos_anomaly.py
```
