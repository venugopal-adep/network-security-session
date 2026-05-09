"""
CREATIVE DEMO 5: CTF Challenge Solver with AI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BEFORE GenAI: CTF competitions separated elite security researchers from
              beginners. Crypto challenges required deep math expertise.
AFTER GenAI : AI becomes a collaborative partner — hints, explains,
              generates solution code. Learning accelerates dramatically.

THE WOW MOMENT: Show a "hard" crypto/network CTF challenge. Students
think it's impossible. Then watch Claude Code solve it step by step,
explaining every decision. They realize: AI doesn't just solve it —
it teaches you HOW to solve the next one.

LIVE DEMO STEPS:
  Step 1: Show Challenge 1 (Caesar cipher) — warm up
  Step 2: Show Challenge 2 (XOR encryption) — harder
  Step 3: Show Challenge 3 (JWT forgery) — real-world relevant
  Step 4: Ask Claude Code to solve each one + explain the technique

KEY INSIGHT: Don't just run the solver — use it as a teaching moment.
After Claude solves it, ask: "Now explain the general technique so I
can solve similar challenges myself."
"""

import base64
import hashlib
import hmac
import json
import itertools

# ══════════════════════════════════════════════════════════════════════════════
# CHALLENGE 1: Caesar Cipher (Unit I warmup)
# ══════════════════════════════════════════════════════════════════════════════

CHALLENGE_1 = {
    "title": "Challenge 1: Mystery Message",
    "difficulty": "Easy",
    "prompt": """
    Our network intercepted this message from a suspicious host.
    Can you decode it?

    Ciphertext: Wkh sdvvzrug lv: vhfxulwb_lv_ixq_2024
    Hint: Julius Caesar used this technique.
    """,
    "ciphertext": "Wkh sdvvzrug lv: vhfxulwb_lv_ixq_2024",
    "flag": "The password is: security_is_fun_2024",
}

def solve_caesar(ciphertext: str, show_all: bool = False) -> str:
    """Brute-force all 26 Caesar shifts."""
    print(f"\n[SOLVE] Trying all 26 shifts:")
    best = ""
    for shift in range(26):
        decoded = ""
        for ch in ciphertext:
            if ch.isalpha():
                base = ord('a') if ch.islower() else ord('A')
                decoded += chr((ord(ch) - base - shift) % 26 + base)
            else:
                decoded += ch
        if show_all or "password" in decoded.lower() or "flag" in decoded.lower():
            print(f"  Shift {shift:2d}: {decoded}")
            best = decoded
    return best


# ══════════════════════════════════════════════════════════════════════════════
# CHALLENGE 2: XOR Encryption (Unit II)
# ══════════════════════════════════════════════════════════════════════════════

CHALLENGE_2 = {
    "title": "Challenge 2: XOR Intercept",
    "difficulty": "Medium",
    "prompt": """
    We captured encrypted traffic. The encryption is XOR with a repeating
    single-byte key. We know the plaintext starts with "FLAG{".

    Encrypted (hex): 2b 39 21 2e 7e 1c 06 1a 04 13 00 06 1c 18 0d 0e 09 1e 5c
    Task: Find the key and decrypt the message.
    """,
    "encrypted_hex": "2b 39 21 2e 7e 1c 06 1a 04 13 00 06 1c 18 0d 0e 09 1e 5c",
}

def solve_xor(hex_data: str) -> tuple[int, str]:
    """Known-plaintext attack: use 'FLAG{' to derive key."""
    data = bytes.fromhex(hex_data.replace(" ", ""))
    known = b"FLAG{"

    # XOR first byte of ciphertext with known plaintext to get key
    key = data[0] ^ known[0]
    print(f"\n[SOLVE] Known plaintext attack:")
    print(f"  Ciphertext[0] = 0x{data[0]:02x}")
    print(f"  Known plain[0]= 0x{known[0]:02x} ('{chr(known[0])}')")
    print(f"  Key           = 0x{key:02x} = {key}")

    decrypted = bytes(b ^ key for b in data).decode('utf-8', errors='replace')
    print(f"  Decrypted     = {decrypted}")
    return key, decrypted


# ══════════════════════════════════════════════════════════════════════════════
# CHALLENGE 3: JWT Forgery (Unit III — most real-world relevant)
# ══════════════════════════════════════════════════════════════════════════════

CHALLENGE_3 = {
    "title": "Challenge 3: JWT Algorithm Confusion",
    "difficulty": "Hard",
    "prompt": """
    The college portal uses JWT for authentication. A student token was captured:

    eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyIjoiU3R1ZGVudDAwMSIsInJvbGUiOiJzdHVkZW50In0.SIGNATURE

    The server validates using alg=HS256 with the secret "college2024".
    Can you forge an admin token? (Ethical context: you found this in a CTF lab)
    """,
    "secret": "college2024",
}

def forge_jwt(original_token: str, secret: str, new_payload: dict) -> str:
    """Demonstrate JWT forgery when the secret is known/weak."""
    header = {"alg": "HS256", "typ": "JWT"}

    def b64url_encode(data: bytes) -> str:
        return base64.urlsafe_b64encode(data).rstrip(b'=').decode()

    enc_header  = b64url_encode(json.dumps(header,      separators=(',', ':')).encode())
    enc_payload = b64url_encode(json.dumps(new_payload, separators=(',', ':')).encode())

    signing_input = f"{enc_header}.{enc_payload}".encode()
    signature = hmac.new(secret.encode(), signing_input, hashlib.sha256).digest()
    enc_sig   = b64url_encode(signature)

    forged = f"{enc_header}.{enc_payload}.{enc_sig}"
    return forged

def demonstrate_jwt_attack():
    token = CHALLENGE_3["prompt"].strip().split('\n')[3].strip()
    original_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyIjoiU3R1ZGVudDAwMSIsInJvbGUiOiJzdHVkZW50In0"

    print("\n[SOLVE] Step 1 — Decode the existing token (no crypto needed):")
    parts = original_token.split('.')
    for i, part in enumerate(parts):
        padded = part + '=' * (4 - len(part) % 4)
        decoded = base64.urlsafe_b64decode(padded).decode('utf-8', errors='replace')
        label = ["Header", "Payload"][i]
        print(f"  {label}: {decoded}")

    print("\n[SOLVE] Step 2 — Forge admin token with known secret 'college2024':")
    admin_payload = {"user": "Student001", "role": "admin"}
    forged = forge_jwt(original_token, CHALLENGE_3["secret"], admin_payload)
    print(f"  Original: {original_token[:60]}...")
    print(f"  Forged  : {forged[:60]}...")
    print(f"  Payload : {admin_payload}")
    print(f"\n  ✓ This token would pass server validation → admin access granted")

    print("\n[DEFENSE] What should the server do instead?")
    print("  1. Use a strong random secret (256-bit), never a word")
    print("  2. Short expiry (15 min, not 30 days)")
    print("  3. Validate role server-side from DB, not from JWT payload")
    print("  4. Consider opaque tokens instead of JWTs for sessions")


# ══════════════════════════════════════════════════════════════════════════════
# CHALLENGE 4: Hash Length Extension (bonus — Unit II)
# ══════════════════════════════════════════════════════════════════════════════

def show_hash_length_extension_teaser():
    """
    Tease a more advanced challenge — let Claude Code explain and solve it.
    """
    print("\n" + "="*65)
    print("  CHALLENGE 4 TEASER: Hash Length Extension")
    print("="*65)
    print("""
  An API uses this authentication scheme:
    signature = MD5(secret_key + message)
    Request: GET /api/transfer?amount=100&sig=<signature>

  You've intercepted a valid request with amount=100.
  Can you forge a request for amount=100&admin=true
  WITHOUT knowing the secret_key?

  >>> Ask Claude Code:
  "Explain hash length extension attacks. Why does MD5(key + msg)
   fail but HMAC-MD5 is safe? Write a Python exploit using hlextend."
""")


if __name__ == "__main__":
    print("╔" + "═"*63 + "╗")
    print("║  CTF CHALLENGE SUITE — AI-Assisted Security Learning      ║")
    print("╚" + "═"*63 + "╝")

    print(f"\n{'═'*65}")
    print(f"  {CHALLENGE_1['title']}  [{CHALLENGE_1['difficulty']}]")
    print(f"{'═'*65}")
    print(CHALLENGE_1['prompt'])
    solve_caesar(CHALLENGE_1['ciphertext'])

    print(f"\n{'═'*65}")
    print(f"  {CHALLENGE_2['title']}  [{CHALLENGE_2['difficulty']}]")
    print(f"{'═'*65}")
    print(CHALLENGE_2['prompt'])
    solve_xor(CHALLENGE_2['encrypted_hex'])

    print(f"\n{'═'*65}")
    print(f"  {CHALLENGE_3['title']}  [{CHALLENGE_3['difficulty']}]")
    print(f"{'═'*65}")
    print(CHALLENGE_3['prompt'])
    demonstrate_jwt_attack()

    show_hash_length_extension_teaser()

    print("\n\n>>> THE TEACHING PROMPTS (use after each solve):")
    print("""
  After Challenge 1:
  "What is the modern equivalent of Caesar cipher? What makes
   AES secure when Caesar is not? Show the mathematical difference."

  After Challenge 2:
  "Why is single-byte XOR cryptographically broken? What is the
   minimum key length for XOR to be theoretically unbreakable?
   (Hint: one-time pad)"

  After Challenge 3:
  "Generate 5 CTF challenges of increasing difficulty that all
   involve JWT vulnerabilities. Include the challenge, the vulnerability,
   and the solution for each."

  Meta-prompt (end of session):
  "What are the top 5 CTF categories in network security? For each,
   give me a beginner challenge, the technique to solve it, and
   a real-world CVE that uses the same vulnerability class."
""")
    print("BEFORE GenAI: CTF = elite skill, months to learn each technique")
    print("AFTER GenAI : AI explains, hints, teaches — accelerates learning 10x")
