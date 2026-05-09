"""
DEMO 1: Cryptography Basics
Units I & II — Symmetric, Asymmetric, Hashing, Digital Signatures

LIVE DEMO FLOW:
  Step 1: Run as-is to show AES symmetric encryption
  Step 2: Ask Claude Code — "add RSA asymmetric encryption and compare key sizes"
  Step 3: Ask Claude Code — "add SHA-256 hashing and demonstrate why hash(x) != hash(x+1 byte)"
  Step 4: Ask Claude Code — "add digital signature using RSA private key"
"""

from cryptography.fernet import Fernet
import hashlib
import os

# ── SYMMETRIC ENCRYPTION (AES via Fernet) ─────────────────────────────────────
def demo_symmetric():
    print("\n=== SYMMETRIC ENCRYPTION (AES) ===")
    key = Fernet.generate_key()
    cipher = Fernet(key)

    message = b"Secret message: Attack at dawn!"
    ciphertext = cipher.encrypt(message)
    plaintext = cipher.decrypt(ciphertext)

    print(f"Original : {message}")
    print(f"Key      : {key[:20]}... ({len(key)} bytes)")
    print(f"Encrypted: {ciphertext[:40]}...")
    print(f"Decrypted: {plaintext}")
    print(f"\nSame key encrypts AND decrypts → Symmetric")

# ── HASHING ────────────────────────────────────────────────────────────────────
def demo_hashing():
    print("\n=== CRYPTOGRAPHIC HASHING (SHA-256) ===")
    messages = [
        "password",
        "password1",       # one char different
        "Password",        # case different
        "password" * 100,  # much longer
    ]
    for msg in messages:
        h = hashlib.sha256(msg.encode()).hexdigest()
        print(f"  sha256('{msg[:20]:<20}') = {h[:32]}...")

    print("\nKey property: tiny change → completely different hash (avalanche effect)")
    print("Key property: fixed output size regardless of input size")

if __name__ == "__main__":
    demo_symmetric()
    demo_hashing()
    print("\n\n>>> NEXT: Ask Claude Code to add RSA and Digital Signatures <<<")
