# 07-03: Quantitative Risk: SLE, ARO & ALE

**Quantitative** risk assessment tries to express risk in **money and frequency**, which lets management compare a risk's expected cost with the cost of controls. The classic model uses five values: **AV, EF, SLE, ARO, and ALE.**

| Advantages | Limitations |
|------------|-------------|
| Financial estimates management can compare with control costs | Good data is hard to obtain |
| Supports **cost-benefit analysis**: how much should we spend? | Estimates can create a **false sense of precision** |
| Forces disciplined thinking about assumptions | Reputation and safety resist dollar values |

Qualitative and quantitative methods are often **combined**: qualitative to screen many risks, quantitative for the few big decisions.

---

## The Five Values

```text
AV  ×  EF   =  SLE           (dollars lost per ONE event)
SLE ×  ARO  =  ALE           (expected dollars lost per YEAR)
```

### 1. Asset Value (AV)

The estimated financial value associated with an asset or the business process it supports: replacement cost, lost revenue, recovery cost, legal exposure, contractual penalties. In classroom problems AV is usually **given**; in real organizations it's hard to estimate because data, reputation, and disruption don't have a simple market price.

### 2. Exposure Factor (EF)

The **percentage of asset value lost if one specific event occurs**, written as a percent or decimal.

- A fire expected to destroy 40% of an asset's value → **EF = 0.40**.
- Complete destruction → **EF = 1.0**; a quarter of the value lost → **EF = 0.25**.
- EF depends on the **scenario**: the same server has different EFs for fire, theft, ransomware, or accidental deletion.

### 3. Single Loss Expectancy (SLE)

```text
SLE = AV × EF
```

Expected loss from **one occurrence**. Example: AV = $250,000, EF = 40% → **SLE = $100,000** per event.

### 4. Annualized Rate of Occurrence (ARO)

How often the event is expected **per year**. Use the reciprocal for "once every N years":

| Frequency | ARO |
|-----------|-----|
| Three times a year | 3.0 |
| Twice a year | 2.0 |
| Once a year | 1.0 |
| Once every 2 years | 0.5 |
| Once every 4 years | 0.25 |
| Once every 5 years | 0.2 |
| Once every 10 years | 0.1 |

ARO comes from historical data, industry reports, threat intelligence, expert judgment, or actuarial information. It's an **estimate**, not a schedule.

### 5. Annualized Loss Expectancy (ALE)

```text
ALE = SLE × ARO
```

Expected loss **per year** from the scenario. Continuing the example: SLE = $100,000, ARO = 0.2 → **ALE = $20,000/year**.

> [!NOTE]
> ALE is an **annualized expected value**. It doesn't mean the organization literally loses $20,000 every year. Most years may see no event; one year may see a $100,000 loss. **Unit check:** SLE is *dollars per event*, ARO is *events per year*, so ALE is *dollars per year*.

---

## Full Worked Example

A company's customer database is valued at **$600,000**. A successful ransomware incident is expected to destroy **25%** of its value. Management estimates such an incident **once every three years**.

```text
1. AV  = $600,000
2. EF  = 25% = 0.25
3. SLE = AV × EF   = $600,000 × 0.25 = $150,000 per event
4. ARO = 1 / 3     ≈ 0.333 per year
5. ALE = SLE × ARO = $150,000 × 0.333 ≈ $50,000 per year
```

Management can now compare the **$50,000 annualized exposure** with the cost and effectiveness of proposed controls.

---

## Is a Control Worth It? (Cost-Benefit)

```text
Value of a control = ALE(before) − ALE(after) − annual cost of the control

ROSI (return on security investment) = [ALE(before) − ALE(after) − cost] / cost
```

**Continuing the example.** A control package (immutable backups + EDR) costs **$18,000/year** and is expected to cut the incident rate to **once every ten years** (ARO = 0.1), with the same SLE.

```text
ALE(after)  = $150,000 × 0.1 = $15,000
Risk reduction = $50,000 − $15,000 = $35,000 per year
Net value   = $35,000 − $18,000 = $17,000 per year   → economically reasonable
ROSI        = $17,000 / $18,000 ≈ 94%
```

**Before deciding, a manager would also ask:**

- How **uncertain** are the AV, EF, and ARO estimates? (A sensitivity check: does the answer flip if ARO is half as large?)
- What **legal or regulatory obligations** apply regardless of the math? (Some controls are mandatory.)
- What about **non-financial impact**: patient safety, reputation, customer trust?
- How **effective** will the control really be, and what is the organization's **risk appetite**?

The value of quantitative analysis is **disciplined thinking and comparison**, not perfect prediction.

---

## Practice Problems

**Problem A.** A server supports a process valued at $120,000. A major outage destroys 75% of its value each time and happens four times a year.

```text
EF = 0.75   SLE = $120,000 × 0.75 = $90,000   ARO = 4   ALE = $360,000 / year
```

**Problem B.** A $2,000,000 data warehouse; a breach would cause a 60% loss; expected once every 20 years.

```text
SLE = $2,000,000 × 0.60 = $1,200,000   ARO = 1/20 = 0.05   ALE = $60,000 / year
```

More problems, with full solutions, are in the [exercises](../02-exercises/07-governance-risk-exe.md).

---

## Quick Reference

| Term | Formula / meaning | Unit |
|------|-------------------|------|
| AV | Value of the asset/process | $ |
| EF | Fraction of AV lost per event | % or decimal |
| SLE | `AV × EF` | $ per event |
| ARO | Events per year (`1/N` for once every N years) | events/year |
| ALE | `SLE × ARO` | $ per year |
| Control value | `ALE_before − ALE_after − cost` | $ per year |

## Common Mistakes

- Confusing **SLE** (per event) with **ALE** (per year).
- Writing ARO = 4 for "once every four years." It's **0.25**.
- Using EF as a whole number (40) instead of a decimal (0.40).
- Comparing a control's **one-time** cost with an **annual** ALE without annualizing it.
- Treating ALE as a precise forecast.

---

> **Exercises:** [07 · Governance & Risk exercises](../02-exercises/07-governance-risk-exe.md) · **Project:** [09 · Quantitative Risk Register](../04-projects/09-quantitative-risk-register/README.md)

---

⬅️ Previous: [07-02: Risk Concepts & Qualitative Assessment](07-02-risk-assessment.md)
➡️ Next: [07-04: Risk Treatment, Residual Risk & Appetite](07-04-risk-treatment.md)
