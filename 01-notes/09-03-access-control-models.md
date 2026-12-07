# 09-03: Access Control Models: DAC, MAC, RBAC & ABAC

An **access control model** is the logic a system uses to make allow/deny decisions. There are four classic models. **Real organizations often combine ideas** from several rather than choosing just one.

| Model | Who decides? | One-line summary |
|-------|--------------|------------------|
| **DAC** (Discretionary) | The **resource owner** | "It's my folder; I'll share it." |
| **MAC** (Mandatory) | **Central policy** via labels and clearances | "Your clearance must dominate the label." |
| **RBAC** (Role-Based) | Permissions attached to **roles** | "You're in the Payroll role, so you get payroll permissions." |
| **ABAC** (Attribute-Based) | A policy over **attributes** of user, resource, action, and context | "Allow if dept = X, course assigned, device compliant, account active." |

---

## DAC: Discretionary Access Control

The **owner** (or an authorized user) decides who gets access.

- Example: the owner of a shared cloud folder grants a coworker **view** or **edit**. Classic Unix file permissions (`chmod`) and Windows NTFS ACLs are DAC.
- **Advantage:** flexible sharing and easy collaboration.
- **Risk:** users **overshare**, misunderstand permissions, create "anyone with the link" shares, or leave old collaborators on lists. The payroll file in [09-01](09-01-iaaa.md) is a DAC failure.
- **Management response:** safe **sharing defaults**, training, **data classification**, and periodic sharing reviews.

---

## MAC: Mandatory Access Control

**Centrally enforced rules**, usually tied to **security labels** (classifications) on objects and **clearances** on subjects.

- An individual document owner **cannot override** centrally defined classification restrictions.
- Example: a resource labeled **Secret** can be read only by subjects cleared to **Secret or higher**, with need-to-know (compartments). The **Bell–LaPadula** model formalizes this for confidentiality: *no read up, no write down*. SELinux brings MAC ideas to Linux.
- **Advantage:** strong, consistent enforcement for highly sensitive environments (military, intelligence).
- **Trade-off:** less flexible; higher administrative effort to label everything.

---

## RBAC: Role-Based Access Control

Permissions are grouped into **roles** that reflect job functions; users are assigned roles.

```text
 Users ──assigned──► Roles ──granted──► Permissions
 alice ─────────────► Faculty ──────────► read roster, enter grades
 bob ───────────────► Registrar ────────► manage academic records
```

- **Advantage:** easier **onboarding, role changes, and auditing**; consistent permissions at scale. Ask "what can Faculty do?" once, not once per person.
- **Risk:** **role explosion** (hundreds of near-duplicate roles) or **overly broad roles** that undermine least privilege.

### University RBAC example

| Role | Permissions |
|------|-------------|
| Student | View **own** grades; register for eligible classes |
| Faculty | View rosters; enter grades for **assigned** courses |
| Registrar | Administer approved academic-record processes |
| HR Specialist | Authorized employee information, **not** academic grades |
| IT Administrator | Maintain infrastructure **without** routine business authorization to inspect sensitive data |

> Job title alone may not capture every restriction. Notice the words **own** and **assigned**: plain RBAC can't express them. That's where ABAC comes in.

---

## ABAC: Attribute-Based Access Control

Evaluates **attributes and conditions** instead of relying only on a fixed role.

| Attribute type | Examples |
|----------------|----------|
| **User** | Department, employment status, assigned courses, clearance |
| **Resource** | Classification, record owner, business unit, sensitivity |
| **Action** | Read, edit, approve, export |
| **Context** | Device compliance, time, location, risk score |

Example policy:

```text
ALLOW edit ON gradebook
  IF user.role == "Faculty"
 AND resource.course IN user.assigned_courses
 AND user.status == "active"
 AND context.device_managed == true
```

- **Advantage:** fine-grained, context-aware decisions; underpins **zero trust** and cloud conditional-access policies.
- **Risk:** policies get complex and harder to audit ("why was this allowed?").

---

## RBAC vs. ABAC

| | RBAC | ABAC |
|---|---|---|
| Asks | Does this person have the approved **role**? | Does this request satisfy the relevant **attributes and conditions**? |
| Rule | "Faculty may access the grading application." | "Faculty may update records only for **their assigned courses** while the account is **active**." |
| Strength | Simple, auditable at scale | Precise, contextual |
| Weakness | Coarse; role explosion | Complex to design and audit |

**Combined design:** use **roles for broad access** and **attributes for precise restrictions**.

---

## Quick Check: Which Model?

| # | Scenario | Model |
|---|----------|-------|
| 1 | A document owner chooses which colleagues may open a shared folder | **DAC**: the owner grants access |
| 2 | System policy blocks a user from opening a document because of its classification | **MAC**: central labels and clearances decide |
| 3 | New employees automatically receive permissions attached to the Sales role | **RBAC**: permissions flow from the role |
| 4 | A professor may enter grades only for classes currently assigned to them | **ABAC**: assignment attributes restrict access |

> Nuance: #4 usually **combines** an RBAC "Faculty" role with ABAC assignment checks.

---

## Quick Reference

| Model | Decided by | Strength | Weakness |
|-------|-----------|----------|----------|
| DAC | Owner | Flexible | Oversharing |
| MAC | Central labels | Consistent, strong | Rigid, admin-heavy |
| RBAC | Roles | Scales, auditable | Role explosion |
| ABAC | Attributes + context | Precise | Complex |

## Common Mistakes

- Confusing MAC (Mandatory Access Control) with a MAC address or a Message Authentication Code.
- Assuming RBAC alone can express "own records" or "assigned courses."
- Picking one model dogmatically; most real systems are hybrids.
- Building a new role for every individual (role explosion).

---

> **Exercises:** [09 · Access Control exercises](../02-exercises/09-access-control-exe.md) · **Project:** [10 · Access-Control Policy Engine](../04-projects/10-access-control-engine/README.md)

---

⬅️ Previous: [09-02: Access Control Principles](09-02-access-control-principles.md)
➡️ Next: [09-04: Access Matrix, Identity Lifecycle & Privileged Access](09-04-identity-lifecycle-and-privileged-access.md)
