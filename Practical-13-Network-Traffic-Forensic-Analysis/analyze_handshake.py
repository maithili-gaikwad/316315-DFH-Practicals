import json
import os


def analyze_packets(packets):
    print("=== Packet Capture Forensic Analysis ===")
    syn_seen = False
    syn_ack_seen = False
    ack_seen = False
    cleartext_findings = []

    for pkt in packets:
        print(
            f"#{pkt['no']:2d} | {pkt['time']}s | {pkt['src']:13s} -> {pkt['dst']:13s} | {pkt['proto']:4s} | {pkt['info']}"
        )
        flags = pkt["flags"]
        if flags == "SYN":
            syn_seen = True
        elif flags == "SYN,ACK" and syn_seen:
            syn_ack_seen = True
        elif flags == "ACK" and syn_ack_seen:
            ack_seen = True

        if pkt["proto"] in ("HTTP", "FTP"):
            cleartext_findings.append(
                f"Packet #{pkt['no']} ({pkt['proto']}): {pkt['src']} -> {pkt['dst']} | {pkt['info']}"
            )

    print("\n=== TCP Three-Way Handshake Verification ===")
    print("SYN -> SYN,ACK -> ACK Complete:", syn_seen and syn_ack_seen and ack_seen)

    print("\n=== Unencrypted Protocol Evidence (HTTP / FTP) ===")
    for item in cleartext_findings:
        print(" -", item)
    print("Recommendation: Migrate HTTP to HTTPS (TLS 1.3) and FTP to SFTP/FTPS.")


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "sample_packets.json"), "r", encoding="utf-8") as f:
        packets = json.load(f)
    analyze_packets(packets)


if __name__ == "__main__":
    main()
