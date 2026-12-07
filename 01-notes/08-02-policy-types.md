# 08-02: Policy Types: EISP, ISSP & SysSP

Policies operate at different levels of an organization. Large organizations maintain **several layers** of policy rather than one giant document. A common way to organize them is by **scope**: enterprise-wide, issue-specific, or system-specific. (The acronyms come from Whitman and Mattord's information security management texts; the important idea is the **level of scope**.)

```text
                 ┌──────────────────────────────────────┐
                 │  EISP: Enterprise Information        │  one per organization
                 │        Security Policy               │  "the constitution"
                 └──────────────────┬───────────────────┘
                     gives authority to
         ┌─────────────────────┼─────────────────────┐
┌────────▼────────┐  ┌─────────▼────────┐  ┌─────────▼────────┐
│ ISSP: Acceptable│  │ ISSP: Remote work│  │ ISSP: AI use …   │   one per issue
│ Use             │  │                  │  │                  │
└─────────────────┘  └──────────────────┘  └──────────────────┘
┌─────────────────┐  ┌──────────────────┐
│ SysSP: Payroll  │  │ SysSP: Firewall  │  …                       one per system
│ database        │  │ configuration    │
└─────────────────┘  └──────────────────┘
```

---

## Enterprise Information Security Policy (EISP)

**High-level security direction for the entire organization.** It's often short, and it's similar to a **constitution** for the security program. An EISP:

- states the organization's **commitment** to protecting information;
- establishes **security objectives and guiding principles**;
- assigns major **responsibilities** to leadership, security, data owners, users, and IT;
- defines general **compliance and enforcement** expectations;
- provides **authority** for more detailed policies, standards, and procedures.

It should **not** contain every technical rule. Typical EISP statements:

> "The organization will maintain an enterprise-wide information security program."
> "All employees are responsible for protecting organizational information."

---

## Issue-Specific Security Policy (ISSP)

Rules for **a particular security issue or technology**. These connect to everyday behavior, so they're the policies employees and students actually meet.

| ISSP | Covers |
|------|--------|
| **Acceptable Use Policy (AUP)** | Appropriate use of organizational systems and networks |
| **Remote Work Policy** | Requirements for working outside organizational facilities |
| **BYOD Policy** | Rules for personally owned devices: enrollment, data separation, remote wipe |
| **Email and Messaging Policy** | Acceptable communication and handling of sensitive information |
| **AI Use Policy** | Rules for generative AI and other AI services (see [08-04](08-04-policy-lifecycle-and-ai-policy.md)) |
| **Social Media Policy** | Public communication and organizational information |
| **Password / Authentication Policy** | Credential protection and MFA expectations |
| **Data Classification and Handling** | Labels (Public, Internal, Confidential, Restricted) and how each is stored, shared, and destroyed |

Typical ISSP statements:

> "Personal devices may access company email only if mobile device management is enabled."
> "Employees must not upload confidential customer data to public generative AI tools."

---

## System-Specific Security Policy (SysSP)

Requirements for **a particular system, platform, or technical environment**. A SysSP:

- may define who can **administer** a server or database;
- may specify **logging, configuration, backup, patching, or access-control** requirements;
- may define **approved protocols, ports, services**, or security settings;
- often supports **technical administrators** who need detailed direction;
- must stay **aligned** with the EISP and relevant ISSPs.

SysSPs come in two flavors: **managerial guidance** (who may do what with the system) and **technical specifications**, such as access control lists or configuration baselines. Managers don't need every configuration detail, but they must ensure system-level rules support business and policy requirements.

> "Database administrators must enable audit logging on production databases."
> "Only the payroll-admin group may modify payroll tables; all changes require a ticket."

---

## Comparing the Three

| | EISP | ISSP | SysSP |
|---|---|---|---|
| Scope | Whole organization | One issue or technology | One system or environment |
| Audience | Everyone | Users affected by the issue | Administrators, system owners |
| Detail | Low; principles and authority | Medium; specific behaviors | High; technical settings |
| Change rate | Rare | Periodic (new tech, new risks) | Frequent (as systems change) |
| Approved by | Senior leadership / board | Senior management, CISO | System owner, CISO |

---

## Classify These Statements

| Statement | Type |
|-----------|------|
| "All employees are responsible for protecting organizational information." | **EISP** |
| "Personal devices may access company email only if MDM is enabled." | **ISSP** (BYOD) |
| "Database administrators must enable audit logging on production databases." | **SysSP** |
| "Employees must not upload confidential customer data to public generative AI tools." | **ISSP** (AI use) |
| "The organization will maintain an enterprise-wide information security program." | **EISP** |

The categories overlap in practice; don't get stuck on acronyms. Ask: **is this about the whole organization, one issue, or one system?**

---

## Quick Reference

| Type | One-line description |
|------|----------------------|
| EISP | Organization-wide direction, principles, authority |
| ISSP | Rules for one issue: AUP, BYOD, remote work, AI, email |
| SysSP | Rules and settings for one system |

## Common Mistakes

- Stuffing technical rules into the EISP.
- Writing an ISSP that contradicts the EISP or another ISSP.
- Letting SysSPs drift out of alignment as systems change.
- Treating "BYOD" or "AI" as one-off memos instead of maintained ISSPs.

---

> **Exercises:** [08 · Security Policies exercises](../02-exercises/08-security-policies-exe.md) · **Project:** [11 · Security Policy Suite](../04-projects/11-security-policy-suite/README.md)

---

⬅️ Previous: [08-01: Policy Foundations & the Document Hierarchy](08-01-policy-foundations.md)
➡️ Next: [08-03: Writing an Effective Policy](08-03-writing-effective-policies.md)
