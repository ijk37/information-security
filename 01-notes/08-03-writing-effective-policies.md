# 08-03: Writing an Effective Policy

A good policy is **clear, realistic, enforceable, and maintainable**. The quality of the wording matters because wording affects both behavior and enforcement. This lesson gives you a seven-part template, shows bad and improved examples, and ends with a checklist you can use to review any policy.

---

## Seven Core Components

| # | Component | Question it answers |
|---|-----------|---------------------|
| 1 | **Purpose** | Why does the policy exist? |
| 2 | **Scope** | Who and what does it apply to? |
| 3 | **Policy statements** | What is required, allowed, or prohibited? |
| 4 | **Roles and responsibilities** | Who must do what? |
| 5 | **Exceptions** | How are legitimate exceptions requested and approved? |
| 6 | **Enforcement** | What happens when the policy is violated? |
| 7 | **Review and maintenance** | Who reviews it, and how often? |

Include all seven and you already have the structure of a usable policy.

### 1. Purpose

Explain the **business and security reason**, short and understandable, linked to a business need, risk, or compliance objective. Keep technical detail out.

> "The purpose of this policy is to reduce the risk of unauthorized access to organizational systems and data."

Policies are easier to accept when people understand **why**, not just "because IT says so."

### 2. Scope

Define **who** (employees, contractors, students, vendors, third parties) and **what** (systems, data, devices, locations, activities). Say explicitly whether **remote workers** and **personally owned devices** are included. Avoid vague wording like "applies when necessary." If contractors aren't named, can they ignore the policy?

### 3. Policy statements

Write rules that are clear enough to **follow and enforce**:

- Use direct language: **must, shall, must not, is required**.
- Avoid undefined words such as *strong, appropriate, reasonable, secure*, or define them in a standard.
- **Separate mandatory requirements from recommendations.**
- Focus on **behavior and outcomes**, not unnecessary technical detail.
- Make each requirement **realistic** and capable of being **monitored or verified**.

### 4. Roles and responsibilities

Roles should line up with the **governance structure** from [07-01](07-01-security-governance.md):

| Role | Typical responsibility in a policy |
|------|------------------------------------|
| Senior management | Approves the policy; provides authority |
| CISO / security team | Maintains the policy; monitors compliance |
| Data owners | Approve access to sensitive information |
| Managers | Ensure their staff follow the policy |
| Users | Protect credentials; report incidents |
| IT staff | Implement supporting technical controls |

### 5. Exceptions

Unusual business needs happen, but an exception mustn't mean "ignore the policy when inconvenient." A sound exception process requires:

- a **documented business justification**;
- an **evaluation of the risk** the exception creates;
- approval by an **authorized role**;
- a **time limit** and periodic review;
- **compensating controls** where needed.

> Example: a legacy system can't support MFA. A temporary exception is approved **with** network restrictions, extra monitoring, and a retirement date.

### 6. Enforcement

A policy without enforcement has little practical value. Consequences can include coaching, retraining, access restriction, disciplinary action, or termination in serious cases. Enforcement must be **consistent** and **supported by management**; security, HR, legal, and management may all play a part. Don't create rules you're unwilling or unable to enforce. If senior executives may ignore a rule everyone else must follow, governance and trust collapse.

### 7. Review and maintenance

Review on a **defined schedule** (often annually) and when **triggers** occur: new technology, incidents, audits, legal changes, mergers, or new business processes. Document revisions, approvals, and effective dates, and **retire** obsolete policies rather than leaving conflicting rules in place. A policy written five years ago may say nothing about cloud services, remote work, or generative AI.

---

## Bad vs. Improved Policies

### Bad example #1

> "Employees should use strong passwords."

| Problem | Why |
|---------|-----|
| "should" | Sounds optional |
| "strong" | Undefined |
| No scope | Which systems? Which people? |
| No measurable standard | Nothing to audit |
| Hard to enforce | The requirement is ambiguous |

### Improved

| Layer | Text |
|-------|------|
| **Policy statement** | "Users must protect organizational account credentials and must not share passwords with any other person." |
| **Supporting standard** | "Passwords must contain at least 12 characters, and MFA is required for privileged and remote-access accounts." |
| **Supporting procedure** | "The service desk follows the approved identity-verification process before resetting credentials." |

The policy stays stable while the standard and procedure change with technology. That's the hierarchy from [08-01](08-01-policy-foundations.md) at work.

### Bad example #2

> "Employees may use personal devices if they are secure."

It leaves every important decision undefined: What does "secure" mean? **Who** decides? **What data** can the device reach? What happens if it's **lost**? Can the organization **remotely wipe** company data? A workable BYOD policy names the required controls (enrollment in MDM, OS updates, screen lock, encryption), the permitted data, reporting duties, and the remote-wipe scope.

---

## Policy Quality Checklist

Before approving a policy, ask:

- [ ] Is the business or security **purpose** clear?
- [ ] Is the **scope** clearly defined (people, systems, devices, locations)?
- [ ] Are mandatory requirements written in **unambiguous** language (*must / must not*)?
- [ ] Are **roles and responsibilities** assigned?
- [ ] Can the requirements be realistically **implemented and monitored**?
- [ ] Is there a defined **exception** and **enforcement** process?
- [ ] Does it **align** with risk, governance, and business objectives?
- [ ] Does it have an **owner**, a **version**, an **effective date**, and a **review date**?

---

## Quick Reference

| Component | Must include |
|-----------|--------------|
| Purpose | Business/security reason |
| Scope | Who + what, incl. contractors, remote, BYOD |
| Statements | *Must / must not*; measurable |
| Roles | Aligned with governance |
| Exceptions | Justified, risk-assessed, approved, time-limited, compensated |
| Enforcement | Consistent consequences |
| Review | Schedule + triggers + version history |

## Common Mistakes

- Vague adjectives ("strong," "appropriate") without a standard behind them.
- Scope that silently omits contractors or personal devices.
- Open-ended exceptions with no expiry.
- Writing rules management won't enforce.
- No owner or review date, so the policy quietly goes stale.

---

> **Exercises:** [08 · Security Policies exercises](../02-exercises/08-security-policies-exe.md) · **Project:** [11 · Security Policy Suite](../04-projects/11-security-policy-suite/README.md)

---

⬅️ Previous: [08-02: Policy Types: EISP, ISSP & SysSP](08-02-policy-types.md)
➡️ Next: [08-04: Policy Lifecycle & the AI-Use Case](08-04-policy-lifecycle-and-ai-policy.md)
