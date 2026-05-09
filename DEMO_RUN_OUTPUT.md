# Demo scripts — source, output, and explanation

This document records **full script listings**, **actual command output** from a local run (2026-04-18), and short **explanations** for each `demos/` script used in the Network Security session.

## Environment

| Item | Notes |
|------|--------|
| Python | 3.x (Homebrew / system) |
| Demo 01 | Requires `cryptography` (Fernet). System Python blocked global install (PEP 668); a project venv was used: `python3 -m venv .venv && source .venv/bin/activate && pip install cryptography`. |
| Demo 02 | Needs outbound HTTPS (TLS to `google.com`, `github.com`). |
| Demo 03 | Scans `127.0.0.1` only; results depend on **your** machine’s open ports. |

**Commands used:**

```bash
cd /path/to/network-security-session
source .venv/bin/activate   # for demo 01
pip install cryptography    # once, inside venv
cd demos
python3 01_crypto_basics.py
python3 02_tls_inspector.py
python3 03_network_scanner.py
python3 04_modern_security.py
python3 05_attack_defense_sim.py
```

---

## 1. `01_crypto_basics.py` — Symmetric crypto & hashing (Units I & II)

### Script

```python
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
```

### Output (captured)

```
=== SYMMETRIC ENCRYPTION (AES) ===
Original : b'Secret message: Attack at dawn!'
Key      : b'QFAWwjmjr--9tryNawvH'... (44 bytes)
Encrypted: b'gAAAAABp42ebWDJs5X0xskoXC2ZvL7YFDgGpWJ8c'...
Decrypted: b'Secret message: Attack at dawn!'

Same key encrypts AND decrypts → Symmetric

=== CRYPTOGRAPHIC HASHING (SHA-256) ===
  sha256('password            ') = 5e884898da28047151d0e56f8dc62927...
  sha256('password1           ') = 0b14d501a594442a01c6859541bcb3e8...
  sha256('Password            ') = e7cf3ef4f17c3999a94f2c6f612e8a88...
  sha256('passwordpasswordpass') = 2b9a6e6224844dd6111540c31038a6bb...

Key property: tiny change → completely different hash (avalanche effect)
Key property: fixed output size regardless of input size


>>> NEXT: Ask Claude Code to add RSA and Digital Signatures <<<
```

### Explanation

- **Fernet** wraps AES in CBC mode with HMAC; one **shared secret key** both encrypts and decrypts — classic **symmetric** encryption.
- The **44-byte key** shown is Base64-encoded key material (not raw AES-256 alone); each run generates a new random key, so your ciphertext line will differ.
- **SHA-256** is one-way: you cannot recover the password from the digest. Small input changes produce unrelated digests (**avalanche**). Output is always 256 bits, whether the input is 8 bytes or 800.

---

## 2. `02_tls_inspector.py` — TLS certificate inspection (Unit III)

### Script

```python
"""
DEMO 2: TLS Certificate Inspector
Unit III — TLS, PKI, Certificates

LIVE DEMO FLOW:
  Step 1: Run as-is — inspect TLS cert of a real website
  Step 2: Ask Claude Code — "add check for weak cipher suites"
  Step 3: Ask Claude Code — "add certificate chain validation and show trust path"
  Step 4: Ask Claude Code — "show the difference between TLS 1.2 and TLS 1.3 handshakes"
"""

import ssl
import socket
import json
from datetime import datetime

def inspect_tls(hostname: str, port: int = 443):
    print(f"\n=== TLS CERTIFICATE INSPECTOR: {hostname} ===")

    context = ssl.create_default_context()

    with socket.create_connection((hostname, port), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()
            protocol = ssock.version()
            cipher = ssock.cipher()

    # Protocol version
    print(f"\n[Protocol]")
    print(f"  Version : {protocol}")
    print(f"  Cipher  : {cipher[0]}")
    print(f"  Key bits: {cipher[2]}")

    # Certificate details
    subject = dict(x[0] for x in cert.get("subject", []))
    issuer  = dict(x[0] for x in cert.get("issuer",  []))

    print(f"\n[Certificate]")
    print(f"  Subject     : {subject.get('commonName', 'N/A')}")
    print(f"  Organization: {subject.get('organizationName', 'N/A')}")
    print(f"  Issuer      : {issuer.get('organizationName', 'N/A')}")

    # Validity window
    not_before = datetime.strptime(cert["notBefore"], "%b %d %H:%M:%S %Y %Z")
    not_after  = datetime.strptime(cert["notAfter"],  "%b %d %H:%M:%S %Y %Z")
    days_left  = (not_after - datetime.utcnow()).days

    print(f"\n[Validity]")
    print(f"  Valid From : {not_before.date()}")
    print(f"  Valid Until: {not_after.date()}")
    print(f"  Days Left  : {days_left} {'✓ OK' if days_left > 30 else '⚠ EXPIRING SOON'}")

    # SANs
    sans = [v for t, v in cert.get("subjectAltName", []) if t == "DNS"]
    print(f"\n[Subject Alt Names] ({len(sans)} domains)")
    for san in sans[:5]:
        print(f"  {san}")
    if len(sans) > 5:
        print(f"  ... and {len(sans)-5} more")

    # Security assessment
    print(f"\n[Security Assessment]")
    if protocol == "TLSv1.3":
        print(f"  ✓ TLS 1.3 — Best available, forward secrecy by default")
    elif protocol == "TLSv1.2":
        print(f"  ~ TLS 1.2 — Acceptable but TLS 1.3 is preferred")
    else:
        print(f"  ✗ {protocol} — VULNERABLE, upgrade required")


if __name__ == "__main__":
    targets = ["google.com", "github.com"]

    for host in targets:
        try:
            inspect_tls(host)
        except Exception as e:
            print(f"  Error connecting to {host}: {e}")

    print("\n\n>>> NEXT: Ask Claude Code to add weak cipher detection <<<")
    print(">>> PROMPT: 'check if cipher suite provides forward secrecy, flag RC4/DES/MD5' <<<")
```

### Output (captured)

```
/Users/venugopal.adep/Venugopal/CURSOR/network-security-session/demos/02_tls_inspector.py:46: DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
  days_left  = (not_after - datetime.utcnow()).days

=== TLS CERTIFICATE INSPECTOR: google.com ===

[Protocol]
  Version : TLSv1.3
  Cipher  : TLS_AES_256_GCM_SHA384
  Key bits: 256

[Certificate]
  Subject     : *.google.com
  Organization: N/A
  Issuer      : Google Trust Services

[Validity]
  Valid From : 2026-03-30
  Valid Until: 2026-06-22
  Days Left  : 64 ✓ OK

[Subject Alt Names] (137 domains)
  *.google.com
  *.appengine.google.com
  *.bdn.dev
  *.origin-test.bdn.dev
  *.cloud.google.com
  ... and 132 more

[Security Assessment]
  ✓ TLS 1.3 — Best available, forward secrecy by default

=== TLS CERTIFICATE INSPECTOR: github.com ===

[Protocol]
  Version : TLSv1.3
  Cipher  : TLS_AES_128_GCM_SHA256
  Key bits: 128

[Certificate]
  Subject     : github.com
  Organization: N/A
  Issuer      : Sectigo Limited

[Validity]
  Valid From : 2026-03-06
  Valid Until: 2026-06-03
  Days Left  : 46 ✓ OK

[Subject Alt Names] (2 domains)
  github.com
  www.github.com

[Security Assessment]
  ✓ TLS 1.3 — Best available, forward secrecy by default


>>> NEXT: Ask Claude Code to add weak cipher detection <<<
>>> PROMPT: 'check if cipher suite provides forward secrecy, flag RC4/DES/MD5' <<<
```

### Explanation

- The script performs a normal **TLS client** handshake and reads the **peer certificate** after verification by the default trust store — same idea as the browser, in code form.
- **TLS 1.3** with `TLS_AES_*_GCM` shows modern AEAD ciphers; **subject** vs **issuer** illustrates **PKI**: the site cert is issued by a CA (e.g. Google Trust Services, Sectigo).
- **SANs** list which DNS names the certificate is valid for (wildcards like `*.google.com`).
- **Validity dates** matter for outages and compromise response; days-left uses `utcnow()` which triggers a **DeprecationWarning** on newer Python — a small fix is to use timezone-aware UTC.
- Your live run will show **different dates/cipher** if servers or paths change.

---

## 3. `03_network_scanner.py` — Local port scan & sample firewall rules (Unit IV)

### Script

```python
"""
DEMO 3: Network Attack Detection — Port Scanner + Firewall Rule Generator
Unit IV — Firewalls, IDS, Attack Patterns

LIVE DEMO FLOW:
  Step 1: Run port scanner on localhost — shows open ports (safe, legal)
  Step 2: Ask Claude Code — "add banner grabbing to identify service versions"
  Step 3: Ask Claude Code — "generate iptables firewall rules to block all but ports 80, 443, 22"
  Step 4: Ask Claude Code — "write a Snort-style IDS rule to detect this port scan pattern"

NOTE: Only scan hosts you own or have explicit permission to scan.
"""

import socket
import concurrent.futures
from datetime import datetime

COMMON_PORTS = {
    21: "FTP",   22: "SSH",    23: "Telnet", 25: "SMTP",
    53: "DNS",   80: "HTTP",   110: "POP3",  143: "IMAP",
    443: "HTTPS",3306: "MySQL",5432: "PostgreSQL",6379: "Redis",
    8080: "HTTP-Alt", 8443: "HTTPS-Alt", 27017: "MongoDB",
}

def scan_port(host: str, port: int, timeout: float = 0.5) -> dict | None:
    try:
        with socket.create_connection((host, port), timeout=timeout) as s:
            service = COMMON_PORTS.get(port, "unknown")
            return {"port": port, "state": "open", "service": service}
    except (socket.timeout, ConnectionRefusedError, OSError):
        return None

def scan_host(host: str, ports: list[int]) -> list[dict]:
    print(f"\n=== PORT SCANNER: {host} ===")
    print(f"Scanning {len(ports)} ports at {datetime.now().strftime('%H:%M:%S')}")

    open_ports = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        futures = {executor.submit(scan_port, host, p): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                open_ports.append(result)

    open_ports.sort(key=lambda x: x["port"])

    print(f"\nOpen ports on {host}:")
    if open_ports:
        for p in open_ports:
            risk = "⚠ RISKY" if p["port"] in [21, 23, 3306, 27017, 6379] else "✓"
            print(f"  {p['port']:5d}/tcp  {p['service']:<15} {risk}")
    else:
        print("  No open ports found")

    return open_ports

def generate_firewall_rules(host: str, allowed_ports: list[int]) -> str:
    """Generate basic iptables rules to whitelist only specific ports."""
    print(f"\n=== GENERATED FIREWALL RULES (iptables) ===")
    rules = [
        "# Default: DROP everything",
        "iptables -P INPUT DROP",
        "iptables -P FORWARD DROP",
        "iptables -P OUTPUT ACCEPT",
        "",
        "# Allow established connections",
        "iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT",
        "",
        "# Allow loopback",
        "iptables -A INPUT -i lo -j ACCEPT",
    ]
    for port in allowed_ports:
        svc = COMMON_PORTS.get(port, "")
        rules.append(f"iptables -A INPUT -p tcp --dport {port} -j ACCEPT  # {svc}")

    rules += ["", "# Log dropped packets (IDS feed)", "iptables -A INPUT -j LOG --log-prefix 'DROPPED: '"]

    output = "\n".join(rules)
    print(output)
    return output

if __name__ == "__main__":
    # Safe: scan only localhost
    target = "127.0.0.1"
    ports = list(COMMON_PORTS.keys())

    open_ports = scan_host(target, ports)
    open_port_numbers = [p["port"] for p in open_ports]

    print(f"\n[Summary] Found {len(open_ports)} open port(s)")

    # Generate firewall that allows only HTTP/HTTPS/SSH
    generate_firewall_rules(target, [22, 80, 443])

    print("\n\n>>> NEXT PROMPTS for Claude Code:")
    print("  1. 'Add banner grabbing — connect and read first 100 bytes of response'")
    print("  2. 'Write a Snort rule to detect SYN scan (half-open scan) on any port'")
    print("  3. 'Explain how a stateful firewall differs from this stateless approach'")
```

### Output (captured)

```
=== PORT SCANNER: 127.0.0.1 ===
Scanning 15 ports at 16:44:27

Open ports on 127.0.0.1:
     53/tcp  DNS             ✓
   3306/tcp  MySQL           ⚠ RISKY
   5432/tcp  PostgreSQL      ✓
   8080/tcp  HTTP-Alt        ✓

[Summary] Found 4 open port(s)

=== GENERATED FIREWALL RULES (iptables) ===
# Default: DROP everything
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

# Allow established connections
iptables -A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT

# Allow loopback
iptables -A INPUT -i lo -j ACCEPT
iptables -A INPUT -p tcp --dport 22 -j ACCEPT  # SSH
iptables -A INPUT -p tcp --dport 80 -j ACCEPT  # HTTP
iptables -A INPUT -p tcp --dport 443 -j ACCEPT  # HTTPS

# Log dropped packets (IDS feed)
iptables -A INPUT -j LOG --log-prefix 'DROPPED: '


>>> NEXT PROMPTS for Claude Code:
  1. 'Add banner grabbing — connect and read first 100 bytes of response'
  2. 'Write a Snort rule to detect SYN scan (half-open scan) on any port'
  3. 'Explain how a stateful firewall differs from this stateless approach'
```

### Explanation

- **TCP connect scan**: completes a full connection; fast threads make it a simple “which ports accept connections” view of **your** loopback — labels like `MySQL` are **heuristic** from port numbers, not verified banners.
- **“RISKY”** flags common high-impact services if exposed (e.g. DB ports). Whether they are actually dangerous depends on binding (`127.0.0.1` vs `0.0.0.0`) and auth — teach that distinction in class.
- The printed **iptables** recipe is **illustrative**: default DROP + allowlist + logging is a standard pattern; do not paste into production without review (order, IPv6, `DOCKER`, etc.).
- **Your** open-port list will differ from this capture.

---

## 4. `04_modern_security.py` — Blockchain integrity & IoT checklist (Unit V)

### Script

```python
"""
DEMO 4: Modern Security — Blockchain, Post-Quantum, IoT
Unit V — Cloud, IoT, Post-Quantum Cryptography

LIVE DEMO FLOW:
  Step 1: Run blockchain demo — shows immutability visually
  Step 2: Ask Claude Code — "tamper with block 2 and show how integrity breaks"
  Step 3: Ask Claude Code — "add a simple IoT device security checklist scanner"
  Step 4: Ask Claude Code — "explain Kyber-768 vs RSA-2048 key sizes and why quantum breaks RSA"
"""

import hashlib
import json
import time
from dataclasses import dataclass, field

# ── MINI BLOCKCHAIN ────────────────────────────────────────────────────────────
@dataclass
class Block:
    index: int
    data: str
    previous_hash: str
    timestamp: float = field(default_factory=time.time)
    hash: str = field(init=False)

    def __post_init__(self):
        self.hash = self._compute_hash()

    def _compute_hash(self) -> str:
        content = json.dumps({
            "index": self.index,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
        }, sort_keys=True)
        return hashlib.sha256(content.encode()).hexdigest()

    def is_valid(self) -> bool:
        return self.hash == self._compute_hash()


class Blockchain:
    def __init__(self):
        genesis = Block(0, "Genesis Block", "0" * 64)
        self.chain = [genesis]

    def add(self, data: str):
        prev = self.chain[-1]
        self.chain.append(Block(len(self.chain), data, prev.hash))

    def verify(self) -> list[str]:
        issues = []
        for i, block in enumerate(self.chain[1:], 1):
            if not block.is_valid():
                issues.append(f"Block {i} hash TAMPERED")
            if block.previous_hash != self.chain[i-1].hash:
                issues.append(f"Block {i} breaks chain — previous_hash mismatch")
        return issues


def demo_blockchain():
    print("\n=== MINI BLOCKCHAIN DEMO ===")
    bc = Blockchain()
    bc.add("Alice pays Bob: 50 BTC")
    bc.add("Bob pays Carol: 20 BTC")
    bc.add("Carol pays Dave: 5 BTC")

    print("\nChain (intact):")
    for b in bc.chain:
        print(f"  Block {b.index}: {b.data[:35]:<35} hash={b.hash[:16]}...")

    issues = bc.verify()
    status = "✓ VALID" if not issues else f"✗ TAMPERED: {issues}"
    print(f"\nChain integrity: {status}")

    print("\n>>> Ask Claude Code: 'tamper with block 2 data and show the cascade failure'")


# ── IOT SECURITY CHECKLIST ─────────────────────────────────────────────────────
def demo_iot_checklist():
    print("\n=== IoT DEVICE SECURITY CHECKLIST ===")

    # Simulated device config (what a real scanner would discover)
    device = {
        "name": "Smart Camera XYZ-300",
        "firmware_version": "1.2.3",  # old
        "default_credentials": True,  # bad
        "telnet_enabled": True,        # bad
        "ssh_enabled": False,
        "encrypted_storage": False,    # bad
        "tls_enabled": True,
        "auto_update": False,          # bad
        "open_ports": [23, 80, 554],   # telnet, HTTP, RTSP
    }

    checks = [
        ("Default credentials changed",     not device["default_credentials"],   "CRITICAL"),
        ("Telnet disabled",                  not device["telnet_enabled"],         "HIGH"),
        ("SSH enabled (not telnet)",         device["ssh_enabled"],               "HIGH"),
        ("Encrypted storage",                device["encrypted_storage"],          "MEDIUM"),
        ("TLS for communications",           device["tls_enabled"],               "HIGH"),
        ("Auto-updates enabled",             device["auto_update"],               "MEDIUM"),
        ("No unnecessary open ports",        23 not in device["open_ports"],      "HIGH"),
    ]

    print(f"\nDevice: {device['name']}  (FW: {device['firmware_version']})")
    passed = failed = 0
    for check, result, severity in checks:
        icon = "✓" if result else "✗"
        tag  = ""  if result else f"[{severity}]"
        print(f"  {icon} {check:<40} {tag}")
        if result: passed += 1
        else: failed += 1

    score = int(passed / len(checks) * 100)
    print(f"\nSecurity Score: {score}%  ({passed}/{len(checks)} checks passed)")
    if score < 60:
        print("Status: ⚠ HIGH RISK — Do not deploy on production network")


if __name__ == "__main__":
    demo_blockchain()
    demo_iot_checklist()

    print("\n\n>>> DISCUSSION PROMPTS for Claude Code:")
    print("  1. 'Why does RSA break under Shor's algorithm but AES does not?'")
    print("  2. 'What is lattice-based cryptography? Give a simple analogy.'")
    print("  3. 'Show a comparison table: RSA-2048 vs Kyber-768 vs NTRU — key size, speed'")
    print("  4. 'What NIST post-quantum standards were finalized in 2024?'")
```

### Output (captured)

```
=== MINI BLOCKCHAIN DEMO ===

Chain (intact):
  Block 0: Genesis Block                       hash=d3ec7f8b948f736a...
  Block 1: Alice pays Bob: 50 BTC              hash=5020dbde01352d2c...
  Block 2: Bob pays Carol: 20 BTC              hash=8a8fd1862b8de879...
  Block 3: Carol pays Dave: 5 BTC              hash=bcec5341f7de06fa...

Chain integrity: ✓ VALID

>>> Ask Claude Code: 'tamper with block 2 data and show the cascade failure'

=== IoT DEVICE SECURITY CHECKLIST ===

Device: Smart Camera XYZ-300  (FW: 1.2.3)
  ✗ Default credentials changed              [CRITICAL]
  ✗ Telnet disabled                          [HIGH]
  ✗ SSH enabled (not telnet)                 [HIGH]
  ✗ Encrypted storage                        [MEDIUM]
  ✓ TLS for communications                   
  ✗ Auto-updates enabled                     [MEDIUM]
  ✗ No unnecessary open ports                [HIGH]

Security Score: 14%  (1/7 checks passed)
Status: ⚠ HIGH RISK — Do not deploy on production network


>>> DISCUSSION PROMPTS for Claude Code:
  1. 'Why does RSA break under Shor's algorithm but AES does not?'
  2. 'What is lattice-based cryptography? Give a simple analogy.'
  3. 'Show a comparison table: RSA-2048 vs Kyber-768 vs NTRU — key size, speed'
  4. 'What NIST post-quantum standards were finalized in 2024?'
```

### Explanation

- Each **block hash** binds index, data, previous hash, and timestamp. Changing any field breaks `is_valid()` or the **link** to the next block — the teaching point for **tamper-evidence** (real chains add PoW/consensus; this is a minimal model).
- **Hashes in the capture** will differ from yours if timestamps differ between runs.
- The **IoT checklist** is a scored rubric: default creds, Telnet, no updates, and open Telnet illustrate typical **consumer device** failure modes; TLS alone does not save the device.

---

## 5. `05_attack_defense_sim.py` — SQL injection & XSS vs secure fixes (OWASP / Units I–III)

### Script

```python
"""
DEMO 5: Attack vs Defense Simulation — SQL Injection & XSS
"AI as Security Code Reviewer"

LIVE DEMO FLOW:
  Step 1: Show VULNERABLE code — ask Claude Code "find the vulnerabilities"
  Step 2: Ask Claude Code — "fix all vulnerabilities and explain each fix"
  Step 3: Ask Claude Code — "write unit tests that prove the fix works"
  Step 4: Ask Claude Code — "what OWASP Top 10 categories do these fall under?"

This is the most impactful demo: AI as real-time security reviewer.
"""

import sqlite3
import html

# ══════════════════════════════════════════════════════════════════════════════
# SECTION A: VULNERABLE CODE  (show students — then ask AI to find issues)
# ══════════════════════════════════════════════════════════════════════════════

class VulnerableApp:
    """Intentionally insecure — for educational purposes only."""

    def __init__(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("CREATE TABLE users (id INTEGER, name TEXT, password TEXT, role TEXT)")
        self.conn.execute("INSERT INTO users VALUES (1, 'alice', 'secret123', 'admin')")
        self.conn.execute("INSERT INTO users VALUES (2, 'bob',   'pass456',   'user')")
        self.conn.commit()

    def login(self, username: str, password: str) -> str:
        # VULNERABILITY 1: SQL Injection — never do this!
        query = f"SELECT * FROM users WHERE name='{username}' AND password='{password}'"
        print(f"  [QUERY] {query}")
        cursor = self.conn.execute(query)
        row = cursor.fetchone()
        return f"Logged in as: {row[1]} ({row[3]})" if row else "Login failed"

    def render_profile(self, user_input: str) -> str:
        # VULNERABILITY 2: XSS — never do this!
        return f"<div>Welcome, {user_input}!</div>"


# ══════════════════════════════════════════════════════════════════════════════
# SECTION B: LIVE ATTACK DEMO
# ══════════════════════════════════════════════════════════════════════════════

def demo_sql_injection():
    print("\n=== SQL INJECTION DEMO ===")
    app = VulnerableApp()

    print("\n[Normal login]")
    result = app.login("alice", "secret123")
    print(f"  Result: {result}")

    print("\n[SQL Injection attack — bypass password check]")
    malicious_user = "alice'--"  # comment out the password check
    result = app.login(malicious_user, "wrongpassword")
    print(f"  Input : username='{malicious_user}', password='wrongpassword'")
    print(f"  Result: {result}  ← logged in WITHOUT correct password!")

    print("\n[SQL Injection — extract ALL users]")
    result = app.login("' OR '1'='1", "x")
    print(f"  Result: {result}  ← gets first user in table")


def demo_xss():
    print("\n=== XSS (Cross-Site Scripting) DEMO ===")
    app = VulnerableApp()

    normal = app.render_profile("Alice")
    print(f"Normal input  : {normal}")

    xss_payload = "<script>document.cookie='stolen='+document.cookie;alert('XSS')</script>"
    injected = app.render_profile(xss_payload)
    print(f"XSS input     : {injected}")
    print("  ↑ This executes in the browser — steals cookies, redirects, etc.")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION C: SECURE VERSION  (after Claude Code fixes it)
# ══════════════════════════════════════════════════════════════════════════════

class SecureApp:
    """Ask Claude Code: 'rewrite VulnerableApp securely and explain each change'"""

    def __init__(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("CREATE TABLE users (id INTEGER, name TEXT, password TEXT, role TEXT)")
        self.conn.execute("INSERT INTO users VALUES (1, 'alice', 'secret123', 'admin')")
        self.conn.commit()

    def login(self, username: str, password: str) -> str:
        # FIX 1: Parameterized query — SQL injection impossible
        cursor = self.conn.execute(
            "SELECT * FROM users WHERE name=? AND password=?",
            (username, password)
        )
        row = cursor.fetchone()
        return f"Logged in as: {row[1]} ({row[3]})" if row else "Login failed"

    def render_profile(self, user_input: str) -> str:
        # FIX 2: HTML escape — XSS impossible
        safe = html.escape(user_input)
        return f"<div>Welcome, {safe}!</div>"


def demo_secure():
    print("\n=== SECURE VERSION ===")
    app = SecureApp()

    print("[SQL Injection attempt on secure app]")
    result = app.login("alice'--", "wrongpassword")
    print(f"  Result: {result}  ← correctly rejected")

    print("\n[XSS attempt on secure app]")
    xss = "<script>alert('XSS')</script>"
    result = app.render_profile(xss)
    print(f"  Result: {result}  ← script tags escaped, harmless")


if __name__ == "__main__":
    demo_sql_injection()
    demo_xss()
    demo_secure()

    print("\n\n>>> KEY PROMPTS for Claude Code:")
    print("  1. 'Review VulnerableApp for all OWASP Top 10 issues'")
    print("  2. 'What is the attack payload that would drop the users table here?'")
    print("  3. 'Write pytest tests that confirm the secure version blocks all these attacks'")
    print("  4. 'Add bcrypt password hashing to the secure version'")
```

### Output (captured)

```
=== SQL INJECTION DEMO ===

[Normal login]
  [QUERY] SELECT * FROM users WHERE name='alice' AND password='secret123'
  Result: Logged in as: alice (admin)

[SQL Injection attack — bypass password check]
  [QUERY] SELECT * FROM users WHERE name='alice'--' AND password='wrongpassword'
  Input : username='alice'--', password='wrongpassword'
  Result: Logged in as: alice (admin)  ← logged in WITHOUT correct password!

[SQL Injection — extract ALL users]
  [QUERY] SELECT * FROM users WHERE name='' OR '1'='1' AND password='x'
  Result: Login failed  ← gets first user in table

=== XSS (Cross-Site Scripting) DEMO ===
Normal input  : <div>Welcome, Alice!</div>
XSS input     : <div>Welcome, <script>document.cookie='stolen='+document.cookie;alert('XSS')</script>!</div>
  ↑ This executes in the browser — steals cookies, redirects, etc.

=== SECURE VERSION ===
[SQL Injection attempt on secure app]
  Result: Login failed  ← correctly rejected

[XSS attempt on secure app]
  Result: <div>Welcome, &lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;!</div>  ← script tags escaped, harmless


>>> KEY PROMPTS for Claude Code:
  1. 'Review VulnerableApp for all OWASP Top 10 issues'
  2. 'What is the attack payload that would drop the users table here?'
  3. 'Write pytest tests that confirm the secure version blocks all these attacks'
  4. 'Add bcrypt password hashing to the secure version'
```

### Explanation

- **String concatenation into SQL** lets the attacker break out of the string literal (`alice'--`), so the rest of the `WHERE` clause is commented out and the **password is ignored** — classic **authentication bypass**.
- The third example uses `"' OR '1'='1"` with password `x`. SQLite parses `AND` with higher binding than `OR`, so the condition becomes roughly: match `name=''` **or** (`'1'='1'` **and** `password='x'`). No row satisfies that combined constraint in this tiny table, so the run shows **Login failed**. Other databases or parentheses in the query could yield a row — use this to teach **parser/precedence** and why **parameterized queries** remove the ambiguity entirely.
- **XSS**: embedding raw user input in HTML lets `<script>` run in the victim’s browser; **`html.escape`** turns angle brackets into entities so the browser shows text, not code.
- **`SecureApp`** uses **bound parameters** and escaping — the live output shows injection strings treated as **literal** username/password, and script content neutralized.

---

## Summary table

| Script | Topic | Takeaway |
|--------|--------|----------|
| `01_crypto_basics.py` | AES (Fernet), SHA-256 | Symmetric key + one-way hash properties |
| `02_tls_inspector.py` | TLS, cert, SANs | PKI fields visible on a real HTTPS connection |
| `03_network_scanner.py` | Port scan, iptables sketch | Attack surface vs allowlist defense (localhost varies) |
| `04_modern_security.py` | Chain of hashes, IoT | Tamper-evidence; device hygiene scoring |
| `05_attack_defense_sim.py` | SQLi, XSS | Unsafe string building vs parameters + escape |
