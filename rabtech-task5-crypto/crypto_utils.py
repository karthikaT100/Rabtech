import os
import hmac
import hashlib
import bcrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature


# 1. AES-256-GCM Authenticated Encryption & Decryption
def aes_gcm_demo(plaintext: str):
    print("--- 1. AES-256-GCM Symmetric Encryption ---")
    # Generate a random 256-bit (32-byte) key
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)

    # Generate a cryptographically secure random 96-bit (12-byte) IV/nonce
    iv = os.urandom(12)
    associated_data = b"header-metadata-v1"

    # Encrypt
    ciphertext = aesgcm.encrypt(iv, plaintext.encode("utf-8"), associated_data)
    print(f"IV (hex):         {iv.hex()}")
    print(f"Ciphertext (hex): {ciphertext.hex()}")

    # Decrypt
    decrypted_bytes = aesgcm.decrypt(iv, ciphertext, associated_data)
    print(f"Decrypted Text:   {decrypted_bytes.decode('utf-8')}\n")


# 2. RSA 2048-bit Key Pair Generation & Digital Signature Verification
def rsa_signature_demo(message: str):
    print("--- 2. RSA-2048 Digital Signatures ---")
    # Generate 2048-bit private key
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    public_key = private_key.public_key()

    # Export keys to PEM format (demonstration)
    pem_public = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    print("Generated RSA-2048 Public Key:")
    print(pem_public.decode("utf-8").strip())

    # Sign the message using PSS padding and SHA-256
    data = message.encode("utf-8")
    signature = private_key.sign(
        data,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH,
        ),
        hashes.SHA256(),
    )
    print(f"Signature (hex):  {signature.hex()[:64]}... (truncated)")

    # Verify the signature
    try:
        public_key.verify(
            signature,
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH,
            ),
            hashes.SHA256(),
        )
        print("Verification:     SUCCESS (Signature is valid)\n")
    except InvalidSignature:
        print("Verification:     FAILED (Signature is invalid)\n")


# 3. HMAC-SHA256 Hashing (Message Authentication)
def hmac_demo(message: str):
    print("--- 3. HMAC-SHA256 Hashing ---")
    secret_key = os.urandom(32)
    mac = hmac.new(secret_key, message.encode("utf-8"), hashlib.sha256).hexdigest()
    print(f"HMAC-SHA256:      {mac}\n")


# 4. Secure Password Hashing with bcrypt (Salting + Work Factor)
def bcrypt_password_demo(password: str):
    print("--- 4. bcrypt Password Hashing ---")
    raw_password = password.encode("utf-8")

    # Generate salt with a work factor (cost) of 12
    salt = bcrypt.gensalt(rounds=12)
    hashed_password = bcrypt.hashpw(raw_password, salt)
    print(f"bcrypt Hash:      {hashed_password.decode('utf-8')}")

    # Verify password
    is_valid = bcrypt.checkpw(raw_password, hashed_password)
    print(f"Password Match:   {is_valid}\n")


if __name__ == "__main__":
    sample_secret = "TopSecretPayload_2026"
    sample_password = "StrongUserPassword!99"

    aes_gcm_demo(sample_secret)
    rsa_signature_demo(sample_secret)
    hmac_demo(sample_secret)
    bcrypt_password_demo(sample_password)