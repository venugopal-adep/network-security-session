"""
CREATIVE DEMO 4: Protocol Decoder / Wireshark Whisperer
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BEFORE GenAI: Reading network packets required Wireshark expertise,
              protocol RFC knowledge, and hex decoding skills — years to learn.
AFTER GenAI : Paste raw hex/packet bytes → Claude narrates what happened,
              identifies the protocol, flags anomalies, explains every field.

THE WOW MOMENT: Show raw hex bytes. Ask "what is this?" — Claude explains
it like a protocol expert who read all the RFCs.

LIVE DEMO STEPS:
  Step 1: Run this — generates real DNS/HTTP/TCP packets (parseable bytes)
  Step 2: Paste the hex dump into Claude Code with Prompt A
  Step 3: Ask Prompt B — Claude narrates the full HTTP session
  Step 4: Ask Prompt C — Claude writes a custom packet parser for it

NOTE: This uses only Python stdlib — no root/pcap needed for the demo.
"""

import socket
import struct
import binascii

# ── REAL PACKET DATA ──────────────────────────────────────────────────────────
# These are actual protocol bytes that Claude will decode.
# In the live demo, paste these hex strings into Claude Code.

# DNS Query: "who is google.com?"
DNS_QUERY_HEX = (
    "ab cd"   # Transaction ID
    " 01 00"  # Flags: standard query, recursion desired
    " 00 01"  # Questions: 1
    " 00 00"  # Answer RRs: 0
    " 00 00"  # Authority RRs: 0
    " 00 00"  # Additional RRs: 0
    # QNAME: google.com
    " 06"     # length of "google"
    " 67 6f 6f 67 6c 65"  # "google"
    " 03"     # length of "com"
    " 63 6f 6d"  # "com"
    " 00"     # root label
    " 00 01"  # QTYPE: A record
    " 00 01"  # QCLASS: IN (internet)
)

# HTTP GET Request bytes
HTTP_REQUEST = (
    b"GET /login HTTP/1.1\r\n"
    b"Host: college-portal.edu\r\n"
    b"User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)\r\n"
    b"Cookie: session=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
    b"eyJzdHUiOiJTMDAxIiwicm9sZSI6InN0dWRlbnQifQ."
    b"SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c\r\n"
    b"Connection: keep-alive\r\n"
    b"\r\n"
)

# Suspicious HTTP request (SQL injection attempt)
SUSPICIOUS_REQUEST = (
    b"GET /api/marks?student_id=1%27+OR+%271%27%3D%271 HTTP/1.1\r\n"
    b"Host: college-portal.edu\r\n"
    b"User-Agent: sqlmap/1.7.8#stable (https://sqlmap.org)\r\n"
    b"X-Forwarded-For: 10.0.0.47\r\n"
    b"\r\n"
)

# ARP packet (for network-layer discussion)
ARP_HEX = (
    "ff ff ff ff ff ff"  # Dst: broadcast
    " aa bb cc dd ee ff"  # Src MAC
    " 08 06"             # EtherType: ARP
    " 00 01"             # Hardware type: Ethernet
    " 08 00"             # Protocol type: IPv4
    " 06"                # Hardware size: 6
    " 04"                # Protocol size: 4
    " 00 01"             # Opcode: request
    " aa bb cc dd ee ff"  # Sender MAC
    " c0 a8 01 01"       # Sender IP: 192.168.1.1
    " 00 00 00 00 00 00"  # Target MAC: unknown
    " c0 a8 01 64"       # Target IP: 192.168.1.100
)


def display_raw_bytes():
    """Show the raw data — looks like noise to the untrained eye."""
    print("=" * 65)
    print("  RAW NETWORK DATA — What you see in Wireshark")
    print("  (Feed these to Claude Code — ask 'what is this?')")
    print("=" * 65)

    print("\n[CAPTURE 1: UDP packet to port 53]")
    print(f"  Hex: {DNS_QUERY_HEX[:60]}...")
    print(f"  → Before GenAI: open RFC 1035, read 50 pages, decode by hand")

    print("\n[CAPTURE 2: TCP stream bytes]")
    print(f"  {HTTP_REQUEST[:120].decode('utf-8', errors='replace')}")

    print("\n[CAPTURE 3: Suspicious request]")
    print(f"  {SUSPICIOUS_REQUEST.decode('utf-8', errors='replace')}")

    print("\n[CAPTURE 4: Raw Ethernet frame hex]")
    print(f"  {ARP_HEX}")


def decode_dns_manually():
    """Show the manual decoding — to contrast with AI approach."""
    print("\n" + "=" * 65)
    print("  MANUAL DNS DECODE (what experts do — painful)")
    print("=" * 65)

    clean = DNS_QUERY_HEX.replace(" ", "")
    data = bytes.fromhex(clean)

    txid = struct.unpack(">H", data[0:2])[0]
    flags = struct.unpack(">H", data[2:4])[0]
    qdcount = struct.unpack(">H", data[4:6])[0]

    print(f"  Transaction ID : 0x{txid:04X} ({txid})")
    print(f"  Flags          : 0x{flags:04X}")
    print(f"    QR  (query/response) : {(flags >> 15) & 1}")
    print(f"    RD  (recursion desired): {(flags >> 8) & 1}")
    print(f"  Questions      : {qdcount}")

    # Parse QNAME
    pos = 12
    labels = []
    while data[pos] != 0:
        length = data[pos]
        labels.append(data[pos+1:pos+1+length].decode())
        pos += 1 + length
    domain = ".".join(labels)

    qtype_map = {1: "A", 28: "AAAA", 5: "CNAME", 15: "MX", 6: "SOA"}
    qtype = struct.unpack(">H", data[pos+1:pos+3])[0]

    print(f"  Query          : {domain}")
    print(f"  Query Type     : {qtype_map.get(qtype, qtype)} record")
    print(f"\n  → This took 20 lines of code and reading RFC 1035 first")


def detect_anomalies():
    """What Claude Code generates when asked to analyze for attacks."""
    print("\n" + "=" * 65)
    print("  AI-GENERATED ANOMALY DETECTION")
    print("=" * 65)

    import re
    import urllib.parse

    # Decode the suspicious request
    req = SUSPICIOUS_REQUEST.decode('utf-8', errors='replace')
    url_match = re.search(r'GET (\S+)', req)
    ua_match  = re.search(r'User-Agent: (.+)', req)

    if url_match:
        decoded_url = urllib.parse.unquote(url_match.group(1))
        print(f"\n  URL (decoded): {decoded_url}")

        if "'" in decoded_url or "OR" in decoded_url.upper():
            print(f"  🚨 SQL INJECTION: single quote + boolean logic detected")

    if ua_match and "sqlmap" in ua_match.group(1).lower():
        print(f"  🚨 AUTOMATED SCANNER: sqlmap User-Agent identified")
        print(f"     → This is a tool, not a human browser")

    # JWT analysis
    jwt_match = re.search(r'session=([\w\-\.]+)', HTTP_REQUEST.decode())
    if jwt_match:
        jwt = jwt_match.group(1)
        parts = jwt.split('.')
        if len(parts) == 3:
            import base64
            def b64decode_pad(s):
                s += '=' * (4 - len(s) % 4)
                return base64.b64decode(s).decode('utf-8', errors='replace')
            try:
                header  = b64decode_pad(parts[0])
                payload = b64decode_pad(parts[1])
                print(f"\n  JWT in Cookie:")
                print(f"    Header : {header}")
                print(f"    Payload: {payload}")
                print(f"    ⚠ Role is in JWT payload — can be tampered client-side!")
            except Exception:
                pass


if __name__ == "__main__":
    display_raw_bytes()
    decode_dns_manually()
    detect_anomalies()

    print("\n\n>>> PROMPTS that replace years of protocol expertise:")
    print("""
  PROMPT A — DECODE:
  "Here is a hex dump of a UDP packet captured on port 53.
   Decode every field according to DNS protocol (RFC 1035).
   What domain is being queried? What record type?"
  [paste DNS_QUERY_HEX]

  PROMPT B — NARRATE:
  "Here are two HTTP requests captured from the same IP 10 seconds apart.
   Tell me: what is the attacker doing? What tool are they using?
   What data are they after? How would you block this in nginx?"
  [paste SUSPICIOUS_REQUEST]

  PROMPT C — WRITE PARSER:
  "Write a Python script that reads a pcap file and flags:
   (1) SQL injection attempts in URLs
   (2) Known scanner User-Agents
   (3) JWT tokens with role fields that could be tampered
   Use scapy for packet parsing."

  PROMPT D — RFC SHORTCUT:
  "Explain the TLS 1.3 ClientHello message fields as if I am
   reading a Wireshark capture. What does each byte mean?
   What would a forged/malicious ClientHello look like?"
""")
    print("BEFORE GenAI: RFC expertise + years of Wireshark practice")
    print("AFTER GenAI : Paste bytes → instant expert-level analysis")
