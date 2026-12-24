import csv
import os
from collections import defaultdict


PORT_THRESHOLD = 5


def detect_scans(log_path):
    src_ports = defaultdict(set)
    src_drops = defaultdict(int)

    with open(log_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            src = row["src_ip"]
            src_ports[src].add(int(row["dst_port"]))
            if row["action"].upper() == "DROP":
                src_drops[src] += 1

    print("=== Firewall Log Port-Scan Detection Report ===")
    flagged = False
    for src, ports in src_ports.items():
        status = "PORT SCAN SUSPECTED" if len(ports) >= PORT_THRESHOLD else "NORMAL"
        if status != "NORMAL":
            flagged = True
        print(
            f"Source IP: {src:15s} | Unique Ports: {len(ports):2d} | Dropped: {src_drops[src]:2d} | Status: {status}"
        )
        if status != "NORMAL":
            print("  Targeted Ports:", sorted(ports))
            print("  Recommended Mitigation: Rate-limit or block source IP at perimeter firewall and enable IDS alerting.")

    if not flagged:
        print("No port scanning behavior detected.")


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    detect_scans(os.path.join(base, "sample_firewall_log.csv"))


if __name__ == "__main__":
    main()
