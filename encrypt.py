# encrypt.py - GradgoCipher file encryption module
# Encrypts and decrypts candidate documents using AES-256
# AES keys are encrypted/decrypted with RSA keys

import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding as sympadding
from key_mgmt import load_keys, encrypt_aes_key, decrypt_aes_key

DATA_DIR = "data/files"

# Ensure data directory exists
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Encrypt a file
def encrypt_file(file_path):
    if not os.path.exists(file_path):
        print("File does not exist.")
        return

    # Load RSA keys here 
    private_key, public_key = load_keys()

    # Generate random AES key and IV
    aes_key = os.urandom(32)  # 256-bit AES key
    iv = os.urandom(16)       # 16-byte IV

    # Read file content
    with open(file_path, "rb") as f:
        data = f.read()

    # Pad data to AES block size
    padder = sympadding.PKCS7(128).padder()
    padded_data = padder.update(data) + padder.finalize()

    # Encrypt with AES-CBC
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(padded_data) + encryptor.finalize()

    # Encrypt AES key with RSA
    encrypted_aes_key = encrypt_aes_key(aes_key, public_key)

    # Save encrypted file
    file_name = os.path.basename(file_path)
    enc_file_path = os.path.join(DATA_DIR, file_name + ".enc")
    with open(enc_file_path, "wb") as f:
        f.write(iv + encrypted_data)  # prepend IV to encrypted content

    # Save encrypted AES key
    key_file_path = os.path.join(DATA_DIR, file_name + ".key")
    with open(key_file_path, "wb") as f:
        f.write(encrypted_aes_key)

    print(f"File '{file_name}' encrypted successfully!")

# Decrypt a file
def decrypt_file(enc_file_path, key_file_path):
    if not os.path.exists(enc_file_path) or not os.path.exists(key_file_path):
        print("Encrypted file or key file missing.")
        return

    # Load RSA keys
    private_key, public_key = load_keys()

    # Load and decrypt AES key
    with open(key_file_path, "rb") as f:
        encrypted_aes_key = f.read()
    aes_key = decrypt_aes_key(encrypted_aes_key, private_key)

    # Load encrypted file
    with open(enc_file_path, "rb") as f:
        content = f.read()
    iv = content[:16]
    encrypted_data = content[16:]

    # Decrypt with AES-CBC
    cipher = Cipher(algorithms.AES(aes_key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(encrypted_data) + decryptor.finalize()

    # Unpad data
    unpadder = sympadding.PKCS7(128).unpadder()
    data = unpadder.update(padded_data) + unpadder.finalize()

    # Save decrypted file
    dec_file_name = os.path.basename(enc_file_path).replace(".enc", ".dec")
    dec_file_path = os.path.join(DATA_DIR, dec_file_name)
    with open(dec_file_path, "wb") as f:
        f.write(data)

    print(f"File '{dec_file_name}' decrypted successfully!")
