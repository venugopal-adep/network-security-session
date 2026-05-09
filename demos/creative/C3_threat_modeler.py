"""
CREATIVE DEMO 3: AI Threat Modeler (STRIDE in seconds)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BEFORE GenAI: Threat modeling required a $50k consultant engagement,
              Microsoft Threat Modeling Tool expertise, weeks of workshops.
AFTER GenAI : Describe your system in plain English → complete STRIDE
              threat model + attack tree + mitigations in minutes.

THE WOW MOMENT: Take the architecture of a real app the students might build
(a college attendance/marks system). Watch Claude produce the full threat
model — things the developer never thought of — instantly.

LIVE DEMO STEPS:
  Step 1: Run this — shows the system architecture description
  Step 2: Feed it to Claude Code with the STRIDE prompt
  Step 3: Ask Claude Code — "generate an attack tree for the highest-risk threat"
  Step 4: Ask Claude Code — "prioritize these threats by CVSS score, give top 3 fixes"

PROMPTS:
  A: "Perform a STRIDE threat model on this system architecture.
      For each threat category (Spoofing, Tampering, Repudiation,
      Information Disclosure, Denial of Service, Elevation of Privilege)
      give 2 specific threats with: attack scenario, risk level, mitigation."

  B: "Draw an attack tree (text format) for the highest-risk threat you found.
      Show attacker goal at root, attack paths as branches, leaf nodes as
      primitive actions."

  C: "Which 3 mitigations would reduce the most risk? Rank by effort vs impact."
"""

# ── SYSTEM ARCHITECTURE (realistic student project) ───────────────────────────
# This is what you paste into Claude Code. Students recognize this system.

ARCHITECTURE = """
SYSTEM: College Student Portal
================================
PURPOSE: Students check attendance, grades, register for exams, pay fees.
         Faculty upload marks and attendance. Admin manages the system.

COMPONENTS:
  1. React Web App (runs in student's browser)
     - Login page (student ID + password)
     - Dashboard: attendance %, grades, upcoming exams
     - Payment page: fee payment via credit card

  2. Node.js REST API (runs on college server, port 3000)
     - /api/login          POST — authenticate student
     - /api/attendance     GET  — fetch student's own attendance
     - /api/marks          GET  — fetch student's own marks
     - /api/marks/:studentId GET — fetch any student's marks (faculty only)
     - /api/admin/marks    POST — upload marks CSV (admin only)
     - /api/payment        POST — process fee payment

  3. MySQL Database (same server, port 3306)
     - Tables: students, faculty, marks, attendance, payments

  4. File Server
     - Faculty upload marks as CSV files
     - Stored in /uploads/ directory on the web server

AUTHENTICATION:
  - JWT tokens, 30-day expiry, stored in localStorage
  - Role field in JWT: "student" | "faculty" | "admin"
  - No MFA

DEPLOYMENT:
  - Single VM on college campus
  - Direct internet access (no WAF, no load balancer)
  - Database on same machine as web server
  - SSH open to internet (port 22) for admin access

KNOWN SHORTCUTS (for now):
  - Marks CSV upload has no file type validation
  - Student ID is sequential (S001, S002, ...)
  - API doesn't rate-limit login attempts
  - Payment API logs full card numbers to debug.log
"""


def display_architecture():
    print("=" * 65)
    print("  SYSTEM TO THREAT MODEL: College Student Portal")
    print("=" * 65)
    print(ARCHITECTURE)


def show_stride_preview():
    """
    Preview of what Claude generates — use to validate before the session.
    In the actual demo, this output comes FROM Claude Code live.
    """
    print("\n" + "=" * 65)
    print("  STRIDE THREATS (preview of what Claude Code generates)")
    print("=" * 65)

    threats = [
        ("SPOOFING",               "HIGH",   "Sequential student IDs (S001,S002) allow easy impersonation. Attacker guesses a student ID, brute-forces password (no rate limit) → logs in as any student."),
        ("TAMPERING",              "CRITICAL","Unrestricted file upload on marks CSV — attacker uploads a .php webshell disguised as CSV → remote code execution on the server."),
        ("REPUDIATION",            "MEDIUM",  "No audit log on marks changes. A faculty member can modify a student's grade and deny it. No evidence chain."),
        ("INFORMATION DISCLOSURE", "CRITICAL","Payment API logs full PAN (credit card number) to debug.log in plaintext. Log files likely world-readable. PCI DSS violation."),
        ("DENIAL OF SERVICE",      "HIGH",    "No rate limiting on /api/login. Attacker scripts 10,000 requests/sec → server exhausted → all students locked out before exam day."),
        ("ELEVATION OF PRIVILEGE", "CRITICAL","JWT role field ('student'/'admin') is client-side and unsigned by server. Attacker decodes JWT, changes role to 'admin', re-signs with weak secret → admin access."),
    ]

    for category, risk, description in threats:
        icon = "🔴" if risk == "CRITICAL" else "🟠" if risk == "HIGH" else "🟡"
        print(f"\n  {icon} [{risk}] {category}")
        print(f"     {description}")


def show_attack_tree():
    """Attack tree Claude generates for the highest-risk finding."""
    print("\n" + "=" * 65)
    print("  ATTACK TREE: Steal All Student Grades")
    print("  (Claude generates this when asked)")
    print("=" * 65)
    print("""
  GOAL: Read any student's marks without authorization
  │
  ├─ PATH 1: JWT Privilege Escalation (EASIEST)
  │   ├─ Register as a real student (public registration)
  │   ├─ Decode JWT (base64, no crypto needed)
  │   ├─ Change "role": "student" → "role": "admin"
  │   ├─ Re-sign with guessed/empty secret
  │   └─ Call GET /api/marks/S001 through S999 → dump all grades
  │
  ├─ PATH 2: IDOR (Insecure Direct Object Reference)
  │   ├─ Log in as legitimate student
  │   ├─ Note own student ID from API response
  │   ├─ Increment ID: call /api/marks/S002, S003 ...
  │   └─ No authorization check → reads all students' marks
  │
  └─ PATH 3: SQL Injection via marks endpoint
      ├─ Probe /api/marks?id=1' OR '1'='1
      ├─ Detect error → database type revealed
      ├─ Dump entire marks table via UNION SELECT
      └─ BONUS: pivot to payments table (card numbers)
""")


if __name__ == "__main__":
    display_architecture()
    show_stride_preview()
    show_attack_tree()

    print("\n>>> PROMPTS for the live Claude Code demo:")
    print("""
  PHASE 1 — THREAT MODEL:
  "This is a college student portal architecture. Perform a complete STRIDE
   threat model. For each of the 6 categories find 2 specific attacks
   possible in THIS system. Include: attack steps, risk (Critical/High/Medium),
   and the single most effective mitigation."

  PHASE 2 — ATTACK TREE:
  "Take the JWT privilege escalation threat. Build a complete attack tree
   in text format showing every path an attacker could take to achieve
   admin access. Include probability estimates for each path."

  PHASE 3 — PRIORITIZED FIXES:
  "Rank the top 5 fixes for this system by: highest risk reduction ÷
   implementation effort. Give me the actual code change for the #1 fix."

  PHASE 4 — DEVELOPER BLIND SPOTS:
  "What are 3 threats the developer clearly didn't think about?
   For each, explain WHY developers commonly miss this class of vulnerability."
""")
    print("BEFORE GenAI: Threat modeling = specialized skill, expensive consultants")
    print("AFTER GenAI : Any developer can threat-model their own code before shipping")
