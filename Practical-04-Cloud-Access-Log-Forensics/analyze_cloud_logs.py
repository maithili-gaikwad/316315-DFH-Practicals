import json
import os


SENSITIVE_ACTIONS = {"PERMISSION_CHANGE_PUBLIC", "BULK_DOWNLOAD", "DELETE_AUDIT_TRACE"}


def analyze_logs(logs):
    user_last_country = {}
    findings = []

    for entry in logs:
        user = entry["user"]
        country = entry["country"]
        action = entry["action"]
        status = entry["status"]

        if user in user_last_country and user_last_country[user] != country:
            findings.append(
                f"[GEO ANOMALY] {entry['timestamp']} | {user} switched from {user_last_country[user]} to {country} ({entry['ip']})"
            )
        user_last_country[user] = country

        if status == "FAILED":
            findings.append(
                f"[FAILED ACCESS] {entry['timestamp']} | {user} failed {action} from {entry['ip']}"
            )

        if action in SENSITIVE_ACTIONS:
            findings.append(
                f"[HIGH-RISK ACTION] {entry['timestamp']} | {user} performed {action} on {entry['resource']} from {entry['ip']}"
            )

    return findings


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "cloud_audit_logs.json"), "r", encoding="utf-8") as f:
        logs = json.load(f)

    print(f"Total cloud log entries analyzed: {len(logs)}")
    alerts = analyze_logs(logs)
    print(f"Suspicious indicators detected  : {len(alerts)}\n")
    for alert in alerts:
        print(" -", alert)


if __name__ == "__main__":
    main()
