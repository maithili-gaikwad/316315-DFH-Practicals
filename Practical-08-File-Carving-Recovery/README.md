# Practical 08: Deleted File Recovery and File Carving

## Aim
Recover deleted or corrupted files from a raw storage image by performing signature-based file carving (magic header/footer matching for JPEG, PNG, and PDF files).

## Course Outcome
CO3 - Apply digital Evidence collecting and handling techniques.

## Standard Data Recovery Tools
- **Autopsy / Sleuth Kit** (File System & Deleted File Recovery)
- **PhotoRec / Foremost / Scalpel** (Signature-based File Carving)
- **Recuva** (Windows Deleted File Recovery)

## Execution
```bash
python file_carver.py
```

## Output
Builds a simulated raw storage image containing deleted JPEG, PNG, and PDF signatures, carves each file into `carved_output/`, and prints byte offsets, sizes, and SHA-256 hashes.
