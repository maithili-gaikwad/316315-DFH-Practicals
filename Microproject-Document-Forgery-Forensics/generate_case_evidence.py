import hashlib
import json
import os


def create_evidence_bundle(out_dir):
    os.makedirs(out_dir, exist_ok=True)

    original_pdf = (
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Author (Accounts Dept) /Creator (LibreOffice 7.6) "
        b"/CreationDate (D:20260410103000+05'30') /ModDate (D:20260410103000+05'30') >>\nendobj\n"
        b"2 0 obj\n(Contract Agreement - Approved Vendor Payout: INR 1,50,000) endobj\n%%EOF\n"
    )

    forged_pdf = (
        b"%PDF-1.4\n"
        b"1 0 obj\n<< /Author (Accounts Dept) /Creator (LibreOffice 7.6) "
        b"/Producer (PDFEdit-Modified 2.1) "
        b"/CreationDate (D:20260410103000+05'30') /ModDate (D:20260414234512+05'30') >>\nendobj\n"
        b"2 0 obj\n(Contract Agreement - Approved Vendor Payout: INR 7,50,000) endobj\n%%EOF\n"
    )

    orig_path = os.path.join(out_dir, "original_contract.pdf")
    forged_path = os.path.join(out_dir, "submitted_contract.pdf")

    with open(orig_path, "wb") as f:
        f.write(original_pdf)
    with open(forged_path, "wb") as f:
        f.write(forged_pdf)

    custody = {
        "case_id": "DFH-MP-2026-03",
        "original_file": "original_contract.pdf",
        "original_sha256": hashlib.sha256(original_pdf).hexdigest(),
        "submitted_file": "submitted_contract.pdf",
        "submitted_sha256": hashlib.sha256(forged_pdf).hexdigest(),
    }
    with open(os.path.join(out_dir, "chain_of_custody.json"), "w", encoding="utf-8") as f:
        json.dump(custody, f, indent=2)

    return orig_path, forged_path


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(base, "case_evidence")
    orig_path, forged_path = create_evidence_bundle(out_dir)
    print("Generated forensic evidence bundle:")
    print(" -", orig_path)
    print(" -", forged_path)


if __name__ == "__main__":
    main()
