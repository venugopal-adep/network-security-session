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
