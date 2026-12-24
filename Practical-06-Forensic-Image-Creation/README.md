# Practical 06: Forensic Image Creation and Integrity Verification

## Aim
Create a bit-stream forensic image with MD5/SHA-256 hash verification and chain-of-custody manifest, alongside the workflow for Exterro FTK Imager.

## Course Outcome
CO3 - Apply digital Evidence collecting and handling techniques.

## Exterro FTK Imager Steps
1. Launch **Exterro FTK Imager** and click **File > Create Disk Image**.
2. Select the source type (**Physical Drive**, **Logical Drive**, or **Image File**).
3. Choose the destination image format (**Raw (dd)** or **E01**), enter Case Number, Evidence Number, and Examiner details.
4. Enable **Verify images after they are created** and click **Start**.
5. Save the `.txt` verification log confirming matching MD5 and SHA-1/SHA-256 hashes.

## Python Raw Imager Execution
```bash
python forensic_imager.py
```
