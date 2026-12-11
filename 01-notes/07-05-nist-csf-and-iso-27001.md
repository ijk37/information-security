# 07-05: NIST CSF 2.0 & ISO/IEC 27001

A **framework** gives an organization a common structure and vocabulary for managing security, so the program doesn't depend only on individual experience. It supports communication among technical teams, managers, executives, auditors, customers, and partners. Frameworks are **not magic checklists**: organizations still tailor them to their size, industry, technology, and risk. Two matter most for this course: **NIST CSF 2.0** and **ISO/IEC 27001:2022**.

---

## NIST Cybersecurity Framework (CSF) 2.0

Published by the US National Institute of Standards and Technology in **February 2024** (version 1.0 was 2014), CSF 2.0 helps organizations of any size and sector **understand, assess, prioritize, and communicate** cybersecurity risk.

- The **CSF Core** is organized into **six Functions**, which divide into **22 Categories** and **106 Subcategories** (specific outcomes).
- CSF 2.0 **added GOVERN** as a new core Function, making cybersecurity risk governance and its link to enterprise risk management explicit.
- The Functions work **concurrently and continuously**, not as a one-time sequence.
- The CSF describes **outcomes**, the "what," and leaves organizations flexibility in **how** to achieve them.

```text
                    ┌──────────────────────────┐
                    │         GOVERN           │   (at the center: strategy, roles,
                    │  direction · oversight   │    policy, supply-chain risk)
                    └──────────────────────────┘
       IDENTIFY ──► PROTECT ──► DETECT ──► RESPOND ──► RECOVER
       understand   safeguard   discover   contain &   restore &
       the risk     assets      events     manage      improve
```

### The six Functions

| Function | Purpose | Example outcomes and activities |
|----------|---------|----------------------------------|
| **GOVERN (GV)** | Establish and monitor the risk-management **strategy, expectations, and policy** | Organizational context, risk strategy, **roles and responsibilities**, policy, oversight, **cybersecurity supply-chain risk management**. *Who is accountable? What are our priorities? What laws apply?* |
| **IDENTIFY (ID)** | **Understand** current cybersecurity risks | **Asset management**, risk assessment, improvement. *Which systems and data are most critical?* If you don't know what you have, you can't protect it |
| **PROTECT (PR)** | Use **safeguards** to manage risk | Identity management, access control, awareness and training, data security, platform security, infrastructure resilience; e.g. **MFA** cuts the chance stolen credentials work |
| **DETECT (DE)** | **Find and analyze** possible attacks and compromises | Continuous monitoring, **adverse-event analysis**: SIEM alerts, EDR, unusual logins. Tools need staff and escalation paths |
| **RESPOND (RS)** | **Take action** on a detected incident | Incident management, analysis, **communication and reporting**, mitigation. *Who can disconnect a critical system? Who talks to customers and regulators?* |
| **RECOVER (RC)** | **Restore** assets and operations | Recovery plan execution, communication; backups protected, isolated, **and tested** |

### Tiers and Profiles

| Tool | Purpose |
|------|---------|
| **Organizational Profiles** | A **Current Profile** (where we are) and a **Target Profile** (where we want to be); the gap drives the improvement plan |
| **Tiers** (1 Partial → 2 Risk-Informed → 3 Repeatable → 4 Adaptive) | Describe the rigor of the organization's risk governance and management practices |

> These Functions aren't isolated departments. GOVERN and IDENTIFY shape what an organization chooses to protect; DETECT, RESPOND, and RECOVER become most visible during an incident. **NIST SP 800-61r3** maps incident response onto exactly these functions (see [06-03](06-03-incident-response-process.md)).

---

## ISO/IEC 27001:2022

An **international standard** that specifies requirements for an **Information Security Management System (ISMS)**: a structured management system for **establishing, implementing, maintaining, and continually improving** information security.

- **Risk-based:** the organization identifies information security risks and selects treatments and controls.
- Emphasizes **people, processes, policies, technology, leadership, and continual improvement**, not just technical controls.
- Organizations can implement it **without certification**, or seek **certification** from an accredited certification body (audited regularly).

### Management logic (clauses 4–10)

| Clause | Requirement |
|--------|-------------|
| 4 Context | Understand the organization, interested parties, and ISMS scope |
| 5 Leadership | Leadership commitment, **information security policy**, roles and responsibilities |
| 6 Planning | **Assess risks and plan risk treatment**; set security objectives |
| 7 Support | Resources, competence, **awareness**, communication, **documented information** |
| 8 Operation | Operate the security processes and controls; perform risk treatment |
| 9 Performance evaluation | **Monitoring, measurement, internal audit, management review** |
| 10 Improvement | Correct nonconformities and **continually improve** |

This follows the **Plan–Do–Check–Act (PDCA)** cycle: understand → plan → implement → evaluate → improve, which is why ISO 27001 fits a course on *managing* information security so well.

**Annex A** lists **93 reference controls** in four themes (**Organizational 37, People 8, Physical 14, Technological 34**). A **Statement of Applicability (SoA)** records which controls apply, which are excluded, and why. **ISO/IEC 27002** gives implementation guidance for each control.

---

## NIST CSF 2.0 vs. ISO/IEC 27001

| | NIST CSF 2.0 | ISO/IEC 27001:2022 |
|---|---|---|
| Type | Voluntary, flexible **risk framework** and common language | Formal **requirements** for an ISMS |
| Structure | Six Functions and cybersecurity **outcomes** | Management-system clauses + Annex A controls |
| Strength | Assessing current vs target posture, prioritizing, communicating | Processes, risk treatment, documentation, **audits**, management review, continual improvement |
| Certification | No | **Yes** (accredited third-party audit) |
| Origin | US (NIST), used worldwide | International (ISO/IEC) |

They're **not mutually exclusive**. An organization might use NIST CSF to organize and communicate cybersecurity outcomes while using ISO/IEC 27001 to structure its broader ISMS and earn certification customers ask for. Avoid saying one is "better"; they serve different purposes.

> Other frameworks you'll meet: **NIST SP 800-53** (control catalog, see [10-04](10-04-control-frameworks-and-planning.md)), **CIS Critical Security Controls** (a prioritized list of 18 safeguard groups), **COBIT** (IT governance), and sector rules such as **HIPAA**, **PCI DSS**, and **GDPR**.

---

## Key Takeaways for Module 07

- Governance connects security to **business objectives, accountability, and decisions**.
- Board and executives oversee; the CISO coordinates; **data owners decide**; custodians implement.
- Risk management starts with **assets, threats, vulnerabilities, likelihood, and impact**.
- Qualitative methods prioritize; quantitative methods (**SLE, ARO, ALE**) estimate financial exposure.
- Management can **avoid, transfer, mitigate, or accept**, and must document residual-risk decisions.
- **NIST CSF 2.0** organizes security into Govern, Identify, Protect, Detect, Respond, Recover; **ISO/IEC 27001** provides a certifiable, risk-based management system.

Information security is a **continuous management process** based on business objectives and risk, not a collection of isolated technical tools.

---

## Quick Reference

| Item | Fact |
|------|------|
| CSF 2.0 released | February 2024 |
| Six Functions | GV, ID, PR, DE, RS, RC |
| New in 2.0 | **GOVERN** |
| Profiles | Current vs Target, and the gap drives the plan |
| ISO 27001 | ISMS requirements; certifiable; PDCA |
| Annex A (2022) | 93 controls in 4 themes |
| SoA | Statement of Applicability |

## Common Mistakes

- Listing CSF 2.0 with five Functions. That's CSF 1.1; **2.0 has six** (GOVERN added).
- Treating CSF Functions as a strict sequence. They run concurrently.
- Calling NIST CSF certifiable. **ISO/IEC 27001** is certifiable; CSF isn't.
- Thinking ISO 27001 is just a list of technical controls. It's a **management system**.

---

> **Exercises:** [07 · Governance & Risk exercises](../02-exercises/07-governance-risk-exe.md)

---

⬅️ Previous: [07-04: Risk Treatment, Residual Risk & Appetite](07-04-risk-treatment.md)
➡️ Next: [08-01: Policy Foundations & the Document Hierarchy](08-01-policy-foundations.md)
