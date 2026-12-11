# 04-04: Web Attacks, Zero-Days, APTs & Insiders

This lesson finishes the threat survey with three very different problems: **web application attacks** (where untrusted input meets an interpreter), **advanced threats** (attackers with unknown exploits and patience), and **insider threats** (people who already have legitimate access). It ends with the idea that ties every defense together: **defense in depth**.

---

## Injection: the Root Cause

SQL injection and cross-site scripting share one root cause: **mixing untrusted data with code** that an interpreter will execute, without a proper boundary between them. Injection has appeared in every edition of the **OWASP Top 10** list of web application risks, and it ranked first in 2010, 2013, and 2017.

---

## SQL Injection (SQLi)

Occurs when untrusted user input is **concatenated directly into a database query**, letting crafted input change the query's logic.

```text
Intended query (built by string concatenation, which is UNSAFE):
  "SELECT * FROM users WHERE name = '" + input + "'"

If the input contains a quote, it can close the string early and append new SQL logic,
so the attacker reads, modifies, or deletes data they should never reach.
```

The RockYou breach (32 million plaintext passwords) began with SQL injection (see [03-02](03-02-password-cracking-and-entropy.md)).

| Defense | Role |
|---------|------|
| **Parameterized queries / prepared statements** | **The primary fix**: the query structure is sent separately from the data, so input can never become code |
| ORM with safe query-building defaults | Makes the safe way the easy way |
| Least-privilege database accounts | Limits the damage if injection happens anyway |
| Input validation (allow-lists) | Defense in depth, not the main fix |
| Web Application Firewall (WAF) | An added layer that filters known attack patterns |

```python
# Safe: the driver sends the value separately from the SQL text
cursor.execute("SELECT * FROM users WHERE name = %s", (user_input,))
```

---

## Cross-Site Scripting (XSS)

Occurs when an application includes untrusted input in a web page without proper encoding, so an attacker's **script runs in another user's browser** with that site's privileges. It can steal session cookies, log keystrokes, or act as the victim.

| Type | Where the script lives |
|------|------------------------|
| **Stored** | Saved on the server (a comment or profile field) and served to **every visitor** |
| **Reflected** | Embedded in a request (often a crafted link) and **echoed back** immediately |
| **DOM-based** | Client-side JavaScript itself writes untrusted input into the page unsafely |

**Defenses:** context-aware **output encoding**; a strict **Content Security Policy (CSP)**; the **`HttpOnly`** cookie flag (scripts can't read the session cookie); and modern frameworks (React, Angular, Django templates) that **auto-escape** output by default.

> SQLi targets the **database interpreter**; XSS targets the **browser's JavaScript engine**. Same root cause, different interpreter.

---

## Zero-Days & Advanced Persistent Threats

| | Zero-day | APT (Advanced Persistent Threat) |
|---|---|---|
| **What** | A vulnerability **unknown to the vendor**, so it has had "zero days" of patch time when first exploited | A well-resourced adversary that gains **long-term, stealthy access** to pursue a strategic goal |
| **Typical goal** | Gain access where patched systems would block it | Espionage, intellectual-property theft, pre-positioning for sabotage |
| **Who** | Sold on gray markets for six or seven figures; reserved for high-value targets | Often nation-state groups (tracked with names such as APT29) |

APT groups are among the most likely to discover, buy, or hoard zero-days, using them **sparingly** to preserve their value. Example: **Stuxnet** (discovered 2010) used **four** Windows zero-days to sabotage Iranian uranium centrifuges.

**Defense focuses on resilience, not just prevention.** You can't patch what you don't know about, so you rely on layered controls, network segmentation, **anomaly-based** detection, proactive **threat hunting**, least privilege, and rapid patching once a fix is released.

---

## Insider Threats

Insiders already have legitimate access, which is exactly what makes them dangerous.

| Type | Description | Example |
|------|-------------|---------|
| **Malicious** | Intentionally steals data, sabotages systems, or aids an outsider, often a disgruntled or departing employee | Copying the customer database before joining a competitor |
| **Negligent** | Causes harm through carelessness | Misconfigured cloud storage; a lost laptop; falling for phishing |
| **Compromised** | An outsider controls an insider's legitimate credentials and acts as them | A phished account used to exfiltrate data |

**Most insider incidents are negligent, not malicious**, so good security culture and usable controls matter as much as monitoring.

**Defenses:** least-privilege access; **offboarding checklists** that revoke access immediately; activity logging and user-behavior analytics; **separation of duties**; data-loss prevention; and a healthy **reporting culture** rather than a purely punitive one.

---

## Bringing It Together: Defense in Depth

No single control stops every attack. Layer complementary defenses so that if one fails, another still protects the asset.

```text
┌──────────────────────────────────────────────────────────────┐
│ Perimeter     firewalls, DDoS protection                       │
│ ┌──────────────────────────────────────────────────────────┐ │
│ │ Network      segmentation, IDS/IPS                         │ │
│ │ ┌──────────────────────────────────────────────────────┐ │ │
│ │ │ Endpoint    antivirus/EDR, patching                    │ │ │
│ │ │ ┌──────────────────────────────────────────────────┐ │ │ │
│ │ │ │ Application  secure coding, WAF                    │ │ │ │
│ │ │ │ ┌──────────────────────────────────────────────┐ │ │ │ │
│ │ │ │ │ Data      encryption, access control        │ │ │ │ │
│ │ │ │ └──────────────────────────────────────────────┘ │ │ │ │
│ │ │ └──────────────────────────────────────────────────┘ │ │ │
│ │ └──────────────────────────────────────────────────────┘ │ │
│ └──────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
   People (awareness training, MFA) touch every layer
```

### Best practices

| For individuals | For organizations and developers |
|-----------------|----------------------------------|
| Password manager + unique passwords | Least privilege for every account |
| MFA everywhere it's offered | Validate and encode input at every trust boundary |
| Keep software patched | Tested, offline backups |
| Be skeptical of urgency | Patch management prioritized by exploitability |
| Verify links and senders | Training and an incident response plan |

The common thread: **assume compromise is possible, minimize the blast radius, and make recovery fast.** [Module 10](10-02-defense-in-depth-layers.md) revisits defense in depth from the management side.

---

## Quick Reference

| Term | Definition |
|------|------------|
| SQL injection | Untrusted input alters a database query; fix with parameterized queries |
| XSS (stored / reflected / DOM) | Attacker script runs in a victim's browser; fix with output encoding + CSP |
| Zero-day | Vulnerability unknown to the vendor; no patch exists |
| APT | Stealthy, long-term, well-resourced intrusion |
| Insider types | Malicious, negligent, compromised |
| Defense in depth | Multiple independent layers |

## Common Mistakes

- Treating input validation as the main SQLi fix. **Parameterization** is the primary defense.
- Thinking a WAF makes insecure code safe. It's one extra layer.
- Assuming most insiders are malicious. Most are negligent.
- Believing zero-days can be prevented by patching. By definition no patch exists yet, so detect and contain.

---

> **Exercises:** [04 · Threats & Attacks exercises](../02-exercises/04-threats-and-attacks-exe.md)

---

⬅️ Previous: [04-03: Network & Credential Attacks](04-03-network-and-credential-attacks.md)
➡️ Next: [05-01: Networking Basics for Security](05-01-networking-for-security.md)
