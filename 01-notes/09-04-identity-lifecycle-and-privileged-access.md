# 09-04: Access Matrix, Identity Lifecycle & Privileged Access

Models and principles are only half the job. Managers must also **govern** access over time: documenting who has what, adjusting it as people join, move, and leave, protecting the most powerful accounts, and reviewing everything regularly.

---

## The Access Control Matrix

An access control matrix documents **who can perform which actions on which resources**.

- **Rows:** roles or users. **Columns:** information assets or systems.
- **Cells:** a permission such as **None, Read, Edit, Approve, Admin**.
- It reveals **overprivileged roles, conflicting duties**, and **undocumented access**.
- It should reflect **business need and approved policy**, not just what the software currently allows.

### Example: a university

| Role ↓ / Resource → | Own grades | Assigned course grades | Academic records | Payroll | HR records | System config |
|---|---|---|---|---|---|---|
| **Student** | Read | None | None | None | None | None |
| **Faculty** | — | Read/Edit | None | None | None | None |
| **Registrar** | — | Read | Approved operations | None | None | None |
| **HR Specialist** | — | None | None | None | Read/Edit (approved) | None |
| **Payroll Clerk** | — | None | None | Edit (prepare) | Read (pay fields) | None |
| **Payroll Approver** | — | None | None | **Approve** | None | None |
| **IT Operations** | — | None | None | None | None | **Admin** |

> Two design points. **Payroll Clerk** prepares and **Payroll Approver** approves: separation of duties is visible in the matrix. **IT Operations** administers the platform but has **no routine access to business content**. Infrastructure administration isn't permission to read private data.

Storing the matrix **by column** gives an **access control list (ACL)** per resource; storing it **by row** gives a **capability list** per subject.

---

## The Identity Lifecycle: Joiner–Mover–Leaver (JML)

```text
  JOINER ─────────────► MOVER ─────────────► LEAVER
  verify identity        change dept/job/      disable promptly,
  manager approval       project → ADD new     revoke sessions & keys,
  initial role access    and REMOVE old        recover devices
          ▲                                          │
          └──────── periodic certification ──────────┘
```

| Stage | Required actions |
|-------|------------------|
| **Joiner** | Verify identity, record **manager approval**, assign the correct initial access (usually by role) |
| **Mover** | Update permissions on a department, job, or project change: **add the new and remove the old** |
| **Leaver** | **Disable access promptly** (ideally triggered by HR's termination record), revoke sessions, tokens, and keys, recover managed devices, transfer data ownership |
| **Periodic certification** | Managers and data owners **confirm** active permissions still make sense |

The lifecycle exists to prevent **accumulation of unnecessary access**. Orphaned accounts of former staff are a favorite path for attackers and disgruntled ex-employees.

---

## Privileged Access Management (PAM)

**Privileged accounts** can change system settings, create users, or disable security protections. Attackers hunt for them first.

- Require **stronger MFA** (preferably phishing-resistant), **tighter approval**, and **more monitoring**.
- **Separate identities:** don't use a powerful admin account for routine email and web browsing (`jsmith` for daily work, `jsmith-adm` for administration).
- **Just-in-time / time-limited elevation:** request admin rights for a task and have them expire automatically.
- **Vault** privileged credentials, rotate them, and record privileged sessions where feasible.
- **Eliminate shared admin accounts**, which destroy accountability.
- Regularly review admin membership and investigate unusual privileged activity.

---

## Service Accounts and Non-Human Identities

Applications, scripts, CI pipelines, and integrations need identities too, and in modern clouds they often **outnumber humans**.

| Risk | Control |
|------|---------|
| Broad permissions | Scope to least privilege |
| Long-lived credentials (keys in code) | Secrets manager, rotation, short-lived tokens |
| No accountable person | Assign a **business owner** |
| Abandoned after an app is retired | Inventory, monitor use, **remove** unused accounts |

**Access governance applies to people, machines, and software integrations.**

---

## Remote Work, BYOD, and Cloud Access

- Remote work introduces variability in **devices, networks, and locations**.
- Access rules can require **approved devices**, disk encryption, current updates, **MFA**, and device management (MDM), enforced through **conditional access** (an ABAC idea).
- **Cloud file sharing** may allow external collaborators, so **default sharing settings** and sharing reviews matter.
- Managers balance usability, collaboration, privacy, cost, and security.

> Decision example: should **sensitive HR files** be accessible from **unmanaged personal devices**? A common answer: browser-only, view-only access with no download from unmanaged devices; full access only from managed ones.

---

## Access Reviews: Common Warning Signs

- Users keep permissions after **switching roles or leaving**.
- **Shared accounts** make individual accountability impossible.
- **Everyone is an administrator** "just in case."
- Sensitive folders are reachable via **public or organization-wide links**.
- Permissions have **never been reviewed**, or **no owner** can explain who approved them.

### How managers evaluate an access design

| Lens | Question |
|------|----------|
| Business need | Does the access support a legitimate task? |
| Risk | What happens if this account or device is compromised? |
| Control strength | Are authentication, authorization, and logging appropriate? |
| Feasibility | Is the rule affordable, enforceable, and workable for staff? |
| Ownership | Who approves, monitors, and resolves exceptions? |

---

## Case: XYZ University

XYZ University runs **registration, grades, payroll, and HR** in the cloud. Users include faculty, students, advisers, registrar staff, HR, finance, and IT administrators. Recent problems: **shared administrative credentials**, **former staff retaining access**, and an **overly broad shared folder**.

**Management decisions to make:**

| Decision | A defensible answer |
|----------|---------------------|
| Faculty member changes departments mid-semester | Mover process: keep access to **currently assigned** courses until term end (ABAC on assignment), add new-department access, remove old-department access at term close |
| Emergency access to student records | **Break-glass** procedure: approved by registrar or dean, **time-limited** (e.g. 24 h), automatically expires, fully logged and reviewed afterward |
| IT admins with routine permission to read payroll data? | **No.** Administer the platform, not the content; any exception is approved by the payroll data owner and logged |
| Sustainable monitoring | **Quarterly** access certification by data owners; **alerts** on privileged-group changes and on access by disabled accounts |

**Suggested overall approach:**

1. **RBAC** as the foundation for job functions and business units.
2. **ABAC-style** restrictions for own records, assigned courses, managed devices, and temporary assignments.
3. **Separate approval from execution** in payroll and other high-impact workflows.
4. **Stronger authentication and monitoring** for high-risk systems and privileged accounts.
5. **Joiner–mover–leaver** procedures and **periodic reviews** by authorized data owners.

---

## Key Takeaways for Module 09

- Access control translates security rules into decisions about **identities, resources, actions, and conditions**.
- **Authentication** establishes identity; **authorization** decides permitted access; **accountability** records activity.
- **Least privilege, need-to-know, and separation of duties** reduce unnecessary exposure.
- **DAC, MAC, RBAC, and ABAC** are different ways to make access decisions, and they're often combined.
- Managers must govern **approvals, onboarding, role changes, departures, reviews, and exceptions**.

---

## Quick Reference

| Term | Key point |
|------|-----------|
| Access control matrix | Roles × resources; exposes overprivilege and conflicting duties |
| ACL / capability list | The matrix stored per resource (column) / per subject (row) |
| Joiner–mover–leaver | Grant, adjust (add new, remove old), and revoke access over time |
| Privileged access (PAM) | Separate admin identities, phishing-resistant MFA, just-in-time elevation, vaulted credentials |
| Non-human identities | Least privilege, short-lived secrets, a named owner, removal when retired |
| Break-glass access | Approved, time-limited, fully logged emergency access |
| Access certification | Data owners periodically confirm each permission is still needed |

## Common Mistakes

- Building the matrix from what the software allows instead of what the business needs.
- Handling joiners and leavers but forgetting **movers**.
- Disabling a leaver's password but leaving API keys, tokens, and active sessions alive.
- Letting service accounts live forever with no owner.
- Giving IT admins blanket access to sensitive business data.

---

> **Exercises:** [09 · Access Control exercises](../02-exercises/09-access-control-exe.md) · **Project:** [10 · Access-Control Policy Engine](../04-projects/10-access-control-engine/README.md)

---

⬅️ Previous: [09-03: Access Control Models: DAC, MAC, RBAC & ABAC](09-03-access-control-models.md)
➡️ Next: [10-01: What Is a Control? Classification by Nature & Function](10-01-control-classification.md)
