# Slither MCP — Smart Contract Security in Cursor

> **No API Key Required** | Solidity static analysis | 50+ vulnerability detectors | Trail of Bits

---

## What It Does

Slither is a **static analysis framework for Solidity** smart contracts (Ethereum, Polygon, etc.). Slither MCP gives Claude the ability to audit smart contract code for vulnerabilities without executing it.

**Strengths:**
- Detects 50+ vulnerability types
- Fast analysis (seconds, not hours)
- Interprocedural data flow analysis
- DeFi-specific checks
- Human-readable reports

**Use Cases:**
- Smart contract code review before deployment
- DeFi protocol security audit
- Finding common patterns (reentrancy, integer overflow)
- Compliance with best practices (Solidity 0.8+)

---

## Step 1: Install Slither

### macOS
```bash
# Install Python 3.8+
brew install python@3.10

# Install Slither
pip install slither-analyzer
slither --version
```

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install python3-pip
pip install slither-analyzer
slither --version
```

### All Platforms (via npm/solc)
```bash
# Install solc (Solidity compiler)
pip install solc-select
solc-select install 0.8.0

# Install Slither
pip install slither-analyzer
```

---

## Step 2: Install Slither MCP Server

```bash
git clone https://github.com/trailofbits/slither-mcp.git
cd slither-mcp

pip install -r requirements.txt
```

---

## Step 3: Configure in Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "slither": {
      "command": "python",
      "args": ["-m", "slither_mcp.server"],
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
    "slither": {
      "command": "docker",
      "args": ["run", "-i", "--rm",
               "-v", "${HOME}:/mnt/host",
               "trailofbits/slither:latest"]
    }
  }
}
```

---

## Example Cursor Prompts

### 1. **Audit Smart Contract**
```
Analyze this Solidity contract for vulnerabilities:
[Paste contract code]

Check for:
- Reentrancy attacks
- Integer overflow/underflow
- Unchecked external calls
- Access control issues
- Best practice violations

Rank findings by severity.
```

### 2. **Review DeFi Protocol**
```
I'm reviewing a lending protocol smart contract.
Use Slither to:
- Detect oracle manipulation vulnerabilities
- Check for flash loan attack vectors
- Verify liquidation mechanism safety
- Ensure proper access controls on admin functions
```

### 3. **Compare Safe vs Unsafe Patterns**
```
Here are two versions of a token transfer function:
[Unsafe code]
[Safe code]

Explain what Slither would detect in the unsafe version
and why the safe version is better.
```

### 4. **Check for Common Vulnerabilities**
```
Analyze this contract for the top 10 DeFi vulnerabilities:
[Contract code]

Report each finding with:
- Line number
- Vulnerability type
- Risk level
- Recommended fix
```

### 5. **Verify ERC-20 Compliance**
```
This contract claims to be ERC-20 compliant.
Use Slither to verify:
- All required functions implemented
- Correct event emissions
- Proper return values
- No deviations from standard

Flag any issues.
```

---

## Output Example

### Input
```
Audit this contract for vulnerabilities:
pragma solidity ^0.8.0;
contract Vault {
    mapping(address => uint) public balance;
    
    function withdraw(uint amount) external {
        require(balance[msg.sender] >= amount);
        (bool success, ) = msg.sender.call{value: amount}("");
        require(success);
        balance[msg.sender] -= amount;
    }
}
```

### Output
```
[Slither Analysis Results]

Contract: Vault
Severity: HIGH - Multiple Critical Issues

CRITICAL (1 finding):

🔴 Reentrancy Vulnerability (CWE-248)
   Location: Line 8-10 (withdraw function)
   Issue: External call before state update
   Pattern: call() is made BEFORE balance is decremented
   
   Attack Vector:
   1. Attacker calls withdraw(1 ETH)
   2. In fallback, attacker calls withdraw again
   3. Check passes (balance still shows 1 ETH)
   4. Second withdraw executes
   5. Attacker drains contract
   
   Fix (Checks-Effects-Interactions):
   ```
   balance[msg.sender] -= amount;  // Effect first
   (bool success, ) = msg.sender.call{value: amount}("");  // Then interact
   require(success);
   ```

HIGH (2 findings):

⚠️ Unchecked Return Value (CWE-252)
   Location: Line 9
   Issue: call() can fail silently
   Recommendation: Always check return value
   
⚠️ Integer Arithmetic Underflow Risk (CWE-113)
   Location: Line 11
   Issue: Solidity < 0.8.0 requires SafeMath
   Note: Contract uses ^0.8.0, so this is mitigated ✓

SUMMARY:
- 1 Critical (Reentrancy)
- 2 High severity
- 0 Medium, 0 Low
- Estimated loss if deployed: Multi-million USD

RECOMMENDATION:
DO NOT DEPLOY until reentrancy is fixed.
```

---

## Slither Detector Categories

**Access Control**
- Missing access controls
- Tx.origin usage (authentication bypass)
- Uninitialized state variables

**Reentrancy**
- Reentrancy vulnerability (classic)
- Reentrancy events (ordering issues)

**Integer Safety**
- Integer overflow/underflow (pre-0.8)
- Division before multiplication (precision loss)

**Best Practices**
- Function naming conventions
- Constant state variables
- Unused return values
- Solidity version pragma

**DeFi-Specific**
- Oracle dependency
- Flash loan vectors
- Price manipulation
- Liquidity pool safety

---

## Common Vulnerability Examples

### Reentrancy (CRITICAL)
```solidity
// VULNERABLE
function withdraw(uint amount) external {
    (bool success, ) = msg.sender.call{value: amount}("");
    require(success);
    balance[msg.sender] -= amount;  // State update AFTER call
}

// SAFE
function withdraw(uint amount) external {
    balance[msg.sender] -= amount;  // State update FIRST
    (bool success, ) = msg.sender.call{value: amount}("");
    require(success);
}
```

### Integer Overflow (HIGH - in Solidity <0.8)
```solidity
// VULNERABLE (pre-0.8)
uint8 x = 255;
x = x + 1;  // Overflows to 0

// SAFE (0.8+)
// Automatic checked arithmetic in Solidity 0.8+
```

### Unchecked External Call (HIGH)
```solidity
// VULNERABLE
contract.call(data);  // Failure ignored

// SAFE
(bool success, bytes memory data) = contract.call(data);
require(success, "Call failed");
```

---

## Troubleshooting

### "slither: command not found"
```bash
pip install slither-analyzer
# or
pip install --upgrade slither-analyzer
```

### "Solidity compiler not found"
```bash
pip install solc-select
solc-select install 0.8.0
solc-select use 0.8.0
```

### "Module not found: slither_mcp"
```bash
cd ~/slither-mcp
pip install -e .
```

### "Permission denied" reading contract files
```bash
# Ensure file is readable
chmod 644 /path/to/contract.sol
```

---

## Real-World Impact

**Slither has identified:**
- 2024: $4.6M in exploitable vulnerabilities (Anthropic Red Team)
- Reentrancy flaws in major DeFi protocols
- Integer overflow in token contracts
- Access control bypass in governance contracts

**Notable audit using Slither:**
- Uniswap protocol security review
- Curve Finance smart contracts
- Aave lending protocol

---

## Slither vs Manual Review

| Aspect | Slither | Manual Review |
|--------|---------|---------------|
| **Speed** | 10 seconds | 2-3 days |
| **Coverage** | 50+ detector types | ~80% comprehensive |
| **False Positives** | Low (<5%) | None |
| **Human Context** | No | Yes |
| **Business Logic** | Limited | Full |
| **Cost** | Free | $5k-50k per contract |

**Best Practice:** Slither + Manual Review
- Use Slither to find common patterns quickly
- Have security experts review business logic and integration risks

---

## Integration with CI/CD

```bash
# Add to GitHub Actions for automatic contract scanning
.github/workflows/slither.yml:

name: Slither Analysis
on: [push, pull_request]
jobs:
  slither:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Slither
        run: |
          pip install slither-analyzer
          slither . --json results.json
      - name: Check for critical issues
        run: |
          critical=$(jq '.[] | select(.severity=="high")' results.json | wc -l)
          if [ "$critical" -gt 0 ]; then
            echo "❌ Critical issues found"
            exit 1
          fi
```

---

## Next: Try It Now

```bash
# Create a test contract with a known vulnerability
cat > /tmp/test.sol << 'EOF'
pragma solidity ^0.8.0;
contract Vulnerable {
    mapping(address => uint) balance;
    
    function deposit() external payable {
        balance[msg.sender] += msg.value;
    }
    
    function withdraw(uint amount) external {
        require(balance[msg.sender] >= amount);
        (bool success, ) = msg.sender.call{value: amount}("");
        require(success);
        balance[msg.sender] -= amount;
    }
}
EOF

# Analyze with Slither
slither /tmp/test.sol

# In Cursor:
# "Analyze /tmp/test.sol and explain all vulnerabilities"
```
