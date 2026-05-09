# Quick Reference: Claude Code Prompts for Live Session

Copy-paste these prompts during the live demo.

## Crypto (Module 1)
```
Add RSA-2048 asymmetric encryption to this script. Encrypt the same message, show the public/private key sizes vs AES, then decrypt it.
```
```
Add a digital signature: sign the message with RSA private key, verify with public key, then show what happens when the message is tampered.
```
```
Explain why RSA is mathematically hard to break. Use the simplest possible analogy, then show the actual math.
```

## TLS (Module 2)
```
Add a check that flags weak cipher suites: any cipher lacking forward secrecy (no ECDHE/DHE), or using RC4, DES, or MD5.
```
```
Show the full certificate chain from the leaf cert to the root CA for the connection.
```
```
Explain what a man-in-the-middle attack on TLS looks like and why certificate pinning defeats it.
```

## Network Scanning (Module 3)
```
Add banner grabbing to the port scanner: after finding an open port, connect and read the first 100 bytes of the service response.
```
```
Generate iptables firewall rules: allow SSH(22), HTTP(80), HTTPS(443), drop everything else, and log all dropped packets.
```
```
Write a Snort IDS rule to detect a TCP SYN scan (nmap -sS). Explain each field of the rule.
```

## Attack/Defense (Module 4)
```
Review this VulnerableApp class for all OWASP Top 10 vulnerabilities. List each one with: vulnerability type, attack payload example, and severity.
```
```
Fix all vulnerabilities in VulnerableApp. Add a comment on each fix explaining what was wrong and why the fix works.
```
```
Write pytest tests for SecureApp that prove SQL injection, XSS, and authentication bypass are all impossible.
```
```
Add bcrypt password hashing to SecureApp. Show why storing plain-text passwords is catastrophic.
```

## Modern Security (Module 5)
```
Tamper with block 2 in the blockchain by changing its data. Show how this breaks the hash chain and all subsequent blocks fail validation.
```
```
Create a comparison table: RSA-2048, ECDSA-256, Kyber-768, Dilithium3 — compare key size, signature size, speed, and quantum resistance.
```
```
Explain Shor's algorithm in plain English. Why does it break RSA and ECC but not AES or SHA-256?
```
```
What NIST post-quantum cryptography standards were finalized in 2024? What algorithms and use cases?
```

## "Wow Factor" Prompts (use anytime)
```
You are a penetration tester. Given this network config [paste output], what are the top 3 attack paths?
```
```
Generate a complete security review checklist for a REST API that handles payment data.
```
```
Explain the entire HTTPS handshake for https://google.com as if you are wireshark narrating each packet.
```
```
What are the top 5 security mistakes junior developers make? Show vulnerable code and the fix for each.
```
