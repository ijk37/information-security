# 10 · Exercises: Security Controls

> **Notes reference:** [10-01](../01-notes/10-01-control-classification.md) · [10-02](../01-notes/10-02-defense-in-depth-layers.md) · [10-03](../01-notes/10-03-control-effectiveness-and-selection.md) · [10-04](../01-notes/10-04-control-frameworks-and-planning.md)

---

## Q1: Classify by nature and function

Give each control's **nature** (administrative, technical, physical) and **primary function** (preventive, detective, corrective, recovery, deterrent, compensating).

1. Background checks for new hires
2. Full-disk encryption on laptops
3. Badge readers on the server-room door
4. Quarterly user-access recertification
5. Automatic disabling of an account after confirmed compromise
6. "Unauthorized access is prohibited and monitored" login banner
7. Restoring a VM snapshot after ransomware
8. Motion sensors in the data center
9. Extra monitoring and IP restrictions on a legacy app that can't support MFA
10. Fire-suppression system

**Solution**

| # | Nature | Function |
|---|--------|----------|
| 1 | Administrative | Preventive |
| 2 | Technical | Preventive (limits the impact of a lost device) |
| 3 | Physical | Preventive |
| 4 | Administrative | Detective |
| 5 | Technical | Corrective |
| 6 | Technical | Deterrent |
| 7 | Technical | Recovery |
| 8 | Physical | Detective |
| 9 | Technical | Compensating |
| 10 | Physical | Corrective |

Other answers can be defensible when you explain the intended outcome (encryption is sometimes called "impact-reducing" rather than preventive).

---

## Q2: Design a compensating control

A hospital's radiology system runs on an operating system the vendor won't let you patch. Patching (the preferred preventive control) is impossible for 18 months. Design a compensating control package.

**Solution**

- **Isolate** the system on its own VLAN; allow only the required modality and PACS ports, from known hosts.
- **No internet access**, inbound or outbound.
- **Application allow-listing** so only the vendor software can run.
- **Enhanced monitoring:** IDS signatures for exploits against that OS, alerts on any new connection.
- Admin access only through a **jump host with MFA**.
- **Document** the residual risk, have the risk owner **formally accept** it with an expiry date, and track a **replacement plan**.

It's a valid compensating control because it addresses the **same risk** (exploitation of unpatched vulnerabilities) by making the system much harder to reach and quicker to detect if it's attacked.

---

## Q3: Defense in depth against stolen credentials

An attacker phishes a sales rep's password. For each of the six layers, name a control that could stop or limit the attack.

**Solution**

| Layer | Control |
|-------|---------|
| People and processes | Phishing training; a one-click "Report Phish" button; fast escalation |
| Identity and access | **Phishing-resistant MFA**; conditional access (block unmanaged devices and impossible travel); least privilege |
| Endpoints and apps | EDR on the laptop; no local admin; patched browser |
| Network and cloud | Restrict CRM access to managed devices or the VPN; egress filtering |
| Data | DLP blocks bulk export; customer data masked for sales roles |
| Monitor, respond, recover | Alert on bulk downloads; disable the account and revoke sessions; review what was accessed |

The layers must be **independent**: if MFA and the VPN both relied on the same password, one phish would beat both.

---

## Q4: Design or operating effectiveness?

1. The access-review procedure covers only Active Directory, but the riskiest permissions live in the ERP system.
2. The access-review procedure is excellent, but the last three quarterly reviews were never completed.
3. Daily backups run successfully, but nobody has ever tried a restore.
4. MFA is enforced for all users, except a "temporary" exclusion for 30 service and legacy accounts created two years ago.

**Solution**

```text
1. design: the control can't address the risk even if run perfectly
2. operating: good design, not performed
3. operating: unproven; a restore test is the evidence that's missing
4. both: design gap (exclusions), plus an operating failure (the "temporary" exception never expired)
```

---

## Q5: Build control-register rows

Complete a control register (Risk | Control | Type | Owner | Evidence) for: (a) former employees retaining access, (b) undetected misuse of admin accounts, (c) ransomware destroying the file server.

**Solution**

| Risk | Control | Type | Owner | Evidence next month |
|------|---------|------|-------|---------------------|
| Former staff access | HR-triggered same-day deprovisioning + quarterly review | Administrative + technical / preventive | HR (trigger) and IT IAM (execution) | Termination-date vs disable-date report; signed review |
| Admin misuse undetected | Alerts on privileged logins and group changes, reviewed daily | Technical / detective | Security analyst | Alert tickets showing investigation and closure |
| Ransomware on file server | Immutable off-site backups + monthly restore test | Technical + process / recovery | IT operations | Restore-test report with time-to-restore |

---

## Q6: Prioritize under a budget

You have **$100,000** this year. Estimated annual figures:

| Control | Annual cost | Expected ALE reduction |
|---------|-------------|------------------------|
| A: Phishing-resistant MFA | $30,000 | $120,000 |
| B: Commercial SIEM | $70,000 | $60,000 |
| C: Backup restore-testing program | $15,000 | $45,000 |
| D: New conference-room locks | $10,000 | $2,000 |

Compute each control's net value, choose what to fund, and state the residual risk.

**Solution**

```text
net value = ALE reduction − cost
A: 120,000 − 30,000 = +$90,000     ← fund
B:  60,000 − 70,000 = −$10,000     (as quoted, costs more than it saves)
C:  45,000 − 15,000 = +$30,000     ← fund
D:   2,000 − 10,000 =  −$8,000     ← don't fund

Fund A + C = $45,000.  Remaining $55,000.
```

B and D cost more than they save, and B alone wouldn't fit beside A anyway (A + B + C = $115k). With the remaining $55,000, consider a **cheaper detection option** (cloud-native sign-in alerts, a managed detection service) to cover the gap B was meant to fill, or hold a reserve.

**Residual risk:** detection remains weak, so a compromise that gets past MFA might go unnoticed for days. Leadership should **explicitly accept** that or fund detection next cycle. These estimates are uncertain; present them as ranges.

---

## Q7: Find the NIST SP 800-53 family

Give the two-letter family for each control:

1. Disable accounts unused for 90 days
2. Review audit logs weekly for anomalies
3. Maintain and test a contingency plan and backups
4. Require MFA for network access to privileged accounts
5. Provide annual security awareness training
6. Screen personnel before granting access
7. Maintain baseline configurations and control changes
8. Assess risks from suppliers of hardware and software

**Solution**

```text
1. AC  Access Control (AC-2 Account Management)
2. AU  Audit and Accountability (AU-6)
3. CP  Contingency Planning (CP-2, CP-9)
4. IA  Identification and Authentication (IA-2)
5. AT  Awareness and Training (AT-2)
6. PS  Personnel Security (PS-3)
7. CM  Configuration Management (CM-2, CM-3)
8. SR  Supply Chain Risk Management (new in Rev. 5)
```

---

## Q8: Write the executive recommendation

In five sentences or fewer, brief GreenTech's CEO on your top three priorities (MFA, eliminating shared admin accounts and fixing offboarding, backup restore testing).

**Solution**

> "Our biggest exposure is account takeover: phishing is our most frequent attack, and passwords alone protect our customer data. **Priority 1** is phishing-resistant MFA for all remote and privileged access ($30k; owned by IT; success = 100% enrollment, reported monthly). **Priority 2** replaces our shared admin accounts with named, vaulted accounts and makes HR-triggered same-day offboarding standard, which restores accountability and closes the former-employee path. **Priority 3** proves we can recover from ransomware through quarterly restore tests against a four-hour recovery target. Detection and monitoring stay weak this quarter; we're accepting that risk and will propose funding next cycle."

It leads with **risk**, names **owners and evidence**, stays inside the **budget**, and is honest about **residual risk**.

---

⬅️ Previous: [09 · Exercises: Access Control & Identity](09-access-control-exe.md)
➡️ Next: [Test yourself in the Quiz Hub](../03-quiz/)
