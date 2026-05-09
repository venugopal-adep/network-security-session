# YARA MCP — Malware Pattern Detection in Cursor

> **No API Key Required** | Pattern matching | Malware hunting | Signature-based detection

---

## What It Does

YARA is a **malware research tool** that matches files against patterns. YARA MCP wraps the pattern engine to let Claude detect malware signatures, malicious code patterns, and suspicious artifacts in files and binaries.

**Strengths:**
- Match against thousands of community-maintained rules
- Fast pattern scanning for large file sets
- Detects known malware, PUPs, suspicious behaviors
- Works offline — no cloud dependencies

**Use Cases:**
- Malware sample classification
- Detecting obfuscated code patterns
- Scanning source code for suspicious patterns
- Incident response file triage

---

## Step 1: Install YARA

### macOS
```bash
brew install yara
yara --version
```

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install yara
yara --version
```

### From Source (Latest)
```bash
git clone https://github.com/VirusTotal/yara.git
cd yara
./bootstrap.sh
./configure
make && make install
```

---

## Step 2: Install YARA Rules

```bash
# Malware detection rules (Yara-Rules community)
git clone https://github.com/Yara-Rules/rules.git ~/yara-rules

# Additional rules (VirusTotal)
git clone https://github.com/VirusTotal/yara-rules.git ~/yara-vt-rules

# PE malware signatures
git clone https://github.com/AlienVault-OTX/AlienVault-OTX.git ~/yara-otx
```

---

## Step 3: Install YARA MCP Server

```bash
git clone https://github.com/addcontent/yara-mcp.git
cd yara-mcp

pip install -r requirements.txt
```

---

## Step 4: Configure in Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "yara": {
      "command": "python",
      "args": ["-m", "yara_mcp.server"],
      "env": {
        "PATH": "/usr/local/bin:$PATH",
        "YARA_RULES_PATH": "${HOME}/yara-rules"
      }
    }
  }
}
```

**Docker option:**
```json
{
  "mcpServers": {
    "yara": {
      "command": "docker",
      "args": ["run", "-i", "--rm",
               "-v", "${HOME}:/mnt/host",
               "yara-docker:latest"]
    }
  }
}
```

---

## Example Cursor Prompts

### 1. **Scan Binary for Malware**
```
Analyze /path/to/binary.exe with YARA:
- Match against all available malware rules
- Identify any known malware families
- Check for suspicious code patterns (process injection, registry tampering)
- Report severity and recommended action
```

### 2. **Detect Obfuscated Code**
```
I have a suspicious JavaScript file.
Use YARA to:
- Detect obfuscation patterns
- Find common malware code signatures
- Look for evasion techniques (anti-vm, anti-debug)
- Flag any matches with rule names
```

### 3. **Bulk File Scanning**
```
Scan all files in /tmp/samples/ with YARA:
- Use the full Yara-Rules set
- Report matches by severity
- Group by malware family
- Show false positive rate
```

### 4. **Source Code Pattern Detection**
```
Scan this Python source file for suspicious patterns:
- Credential hardcoding
- Reverse shell code
- Data exfiltration patterns
- Command execution via os.system()
Use appropriate YARA rules
```

### 5. **Custom Pattern Matching**
```
Create a YARA rule to detect this malware pattern:
- Looks for "CreateRemoteThread" API calls
- Accesses registry at HKLM\Software\Microsoft\Windows\Run
- Contains encoded base64 strings

Write the rule in YARA syntax and test against sample files
```

---

## Output Example

### Input
```
Scan /tmp/malware.bin with YARA rules
```

### Output
```
[YARA Scan Results]

Target: /tmp/malware.bin
Scan Time: 2.3 seconds
Rules Loaded: 4,287

MATCHES FOUND (3 High-Confidence):

🔴 Trojan.Emotet
   Rule: Trojan_Emotet_Banker
   Severity: CRITICAL
   Family: Emotet (banking trojan)
   Characteristics:
   - Command & control communication
   - Banking credential theft
   - Worm propagation capabilities
   Match offset: 0x4500

🔴 Botnet.Mirai
   Rule: Botnet_Mirai_Signature
   Severity: CRITICAL
   Family: Mirai (IoT botnet)
   Characteristics:
   - DDoS attack capabilities
   - SSH brute force
   - Remote shell access
   Match offset: 0x8200

🟠 PUP.Unwanted
   Rule: PUP_Installer_Generic
   Severity: HIGH
   Family: Unwanted software
   Characteristics:
   - Adware injection
   - Browser hijacking
   Match offset: 0xA100

RECOMMENDATIONS:
- Quarantine immediately
- Check all connected systems for lateral movement
- Review network logs for C2 communication
- Restore from clean backups
```

---

## Creating Custom YARA Rules

```yaml
rule malicious_registry_access {
    meta:
        description = "Detects Windows registry persistence"
        author = "security-team"
        severity = "high"
    strings:
        $reg1 = "HKEY_LOCAL_MACHINE\\Software\\Microsoft\\Windows\\Run"
        $api1 = "RegSetValueEx" ascii
        $api2 = "RegOpenKey" ascii
    condition:
        $reg1 and any of ($api*)
}

rule shell_injection {
    meta:
        description = "Detects shell command injection patterns"
    strings:
        $pattern1 = /os\.system\s*\(/ nocase
        $pattern2 = /subprocess\.call/ nocase
        $pattern3 = /exec\s*\(/ nocase
    condition:
        any of them
}
```

---

## YARA Rule Categories Available

**Community-maintained rules include:**
- Malware families (Emotet, Mirai, WannaCry, Locky, etc.)
- Exploit kits (RIG, Neutrino, Angler)
- Ransomware (CryptoLocker, BadRabbit, NotPetya)
- Trojan downloaders and droppers
- Rootkits and bootkit signatures
- Banker trojans (Zeus, Citadel)
- Mobile malware (Android, iOS)
- Suspicious behavioral patterns

---

## Troubleshooting

### "yara: command not found"
```bash
brew install yara
# or build from source
```

### "No rules found"
```bash
# Clone rules repository
git clone https://github.com/Yara-Rules/rules.git ~/yara-rules

# Set environment variable
export YARA_RULES_PATH=$HOME/yara-rules
```

### "Permission denied" scanning protected files
```bash
# May need elevated privileges
sudo yara -r ~/yara-rules /target/file
```

### "Module not found: yara_mcp"
```bash
cd ~/yara-mcp
pip install -e .
```

---

## YARA vs Other Tools

| Task | YARA | Ghidra | Nuclei | Antivirus |
|------|------|--------|--------|-----------|
| **Malware detection** | ✓ | Limited | ✗ | ✓ |
| **Pattern matching** | ✓ | ✓ | ✗ | ✓ |
| **Custom rules** | ✓ (easy) | No | ✓ | No |
| **Speed (1000 files)** | <5s | N/A | Slow | <1s |
| **Reverse eng.** | ✗ | ✓ | ✗ | ✗ |
| **False positives** | Medium | Low | Medium | Low |

---

## Integration with Incident Response

```bash
# Scan entire compromised system
find /suspicious/path -type f | xara -r ~/yara-rules -

# Export results to CSV for further analysis
yara -r ~/yara-rules /path/to/scan > malware_detections.txt

# Automated quarantine (requires admin)
while read line; do
  if [[ ! -z "$line" ]]; then
    mv "$line" /quarantine/
  fi
done < malware_detections.txt
```

---

## Next: Try It Now

```bash
# Download a sample malware dataset (EICAR test files)
wget https://www.eicar.org/download/eicar.txt -O /tmp/eicar.txt

# Create a simple test binary
echo "This is malware" > /tmp/test.bin

# Test YARA
yara -r ~/yara-rules /tmp/test.bin

# In Cursor:
# "Scan /tmp/test.bin with YARA and explain any matches"
```
