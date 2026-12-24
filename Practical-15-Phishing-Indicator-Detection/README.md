# Practical 15: Defensive Phishing Indicator Detection and User Awareness

## Aim
Analyze email headers, authentication status (SPF), urgency language, and embedded URLs to detect social-engineering phishing attempts and strengthen human vulnerability defenses.

## Course Outcome
CO5 - Identify social engineering threats and apply defensive awareness controls.

## Key Human & Technical Defenses
- Verify sender and `Reply-To` domain consistency before acting on urgent requests.
- Never enter credentials or OTPs through links received in unsolicited emails.
- Enforce **SPF, DKIM, DMARC**, phishing-resistant **MFA (FIDO2/WebAuthn)**, and email gateway link inspection.

## Execution
```bash
python phishing_detector.py
```
