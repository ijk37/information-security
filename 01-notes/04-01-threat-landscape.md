# 04-01: Threat Vocabulary, CIA, Actors & the Kill Chain

The first three modules covered the tools of security: ciphers, hashes, signatures, and authentication. This module steps back to the **threat landscape**: who attacks, why, and how an attack unfolds from start to finish. It's a survey; later modules go deep on network attacks, malware, and the management response.

---

## Why Security Matters

- Incidents are **frequent and costly** and touch every kind of organization, not just tech companies. A widely cited University of Maryland study measured an attack attempt on internet-connected computers **every 39 seconds**.
- IBM's annual *Cost of a Data Breach* report puts the global average breach cost in the **millions of dollars** (about $4.4–4.9 million in recent editions).
- Verizon's *Data Breach Investigations Report* consistently finds that **most breaches involve a human element**: phishing, stolen credentials, misuse, or error.
- As engineers and managers, **your code, designs, and decisions shape the organization's attack surface**.

---

## Four Terms You Must Not Confuse

| Term | Definition | Running example |
|------|------------|-----------------|
| **Asset** | Anything of value worth protecting: data, systems, reputation, people | A company laptop with customer files |
| **Vulnerability** | A **weakness** that could be exploited: a bug, misconfiguration, or process gap | The laptop's operating system is unpatched |
| **Threat** | Anything with the **potential** to exploit a vulnerability and cause harm | A criminal group scanning for that exact flaw |
| **Risk** | The **likelihood and impact** of a threat exploiting a vulnerability against an asset | High: the flaw is public and actively exploited, and the data is sensitive |

```text
Risk ≈ Threat × Vulnerability × Impact      (a conceptual model, not an accounting formula)

Reduce ANY factor and the risk drops:
  patch the laptop (vulnerability ↓), encrypt the disk (impact ↓), block the scanner (threat ↓)
```

Two related words: an **exploit** is the specific technique or code that takes advantage of a vulnerability, and the **attack surface** is the sum of all points where an attacker could try to get in.

---

## The CIA Triad

| Property | Meaning | Example attack | Example controls |
|----------|---------|----------------|------------------|
| **Confidentiality** | Only authorized parties can access information | Data breach, eavesdropping | Encryption, access control, need-to-know |
| **Integrity** | Data is accurate and hasn't been improperly altered | Tampering with records, defacement | Hashing, digital signatures, change control |
| **Availability** | Systems and data are accessible when needed | DDoS, ransomware | Redundancy, backups, DDoS protection |

Classifying each attack by which letter it hits is a habit worth building. Ransomware, for example, attacks **availability** (files encrypted) and, with data theft, **confidentiality** as well.

> Related models extend CIA with **authenticity** and **non-repudiation** (the "five pillars"), and the **Parkerian hexad** adds possession/control and utility.

---

## Threat Actors: Who Attacks, and Why

| Actor | Main motive | Sophistication | Typical example |
|-------|-------------|----------------|-----------------|
| **Nation-states** | Espionage, sabotage, geopolitical advantage | Very high | Stuxnet; SolarWinds supply-chain compromise |
| **Organized cybercrime** | Financial gain: ransomware, fraud, theft | High | Ransomware-as-a-service gangs |
| **Hacktivists** | Ideological or political statements | Medium | Defacements, DDoS against a cause's opponents |
| **Insiders** | Grievance, money, or simple carelessness | Medium (with high access) | A departing employee copying customer lists |
| **Competitors** | Corporate or industrial espionage | Medium | Stealing trade secrets |
| **Script kiddies** | Notoriety, curiosity | Low | Running pre-built tools against random targets |

Real-world risk comes from **motive + capability + opportunity**. Not every attacker is equally sophisticated, which is why basic hygiene (patching, MFA, backups) stops most of them, while defending against a nation-state takes far more.

---

## How Attacks Unfold: the Kill Chain

A simplified view, based on Lockheed Martin's **Cyber Kill Chain**:

```text
1. Reconnaissance  ─► 2. Initial access ─► 3. Execution ─► 4. Persistence & escalation ─► 5. Actions on objective
   study the target      get an entry point   run malicious     keep the foothold, gain more     steal, disrupt,
   (OSINT, scanning)     (phishing, exploit)  code or actions   privileges, move laterally        or destroy
```

The original Lockheed Martin model has seven stages:

| # | Stage | Defender's opportunity |
|---|-------|------------------------|
| 1 | Reconnaissance | Limit public exposure; monitor scanning |
| 2 | Weaponization | (Attacker-side; little visibility) |
| 3 | Delivery | Email filtering, web filtering, user awareness |
| 4 | Exploitation | Patching, application hardening |
| 5 | Installation | Endpoint detection, application allow-listing |
| 6 | Command and control (C2) | Egress filtering, DNS monitoring |
| 7 | Actions on objectives | Data-loss prevention, segmentation, backups |

> [!TIP]
> **Defenders don't need to stop every stage.** Breaking the chain at **any single link** stops the attack from completing. That's the core argument for layered defense.

**MITRE ATT&CK** is the more granular successor: a public knowledge base of real adversary **tactics** (the "why," e.g. Initial Access, Persistence, Exfiltration) and hundreds of **techniques** (the "how," e.g. *T1566 Phishing*). Security teams use it to map detections and spot coverage gaps.

---

## Quick Reference

| Concept | Key point |
|---------|-----------|
| Asset / vulnerability / threat / risk | Value / weakness / potential cause of harm / likelihood × impact |
| Exploit | Technique or code that uses a vulnerability |
| CIA | Confidentiality, integrity, availability |
| Threat actor | Who attacks; judge by motive + capability + opportunity |
| Kill chain | Recon → access → execution → persistence → objective |
| MITRE ATT&CK | Detailed catalogue of real tactics and techniques |

## Common Mistakes

- Calling a missing patch a "threat." It's a **vulnerability**; the threat is whoever exploits it.
- Writing "risk = vulnerability." Risk needs a threat and an impact too.
- Assuming all attackers are elite. Most incidents exploit basic gaps.
- Thinking defense must win at every stage. One broken link is enough.

---

> **Exercises:** [04 · Threats & Attacks exercises](../02-exercises/04-threats-and-attacks-exe.md)

---

⬅️ Previous: [03-04: OAuth, OpenID Connect, Passkeys & Sessions](03-04-oauth-oidc-passkeys-sessions.md)
➡️ Next: [04-02: Malware Families & Social Engineering](04-02-malware-and-social-engineering.md)
