import hashlib
import os


SIGNATURES = [
    ("jpg", b"\xff\xd8\xff", b"\xff\xd9"),
    ("png", b"\x89PNG\r\n\x1a\n", b"IEND\xaeB`\x82"),
    ("pdf", b"%PDF-1.", b"%%EOF"),
]


def build_sample_disk_image(raw_path):
    fake_jpg = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01SAMPLE_PHOTO_DATA_01\xff\xd9"
    fake_png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDRSAMPLE_PNG_BYTESIEND\xaeB`\x82"
    fake_pdf = b"%PDF-1.4\n1 0 obj\n(Recovered Evidence Document)\nendobj\n%%EOF"

    raw_stream = (
        b"\x00" * 128
        + fake_jpg
        + b"\xaa\x55" * 96
        + fake_png
        + b"\x00" * 160
        + fake_pdf
        + b"\xff" * 64
    )
    with open(raw_path, "wb") as f:
        f.write(raw_stream)
    return len(raw_stream)


def carve_files(raw_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(raw_path, "rb") as f:
        blob = f.read()

    recovered = []
    for ext, header, footer in SIGNATURES:
        pos = 0
        count = 0
        while True:
            start = blob.find(header, pos)
            if start == -1:
                break
            end = blob.find(footer, start + len(header))
            if end == -1:
                break
            end_pos = end + len(footer)
            carved_bytes = blob[start:end_pos]
            count += 1
            out_name = f"carved_{ext}_{count}.{ext}"
            out_path = os.path.join(out_dir, out_name)
            with open(out_path, "wb") as out_f:
                out_f.write(carved_bytes)
            sha = hashlib.sha256(carved_bytes).hexdigest()
            recovered.append((out_name, start, len(carved_bytes), sha))
            pos = end_pos
    return recovered


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    raw_img = os.path.join(base, "simulated_storage.raw")
    out_dir = os.path.join(base, "carved_output")

    total = build_sample_disk_image(raw_img)
    print(f"Created simulated raw storage image: {raw_img} ({total} bytes)")

    recovered = carve_files(raw_img, out_dir)
    print(f"\n=== File Carving Results ({len(recovered)} files recovered) ===")
    for name, offset, size, sha in recovered:
        print(f"  {name:18s} | Offset: {offset:4d} | Size: {size:3d} B | SHA-256: {sha[:24]}...")


if __name__ == "__main__":
    main()
