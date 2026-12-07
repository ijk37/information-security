# 08 · Exercises: Security Policies

> **Notes reference:** [08-01](../01-notes/08-01-policy-foundations.md) · [08-02](../01-notes/08-02-policy-types.md) · [08-03](../01-notes/08-03-writing-effective-policies.md) · [08-04](../01-notes/08-04-policy-lifecycle-and-ai-policy.md)

---

## Q1: Policy, standard, procedure, or guideline?

1. "All laptops must use full-disk encryption with AES-256."
2. "The organization protects information in proportion to its sensitivity and value."
3. "To report a phishing email: (1) click Report Phish in Outlook, (2) do not forward it, (3) delete it after the confirmation."
4. "Consider locking your screen when you step away, even briefly."
5. "Backups of production data must be retained for 35 days and tested quarterly."

**Solution**

```text
1. standard: specific, measurable, mandatory
2. policy: high-level management intent
3. procedure: step-by-step how-to
4. guideline: recommended, optional ("consider")
5. standard: measurable requirement supporting a backup policy
```

---

## Q2: EISP, ISSP, or SysSP?

1. "Only the payroll-admin group may modify payroll tables; all changes require a change ticket."
2. "Employees may use generative AI only through organization-approved tools."
3. "The CISO is responsible for maintaining the enterprise information security program."
4. "Personal phones may access email only after enrolling in mobile device management."
5. "The perimeter firewall must deny all inbound traffic except ports 443 and 25 to the DMZ."

**Solution**

```text
1. SysSP (one system)       2. ISSP (AI use)             3. EISP (enterprise-wide)
4. ISSP (BYOD)              5. SysSP (one system's configuration)
```

---

## Q3: Fix a bad policy

Rewrite this statement and explain each change:

> "Staff should keep company data secure when working from home."

**Solution**

Problems: "should" sounds optional; "secure" is undefined; no scope; nothing measurable; no responsibility named.

Improved **policy statements** (backed by standards):

> 1. Employees and contractors working remotely **must** access company systems only through the company VPN with **MFA**.
> 2. Confidential data **must not** be stored on personal devices or personal cloud accounts.
> 3. Lost or stolen devices used for company work **must** be reported to the Service Desk **within one hour**.

Then put the technical details (VPN client version, encryption settings) in a **standard** and the enrollment steps in a **procedure**.

---

## Q4: Find the missing components

A draft policy contains a title, a purpose statement, and six "must" statements. Using the seven-component template, what's missing?

**Solution**

Of the seven components (**Purpose, Scope, Policy statements, Roles and responsibilities, Exceptions, Enforcement, Review and maintenance**), it has only two. Missing:

- **Scope:** who and what it covers (contractors? personal devices? remote sites?)
- **Roles:** who approves, maintains, enforces, and complies
- **Exceptions:** how to request one, who approves, expiry, compensating controls
- **Enforcement:** consequences of violation
- **Review:** owner, version, effective date, next review date

---

## Q5: Evaluate an exception request

A lab manager asks for a **permanent** exception from the MFA requirement for a scientific instrument's control PC: "MFA slows us down."

Should it be approved as written? What would a sound exception look like?

**Solution**

**Not as written.** "Slows us down" is a convenience argument, and permanent exceptions are a red flag. A sound process asks:

- **Business justification:** is MFA *technically* impossible (vendor-locked OS) or just inconvenient?
- **Risk evaluation:** what can this PC reach? Is it on the general network?
- **Compensating controls:** isolate it on its own VLAN, allow access only from a jump host that *does* require MFA, add enhanced logging.
- **Approval** by the risk owner, not the requester.
- **Time limit** (e.g. 6 months) and review, with a plan to replace or upgrade the instrument software.

---

## Q6: The policy lifecycle

Put these in order and name each step: *train staff and require acknowledgment* · *a risk assessment shows customer data in personal cloud accounts* · *the CEO approves version 1.0 with an effective date* · *quarterly DLP reports show violations dropping* · *HR, legal, and IT draft the Cloud Storage Policy* · *the annual review retires a section about a discontinued service*.

**Solution**

```text
1. Identify the need        → risk assessment finds personal-cloud use
2. Draft                    → HR, legal, IT draft the policy
3. Review & approve         → CEO approves v1.0 + effective date
4. Communicate & implement  → training + acknowledgment
5. Monitor & enforce        → DLP reports
6. Review, update, retire   → annual review removes the obsolete section
```

---

## Q7: Draft AI-use policy statements

Write four policy statements for a generative-AI use policy at a hospital, and name the risk each addresses.

**Solution**

| Statement | Risk |
|-----------|------|
| Staff **must** use only AI tools approved by the Information Security Office. | Data sent to unvetted providers |
| Protected health information and other confidential data **must not** be entered into unapproved AI services. | HIPAA violation, confidentiality |
| AI-generated content used in clinical or patient communication **must** be reviewed by a qualified person, who remains accountable. | Inaccurate output ("hallucination"), patient safety |
| Suspected disclosure of sensitive data via an AI tool **must** be reported to the Privacy Office immediately. | Delayed breach response |

Each statement uses *must / must not*, names a responsible party where it matters, and maps to a specific risk.

---

⬅️ Previous: [07 · Exercises: Governance & Risk](07-governance-risk-exe.md)
➡️ Next: [09 · Exercises: Access Control & Identity](09-access-control-exe.md)
