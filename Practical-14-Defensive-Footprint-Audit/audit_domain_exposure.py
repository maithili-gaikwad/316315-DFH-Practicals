import json
import os


def audit_exposure(record):
    print(f"=== Defensive Public Footprint Audit: {record['domain']} ===")
    risks = []

    for sub in record["public_subdomains"]:
        if any(tag in sub.lower() for tag in ("dev", "staging", "test", "admin")):
            risks.append(f"Non-production or sensitive subdomain publicly exposed in DNS: {sub}")

    has_spf = any("v=spf1" in txt for txt in record["dns_txt_records"])
    if not has_spf:
        risks.append("Missing SPF record (increases email spoofing risk).")

    if not record["dmarc_record"]:
        risks.append("Missing DMARC policy record (add p=quarantine or p=reject).")

    if not record["whois_privacy_enabled"]:
        risks.append("WHOIS registrant privacy is disabled (personal contact metadata exposed).")

    if len(record["public_emails_found"]) > 1:
        risks.append(f"Multiple direct email addresses published publicly: {record['public_emails_found']}")

    print(f"Total Exposure Findings: {len(risks)}\n")
    for idx, r in enumerate(risks, start=1):
        print(f"  {idx}. {r}")


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "sample_domain_records.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    audit_exposure(data)


if __name__ == "__main__":
    main()
