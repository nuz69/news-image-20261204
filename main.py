#!/usr/bin/env python3
import argparse
import hashlib
import os
from pathlib import Path

EXPECTED_HASH = "c9c567aad9a0f310929faf10820097843c42ac56ba00c12a256cc46876a337c2"
IMAGE_FILENAME = "entry.png"

def compute_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()

def main():
    parser = argparse.ArgumentParser(description="Copy and verify make.fun competition entry image.")
    parser.add_argument(
        "--output-dir",
        type=str,
        default=None,
        help="Directory to copy entry.png into (overrides MAKEFUN_OUTPUT_DIR and default /output)."
    )
    args = parser.parse_args()

    # 1. Resolve path of entry.png relative to script's own location
    script_dir = Path(__file__).resolve().parent
    source_path = script_dir / IMAGE_FILENAME

    # 2. Raise FileNotFoundError with a clear message if entry.png is missing
    if not source_path.is_file():
        raise FileNotFoundError(f"Required entry image not found at: {source_path}")

    # 3. Determine output directory
    if args.output_dir:
        output_dir = Path(args.output_dir)
    elif "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        output_dir = Path("/output")

    output_dir.mkdir(parents=True, exist_ok=True)
    dest_path = output_dir / IMAGE_FILENAME

    # 4. Verify source hash equals expected hash
    source_hash = compute_sha256(source_path)
    if source_hash != EXPECTED_HASH:
        raise RuntimeError(
            f"Source file SHA-256 hash {source_hash} does not match expected hash {EXPECTED_HASH}"
        )

    # Copy bytes verbatim
    dest_path.write_bytes(source_path.read_bytes())

    # Verify destination hash
    dest_hash = compute_sha256(dest_path)
    if dest_hash != source_hash:
        raise RuntimeError(
            f"Copy verification failed: destination hash {dest_hash} does not match source hash {source_hash}"
        )

    # 5. Print a confirmation line with the destination path, SHA-256, and file size after a successful copy
    file_size = dest_path.stat().st_size
    print(f"Successfully copied {IMAGE_FILENAME} to {dest_path} (SHA-256: {dest_hash}, {file_size} bytes)")

if __name__ == "__main__":
    main()
