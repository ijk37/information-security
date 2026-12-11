# 10-02: Defense in Depth: Six Layers

[04-04](04-04-web-advanced-insider-threats.md) introduced defense in depth as the idea that ties the threat survey together. This lesson turns it into a management tool: six layers of controls, what belongs in each, and how they combine to interrupt a real attack.

---

## Why One Layer Is Not Enough

- People make mistakes, credentials get stolen, and software has vulnerabilities.
- A **firewall** can't stop every insider misuse or cloud account compromise.
- **Encryption** protects confidentiality but doesn't preserve availability.
- A **backup** doesn't stop an attacker from stealing data.

> **Security must assume that some individual safeguards will fail.**

---

## Defense in Depth: The Core Idea

**Multiple, coordinated safeguards across different stages of an attack**, overlapping enough that the failure of one doesn't expose everything.

- Protection spans **people, identity, endpoints, networks, applications, data, detection, and recovery**.
- Layers must be **meaningfully independent**. Five layers that all depend on the same admin password are effectively one layer.
- The goal is **resilience and risk reduction**, not absolute security.

The "Swiss cheese" picture fits: every slice has holes, but an attack gets through only when the holes in every slice line up.

```text
 Attack ──►│ People │──►│ Identity │──►│ Endpoint │──►│ Network │──►│ Data │──►│ Detect/Recover │
           │ & proc │   │ & access │   │  & apps  │   │ & cloud │   │      │   │                │
           each layer has gaps; together they block, limit, or reveal the attack
```

---

## Example: Protecting a Customer Database

| Layer | Controls |
|-------|----------|
| People and policy | Train staff; prohibit unauthorized data exports |
| Identity | MFA and least-privilege database permissions |
| Endpoints and systems | Patch devices, harden servers, restrict software |
| Network | Segment database systems; restrict allowed connections |
| Data | Encrypt appropriate information; safeguard the keys |
| Detection and recovery | Audit access, investigate anomalies, test backups |

---

## The Six Layers in Detail

### Layer 1: People and processes

- Realistic training on **phishing** and **sensitive data handling**.
- Access requests, terminations, and exceptions follow **defined processes**.
- **Management approval** for high-risk changes and privileged access.
- Practice **incident escalation**: staff know what to report, and to whom.
- Test whether employees can **apply** the rules, not just count training completions.

### Layer 2: Identity and access

- **Least privilege** and role-based permissions ([09-02](09-02-access-control-principles.md), [09-03](09-03-access-control-models.md)).
- Strong, preferably **phishing-resistant MFA** for high-risk accounts.
- **Separate** ordinary user activity from admin activity.
- Remove access promptly on job change or departure.
- Review privileged permissions and **service accounts** periodically.

### Layer 3: Endpoints and applications

- Supported operating systems; security updates on a **risk-based schedule**.
- Endpoint monitoring and malware protection (EDR).
- Remove unnecessary software, services, and **local admin rights**.
- Secure applications through configuration, testing, and **change control**.
- A tool only works if it's **deployed, updated, and monitored consistently**.

### Layer 4: Network and cloud

- **Segmentation** limits lateral movement ([05-05](05-05-segmentation-and-monitoring.md)).
- Restrict inbound **and outbound** traffic to documented business needs.
- In the cloud, configure **identity, storage permissions, and monitoring** carefully.
- **Shared responsibility:** the provider secures the platform; the customer remains responsible for its data and settings ([05-03](05-03-cloud-security-and-vpns.md)).
- Review remote access, third-party connections, and exposed services.

### Layer 5: Data protection

- **Classify** data by sensitivity, legal obligations, and business impact.
- Limit access to confidential data, **including copies and exports**.
- Encrypt **in transit and at rest** where appropriate.
- **Protect keys and secrets.** Encrypted data is unsafe when the keys are exposed.
- Set **retention and secure disposal** rules so unneeded sensitive data doesn't pile up.

### Layer 6: Monitoring, response, and recovery

- Collect useful logs from critical systems and **protect their integrity**.
- Alert on meaningful events and define **who reviews them**.
- Maintain procedures for investigation, escalation, containment, and communication.
- Keep backups protected (offline or immutable copies) and **regularly test restoration**.
- Measure **detection time, response time**, and recovery-exercise success.

---

## Scenario Walkthrough: Phishing to Data Theft

| Attack step | Layer that can interrupt or limit it |
|-------------|--------------------------------------|
| Attacker steals a password through a phishing site | **People:** training and easy reporting; **Identity:** phishing-resistant MFA makes the stolen password useless |
| Attacker attempts sign-in | **Identity:** MFA and **conditional access** block risky sign-ins (new country, unmanaged device) |
| Attacker browses files | **Identity:** least privilege limits which files the account can open |
| Attacker bulk-downloads data | **Detection:** alert on unusual download volume or login behavior; **Data:** DLP blocks export of labeled data |
| Incident confirmed | **Response:** disable the account, revoke sessions, investigate, notify stakeholders; **Recovery:** restore anything altered |

> **Each layer adds another chance to interrupt or limit the incident.** Back to the opening question: changing the password is one corrective step, not a strategy.

---

## Quick Reference

| Layer | Representative controls |
|-------|------------------------|
| 1 People and processes | Training, approvals, escalation |
| 2 Identity and access | MFA, least privilege, separate admin accounts |
| 3 Endpoints and apps | Patching, EDR, hardening, change control |
| 4 Network and cloud | Segmentation, egress filtering, cloud configuration |
| 5 Data | Classification, encryption, key management, retention |
| 6 Monitor / respond / recover | Logs, alerts, IR procedures, tested backups |

## Common Mistakes

- Stacking layers that share one point of failure (the same admin credential everywhere).
- Investing only in prevention, with no detection or recovery.
- Forgetting outbound (egress) filtering.
- Encrypting data but storing the keys beside it.
- Assuming the cloud provider handles customer-side configuration.

---

> **Exercises:** [10 · Security Controls exercises](../02-exercises/10-security-controls-exe.md) · **Project:** [12 · Capstone: Security Program for a Small Organization](../04-projects/12-capstone-security-program/README.md)

---

⬅️ Previous: [10-01: What Is a Control? Classification by Nature & Function](10-01-control-classification.md)
➡️ Next: [10-03: Control Effectiveness, Ownership & Selection](10-03-control-effectiveness-and-selection.md)
