# 09-02: Access Control Principles

Before choosing a model or a product, an organization needs **principles** that guide every access decision. These principles show up in every framework (NIST SP 800-53's AC family, ISO 27001 Annex A, CIS Controls) and in nearly every exam on access control.

---

## Principle 1: Least Privilege

**Users and systems receive only the minimum access needed to perform approved tasks.**

- A marketing employee shouldn't normally modify payroll; a student shouldn't see another student's records.
- Least privilege **limits the blast radius** of account compromise, human error, and insider misuse. A phished account with read access to one folder is a far smaller incident than a phished domain administrator.
- Remove permissions once they're no longer justified. **Convenience alone isn't a justification.**

> Applies to **non-human** identities too: a backup service account needs read access to the data and write access to the backup target, not domain-admin rights.

---

## Principle 2: Need-to-Know

**Access to sensitive information only when it's necessary for a legitimate work responsibility.**

- Need-to-know **narrows access within broader roles**. Belonging to an authorized department doesn't by itself justify access to an entire database.
- Example: an HR employee processing **benefits** doesn't automatically need every **disciplinary** record.

| | Least privilege | Need-to-know |
|---|---|---|
| Focus | **Permissions/capabilities** (what actions) | **Information** (which data) |
| Example | Read-only, not admin | Only the records for your assigned cases |

They work together: least privilege limits *what you can do*; need-to-know limits *what you can see*.

---

## Principle 3: Separation of Duties (SoD)

**Divide sensitive processes across multiple people or roles** so no single person can complete a high-risk action alone.

- The person who **creates** a vendor payment shouldn't also **approve and release** it.
- SoD reduces the opportunity for **fraud, unauthorized changes, and undetected mistakes**: fraud now requires **collusion**.
- Classic splits: request vs. approve; develop vs. deploy to production; administer the system vs. review its audit logs.

> [!TIP]
> **Small organizations** may not have enough staff to separate every duty. Use **compensating controls**: independent after-the-fact review, enhanced logging, mandatory vacations, or approval by an owner outside the process.

---

## Other Useful Principles

| Principle | Meaning |
|-----------|---------|
| **Default deny** (implicit deny) | Don't grant access unless a rule **explicitly permits** it, the same logic as a firewall's final rule ([05-02](05-02-firewalls.md)) |
| **Periodic review** (recertification) | Confirm each permission is still necessary and appropriate |
| **Time-limited access** | Grant elevated permissions only for an approved window (**just-in-time**) |
| **Defense in depth** | Combine identity controls with network, device, data, and monitoring controls ([10-02](10-02-defense-in-depth-layers.md)) |
| **Accountability / ownership** | Assign **named owners** to approve and review sensitive access |

---

## Mini Scenario: Access After a Job Change

> An employee moves from **HR** to **Student Services** but keeps access to employee **medical and payroll** information.

| Question | Answer |
|----------|--------|
| Which principle is violated? | **Least privilege** (and need-to-know): the old access is no longer justified |
| Which management process should have prevented it? | The **mover** step of the joiner–mover–leaver lifecycle, plus **periodic access review** ([09-04](09-04-identity-lifecycle-and-privileged-access.md)) |
| Who approves and removes? | The **new manager / data owner** approves new access; **IAM/IT executes** removal of the old access when HR records the transfer |

This pattern, people accumulating access as they move around, is called **privilege creep**. It's one of the most common audit findings.

---

## Quick Reference

| Principle | One line |
|-----------|----------|
| Least privilege | Minimum permissions needed |
| Need-to-know | Minimum information needed |
| Separation of duties | No one person completes a sensitive process alone |
| Default deny | No rule, no access |
| Periodic review | Re-justify permissions on a schedule |
| Time-limited | Elevation expires |

## Common Mistakes

- Granting broad access "just in case" or "to save tickets."
- Treating department membership as need-to-know.
- Letting one person request, approve, *and* execute payments.
- Never removing old access after a role change (privilege creep).
- Making admin rights permanent when they're needed only occasionally.

---

> **Exercises:** [09 · Access Control exercises](../02-exercises/09-access-control-exe.md) · **Project:** [10 · Access-Control Policy Engine](../04-projects/10-access-control-engine/README.md)

---

⬅️ Previous: [09-01: Identification, Authentication, Authorization & Accountability](09-01-iaaa.md)
➡️ Next: [09-03: Access Control Models: DAC, MAC, RBAC & ABAC](09-03-access-control-models.md)
