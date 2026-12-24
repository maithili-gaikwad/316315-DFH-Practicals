import hashlib
import os
import tempfile


def compute_hashes(path):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        data = f.read()
    md5.update(data)
    sha256.update(data)
    return md5.hexdigest(), sha256.hexdigest()


def main():
    with tempfile.TemporaryDirectory() as td:
        evidence_file = os.path.join(td, "digital_evidence.txt")
        with open(evidence_file, "w", encoding="utf-8") as f:
            f.write("Case ID: DFH-2026-07\nEvidence: Financial transaction log verified at 10:00 UTC.\n")

        orig_md5, orig_sha256 = compute_hashes(evidence_file)
        print("=== Original Digital Evidence Hashes ===")
        print("MD5    :", orig_md5)
        print("SHA-256:", orig_sha256)

        with open(evidence_file, "r", encoding="utf-8") as f:
            content = f.read()
        altered = content.replace("10:00", "10:01")
        with open(evidence_file, "w", encoding="utf-8") as f:
            f.write(altered)

        new_md5, new_sha256 = compute_hashes(evidence_file)
        print("\n=== After Single-Character Alteration (10:00 -> 10:01) ===")
        print("MD5    :", new_md5)
        print("SHA-256:", new_sha256)

        print("\n=== Authenticity Verification ===")
        print("MD5 Match    :", orig_md5 == new_md5)
        print("SHA-256 Match:", orig_sha256 == new_sha256)
        if orig_sha256 != new_sha256:
            print("Result: TAMPERING DETECTED - Evidence integrity compromised.")


if __name__ == "__main__":
    main()
