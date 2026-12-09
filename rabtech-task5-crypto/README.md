# Cryptography, Key Management & Secure Auth

This repository implements core cryptographic primitives in Python using the `cryptography` and `bcrypt` libraries:
1. **AES-256-GCM:** Authenticated symmetric encryption with unique 96-bit random IVs.
2. **RSA-2048:** Asymmetric key pair generation and PSS/SHA-256 digital signature verification.
3. **HMAC-SHA256:** Keyed-hash message authentication codes for integrity verification.
4. **bcrypt:** Adaptive password hashing with automatic salting and configurable work factors (`rounds=12`).

---

## Setup & Execution

```bash
pip install -r requirements.txt
python crypto_utils.py