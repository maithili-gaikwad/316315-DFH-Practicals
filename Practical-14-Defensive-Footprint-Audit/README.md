# Practical 14: Defensive Public Footprint and Domain Exposure Audit

## Aim
Audit an organization's own public DNS records, subdomains, email authentication policies (SPF/DMARC), and WHOIS privacy settings to minimize unintended public information exposure.

## Course Outcome
CO5 - Apply defensive auditing and risk reduction techniques.

## Defensive Controls
- Remove internal `dev`, `staging`, and `admin` hostnames from public DNS zones.
- Publish strict **SPF**, **DKIM**, and **DMARC** (`p=reject`) records to prevent domain spoofing.
- Enable WHOIS registrar privacy protection and replace raw staff emails on public pages with contact forms.

## Execution
```bash
python audit_domain_exposure.py
```
