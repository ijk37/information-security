# 09 · Exercises: Access Control & Identity

> **Notes reference:** [09-01](../01-notes/09-01-iaaa.md) · [09-02](../01-notes/09-02-access-control-principles.md) · [09-03](../01-notes/09-03-access-control-models.md) · [09-04](../01-notes/09-04-identity-lifecycle-and-privileged-access.md)

---

## Q1: Which of the four As?

Label each: **identification, authentication, authorization, accountability**.

1. Typing `jsmith@university.edu` into the login box
2. Tapping a security key when prompted
3. The gradebook lets a professor edit only their own sections
4. An audit log records that `jsmith` changed a grade at 14:03
5. A user gets "Access Denied" opening the payroll folder after a successful login

**Solution**

```text
1. identification    2. authentication    3. authorization
4. accountability    5. authorization (authentication already succeeded)
```

---

## Q2: Which principle is violated?

1. All 40 IT staff are domain administrators "so tickets get done faster."
2. A clerk can create a new vendor **and** approve payments to it.
3. An HR benefits specialist can browse every employee's disciplinary file.
4. A marketing intern who joined from Finance still has the Finance share.
5. A new SaaS app gives every employee access to everything unless someone removes it.

**Solution**

```text
1. least privilege (also weakens accountability)
2. separation of duties: a classic fraud path
3. need-to-know
4. least privilege, through privilege creep (a mover-process failure)
5. default deny (the app is default allow)
```

---

## Q3: Name the model

1. A user shares a cloud document with two colleagues as "can comment."
2. A document labeled **Secret** can't be opened by a user cleared only to **Confidential**, whatever the document's author wants.
3. Everyone in the "Nurse" role can view the medication administration record.
4. A nurse can view records only for patients on their assigned ward, during their shift, from a hospital-managed device.

**Solution**

```text
1. DAC: the owner decides
2. MAC: central labels and clearances; the owner can't override
3. RBAC: permission flows from the role
4. ABAC: user (ward), resource (patient location), context (time, device)
            usually layered on top of an RBAC "Nurse" role
```

---

## Q4: Bell–LaPadula

A subject has a **Secret** clearance. Under Bell–LaPadula (confidentiality: "no read up, no write down"), may it:

1. read a Top Secret file?
2. read a Confidential file?
3. write to a Confidential file?
4. write to a Top Secret file?

**Solution**

```text
1. No:  no read up (simple security property)
2. Yes: reading down is allowed
3. No:  no write down (*-property), which stops leaking Secret data into a lower level
4. Yes: writing up is allowed (a "blind write"; integrity models like Biba forbid it)
```

---

## Q5: Review an access matrix

| Role | Vendor master | Payment entry | Payment approval | Payroll | Audit logs |
|------|---------------|---------------|------------------|---------|------------|
| AP Clerk | Edit | Edit | **Approve** | None | None |
| AP Manager | Read | Read | Approve | None | None |
| HR Specialist | None | None | None | **Edit** | None |
| IT Admin | Admin | Admin | Admin | **Read** | **Admin** |
| Auditor | Read | Read | Read | Read | Read |

Find at least four problems.

**Solution**

1. **AP Clerk** can edit the vendor master, enter payments, **and approve** them, a complete **separation-of-duties** failure. Remove Approve.
2. **HR Specialist** has payroll **Edit**. Payroll changes should be split between preparer and approver, and HR may not need direct edit at all.
3. **IT Admin** has **Admin on business transactions**. Administering the platform isn't business authorization; restrict to system configuration.
4. **IT Admin reads payroll**: no business need-to-know.
5. **IT Admin has Admin on audit logs**: an admin who can alter the logs of their own actions destroys accountability. Logs should be write-once or managed by a separate team.

The Auditor's read-everything access is appropriate (independent review), provided it's read-only and logged.

---

## Q6: Evaluate an ABAC policy

```text
ALLOW edit ON grade_record
  IF user.role == "Faculty"
 AND grade_record.course IN user.assigned_courses
 AND user.status == "active"
 AND context.term_open == true
```

Decide each request:

1. Dr. Lee (Faculty, active) edits a grade in her assigned course `CS101`; term open
2. Dr. Lee edits a grade in `CS205`, taught by a colleague; term open
3. Dr. Park (Faculty, **on leave → status "inactive"**) edits `MATH110`, which he's assigned to
4. Dr. Lee edits `CS101` after the term has closed

**Solution**

```text
1. ALLOW: every condition true
2. DENY:  course not in assigned_courses
3. DENY:  status is not "active"
4. DENY:  term_open is false (late changes go through a registrar exception workflow)
```

[Project 10](../04-projects/10-access-control-engine/README.md) implements exactly this kind of engine.

---

## Q7: Joiner, mover, leaver

Maria moves from **HR** to **Student Services** on 1 March. On 15 June she leaves the university.

1. What must happen on 1 March, and who does what?
2. What must happen on 15 June, beyond disabling her password?

**Solution**

1. **Mover.** HR records the transfer; her **new manager** (and relevant data owners) approve Student Services access; **IAM/IT removes** her HR-system and medical/payroll access and adds the new role. Old access goes **at the same time** new access arrives, not "eventually."
2. **Leaver.** Disable the account promptly (triggered by HR's termination record); **revoke active sessions, tokens, API keys, and MFA registrations**; remove her from groups and shared mailboxes; recover devices and badge; transfer ownership of her files; review any service accounts or shared credentials she knew and rotate them.

---

## Q8: Privileged access

GreenTech's three IT admins share one `admin` account with a password on a sticky note, and they use it for email too. Recommend five improvements.

**Solution**

1. **Named, individual admin accounts** (`ana-adm`, `ben-adm`), so the log shows *who* did what.
2. **Separate** admin accounts from daily email and browsing accounts.
3. **Phishing-resistant MFA** on every privileged account.
4. A **password vault / PAM tool** with checkout, rotation, and session recording; retire the sticky note.
5. **Just-in-time elevation** (admin rights granted for a task and expiring automatically), plus **quarterly review** of admin group membership and alerts on privileged-group changes.

---

⬅️ Previous: [08 · Exercises: Security Policies](08-security-policies-exe.md)
➡️ Next: [10 · Exercises: Security Controls](10-security-controls-exe.md)
