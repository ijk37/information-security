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

Using a 1–5 scale for likelihood and impact (score = L × I; 17–25 Critical, 10–16 High, 5–9 Moderate, 1–4 Low, the example bands from the notes), score and rank:

| Risk | Likelihood | Impact |
|------|-----------|--------|
| A: Phishing leads to account takeover of finance staff | 4 | 5 |
| B: Server-room flood | 1 | 5 |
| C: Lost unencrypted laptop with customer data | 3 | 4 |
| D: Website defacement | 2 | 2 |

**Solution**

```text
A: 4 × 5 = 20  Critical  ← treat first
C: 3 × 4 = 12  High
B: 1 × 5 =  5  Moderate (rare, but catastrophic: consider insurance or a DR site)
D: 2 × 2 =  4  Low
```

Qualitative scoring is fast and good for **prioritizing**, but subjective. Watch out for "low likelihood, catastrophic impact" risks that a single score can hide.

---

## Q5: SLE, ARO, ALE

1. An online store's web platform: asset value **$400,000**, exposure factor **0.15** for a day-long DDoS outage, expected **3 times a year**.
2. A warehouse-management system: asset value **$1,500,000**, exposure factor **0.4** for a ransomware attack, expected **once every 8 years**.

Compute SLE and ALE for each.

**Solution**

```text
SLE = AV × EF        ALE = SLE × ARO

1.  SLE = 400,000 × 0.15 = $60,000
    ALE = 60,000 × 3     = $180,000 per year

2.  SLE = 1,500,000 × 0.4 = $600,000
    ARO = 1/8 = 0.125
    ALE = 600,000 × 0.125 = $75,000 per year
```

The rare ransomware attack has a far larger **single** loss but a smaller **annual** expectation. Both numbers matter: ALE drives budgeting; SLE drives survivability, insurance, and DR planning.

---

## Q6: Is the control worth it?

A clinic's patient-scheduling system is valued at **$800,000**. A ransomware attack would destroy **30%** of its value and is expected **once every 2 years**. A control package costing **$40,000 per year** (EDR plus immutable backups) would cut the ARO to **0.25** and, because recovery would be faster, the exposure factor to **20%**.

Compute ALE before and after, the control's net value, and ROSI. Then redo the calculation assuming the control only cuts the ARO to **0.4**.

**Solution**

```text
SLE before  = 800,000 × 0.30        = $240,000
ALE before  = 240,000 × 0.5         = $120,000
SLE after   = 800,000 × 0.20        = $160,000
ALE after   = 160,000 × 0.25        = $40,000
Risk reduction = 120,000 − 40,000   = $80,000
Net value   = 80,000 − 40,000       = $40,000 per year   → worth it
ROSI        = 40,000 / 40,000       = 100%

Sensitivity (the ARO only falls to 0.4):
ALE after   = 160,000 × 0.4         = $64,000
Net value   = (120,000 − 64,000) − 40,000 = $16,000      ROSI = 40%
```

The control still pays for itself under the pessimistic assumption, which makes the recommendation much sturdier. This control lowers **both** likelihood (ARO) and impact (EF), and a good analysis credits both. State your assumptions: EF and ARO are estimates.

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
