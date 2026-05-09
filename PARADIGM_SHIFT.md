# What Changed After GenAI — The Real Story

*The slide/talking points for opening the session*

---

## The Old World (Before GenAI)

Security was **siloed by specialization**. To do serious work you needed one of these roles:

| Role | What they knew | Years to learn |
|------|---------------|----------------|
| Cryptographer | Math behind RSA, AES, hash functions | 5–10 years |
| SOC Analyst | Log correlation, SIEM, attack patterns | 3–5 years |
| Penetration Tester | Exploit techniques, CVEs, tooling | 5+ years |
| Protocol Engineer | TCP/IP stack, RFCs, Wireshark | 3–5 years |
| Threat Modeler | STRIDE, attack trees, CVSS | 5+ years |

**The result**: Security was an elite, expensive skill. Most software shipped with huge unexamined attack surfaces because developers didn't have time to become security specialists too.

---

## The Shift: What GenAI Actually Changed

It's not that AI replaced any of these roles.  
It's that AI **collapsed the knowledge barrier** for entry-level work in all of them.

```
Old world:  Idea → Learn for months → Build → Ship (if you survived)
New world:  Idea → Describe to AI → Review output → Ship
```

The bottleneck shifted from **knowledge acquisition** to **asking the right questions**.

---

## The 5 Paradigm Shifts (Live Demos)

### 1. Log Analysis: SOC Analyst → Any Engineer
**Demo file**: `C1_log_detective.py`

- **Old**: Paste logs into SIEM. Wait for tier-1 analyst. Escalate to tier-2. Get report in 4 hours.
- **New**: Paste logs into Claude Code. Get MITRE ATT&CK classification, timeline reconstruction, and response steps in 30 seconds.
- **What students can do NOW**: Run their own log analysis on any server they manage.

```
The prompt that replaces a SOC shift:
"Analyze these logs. What attack happened? Give me the MITRE ATT&CK IDs,
 a timeline, and the 3 things I should do in the next 10 minutes."
```

---

### 2. CVE Research: Security Researcher → Any Developer
**Demo file**: `C2_cve_analyzer.py`

- **Old**: Security researchers spent weeks on a single CVE — reverse engineering, writing PoC, developing patches. Most developers never understood the bugs in their dependencies.
- **New**: Give Claude a CVE number → get root cause explanation, detection script, and patch in minutes.
- **The paradigm shift**: Developers can now understand and evaluate vulnerabilities in their own stack — before a breach forces them to.

```
The prompt that replaces a week of research:
"Explain CVE-2021-44228 from first principles. Show the attack payload,
 write a detector, and give me the exact dependency fix."
```

---

### 3. Threat Modeling: $50k Consultant → Any Team
**Demo file**: `C3_threat_modeler.py`

- **Old**: Threat modeling required a specialist, expensive workshops, specialized tools (Microsoft TMT). Most startups and student projects shipped without any threat model.
- **New**: Describe your architecture in plain English → Claude generates STRIDE threats, attack trees, and prioritized mitigations.
- **The paradigm shift**: Threat modeling can now happen BEFORE code is written, by the people building the system.

```
The prompt that replaces a consulting engagement:
"Perform a complete STRIDE threat model on this architecture.
 For each threat: attack steps, risk level, single most effective mitigation."
```

---

### 4. Protocol Analysis: Wireshark Expert → Any Student
**Demo file**: `C4_packet_decoder.py`

- **Old**: Reading network packets required knowing protocol RFCs by heart, years of Wireshark practice, and hex decoding fluency.
- **New**: Paste raw bytes or hex → Claude decodes every field, names the protocol, explains anomalies, flags attacks.
- **The paradigm shift**: Network protocols are no longer black boxes. Students can inspect any traffic they capture.

```
The prompt that replaces RFC expertise:
"Here is a hex dump from port 53. Decode every field per RFC 1035.
 What domain is being queried? Is this normal traffic?"
```

---

### 5. CTF / Security Research: Elite Skill → Accelerated Learning
**Demo file**: `C5_ctf_solver.py`

- **Old**: CTF competitions were gatekeeping events — you either knew the obscure technique or you didn't. Learning curve was steep and solo.
- **New**: AI is a collaborative partner that hints, explains, generates solution code, and then teaches you the general technique so you can solve the next one.
- **The paradigm shift**: Security education is now self-paced and interactive. A student can go from beginner to solving hard challenges in weeks, not years.

```
The prompt that accelerates learning:
"I solved this CTF challenge with your help. Now explain the general
 technique so I can recognize and solve similar challenges myself.
 Give me 3 more challenges that use the same vulnerability class."
```

---

## What Has NOT Changed

Be honest with students about this:

| Still required | Why AI can't replace it |
|---------------|------------------------|
| Understanding fundamentals | You can't evaluate AI output without knowing if it's correct |
| Ethical judgment | AI doesn't know your threat context, legal constraints, or authorization |
| Deep expertise for novel attacks | AI knows past patterns; zero-days require original thinking |
| Human verification | AI makes mistakes — especially in crypto math and edge cases |
| Responsible disclosure | Purely a human process |

---

## The New Skill: Prompt Engineering for Security

The skill that matters now is **asking the right questions**.

Bad prompt: *"Find vulnerabilities in my code"*  
Good prompt: *"Review this login function for authentication bypass. Consider: SQL injection, timing attacks, password enumeration, and session fixation. For each finding give CVSS score and a one-line fix."*

Bad prompt: *"Explain TLS"*  
Good prompt: *"Explain TLS 1.3 handshake as if narrating a Wireshark capture. For each step: what bytes are sent, what crypto operation happens, and what an attacker can and cannot see."*

**The quality of your security analysis is now bounded by the quality of your questions.**

---

## The Closing Frame

> Security used to be about what you memorized.  
> Now it's about what you can ask — and whether you know enough to evaluate the answer.
>
> The engineers who thrive are not those who fear AI tools.  
> They are those who use AI to work at a level beyond their experience,  
> while continuously building the judgment to verify what AI produces.

---

## Session Demo Flow (Recommended Order)

```
1. C1_log_detective.py    → "AI as SOC analyst" — dramatic, immediate
2. C3_threat_modeler.py   → "AI as security consultant" — relatable system
3. C5_ctf_solver.py       → "AI as learning partner" — interactive, fun
4. C2_cve_analyzer.py     → "AI for CVE research" — real-world impact
5. C4_packet_decoder.py   → "AI as protocol expert" — technically deep
```

Or if doing the original syllabus demos + creative demos in one session:
- Open with paradigm shift framing (10 min)
- Run 2 creative demos (C1 + C3) (40 min)  
- Run 2 syllabus demos (01 crypto + 05 attack/defense) (40 min)
- Close with C5 CTF live solve as a group activity (20 min)
