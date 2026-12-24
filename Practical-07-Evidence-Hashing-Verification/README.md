# Practical 07: Hashing to Verify Digital Evidence Authenticity

## Aim
Generate MD5 and SHA-256 cryptographic hashes of a digital evidence file, alter a single character in the file, recompute the hashes, and verify tamper detection via the avalanche effect.

## Course Outcome
CO3 - Apply digital Evidence collecting and handling techniques.

## Execution
```bash
python evidence_hasher.py
```

## Output
Displays original and modified MD5/SHA-256 digests and flags `TAMPERING DETECTED` upon mismatch.
