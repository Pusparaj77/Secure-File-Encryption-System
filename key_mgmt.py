# key_mgmt.py - GradgoCipher key management
# Generates RSA keys and encrypts/decrypts AES keys

import os
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

KEY_DIR = "keys"
PUB_KEY_FILE = os.path.join(KEY_DIR, "public_key.pem")
PRIV_KEY_FILE = os.path.join(KEY_DIR, "private_key.pem")

# Generate RSA keys if they don't exist
# Generate RSA keys if they don't exist
def generate_keys():
    if not os.path.exists(KEY_DIR):
        os.makedirs(KEY_DIR)
    if os.path.exists(PUB_KEY_FILE) and os.path.exists(PRIV_KEY_FILE):
        print("RSA keys already exist.")
        return
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    public_key = private_key.public_key()
    
    # Save private key
    with open(PRIV_KEY_FILE, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))
    # Save public key
    with open(PUB_KEY_FILE, "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))
    print("RSA keys generated successfully.")


# Load RSA keys
def load_keys():
    with open(PRIV_KEY_FILE, "rb") as f:
        private_key = serialization.load_pem_private_key(f.read(), password=None)
    with open(PUB_KEY_FILE, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())
    return private_key, public_key

# Encrypt AES key using RSA public key
def encrypt_aes_key(aes_key, public_key):
    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return encrypted_key

# Decrypt AES key using RSA private key
def decrypt_aes_key(encrypted_key, private_key):
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return aes_key
