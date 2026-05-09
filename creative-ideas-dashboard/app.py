"""
Creative AI Security Ideas - Interactive Dashboard Server
Demonstrates 25 brilliant ideas for teaching network security with Claude
"""

from flask import Flask, render_template, jsonify, request
import json
from datetime import datetime
import hashlib
import re

app = Flask(__name__, static_folder='.', static_url_path='')

# Demo data and simulations
class SecurityDemos:
    @staticmethod
    def demo_network_analysis():
        """Simulate network vulnerability analysis"""
        return {
            "vulnerabilities": [
                {
                    "severity": "CRITICAL",
                    "issue": "Direct internet access to database",
                    "description": "Database server directly exposed to internet without firewall protection",
                    "recommendation": "Place database in private subnet, restrict to application servers only"
                },
                {
                    "severity": "HIGH",
                    "issue": "No DMZ segmentation",
                    "description": "Web servers on same network as internal resources",
                    "recommendation": "Create DMZ zone, restrict lateral movement between zones"
                },
                {
                    "severity": "HIGH",
                    "issue": "Missing network intrusion detection",
                    "description": "No IDS/IPS to detect lateral movement or data exfiltration",
                    "recommendation": "Deploy IDS at network boundaries and internal segments"
                }
            ],
            "attack_paths": [
                "Internet → Firewall (misconfigured) → Web Server → Database",
                "Internet → Web Server → Application Server → Internal Network",
                "Compromised Workstation → File Server → Domain Controller"
            ],
            "defense_improvements": [
                "Implement network segmentation (DMZ, Internal, Sensitive)",
                "Deploy WAF (Web Application Firewall)",
                "Enable MFA on all administrative access",
                "Implement network-based DLP",
                "Deploy IDS/IPS at critical points"
            ]
        }

    @staticmethod
    def demo_cryptanalysis(cipher_text):
        """Analyze weak cryptography"""
        # Detect common weak ciphers
        if cipher_text.startswith("ROT"):
            return {
                "cipher_type": "ROT13 (Caesar Cipher)",
                "severity": "CRITICAL",
                "analysis": "Only 25 possible shifts. Brute force in milliseconds.",
                "cracking_time": "< 1ms on modern hardware",
                "why_weak": "No key space - all shifts are equally likely. Simple frequency analysis breaks it.",
                "why_it_fails": "Uses substitution which can be reversed with:1) Brute force (25 attempts max)2) Frequency analysis (E is most common letter)",
                "secure_alternative": "AES-256 with unique random key for each message"
            }
        elif "XOR" in cipher_text.upper():
            return {
                "cipher_type": "XOR with Repeating Key",
                "severity": "CRITICAL",
                "analysis": "Repeating key pattern visible in ciphertext",
                "cracking_time": "Minutes to hours depending on key length",
                "why_weak": "Repeating key creates patterns in ciphertext. Frequency analysis breaks it.",
                "key_recovery": "Vigenere analysis can recover key if message is long enough",
                "secure_alternative": "Stream cipher with cryptographically secure PRNG or AES-GCM"
            }
        else:
            return {
                "cipher_type": "Unknown/Custom Cipher",
                "severity": "UNKNOWN",
                "analysis": "Custom ciphers almost always have design flaws",
                "recommendation": "Use proven, peer-reviewed algorithms (AES, ChaCha20, etc)",
                "common_flaws": [
                    "Predictable key derivation",
                    "Weak or no authentication (no HMAC/MAC)",
                    "No random IV/nonce",
                    "Poor entropy source",
                    "Susceptible to known attacks (differential, linear cryptanalysis)"
                ]
            }

    @staticmethod
    def demo_password_cracking(password):
        """Estimate password cracking time"""
        entropy = 0
        char_sets = 0

        if any(c.islower() for c in password):
            char_sets += 1
            entropy += 26
        if any(c.isupper() for c in password):
            char_sets += 1
            entropy += 26
        if any(c.isdigit() for c in password):
            char_sets += 1
            entropy += 10
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            char_sets += 1
            entropy += 32

        length = len(password)

        # GPU can try ~10 billion hashes/second for MD5
        gpu_speed = 10_000_000_000  # 10 billion/sec

        # Entropy = log2(charset^length)
        import math
        total_combinations = (entropy ** length)
        average_attempts = total_combinations / 2

        cracking_seconds = average_attempts / gpu_speed

        # Convert to readable time
        if cracking_seconds < 1:
            time_str = "< 1 second"
            severity = "CRITICAL"
        elif cracking_seconds < 60:
            time_str = f"{cracking_seconds:.1f} seconds"
            severity = "CRITICAL"
        elif cracking_seconds < 3600:
            time_str = f"{cracking_seconds/60:.1f} minutes"
            severity = "CRITICAL"
        elif cracking_seconds < 86400:
            time_str = f"{cracking_seconds/3600:.1f} hours"
            severity = "HIGH"
        elif cracking_seconds < 31536000:
            time_str = f"{cracking_seconds/86400:.1f} days"
            severity = "MEDIUM"
        elif cracking_seconds < 315360000:
            time_str = f"{cracking_seconds/31536000:.1f} years"
            severity = "MEDIUM"
        else:
            time_str = "Centuries"
            severity = "LOW"

        return {
            "password": "***" + password[-3:],  # Redact for security
            "length": length,
            "complexity": {
                "lowercase": any(c.islower() for c in password),
                "uppercase": any(c.isupper() for c in password),
                "numbers": any(c.isdigit() for c in password),
                "special": any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
            },
            "charset_size": entropy,
            "combinations": int(total_combinations),
            "cracking_time": time_str,
            "severity": severity,
            "feedback": (
                "🔴 CRITICAL: Cracks in seconds. Use a longer, random password." if cracking_seconds < 60 else
                "🔴 HIGH: Cracks in minutes to hours. Still too weak." if cracking_seconds < 86400 else
                "🟡 MEDIUM: Would take years to crack. Acceptable for low-security accounts." if cracking_seconds < 31536000 else
                "🟢 STRONG: Would take centuries to crack. Good password!"
            ),
            "recommendation": "Use 12+ characters with mixed case, numbers, and symbols. Or use a passphrase (horse battery staple correct) for better memorability."
        }

    @staticmethod
    def demo_owasp_broken_access():
        """Demonstrate Broken Access Control (OWASP #1)"""
        return {
            "vulnerability_name": "Broken Access Control",
            "owasp_rank": "A01:2021",
            "vulnerable_code": """
@app.route('/user/<user_id>/profile')
def view_profile(user_id):
    user = User.query.get(user_id)
    return render_template('profile.html', user=user)
            """,
            "exploit": {
                "description": "Attacker changes user_id parameter to access other users' data",
                "steps": [
                    "User 1 logs in, views profile: /user/1/profile ✓",
                    "User 1 changes URL to: /user/2/profile",
                    "Application returns User 2's private data (email, phone, SSN)",
                    "No check that user_id belongs to current user"
                ],
                "impact": "CRITICAL - Complete data breach"
            },
            "secure_code": """
@app.route('/user/<user_id>/profile')
def view_profile(user_id):
    current_user = session.get('user_id')
    if current_user != user_id:
        return "Unauthorized", 403  # Block access!
    user = User.query.get(user_id)
    return render_template('profile.html', user=user)
            """,
            "security_principle": "Always verify that the current user has permission to access the requested resource"
        }

    @staticmethod
    def demo_supply_chain_attack():
        """Show supply chain attack vector"""
        return {
            "scenario": "npm package attack",
            "attack_vectors": [
                {
                    "type": "Typosquatting",
                    "example": "axios vs axious",
                    "impact": "Developers install malicious package by mistake",
                    "time_to_compromise": "Minutes"
                },
                {
                    "type": "Dependency Confusion",
                    "example": "Attacker publishes 'react' v999.0.0 to npm",
                    "impact": "Package manager downloads fake version",
                    "time_to_compromise": "Instant"
                },
                {
                    "type": "Abandoned Package",
                    "example": "Maintainer stopped updates 3 years ago",
                    "impact": "Package contains unpatched 0-day vulnerabilities",
                    "time_to_compromise": "Discovery phase (weeks)"
                },
                {
                    "type": "Compromised Account",
                    "example": "Attacker gains maintainer's npm credentials",
                    "impact": "Malware injected into legitimate updates",
                    "time_to_compromise": "Account compromise (hours to days)"
                }
            ],
            "cascade_effect": "One compromised popular package → Used by 100,000+ projects → Affects millions of users",
            "defense_strategies": [
                "Use Software Bill of Materials (SBOM)",
                "Dependency scanning (Snyk, Dependabot)",
                "Hash verification (npm verify)",
                "License and vulnerability audits",
                "Minimize dependency count",
                "Use private registries for sensitive packages"
            ]
        }

    @staticmethod
    def demo_digital_signature():
        """Demonstrate digital signatures and tampering detection"""
        message = "Alice transfers $100 to Bob"
        # Simulate signing
        signature = hashlib.sha256(message.encode()).hexdigest()[:32]

        return {
            "original_message": message,
            "signature": signature,
            "verification": {
                "status": "VALID ✓",
                "reason": "Hash matches signed message"
            },
            "tampering_attempt": {
                "modified_message": "Alice transfers $1000 to Bob",
                "recomputed_hash": hashlib.sha256("Alice transfers $1000 to Bob".encode()).hexdigest()[:32],
                "status": "INVALID ✗",
                "reason": "Hashes don't match - tampering detected!",
                "security_lesson": "Even changing $100 to $1000 (one character) completely changes the hash"
            },
            "why_it_works": "Cryptographic hash functions are deterministic and extremely sensitive to input changes"
        }

    @staticmethod
    def demo_privilege_escalation(system_state):
        """Find privilege escalation paths"""
        paths = []

        if "unquoted service path" in system_state.lower():
            paths.append({
                "path_number": 1,
                "name": "DLL Hijacking via Unquoted Service Path",
                "steps": [
                    "Identify service with unquoted path: 'C:\\Program Files\\MyApp\\Service.exe'",
                    "Windows searches: C:\\Program.exe, C:\\Program Files\\MyApp.exe, C:\\Program Files\\MyApp\\Service.exe",
                    "Drop malicious MyApp.exe in C:\\Program Files\\",
                    "When service restarts, malicious DLL loaded",
                    "Attacker code runs as SYSTEM privilege"
                ],
                "time_required": "5-10 minutes",
                "difficulty": "MEDIUM"
            })

        if "admin creds" in system_state.lower():
            paths.append({
                "path_number": 1,
                "name": "Direct Credential Theft",
                "steps": [
                    "Find exposed admin credentials in files/registry",
                    "Use credentials to log in as admin",
                    "Full system access immediately"
                ],
                "time_required": "< 2 minutes",
                "difficulty": "EASY"
            })

        if "unchecked external call" in system_state.lower():
            paths.append({
                "path_number": len(paths) + 1,
                "name": "Exploit Vulnerable Code",
                "steps": [
                    "Identify vulnerable function that doesn't validate input",
                    "Craft payload (SQL injection, command injection, etc)",
                    "Execute with application privileges",
                    "Potential for privilege escalation if app runs as admin"
                ],
                "time_required": "15-30 minutes",
                "difficulty": "MEDIUM-HIGH"
            })

        if "old os" in system_state.lower() or "legacy" in system_state.lower():
            paths.append({
                "path_number": len(paths) + 1,
                "name": "Known OS Vulnerability Exploitation",
                "steps": [
                    "Identify OS version and patches",
                    "Find known privilege escalation CVE",
                    "Download public exploit",
                    "Execute to gain SYSTEM/root"
                ],
                "time_required": "10-20 minutes (if exploit available)",
                "difficulty": "EASY-MEDIUM"
            })

        return {
            "escalation_paths": paths if paths else [{
                "path_number": 1,
                "name": "No obvious vectors found in description",
                "note": "Provide system state details for analysis"
            }],
            "defense_recommendations": [
                "Apply all security patches",
                "Quote service paths in executables",
                "Run services with minimal privileges",
                "Enable Windows Defender / security monitoring",
                "Audit file permissions regularly",
                "Monitor process execution",
                "Disable legacy authentication protocols"
            ]
        }

    @staticmethod
    def demo_incident_timeline():
        """Reconstruct incident timeline"""
        return {
            "timeline": [
                {
                    "time": "2024-04-15 14:32:10",
                    "component": "Firewall",
                    "event": "Port scan from 203.0.113.5",
                    "severity": "LOW",
                    "analysis": "Reconnaissance - attacker mapping network"
                },
                {
                    "time": "2024-04-15 14:35:22",
                    "component": "Web App",
                    "event": "SQL syntax error in /api/users?id=1'",
                    "severity": "HIGH",
                    "analysis": "SQL injection attempt - testing vulnerability"
                },
                {
                    "time": "2024-04-15 14:40:15",
                    "component": "Auth",
                    "event": "Successful login from 203.0.113.5 (admin account)",
                    "severity": "CRITICAL",
                    "analysis": "Attacker obtained credentials via SQL injection"
                },
                {
                    "time": "2024-04-15 14:42:30",
                    "component": "Database",
                    "event": "Query: SELECT * FROM users (50,000 rows returned)",
                    "severity": "CRITICAL",
                    "analysis": "Complete data exfiltration - all user records stolen"
                },
                {
                    "time": "2024-04-15 14:43:45",
                    "component": "Filesystem",
                    "event": "Disk 100% full (logs filling up)",
                    "severity": "HIGH",
                    "analysis": "Attacker attempting to hide attack traces"
                },
                {
                    "time": "2024-04-15 14:45:00",
                    "component": "DNS",
                    "event": "Query for exfil.attacker.com",
                    "severity": "CRITICAL",
                    "analysis": "Data exfiltration to attacker infrastructure"
                }
            ],
            "summary": {
                "total_duration": "~13 minutes",
                "data_compromised": "50,000 user records (emails, passwords, personal info)",
                "root_cause": "SQL injection in /api/users endpoint",
                "investigation_gaps": [
                    "Missing: App logs showing injection payload",
                    "Missing: Outbound firewall logs (data exfil path)",
                    "Missing: Intrusion detection alerts",
                    "Missing: Web app WAF logs"
                ]
            },
            "immediate_actions": [
                "1. Reset all admin passwords",
                "2. Block IP 203.0.113.5 globally",
                "3. Isolate affected database",
                "4. Check for persistence (backdoors, cron jobs)",
                "5. Notify affected users",
                "6. Engage forensics team"
            ]
        }


# Routes
@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/api/demos/network', methods=['GET'])
def api_network_demo():
    return jsonify(SecurityDemos.demo_network_analysis())

@app.route('/api/demos/cryptanalysis', methods=['POST'])
def api_cryptanalysis():
    data = request.json
    cipher_text = data.get('cipher_text', '')
    return jsonify(SecurityDemos.demo_cryptanalysis(cipher_text))

@app.route('/api/demos/password-cracking', methods=['POST'])
def api_password_cracking():
    data = request.json
    password = data.get('password', '')
    if not password:
        return jsonify({"error": "Password required"}), 400
    return jsonify(SecurityDemos.demo_password_cracking(password))

@app.route('/api/demos/owasp', methods=['GET'])
def api_owasp():
    return jsonify(SecurityDemos.demo_owasp_broken_access())

@app.route('/api/demos/supply-chain', methods=['GET'])
def api_supply_chain():
    return jsonify(SecurityDemos.demo_supply_chain_attack())

@app.route('/api/demos/digital-signature', methods=['GET'])
def api_digital_signature():
    return jsonify(SecurityDemos.demo_digital_signature())

@app.route('/api/demos/privilege-escalation', methods=['POST'])
def api_privilege_escalation():
    data = request.json
    system_state = data.get('system_state', '')
    return jsonify(SecurityDemos.demo_privilege_escalation(system_state))

@app.route('/api/demos/incident-timeline', methods=['GET'])
def api_incident_timeline():
    return jsonify(SecurityDemos.demo_incident_timeline())

@app.route('/api/status', methods=['GET'])
def api_status():
    return jsonify({
        "status": "running",
        "dashboard": "AI-Powered Security Ideas Interactive Demo",
        "ideas_available": 25,
        "demos_available": 8,
        "last_updated": datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 AI-Powered Security Ideas Dashboard")
    print("="*60)
    print("\n✨ Dashboard running at http://localhost:5002")
    print("📚 View all 25 creative security ideas")
    print("⚡ Interactive demos for network analysis, cryptography, and more")
    print("\n" + "="*60 + "\n")

    app.run(
        host='0.0.0.0',
        port=5002,
        debug=True,
        use_reloader=True
    )
