# 🚪 Project 10: Access-Control Engine

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_10-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 10">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) · **Module:** 09 Access Control & Identity · **Difficulty:** ⭐⭐⭐ · **Time:** 3 hours

---

## 🎯 Objective

Build a small **policy decision point**: the component that answers "may this user do this action on this resource, right now?" It combines **RBAC** (roles grant permissions) with **ABAC** (rules on user, resource and context attributes), applies **deny-overrides** and **default deny**, and explains every decision. Then use it to run two governance checks: **separation-of-duties** conflicts and an **access review** for leavers, dormant accounts and admins without MFA.

## 📚 Background

How `access_engine.py` decides a request, in order:

```text
1. RBAC   some role of the user must grant  action:resource_type   (otherwise DENY)
2. DENY   any matching deny rule wins, whatever else is true
3. ALLOW  some allow rule for this action/resource must have ALL its conditions true
4. otherwise DENY  (default deny; a missing attribute never counts as true)
```

Rules live in `policy.json` as data, not code. Each condition is `[left, operator, right]`; strings beginning `user.`, `resource.` or `context.` are looked up, anything else is a literal. Operators: `== != < <= > >= in not_in contains`.

The grade-editing rule is exactly the policy from [Exercise 09 Q6](../../02-exercises/09-access-control-exe.md):

```json
{"id": "faculty-edit-own-course", "effect": "allow", "action": "edit", "resource": "grade_record",
 "when": [["user.roles", "contains", "Faculty"],
          ["resource.course", "in", "user.assigned_courses"],
          ["user.status", "==", "active"],
          ["context.term_open", "==", true]]}
```

Read first: [09-02 Access-Control Principles](../../01-notes/09-02-access-control-principles.md), [09-03 Access-Control Models](../../01-notes/09-03-access-control-models.md) and [09-04 Identity Lifecycle & Privileged Access](../../01-notes/09-04-identity-lifecycle-and-privileged-access.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `access_engine.py` | `test`, `ask`, `sod`, `review` and `demo` subcommands |
| `policy.json` | roles, rules, SoD conflict pairs, users, resources, and 12 test requests with expected decisions |

## 🧩 Tasks

1. **Predict, then test.** Read the 12 `tests` in `policy.json` and write your expected decision for each *before* running `python access_engine.py test`.
2. **Ask your own questions:**
   ```bash
   python access_engine.py ask lee edit grade:CS101-0042 term_open=false device_managed=true
   python access_engine.py ask chen approve PAY-1001
   ```
   Why is chen allowed to approve PAY-1001 but not PAY-1003? Is the static SoD conflict for chen still a problem if the dynamic rule blocks self-approval?
3. **Governance checks:** run `sod` and `review`. For each finding, write the remediation (who does what, by when).
4. **Extend the policy** (edit `policy.json` only, no code changes):
    - Add a `Teaching Assistant` role that may **read** grades for assigned courses but never edit them.
    - Add a deny rule: no grade edits between 22:00 and 06:00 (use a `context.hour` attribute).
    - Add tests for both, with expected decisions, and make `test` pass.
5. **Break it on purpose:** delete the `user.status == active` condition from `faculty-edit-own-course`. Which test fails, and what real-world incident does that represent?

## ▶️ Expected output (`python access_engine.py demo`)

```text
== Test requests ==
result decision request
PASS   ALLOW    lee edit grade:CS101-0042  (Exercise 09 Q6 case 1)
               -> RBAC grants edit:grade_record; rule 'faculty-edit-own-course' satisfied
PASS   DENY     lee edit grade:CS205-0007  (Q6 case 2: not her course)
               -> rule 'faculty-edit-own-course' fails on resource.course in user.assigned_courses  (got "CS205")
PASS   DENY     park edit grade:MATH110-0113  (Q6 case 3: on leave)
               -> rule 'faculty-edit-own-course' fails on user.status == active  (got "inactive")
PASS   DENY     lee edit grade:CS101-0042  (Q6 case 4: term closed)
               -> rule 'faculty-edit-own-course' fails on context.term_open == true  (got false)
PASS   ALLOW    ortiz edit grade:CS101-0042  (registrar exception workflow)
PASS   DENY     lee edit grade:CS101-0042  (deny rule overrides the allow)
               -> deny rule 'deny-unmanaged-device-edits' matched: grades may only be changed from a managed device
PASS   DENY     lee read grade:CS205-0007  (need-to-know applies to reads too)
PASS   DENY     kim edit grade:CS205-0007  (leaver whose roles were never removed)
PASS   DENY     diaz approve PAY-1001  (no role grants approve:payment)
               -> RBAC: no role of diaz ['AP Clerk'] grants approve:payment
PASS   ALLOW    reyes approve PAY-1001  (within limit, entered by someone else)
PASS   DENY     reyes approve PAY-1002  (over the approval limit)
               -> rule 'approve-payment-within-limit' fails on resource.amount <= user.approval_limit  (got 12500)
PASS   DENY     chen approve PAY-1003  (dynamic SoD: cannot approve own entry)
               -> rule 'approve-payment-within-limit' fails on resource.entered_by != user.name  (got "chen")

12/12 test requests decided as expected

== SoD ==
  CONFLICT  chen   ['AP Clerk', 'AP Manager']: enter:payment + approve:payment -> one person could create and approve their own payment
  CONFLICT  chen   ['AP Clerk', 'AP Manager']: edit:vendor_master + approve:payment -> one person could add a fake vendor and approve payments to it
  CONFLICT  patel  ['IT Admin']: admin:server + admin:audit_log -> an admin who also controls the audit log could erase evidence of their own actions

== Review ==
Access review as of 2026-12-01 (dormant = no sign-in for 90+ days)
  park   INACTIVE   on leave: confirm access is suspended, not just unused
  kim    LEAVER     terminated but still holds ['Faculty']: remove all access now
  patel  DORMANT    active account unused for 182 days: disable or justify
  patel  NO-MFA     privileged account without MFA
```

(Some explanation lines are trimmed here; the script prints one for every request.) `test` exits with status 1 if any request is decided differently from its `expect` value, so it can run in CI.

## ✅ Checkpoints

- [ ] Your predictions for the 12 tests are written down first
- [ ] You can explain deny-overrides and default deny with an example from the output
- [ ] Your Task 4 additions pass their new tests without changing the Python code
- [ ] Each `sod` and `review` finding has a remediation with an owner and a date

## 📦 Deliverables

1. Your modified `policy.json` and the `test` output showing all tests pass.
2. A one-page access-review memo listing every finding and its remediation.

## 🚀 Extensions

- Add **time-bound** access: a `context.today` attribute and per-user `expires` dates for temporary grants.
- Log every decision (user, action, resource, decision, rule) as JSON lines: the audit trail behind *accountability*.
- Add **break-glass** access: an emergency rule that always allows but sets an `alert` flag for review.

---

<div align="center" markdown>

[← Previous: 09 · Quantitative Risk Register](../09-quantitative-risk-register/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 11 · Security Policy Suite →](../11-security-policy-suite/README.md)

</div>
