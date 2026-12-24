import csv
import os


ICMP_PPS_THRESHOLD = 100
SYN_PPS_THRESHOLD = 150


def analyze_traffic(csv_path):
    print("=== DoS Traffic Anomaly Detection Report ===")
    alerts = 0
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sec = row["second"]
            src = row["src_ip"]
            proto = row["protocol"].upper()
            pkts = int(row["packet_count"])
            syns = int(row["syn_only_count"])

            if proto == "ICMP" and pkts >= ICMP_PPS_THRESHOLD:
                alerts += 1
                print(
                    f"[ALERT] t={sec}s | {src:12s} | ICMP Flood Anomaly ({pkts} pps) -> Mitigation: Apply ICMP rate limiting."
                )
            elif proto == "TCP" and syns >= SYN_PPS_THRESHOLD and (syns / max(pkts, 1)) > 0.85:
                alerts += 1
                print(
                    f"[ALERT] t={sec}s | {src:12s} | TCP SYN Flood Anomaly ({syns}/{pkts} SYN) -> Mitigation: Enable SYN cookies and backlog tuning."
                )

    print(f"\nTotal DoS anomaly windows detected: {alerts}")


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    analyze_traffic(os.path.join(base, "sample_traffic_log.csv"))


if __name__ == "__main__":
    main()
