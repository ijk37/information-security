# 08-01: Policy Foundations & the Document Hierarchy

Governance says **who is responsible** and what direction to take. Risk management says **what could go wrong** and which risks matter most. **Policies translate those decisions into rules people can follow and managers can enforce.**

```text
Governance ──► Risk ──► POLICY ──► Controls ──► Monitoring
(direction)   (what     (the rules   (make the   (are people
               matters)  we choose)   rules real)  following them?)
```

A policy shouldn't appear from nowhere. It exists because management has a goal, a risk, a legal requirement, or a business need.

---

## Why Security Policies Matter

> A policy is a **management decision made visible and repeatable**.

Without policies, security decisions become inconsistent:

- Different employees make different decisions about the same issue. (One manager allows personal USB drives, another bans them, a third has no opinion.)
- Managers don't know what behavior is expected or prohibited.
- Technical teams implement controls **without clear business direction**.
- Employees don't understand who is responsible for protecting information.
- The organization struggles to **demonstrate compliance** or **enforce consequences** after a violation.

---

## What Is an Information Security Policy?

A **formal statement of what an organization requires, allows, or prohibits** in order to protect information and systems. A policy:

- is **approved by management** and applies to a **defined** group of people, systems, or activities;
- explains **what** must be done and **who** is responsible;
- normally does **not** describe every technical step;
- creates the basis for **standards, procedures, training, enforcement, and audits**.

It isn't an IT memo. If something is important enough to be a policy, **management must support it**.

---

## Policies Are Not the Same as Controls

**The policy provides the requirement; controls make the requirement real.**

| Layer | Example |
|-------|---------|
| **Policy** | "Remote access to sensitive systems must use multi-factor authentication." |
| Technical control | The identity platform is configured to require MFA |
| Administrative control | Managers review remote-access privileges every quarter |
| Monitoring control | Security logs record failed and successful authentication attempts |

---

## A Policy Must Support the Business

A good policy protects important information **without making normal work unnecessarily difficult**. It reflects the organization's risk appetite and operational needs.

| Too strict | Too weak |
|------------|----------|
| Employees find **workarounds** or create shadow processes | Unacceptable risk left untreated |
| Rules ignored, so enforcement erodes | No basis for consequences |

Management balances **security, usability, cost, productivity, and compliance**. If a policy makes work nearly impossible, people won't follow it.

---

## The Policy Hierarchy

| Document | Answers | Mandatory? | Changes | Example (passwords) |
|----------|---------|------------|---------|---------------------|
| **Policy** | **What** must be done, and **why** | Yes | Rarely; stable, high-level | "Users must protect account credentials and must not share passwords." |
| **Standard** | **What specific rule** must be met | Yes | More often, as technology changes | "Passwords must be at least 15 characters; MFA required for privileged and remote accounts." |
| **Procedure** | **How**, step by step | Yes (for those performing it) | As systems and tools change | "Service desk: verify identity with the approved process, then reset via the admin console…" |
| **Guideline** | **What's recommended** | **No**; advisory | As needed | "Employees are encouraged to use the approved password manager." |

> **Policy says what and why; procedures explain how. Standards make the requirement measurable. Guidelines recommend.**

### Each layer, in a sentence

- **Policy:** broad enough to survive organizational change; specific enough that employees understand the expected behavior. If the password manager changes, the policy doesn't.
- **Standard:** turns vague expectations into **measurable, auditable** rules: "laptops must use full-disk encryption"; "admin accounts must use phishing-resistant MFA."
- **Procedure:** operational detail (forms, screens, system names, approvals), clear enough that another trained employee can follow it consistently: requesting a new account, reporting phishing, removing access when someone leaves.
- **Guideline:** flexible advice where one solution doesn't fit all: "avoid discussing confidential matters in public places."

> [!WARNING]
> Organizations must **clearly distinguish recommendations from requirements**. If a document says "should," is it mandatory? Ambiguous language ("should," "appropriate," "strong") creates enforcement problems.

---

## One Requirement Across Four Documents

| Document | Remote-access example |
|----------|----------------------|
| **Policy** | Remote access to sensitive systems must be protected. |
| **Standard** | MFA is required for all remote access to sensitive systems. |
| **Procedure** | The IT service desk follows defined steps to enroll a user in MFA. |
| **Guideline** | Employees should avoid accessing sensitive systems from public Wi-Fi whenever possible. |

The four documents are related, but each serves a different management purpose. Try building the same ladder for backups or mobile devices.

---

## Quick Reference

| Term | Key point |
|------|-----------|
| Policy | Management decision: what is required/prohibited, and who's responsible |
| Standard | Specific, mandatory, measurable rule |
| Procedure | Step-by-step how-to |
| Guideline | Recommended, flexible |
| Policy vs control | Requirement vs mechanism |

## Common Mistakes

- Writing technical settings (key lengths, vendor names) into the policy itself; they belong in standards.
- Treating guidelines as mandatory, or standards as optional.
- Using "should" where you mean "must."
- Writing policy with no management approval or business reason.

---

> **Exercises:** [08 · Security Policies exercises](../02-exercises/08-security-policies-exe.md)

---

⬅️ Previous: [07-05: NIST CSF 2.0 & ISO/IEC 27001](07-05-nist-csf-and-iso-27001.md)
➡️ Next: [08-02: Policy Types: EISP, ISSP & SysSP](08-02-policy-types.md)
