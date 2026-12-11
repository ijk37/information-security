# 06-04: Ransomware Case: From Alert to Lessons Learned

This lesson works one realistic incident from first symptom to lessons learned, applying everything in the module. Treat it as a tabletop exercise: read the facts, decide what you'd do, then compare with the debrief.

---

## The Case

A university administrative office reports the following one morning:

- Employees **cannot open files** on a shared network drive.
- A **Bitcoin ransom message** appears on several computers.
- **Thirty computers** are communicating with an **unfamiliar external IP address**.
- One employee opened an attachment named **`Payroll_Update.xlsm`** earlier that morning.
- The newest **offline backup is two days old**.
- **Student records and payroll services share the affected network segment.**

> Spend 10 minutes on your own before reading on: likely attack path, first-response priorities, whether to pay, and what to improve.

---

## Debrief 1: Likely Attack Path

```text
Phishing email ─► Malicious macro ─► Ransomware execution ─► Network spread ─► Shared files encrypted
(Payroll_Update.xlsm)  (.xlsm = macro-enabled)                 (30 hosts)
```

The evidence supports a **working hypothesis, not certainty**:

| Evidence | What it suggests |
|----------|------------------|
| `Payroll_Update.xlsm` opened that morning | A likely **initial access** path (a macro-enabled workbook with a payroll lure) |
| 30 hosts contacting one external IP | **Command and control**, or possibly **data exfiltration**, beyond a single endpoint |
| Shared-drive files unreadable | Encryption reached network storage |
| Payroll and student records on the same segment | **Weak segmentation**: high-value systems are in the blast radius |

Keep the hypothesis open: the macro may have been only the dropper, and the attacker may have been inside for days before encryption began.

---

## Debrief 2: First-Response Priorities

1. **Activate the incident process** and assign an **incident lead** with clear authority.
2. **Isolate** affected hosts and the compromised network segment (EDR isolation or network disconnect, not shutdown, which loses memory evidence).
3. **Disable compromised accounts** (starting with the employee who opened the file and any accounts seen on the 30 hosts) and **block the malicious IP/domains** at the firewall and DNS.
4. **Preserve** logs, alerts, timelines, the suspicious workbook (and its hash), and memory and disk images from a sample of hosts.
5. **Identify scope:** which systems, which data, whether student records or payroll data were **exfiltrated**, and which critical services are down.
6. **Plan eradication** and **restore from verified clean backups**, in business-priority order.

**Exact ordering may change** when life safety or essential services are at risk; a hospital, for example, may have to keep clinical systems running while it contains.

### What *not* to do

| Tempting action | Why it's wrong |
|-----------------|----------------|
| Restart every machine | Destroys volatile evidence (memory, running processes) and may trigger further encryption |
| Delete suspicious files right away | Destroys evidence and misses persistence and other infected hosts |
| Restore immediately from backup | Without eradication and patching, the attacker re-encrypts the restored systems |
| Quietly pay and move on | Ignores legal, sanctions, and notification duties, and the stolen data |

---

## Debrief 3: The Ransom Decision

**Payment does not guarantee recovery** (decryptors are often slow or buggy) **or deletion of stolen data**. It also funds the next attack and marks you as a payer.

| Decision factor | Question to ask |
|-----------------|-----------------|
| **Safety and critical services** | Is anyone's safety, or an essential service, at risk while systems are down? |
| **Backups** | Are clean backups available, complete, and restorable in acceptable time? (Here they are two days old: what's lost?) |
| **Data theft** | Is there evidence of exfiltration? If so, restoring doesn't remove the leak threat |
| **Legal and sanctions** | Is the group on a sanctions list? (Paying a sanctioned entity can be illegal; US Treasury OFAC has warned about this) |
| **External guidance** | What do the cyber insurer, legal counsel, and law enforcement (FBI/CISA in the US) advise? |

**Better preparation changes the choice.** Tested offline backups, network segmentation, and a practiced response plan reduce dependence on the attacker. Regulators and law enforcement generally discourage payment.

---

## Debrief 4: Lessons Learned & Improvements

**Observed chain of failure:**

```text
Phishing attachment  +  macro execution  +  weak segmentation  +  delayed detection
```

Each link maps to a targeted improvement:

| Improvement | What it does | Link it breaks |
|-------------|--------------|----------------|
| **Email and macro controls** (block macros from internet files, attachment sandboxing) | Reduce risky execution paths | Macro execution |
| **Network segmentation** (payroll and student records in their own zones) | Limit lateral movement | Network spread |
| **Endpoint and log coverage** (EDR on all hosts, centralized logging, alerting on mass file changes) | Detect suspicious behavior earlier | Delayed detection |
| **Offline backup testing** (and more frequent immutable backups) | Improve recovery confidence | Two-day data loss |
| **Phishing-resistant MFA and awareness** | Reduce credential theft and risky clicks | Initial access |

Each improvement needs an **owner, a deadline, and evidence** that it works, and the lessons feed back into the risk register and the next tabletop.

---

## Knowledge Check

| Question | Answer |
|----------|--------|
| What separates a worm from a typical virus? | A worm **self-propagates**; a virus needs a host and user action |
| Why can signature detection miss a new sample? | It **may not match** any known signature |
| Why preserve evidence before deleting malware? | To understand **scope, root cause, and accountability** |
| Which CIA property does ransomware directly disrupt? | **Availability**, and with data theft, confidentiality (and sometimes integrity) |

**Key takeaways:** classify malware by what it does and how it spreads; detection combines known patterns, behavior, and isolated analysis; effective response **limits damage, restores trusted operations, and improves future readiness**.

```text
DETECT ──► CONTAIN ──► ERADICATE ──► RECOVER ──► LEARN
```

---

## Quick Reference

| Item | Key point |
|------|-----------|
| Likely entry | A macro-enabled attachment (`.xlsm`) opened by a user |
| First moves | Activate the IR process, name an incident lead, isolate hosts (don't shut them down) |
| Preserve | Logs, alerts, the workbook and its hash, memory and disk images |
| Before restoring | Remove persistence and close the entry point, or the attacker re-encrypts |
| Ransom decision | Weigh safety, backups, data theft, sanctions, and outside advice; payment guarantees nothing |
| Lessons learned | Each improvement gets an owner, a deadline, and evidence that it works |

## Common Mistakes

- Jumping to "restore from backup" before containment and eradication.
- Assuming the initial attachment is the whole story.
- Framing the ransom decision as purely financial.
- Writing lessons learned without owners or deadlines.

---

> **Exercises:** [06 · Malware & Incident Response exercises](../02-exercises/06-malware-incident-response-exe.md) · **Project:** [08 · Ransomware Tabletop](../04-projects/08-ransomware-tabletop/README.md)

---

⬅️ Previous: [06-03: Incidents & the Response Process](06-03-incident-response-process.md)
➡️ Next: [07-01: Security Governance & Roles](07-01-security-governance.md)
