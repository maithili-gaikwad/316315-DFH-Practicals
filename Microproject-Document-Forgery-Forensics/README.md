# Microproject: Digital Document Forgery and Falsification Case Solved Using Digital Forensics

## Title
Study a case of document forgery / falsification crime solved using digital forensics and implement a PDF metadata and cryptographic hash forensic analyzer.

## Case Overview
A disputed vendor payment contract PDF (`submitted_contract.pdf`) claimed an approved payout of INR 7,50,000, whereas the organization's archived master contract (`original_contract.pdf`) recorded INR 1,50,000. Digital forensic examiners were tasked with verifying authenticity and establishing evidence of falsification.

## Investigation Analysis

### 1. Digital Forensic Investigation Model Used
The investigation followed the **DFRWS (Digital Forensics Research Workshop) Investigative Model**:
- **Identification**: Accounts department flagged the invoice discrepancy against budget approvals.
- **Preservation**: Both the archived contract server copy and the suspect workstation disk were write-blocked and hashed (SHA-256).
- **Collection**: Forensic bit-stream images, email submission attachments, and PDF files were collected with documented Chain of Custody.
- **Examination**: Extracted embedded PDF dictionary metadata (`/CreationDate`, `/ModDate`, `/Creator`, `/Producer`), NTFS MACB timestamps, and SHA-256 digests.
- **Analysis**: Cross-checked hash mismatches, late-night modification timestamps (`23:45 IST`, 4 days after creation), and the presence of a third-party PDF editor (`/Producer PDFEdit-Modified 2.1`) absent from the company's standard software stack.
- **Presentation**: Delivered a verified forensic report with reproducible hash evidence and metadata diffs.

### 2. Ethical Evaluation of the Investigation
The investigation was conducted **ethically**:
- Proper management authorization and legal warrant were obtained prior to workstation acquisition.
- Examiners worked strictly on verified forensic copies rather than original media, preserving bit-level integrity.
- Scope was restricted to contract-related files and audit logs without inspecting unrelated personal files.

### 3. Where Digital Evidence Was Located
1. **PDF Embedded Metadata**: `/ModDate` mismatch against `/CreationDate` and an unauthorized `/Producer` tag.
2. **Cryptographic Hash Mismatch**: SHA-256 comparison against the archived original document proved post-creation alteration.
3. **Mail Server & File System Logs**: Outgoing SMTP logs and workstation NTFS timestamps linked the modified file creation to the accused employee's active session.

### 4. Legal Outcome / Applicable Punishment
Under Indian Cyber & Criminal Law applicable to digital document forgery:
- **IT Act, 2000 (Section 65 - Tampering with computer source documents / Section 66 & 66D - Computer-related offences and cheating by personation)**: Imprisonment up to 3 years and/or monetary fine.
- **IPC Sections 463 / 465 / 468 / 471 (Forgery & Forgery for purpose of cheating / Using forged electronic record as genuine)** (corresponding provisions under BNS): Rigorous imprisonment up to 7 years and fine, alongside employment termination and financial restitution.

## Running the Forensic Analyzer
```bash
python generate_case_evidence.py
python metadata_analyzer.py
```

## Sample Output
```text
=== Digital Document Forgery Forensic Examination ===
Cryptographic Match: False

=== Forensic Findings ===
  1. SHA-256 hash mismatch confirms submitted document was altered after original signing.
  2. Timestamp anomaly: CreationDate (D:20260410103000+05'30') differs from ModDate (D:20260414234512+05'30').
  3. Unauthorized editing software trace found in PDF metadata: Producer=PDFEdit-Modified 2.1
  4. Document content falsification detected:
    Original : Contract Agreement - Approved Vendor Payout: INR 1,50,000
    Submitted: Contract Agreement - Approved Vendor Payout: INR 7,50,000

Final Forensic Verdict: FORGERY / FALSIFICATION CONFIRMED
```
