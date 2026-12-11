# 08-04: Policy Lifecycle & the AI-Use Case

Policies are **living management documents**, not one-time paperwork. They need planning, approval, communication, monitoring, and revision. This lesson walks the lifecycle and then applies everything in the module to a modern problem: **employees using generative AI**.

---

## The Security Policy Lifecycle

```text
 1. Identify the need ──► 2. Draft ──► 3. Review & approve ──► 4. Communicate & implement
          ▲                                                              │
          │                                                              ▼
 6. Review, update, or retire ◄──────────────────────── 5. Monitor & enforce
```

### Step 1: Identify the need

Policy development should start from a **real reason**:

- a **risk assessment** identifies unacceptable exposure;
- a **legal, regulatory, contractual, or audit** requirement creates an obligation;
- a **new technology** introduces a new category of risk;
- an **incident** reveals unclear responsibilities or inconsistent behavior;
- management wants to **standardize** practices.

Avoid writing policies only because "every company should have one."

### Step 2: Draft

Translate the need into clear requirements:

- identify the **policy owner** and stakeholders;
- gather governance, risk, **legal, HR, and technical** input;
- write in language employees understand;
- check each requirement is **realistically implementable**;
- avoid duplicating or **conflicting** with existing policies.

Drafting is **collaborative**: HR for employee issues, legal for compliance, IT for feasibility, business units for operational impact.

### Step 3: Review and approve

Stakeholders review for accuracy, feasibility, and business impact; legal or compliance checks regulatory language; IT confirms technical requirements are achievable. **Senior management or another authorized body formally approves** it, and it receives an **effective date and version number**. This step gives the policy **legitimacy**.

### Step 4: Communicate and implement

- **Publish** it somewhere accessible (a policy hidden on an intranet isn't enough).
- Provide **training** where people need help with new requirements.
- Update **standards, procedures, configurations, and workflows**.
- Require **acknowledgment** where appropriate.
- Give people **time and support** to comply before strict enforcement begins.

### Step 5: Monitor and enforce

Management needs **evidence** the policy works: logs, audit results, access records, **exception requests**, and incident data. Track repeated violations and areas of low compliance, and ask **why**:

| Cause of noncompliance | Fix |
|------------------------|-----|
| Behavior (people know but don't comply) | Training, consistent consequences |
| **Poor policy design** (unclear or unrealistic) | Rewrite the policy |
| Missing tools (no approved way to comply) | Provide the tools |

Noncompliance doesn't always mean careless employees. Sometimes the **policy itself** is the problem.

### Step 6: Review, update, or retire

Review periodically and after significant events; update when risks, technology, or processes change; remove requirements that no longer add value; **retire** replaced policies; keep **version history** so everyone knows which policy is current.

---

## Case: a Generative AI Use Policy

### The scenario

- Employees use AI tools to **draft emails, summarize documents, analyze data, and write code**.
- Some have **uploaded internal reports and customer information** into public AI services.
- Managers want the productivity benefits but worry about **confidentiality, accuracy, intellectual property, and compliance**.
- There is **no formal AI use policy**.

This isn't simply "ban AI" vs. "allow AI." It's **risk-based policy design**.

### Questions management must answer

| Question | Risk it addresses |
|----------|-------------------|
| Which AI tools are **approved** for organizational use? | Data sent to unvetted providers |
| What data may **never** be entered into public AI systems? | Confidentiality, privacy law, contracts |
| When is **human review** required before AI output is used? | Accuracy ("hallucinations"), liability |
| Can AI-generated **code** go into production systems? | Vulnerable or licensed code |
| Who verifies **accuracy** and protects **intellectual property**? | Accountability |
| How are **exceptions** requested and approved? | Legitimate edge cases |
| How are **violations** monitored and handled? | Enforcement |

A policy is a set of management decisions: technology creates the questions; management decides acceptable behavior.

### Sample policy statements

> 1. Employees **must** use only AI tools approved by the organization for business activities.
> 2. Confidential, restricted, regulated, or personally identifiable information **must not** be entered into unapproved public AI services.
> 3. Employees remain **responsible for verifying the accuracy** of AI-generated content before business use.
> 4. AI-generated code **must** undergo normal security review and testing before deployment.
> 5. Suspected disclosure of sensitive information through an AI service **must be reported immediately**.

These are examples, not a complete policy. A full version would add purpose, scope (including contractors), roles (who maintains the approved-tools list?), exceptions, enforcement, and a review cycle short enough to keep pace with the technology.

---

## Practice Activity: GreenTech Remote Work Policy

**GreenTech Solutions** has 300 employees; about **40% work remotely** at least three days a week. They access email, customer records, shared files, and internal apps from home, some on **personal laptops**, many over home or public Wi-Fi. A laptop with customer data was recently **lost**, and several remote employees have **clicked phishing links**. Management wants a clear policy without making remote work unnecessarily hard.

**Task:** write a one-sentence purpose; define scope; write at least five mandatory statements; assign three roles; define exceptions and one enforcement expectation; and explain **which risk each statement reduces**.

**Possible statements:**

| Statement | Risk reduced |
|-----------|--------------|
| Remote access must use approved authentication methods **and MFA** | Account takeover after phishing |
| Confidential company data must not be stored on unapproved personal devices | Data loss from unmanaged or lost devices |
| Lost or stolen devices used for company work must be **reported immediately** | Delayed response to exposure |
| Employees must use organization-approved cloud storage, not personal file-sharing accounts | Shadow IT, data leakage |
| Devices used for company work must run supported OSes with current security updates | Exploitation of known vulnerabilities |
| Suspected phishing or account compromise must be reported immediately | Dwell time |

**Debrief:** a good policy is more than a list of technologies. Every rule connects to a **risk, business need, or governance requirement**; rules are clear enough to follow; technical steps live in standards and procedures; and the policy is backed by **training, controls, monitoring, and enforcement**.

---

## Key Takeaways for Module 08

- Policies translate governance and risk decisions into organizational rules.
- Policies, standards, procedures, and guidelines serve different purposes.
- Policies can be enterprise-wide, issue-specific, or system-specific.
- Good policies define purpose, scope, requirements, responsibilities, exceptions, enforcement, and review.
- Policies must be communicated, implemented, monitored, enforced, and updated.
- **A policy is effective only when it influences real organizational behavior.**

---

## Quick Reference

| Stage or idea | Key point |
|---------------|-----------|
| 1 Identify the need | A real risk, obligation, new technology, or incident |
| 2 Draft | Owner plus HR, legal, IT, and business input; check feasibility |
| 3 Review and approve | Formal approval gives legitimacy; set an effective date and version |
| 4 Communicate and implement | Publish, train, update standards and procedures, collect acknowledgments |
| 5 Monitor and enforce | Gather evidence; find out *why* people don't comply |
| 6 Review, update, or retire | Scheduled and event-driven reviews; keep version history |
| AI-use policy | Approved tools, data that must never be entered, human review, code review, reporting |

## Common Mistakes

- Skipping approval, so the policy has no authority.
- Publishing without training or acknowledgment.
- Enforcing strictly from day one without a transition period.
- Blaming employees for noncompliance caused by an unrealistic policy.
- Writing an AI policy so broad it bans everything, which pushes usage underground.

---

> **Exercises:** [08 · Security Policies exercises](../02-exercises/08-security-policies-exe.md) · **Project:** [11 · Security Policy Suite](../04-projects/11-security-policy-suite/README.md)

---

⬅️ Previous: [08-03: Writing an Effective Policy](08-03-writing-effective-policies.md)
➡️ Next: [09-01: Identification, Authentication, Authorization & Accountability](09-01-iaaa.md)
