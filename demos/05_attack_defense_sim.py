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
