# Ghidra MCP — Reverse Engineering in Cursor

> **No API Key Required** | NSA-grade decompiler | 194 built-in tools | Full write access

---

## What It Does

Ghidra MCP gives Claude/Cursor full access to the NSA Ghidra decompiler — converting assembly code to readable C-like pseudocode, analyzing binaries, identifying functions, spotting vulnerabilities.

**Use Cases:**
- Malware analysis
- Vulnerability research in compiled binaries
- Exploit development
- Binary forensics

---

## Step 1: Install Prerequisites

### macOS
```bash
# Install Ghidra via Homebrew
brew install ghidra

# Verify installation
ghidraRun -version
```

### Ubuntu/Debian
```bash
# Download Ghidra from https://ghidra-sre.org/
# Or via package manager
sudo apt install ghidra

# Verify
ghidra --version
```

### Windows
- Download from https://ghidra-sre.org/
- Extract to a known path (e.g., `C:\ghidra`)
- Add to PATH or use full path in config

---

## Step 2: Install Ghidra MCP Server

```bash
# Clone the MCP server repo
git clone https://github.com/bethington/ghidra-mcp.git
cd ghidra-mcp

# Install Python dependencies
pip install -r requirements.txt

# Or use the pre-built Docker image (if available)
docker pull bethington/ghidra-mcp:latest
```

---

## Step 3: Configure in Cursor

### Option A: Direct Python (Recommended for Mac/Linux)

Add this to `~/.cursor/mcp.json` (create if doesn't exist):

```json
{
  "mcpServers": {
    "ghidra": {
      "command": "python",
      "args": ["-m", "ghidra_mcp.server"],
      "env": {
        "GHIDRA_HOME": "/path/to/ghidra",
        "JAVA_HOME": "/usr/libexec/java_home -v 11+"
      }
    }
  }
}
```

**Find your paths:**
```bash
# Ghidra location
which ghidra
# or
brew --prefix ghidra

# Java location (macOS)
/usr/libexec/java_home -v 11

# Java location (Linux)
which java
# or /usr/bin/java
```

### Option B: Docker (Easier, Cross-Platform)

Add this to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "ghidra": {
      "command": "docker",
      "args": ["run", "-i", "--rm", 
               "-v", "${HOME}:/mnt/host",
               "bethington/ghidra-mcp:latest"]
    }
  }
}
```

**Verify installation:**
```bash
docker pull bethington/ghidra-mcp:latest
```

---

## Step 4: Test in Cursor

Restart Cursor, then in the chat:

```
Analyze this binary and identify the main function:
[Paste a binary file path or upload a small binary]

What are the security implications of this code?
```

---

## Example Cursor Prompts

### 1. **Decompile and Explain**
```
Decompile the main() function from /path/to/binary.exe 
and explain what it does in plain English
```

### 2. **Find Network Code**
```
Search this binary for all socket operations (recv, send, connect).
List the functions that handle network communication.
```

### 3. **Identify Vulnerabilities**
```
Analyze this binary for common vulnerabilities:
- Buffer overflows (check strcpy, sprintf, gets)
- Format string bugs
- Integer overflows
Show me the vulnerable code and line numbers.
```

### 4. **Compare Two Binaries**
```
Compare these two binaries:
[binary1] vs [binary2]
What functions are the same? What's different?
```

### 5. **Extract Strings and Config**
```
Extract all hardcoded strings from this binary.
Look for: URLs, API endpoints, IP addresses, credentials, file paths.
```

### 6. **Malware Analysis**
```
This looks like malware. Analyze it for:
1. Command and control callbacks
2. File persistence mechanisms
3. Privilege escalation attempts
4. Data exfiltration code
```

### 7. **Rename and Annotate**
```
The function at 0x401234 handles encryption.
Rename it to "aes_encrypt_payload"
Add a comment explaining the key derivation
```

---

## Example Output

### Input
```
Analyze /tmp/malware.bin - what does the main function do?
```

### Output
```
[Ghidra Decompilation]
undefined4 main(int argc, char **argv)
{
  FILE *pFVar1;
  undefined4 uVar2;
  
  if (argc < 2) {
    printf("Usage: %s <filename>\n",*argv);
    uVar2 = 1;
  }
  else {
    pFVar1 = fopen(argv[1],"rb");
    if (pFVar1 == (FILE *)0x0) {
      perror("fopen");
      uVar2 = 1;
    }
    else {
      encrypt_file(pFVar1);
      fclose(pFVar1);
      uVar2 = 0;
    }
  }
  return uVar2;
}

[Claude Analysis]
This main function:
1. Checks for command-line argument (filename)
2. Opens the file in binary read mode
3. Calls encrypt_file() to process it
4. Closes the file
5. Returns 0 on success, 1 on error

The encrypt_file() function is the core logic — it likely
reads the file contents and encrypts them using some algorithm.
```

---

## Troubleshooting

### "GHIDRA_HOME not found"
```bash
# Set it explicitly
export GHIDRA_HOME=/usr/local/Cellar/ghidra/10.3/libexec
# Then restart Cursor
```

### "Java version mismatch"
Ghidra requires Java 11+
```bash
java -version
# If < 11, install Java 11
brew install openjdk@11
export JAVA_HOME=$(/usr/libexec/java_home -v 11)
```

### "Module not found: ghidra_mcp"
```bash
cd ~/ghidra-mcp
pip install -e .
```

### Docker fails to mount
Use full absolute path in config:
```json
{
  "command": "docker",
  "args": ["run", "-i", "--rm", 
           "-v", "/Users/yourname:/mnt/host",
           "bethington/ghidra-mcp:latest"]
}
```

---

## What Ghidra 194 Tools Include

- **Decompilation**: High-level language generation
- **Disassembly**: Multi-architecture (x86, ARM, MIPS, etc.)
- **Binary Diffing**: Compare versions for changes
- **Data Type Analysis**: Automatic structure inference
- **Script Execution**: Run custom analysis scripts
- **Call Graph**: Function dependency mapping
- **CFG (Control Flow Graph)**: Branch analysis
- **Refactoring**: Rename, retype, restructure code

---

## Security Notes

⚠️ **Ghidra works on untrusted binaries** — use in isolated VMs if analyzing malware.

✓ **No network calls** — Ghidra runs entirely offline  
✓ **No credentials needed** — pure local analysis  
✓ **Reads only** by default; write access requires explicit MCP command

---

## Next: Try It Now

```bash
# Download a test binary
curl -o /tmp/test.bin https://example.com/binary

# In Cursor:
# "Decompile /tmp/test.bin and explain the main function"
```
