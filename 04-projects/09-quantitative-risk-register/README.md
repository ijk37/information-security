# ⚖️ Project 09: Quantitative Risk Register

<div align="center" markdown>

![Information Security](../../assets/banner.svg)

[![View the live site — ijk37.com](https://img.shields.io/badge/%F0%9F%94%90_View_the_Live_Site-IJK37.COM-A8321C?style=for-the-badge&labelColor=3F6C8C)](https://ijk37.com/information-security/)

<img src="https://img.shields.io/badge/Project_09-Hands--on_Lab-A8321C?style=for-the-badge&labelColor=6B1E10" alt="Project 09">

[Home](../../index.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Notes](../../01-notes/README.md) &nbsp;|&nbsp; [Exercises](../../02-exercises/README.md) &nbsp;|&nbsp; [Quiz Hub](../../03-quiz/)

</div>

**Type:** Python lab (standard library only) plus analysis · **Module:** 07 Governance & Risk · **Difficulty:** ⭐⭐ · **Time:** 2–3 hours

---

## 🎯 Objective

Turn security risks into money so they can be compared, prioritized and funded. You will compute **SLE** and **ALE** for six risks, evaluate a proposed control for each with **cost-benefit analysis** and **ROSI**, choose which controls to fund within a budget, and then build a register for an organization of your own.

## 📚 Background

| Term | Formula | Meaning |
|------|---------|---------|
| AV | | asset value |
| EF | 0–1 | exposure factor: fraction of AV lost in one incident |
| SLE | AV × EF | single loss expectancy: the cost of one incident |
| ARO | per year | annualized rate of occurrence (0.2 = once every 5 years) |
| ALE | SLE × ARO | annualized loss expectancy |
| Control value | ALE before − ALE after − annual control cost | positive means the control pays for itself |
| ROSI | control value ÷ control cost | return on security investment |

Worked example (also row R1 in `risks.csv`): a customer database worth $600,000, EF 0.25 → SLE $150,000. Once every 3 years → ALE $50,000. MFA costing $18,000 a year cuts ARO to 0.1 → ALE after $15,000. Value = 50,000 − 15,000 − 18,000 = **$17,000** a year; ROSI = 17,000 ÷ 18,000 ≈ **94%**.

Read first: [07-03 Quantitative Risk](../../01-notes/07-03-quantitative-risk.md) and [07-04 Risk Treatment](../../01-notes/07-04-risk-treatment.md).

## 📁 Files

| File | Purpose |
|------|---------|
| `risk_register.py` | computes SLE/ALE, qualitative L×I scores, control value and ROSI; picks controls within a budget |
| `risks.csv` | six risks with a proposed control each; `aro` and other numbers accept decimals, percentages (`25%`) or fractions (`1/3`) |
| `output/risk_register_report.csv` | written on each run (not committed) |

## 🧩 Tasks

1. **By hand first:** compute SLE, ALE, ALE after, value and ROSI for R1 and R2. Check with the script.
2. **Run it:** `python risk_register.py` (default budget $60,000).
3. **Interpret:**
    - The data center flood (R3) has the second-highest ALE but a *low* qualitative score. Why do the two methods disagree, and which would you trust for a once-in-20-years event?
    - The off-site DR replica (R3) has a value of exactly $0. Would you still fund it? What doesn't the formula capture?
    - The WAF (R5) has negative value. Name two reasons a company might buy it anyway.
4. **Change the budget:** run with `--budget 30000` and `--budget 120000`. What changes, and what is the residual (accepted) risk each time?
5. **Your own register:** copy `risks.csv` to `my_risks.csv` and write 6–8 risks for a small organization you know (anonymize it). Justify every AV, EF and ARO in a sentence. Run `python risk_register.py --csv my_risks.csv`.

## ▶️ Expected output (`python risk_register.py`)

```text
== Risk register (sorted by ALE) ==
id  asset                      SLE    ARO        ALE   LxI level
R2  Laptop fleet           $90,000      4   $360,000    16 High
R3  Data center         $1,200,000   0.05    $60,000     5 Low
R1  Customer database     $150,000  0.333    $50,000    20 High
R4  File server           $200,000    0.2    $40,000    15 High
R6  Payroll system         $60,000    0.1     $6,000     8 Medium
R5  Public website          $5,000    0.5     $2,500     4 Low
    TOTAL                                   $518,500

== Proposed controls: cost-benefit ==
id  control                                          cost  ALE after   net value    ROSI
R2  Full-disk encryption + remote wipe            $25,000    $24,000    $311,000   1244%
R4  Immutable backups + quarterly restore tests   $12,000     $8,000     $20,000    167%
R1  Phishing-resistant MFA + sign-in monitoring   $18,000    $15,000     $17,000     94%
R6  Separation of duties + approval workflow       $4,000     $1,200        $800     20%
R3  Off-site disaster-recovery replica            $45,000    $15,000          $0      0%
R5  Web application firewall                       $9,000       $500     -$7,000    -78%

== Funding plan: budget $60,000 (best ROSI first, positive net value only) ==
  FUND    R2  Full-disk encryption + remote wipe  ($25,000)
  FUND    R4  Immutable backups + quarterly restore tests  ($12,000)
  FUND    R1  Phishing-resistant MFA + sign-in monitoring  ($18,000)
  FUND    R6  Separation of duties + approval workflow  ($4,000)
  DEFER   R3  Off-site disaster-recovery replica  (net value $0: costs at least as much as it saves)
  DEFER   R5  Web application firewall  (net value -$7,000: costs at least as much as it saves)
spent $59,000 of $60,000; total ALE falls from $518,500 to $110,700
```

## ✅ Checkpoints

- [ ] Your hand calculations for R1 and R2 match the script
- [ ] You can explain each Task 3 question in a few sentences
- [ ] Your own register has a justification for every estimate
- [ ] You state which risks you **accept**, **mitigate**, **transfer** (insurance) or **avoid**, and why

## 📦 Deliverables

1. `my_risks.csv` and its report output.
2. A two-page memo to a (fictional) CFO: the top risks, the controls you recommend funding, the residual risk, and the assumptions behind your numbers.

## 🚀 Extensions

- Replace single-point estimates with ranges (low/likely/high) and run a Monte Carlo simulation of annual loss with the `random` module. Report the median and the 90th percentile.
- Add a cyber-insurance option (premium, deductible, coverage limit) as a *transfer* treatment and compare it with the controls.
- The greedy "best ROSI first" choice is not always optimal. Solve the budget choice exactly (it's a small knapsack problem) and compare.

---

<div align="center" markdown>

[← Previous: 08 · Ransomware Tabletop](../08-ransomware-tabletop/README.md) &nbsp;|&nbsp; [All Projects](../README.md) &nbsp;|&nbsp; [Next: 10 · Access-Control Engine →](../10-access-control-engine/README.md)

</div>
