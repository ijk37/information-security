# 07 · Exercises: Governance & Risk

> **Notes reference:** [07-01](../01-notes/07-01-security-governance.md) · [07-02](../01-notes/07-02-risk-assessment.md) · [07-03](../01-notes/07-03-quantitative-risk.md) · [07-04](../01-notes/07-04-risk-treatment.md) · [07-05](../01-notes/07-05-nist-csf-and-iso-27001.md)

---

## Q1: Who does what?

Assign each responsibility to **board, CEO/executives, CISO, data owner, data custodian, or employee**.

1. Decides who may access the student-records database
2. Configures database permissions and runs nightly backups
3. Asks whether a cyberattack could materially disrupt operations
4. Recommends controls and reports the organization's security posture
5. Approves the budget for a backup-modernization project
6. Reports a suspicious email

**Solution**

```text
1. data owner          2. data custodian (IT)     3. board
4. CISO                5. CEO / executives        6. employee
```

The key split: **owners decide**, **custodians implement**. The registrar (not IT) decides who sees student records.

---

## Q2: Governance or management?

1. Setting the organization's risk appetite
2. Patching servers every second Tuesday
3. Requiring quarterly security reports to the board
4. Tuning SIEM alert thresholds

**Solution**

```text
1. governance (direction)     2. management (execution)
3. governance (oversight)     4. management (operations)
```

Governance answers **what** should be achieved and **who** is accountable. Management decides **how**.

---

## Q3: Write a good risk statement

Turn "hackers might get our data" into a useful risk statement.

**Solution**

A strong statement names the **threat, vulnerability, asset, and impact**:

> "Because **remote access to the customer database uses passwords only** (vulnerability), **criminals using phished credentials** (threat) could **exfiltrate 50,000 customer records** (asset), leading to **notification costs, regulatory fines, and loss of customer trust** (impact)."

Now it's measurable, it has an owner, and it points directly at a control (MFA).

---

## Q4: Qualitative scoring

Using a 1–5 scale for likelihood and impact (score = L × I; 15–25 High, 8–14 Medium, 1–7 Low), score and rank:

| Risk | Likelihood | Impact |
|------|-----------|--------|
| A: Phishing leads to account takeover of finance staff | 4 | 5 |
| B: Server-room flood | 1 | 5 |
| C: Lost unencrypted laptop with customer data | 3 | 4 |
| D: Website defacement | 2 | 2 |

**Solution**

```text
A: 4 × 5 = 20  High      ← treat first
C: 3 × 4 = 12  Medium
B: 1 × 5 =  5  Low (but high impact: consider insurance or a DR site)
D: 2 × 2 =  4  Low
```

Qualitative scoring is fast and good for **prioritizing**, but subjective. Watch out for "low likelihood, catastrophic impact" risks that a single score can hide.

---

## Q5: SLE, ARO, ALE

1. A laptop fleet incident: asset value **$120,000**, exposure factor **0.75**, expected **4 times a year**.
2. A data center: asset value **$2,000,000**, exposure factor **0.6** for a major flood, expected **once every 20 years**.

Compute SLE and ALE for each.

**Solution**

```text
SLE = AV × EF        ALE = SLE × ARO

1.  SLE = 120,000 × 0.75 = $90,000
    ALE = 90,000 × 4     = $360,000 per year

2.  SLE = 2,000,000 × 0.6 = $1,200,000
    ARO = 1/20 = 0.05
    ALE = 1,200,000 × 0.05 = $60,000 per year
```

The rare disaster has a far larger **single** loss but a smaller **annual** expectation. Both numbers matter: ALE drives budgeting; SLE drives survivability, insurance, and DR planning.

---

## Q6: Is the control worth it?

A customer database is worth **$600,000**. A breach would expose **25%** of its value and is expected **once every 3 years**. A control costing **$18,000 per year** would cut the ARO to **0.1**.

Compute ALE before and after, the control's net value, and ROSI.

**Solution**

```text
SLE         = 600,000 × 0.25        = $150,000
ALE before  = 150,000 × (1/3)       = $50,000
ALE after   = 150,000 × 0.1         = $15,000
Risk reduction = 50,000 − 15,000    = $35,000
Net value   = 35,000 − 18,000       = $17,000 per year   → worth it
ROSI        = (35,000 − 18,000) / 18,000 ≈ 0.94 = 94%
```

State your assumptions. EF and ARO are estimates, so a sensitivity check helps (what if the ARO is really 0.2?).

---

## Q7: Choose the treatment

Classify each decision as **avoid, transfer, mitigate, or accept**:

1. Buy a cyber-insurance policy
2. Stop offering a legacy online service that can't be secured
3. Deploy MFA for remote access
4. A VP signs a form acknowledging a low risk on a kiosk PC
5. Outsource card processing to a PCI-certified payment provider
6. Encrypt all laptops

**Solution**

```text
1. transfer (financial impact only; the reputation impact stays)
2. avoid
3. mitigate
4. accept (documented, by someone with authority, with a review date)
5. transfer (much of the card-data risk and compliance scope)
6. mitigate (reduces the impact of loss)
```

Whatever you choose, some **residual risk** remains, and an authorized person must accept it.

---

## Q8: Frameworks

1. Map each activity to a **NIST CSF 2.0** Function: (a) build an asset inventory, (b) deploy EDR alerts, (c) define security roles and supply-chain risk policy, (d) restore from backups, (e) enforce MFA, (f) notify customers of a breach.
2. A customer demands proof of an audited, certifiable security program. Which framework fits?

**Solution**

```text
1.  (a) IDENTIFY   (b) DETECT    (c) GOVERN
    (d) RECOVER    (e) PROTECT   (f) RESPOND
```

2. **ISO/IEC 27001**: organizations can be **certified** by an accredited body after an audit of their ISMS. NIST CSF has no certification; it's a voluntary framework for organizing outcomes. Many organizations use both.

---

⬅️ Previous: [06 · Exercises: Malware & Incident Response](06-malware-incident-response-exe.md)
➡️ Next: [08 · Exercises: Security Policies](08-security-policies-exe.md)
