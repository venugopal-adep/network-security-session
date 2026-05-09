# MCP Setup Guides for Network Security — Complete Index

This directory contains **7 ready-to-deploy MCP (Model Context Protocol) servers** for security analysis in Cursor. All guides include:
- ✅ Installation instructions (macOS, Ubuntu, Docker)
- ✅ Copy-paste `~/.cursor/mcp.json` configurations
- ✅ 5+ example Cursor prompts for each tool
- ✅ Real output examples showing what Claude produces
- ✅ Troubleshooting sections

**No API keys required** — all tools are open-source and run locally.

---

## Quick Start

1. Choose a guide below based on your task
2. Run the installation commands
3. Copy the MCP configuration into `~/.cursor/mcp.json`
4. Restart Cursor
5. Use the example prompts in the guide

---

## 7 Tools at a Glance

| # | Tool | Use Case | Category | Setup Time |
|---|------|----------|----------|------------|
| 1 | **Ghidra** | Binary analysis, reverse engineering, malware analysis | Reverse Engineering | 5 min |
| 2 | **Radare2** | Fast binary triage, exploit development | Reverse Engineering | 3 min |
| 3 | **Nuclei** | Web vulnerability scanning, 4000+ templates | Vulnerability Scanning | 4 min |
| 4 | **Pentest** | Full penetration testing (Nmap, Gobuster, Nikto, Hashcat) | Penetration Testing | 5 min |
| 5 | **YARA** | Malware pattern detection, signature matching | Malware Analysis | 4 min |
| 6 | **Slither** | Smart contract security (Solidity), DeFi audits | Blockchain Security | 4 min |
| 7 | **Semgrep** | Code security (1000+ rules), OWASP scanning | Code Security (SAST) | 3 min |

---

## By Security Task

### **🔍 Network Reconnaissance & OSINT**
→ **[04_PENTEST_MCP_SETUP.md](04_PENTEST_MCP_SETUP.md)**
- Scan networks with Nmap
- Enumerate services and versions
- Detect open ports and vulnerabilities
- Suitable for: Authorized pentests, network audits

### **🔧 Reverse Engineering & Malware Analysis**
→ **[01_GHIDRA_MCP_SETUP.md](01_GHIDRA_MCP_SETUP.md)** (comprehensive) or **[02_RADARE2_MCP_SETUP.md](02_RADARE2_MCP_SETUP.md)** (fast)
- Decompile binaries to C-like code
- Analyze compiled executables
- Find vulnerability patterns in assembly
- Suitable for: Malware triage, binary audits, exploit development

### **⚡ Quick Binary Analysis**
→ **[02_RADARE2_MCP_SETUP.md](02_RADARE2_MCP_SETUP.md)**
- Fast binary inspection (10x faster than Ghidra)
- Function discovery and call graphs
- String and API extraction
- Suitable for: Quick triage, first-look analysis

### **🕸️ Web Application & API Testing**
→ **[03_NUCLEI_MCP_SETUP.md](03_NUCLEI_MCP_SETUP.md)**
- Scan for OWASP Top 10 vulnerabilities
- Test APIs and web servers
- 4,000+ vulnerability templates
- Check for missing security headers, SQL injection, XSS
- Suitable for: Web security assessments, CI/CD integration

### **🦠 Malware Detection**
→ **[05_YARA_MCP_SETUP.md](05_YARA_MCP_SETUP.md)**
- Detect known malware signatures
- Pattern matching on binary and text files
- Identify obfuscated code patterns
- Match against community malware databases
- Suitable for: Incident response, file triage, threat hunting

### **⛓️ Smart Contract Security (DeFi)**
→ **[06_SLITHER_MCP_SETUP.md](06_SLITHER_MCP_SETUP.md)**
- Audit Solidity contracts for vulnerabilities
- Detect reentrancy, integer overflow, access control issues
- 50+ DeFi-specific checks
- Suitable for: Smart contract code review, DeFi protocol audits

### **📝 Source Code Security Scanning**
→ **[07_SEMGREP_MCP_SETUP.md](07_SEMGREP_MCP_SETUP.md)**
- Scan multi-language codebases (Python, JS, Go, Java, C#)
- Find injection vulnerabilities, hardcoded secrets
- Enforce OWASP Top 10 and CWE standards
- 1000+ security rules
- Suitable for: Pre-commit security review, CI/CD scanning, compliance

---

## By Security Role

### **Red Team / Penetration Tester**
1. **[04_PENTEST_MCP_SETUP.md](04_PENTEST_MCP_SETUP.md)** — Network scanning and enumeration
2. **[03_NUCLEI_MCP_SETUP.md](03_NUCLEI_MCP_SETUP.md)** — Web vulnerability testing
3. **[01_GHIDRA_MCP_SETUP.md](01_GHIDRA_MCP_SETUP.md)** — Binary analysis for exploit dev

### **Blue Team / Incident Response**
1. **[05_YARA_MCP_SETUP.md](05_YARA_MCP_SETUP.md)** — Malware identification
2. **[01_GHIDRA_MCP_SETUP.md](01_GHIDRA_MCP_SETUP.md)** — Malware analysis
3. **[04_PENTEST_MCP_SETUP.md](04_PENTEST_MCP_SETUP.md)** — Network artifact analysis

### **Application Security Engineer**
1. **[07_SEMGREP_MCP_SETUP.md](07_SEMGREP_MCP_SETUP.md)** — Code review scanning
2. **[03_NUCLEI_MCP_SETUP.md](03_NUCLEI_MCP_SETUP.md)** — Web API testing
3. **[06_SLITHER_MCP_SETUP.md](06_SLITHER_MCP_SETUP.md)** — Smart contract audit (if DeFi)

### **Security Researcher / Malware Analyst**
1. **[01_GHIDRA_MCP_SETUP.md](01_GHIDRA_MCP_SETUP.md)** or **[02_RADARE2_MCP_SETUP.md](02_RADARE2_MCP_SETUP.md)** — Binary analysis
2. **[05_YARA_MCP_SETUP.md](05_YARA_MCP_SETUP.md)** — Pattern matching
3. **[04_PENTEST_MCP_SETUP.md](04_PENTEST_MCP_SETUP.md)** — Network analysis

### **DevSecOps / CISO**
1. **[07_SEMGREP_MCP_SETUP.md](07_SEMGREP_MCP_SETUP.md)** — Automated code scanning
2. **[03_NUCLEI_MCP_SETUP.md](03_NUCLEI_MCP_SETUP.md)** — Infrastructure testing
3. **[06_SLITHER_MCP_SETUP.md](06_SLITHER_MCP_SETUP.md)** — Contract audit (if blockchain)

### **DeFi Protocol Developer**
1. **[06_SLITHER_MCP_SETUP.md](06_SLITHER_MCP_SETUP.md)** — Smart contract security
2. **[07_SEMGREP_MCP_SETUP.md](07_SEMGREP_MCP_SETUP.md)** — Backend code review
3. **[03_NUCLEI_MCP_SETUP.md](03_NUCLEI_MCP_SETUP.md)** — API security

---

## Installation Summary

All 7 tools can be installed in **under 30 minutes**:

```bash
# macOS
brew install ghidra radare2 nuclei nmap gobuster nikto john hashcat yara python@3.10 semgrep

# Ubuntu/Debian
sudo apt install ghidra radare2 nuclei nmap gobuster nikto john hashcat yara python3-pip
pip install slither-analyzer semgrep

# Clone MCP servers
for tool in ghidra-mcp radare2-mcp nuclei-mcp pentest-mcp yara-mcp slither-mcp semgrep-mcp; do
  git clone https://github.com/*/$tool.git ~/$tool
  cd ~/$tool && pip install -r requirements.txt
done
```

Then add all 7 to `~/.cursor/mcp.json` (see each guide for specific config blocks).

---

## Configuration Template

Copy this template to `~/.cursor/mcp.json` and add each MCP you install:

```json
{
  "mcpServers": {
    "ghidra": {
      "command": "python",
      "args": ["-m", "ghidra_mcp.server"],
      "env": { "GHIDRA_HOME": "/path/to/ghidra", "JAVA_HOME": "/path/to/java" }
    },
    "radare2": {
      "command": "python",
      "args": ["-m", "radare2_mcp.server"],
      "env": { "PATH": "/usr/local/bin:$PATH" }
    },
    "nuclei": {
      "command": "python",
      "args": ["-m", "nuclei_mcp.server"],
      "env": { "PATH": "/usr/local/bin:$PATH" }
    },
    "pentest": {
      "command": "python",
      "args": ["-m", "pentest_mcp.server"],
      "env": { "WORDLIST_PATH": "${HOME}/SecLists" }
    },
    "yara": {
      "command": "python",
      "args": ["-m", "yara_mcp.server"],
      "env": { "YARA_RULES_PATH": "${HOME}/yara-rules" }
    },
    "slither": {
      "command": "python",
      "args": ["-m", "slither_mcp.server"],
      "env": { "PATH": "/usr/local/bin:$PATH" }
    },
    "semgrep": {
      "command": "python",
      "args": ["-m", "semgrep_mcp.server"],
      "env": { "PATH": "/usr/local/bin:$PATH" }
    }
  }
}
```

---

## Using with Cursor

### After Configuration

1. **Restart Cursor** to load updated MCP configuration
2. **Open any prompt** and reference a tool:

```
Use Ghidra to analyze /path/to/binary.elf and explain the main function
```

3. **Claude will automatically**:
   - Connect to the MCP server
   - Run the analysis
   - Return structured results
   - Explain findings in plain language

### Example Prompts by Tool

**Ghidra:**
```
Decompile /tmp/binary.exe and identify any network communication code
```

**Radare2:**
```
Quickly analyze /tmp/malware.bin - what functions does it call?
```

**Nuclei:**
```
Scan https://example.com for OWASP Top 10 vulnerabilities
```

**Pentest:**
```
Run a network reconnaissance scan on 192.168.1.0/24 (my internal network)
```

**YARA:**
```
Scan /tmp/samples/ with malware rules - what families are detected?
```

**Slither:**
```
Audit this Solidity contract for reentrancy vulnerabilities:
[paste contract code]
```

**Semgrep:**
```
Scan /my/source/code for hardcoded credentials and SQL injection
```

---

## Troubleshooting Across All Tools

### MCP Server Not Found
```bash
# Check installation
cd ~/[tool]-mcp
pip list | grep [tool]

# Reinstall if needed
pip install -e .
```

### Tool Command Not Found
```bash
# Reinstall via package manager
brew install [tool]        # macOS
sudo apt install [tool]    # Ubuntu
pip install [tool]         # Python packages
```

### Permission Issues
```bash
chmod +x ~/[tool]-mcp/[tool]_mcp/server.py
sudo chown -R $(whoami) ~/.cursor/
```

### Check MCP Configuration
```bash
# Validate JSON syntax
cat ~/.cursor/mcp.json | python -m json.tool

# Restart Cursor to load changes
```

---

## Common Workflows

### Incident Response
1. **Identify malware**: YARA (5 min)
2. **Analyze binary**: Radare2 (10 min)
3. **Deep dive**: Ghidra (if needed, 30 min)
4. **Report**: Write-up with findings

### Web Application Assessment
1. **Scan for vulns**: Nuclei (5 min)
2. **Review code**: Semgrep (5 min)
3. **Manual testing**: Pentest tools (30+ min)
4. **Report**: Compile findings

### Smart Contract Audit
1. **Automated check**: Slither (2 min)
2. **Manual review**: Read contract (20+ min)
3. **Security testing**: Nuclei for API surface (10 min)
4. **Report**: Risk assessment

### Codebase Security Scan
1. **Automated scan**: Semgrep (2 min)
2. **Review findings**: Filter and triage (10 min)
3. **Fix & re-scan**: Verify remediation
4. **CI/CD integration**: Automate future scans

---

## Performance Characteristics

| Tool | Scan Size | Time | Memory |
|------|-----------|------|--------|
| Nuclei | API endpoint | 5 sec | <100MB |
| Semgrep | 10k LOC project | 2 sec | <150MB |
| YARA | 1000 files | <5 sec | <100MB |
| Radare2 | Binary (50MB) | 3 sec | <500MB |
| Ghidra | Binary (50MB) | 30 sec | 2GB |
| Slither | Contract (100 LOC) | <1 sec | <200MB |
| Pentest | /24 network | 60+ sec | <300MB |

---

## Resources & References

- **Official MCP Registry**: https://modelcontextprotocol.info/
- **Ghidra**: https://ghidra-sre.org/
- **Radare2**: https://rada.re/
- **Nuclei**: https://nuclei.projectdiscovery.io/
- **Pentest MCP**: https://github.com/DMontgomery40/pentest-mcp
- **YARA**: https://virustotal.github.io/yara/
- **Slither**: https://github.com/trailofbits/slither
- **Semgrep**: https://semgrep.dev/

---

## Security Note

⚠️ **Authorization Required**: Only use these tools on systems you own, have explicit written permission to test, or in authorized lab environments (HackTheBox, TryHackMe, DVWA, etc.).

All 7 guides include legal disclaimers. Unauthorized access violates laws like the CFAA (US) and Computer Misuse Act (UK).

---

## What's Next?

After setting up these MCPs, explore:
- **Chaining multiple tools** (e.g., Nuclei findings → Semgrep for code review)
- **Custom rules** (YARA, Slither, Semgrep all support custom patterns)
- **CI/CD integration** (add any tool to GitHub Actions / GitLab CI)
- **Automated reports** (Claude can synthesize findings into executive summaries)

---

## Feedback & Contributions

If you find issues or have improvements:
- Check tool-specific GitHub repos
- File issues with reproduction steps
- Share working configurations with peers

**All tools are open-source and community-driven.**
