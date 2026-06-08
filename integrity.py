# integrity.py - GradgoCipher file integrity module
# Automatically stores and verifies SHA-256 hashes

import hashlib
import os

def hash_file(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

def check_integrity(file_path):
    if not os.path.exists(file_path):
        print("File does not exist.")
        return

    hash_path = file_path + ".hash"
    current_hash = hash_file(file_path)

    # First run: store hash
    if not os.path.exists(hash_path):
        with open(hash_path, "w") as f:
            f.write(current_hash)
        print("Hash generated and stored for integrity monitoring.")
        return

    # Verification run
    with open(hash_path, "r") as f:
        stored_hash = f.read()

    if current_hash == stored_hash:
        print("Integrity check passed. File is unchanged.")
    else:
        print("WARNING: File integrity compromised!")
