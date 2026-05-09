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
from datetime import datetime, timezone

try:
    from cryptography import x509
    from cryptography.hazmat.backends import default_backend
except ImportError:
    x509 = None  # type: ignore
    default_backend = None  # type: ignore


def _format_x509_name(name: "x509.Name") -> str:
    """Human-readable distinguished name (RFC 4514 style)."""
    return name.rfc4514_string()


def _print_verified_chain(chain_der: list[bytes] | None) -> None:
    """Print full chain leaf → root (requires Python 3.13+ get_verified_chain + cryptography)."""
    if not chain_der:
        print(f"\n[Certificate chain]")
        print("  (unavailable — need Python 3.13+ ssl.SSLSocket.get_verified_chain())")
        return
    if x509 is None:
        print(f"\n[Certificate chain] ({len(chain_der)} certificate(s) DER)")
        print("  Install `cryptography` to print Subject/Issuer per cert: pip install cryptography")
        return

    print(f"\n[Certificate chain] — leaf → root ({len(chain_der)} certificate(s))")
    n = len(chain_der)
    for i, der in enumerate(chain_der):
        if i == 0:
            role = "Leaf (end-entity)"
        elif i == n - 1:
            role = "Root / trust anchor"
        else:
            role = f"Intermediate {i}"
        c = x509.load_der_x509_certificate(der, default_backend())
        subj = _format_x509_name(c.subject)
        iss = _format_x509_name(c.issuer)
        print(f"  [{i}] {role}")
        print(f"      Subject : {subj}")
        print(f"      Issuer  : {iss}")
        if c.subject == c.issuer:
            print(f"      Note    : self-signed (typical for locally trusted roots)")


def inspect_tls(hostname: str, port: int = 443):
    print(f"\n=== TLS CERTIFICATE INSPECTOR: {hostname} ===")

    context = ssl.create_default_context()

    chain_der: list[bytes] | None = None
    with socket.create_connection((hostname, port), timeout=5) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            cert = ssock.getpeercert()
            protocol = ssock.version()
            cipher = ssock.cipher()
            if hasattr(ssock, "get_verified_chain"):
                try:
                    chain_der = ssock.get_verified_chain()
                except ssl.SSLError:
                    chain_der = None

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

    _print_verified_chain(chain_der)

    # Validity window (cert times from OpenSSL are UTC)
    not_before = datetime.strptime(cert["notBefore"], "%b %d %H:%M:%S %Y %Z")
    not_after  = datetime.strptime(cert["notAfter"],  "%b %d %H:%M:%S %Y %Z")
    not_after_utc = not_after.replace(tzinfo=timezone.utc)
    now_utc = datetime.now(timezone.utc)
    days_left = (not_after_utc - now_utc).days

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
