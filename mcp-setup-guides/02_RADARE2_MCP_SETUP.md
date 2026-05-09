# Radare2 MCP — Fast Binary Analysis in Cursor

> **No API Key Required** | Speed-optimized | Multi-architecture | Reverse engineering

---

## What It Does

Radare2 is a **lightweight, fast alternative to Ghidra** for binary analysis. Perfect for quick triage, vulnerability hunting, and exploit development.

**Advantages over Ghidra:**
- 10x faster for simple analysis
- Lower memory footprint
- Excellent for quick binary inspection

**Use Cases:**
- Fast vulnerability triage
- Exploit development
- Binary forensics
- Malware sample analysis

---

## Step 1: Install Radare2

### macOS
```bash
brew install radare2
radare2 -version
```

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install radare2
radare2 -version
```

### From Source (Latest)
```bash
git clone https://github.com/radareorg/radare2.git
cd radare2
sys/install.sh
```

---

## Step 2: Install Radare2 MCP Server

```bash
git clone https://github.com/dnakov/radare2-mcp.git
cd radare2-mcp

pip install -r requirements.txt
```

---

## Step 3: Configure in Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "radare2": {
      "command": "python",
      "args": ["-m", "radare2_mcp.server"],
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
    "radare2": {
      "command": "docker",
      "args": ["run", "-i", "--rm",
               "-v", "${HOME}:/mnt/host",
               "radare/radare2:latest"]
    }
  }
}
```

---

## Example Cursor Prompts

### 1. **Quick Binary Triage**
```
Analyze /path/to/binary.elf quickly:
- What's the entry point?
- List all functions
- Are there any obvious security issues?
```

### 2. **Find Specific Functions**
```
In this binary, find all functions that:
1. Call printf or puts (information disclosure?)
2. Call system() or exec (RCE?)
3. Use strcpy without bounds check (buffer overflow?)
```

### 3. **Extract Strings**
```
Extract and list all strings from this binary.
Flag any that look like:
- URLs or IP addresses
- API endpoints
- Credentials
- File paths
```

### 4. **Compare with Ghidra Output**
```
I have Ghidra's decompilation of this function.
Use Radare2 to confirm the assembly and spot any vulnerabilities
the decompiler might have missed.
```

### 5. **Patch Analysis**
```
Compare the original binary with the patched version.
What functions changed? Is the patch complete?
Are there other instances of the same vulnerability?
```

---

## Output Example

### Input
```
Quickly analyze /tmp/suid.bin - what are the vulnerabilities?
```

### Output
```
[Radare2 Analysis]

Entry point: 0x401000
Main function: 0x4011ad

Key functions found:
- 0x4011ad: main
- 0x4012e3: check_permissions (uses strcmp)
- 0x4013ff: execute_command (calls system())
- 0x401455: read_input (uses gets!)  ⚠️

Strings extracted:
- "/bin/sh"
- "Usage: %s <command>"
- "uid=0"
- "rm -rf /"

VULNERABILITIES:
1. gets() at 0x401455 → BUFFER OVERFLOW
2. system(user_input) at 0x4013ff → COMMAND INJECTION
3. Permission check via strcmp → TIMING ATTACK potential
```

---

## Radare2 Command Cheatsheet

(Claude can run these automatically)

```
aaa               - Analyze all (functions, xrefs)
s 0x401000        - Seek to address
pdf @ 0x401200    - Print disassembly of function
pdc @ 0x401200    - Print pseudocode (decompiler)
iz                - List all strings
axt @addr         - Cross-references TO this address
axf @addr         - Cross-references FROM this address
```

---

## Troubleshooting

### "radare2: command not found"
```bash
brew install radare2
# or
export PATH=/usr/local/bin:$PATH
```

### "Module not found: radare2_mcp"
```bash
cd ~/radare2-mcp
pip install -e .
```

---

## When to Use Radare2 vs Ghidra

| Task | Radare2 | Ghidra |
|------|---------|--------|
| **Quick triage** | ✓ (faster) | ✓ |
| **Decompilation quality** | Good | Excellent |
| **Memory usage** | Low | High (16GB+) |
| **Large binaries** | Fast | Slow |
| **Write annotations** | Yes | Yes |
| **GUI** | Yes | Yes |

---

## Next: Try It Now

```bash
# Create a simple test binary
cat > test.c << 'EOF'
#include <stdio.h>
#include <string.h>

int main(int argc, char *argv[]) {
    char buffer[16];
    strcpy(buffer, argv[1]);  // VULNERABLE!
    printf("Hello %s\n", buffer);
    return 0;
}
EOF

gcc -o /tmp/test test.c

# In Cursor:
# "Analyze /tmp/test - find the vulnerability"
```
