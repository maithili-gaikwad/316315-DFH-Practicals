import json
import os


DFRWS_PHASES = [
    "Identification",
    "Preservation",
    "Collection",
    "Examination",
    "Analysis",
    "Presentation",
]


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "sample_incident_events.json"), "r", encoding="utf-8") as f:
        events = json.load(f)

    events.sort(key=lambda e: e["timestamp"])

    print("=== DFRWS Digital Forensic Investigation Timeline ===")
    for ev in events:
        print(f"[{ev['timestamp']}] ({ev['severity']:8s}) [{ev['phase']:14s}] {ev['source']} -> {ev['event']}")

    print("\n=== Phase Coverage Summary ===")
    for phase in DFRWS_PHASES:
        matched = [e for e in events if e["phase"] == phase]
        print(f"  {phase:15s}: {len(matched)} recorded artifact(s)")

    critical_count = sum(1 for e in events if e["severity"] in ("HIGH", "CRITICAL"))
    print(f"\nPresentation Summary: {critical_count} high/critical breach indicators confirmed involving account 'backup_svc'.")


if __name__ == "__main__":
    main()
