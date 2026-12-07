# 06-03: Incidents & the Response Process

Detection tools generate a constant stream of signals. **Incident response (IR)** is the discipline of deciding which signals matter, then limiting damage, restoring trusted operations, and improving readiness. It's a management process as much as a technical one.

---

## Event, Alert, Incident

| Level | Definition | Example |
|-------|------------|---------|
| **Event** | Any **observable occurrence** in a system or network | A user logs in |
| **Alert** | A tool or person **flags** activity as suspicious | A login from an unusual country |
| **Incident** | Activity that **actually or imminently threatens** security or violates policy | The stolen account is downloading sensitive records |

```text
millions of events ──► thousands of alerts ──► (analysis / triage) ──► a handful of incidents
```

**Analysis determines whether an alert represents a true incident.** Most alerts are false positives or benign; the skill is separating them quickly.

---

## Incident Impact and the CIA Triad

| Property | Incident impact | Example |
|----------|-----------------|---------|
| **Confidentiality** | Information reaches unauthorized people | Customer records are stolen |
| **Integrity** | Information or systems change without authorization | An attacker changes grades |
| **Availability** | Authorized users lose access | Ransomware stops course registration |

### Incidents beyond malware

Malware infection is only one category. Others include a **stolen laptop**, an **unauthorized login**, **accidental data disclosure** (an email to the wrong recipient), a **DDoS attack**, **insider misuse**, and **compromised cloud credentials**. A malware alert becomes an incident when analysis shows actual or imminent harm or a policy violation.

---

## The NIST Incident Response Model

**NIST SP 800-61 Revision 3** (April 2025) aligns incident response with the six functions of the **NIST Cybersecurity Framework 2.0** (see [07-05](07-05-nist-csf-and-iso-27001.md)):

```text
┌─────────── Preparation & risk management ───────────┐   ┌──────── Incident response ────────┐
│   GOVERN        IDENTIFY        PROTECT              │   │   DETECT     RESPOND     RECOVER   │
└──────────────────────────────────────────────────────┘   └────────────────────────────────────┘
                 ▲                                                         │
                 └──────── lessons learned feed improvement everywhere ────┘
```

**Improvement uses lessons from every function**, not only at the end of recovery.

> The older **Revision 2** (2012) lifecycle is still widely taught: **Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity**. SANS uses a similar six-step model (PICERL: Preparation, Identification, Containment, Eradication, Recovery, Lessons learned).

### Operational response sequence

A classroom mnemonic for **action** during an incident, which fits inside the NIST functions:

```text
DETECT ──► CONTAIN ──► ERADICATE ──► RECOVER ──► LEARN
```

---

## Phase by Phase

### Preparation (before any incident)

| Element | What "prepared" looks like |
|---------|----------------------------|
| **Plan** | Clear authority, severity levels, and escalation paths |
| **People** | Trained responders and **current** contact information (including out-of-band contacts if email is down) |
| **Evidence** | Reliable logs, **synchronized time** (NTP), and retention rules |
| **Resilience** | **Tested offline backups** and agreed recovery priorities |
| **Practice** | **Tabletop exercises** that expose gaps before a crisis |

**Incident response capability begins before the first alert.**

### Detection & analysis

Questions responders must answer:

- What happened? When did it begin?
- Which systems, users, and data are affected?
- Is the activity **still occurring**?
- What is the likely **business impact**?

**Evidence sources:** endpoint alerts, authentication logs, network traffic, cloud audit logs, and user reports. **Triage** sets scope and priority before major response actions.

### Containment

**Goal:** stop further damage while protecting critical operations **and evidence**.

| Action | Example |
|--------|---------|
| Disconnect infected hosts | Isolate via EDR or pull from the network |
| Disable compromised accounts | Reset and revoke sessions and tokens |
| Block malicious infrastructure | Firewall/DNS block of the C2 domain |
| Segment affected networks | Cut the affected VLAN from critical systems |

**Why not delete everything immediately?** You may **destroy evidence**, **miss the full scope** (other infected machines, backdoor accounts), or **interrupt essential services**.

### Eradication & recovery

| Eradication | Recovery |
|-------------|----------|
| Remove malicious code and **persistence** mechanisms | Restore **known-clean** systems and data |
| **Patch** the exploited vulnerability | **Validate integrity** before reconnecting |
| Remove unauthorized accounts | **Monitor** for renewed activity |
| **Reset** affected credentials | Return services **in a controlled order** by business priority |

**Recovery means verified restoration, not simply turning systems back on.**

### Evidence and communication

| Preserve | Coordinate with |
|----------|-----------------|
| System and security logs | Incident handlers and IT |
| Relevant disk or memory images | Leadership and service owners |
| Alert details and timelines | **Legal, privacy, and compliance** (breach-notification laws have deadlines) |
| Hashes and copies of suspicious files | Communications and external partners (insurer, law enforcement) |

Maintain **chain of custody** for evidence, and **record who decided what, when, and why.** The incident log is evidence for regulators, insurers, and the lessons-learned review.

### Learn (post-incident)

A **blameless** review within days: what happened, what worked, what failed, and which **specific improvements** (with owners and deadlines) will prevent a repeat. These feed back into Govern, Identify, and Protect.

---

## Quick Reference

| Concept | Key point |
|---------|-----------|
| Event → alert → incident | Occurrence → flagged → actual/imminent harm |
| NIST SP 800-61r3 | IR mapped to CSF 2.0's six functions |
| Rev. 2 lifecycle | Prepare → Detect/Analyze → Contain/Eradicate/Recover → Post-incident |
| Mnemonic | Detect → Contain → Eradicate → Recover → Learn |
| Containment goal | Stop the spread **and** preserve evidence |
| Recovery | Verified restoration in priority order |

## Common Mistakes

- Treating every alert as an incident, or every incident as malware.
- Wiping systems before containment and evidence collection.
- Restoring from backups without first removing persistence or patching the entry point (reinfection follows).
- Leaving legal and communications out until the end.
- Skipping lessons learned once the systems are back up.

---

> **Exercises:** [06 · Malware & Incident Response exercises](../02-exercises/06-malware-incident-response-exe.md) · **Project:** [08 · Ransomware Tabletop](../04-projects/08-ransomware-tabletop/README.md)

---

⬅️ Previous: [06-02: Malware Entry, Attack Chain & Detection](06-02-malware-entry-and-detection.md)
➡️ Next: [06-04: Ransomware Case: From Alert to Lessons Learned](06-04-ransomware-case-study.md)
