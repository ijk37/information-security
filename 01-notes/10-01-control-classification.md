# 10-01: What Is a Control? Classification by Nature & Function

**Policy tells us what must happen; controls help make it happen.** The course so far has built a management chain: governance sets accountability and risk appetite, risk assessment identifies what matters, policies turn expectations into requirements, and access control decides who reaches which resources. **Security controls implement and reinforce those decisions.**

---

## Opening Scenario: A Stolen Password

A staff member enters their password on a convincing **phishing** site. An attacker tries to log in to the organization's cloud files, and the account can reach **sensitive customer records**.

Is changing the employee's password enough? No, because by then the attacker may already be in. You need ways to **block, detect, contain, and recover**, and each of those is a different kind of control.

---

## What Is a Security Control?

A **safeguard or countermeasure used to manage information security risk.** A control can be a **rule, process, human action, physical barrier, or technical capability**. Controls work in three ways:

| Effect | Example |
|--------|---------|
| Reduce **likelihood** | MFA makes a stolen password far less useful |
| Reduce **impact** | Least privilege limits what a compromised account can reach |
| Improve **response and recovery** | Tested backups restore data after ransomware |

> A control is valuable when it **addresses a specific risk** and **works in practice**.

---

## Risk → Control → Evidence

For every control, ask: **What risk? Which control? Who owns it? How do we know it works?**

```text
 1. Define a concrete risk        "unauthorized access to payroll records"
 2. Select a control              MFA + least-privilege payroll roles
 3. Assign an owner               IT identity manager
 4. Specify the evidence          monthly MFA-enrollment and exception report
 5. Review residual risk          phishing-resistant MFA next quarter?
```

A control with no risk behind it is a purchase, not a safeguard. A control with no evidence is an assumption.

---

## Two Ways to Classify Controls

One control can be classified **two ways at once**: by its **nature** (*how* it's implemented) and by its **function** (*what* it's meant to accomplish).

> Example: **access logs** are **technical** in nature and **detective** in function.
> Don't confuse a control's *technology* with its *purpose*.

### By nature (type)

| Nature | Also called | Examples | Management question |
|--------|------------|----------|---------------------|
| **Administrative** | Managerial | Policies, risk assessments, awareness training, vendor reviews, change approval, background checks | Who approves it, who runs it, who monitors compliance? |
| **Technical** | Logical | MFA, endpoint protection, encryption, firewalls, patch management, logging | Who maintains it, and how is effectiveness verified? |
| **Physical** | — | Controlled entry, locked server rooms, badges, guards, cameras, fire suppression, environmental sensors | Which locations and equipment are most sensitive? |

Notes:

- **Administrative** controls aren't self-enforcing. A policy needs training, monitoring, and consequences.
- **Technical** controls scale and run continuously, but they can be misconfigured, disabled, ignored, or bypassed.
- **Physical** controls don't substitute for logical ones. A locked server room doesn't stop remote login; a camera may detect an event without preventing it.

### By function (purpose)

| Function | Goal | Examples |
|----------|------|----------|
| **Preventive** | Stop the event before it succeeds | MFA, least privilege, secure configuration, locked doors, segmentation |
| **Detective** | Discover suspicious activity or failures | Audit logs, anomaly alerts, IDS, monitoring, access reviews |
| **Corrective** | Fix the problem after it occurs | Isolate an infected host, patch a misconfiguration, disable a compromised account |
| **Recovery** | Restore services or data | Restore from **tested** backups, DR site failover |
| **Deterrent** | Discourage misuse | Visible cameras, warning banners, formal consequences |
| **Compensating** | Alternate protection when the preferred control isn't feasible | Legacy app can't do MFA → restricted access path + extra monitoring + replacement plan |

Things to remember:

- **Preventive isn't guaranteed.** MFA reduces account takeover, but **phishing-resistant** MFA (FIDO2/passkeys) is far stronger against credential phishing ([03-03](03-03-multi-factor-authentication.md)).
- **Detection needs an owner.** A logging system nobody reviews has little practical value; detection needs meaningful alerts and timely investigation.
- **Corrective and recovery** controls work together during incident response ([06-03](06-03-incident-response-process.md)). A backup helps only if it can be restored **safely and within an acceptable time**.
- A **compensating** control must address **the same risk meaningfully**, not create paperwork. Document the remaining gap and get risk acceptance.

---

## Classify These Controls

| # | Control | Nature | Primary function |
|---|---------|--------|------------------|
| 1 | Annual security awareness training for all employees | Administrative | Preventive |
| 2 | MFA on administrator accounts | Technical | Preventive |
| 3 | Cameras in the server room with monitored recordings | Physical | Detective (and deterrent) |
| 4 | Automatic isolation of a workstation after malware detection | Technical | Corrective / containment |
| 5 | Daily encrypted backups that are regularly test-restored | Technical (+ process) | Recovery |

> Several classifications can be defensible **if you explain the intended outcome**. A camera that nobody watches is mostly deterrent; one with monitored recordings is detective.

### The 3 × 6 grid

|  | Preventive | Detective | Corrective | Recovery | Deterrent | Compensating |
|---|---|---|---|---|---|---|
| **Administrative** | Policy, training, SoD | Access reviews, audits | Disciplinary action, process fix | BCP/DR plans | Published sanctions | Manual dual review |
| **Technical** | MFA, firewall, encryption | IDS, SIEM alerts, logs | Auto-isolation, patching | Backups, failover | Login warning banner | Extra monitoring for a legacy system |
| **Physical** | Locks, badges, fences | Cameras, motion sensors | Fire suppression | Alternate site, generator | Visible guards, signage | Guard while badge reader is broken |

---

## Quick Reference

| Classification | Categories |
|----------------|-----------|
| Nature | Administrative · Technical · Physical |
| Function | Preventive · Detective · Corrective · Recovery · Deterrent · Compensating |
| Chain | Risk → Control → Owner → Evidence → Residual risk |

## Common Mistakes

- Classifying a control only by its technology ("it's software, so it's preventive").
- Assuming a detective control works without anyone watching it.
- Counting backups as protection without ever testing a restore.
- Calling something "compensating" when it doesn't address the same risk.

---

> **Exercises:** [10 · Security Controls exercises](../02-exercises/10-security-controls-exe.md)

---

⬅️ Previous: [09-04: Access Matrix, Identity Lifecycle & Privileged Access](09-04-identity-lifecycle-and-privileged-access.md)
➡️ Next: [10-02: Defense in Depth: Six Layers](10-02-defense-in-depth-layers.md)
