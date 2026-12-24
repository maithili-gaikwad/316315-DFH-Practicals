import datetime
import hashlib
import json
import os


def hash_file(path):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            md5.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha256.hexdigest()


def create_raw_image(source_path, image_path, block_size=4096):
    total_bytes = 0
    with open(source_path, "rb") as src, open(image_path, "wb") as dst:
        while True:
            block = src.read(block_size)
            if not block:
                break
            dst.write(block)
            total_bytes += len(block)
    return total_bytes


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    sample_src = os.path.join(base, "evidence_sample.txt")
    if not os.path.exists(sample_src):
        with open(sample_src, "wb") as f:
            f.write(b"DFH Practical 06 - Original Digital Evidence Disk Sector Simulation\n" * 64)

    image_path = os.path.join(base, "evidence_image.dd")
    manifest_path = os.path.join(base, "evidence_manifest.json")

    src_md5, src_sha256 = hash_file(sample_src)
    size_copied = create_raw_image(sample_src, image_path)
    img_md5, img_sha256 = hash_file(image_path)

    verified = (src_md5 == img_md5) and (src_sha256 == img_sha256)

    manifest = {
        "acquired_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_file": os.path.basename(sample_src),
        "image_file": os.path.basename(image_path),
        "bytes_acquired": size_copied,
        "source_md5": src_md5,
        "image_md5": img_md5,
        "source_sha256": src_sha256,
        "image_sha256": img_sha256,
        "integrity_verified": verified,
    }

    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    print("=== Forensic Image Creation Summary ===")
    print("Source Bytes  :", size_copied)
    print("Source SHA-256:", src_sha256)
    print("Image  SHA-256:", img_sha256)
    print("Hash Match    :", "VERIFIED" if verified else "MISMATCH")
    print("Manifest saved:", manifest_path)


if __name__ == "__main__":
    main()
