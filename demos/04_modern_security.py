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
