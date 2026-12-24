import json
import os
import re


URGENCY_WORDS = ("urgent", "immediately", "suspended", "verify password", "otp", "locked")
IP_URL_RE = re.compile(r"https?://(?:\d{1,3}\.){3}\d{1,3}")


def score_email(mail):
    score = 0
    reasons = []

    from_domain = mail["from"].split("@")[-1].lower()
    reply_domain = mail["reply_to"].split("@")[-1].lower()
    if from_domain != reply_domain:
        score += 30
        reasons.append(f"From domain ({from_domain}) does not match Reply-To domain ({reply_domain})")

    if mail["spf"].lower() != "pass":
        score += 25
        reasons.append(f"SPF authentication did not pass (status={mail['spf']})")

    combined = (mail["subject"] + " " + mail["body"]).lower()
    matched_words = [w for w in URGENCY_WORDS if w in combined]
    if matched_words:
        score += 20
        reasons.append(f"Social engineering urgency/credential keywords: {matched_words}")

    for url in mail["links"]:
        if IP_URL_RE.search(url):
            score += 25
            reasons.append(f"Raw IP-based link detected: {url}")
        elif url.startswith("http://"):
            score += 15
            reasons.append(f"Unencrypted HTTP link detected: {url}")

    verdict = "HIGH RISK (PHISHING LIKELY)" if score >= 50 else ("SUSPICIOUS" if score >= 25 else "LOW RISK (LEGITIMATE)")
    return score, verdict, reasons


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "sample_emails.json"), "r", encoding="utf-8") as f:
        emails = json.load(f)

    print("=== Defensive Phishing Email Indicator Analysis ===")
    for mail in emails:
        score, verdict, reasons = score_email(mail)
        print(f"\n[{mail['id']}] Subject: {mail['subject']}")
        print(f"  Risk Score: {score}/100 | Verdict: {verdict}")
        if reasons:
            for r in reasons:
                print(f"   - {r}")
        else:
            print("   - No phishing indicators detected.")


if __name__ == "__main__":
    main()
