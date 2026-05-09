"""
CREATIVE DEMO 1: AI Log Detective
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BEFORE GenAI: SOC analyst + SIEM tool + hours of correlation
AFTER GenAI : Paste logs → Claude identifies attack, classifies, responds

THE WOW MOMENT: Students see raw, messy logs. Then Claude Code reads
them and narrates the attack like a detective — naming the attacker's
technique, the MITRE ATT&CK category, and the exact response steps.

LIVE DEMO STEPS:
  Step 1: Run this — show the raw logs (look scary and unreadable)
  Step 2: Ask Claude Code (prompt below) — it reads and narrates the attack
  Step 3: Ask Claude Code — "generate an automated alert rule for this pattern"
  Step 4: Ask Claude Code — "write a Python log parser that detects this in real-time"

PROMPT TO USE:
  "Analyze these server logs. Identify: (1) what attack is happening,
   (2) the attacker's IP and timeline, (3) what they were trying to achieve,
   (4) what MITRE ATT&CK technique this is, (5) immediate response steps."
"""

# ── SIMULATED ATTACK LOGS ──────────────────────────────────────────────────────
# These represent a realistic multi-stage attack.
# This is the data students will feed to Claude Code.

NGINX_ACCESS_LOGS = """
192.168.1.105 - - [18/Apr/2026:02:13:01 +0000] "GET / HTTP/1.1" 200 1234
192.168.1.105 - - [18/Apr/2026:02:13:02 +0000] "GET /robots.txt HTTP/1.1" 200 45
192.168.1.105 - - [18/Apr/2026:02:13:02 +0000] "GET /sitemap.xml HTTP/1.1" 404 0
10.0.0.47 - - [18/Apr/2026:02:14:15 +0000] "GET /admin HTTP/1.1" 301 0
10.0.0.47 - - [18/Apr/2026:02:14:15 +0000] "GET /admin/ HTTP/1.1" 200 4521
10.0.0.47 - - [18/Apr/2026:02:14:16 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:16 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:17 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:17 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:18 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:18 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:19 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:19 +0000] "POST /admin/login HTTP/1.1" 401 0
10.0.0.47 - - [18/Apr/2026:02:14:20 +0000] "POST /admin/login HTTP/1.1" 200 892
10.0.0.47 - - [18/Apr/2026:02:14:21 +0000] "GET /admin/users HTTP/1.1" 200 18432
10.0.0.47 - - [18/Apr/2026:02:14:22 +0000] "GET /admin/config HTTP/1.1" 200 3201
10.0.0.47 - - [18/Apr/2026:02:14:23 +0000] "GET /admin/export?table=users HTTP/1.1" 200 524288
10.0.0.47 - - [18/Apr/2026:02:14:25 +0000] "GET /admin/export?table=transactions HTTP/1.1" 200 1048576
10.0.0.47 - - [18/Apr/2026:02:15:00 +0000] "POST /admin/users/create HTTP/1.1" 201 0
10.0.0.47 - - [18/Apr/2026:02:15:01 +0000] "GET /logout HTTP/1.1" 302 0
"""

AUTH_LOGS = """
Apr 18 02:14:20 webserver sshd[1234]: Failed password for root from 10.0.0.47 port 54321
Apr 18 02:14:21 webserver sshd[1234]: Failed password for root from 10.0.0.47 port 54321
Apr 18 02:14:22 webserver sshd[1234]: Failed password for admin from 10.0.0.47 port 54322
Apr 18 02:14:22 webserver sudo[5678]: www-data : command not allowed ; USER=root ; COMMAND=/bin/bash
Apr 18 02:14:23 webserver sshd[1234]: Accepted password for deploy from 10.0.0.47 port 54323
Apr 18 02:14:24 webserver sudo[5679]: deploy : TTY=pts/0 ; PWD=/home/deploy ; USER=root ; COMMAND=/bin/cat /etc/shadow
Apr 18 02:14:24 webserver sudo[5679]: pam_unix(sudo:auth): authentication failure
Apr 18 02:15:00 webserver useradd[9012]: new user: name=backdoor_acct, UID=0, GID=0, home=/root
"""

FIREWALL_LOGS = """
Apr 18 02:13:58 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=22
Apr 18 02:13:59 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=3306
Apr 18 02:14:00 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=5432
Apr 18 02:14:01 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=6379
Apr 18 02:14:02 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=27017
Apr 18 02:14:03 firewall ALLOWED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=80
Apr 18 02:14:03 firewall ALLOWED IN=eth0 SRC=10.0.0.47 DST=10.0.0.1 PROTO=TCP DPT=443
Apr 18 02:25:00 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.200 PROTO=ICMP
Apr 18 02:25:01 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.201 PROTO=ICMP
Apr 18 02:25:02 firewall BLOCKED IN=eth0 SRC=10.0.0.47 DST=10.0.0.202 PROTO=ICMP
"""


def display_raw_logs():
    """Show the raw logs exactly as a security analyst would receive them."""
    print("=" * 70)
    print("RAW SERVER LOGS — 18 April 2026, 02:13–02:25 UTC")
    print("(These just arrived in your inbox. What happened?)")
    print("=" * 70)
    print("\n[NGINX ACCESS LOG]")
    print(NGINX_ACCESS_LOGS)
    print("[AUTH / SYSLOG]")
    print(AUTH_LOGS)
    print("[FIREWALL LOG]")
    print(FIREWALL_LOGS)


def automated_analysis():
    """
    What Claude Code does when you paste these logs.
    Run this to preview — or use the raw logs above as the actual Claude prompt.
    """
    print("\n" + "=" * 70)
    print("AUTOMATED PATTERN DETECTION (Python-side pre-processing)")
    print("=" * 70)

    import re
    from collections import Counter

    # Count 401s per IP
    auth_failures = re.findall(r'(\d+\.\d+\.\d+\.\d+).*POST /admin/login.*401', NGINX_ACCESS_LOGS)
    ip_counts = Counter(auth_failures)
    for ip, count in ip_counts.most_common():
        print(f"\n⚠  Brute-force detected: {ip} made {count} failed login attempts in <5 seconds")
        print(f"   → MITRE ATT&CK T1110.001: Brute Force — Password Guessing")

    # Data exfiltration
    exports = re.findall(r'export\?table=(\w+).*200 (\d+)', NGINX_ACCESS_LOGS)
    for table, size in exports:
        print(f"\n⚠  Data exfiltration: table '{table}' exported ({int(size)//1024} KB)")
        print(f"   → MITRE ATT&CK T1041: Exfiltration Over C2 Channel")

    # Backdoor account
    if "backdoor_acct" in AUTH_LOGS:
        print(f"\n🚨 CRITICAL: Backdoor account created with UID=0 (root)")
        print(f"   → MITRE ATT&CK T1136.001: Create Account — Local Account")
        print(f"   → IMMEDIATE ACTION: disable account, audit all changes since 02:14")

    # Lateral movement
    icmp_blocks = re.findall(r'BLOCKED.*ICMP', FIREWALL_LOGS)
    if len(icmp_blocks) >= 3:
        print(f"\n⚠  Internal network scan: {len(icmp_blocks)} ICMP probes blocked")
        print(f"   → MITRE ATT&CK T1018: Remote System Discovery")

    print("\n" + "=" * 70)
    print("ATTACK TIMELINE RECONSTRUCTION")
    print("=" * 70)
    timeline = [
        ("02:13:58", "Attacker (10.0.0.47) probes firewall — scans ports 22,3306,5432,6379"),
        ("02:14:03", "Only HTTP/HTTPS open — pivots to web attack"),
        ("02:14:15", "Discovers /admin panel"),
        ("02:14:16", "Brute-forces admin login — 8 attempts in 4 seconds"),
        ("02:14:20", "Login SUCCESS — weak/common password cracked"),
        ("02:14:21", "Enumerates users and config"),
        ("02:14:23", "Exfiltrates users table (512 KB) and transactions (1 MB)"),
        ("02:15:00", "Creates backdoor root account"),
        ("02:25:00", "Pivots: scans internal network via ICMP"),
    ]
    for time, event in timeline:
        print(f"  {time}  {event}")


if __name__ == "__main__":
    display_raw_logs()
    automated_analysis()

    print("\n\n>>> NOW: paste the raw logs above into Claude Code and use this prompt:")
    print("""
  "Analyze these server logs. Tell me:
   1. What attack happened — step by step narrative
   2. What the attacker's goal was
   3. MITRE ATT&CK technique IDs for each phase
   4. Immediate incident response actions (what to do RIGHT NOW)
   5. Write a Python script that auto-detects this attack pattern in real-time"
""")
    print("BEFORE GenAI: This analysis took a trained SOC analyst 2–4 hours.")
    print("AFTER GenAI : You just did it in 30 seconds.")
