# Nuclei MCP — Vulnerability Scanning in Cursor

> **No API Key Required** | 4000+ vulnerability templates | Concurrent scanning | YAML-based

---

## What It Does

Nuclei is a **template-based vulnerability scanner** maintained by ProjectDiscovery. It runs automated security tests against web applications, APIs, and infrastructure.

**Strengths:**
- 4,000+ maintained vulnerability templates
- Concurrent scanning (fast)
- Structured JSON output
- Template-driven (easy to customize)

---

## Step 1: Install Nuclei

### macOS
```bash
brew install nuclei
nuclei -version
```

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install nuclei
```

### Docker
```bash
docker pull projectdiscovery/nuclei:latest
```

---

## Step 2: Install Nuclei MCP Server

```bash
git clone https://github.com/addcontent/nuclei-mcp.git
cd nuclei-mcp

pip install -r requirements.txt
```

---

## Step 3: Configure in Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "nuclei": {
      "command": "python",
      "args": ["-m", "nuclei_mcp.server"],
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
    "nuclei": {
      "command": "docker",
      "args": ["run", "-i", "--rm",
               "-v", "${HOME}/.nuclei:/root/.nuclei",
               "projectdiscovery/nuclei:latest"]
    }
  }
}
```

---

## Example Cursor Prompts

### 1. **Scan for Web Vulnerabilities**
```
Scan https://example.com for:
- SQL injection
- XSS vulnerabilities
- Insecure headers
- Missing security headers (CSP, HSTS, X-Frame-Options)
- Default credentials

Use Nuclei templates and show all findings with severity
```

### 2. **Test a Specific Vulnerability Class**
```
Scan https://target.com:8080 for CVE-2021-44228 (Log4Shell)
and CVE-2017-5638 (Apache Struts)

Use the corresponding Nuclei templates
```

### 3. **CI/CD Integration Test**
```
Scan my staging environment http://staging.internal:3000
Run all Nuclei templates
Output in JSON format for CI/CD parsing
```

### 4. **Compliance Checking**
```
Scan https://api.myapp.com and check for:
- OWASP Top 10 vulnerabilities
- PCI DSS compliance issues
- GDPR-related security gaps
```

### 5. **API Security Test**
```
Test this REST API endpoint:
POST https://api.example.com/v1/users

Check for:
- Broken authentication
- CORS misconfigurations
- Rate limiting bypasses
- Input validation flaws
```

---

## Output Example

### Input
```
Scan http://localhost:3000 for common web vulnerabilities
```

### Output
```
[Nuclei Scan Results]

Target: http://localhost:3000

CRITICAL (2 findings):
❌ SQL Injection detected in /search?q parameter
   Template: http/sqli/basic-sql-injection
   Severity: Critical (CVSS 9.8)
   Request: GET /search?q=1' OR '1'='1
   Response shows database error revealing table names
   
❌ Cross-Site Scripting (XSS) in comment field
   Template: http/xss/dom-xss
   Severity: Critical (CVSS 8.2)
   Payload: <img src=x onerror=alert(1)>
   Reflected in response without escaping

HIGH (3 findings):
⚠️ Missing Content-Security-Policy header
   Can allow XSS attacks
   Recommendation: Add CSP header
   
⚠️ Insecure cookie flags
   Session cookies missing HttpOnly flag
   
⚠️ Server reveals software version
   Server: Apache/2.4.41 in headers
   Risk: Known vulnerabilities for this version

MEDIUM (1 finding):
△ Missing HSTS header
  Enable strict transport security

Summary:
- 2 Critical, 3 High, 1 Medium, 0 Low
- Time: 12.3 seconds
- Templates run: 2,847
```

---

## Template Categories Available

```
Nuclei comes with templates for:
- Web Vulnerabilities (SQLi, XSS, RFI, LFI, SSRF)
- Authentication bypass
- APIs (REST, GraphQL, gRPC)
- Cloud (AWS, Azure, GCP misconfiguration)
- Containerization (Docker, Kubernetes)
- Network protocols
- DNS
- SMTP, FTP, SSH
- Databases
- CMSs (WordPress, Drupal, Joomla)
- IoT devices
```

---

## Troubleshooting

### "nuclei: command not found"
```bash
brew install nuclei
# or
go install -v github.com/projectdiscovery/nuclei/v2/cmd/nuclei@latest
```

### "No templates found"
```bash
# Download nuclei templates
nuclei -update-templates

# Verify
nuclei -list
```

### "Connection refused"
Make sure target is running:
```bash
curl http://localhost:3000
# If not running, start it first
```

---

## Creating Custom Templates

You can create custom Nuclei templates in YAML:

```yaml
id: custom-xss-test
info:
  name: Custom XSS Detection
  severity: high
  author: security-team

requests:
  - method: GET
    path:
      - "{{BaseURL}}/search?q=<svg/onload=alert(1)>"
    matchers:
      - type: word
        words:
          - "<svg/onload=alert(1)>"
```

---

## Integration with CI/CD

```bash
# Scan and fail CI/CD if critical issues found
nuclei -u https://staging.myapp.com \
  -s critical \
  -j output.json && exit 0 || exit 1
```

Then in `.github/workflows/security.yml`:
```yaml
- name: Run Nuclei scan
  run: nuclei -u ${{ env.STAGING_URL }} -s critical -j findings.json
  
- name: Check for critical findings
  if: hashFiles('findings.json') != ''
  run: exit 1
```

---

## Next: Try It Now

```bash
# Download vulnerable demo target
git clone https://github.com/juice-shop/juice-shop.git
cd juice-shop
npm install && npm start

# In Cursor:
# "Scan http://localhost:3000 for OWASP Top 10 vulnerabilities"
```
