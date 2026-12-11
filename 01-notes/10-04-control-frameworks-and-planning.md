# 10-04: Control Frameworks & the Control Plan

Frameworks help you **find** candidate controls and **communicate** about them. The plan, a prioritized and owned control register presented as management decisions, is what turns them into protection.

---

## Controls and NIST CSF 2.0

The six CSF Functions ([07-05](07-05-nist-csf-and-iso-27001.md)) describe **outcomes**; organizations select controls appropriate to their risks.

| Function | Outcome | Example controls |
|----------|---------|------------------|
| **Govern** | Policy, roles, priorities, oversight | Security policy, risk register, board reporting |
| **Identify** | Understand assets, dependencies, risks | Asset inventory, risk assessment, data classification |
| **Protect** | Implement safeguards | MFA, least privilege, encryption, training, patching |
| **Detect** | Discover and analyze abnormal activity | SIEM alerts, EDR, access-log review |
| **Respond** | Contain and manage incidents | IR plan, account disable, communication plan |
| **Recover** | Restore affected operations | Tested backups, DR plan, lessons learned |

Mapping your controls to the six Functions quickly shows **gaps**. Many organizations are strong on Protect and weak on Detect and Recover.

---

## NIST SP 800-53 Rev. 5: The Control Catalog

**NIST SP 800-53** is a comprehensive catalog of **security and privacy controls** (Rev. 5, 2020). It's mandatory for US federal systems through FISMA and widely used as a reference elsewhere. It has **20 control families**:

| ID | Family | ID | Family |
|----|--------|----|--------|
| **AC** | Access Control | **MP** | Media Protection |
| **AT** | Awareness and Training | **PE** | Physical and Environmental Protection |
| **AU** | Audit and Accountability | **PL** | Planning |
| **CA** | Assessment, Authorization, and Monitoring | **PM** | Program Management |
| **CM** | Configuration Management | **PS** | Personnel Security |
| **CP** | Contingency Planning | **PT** | PII Processing and Transparency |
| **IA** | Identification and Authentication | **RA** | Risk Assessment |
| **IR** | Incident Response | **SA** | System and Services Acquisition |
| **MA** | Maintenance | **SC** | System and Communications Protection |
| | | **SI** | System and Information Integrity |
| | | **SR** | Supply Chain Risk Management |

Examples of individual controls: **AC-2** Account Management, **AC-6** Least Privilege, **IA-2** Identification and Authentication (with MFA enhancements), **AU-6** Audit Record Review, **CP-9** System Backup, **IR-4** Incident Handling.

> [!WARNING]
> The catalog helps teams **identify possible safeguards**, but controls must be **tailored**. Don't copy the whole catalog into a plan without considering scope, risk, and resources. **NIST SP 800-53B** provides Low, Moderate, and High **baselines** as tailoring starting points.
>
> Reference: NIST SP 800-53 Rev. 5, csrc.nist.gov/pubs/sp/800/53/r5/final.

---

## Case: GreenTech Solutions Control Plan

**GreenTech** has 300 employees, **120 remote**.

- **Critical assets:** customer database, payroll system, cloud file storage, employee laptops, online ordering.
- **Known issues:** phishing, **shared administrator credentials**, weak offboarding, **untested backups**.
- **Constraint:** funding for **only three major improvements** this quarter.

### Part 1: Map risks to controls

For each risk, name the **asset, threat, vulnerability, and business impact**. Then pick one **preventive** control and one **detective or recovery** control, and state each control's nature.

| Asset | Threat | Vulnerability | Impact |
|-------|--------|---------------|--------|
| Cloud files and customer DB | Credential phishing | Password-only login | Customer data breach, notification costs |
| Payroll and admin consoles | Insider or attacker with a shared admin password | Shared privileged accounts, no accountability | Fraud, untraceable changes |
| All data | Ransomware | Untested backups | Prolonged outage, data loss |

### Part 2: The control register

| Risk | Selected control | Type (nature / function) | Owner | Evidence management can review next month |
|------|------------------|--------------------------|-------|-------------------------------------------|
| Stolen passwords | **Phishing-resistant MFA** | Technical / preventive | IT identity owner | MFA enrollment and exception reports |
| Undetected account misuse | **Centralized sign-in alerts** | Technical / detective | Security analyst | Investigated alert tickets |
| Former staff access | **Standardized deprovisioning + periodic review** | Administrative + technical / preventive | HR and IT | Termination-to-disable timestamps; signed reviews |
| Backup failure | **Scheduled restore tests** | Technical + process / recovery assurance | IT operations | Restore-test reports with timings |
| Shared admin credentials | **Named admin accounts + password vault** | Technical / preventive (+ accountability) | IT infrastructure lead | Vault checkout logs; zero shared accounts in AD |

*These are illustrative; other defensible priorities are acceptable.*

### Part 3: Prioritize the budget

**Example executive recommendation:**

1. **Priority 1:** enforce strong MFA for sensitive and privileged access, cutting **account-takeover** risk (phishing is the most likely threat, and the impact is high).
2. **Priority 2:** eliminate shared privileged accounts and fix **joiner/mover/leaver** processes (restores accountability, closes the ex-employee path).
3. **Priority 3:** verify backups with **restore testing** and defined recovery priorities (the ransomware safety net).

- **Next phase:** centralized monitoring, hardening, continuous employee training.
- **Residual risk:** phishing and data exposure remain possible; continue monitoring and improvement.

> **Challenge:** if GreenTech faced **ransomware tomorrow**, Priority 3 (restore testing, plus offline or immutable backup copies) would jump to the top. Untested backups are the difference between a bad day and a business-ending week ([06-04](06-04-ransomware-case-study.md)).

---

## Present Controls as Management Decisions

A good recommendation to leadership:

- leads with the **risk and business impact**, not the product name;
- states **cost, owner, timeline, and evidence of success**;
- explains **what remains untreated** and why that's acceptable for now;
- ties back to **risk appetite** and frameworks (CSF Functions, 800-53 families) for credibility.

> "Buy an EDR tool" is a shopping list. "Reduce ransomware dwell time from days to hours on our 300 endpoints for $X per year, owned by IT Ops, measured by monthly detection-time reports" is a management decision.

---

## Key Takeaways for Module 10

- Controls turn security policy and risk decisions into **operational protections**.
- Think about both control **nature** (administrative, technical, physical) and **function** (preventive, detective, corrective, recovery, deterrent, compensating).
- **Defense in depth** combines people, processes, technology, data, detection, and recovery.
- **Assign owners, verify effectiveness, and regularly reassess residual risk.**
- A security manager must **justify priorities, costs, and outcomes**, not merely list tools.

---

## Course Wrap-Up

```text
 Cryptography ──► Authentication ──► Threats ──► Network defenses ──► Incident response
 (01–03)          (03)                (04)        (05)                  (06)
                                                                            │
 Controls ◄── Access control ◄── Policies ◄── Risk ◄── Governance ◄─────────┘
 (10)          (09)               (08)         (07)     (07)
```

The technical half of the course gives you the **tools**; the management half shows you how an organization **decides which tools to use, who owns them, and how to prove they work**.

---

## Quick Reference

| Item | Key point |
|------|-----------|
| CSF 2.0 mapping | Map controls to the six Functions to expose gaps (often Detect and Recover) |
| NIST SP 800-53 Rev. 5 | Catalog of security and privacy controls in 20 families (AC, IA, IR, CP, …) |
| NIST SP 800-53B | Low, Moderate, and High baselines as tailoring starting points |
| Tailoring | Select controls for your scope, risk, and resources; never copy the whole catalog |
| Control register | Risk, control, nature/function, owner, evidence |
| Budget priorities | Rank by risk reduction; state the residual risk |
| Management decision | Risk + cost + owner + timeline + measurable evidence |

## Common Mistakes

- Copying an entire control catalog instead of tailoring it.
- Proposing controls without naming the risk each one addresses.
- No evidence column in the control register.
- Recommending more improvements than the budget allows, without ranking them.
- Omitting residual risk from the executive briefing.

---

> **Exercises:** [10 · Security Controls exercises](../02-exercises/10-security-controls-exe.md) · **Project:** [12 · Capstone: Security Program for a Small Organization](../04-projects/12-capstone-security-program/README.md)

---

⬅️ Previous: [10-03: Control Effectiveness, Ownership & Selection](10-03-control-effectiveness-and-selection.md)
➡️ Next: [Practice with the Exercises](../02-exercises/README.md)
