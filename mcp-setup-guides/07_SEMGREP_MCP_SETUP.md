# Semgrep MCP — Code Security Scanning in Cursor

> **No API Key Required** | 1000+ rules | Multi-language | Fast static analysis

---

## What It Does

Semgrep is a **fast, language-agnostic static analysis tool** that finds bugs, security issues, and code quality problems. Semgrep MCP lets Claude scan your codebase for vulnerabilities across Python, JavaScript, Go, Java, C#, and more.

**Strengths:**
- 1000+ open-source rules
- Detects OWASP Top 10 issues
- Fast (sub-second for medium codebases)
- Works with multiple languages simultaneously
- Easy custom rule creation

**Use Cases:**
- Secure code review before merge
- Finding injection vulnerabilities (SQL, LDAP, command)
- Detecting hardcoded secrets
- Enforcing secure coding patterns
- API security analysis

---

## Step 1: Install Semgrep

### macOS
```bash
brew install semgrep
semgrep --version
```

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install python3-pip
pip install semgrep
semgrep --version
```

### All Platforms (Docker)
```bash
docker pull returntocorp/semgrep:latest
```

---

## Step 2: Install Semgrep MCP Server

```bash
git clone https://github.com/addcontent/semgrep-mcp.git
cd semgrep-mcp

pip install -r requirements.txt
```

---

## Step 3: Configure in Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "semgrep": {
      "command": "python",
      "args": ["-m", "semgrep_mcp.server"],
      "env": {
        "PATH": "/usr/local/bin:$PATH"
      }
    }
  }
}
```

**Docker option:**
```json
{
  "mcpServers": {
    "semgrep": {
      "command": "docker",
      "args": ["run", "-i", "--rm",
               "-v", "${HOME}:/mnt/host",
               "returntocorp/semgrep:latest"]
    }
  }
}
```

---

## Example Cursor Prompts

### 1. **Security Code Review**
```
Scan /path/to/project for security issues:
- SQL injection vulnerabilities
- Command injection patterns
- Hardcoded credentials
- Insecure cryptography
- Authentication bypass

Use the OWASP rule set.
```

### 2. **Find Specific Vulnerability**
```
Search this Python codebase for:
- Unsafe pickle() usage
- Missing input validation
- Use of eval() on user input
- Unescaped template variables

Show me all matches with code context.
```

### 3. **Secret Detection**
```
Scan /src for hardcoded secrets:
- API keys
- AWS credentials
- Private keys
- Database passwords

Flag all matches and suggest remediation.
```

### 4. **Language-Specific Scan**
```
Analyze this Go microservice for:
- SQL injection in database queries
- Missing error handling
- Insecure random number generation
- CORS misconfiguration

Use Go-specific rules.
```

### 5. **Custom Pattern Search**
```
Create a Semgrep rule to detect this pattern:
- Any call to os.system() with user input
- Any SQL string concatenation (not parameterized)
- Any use of MD5 for security purposes

Write the rule and run it against sample files.
```

---

## Output Example

### Input
```
Scan this Python file for OWASP Top 10:
def login(username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    result = db.execute(query)
    if result and bcrypt.check(password, result['hash']):
        return generate_jwt(username)
```

### Output
```
[Semgrep Analysis Results]

Target: app.py
Rules: 1000+ (OWASP focus)
Scan Time: 0.12s

CRITICAL (1 finding):

🔴 SQL Injection (sql-injection-direct-query)
   Location: Line 2
   Rule ID: python.lang.security.database.sql-injection-string-concat
   Severity: CRITICAL
   CWE: CWE-89
   
   Vulnerable Code:
   query = "SELECT * FROM users WHERE username = '" + username + "'"
   
   Issue: String concatenation in SQL query allows injection
   
   Attack Vector:
   username = "admin' OR '1'='1"
   → query = "SELECT * FROM users WHERE username = 'admin' OR '1'='1'"
   → Bypasses authentication
   
   Fix (Parameterized Query):
   query = "SELECT * FROM users WHERE username = ?"
   result = db.execute(query, [username])

HIGH (2 findings):

⚠️ Weak Cryptography (md5-usage)
   Location: Line 5 (if found)
   Issue: MD5 should not be used for security
   Recommendation: Use bcrypt (already used here ✓)
   
⚠️ Missing Input Validation
   Location: Line 2
   Issue: username not validated before use
   Fix: Whitelist allowed characters, length limit

OWASP TOP 10 COVERAGE:
✓ A01:2021 – Broken Access Control
✓ A02:2021 – Cryptographic Failures
🔴 A03:2021 – Injection (SQL Injection found)
✓ A04:2021 – Insecure Design
✓ A05:2021 – Security Misconfiguration
✓ A06:2021 – Vulnerable Components
✓ A07:2021 – Authentication Failures
✓ A08:2021 – Data Integrity Failures
✓ A09:2021 – Logging Failures
✓ A10:2021 – SSRF

SUMMARY:
- 1 Critical, 2 High, 0 Medium
- Recommended action: FIX IMMEDIATELY before deployment
```

---

## Rule Categories Available

**Web Application Security**
- SQL injection (all variants)
- Cross-site scripting (XSS)
- Command injection
- LDAP injection
- XML injection

**Authentication & Cryptography**
- Hardcoded credentials
- Weak password hashing (MD5, SHA1)
- Insecure random generation
- Missing CSRF protection
- JWT issues

**API Security**
- Broken object level authorization
- Mass assignment vulnerabilities
- API key exposure
- Missing rate limiting
- Insecure deserialization

**Code Quality**
- Null pointer dereferences
- Resource leaks
- Dead code
- Exception handling
- Type safety

**Language-Specific**
- Python: pickle, eval, subprocess
- JavaScript: dangerous DOM operations, regex DoS
- Go: unchecked errors, race conditions
- Java: XXE, insecure XML parsing

---

## Creating Custom Semgrep Rules

```yaml
rules:
  - id: custom-sql-injection
    pattern-either:
      - pattern: $DB.execute($Q + $USER_INPUT)
      - pattern: f"SELECT ... {$USER_INPUT}"
    message: SQL injection - use parameterized queries
    languages: [python]
    severity: CRITICAL
    
  - id: hardcoded-api-key
    pattern: |
      api_key = "sk-..."
    message: Hardcoded API key detected
    languages: [python, javascript]
    severity: HIGH
    
  - id: eval-usage
    pattern: eval(...)
    message: eval() is dangerous - use safer alternatives
    languages: [python]
    severity: HIGH
```

---

## Troubleshooting

### "semgrep: command not found"
```bash
brew install semgrep
# or
pip install semgrep
```

### "No rules found"
```bash
# Semgrep rules auto-update from Registry
semgrep --update

# Or run with specific rule set
semgrep --config=p/owasp-top-ten /path/to/code
```

### "Module not found: semgrep_mcp"
```bash
cd ~/semgrep-mcp
pip install -e .
```

### "Permission denied" scanning certain directories
```bash
# Ensure proper permissions
chmod -R 755 /path/to/scan
```

---

## Semgrep Rules by Profile

```bash
# OWASP Top 10
semgrep --config=p/owasp-top-ten /src

# CWE Top 25 (most dangerous weaknesses)
semgrep --config=p/cwe-top-25 /src

# MISRA (embedded C safety)
semgrep --config=p/misra-c /src

# PCI DSS compliance
semgrep --config=p/pci-dss /src

# HIPAA (healthcare data protection)
semgrep --config=p/hipaa /src

# Custom rules
semgrep --config=/path/to/rules.yaml /src
```

---

## CI/CD Integration

```bash
# GitHub Actions example
.github/workflows/security.yml:

name: Semgrep Security Scan
on: [push, pull_request]

jobs:
  semgrep:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Run Semgrep
        run: |
          pip install semgrep
          semgrep --config=p/owasp-top-ten \
                  --json \
                  --output=results.json \
                  .
      
      - name: Check for critical issues
        run: |
          critical=$(jq '.results[] | select(.severity=="CRITICAL")' results.json | wc -l)
          if [ "$critical" -gt 0 ]; then
            echo "❌ Critical security issues found"
            exit 1
          fi
      
      - name: Comment on PR
        if: github.event_name == 'pull_request'
        run: |
          semgrep --config=p/owasp-top-ten \
                  --sarif \
                  . > sarif.json
          # Upload to GitHub Security tab
```

---

## Performance Optimization

```bash
# Scan specific file types
semgrep --include="*.py" --include="*.js" /src

# Skip large directories
semgrep --exclude="node_modules" --exclude="venv" /src

# Parallel scanning
semgrep --jobs=8 /src

# Timeout for complex rules
semgrep --timeout=30 /src
```

---

## Real-World Example: Vulnerable Flask App

```python
# VULNERABLE
from flask import Flask, request
app = Flask(__name__)

@app.route('/search')
def search():
    query = request.args.get('q')
    # SQL Injection vulnerable
    results = db.execute("SELECT * FROM products WHERE name LIKE '%" + query + "%'")
    return str(results)

@app.route('/execute')
def execute():
    # Command injection vulnerable
    cmd = request.args.get('cmd')
    os.system(cmd)
    return "Done"

@app.route('/login', methods=['POST'])
def login():
    # Hardcoded password in code
    if request.form['pass'] == "admin123":
        return "Login successful"
```

**Semgrep would find:**
- SQL Injection on line 7
- Command Injection on line 13
- Hardcoded credential on line 18

---

## Next: Try It Now

```bash
# Create a vulnerable test file
cat > /tmp/vulnerable.py << 'EOF'
from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/cmd')
def cmd():
    command = request.args.get('cmd')
    os.system(command)  # VULNERABLE: Command injection
    return "Done"

@app.route('/search')
def search():
    query = request.args.get('q')
    # VULNERABLE: SQL injection
    sql = "SELECT * FROM users WHERE id = " + query
    db.execute(sql)
    return "Search complete"
EOF

# Scan with Semgrep
semgrep --config=p/owasp-top-ten /tmp/vulnerable.py

# In Cursor:
# "Scan /tmp/vulnerable.py and identify all security issues"
```
