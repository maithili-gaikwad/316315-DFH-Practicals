import hashlib
import os
import re
from generate_case_evidence import create_evidence_bundle


FIELD_PATTERN = re.compile(rb"/(Author|Creator|Producer|CreationDate|ModDate)\s*\(([^)]+)\)")
TEXT_PATTERN = re.compile(rb"2 0 obj\s*\(([^)]+)\)\s*endobj")


def extract_pdf_metadata(path):
    with open(path, "rb") as f:
        raw = f.read()

    sha256 = hashlib.sha256(raw).hexdigest()
    meta = {}
    for key, val in FIELD_PATTERN.findall(raw):
        meta[key.decode("latin1")] = val.decode("latin1")

    text_match = TEXT_PATTERN.search(raw)
    body_text = text_match.group(1).decode("latin1") if text_match else ""
    return sha256, meta, body_text


def analyze_forgery(orig_path, submitted_path):
    orig_hash, orig_meta, orig_text = extract_pdf_metadata(orig_path)
    sub_hash, sub_meta, sub_text = extract_pdf_metadata(submitted_path)

    print("=== Digital Document Forgery Forensic Examination ===")
    print("Original  SHA-256:", orig_hash)
    print("Submitted SHA-256:", sub_hash)
    print("Cryptographic Match:", orig_hash == sub_hash)

    findings = []

    if orig_hash != sub_hash:
        findings.append("SHA-256 hash mismatch confirms submitted document was altered after original signing.")

    if sub_meta.get("CreationDate") != sub_meta.get("ModDate"):
        findings.append(
            f"Timestamp anomaly: CreationDate ({sub_meta.get('CreationDate')}) differs from ModDate ({sub_meta.get('ModDate')})."
        )

    if "Producer" in sub_meta and sub_meta.get("Producer") != orig_meta.get("Producer"):
        findings.append(f"Unauthorized editing software trace found in PDF metadata: Producer={sub_meta['Producer']}")

    if orig_text != sub_text:
        findings.append(f"Document content falsification detected:\n    Original : {orig_text}\n    Submitted: {sub_text}")

    print("\n=== Forensic Findings ===")
    for idx, item in enumerate(findings, start=1):
        print(f"  {idx}. {item}")

    verdict = "FORGERY / FALSIFICATION CONFIRMED" if findings else "AUTHENTIC DOCUMENT"
    print("\nFinal Forensic Verdict:", verdict)


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base, "case_evidence")
    orig_path = os.path.join(out_dir, "original_contract.pdf")
    sub_path = os.path.join(out_dir, "submitted_contract.pdf")

    if not (os.path.exists(orig_path) and os.path.exists(sub_path)):
        orig_path, sub_path = create_evidence_bundle(out_dir)

    analyze_forgery(orig_path, sub_path)


if __name__ == "__main__":
    main()
