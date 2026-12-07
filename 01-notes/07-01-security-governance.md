# 07-01: Security Governance & Roles

The first half of the course was about **tools and attacks**. The second half is about **managing information security**: who makes decisions, who owns risk, and how an organization chooses and verifies its protections. The central idea: **security is not only about technology. It is about governance, business priorities, risk, accountability, and continuous improvement.**

---

## Security Supports the Business

Organizations don't invest in security because security is "good." They invest because information and systems support important business activities: revenue, customer trust, regulatory obligations, safety, service continuity, intellectual property, and reputation.

> Security is not the final goal. **Business success is the goal**, and security helps the organization achieve it with an **acceptable** level of risk, not by eliminating every possible risk.

Too much security can hurt the business too: a checkout process so locked down that customers abandon it, or controls so painful that staff invent risky workarounds.

### CIA → business objectives

| Property | Meaning | Business connection |
|----------|---------|---------------------|
| **Confidentiality** | Accessible only to authorized people | Privacy, trade secrets, customer trust, legal obligations |
| **Integrity** | Accurate, complete, protected from unauthorized change | Correct financial reports, accurate grades, safe medical decisions, reliable transactions |
| **Availability** | Accessible when needed | Operations, customer service, manufacturing, payroll, emergency services, revenue |

**Priorities differ by system.** For a public retail website, availability may dominate (downtime means lost sales). For payroll, confidentiality and integrity matter most. For a university, the **integrity of grades** may be the top concern. Governance means management **decides which objective matters most for each business process and asset**.

---

## What Is Information Security Governance?

**Information security governance** is the system by which an organization **directs and controls** its information security activities. It establishes:

- **decision rights** and **accountability**;
- **priorities**, **policies**, and **oversight**;
- **reporting relationships** and how success is measured;
- how much risk the organization will accept, and how much money and effort will go into reducing it.

| Governance asks | Operations/management asks |
|-----------------|----------------------------|
| **What** should be achieved? | **How** are specific controls implemented? |
| **Who** is responsible and accountable? | Who runs the firewall, patches the servers? |
| How do we **measure** success? | Is the control working today? |

Effective governance makes security a **business responsibility**, not just an IT department responsibility.

---

## Governance Roles

### Board of directors / governing body

Provides **oversight**. It asks whether major cyber risks are understood and expects management to protect critical business interests. Boards don't configure firewalls; they ensure appropriate **accountability and resources**. Good board questions:

- What are our **top risks**? What business processes could be disrupted?
- What is our **exposure**, and is it within our appetite?
- Are we prepared to **respond and recover**?

### Senior executives (CEO, CFO, COO…)

Connect security priorities to **business strategy**, approve major **investments**, assign **authority**, and **formally accept residual risk** when appropriate. They need meaningful risk information, not just technical metrics like "number of blocked attacks." **Leadership behavior matters**: if executives ignore security rules, the culture weakens.

### Chief Information Security Officer (CISO)

Leads or coordinates the security program: **strategy, policy, risk management, security architecture, incident preparedness, awareness, compliance, and executive reporting**. The CISO **translates technical issues into business language**.

> The CISO usually does **not own** every information risk. The CISO can advise, coordinate, and challenge, but **business leaders and data owners remain accountable** for risks in their areas. A strong CISO function needs authority, independence, budget, and access to senior leadership.

### Data owner vs. data custodian

| | Data owner | Data custodian |
|---|---|---|
| Who | A business person or function **accountable** for a data set | A person or technical function (often IT) **responsible for implementing** the owner's requirements |
| Decides / does | Classification, acceptable use, **who should have access**, retention, business importance | Manages the database, backups, permissions, availability; **implements technical access** |
| Example | **HR** owns employee records | **IT** runs the HR database |

**The owner decides who should have access; the custodian implements it.** Who should decide whether a payroll employee can see salary records, IT or HR? **HR**, as the data owner. Separating ownership from custody kills the assumption that "IT owns all data."

---

## Who Does What: Ransomware Example

| Role | Responsibility |
|------|----------------|
| **Board** | Asks whether ransomware could materially disrupt operations and whether the organization is prepared |
| **CEO / executive team** | Sets priorities; approves funding for backup and segmentation projects |
| **CISO** | Assesses the risk, recommends controls, reports material issues, coordinates the program |
| **Data owner** | Determines sensitivity, access needs, and acceptable use for each business data set |
| **Data custodian / IT** | Configures systems, enforces permissions, maintains and tests backups, monitors controls |
| **Employees** | Follow policy, protect credentials, **report** suspicious emails and incidents |

Security is a **shared responsibility**. Which role should formally accept a **high residual risk**? An accountable **business or executive risk owner**, never a junior technician.

---

## Quick Reference

| Term | Definition |
|------|------------|
| Governance | Directing and controlling security: decision rights, accountability, oversight |
| Board | Oversight; asks about top risks and readiness |
| Executives | Strategy, funding, formal risk acceptance |
| CISO | Leads the program; translates tech to business; doesn't own all risk |
| Data owner | Accountable; decides classification and access |
| Data custodian | Implements and maintains the owner's controls |

## Common Mistakes

- Treating security as purely an IT problem.
- Assuming the CISO owns every risk.
- Letting IT decide who may access business data. That's the owner's call.
- Reporting only technical metrics to executives instead of business risk.
- Letting junior staff "accept" significant risk informally.

---

> **Exercises:** [07 · Governance & Risk exercises](../02-exercises/07-governance-risk-exe.md)

---

⬅️ Previous: [06-04: Ransomware Case: From Alert to Lessons Learned](06-04-ransomware-case-study.md)
➡️ Next: [07-02: Risk Concepts & Qualitative Assessment](07-02-risk-assessment.md)
