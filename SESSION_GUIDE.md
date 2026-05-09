# Network Security Session — AI-Powered Live Demo Guide

**Audience**: Engineering students  
**Duration**: 3–4 hours (can trim to 2 hours — see "Short Version" below)  
**Tools**: Claude Code CLI (primary) + Cursor IDE (secondary)  
**Theme**: *"AI as your Security Co-Pilot"*

---

## The Core Narrative

> **You are a junior security engineer on Day 1.**  
> You don't know every algorithm by heart.  
> But with AI, you can implement, analyze, break, and defend — right now.

This reframes AI from "cheating" to "professional amplification."  
Show students that senior engineers use exactly these tools.

---

## Setup (Do Before the Session)

```bash
# 1. Install dependencies
pip install cryptography

# 2. Verify all demos run
cd demos/
python 01_crypto_basics.py
python 02_tls_inspector.py
python 03_network_scanner.py
python 04_modern_security.py
python 05_attack_defense_sim.py

# 3. Open Claude Code in terminal
claude   # or: cursor .
```

**Have two windows side by side**: terminal (Claude Code) + Cursor (code view)

---

## Session Flow

### Opening Hook (5 min)
**Ask the audience**: "How long would it take you to implement AES encryption from scratch?"  
→ Typical answer: days/weeks  
**Then say**: "Watch this." → Live prompt in Claude Code.

---

### MODULE 1 — Cryptography (30 min)
**Syllabus**: Units I & II  
**File**: `demos/01_crypto_basics.py`

| Step | What you do | What students see |
|------|-------------|-------------------|
| Run as-is | `python 01_crypto_basics.py` | AES encryption working |
| Claude Code prompt | *"Add RSA asymmetric encryption. Encrypt the same message and compare key sizes with AES"* | RSA code generated live |
| Claude Code prompt | *"Add digital signature: sign the message with RSA private key, verify with public key"* | Full PKI flow |
| Discussion prompt | *"Explain why RSA works — the mathematical trapdoor"* | AI explains math in plain English |

**Key teaching moment**: Same key encrypts/decrypts (symmetric) vs different keys (asymmetric).  
Show key sizes: AES=32 bytes, RSA=256 bytes for RSA-2048.

---

### MODULE 2 — TLS & PKI (25 min)
**Syllabus**: Unit III  
**File**: `demos/02_tls_inspector.py`

| Step | What you do | What students see |
|------|-------------|-------------------|
| Run as-is | `python 02_tls_inspector.py` | Real cert data from google.com |
| Claude Code prompt | *"Add check: flag if cipher suite lacks forward secrecy (no ECDHE/DHE)"* | Security audit logic |
| Claude Code prompt | *"Show the full certificate chain — from leaf to root CA"* | Trust chain visualization |
| Discussion | *"What happens if a CA is compromised? (DigiNotar 2011)"* | Real-world incident |

**Key teaching moment**: Show the cert's issuer chain. Ask: "Why do browsers trust this?"  
→ Leads to PKI, Root CAs, and the web of trust.

---

### MODULE 3 — Attack Detection (30 min)
**Syllabus**: Unit IV  
**File**: `demos/03_network_scanner.py`

| Step | What you do | What students see |
|------|-------------|-------------------|
| Run as-is | `python 03_network_scanner.py` | Open ports on localhost |
| Claude Code prompt | *"Add banner grabbing — connect to each open port and read the service banner"* | Service fingerprinting |
| Claude Code prompt | *"Generate iptables rules to allow only SSH, HTTP, HTTPS and drop everything else"* | Firewall rules generated |
| Claude Code prompt | *"Write a Snort IDS rule to detect a SYN scan (nmap default scan)"* | IDS rule syntax |

**Key teaching moment**: Show risky open ports (Telnet=23, MySQL=3306 exposed).  
Ask: "What could an attacker do with a public-facing Redis on port 6379?"

---

### MODULE 4 — Attack vs Defense (35 min) ← MOST IMPACTFUL
**Syllabus**: Units I–III (OWASP)  
**File**: `demos/05_attack_defense_sim.py`

| Step | What you do | What students see |
|------|-------------|-------------------|
| Show vulnerable code | Open in Cursor, don't run yet | Students guess the bugs |
| Run the attack | `python 05_attack_defense_sim.py` | SQL injection works live |
| Claude Code prompt | *"Review this code for all OWASP Top 10 vulnerabilities. Be specific."* | Detailed security audit |
| Claude Code prompt | *"Fix all vulnerabilities and explain each fix in a comment"* | Secure code generated |
| Claude Code prompt | *"Write pytest tests that prove SQL injection and XSS are now impossible"* | Security tests generated |

**Key teaching moment**: Run the injection payload `alice'--` and watch it bypass auth.  
Then show the parameterized query fix — same attack, zero effect.

---

### MODULE 5 — Modern Topics (20 min)
**Syllabus**: Unit V  
**File**: `demos/04_modern_security.py`

| Step | What you do | What students see |
|------|-------------|-------------------|
| Run blockchain demo | `python 04_modern_security.py` | Immutable chain |
| Claude Code prompt | *"Tamper with block 2's data and show how the hash cascade breaks the whole chain"* | Tamper-evident property |
| IoT checklist | Already in script | Real-world risk scoring |
| Discussion | *"Why does Shor's algorithm break RSA but not AES?"* | Post-quantum intuition |
| Claude Code prompt | *"Create a comparison table: RSA-2048 vs Kyber-768 — key size, speed, quantum resistance"* | PQC comparison |

---

## The Meta-Lesson (5 min closing)

Show this AI workflow explicitly:

```
1. "Implement X for me"      → Working code in seconds
2. "Explain how X works"     → Deep technical explanation
3. "What's wrong with this?" → Security audit
4. "How would an attacker exploit this?" → Threat modeling
5. "Fix it and write tests"  → Secure code + test suite
```

**Say**: "You just did in 3 hours what would take a textbook 300 pages and a week to code.  
AI doesn't replace security knowledge — it lets you apply it 10x faster."

---

## Short Version (2 hours)

Pick 3 of the 5 modules. Recommended combo:
- **Module 1** (Crypto — builds foundation)
- **Module 4** (Attack/Defense — most dramatic)
- **Module 5** (Modern topics — most contemporary)

---

## Backup Prompts (if a demo fails)

If code doesn't run, switch to pure Claude Code Q&A:

```
"Explain the Diffie-Hellman key exchange with a simple analogy"
"Show me a real TLS 1.3 handshake sequence step by step"
"What are the 5 most common ways corporate networks get breached?"
"Generate a security checklist for a new web API"
"What is the difference between IDS and IPS? Give real product examples"
```

---

## Claude Code vs Cursor — When to Use Each

| Situation | Use |
|-----------|-----|
| Running code, terminal output visible to audience | **Claude Code CLI** |
| Editing code with students watching inline changes | **Cursor** |
| Long explanations / concept questions | **Claude Code CLI** (chat mode) |
| Code review with inline comments | **Cursor** |

**Recommended**: Start all demos in Claude Code CLI. Switch to Cursor when editing gets complex.

---

## Student Engagement Tips

- **"What will happen?"** — Ask before running each attack. Let them predict.
- **"You write the prompt"** — Take one prompt from a student each module.
- **"Break it"** — Challenge them to find a prompt that makes the AI generate insecure code.
- **"Compare"** — Show the same question to ChatGPT vs Claude. Discuss the differences.

---

## Key Talking Points Per Syllabus Unit

| Unit | One-liner for students |
|------|----------------------|
| I — Network Basics & Crypto Math | "Security = math problems that are easy one way, impossible the other" |
| II — Symmetric/Asymmetric | "Symmetric = one key, fast. Asymmetric = two keys, enables trust over untrusted channels" |
| III — TLS/PKI/VPN | "Every HTTPS connection runs 3 of these algorithms simultaneously" |
| IV — Wireless/Firewalls/IDS | "Attack surface = everything reachable. Defense = minimize and monitor" |
| V — Cloud/IoT/PQC | "Quantum computers don't exist yet, but we're already building defenses" |
